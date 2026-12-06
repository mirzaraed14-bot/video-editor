"""aw_layers.py: the AW style-upgrade DEMO harness (research only: it reads the Speed job, it never writes into it).

Every demo = the shipped Speed frame + exactly ONE new layer:
  picture  : demos/work/clean_full.mp4 (= the job's own finish.py render of renders/stageT.mov with captions '-': grade, zooms,
             transitions, cards, meter, lower third, all as shipped, minus captions)
  new layer: one function (rr, img, t, ctx) -> img, its in/out points on the job's own shot times (build/timeline.json)
  captions : the job's own caption stack on top (finish.captions over renders/caps_capcut.mov), so captions stay the top layer
The 'depth' demo re-renders the card shot (S04) through finish.frame with the photo split into two depth planes.

usage (whisperx-venv python, under the GPU lock):   python demos/aw_layers.py <receipt|lens|depth|isolate|guess> <out.mp4>
Text on every layer comes ONLY from the Speed transcript (captions/captions-plan.json); no logos, no invented numbers.
"""
import math, os, subprocess, sys, time
import numpy as np
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
JOB = os.path.join(ROOT, 'projects', 'speed-bought-mom-a-house')
sys.path.insert(0, os.path.join(JOB, 'build'))
import finish as F                                          # noqa: E402  (its TL / primitives; nothing is written to the job)

R, R2, CG = F.R, F.R2, F.CG
XS, YS, W, H, FPS, DEV = F.XS, F.YS, F.W, F.H, F.FPS, F.DEV
CLEAN = os.path.join(HERE, 'work', 'clean_full.mp4')
CAPS = os.path.join(JOB, 'renders', 'caps_capcut.mov')
FONT_G = F.LT_FONT                                          # Gretaros, his caption face
FONT_IB = os.path.join(ROOT, 'assets', 'fonts', 'Inter-Bold.otf')
GOLD = F.GOLD                                               # (top orange, bottom yellow), his caption gradient
_ease = F._ease                                             # ease-out cubic, clamped


def ease_in(u):
    u = min(max(u, 0.0), 1.0)
    return u ** 2.4


def back_out(u, s=1.7):
    u = min(max(u, 0.0), 1.0) - 1.0
    return 1.0 + (s + 1.0) * u ** 3 + s * u ** 2


def smooth(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


# ------------------------------------------------------------------------------------------------ io
def seek_reader(path, n0, count, gray=False):
    vf = 'format=gray' if gray else 'scale=in_color_matrix=bt709:in_range=tv:out_range=pc:flags=accurate_rnd+full_chroma_int,format=rgb24'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '2', '-ss', '%.5f' % max((n0 - 0.5) / FPS, 0.0), '-i', path, '-frames:v', str(count),
                          '-vf', vf, '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    sz = W * H * (1 if gray else 3)
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz:
            return
        yield b


def writer(path):
    """R.writer's BT.709 tags with a LOW-MEMORY x264 (this PC runs at ~2 GB free RAM: the slow preset's lookahead failed to
    malloc on 5 Dec). Intermediate only: the mux step re-encodes once."""
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv:in_range=pc:flags=accurate_rnd+full_chroma_int,format=yuv420p',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '9', '-threads', '4', '-x264-params', 'rc-lookahead=8',
           '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', path]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


def gray_t(b):
    return torch.frombuffer(bytearray(b), dtype=torch.uint8).to(DEV).view(1, H, W).float().div(255)


# ------------------------------------------------------------------------------------------------ layer helpers
def box_layer(w, h, x0, y0, draw):
    """draw(img2x RGBA PIL, ImageDraw) on a 2x box, downsampled -> full-frame premultiplied (pre [3,H,W], a [1,H,W])."""
    from PIL import Image, ImageDraw
    im = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0))
    draw(im, ImageDraw.Draw(im))
    im = im.resize((w, h), Image.LANCZOS)
    arr = np.asarray(im, np.float32) / 255
    pre = torch.zeros(3, H, W, device=DEV); a = torch.zeros(1, H, W, device=DEV)
    rgb = torch.tensor(arr[..., :3], device=DEV).permute(2, 0, 1); al = torch.tensor(arr[..., 3], device=DEV)[None]
    pre[:, y0:y0 + h, x0:x0 + w] = rgb * al
    a[:, y0:y0 + h, x0:x0 + w] = al
    return pre, a


def gold_fill(pre, a, y_top, y_bot):
    """recolour a (white) layer with his caption gradient, orange at y_top -> yellow at y_bot."""
    g = ((YS + 0.5 - y_top) / max(y_bot - y_top, 1.0)).clamp(0, 1)[None]
    top = torch.tensor(GOLD[0], device=DEV, dtype=torch.float32)[:, None, None] / 255
    bot = torch.tensor(GOLD[1], device=DEV, dtype=torch.float32)[:, None, None] / 255
    return (top * (1 - g) + bot * g) * a, a


