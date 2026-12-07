"""E05 EYE-LINE MATCH CUT, Speed (S06) -> Michael (S07) at 7.5333, window 6.5-8.8.
Replaces the purple dip with an 8-frame (448..455) eye-locked dissolve: both faces' pupils sit on ONE shared eye line that
travels from Speed's eye line to Michael's (half-way at the cut), a smooth crossfade, a light radial zoom blur about the eyes.
Missing sides are frozen taps of the pre-transition image (n=452 before the cut, n=451 after). No exposure change.
usage (GPU lock): python e05_match_cut.py [t0 t1]
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X                                            # noqa: E402
import torch                                                 # noqa: E402
F, R, W, H, FPS, DEV = X.F, X.R, X.W, X.H, X.FPS, X.DEV

CUT = 452 / FPS
N0, N1 = 448, 456                                            # window frames 448..455
# pupil centres read from full-res crops (+-3 px): (image-left eye, image-right eye)
EYES_S = (complex(326, 587), complex(579, 594))              # Speed, n=451
EYES_M = (complex(420, 623), complex(693, 643))              # Michael, n=452
PURPLE = (CUT - 0.333, CUT + 0.267)


def tap(n):
    """the image at the transitions() point of frame n (zoom + grade + grain done, nothing after)."""
    rr = X.fxh.renderer(); layers = F.zoom_layers(); got = []
    orig = F.transitions
    F.transitions = lambda img, t: (got.append(img.clone()), img)[1]
    try:
        with torch.no_grad():
            F.frame(rr, X.stage_frame(n), None, n, layers)
    finally:
        F.transitions = orig
    return got[0]


def lerp_eyes(a, b, g):
    """interpolate an eye pair (centre, angle, length) geometrically."""
    ca, cb = (a[0] + a[1]) / 2, (b[0] + b[1]) / 2
    va, vb = a[1] - a[0], b[1] - b[0]
    c = ca + (cb - ca) * g
    ang = math.atan2(va.imag, va.real); angb = math.atan2(vb.imag, vb.real)
    ln = abs(va) * (abs(vb) / abs(va)) ** g
    th = ang + (angb - ang) * g
    v = complex(math.cos(th), math.sin(th)) * ln
    return (c - v / 2, c + v / 2)


def warp(img, a, b):
    """similarity that carries eye pair a (source) onto eye pair b (screen). edges replicate."""
    w = (a[1] - a[0]) / (b[1] - b[0])
    z = torch.complex(XS_ + 0.5, YS_ + 0.5)
    zs = a[0] + (z - b[0]) * w
    u = (zs.real - 0.5).clamp(0, W - 1); v = (zs.imag - 0.5).clamp(0, H - 1)
    return R.sample(img, u, v)


XS_, YS_ = X.XS, X.YS


def zoom_blur(img, cx, cy, amt, n=7):
    if amt < 1e-4:
        return img
    acc = 0
    for i in range(n):
        sc = 1 + amt * i / (n - 1)
        u = (cx + (XS_ + 0.5 - cx) / sc - 0.5).clamp(0, W - 1); v = (cy + (YS_ + 0.5 - cy) / sc - 0.5).clamp(0, H - 1)
        acc = acc + R.sample(img, u, v)
    return acc / n


def hook(A):
    def transitions(x, t, orig):
        if not (PURPLE[0] <= t < PURPLE[1]):
            return orig(x, t)
        n = int(round(t * FPS))
        if not (N0 <= n < N1):
            return x                                          # the old dip is gone; plain picture outside the 8 frames
        sp = x if n < 452 else A['s']
        mj = A['m'] if n < 452 else x
        s = (n - N0 + 0.5) / (N1 - N0)
        g = X.ease_io(s)
        P = lerp_eyes(EYES_S, EYES_M, g)
        a_sp, a_mj = warp(sp, EYES_S, P), warp(mj, EYES_M, P)
        al = X.ease_io(X.ease_io(s))                          # smooth crossfade, centred on the cut
        out = a_sp * (1 - al) + a_mj * al
        c = (P[0] + P[1]) / 2
        return zoom_blur(out, c.real, c.imag, 0.016 * math.sin(math.pi * s))
    return {'transitions': transitions}


def main():
    t0, t1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (6.5, 8.8)
    A = {'s': tap(451), 'm': tap(452)}
    out = os.path.join(X.OUT, 'E05_match_cut_%.2f-%.2f.mp4' % (t0, t1))
    import numpy as np
    src = os.path.join(X.ROOT, 'projects', 'speed-bought-mom-a-house', 'build', 'sfx', 'cm_wind.wav')
    a = X.fxh._decode(src, af='highpass=f=150').mean(1)
    env = np.convolve(np.abs(a), np.ones(960) / 960, 'same'); crest = float(np.argmax(env)) / X.fxh.SR
    print('cm_wind crest at %.3f s, len %.2f s, tonal %.1f dB' % (crest, len(a) / X.fxh.SR, X.tonal_prominence(src)))
    sfx = [{'path': src, 't': CUT - crest, 'peak_db_under_voice': 14.0, 'hp': 150}]
    X.fxh.render_clip(t0, t1, out, hooks=hook(A), sfx=sfx)
    X.fxh.strip(out, int(round((444 / FPS - t0) * FPS)), int(round((460 / FPS - t0) * FPS)), out.replace('.mp4', '_strip.jpg'),
                w=216, cols=9, step=1, label_off=int(round(t0 * FPS)))


if __name__ == '__main__':
    main()
