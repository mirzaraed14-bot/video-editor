"""E14 SPOTLIGHT + PIN ON MICHAEL IN THE MOB (O2, window 27.2-29.3).
Head track: fx/e14_track.py (CSRT on clean O2 frames, Gaussian sigma 3 frames) -> work/e14_track.json.
27.75-28.10 the picture INSIDE the letterbox band outside a soft ellipse (feather 120 px) around him darkens to 45 % (ease out);
27.98-28.28 a thin white ring (2.6 px, soft glow, round lead bead) draws on 0->360 deg; 28.22-28.56 a dark-glass label rises
(MICHAEL JACKSON white / BERLIN gold, his Gretaros + caption glow stack) and a leader line grows from the label up to the ring;
28.76-28.98 everything fades (label rises out), nothing left from frame 1739 (28.983) on, the cut is 29.05.
All of it rides the track. The leader line is gapped across the caption line (y 1015-1165) so it never crosses the caption.
usage (GPU lock): python e14_spotlight_pin.py
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X                                            # noqa: E402
import numpy as np                                           # noqa: E402
import torch                                                 # noqa: E402
from PIL import Image, ImageDraw, ImageFont                  # noqa: E402
F, R, W, H, FPS, DEV, XS, YS = X.F, X.R, X.W, X.H, X.FPS, X.DEV, X.XS, X.YS
T0, T1 = 27.2, 29.3
T_DARK, D_DARK = 27.75, 0.35
T_RING, D_RING = 27.98, 0.30
T_LAB, D_LAB = 28.22, 0.34
T_LEAD, D_LEAD = 28.28, 0.30
T_EXIT, D_EXIT = 28.76, 0.22
DARK_TO = 0.45
RING_R = 138.0
# variant switch (default 1 = the original E14): E14_RING=0 drops the ring and its SFX; the leader line then ends on a small
# white pin dot at the ring's anchor (cx, cy), the point on Michael the ring was centred on. Output: E14b_spotlight_pin_noring_*.
RING = os.environ.get('E14_RING', '1') != '0'
DOT_R = 6.0
BW, BH = 410, 82
TRACK = json.load(open(os.path.join(X.WORK, 'e14_track.json')))['smooth']
SFX_DIR = os.path.join(X.ROOT, 'projects', 'speed-bought-mom-a-house', 'build', 'sfx')


def head(t):
    n = min(max(t * FPS, 1641), 1742)
    a = int(math.floor(n)); b = min(a + 1, 1742); w = n - a
    pa, pb = TRACK[str(a)], TRACK[str(b)]
    return pa[0] * (1 - w) + pb[0] * w, pa[1] * (1 - w) + pb[1] * w + 10


def ss(u):
    u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)


def band_rows(img):
    L = X.lum(img)[:, 100:980].mean(1)
    top = int(torch.argmax(L[250:520])) + 250
    bot = int(torch.argmax(L[1300:1700])) + 1300
    return top, bot


# ------------------------------------------------------------------ label (built once)
def build_label(rr):
    SS = 2
    f1, f2 = ImageFont.truetype(F.LT_FONT, 32 * SS), ImageFont.truetype(F.LT_FONT, 21 * SS)
    Y0 = 1400
    d0 = ImageDraw.Draw(Image.new('L', (4, 4)))

    def tw(text, font, tr):
        return sum(d0.textlength(c, font=font) for c in text) + tr * SS * (len(text) - 1)

    def tracked(d, y, text, font, tr, fill):
        x = (W * SS - tw(text, font, tr)) / 2
        for c in text:
            d.text((x, y), c, font=font, fill=fill); x += d0.textlength(c, font=font) + tr * SS
    name, rel = 'MICHAEL JACKSON', 'BERLIN'
    bw = int(tw(name, f1, 3) / SS) + 56
    bw = max(bw, BW - 40)
    # text masks
    t1 = Image.new('L', (W * SS, BH * SS), 0); tracked(ImageDraw.Draw(t1), 10 * SS, name, f1, 3, 255)
    t2 = Image.new('L', (W * SS, BH * SS), 0); tracked(ImageDraw.Draw(t2), 49 * SS, rel, f2, 7, 255)
    tm1 = np.asarray(t1.resize((W, BH), Image.LANCZOS), np.float32) / 255
    tm2 = np.asarray(t2.resize((W, BH), Image.LANCZOS), np.float32) / 255
    gy = np.clip((np.arange(BH)[:, None] - 50) / 22.0, 0, 1)
    g0, g1 = np.array(F.GOLD[0], np.float32) / 255, np.array(F.GOLD[1], np.float32) / 255
    gold = g0[None, None] * (1 - gy[..., None]) + g1[None, None] * gy[..., None]
    col = np.ones((BH, W, 3), np.float32) * tm1[..., None] + gold * tm2[..., None] * (1 - tm1[..., None])
    a = np.maximum(tm1, tm2)
    ta = torch.zeros(1, H, W, device=DEV); tp = torch.zeros(3, H, W, device=DEV)
    ta[:, Y0:Y0 + BH] = torch.tensor(a, device=DEV)[None]
    tp[:, Y0:Y0 + BH] = torch.tensor(col * a[..., None], device=DEV).permute(2, 0, 1)
    p2, a2 = rr.capglow.stack(tp / ta.clamp(min=1e-6), ta, 0.5, 12.0)
    p2, a2 = F.CG.ae_sharpen(p2, 80).clamp(0, 1), a2.clamp(0, 1)
    # dark glass box
    x0 = (W - bw) // 2
    bx = Image.new('RGBA', (bw * SS, BH * SS), (0, 0, 0, 0)); db = ImageDraw.Draw(bx)
    rad = 16 * SS
    db.rounded_rectangle([0, 0, bw * SS - 1, BH * SS - 1], radius=rad, fill=(10, 12, 18, 214))
    db.rounded_rectangle([0, 0, bw * SS - 1, BH * SS - 1], radius=rad, outline=(255, 255, 255, 52), width=2)
    db.rounded_rectangle([3 * SS, 2 * SS, bw * SS - 4 * SS, 14 * SS], radius=rad - 6, fill=(255, 255, 255, 12))   # top sheen
    bx = np.asarray(bx.resize((bw, BH), Image.LANCZOS), np.float32) / 255
    ba = torch.zeros(1, H, W, device=DEV); bp = torch.zeros(3, H, W, device=DEV)
    ba[:, Y0:Y0 + BH, x0:x0 + bw] = torch.tensor(bx[..., 3], device=DEV)[None]
    bp[:, Y0:Y0 + BH, x0:x0 + bw] = torch.tensor(bx[..., :3] * bx[..., 3:4], device=DEV).permute(2, 0, 1)
    sh = R.fast_blur(ba.expand(3, H, W).contiguous(), 14.0)[:1] * 0.55
    sh = torch.roll(sh, 8, 1)
    pre = p2 + bp * (1 - a2); al = a2 + ba * (1 - a2)
    return {'pre': pre, 'a': al, 'sh': sh, 'Y0': Y0, 'bw': bw}


def shifted(t, dx, dy):
    return R.sample(t, XS - dx, YS - dy, pad='zeros')


# ------------------------------------------------------------------ ring
def ring_layer(cx, cy, sweep, scale):
    rad = RING_R * scale
    x0, y0 = int(cx - rad - 60), int(cy - rad - 60); x0, y0 = max(x0, 0), max(y0, 0)
    x1, y1 = min(W, int(cx + rad + 60)), min(H, int(cy + rad + 60))
    xs = (torch.arange(x0, x1, device=DEV, dtype=torch.float32) + 0.5)[None, :] - cx
    ys = (torch.arange(y0, y1, device=DEV, dtype=torch.float32) + 0.5)[:, None] - cy
    r = torch.sqrt(xs * xs + ys * ys)
    cov = (1.3 + 0.5 - (r - rad).abs()).clamp(0, 1)
    phi = torch.remainder(torch.atan2(xs, -ys), 2 * math.pi)
    if sweep >= 2 * math.pi - 1e-4:
        arc = torch.ones_like(r)
    else:
        arc = ((sweep - phi) * rad + 0.5).clamp(0, 1) * (phi * rad + 0.5).clamp(0, 1)
    c = (cov * arc)[None]
    bead = torch.zeros_like(c)
    if 0.05 < sweep < 2 * math.pi - 0.05:
        bx_, by_ = rad * math.sin(sweep), -rad * math.cos(sweep)
        bead = torch.exp(-((xs - bx_) ** 2 + (ys - by_) ** 2) / (2 * 3.2 ** 2))[None]
    return (x0, y0, x1, y1), c, bead


def hook(A):
    def post_graphics(rr, img, t, n, layers):
        if t < T_DARK or t >= T_EXIT + D_EXIT:
            return img
        ex = X.clamp01((t - T_EXIT) / D_EXIT)
        kx = 1 - X.ease_in(ex, 1.5)                              # exit alpha
        cx, cy = head(t)
        # --- spotlight darkening, inside the band only
        prog = X.ease_out((t - T_DARK) / D_DARK) * kx
        top, bot = band_rows(img)
        ex_, ey_ = (XS + 0.5 - cx), (YS + 0.5 - (cy + 90))
        rx, ry = 165.0, 190.0
        d = torch.sqrt((ex_ / rx) ** 2 + (ey_ / ry) ** 2)
        sd = (d - 1.0) * 0.5 * (rx + ry)
        s = ((sd + 10.0) / 120.0).clamp(0, 1); wout = s * s * (3 - 2 * s)
        band = ((YS + 0.5 - (top + 5)) / 6).clamp(0, 1) * (((bot - 5) - (YS + 0.5)) / 6).clamp(0, 1)
        img = img * (1 - (1 - DARK_TO) * prog * (wout * band)[None])
        # --- ring
        if RING and t >= T_RING:
            u = X.clamp01((t - T_RING) / D_RING)
            sweep = 2 * math.pi * X.ease_out(u, 2.2)
            sc = 1 + 0.05 * ex
            (x0, y0, x1, y1), c, bead = ring_layer(cx, cy, sweep, sc)
            k = X.clamp01((t - T_RING) / 0.04) * kx
            win = img[:, y0:y1, x0:x1]
            sh = R.fast_blur(c.expand(3, *c.shape[1:]).contiguous(), 4.0)[:1] * 0.35 * k
            win = win * (1 - sh)
            gl = (R.fast_blur(c.expand(3, *c.shape[1:]).contiguous(), 3.0)[:1] * 0.9 + R.fast_blur(c.expand(3, *c.shape[1:]).contiguous(), 8.0)[:1] * 1.4).clamp(0, 1) * 0.5
            al = (c + gl * (1 - c)).clamp(0, 1) * k
            win = win * (1 - al) + al * 1.0
            win = 1 - (1 - win) * (1 - (bead * 0.9 * k * (1 - X.clamp01((t - T_RING - D_RING) / 0.1))).clamp(0, 1))
            img = img.clone(); img[:, y0:y1, x0:x1] = win
        # --- no-ring variant: a small pin dot on Michael (the ring's anchor) pops in where the ring would start
        if not RING and t >= T_RING:
            pu = X.ease_out(X.clamp01((t - T_RING) / 0.16), 2.2)
            kd = X.clamp01((t - T_RING) / 0.04) * kx
            rad = DOT_R * (0.5 + 0.5 * pu) * (1 + 0.05 * ex)
            d2 = (XS + 0.5 - cx) ** 2 + (YS + 0.5 - cy) ** 2
            r = torch.sqrt(d2)
            disc = (rad + 0.5 - r).clamp(0, 1)[None]
            sh = (torch.exp(-d2 / (2 * 7.0 ** 2)) * 0.35)[None]
            gl = (torch.exp(-d2 / (2 * 9.0 ** 2)) * 0.45)[None]
            img = img * (1 - sh * kd)
            al = (disc + gl * (1 - disc)).clamp(0, 1) * kd
            img = img * (1 - al) + al * 1.0
        # --- label + leader
        if t >= T_LAB:
            v = X.ease_out((t - T_LAB) / D_LAB)
            kk = X.clamp01((t - T_LAB) / 0.16) * kx
            box_top = bot - 135
            lx = min(max(cx, 20 + A['bw'] / 2 + 10), W - 20 - A['bw'] / 2 - 10)
            dy = (box_top - A['Y0']) + (1 - v) * 26 - 20 * X.ease_in(ex, 1.6)
            dx = lx - 540
            pre, al, sh = shifted(A['pre'], dx, dy), shifted(A['a'], dx, dy), shifted(A['sh'], dx, dy)
            img = img * (1 - (sh * kk).clamp(0, 1))
            img = pre * kk + img * (1 - al * kk)
            # leader: grows from the box top up to the ring's bottom edge, gapped across the caption line
            lu = X.ease_out((t - T_LEAD) / D_LEAD)
            y_ring = (cy + RING_R * (1 + 0.05 * ex) + 3) if RING else (cy + DOT_R + 2)
            y_box = box_top + (1 - v) * 26 - 20 * X.ease_in(ex, 1.6) - 1
            y_end = y_box + (y_ring - y_box) * lu
            seg = ((YS + 0.5 - y_end) / 1.0 + 0.5).clamp(0, 1) * ((y_box - (YS + 0.5)) / 1.0 + 0.5).clamp(0, 1)
            gap = 1 - (((YS + 0.5 - 1025) / 10).clamp(0, 1) * ((1155 - (YS + 0.5)) / 10).clamp(0, 1))
            lw = (1.2 + 0.5 - (XS + 0.5 - cx).abs()).clamp(0, 1)
            ln = (lw * seg * gap)[None] * 0.9 * kk
            img = img * (1 - 0.25 * ln) * (1 - ln) + ln
        return img
    return {'post_graphics': post_graphics}


def main():
    rr = X.fxh.renderer()
    A = build_label(rr)
    out = os.path.join(X.OUT, ('E14_spotlight_pin_%.2f-%.2f.mp4' if RING else 'E14b_spotlight_pin_noring_%.2f-%.2f.mp4') % (T0, T1))
    cp = {}
    for k in (('cm_clean', 'cm_softs') if RING else ('cm_softs',)):
        p = os.path.join(SFX_DIR, k + '.wav'); cp[k] = p
        tp = X.tonal_prominence(p); print('sfx %s tonal %.1f dB (reject > 20)' % (k, tp)); assert tp <= 20
    sfx = ([{'path': X.sfx_on(cp['cm_clean'], hp=100), 't': T_RING, 'peak_db_under_voice': 13.0, 'hp': 100}] if RING else []) +           [{'path': X.sfx_on(cp['cm_softs'], hp=100), 't': T_LAB, 'peak_db_under_voice': 14.0, 'hp': 100}]
    X.fxh.render_clip(T0, T1, out, hooks=hook(A), sfx=sfx)
    X.fxh.strip(out, int(round((27.7 - T0) * FPS)), int(round((29.1 - T0) * FPS)), out.replace('.mp4', '_strip.jpg'), w=162, cols=14, step=3, label_off=int(round(T0 * FPS)))


if __name__ == '__main__':
    main()