def aw_text(rr, layer):
    """text through HIS caption stack (rr.capglow: Deep Glow + Bevel Alpha + two Drop Shadows at the caption's 0.5 / 12, then
    Sharpen 80), as finish.lt_fx does for labels; no turbulence (a graphic must not wobble)."""
    pre, a = layer
    p2, a2 = rr.capglow.stack(pre / a.clamp(min=1e-6), a, 0.5, 12.0)
    return CG.ae_sharpen(p2, 80).clamp(0, 1), a2.clamp(0, 1)


def glow_line(rr, a):
    """an AW white edge line: the README § 5 glow-bar stack (Deep Glow + bevel + shadow) on a thin outline."""
    return rr.glow.stack(torch.ones(3, H, W, device=DEV), a, 1.0, 5.0)


def warp(layer, cx, cy, s=1.0, rot=0.0, dx=0.0, dy=0.0):
    pre, a = layer
    if abs(s - 1) < 1e-5 and abs(rot) < 1e-6 and abs(dx) < 0.01 and abs(dy) < 0.01:
        return pre, a
    ex, ey = XS + 0.5 - cx - dx, YS + 0.5 - cy - dy
    c, sn = math.cos(-rot), math.sin(-rot)
    qx = cx + (c * ex - sn * ey) / s - 0.5
    qy = cy + (sn * ex + c * ey) / s - 0.5
    o = R.sample(torch.cat([pre, a], 0), qx, qy, pad='zeros')
    return o[:3], o[3:4]


def warp_alpha(a, cx, cy, s=1.0, rot=0.0, dx=0.0, dy=0.0):
    return warp((a.expand(3, H, W), a), cx, cy, s, rot, dx, dy)[1]


def warp_mb(layer, pose, t, n=4):
    """motion blur (180-degree shutter): the layer at n poses across the frame's open shutter, averaged. pose(t) ->
    (cx, cy, s, rot, dx, dy, k). Static poses take one sample."""
    sh = 0.5 / FPS
    p0, p1 = pose(t), pose(t - sh)
    if max(abs(p0[i] - p1[i]) for i in (2, 3, 4, 5)) < 0.05 and abs(p0[2] - p1[2]) < 1e-4:
        cx, cy, s, rot, dx, dy, k = p0
        p, a = warp(layer, cx, cy, s, rot, dx, dy)
        return p * k, a * k
    P = A = 0
    for i in range(n):
        cx, cy, s, rot, dx, dy, k = pose(t - sh * i / (n - 1))
        p, a = warp(layer, cx, cy, s, rot, dx, dy)
        P = P + p * k; A = A + a * k
    return P / n, A / n


def over(img, PA):
    P, A = PA
    return P + img * (1 - A)


def glass(img, mask, k, sigma=16.0, dark=0.36):
    """frosted dark glass under a card: the picture blurred and darkened inside the (posed) card mask, plus a soft drop shadow."""
    m = mask * k
    rows = torch.nonzero(m[0].amax(1) > 1e-3).squeeze(-1)
    if rows.numel() == 0:
        return img
    ya, yb = max(0, int(rows.min()) - 60), min(H, int(rows.max()) + 60)
    reg = img[:, ya:yb]
    shd = R.fast_blur(torch.roll(m[:, ya:yb], 14, 1), 18.0) * 0.55
    reg = reg * (1 - shd)
    g = R.blur(reg, sigma, 'replicate') * dark + torch.tensor([0.020, 0.020, 0.026], device=DEV)[:, None, None]
    mm = m[:, ya:yb]
    out = img.clone()
    out[:, ya:yb] = reg * (1 - mm) + g * mm
    return out


def rrect(d, xy, r, **kw):
    d.rounded_rectangle(xy, radius=r, **kw)


def tracked_text(d, x, y, text, font, track, fill, anchor_center=False, w_box=None):
    widths = [d.textlength(ch, font=font) for ch in text]
    total = sum(widths) + track * (len(text) - 1)
    if anchor_center:
        x = (w_box - total) / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=font, fill=fill)
        x += w + track
    return total


# ================================================================================================ LAYER 1: THE RECEIPT
# S03 3.37-8.17 (his 4.8 s face stretch). "MY GOOGLE ADSENSE / PAYCHECK ... LOOK THIS IS MY PAYCHECK / BUT IT JUST WASN'T
# REALLY CLICKING WITH HER": a rebuilt pay-slip card in the low band (no logo, no figures: skeleton rows), a gold highlighter
# on PAYCHECK as he repeats it, then the card drains to grey and sags as the pitch fails. Out = hard, ON the S04 cut (8.167).
RC = dict(cx=540, cy=1446, w=600, h=290, r=30, t_in=4.33, t_hl=5.73, t_fail=6.83, t_out=8.1666667)
_RC = {}


