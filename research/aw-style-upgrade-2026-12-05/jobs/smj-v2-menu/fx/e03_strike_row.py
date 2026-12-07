"""E03 STRIKE ROW on the hook, Speed "I can't even go to the DELI and buy a pack of GUM, I can't go to the MALL" (2.9-7.0).

Each place he names rises in on its word in a low row (THE DELI / PACK OF GUM / THE MALL), set in his caption face through his
caption glow stack (the same look as his labels), then a red line (his caption red) draws through it and the word dims: the
list of ordinary places he can't go, crossed off one by one. All three rise out at 6.75, before the match cut to Michael.
Row centre y 1560: under the ISHOWSPEED label (ends ~y 1400), inside the y 1620 safe line, off the face and the caption band.
usage (GPU lock): python e03_strike_row.py [t0 t1]
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X                                            # noqa: E402
import numpy as np                                           # noqa: E402
import torch                                                 # noqa: E402
from PIL import Image, ImageDraw, ImageFont                  # noqa: E402
F, R, W, H, FPS, DEV = X.F, X.R, X.W, X.H, X.FPS, X.DEV
XS, YS = X.XS, X.YS

ROW_Y = 1560                                                 # cap-height centre of the row
FS, TRACK, GAP = 42, 3, 64
WORDS = [('THE DELI', 3.00, 3.32), ('PACK OF GUM', 4.08, 4.40), ('THE MALL', 5.12, 5.48)]   # (text, in, strike)
T_OUT, D_OUT = 6.75, 0.25
RED = torch.tensor([240, 66, 74], device=DEV, dtype=torch.float32)[:, None, None] / 255
MODE = os.environ.get('E03_MODE', 'plain')                  # 'plain' = E03a; 'redacted' = E03b (Cleo Abram kCD532ylVGc, 4.35M:
T_RED = 2.30                                                 #  the list sits mosaic-hidden first, each item resolves on its word)
PIX0 = 18                                                    # mosaic block size (px) while hidden


def pixelate(x, k):
    """[C,H,W] -> blocky k-px mosaic (average per block, nearest upsample); k < 1.5 returns x."""
    if k < 1.5:
        return x
    k = int(round(k))
    y = torch.nn.functional.avg_pool2d(x[None], k, k, ceil_mode=True)
    y = torch.nn.functional.interpolate(y, scale_factor=k, mode='nearest')[0]
    return y[:, :x.shape[1], :x.shape[2]]


def word_masks():
    """per word: a full-frame alpha mask at its final place, and its x extent (x0, x1) and cap band (y0, y1)."""
    SS = 2
    f = ImageFont.truetype(F.LT_FONT, FS * SS)
    d0 = ImageDraw.Draw(Image.new('L', (4, 4)))
    widths = []
    for text, _, _ in WORDS:
        ws = [d0.textlength(c, font=f) for c in text]
        widths.append((ws, sum(ws) + TRACK * SS * (len(text) - 1)))
    total = sum(w for _, w in widths) + GAP * SS * (len(WORDS) - 1)
    x = (W * SS - total) / 2
    bb = f.getbbox('H')                                      # cap box relative to the draw origin
    cap_h = bb[3] - bb[1]
    oy = ROW_Y * SS - bb[1] - cap_h / 2
    out = []
    for (text, _, _), (ws, tw) in zip(WORDS, widths):
        m = Image.new('L', (W * SS, H * SS), 0); d = ImageDraw.Draw(m)
        xx = x
        for c, w in zip(text, ws):
            d.text((xx, oy), c, font=f, fill=255); xx += w + TRACK * SS
        a = np.asarray(m.resize((W, H), Image.LANCZOS), np.float32) / 255
        out.append({'a': torch.tensor(a, device=DEV)[None], 'x0': x / SS, 'x1': (x + tw) / SS,
                    'y0': ROW_Y - cap_h / SS / 2, 'y1': ROW_Y + cap_h / SS / 2})
        x += tw + GAP * SS
    return out


def build(rr):
    A = []
    for w in word_masks():
        a = w['a']
        pre, al = rr.capglow.stack(torch.ones(3, H, W, device=DEV), a, 0.5, 12.0)     # his caption stack (glow, bevel, shadows)
        pre, al = pre.clamp(0, 1), al.clamp(0, 1)
        dim_rgb = pre * 0.42                                                            # the struck state: dimmed, kept legible
        # the strike: a 5 px rule through the cap-height middle, 10 px past each side, through his glow stack in red
        x0, x1 = w['x0'] - 10, w['x1'] + 10
        yc = (w['y0'] + w['y1']) / 2 + 1
        A.append({'pre': pre, 'al': al, 'dim': dim_rgb, 'x0': x0, 'x1': x1, 'yc': yc})
    return A


def strike_layer(rr, wd, frac):
    """the red rule drawn to `frac` of its length (left -> right), soft 1 px ends, with his glow."""
    xe = wd['x0'] + (wd['x1'] - wd['x0']) * frac
    a = ((XS + 0.5 - wd['x0']).clamp(0, 1) * (xe - (XS + 0.5)).clamp(0, 1) * (3.0 - (YS + 0.5 - wd['yc']).abs()).clamp(0, 1))[None]
    p, al = rr.glow.stack(RED.expand(3, H, W).contiguous(), a, 0.6, 4.0)
    return p.clamp(0, 1), al.clamp(0, 1)


def shift(pre, al, dy, blur_px=0.0):
    """a full-frame premultiplied layer moved by dy (px, + = down), optionally with a vertical motion smear."""
    lay = torch.cat([pre, al], 0)
    k = max(2, int(round(blur_px))) if blur_px > 0.6 else 1
    acc = 0
    for i in range(k):
        off = blur_px * i / (k - 1) if k > 1 else 0.0
        acc = acc + torch.cat(X.place(lay, 540.0, 960.0 + dy - off, 1.0, 0.0), 0)
    lay = acc / k
    return lay[:3], lay[3:4]


def hook(A, rr_box):
    def post_graphics(rr, img, t, n, layers):
        t_first = T_RED if MODE == 'redacted' else WORDS[0][1]
        if not (t_first <= t < T_OUT + D_OUT + 0.02):
            return img
        if 'built' not in rr_box:
            rr_box['built'] = build(rr)
        AA = rr_box['built']
        wo = X.ease_in((t - T_OUT) / D_OUT, 2.0) if t >= T_OUT else 0.0          # riseOut, all together
        for (text, t_in, t_st), wd in zip(WORDS, AA):
            t_show = T_RED + 0.06 * WORDS.index((text, t_in, t_st)) if MODE == 'redacted' else t_in
            if t < t_show:
                continue
            u = t - t_show
            ri = X.ease_out(u / 0.26, 3.0)                                           # rise in 20 px, 0.26 s, ease out
            dy = (1 - ri) * 20.0 - 18.0 * wo
            op = X.clamp01(u / 0.12) * (1 - wo)
            vel = abs(20.0 * (X.ease_out((u) / 0.26, 3.0) - X.ease_out((u - 1 / FPS) / 0.26, 3.0))) + 18.0 * abs(wo - (X.ease_in((t - 1 / FPS - T_OUT) / D_OUT, 2.0) if t - 1 / FPS >= T_OUT else 0.0))
            s = X.ease_out((t - t_st) / 0.16, 2.4) if t >= t_st else 0.0             # strike draws in 0.16 s
            dimk = X.ease_out((t - t_st - 0.08) / 0.22, 2.0) if t >= t_st + 0.08 else 0.0
            pre = wd['pre'] * (1 - dimk) + wd['dim'] * dimk
            al_w = wd['al']
            if MODE == 'redacted':                                                    # hidden -> resolves on its word
                r = X.ease_out((t - t_in) / 0.16, 2.2) if t >= t_in else 0.0
                k = PIX0 * (1 - r) + 1 * r
                if k >= 1.5:
                    pre, al_w = pixelate(pre, k), pixelate(al_w, k)
                    pre = pre * (0.80 + 0.20 * r)                                     # the hidden blocks sit a touch dimmer
            p, a = shift(pre, al_w, dy, blur_px=min(vel * 0.5, 8.0))
            img = X.over(img, p * op, a * op)
            if s > 0.01:
                sp, sa = strike_layer(rr, wd, s)
                sp, sa = shift(sp, sa, dy)
                img = X.over(img, sp * (1 - wo), sa * (1 - wo))
        return img
    return {'post_graphics': post_graphics}


def main():
    t0, t1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (2.4, 7.3)
    tag = 'E03b_redacted_row' if MODE == 'redacted' else 'E03_strike_row'
    out = os.path.join(X.OUT, '%s_%.2f-%.2f.mp4' % (tag, t0, t1))
    swish = X.sfx_on(os.path.join(X.ROOT, 'projects', 'speed-bought-mom-a-house', 'build', 'sfx', 'cm_softs.wav'), hp=150)
    mark = X.sfx_on('Pencils & Markers.mp3', hp=200, tail=0.22)
    print('tonal swish %.1f dB, marker %.1f dB' % (X.tonal_prominence(swish), X.tonal_prominence(mark)))
    sfx = []
    if MODE == 'redacted':                                                            # one swish for the hidden row's entrance
        sfx.append({'path': swish, 't': T_RED - 0.02, 'peak_db_under_voice': 15.0})
    for text, t_in, t_st in WORDS:
        if MODE != 'redacted':
            sfx.append({'path': swish, 't': t_in - 0.02, 'peak_db_under_voice': 16.0})
        sfx.append({'path': mark, 't': t_st, 'peak_db_under_voice': 13.0})
    X.fxh.render_clip(t0, t1, out, hooks=hook(None, {}), sfx=sfx)
    n0 = int(round(t0 * FPS))
    X.fxh.strip(out, int(round(((2.25 if MODE == 'redacted' else 2.95) - t0) * FPS)), int(round((3.75 - t0) * FPS)),
                out.replace('.mp4', '_strip_deli.jpg'), w=162, cols=12, step=2, label_off=n0)
    X.fxh.strip(out, int(round((5.0 - t0) * FPS)), int(round((7.05 - t0) * FPS)), out.replace('.mp4', '_strip_mall_out.jpg'),
                w=162, cols=12, step=4, label_off=n0)


if __name__ == '__main__':
    main()
