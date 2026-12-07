"""E16 CROWD COUNTER / LIVE READOUT on Sharpe's "hundreds and hundreds of THOUSANDS of people" (28.4-31.6).
A clean white tabular counter 0 -> 100,000+ (Inter Bold, fixed cells so nothing jitters, digits grow leftward), "PEOPLE" in his
gold under it. Counts 28.85 (hundreds) -> lands 29.80 (THOUSANDS) on an accelerate/decelerate ease, a 0.18 s scale punch with the digits
turning gold, holds to 31.0, riseOut 0.25 s. Placement BELOW the SHANNON SHARPE label: digits y 1440-1553, unit y 1580-1610
(label ends ~1400, caption band 1040-1140, face ends ~1000; all inside y<=1620).
SFX: 16 very quiet ticks accelerating with the count + one low hit on the landing.
usage (GPU lock): python e16_counter.py [t0 t1]
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X                                            # noqa: E402
import numpy as np                                           # noqa: E402
import torch                                                 # noqa: E402
from PIL import Image, ImageDraw, ImageFont                  # noqa: E402
F, R, W, H, FPS, DEV = X.F, X.R, X.W, X.H, X.FPS, X.DEV

T_IN, T_C0, T_LAND, T_HOLD, T_OUT = 29.06, 29.10, 29.883, 31.00, 0.25  # starts ON the cut to Sharpe (29.05); lands on "thousands" (word 29.876, frame 1793)
TOTAL = 200000                                               # the floor of his "hundreds of thousands" (v1 had 100,000: wrong)
CW, CH, CY = 1080, 210, 1530.0                               # canvas 1080x210, centre y -> top 1430
SS = 2
NUM_SIZE, BASE_Y = 140, 112                                  # cap height ~102 px, digits y 10..112 of the canvas
CELL_D, CELL_C, CELL_P = 90, 40, 84
INTER = os.path.join(X.ROOT, 'assets', 'fonts', 'Inter-Bold.otf')
GOLD = F.GOLD


def gold_grad(y0, y1):
    ys = torch.arange(CH, device=DEV, dtype=torch.float32)[None, :, None]
    u = ((ys - y0) / max(y1 - y0, 1)).clamp(0, 1)
    c0 = torch.tensor(GOLD[0], device=DEV, dtype=torch.float32)[:, None, None] / 255
    c1 = torch.tensor(GOLD[1], device=DEV, dtype=torch.float32)[:, None, None] / 255
    return (c0 * (1 - u) + c1 * u).expand(3, CH, CW)


def masks(text):
    """digit mask (1,CH,CW) from the right-aligned tabular layout, and the PEOPLE mask."""
    f = ImageFont.truetype(INTER, NUM_SIZE * SS)
    m = Image.new('L', (CW * SS, CH * SS), 0); d = ImageDraw.Draw(m)
    total = 6 * CELL_D + CELL_C + CELL_P
    x0 = (CW - total) / 2
    # slots left -> right: d5 d4 d3 , d2 d1 d0 +
    slots = []
    x = x0
    for k in range(3):
        slots.append(('d', 5 - k, x + CELL_D / 2)); x += CELL_D
    slots.append(('c', 0, x + CELL_C / 2)); x += CELL_C
    for k in range(3):
        slots.append(('d', 2 - k, x + CELL_D / 2)); x += CELL_D
    slots.append(('p', 0, x + CELL_P / 2))
    v = int(text)
    s = str(v)
    for kind, idx, cx in slots:
        if kind == 'd':
            if idx < len(s):
                d.text((cx * SS, BASE_Y * SS), s[len(s) - 1 - idx], font=f, fill=255, anchor='ms')
        elif kind == 'c':
            if v >= 1000:
                d.text((cx * SS, BASE_Y * SS), ',', font=f, fill=255, anchor='ms')
        else:
            d.text((cx * SS, BASE_Y * SS), '+', font=f, fill=255, anchor='ms')
    a = m.resize((CW, CH), Image.LANCZOS)
    return torch.tensor(np.asarray(a, np.float32) / 255, device=DEV)[None]


def unit_mask():
    f = ImageFont.truetype(F.LT_FONT, 44 * SS)
    m = Image.new('L', (CW * SS, CH * SS), 0); d = ImageDraw.Draw(m)
    text, track = 'PEOPLE', 9 * SS
    ws = [f.getlength(c) for c in text]
    tot = sum(ws) + track * (len(text) - 1)
    x = (CW * SS - tot) / 2
    for c, w in zip(text, ws):
        d.text((x, 188 * SS), c, font=f, fill=255, anchor='ls'); x += w + track
    return torch.tensor(np.asarray(m.resize((CW, CH), Image.LANCZOS), np.float32) / 255, device=DEV)[None]


def count_at(t):
    if t >= T_LAND:
        return TOTAL
    u = X.clamp01((t - T_C0) / (T_LAND - T_C0))
    return int(round(TOTAL * X.ease_io(u)))


def pose(t):
    u = t - T_IN
    dy = (1 - X.ease_out(u / 0.30)) * 30.0
    k = X.clamp01(u / 0.16)
    if t >= T_HOLD:
        w = X.ease_in((t - T_HOLD) / T_OUT, 2.0)
        dy = -26.0 * w; k = k * (1 - w)
    s = 1.0
    if T_LAND <= t < T_LAND + 0.18:
        s = 1 + 0.06 * math.sin(math.pi * (t - T_LAND) / 0.18)
    return 540.0, CY + dy, s, 0.0, k


def hook(A):
    def post_graphics(rr, img, t, n, layers):
        if not (T_IN <= t < T_HOLD + T_OUT + 0.02):
            return img
        v = count_at(t)
        md = masks(v)
        gm = X.clamp01(1 - (t - T_LAND) / 0.0) if False else (X.ease_out((t - T_LAND) / 0.12) if t >= T_LAND else 0.0)
        col = torch.ones(3, CH, CW, device=DEV) * (1 - gm) + A['grad_d'] * gm
        rgb = md * col + A['mu'] * A['grad_u']
        a = torch.maximum(md, A['mu'])
        lay = torch.cat([rgb, a], 0).contiguous()               # premultiplied (md*col, mu*grad)
        pre, al = X.place_mb(lay, pose, t, n=5)
        img = X.shadow(img, al, 4, 7, 14, 0.55)
        return X.over(img, pre, al)
    return {'post_graphics': post_graphics}


def tick_times(n=16):
    return [T_C0 + 0.03 + (T_LAND - 0.05 - T_C0 - 0.03) * ((k + 1) / n) ** 0.62 for k in range(n)]


def main():
    t0, t1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (28.4, 31.6)
    A = {'mu': unit_mask(), 'grad_u': gold_grad(158, 188), 'grad_d': gold_grad(10, BASE_Y)}
    out = os.path.join(X.OUT, 'E16_counter_%.2f-%.2f.mp4' % (t0, t1))
    tick = X.sfx_on('Mouse Click 1.wav', hp=1200, tail=0.07)
    hit = X.sfx_on(os.path.join(X.ROOT, 'projects', 'speed-bought-mom-a-house', 'build', 'sfx', 'es_impact_deep.wav'), hp=70)
    print('tonal tick %.1f dB, hit %.1f dB' % (X.tonal_prominence(tick), X.tonal_prominence(hit)))
    sfx = [{'path': tick, 't': tt, 'peak_db_under_voice': 20.0 - 2.0 * k / 15} for k, tt in enumerate(tick_times())]
    sfx.append({'path': hit, 't': T_LAND, 'peak_db_under_voice': 10.0, 'hp': 70})
    X.fxh.render_clip(t0, t1, out, hooks=hook(A), sfx=sfx)
    X.fxh.strip(out, int(round((29.00 - t0) * FPS)), int(round((30.0 - t0) * FPS)), out.replace('.mp4', '_strip.jpg'),
                w=162, cols=12, step=4, label_off=int(round(t0 * FPS)))
    X.fxh.strip(out, int(round((29.70 - t0) * FPS)), int(round((30.08 - t0) * FPS)), out.replace('.mp4', '_land_strip.jpg'),
                w=216, cols=9, step=1, label_off=int(round(t0 * FPS)))
    ref = 'X:/Claude Projects/video-editor-client/video-editor/research/aw-style-upgrade-2026-12-05/refs/yt/Jto9GJpXdHM.mkv'
    X.fxh.pair((ref, 36.0, 39.2), out, os.path.join(X.OUT, 'E16_counter_PAIR.mp4'), 'BOLT MOTIVATION  19.9M  (YouTube Short)', 'OURS')


if __name__ == '__main__':
    main()