def receipt_assets(rr):
    if _RC:
        return _RC
    from PIL import ImageFont
    c = RC; x0, y0 = c['cx'] - c['w'] // 2, c['cy'] - c['h'] // 2
    _RC['mask'] = box_layer(c['w'] + 4, c['h'] + 4, x0 - 2, y0 - 2,
                            lambda im, d: rrect(d, (4, 4, im.size[0] - 4, im.size[1] - 4), c['r'] * 2, fill=(255, 255, 255, 255)))[1]
    edge = box_layer(c['w'] + 8, c['h'] + 8, x0 - 4, y0 - 4,
                     lambda im, d: rrect(d, (8, 8, im.size[0] - 8, im.size[1] - 8), c['r'] * 2, outline=(255, 255, 255, 255), width=4))[1]
    _RC['edge'] = glow_line(rr, edge * 0.9)
    fb, fg = ImageFont.truetype(FONT_IB, 29 * 2), ImageFont.truetype(FONT_G, 64 * 2)

    def head(im, d):
        d.ellipse((40 * 2, 42 * 2, 56 * 2, 58 * 2), fill=(250, 197, 4, 255))
        tracked_text(d, 70 * 2, 33 * 2, 'GOOGLE ADSENSE', fb, 5 * 2, (255, 255, 255, 235))
    _RC['head'] = box_layer(c['w'], c['h'], x0, y0, head)
    _RC['bars'] = []
    for i, (bw, by) in enumerate(((430, 100), (330, 128), (390, 156))):
        _RC['bars'].append((box_layer(c['w'], c['h'], x0, y0, lambda im, d, bw=bw, by=by:
                                      rrect(d, (40 * 2, by * 2, (40 + bw) * 2, (by + 13) * 2), 13, fill=(255, 255, 255, 58))),
                            x0 + 40, x0 + 40 + bw))
    pay = box_layer(c['w'], c['h'], x0, y0, lambda im, d: tracked_text(d, 40 * 2, 186 * 2, 'PAYCHECK', fg, 3 * 2, (255, 255, 255, 255)))
    ys = torch.nonzero(pay[1][0].amax(1) > 0.3).squeeze(-1)
    _RC['pay'] = aw_text(rr, gold_fill(*pay, float(ys.min()), float(ys.max())))
    _RC['pay_grey'] = aw_text(rr, (pay[0] * 0.72, pay[1]))
    xs = torch.nonzero(pay[1][0].amax(0) > 0.3).squeeze(-1)
    hx0, hx1, hy = int(xs.min()) + 2, int(xs.max()) - 2, int(ys.max()) + 10       # his repeat "MY PAYCHECK": a gold underline swipe
    ul = torch.zeros(1, H, W, device=DEV); ul[:, hy:hy + 6, hx0:hx1] = 1.0
    gp, ga = gold_fill(ul, R.blur(ul, 0.8), hy, hy + 6)
    _RC['hl'] = (rr.glow.stack(gp / ga.clamp(min=1e-6), ga, 1.2, 5.0), hx0, hx1)
    return _RC


def receipt(rr, img, t, ctx):
    c = RC
    if not c['t_in'] <= t < c['t_out']:
        return img
    A = receipt_assets(rr)
    f = smooth((t - c['t_fail']) / 0.45)                                   # the pitch fails: drain + sag

    def pose(tt):
        u = (tt - c['t_in']) / 0.40
        v = _ease(u)
        k = min(1.0, max(0.0, (tt - c['t_in']) / 0.12))
        ff = smooth((tt - c['t_fail']) / 0.45)
        return (c['cx'], c['cy'], 0.955 + 0.045 * v, math.radians(-1.6 * ff), 0.0, 28.0 * (1 - v) + 10.0 * ff, k * (1 - 0.22 * ff))
    k = pose(t)[6]
    cx, cy, s, rot, dx, dy, _ = pose(t)
    img = glass(img, warp_alpha(A['mask'], cx, cy, s, rot, dx, dy), k)
    # the card face in its rest pose, composited flat, then posed once (with motion blur)
    pre = torch.zeros(3, H, W, device=DEV); a = torch.zeros(1, H, W, device=DEV)
    face = (pre, a)
    face = (A['edge'][0] + face[0] * (1 - A['edge'][1]), A['edge'][1] + face[1] * (1 - A['edge'][1]))
    hv = _ease((t - c['t_hl']) / 0.24)
    if hv > 0:
        (up, ua), hx0, hx1 = A['hl']
        reveal = (((hx0 + (hx1 - hx0) * hv) - (XS + 0.5)) / 6.0 + 0.5).clamp(0, 1)[None]
        lum = (up * torch.tensor([0.2126, 0.7152, 0.0722], device=DEV)[:, None, None]).sum(0, keepdim=True)
        up = up * (1 - f) + lum.expand(3, H, W) * 0.8 * f
        k_ = reveal * (1 - 0.35 * f)
        face = (up * k_ + face[0] * (1 - ua * k_), ua * k_ + face[1] * (1 - ua * k_))
    for i, ((bp, ba), bx0, bx1) in enumerate(A['bars']):
        bv = _ease((t - c['t_in'] - 0.16 - 0.07 * i) / 0.30)
        if bv <= 0:
            continue
        rv = ((bx0 + (bx1 - bx0) * bv) - (XS + 0.5)).clamp(0, 1)[None]
        face = (bp * rv + face[0] * (1 - ba * rv), ba * rv + face[1] * (1 - ba * rv))
    hp, ha_ = A['head']
    face = (hp + face[0] * (1 - ha_), ha_ + face[1] * (1 - ha_))
    pp, pa = A['pay']
    if f > 0:
        gp, _ = A['pay_grey']
        pp = pp * (1 - f) + gp * f
    face = (pp + face[0] * (1 - pa), pa + face[1] * (1 - pa))
    return over(img, warp_mb(face, pose, t))


