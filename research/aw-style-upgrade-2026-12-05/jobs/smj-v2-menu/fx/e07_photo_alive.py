"""E07 PHOTO COMES ALIVE (replaces the Memory Lens), Sharpe "You're like MICHAEL JACKSON" -> O2 (25.95-27.35).

A camera flash fires on "Michael" and a print of the O2 frame pops onto Sharpe's chest (white paper border, drop shadow),
develops out of white, drifts while he says the name, then straightens and grows until its picture IS the O2 frame on the
cut; at 27.35 the photo starts to move (O2 plays) under the existing cyan blur. The print is O2's own first frame, so the
last print frame and the first O2 frame are the same picture: no frozen whip blur (the lens's fault), and the content is
large and still, so it reads (the lens showed a veiled figure at 330 px for ~0.4 s).
usage (GPU lock): python e07_photo_alive.py [t0 t1]
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X                                            # noqa: E402
import torch                                                 # noqa: E402
F, R, W, H, FPS, DEV = X.F, X.R, X.W, X.H, X.FPS, X.DEV

CUT = 27.35                    # V1 cut into O2 (S18), cyan blur starts ON it
N_CUT = int(round(CUT * FPS))  # 1641
T_POP = 25.95                  # flash + print on "Michael" (26.02); frame 1557
T_EXP = 27.00                  # straighten + grow into the cut
T_LAST = (N_CUT - 1) / FPS     # last print frame (27.3333) = full size
BAND = (370, 1470)
B = 34                         # paper border at full size (13 px at the small pose)
S0, C0, ROT0 = 0.38, (700.0, 1388.0), math.radians(-5.0)
PAPER = torch.tensor([0.965, 0.955, 0.93], device=DEV)[:, None, None]


def build():
    snap = X.engine_frame(N_CUT, transitions=False, captions=False)          # O2's own first frame, graded, banded
    pic = snap[:, BAND[0]:BAND[1], :]                                          # 1100 x 1080
    ph, pw = pic.shape[-2:]
    lay = torch.zeros(4, ph + 2 * B, pw + 2 * B, device=DEV)
    lay[:3] = PAPER; lay[3] = 1.0
    lay[:3, B:B + ph, B:B + pw] = pic
    edge = torch.zeros(1, ph + 2 * B, pw + 2 * B, device=DEV)                 # a hairline where picture meets paper
    edge[:, B - 2:B + ph + 2, B - 2:B + pw + 2] = 1; edge[:, B:B + ph, B:B + pw] = 0
    lay[:3] = lay[:3] * (1 - 0.18 * edge)
    lo = R.blur(lay, 1.1)                                                      # anti-aliased copy for the small pose
    picmask = torch.zeros(1, ph + 2 * B, pw + 2 * B, device=DEV); picmask[:, B:B + ph, B:B + pw] = 1
    return {'snap': snap, 'lay': lay, 'lo': lo, 'pic': picmask}


def pose(t):
    """(cx, cy, s, rot, opacity) of the print."""
    if t < T_POP:
        return (*C0, S0, ROT0, 0.0)
    u = (t - T_POP) / 0.24
    sp = X.lerp(0.86, 1.0, X.back_out(u, 1.25))
    rot = X.lerp(math.radians(-11.0), ROT0, X.ease_out(u))
    k = X.clamp01((t - T_POP) / 0.05)
    drift = X.ease_io((t - T_POP - 0.24) / (T_EXP - T_POP - 0.24))            # alive while it holds: +4 %, rot -5 -> -3.5 deg
    s = S0 * sp * (1 + 0.04 * drift)
    rot = rot + math.radians(1.5) * drift
    cx, cy = C0[0] - 6 * drift, C0[1] - 10 * drift
    if t >= T_EXP:
        w = X.ease_in((t - T_EXP) / (T_LAST - T_EXP), 2.2)
        s = X.lerp(s, 1.0, w)
        rot = X.lerp(rot, 0.0, w)
        cx, cy = X.lerp(cx, 540.0, w), X.lerp(cy, (BAND[0] + BAND[1]) / 2, w)
    return cx, cy, s, rot, k


def expand_w(t):
    return X.ease_in((t - T_EXP) / (T_LAST - T_EXP), 2.2) if t >= T_EXP else 0.0


def hook(A):
    def post_graphics(rr, img, t, n, layers):
        if not (T_POP - 1e-6 <= t and n < N_CUT):
            return img
        w = expand_w(t)
        if w > 0:                                                              # the room falls away as the print grows
            bg = R.fast_blur(img, 2 + 26 * w) * (1 - 0.55 * w)
            img = bg
            if w > 0.6:                                                        # ... into O2's own blurred twin (outside the band)
                m = X.clamp01((w - 0.6) / 0.4)
                img = img * (1 - m) + A['snap'] * m
        layer = A['lay'].clone()
        u = t - T_POP
        dev = math.exp(-u / 0.13)                                              # develops out of the flash (picture only)
        if dev > 0.01:
            layer[:3] = layer[:3] + (1 - layer[:3]) * A['pic'] * dev * layer[3:4]
        border = 1 - w                                                         # the paper fades as it becomes the frame
        if border < 1:
            pm = A['pic']
            layer = layer * (pm + (1 - pm) * border)
        lo = R.blur(layer, 1.1) if dev > 0.01 or border < 1 else A['lo']
        pre, a = X.place_mb(layer, pose, t, n=5, lo=lo)
        img = X.shadow(img, a, 10 + 20 * w, 16 + 20 * w, 18 + 20 * w, 0.55 * (1 - w))
        img = X.over(img, pre, a)
        if u < 0.16:                                                           # the flash's light spill around the print
            g = R.fast_blur(a, 40.0) * 0.55 * math.exp(-u / 0.05)
            img = img + (1 - img) * g.clamp(0, 1)
        return img
    return {'post_graphics': post_graphics}


def main():
    t0, t1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (24.9, 28.6)
    A = build()
    out = os.path.join(X.OUT, 'E07_photo_alive_%.2f-%.2f.mp4' % (t0, t1))
    sfx = [{'path': X.sfx_on('Analog Shutter.wav', hp=150), 't': T_POP, 'peak_db_under_voice': 9.0}]
    X.fxh.render_clip(t0, t1, out, hooks=hook(A), sfx=sfx)
    X.fxh.strip(out, int(round((25.85 - t0) * FPS)), int(round((27.45 - t0) * FPS)), out.replace('.mp4', '_strip.jpg'),
                w=162, cols=12, step=2, label_off=int(round(t0 * FPS)))


if __name__ == '__main__':
    main()