# ================================================================================================ LAYER 2: MEMORY LENS
# S05 9.68-11.45 "SHE DIDN'T WANT / THAT GOING ON / AROUND HER HOUSE": a gold point lands in the low band, opens into a round
# lens (gold rim + white edge line, AW glow) that plays the 2022 stream; on the cut it OPENS OUT to full frame and becomes the
# next shot (S06, the same stream). Ref: Cleo Abram's pin lens (REFS.md), catalog FX-17/23. Its out IS the 11.45 cut.
LN = dict(cx=770.0, cy=1432.0, r=165.0, s=1.9, ox=540.0, oy=920.0, t_dot=10.02, t_open=10.14, t_exp=11.12,
          t_end=686 / 60.0, src_t=14.62)


def lens(rr, img, t, ctx):
    c = LN
    if not c['t_dot'] <= t < c['t_end'] + 1 / FPS - 1e-4:
        return img
    w = ease_in((t - c['t_exp']) / (c['t_end'] - c['t_exp'])) if t >= c['t_exp'] else 0.0
    cx, cy = c['cx'] + (540 - c['cx']) * w, c['cy'] + (960 - c['cy']) * w
    rv = back_out((t - c['t_open']) / 0.34, 1.4) if t >= c['t_open'] else 0.0
    r = c['r'] * rv + (1300 - c['r']) * w
    s = c['s'] + (1.0 - c['s']) * w
    ox, oy = c['ox'] + (540 - c['ox']) * w, c['oy'] + (960 - c['oy']) * w
    d = torch.sqrt((XS + 0.5 - cx) ** 2 + (YS + 0.5 - cy) ** 2)
    rim_k = 1.0 - smooth((r - 380) / 320)
    if r > 0.5 and ctx.get('lens_src') is not None:
        src = ctx['lens_src']
        cont = R.sample(src, ox + (XS + 0.5 - cx) * s - 0.5, oy + (YS + 0.5 - cy) * s - 0.5, pad='border')
        vig = 1 - 0.38 * ((d / max(r, 1) - 0.55) / 0.45).clamp(0, 1) ** 2 * (1 - w)
        warm = torch.tensor([1.03, 1.0, 0.94], device=DEV)[:, None, None]
        cont = (cont * (warm * (1 - w) + w) * vig).clamp(0, 1)
        m = (r - d + 0.5).clamp(0, 1)[None]
        shd = ((r + 26 - d) / 26).clamp(0, 1)[None] * (1 - m) * 0.5 * rim_k
        img = img * (1 - shd)
        img = img * (1 - m) + cont * m
        if rim_k > 0.01:
            g = ((YS + 0.5 - (cy - r)) / max(2 * r, 1)).clamp(0, 1)[None]
            top = torch.tensor(GOLD[0], device=DEV, dtype=torch.float32)[:, None, None] / 255
            bot = torch.tensor(GOLD[1], device=DEV, dtype=torch.float32)[:, None, None] / 255
            ring = (3.2 - (d - (r + 1.5)).abs()).clamp(0, 1)[None]
            pre, a = rr.glow.stack((top * (1 - g) + bot * g).expand(3, H, W).contiguous(), ring, 1.0, 5.0)
            img = pre * rim_k + img * (1 - a * rim_k)
            edge = (1.3 - (d - (r - 3.0)).abs()).clamp(0, 1)[None] * 0.9 * rim_k
            img = img * (1 - edge) + edge
    if t < c['t_open'] + 0.22:                                            # the landing point, absorbed by the rim
        u = (t - c['t_dot']) / 0.18
        rd = 12.0 * back_out(u, 2.2) * (1 - smooth((t - c['t_open'] - 0.08) / 0.14))
        if rd > 0.3:
            dot = (rd - d + 0.5).clamp(0, 1)[None]
            pre, a = rr.glow.stack(torch.tensor([0.98, 0.77, 0.02], device=DEV)[:, None, None].expand(3, H, W).contiguous(), dot, 1.4, 5.0)
            img = pre + img * (1 - a)
    return img


# ================================================================================================ LAYER 3: PHOTO DEPTH (2.5D)
# S04 8.17-9.68, the dad Christmas photo card: the photo split into two planes (people / backdrop, demos/tools/still_depth.py),
# the people pushing in faster than the backdrop, so the still print has depth inside his existing card move. Re-rendered
# through the job's own finish.frame (grade, card glow, dust, zoom, transitions untouched).
DP = dict(shot='S04', fg_s=0.05, bg_s=0.018, fg_dx=6.0, bg_dx=-8.0, fg_ay=0.55)   # people grow from their middle, not their feet (v1: the head cut at the print top)


def depth_prepare(ctx):
    from PIL import Image
    sh = next(s for s in F.TL['shots'] if s['id'] == DP['shot'])
    A = F.card_assets(sh)
    bx0, by0, bw = sh['box']
    dd = os.path.join(HERE, 'work', 'depth_christmas')
    fg = Image.open(os.path.join(dd, 'fg_rgba.png')).convert('RGBA')
    bh = round(fg.size[1] * bw / fg.size[0])
    fg = np.asarray(fg.resize((bw, bh), Image.LANCZOS), np.float32) / 255
    bg = np.asarray(Image.open(os.path.join(dd, 'bg.png')).convert('RGB').resize((bw, bh), Image.LANCZOS), np.float32) / 255
    T = lambda a: torch.tensor(a, device=DEV).permute(2, 0, 1).contiguous()
    ctx['depth'] = dict(sh=sh, A=A, box=(bx0, by0, bw, bh), fg=T(fg), bg=T(bg), orig=A['lay'][:, by0:by0 + bh, bx0:bx0 + bw].clone())


def depth_print(ctx, t):
    D = ctx['depth']; sh = D['sh']
    bx0, by0, bw, bh = D['box']
    u = min(max((t - sh['t0']) / (sh['t1'] - sh['t0']), 0.0), 1.0)
    u = (u + smooth(u)) / 2                                                 # half linear, half eased: moving from frame 1
    yy, xx = torch.meshgrid(torch.arange(bh, device=DEV, dtype=torch.float32), torch.arange(bw, device=DEV, dtype=torch.float32), indexing='ij')

    def plane(img, s, dx, ax, ay):
        qx = ax + (xx + 0.5 - ax - dx) / s - 0.5
        qy = ay + (yy + 0.5 - ay) / s - 0.5
        g = torch.stack([(qx + 0.5) / bw * 2 - 1, (qy + 0.5) / bh * 2 - 1], -1)[None]
        return torch.nn.functional.grid_sample(img[None], g, mode='bilinear', padding_mode='border', align_corners=False)[0]
    bg = plane(D['bg'], 1.0 + DP['bg_s'] * u, DP['bg_dx'] * u, bw / 2, bh / 2)
    fg = plane(D['fg'], 1.0 + DP['fg_s'] * u, DP['fg_dx'] * u, bw / 2, bh * DP['fg_ay'])
    a = fg[3:4]
    return fg[:3] * a + bg * (1 - a)


# ================================================================================================ LAYER 4: COLOUR ISOLATE
# S13 23.37-25.28 "SHE RUINED / MY CAREER / BECAUSE SHE / MADE MY CAREER": on RUINED the room drains to grey around him (he
# stays in full colour: the person matte, demos/tools/matte.py); on MADE the colour floods back out of him. Rides his existing
# caption strike (23.7) and bloom (24.59). A safer, partial cousin of Katherine's full colour drain (REFS.md, AW's own 2.0M).
IS = dict(t_drain=23.40, d_drain=0.32, t_fill=24.52, d_fill=0.50, cx=540.0, cy=640.0, n0=1380)


def isolate(rr, img, t, ctx):
    c = IS
    if t < c['t_drain'] or ctx.get('matte') is None:
        return img
    kd = smooth((t - c['t_drain']) / c['d_drain'])
    m = ((ctx['matte'] - 0.30) / 0.45).clamp(0, 1)
    m = R.blur(m, 1.2)
    k = torch.full((1, H, W), kd, device=DEV)
    if t >= c['t_fill']:
        rho = 2300.0 * _ease((t - c['t_fill']) / c['d_fill'])
        d = torch.sqrt((XS + 0.5 - c['cx']) ** 2 + (YS + 0.5 - c['cy']) ** 2)[None]
        k = k * (1 - ((rho - d) / 160.0).clamp(0, 1))
        if rho >= 2299:
            return img
    lum = (img * torch.tensor([0.2126, 0.7152, 0.0722], device=DEV)[:, None, None]).sum(0, keepdim=True)
    mono = (lum * 0.78) * torch.tensor([0.97, 0.99, 1.03], device=DEV)[:, None, None]
    bgk = k * (1 - m)
    return img * (1 - bgk) + mono * bgk


# ================================================================================================ LAYER 5: THE GUESS
# S16-S17 26.85-29.37 "MY FIRST BIG / PURCHASE WAS / I BOUGHT MY / MOM A HOUSE": two answers he names in this Short (A CAR at
# 30.07 for his dad, A HOUSE) sit in the low band as he sets it up; on HOUSE the right one fills gold and pops, the other dims.
# Ref: Cleo Abram's guess card (ig/IG-LOG.md). Exit = riseOut inside his purple dip, gone ON the 29.37 cut.
GS = dict(y=1452, pw=320, ph=96, xl=360, xr=720, t_head=27.47, t_l=27.56, t_r=27.66, t_rev=28.78, t_out0=29.0333, t_out=29.3666667)
_GS = {}


def guess_assets(rr):
    if _GS:
        return _GS
    from PIL import ImageFont
    c = GS
    fp, fh = ImageFont.truetype(FONT_G, 50 * 2), ImageFont.truetype(FONT_IB, 30 * 2)
    for key, cx, word in (('l', c['xl'], 'A CAR'), ('r', c['xr'], 'A HOUSE')):
        x0, y0 = cx - c['pw'] // 2, c['y'] - c['ph'] // 2
        mask = box_layer(c['pw'] + 4, c['ph'] + 4, x0 - 2, y0 - 2,
                         lambda im, d: rrect(d, (4, 4, im.size[0] - 4, im.size[1] - 4), c['ph'], fill=(255, 255, 255, 255)))[1]
        edge = box_layer(c['pw'] + 8, c['ph'] + 8, x0 - 4, y0 - 4,
                         lambda im, d: rrect(d, (8, 8, im.size[0] - 8, im.size[1] - 8), c['ph'] + 4, outline=(255, 255, 255, 255), width=4))[1]

        def txt(im, d, word=word):
            bb = d.textbbox((0, 0), word, font=fp)
            d.text(((im.size[0] - (bb[2] - bb[0])) / 2 - bb[0], (im.size[1] - (bb[3] - bb[1])) / 2 - bb[1]), word, font=fp, fill=(255, 255, 255, 255))
        tl = box_layer(c['pw'], c['ph'], x0, y0, txt)
        ys = torch.nonzero(mask[0].amax(1) > 0.5).squeeze(-1)
        _GS[key] = dict(mask=mask, edge=glow_line(rr, edge * 0.9), text=aw_text(rr, tl), dark=(tl[1] * torch.tensor([0.06, 0.04, 0.01], device=DEV)[:, None, None], tl[1]),
                        fill=gold_fill(mask, mask, float(ys.min()), float(ys.max())), cx=cx)
    _GS['head'] = box_layer(W, 50, 0, c['y'] - c['ph'] // 2 - 64,
                            lambda im, d: tracked_text(d, 0, 2, 'MY FIRST BIG PURCHASE', fh, 6 * 2, (255, 255, 255, 215), True, im.size[0]))
    _GS['head'] = aw_text(rr, _GS['head'])
    return _GS


def guess(rr, img, t, ctx):
    c = GS
    if not c['t_head'] <= t < c['t_out']:
        return img
    A = guess_assets(rr)
    out = lambda tt: _ease((tt - c['t_out0']) / (c['t_out'] - c['t_out0']))

    def rise(t0):
        def pose(tt):
            v = _ease((tt - t0) / 0.34); o = out(tt)
            return (540.0, float(c['y']), 1.0, 0.0, 0.0, 30.0 * (1 - v) - 22.0 * o, min(1.0, max(0.0, (tt - t0) / 0.12)) * (1 - o))
        return pose
    img = over(img, warp_mb(A['head'], rise(c['t_head']), t))
    rv = (t - c['t_rev'])
    for key, t0 in (('l', c['t_l']), ('r', c['t_r'])):
        if t < t0:
            continue
        P = A[key]; base = rise(t0)
        win = key == 'r'
        dim = smooth(rv / 0.25) if (not win and rv > 0) else 0.0
        pop = (math.sin(math.pi * min(max(rv / 0.30, 0), 1)) * 0.075) if (win and rv > 0) else 0.0
        fillv = smooth(rv / 0.14) if (win and rv > 0) else 0.0

        def pose(tt, base=base, P=P, dim=dim, pop=pop):
            cx, cy, s, rot, dx, dy, k = base(tt)
            return (float(P['cx']), cy, s + pop, rot, dx, dy + 6.0 * dim, k * (1 - 0.62 * dim))
        cx, cy, s, rot, dx, dy, k = pose(t)
        img = glass(img, warp_alpha(P['mask'], cx, cy, s, rot, dx, dy), k)
        face = P['edge']
        if fillv > 0:
            fp, fa = P['fill']
            face = (fp * fillv + face[0] * (1 - fa * fillv), fa * fillv + face[1] * (1 - fa * fillv))
            tp = P['text'][0] * (1 - fillv) + P['dark'][0] * fillv
            ta = P['text'][1] * (1 - fillv) + P['dark'][1] * fillv
        else:
            tp, ta = P['text']
        face = (tp + face[0] * (1 - ta), ta + face[1] * (1 - ta))
        img = over(img, warp_mb(face, pose, t))
        if win and 0 < rv < 0.9:                                          # the reveal flash: one soft gold bloom off the pill
            fe = (1 - smooth((rv - 0.05) / 0.8)) * smooth(rv / 0.06)
            pm = warp_alpha(P['mask'], cx, cy, s, rot, dx, dy)
            bl = R.fast_blur(pm.expand(3, H, W).contiguous(), 38.0) * 1.1 * fe * (1 - pm)      # the bloom stays OFF the pill (text legible)
            img = 1 - (1 - img) * (1 - (bl * torch.tensor([1.0, 0.70, 0.10], device=DEV)[:, None, None]).clamp(0, 0.85))
    return img


# ================================================================================================ LAYER 6: THE REVEAL (no decoy)
# The rule-safe cousin of THE GUESS (Cleo Abram's King Tut Short, 4.35M: a numbered list shown MOSAIC-HIDDEN, paid off later,
# REFS.md): ONE pill under "MY FIRST BIG PURCHASE" whose answer is mosaic-hidden while he sets it up, then resolves on HOUSE
# into his gold. Nothing in it is anything he did not say.
RV = dict(y=1452, pw=400, ph=96, cx=540, t_head=27.47, t_pill=27.58, t_rev=28.78, t_out0=29.0333, t_out=29.3666667)
_RV = {}


def reveal_assets(rr):
    if _RV:
        return _RV
    from PIL import ImageFont
    c = RV
    fp, fh = ImageFont.truetype(FONT_G, 50 * 2), ImageFont.truetype(FONT_IB, 30 * 2)
    x0, y0 = c['cx'] - c['pw'] // 2, c['y'] - c['ph'] // 2
    _RV['mask'] = box_layer(c['pw'] + 4, c['ph'] + 4, x0 - 2, y0 - 2,
                            lambda im, d: rrect(d, (4, 4, im.size[0] - 4, im.size[1] - 4), c['ph'], fill=(255, 255, 255, 255)))[1]
    edge = box_layer(c['pw'] + 8, c['ph'] + 8, x0 - 4, y0 - 4,
                     lambda im, d: rrect(d, (8, 8, im.size[0] - 8, im.size[1] - 8), c['ph'] + 4, outline=(255, 255, 255, 255), width=4))[1]
    _RV['edge'] = glow_line(rr, edge * 0.9)

    def txt(im, d):
        bb = d.textbbox((0, 0), 'A HOUSE', font=fp)
        d.text(((im.size[0] - (bb[2] - bb[0])) / 2 - bb[0], (im.size[1] - (bb[3] - bb[1])) / 2 - bb[1]), 'A HOUSE', font=fp, fill=(255, 255, 255, 255))
    tl = box_layer(c['pw'], c['ph'], x0, y0, txt)
    _RV['txt_raw'] = tl
    _RV['text'] = aw_text(rr, tl)
    _RV['dark'] = (tl[1] * torch.tensor([0.06, 0.04, 0.01], device=DEV)[:, None, None], tl[1])
    ys = torch.nonzero(_RV['mask'][0].amax(1) > 0.5).squeeze(-1)
    _RV['fill'] = gold_fill(_RV['mask'], _RV['mask'], float(ys.min()), float(ys.max()))
    _RV['box'] = (x0, y0, c['pw'], c['ph'])
    _RV['head'] = aw_text(rr, box_layer(W, 50, 0, c['y'] - c['ph'] // 2 - 64,
                                        lambda im, d: tracked_text(d, 0, 2, 'MY FIRST BIG PURCHASE', fh, 6 * 2, (255, 255, 255, 215), True, im.size[0])))
    return _RV


def mosaic(layer, box, b):
    """the pill's text as a mosaic of b-px blocks (b <= 1: sharp)."""
    pre, a = layer
    if b <= 1.01:
        return pre, a
    x0, y0, w, h = box
    st = torch.cat([pre, a], 0)[:, y0:y0 + h, x0:x0 + w][None]
    bi = max(2, int(round(b)))
    sm = torch.nn.functional.avg_pool2d(st, bi, ceil_mode=True)
    up = torch.nn.functional.interpolate(sm, scale_factor=bi, mode='nearest')[0][:, :h, :w]
    out = torch.zeros(4, H, W, device=DEV); out[:, y0:y0 + h, x0:x0 + w] = up
    return out[:3], out[3:4]


def reveal(rr, img, t, ctx):
    c = RV
    if not c['t_head'] <= t < c['t_out']:
        return img
    A = reveal_assets(rr)
    out = lambda tt: _ease((tt - c['t_out0']) / (c['t_out'] - c['t_out0']))

    def rise(t0, pop=0.0):
        def pose(tt):
            v = _ease((tt - t0) / 0.34); o = out(tt)
            return (float(c['cx']), float(c['y']), 1.0 + pop, 0.0, 0.0, 30.0 * (1 - v) - 22.0 * o, min(1.0, max(0.0, (tt - t0) / 0.12)) * (1 - o))
        return pose
    img = over(img, warp_mb(A['head'], rise(c['t_head']), t))
    if t < c['t_pill']:
        return img
    rv = t - c['t_rev']
    pop = (math.sin(math.pi * min(max(rv / 0.30, 0), 1)) * 0.075) if rv > 0 else 0.0
    fillv = smooth(rv / 0.14) if rv > 0 else 0.0
    pose = rise(c['t_pill'], pop)
    cx, cy, s, rot, dx, dy, k = pose(t)
    img = glass(img, warp_alpha(A['mask'], cx, cy, s, rot, dx, dy), k)
    face = A['edge']
    if fillv > 0:
        fp, fa = A['fill']
        face = (fp * fillv + face[0] * (1 - fa * fillv), fa * fillv + face[1] * (1 - fa * fillv))
    b = 1.0 if rv >= 0.18 else (22.0 if rv < 0 else 22.0 * (1 - smooth(rv / 0.18)) + 1.0)
    if b > 1.01:                                                          # hidden: mosaic blocks, a little dimmer, no glow stack
        mp, ma = mosaic(A['txt_raw'], A['box'], b)
        tp, ta = mp * 0.85, ma * 0.85
    else:
        tp = A['text'][0] * (1 - fillv) + A['dark'][0] * fillv
        ta = A['text'][1] * (1 - fillv) + A['dark'][1] * fillv
    face = (tp + face[0] * (1 - ta), ta + face[1] * (1 - ta))
    img = over(img, warp_mb(face, pose, t))
    if 0 < rv < 0.9:
        fe = (1 - smooth((rv - 0.05) / 0.8)) * smooth(rv / 0.06)
        pm = warp_alpha(A['mask'], cx, cy, s, rot, dx, dy)
        bl = R.fast_blur(pm.expand(3, H, W).contiguous(), 38.0) * 1.1 * fe * (1 - pm)
        img = 1 - (1 - img) * (1 - (bl * torch.tensor([1.0, 0.70, 0.10], device=DEV)[:, None, None]).clamp(0, 0.85))
    return img


# ================================================================================================ the demos
DEMOS = {
    'receipt': dict(span=(3.0, 8.6), layer=receipt),
    'lens': dict(span=(9.3, 12.3), layer=lens),
    'depth': dict(span=(7.9, 9.95), layer=None),
    'isolate': dict(span=(23.0, 25.6), layer=isolate),
    'guess': dict(span=(26.5, 29.65), layer=guess),
    'reveal': dict(span=(26.5, 29.65), layer=reveal),
}


def main():
    name, out = sys.argv[1], sys.argv[2]
    R2.load_cal()
    rr = R2.Renderer()
    D = DEMOS[name]
    n0, n1 = int(round(D['span'][0] * FPS)), int(round(D['span'][1] * FPS))
    cnt = n1 - n0
    clean = seek_reader(CLEAN, n0, cnt)
    caps = seek_reader(CAPS, n0, cnt)
    ctx = {}
    lens_rd = None
    if name == 'lens':
        k0 = int(round(LN['t_open'] * FPS))
        lens_rd = seek_reader(CLEAN, int(round(LN['src_t'] * FPS)), int(round((LN['t_end'] - LN['t_open']) * FPS)) + 4)
    matte_rd = None
    if name == 'isolate':
        matte_rd = seek_reader(os.path.join(HERE, 'work', 'matte_s13.mkv'), n0 - IS['n0'], cnt, gray=True)
    layers = None
    if name == 'depth':
        depth_prepare(ctx)
        layers = F.zoom_layers()
    w = writer(out)
    t0 = time.time()
    for i in range(cnt):
        n = n0 + i
        t = n / FPS + 1e-6
        x = R.to_t(next(clean))
        cb = next(caps, None)
        if name == 'lens' and t >= LN['t_open'] - 1e-4:
            b = next(lens_rd, None)
            if b is not None:
                ctx['lens_src'] = R.to_t(b)
        if matte_rd is not None:
            b = next(matte_rd, None)
            ctx['matte'] = gray_t(b) if b is not None else None
        if name == 'depth':
            sh = ctx['depth']['sh']
            if sh['t0'] <= t < sh['t1']:
                bx0, by0, bw, bh = ctx['depth']['box']
                ctx['depth']['A']['lay'][:, by0:by0 + bh, bx0:bx0 + bw] = depth_print(ctx, t)
                x = F.frame(rr, torch.zeros(3, H, W, device=DEV), None, n, layers, None)
        elif D['layer'] is not None:
            x = D['layer'](rr, x, t, ctx)
        if cb is not None:
            x = F.captions(rr, x, R.to_t(cb), t)
        w.stdin.write(R.to_bytes(x.clamp(0, 1)))
        if i % 60 == 0:
            print('%s frame %d/%d  %.1f fps' % (name, i, cnt, (i + 1) / max(time.time() - t0, 1e-3)), flush=True)
    w.stdin.close(); w.wait()
    print('DONE', name, out, cnt, 'frames')


if __name__ == '__main__':
    main()
