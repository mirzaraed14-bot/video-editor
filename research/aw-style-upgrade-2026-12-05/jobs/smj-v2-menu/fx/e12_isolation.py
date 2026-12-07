"""E12 "IT'S JUST ME" ISOLATION SHRINK, Speed S13 (21.8833-23.9167) -> hard cut to the host reaction at 23.9167.

On "and it's just me" (23.20) the whole picture eases down to ~58 % into a rounded window (r 36 px, 2 px light edge, deep soft
shadow) floating in near-black (#050505 + a slight vignette), 0.45 s ease in-out, then holds small (a very slow extra drift
58 -> 57 %) until the cut. Captions (drawn after this hook) stay full-size on top. usage (GPU lock): python e12_isolation.py [t0 t1]
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X                                            # noqa: E402
import torch                                                 # noqa: E402
F, R, W, H, FPS, DEV = X.F, X.R, X.W, X.H, X.FPS, X.DEV

CUT = 23.916666666666668
N_CUT = int(round(CUT * FPS))
T0, DUR = 23.20, 0.45
S_END, RAD = 0.58, 36.0
C = (540.0, 960.0)


def smoother(u):
    u = X.clamp01(u)
    return u * u * u * (u * (6 * u - 15) + 10)


def pose(t):
    p = smoother((t - T0) / DUR)
    s = 1.0 - (1.0 - S_END) * p
    if t > T0 + DUR:
        s -= 0.010 * X.ease_io((t - T0 - DUR) / (CUT - T0 - DUR))
    return s, p


def rrect(s, r):
    """screen-space alpha + edge ring of the window (centre C, size s*W x s*H, corner radius r)."""
    hw, hh = s * W / 2, s * H / 2
    qx, qy = (X.XS + 0.5 - C[0]).abs() - (hw - r), (X.YS + 0.5 - C[1]).abs() - (hh - r)
    sdf = torch.sqrt(qx.clamp(min=0) ** 2 + qy.clamp(min=0) ** 2) + torch.minimum(torch.maximum(qx, qy), torch.zeros_like(qx)) - r
    a = (0.5 - sdf).clamp(0, 1)
    ring = (0.5 - sdf).clamp(0, 1) * (sdf + 2.5).clamp(0, 1)
    return a[None], ring[None]


def hook():
    yy, xx = (X.YS + 0.5 - H / 2) / (H / 2), (X.XS + 0.5 - W / 2) / (W / 2)
    bg = (0.020 - 0.010 * (xx ** 2 * 0.8 + yy ** 2 * 0.5)).clamp(min=0.008)[None].expand(3, -1, -1)
    def post_graphics(rr, img, t, n, layers):
        if t < T0 - 1e-6 or n >= N_CUT:
            return img
        sh = 0.5 / FPS
        ks = [i / 4 for i in range(5)] if abs(pose(t)[0] - pose(t - sh)[0]) > 0.002 else [0.0]
        P = A = RG = 0
        lay = torch.cat([img, torch.ones_like(img[:1])], 0)
        for f in ks:
            s, p = pose(t - sh * f)
            pre, _ = X.place(lay, C[0], C[1], s, 0.0)
            a, ring = rrect(s, RAD * X.ease_out(p * 4, 2))
            P = P + pre * a; A = A + a; RG = RG + ring
        P, A, RG = P / len(ks), A / len(ks), RG / len(ks)
        s, p = pose(t)
        out = bg
        out = X.shadow(out, A, 0, 34 * p, 46, 0.9 * min(1.0, p * 3))
        out = X.over(out, P, A)
        out = out + (torch.tensor([0.80, 0.83, 0.88], device=DEV)[:, None, None] - out) * RG * (0.50 * min(1.0, p * 2))
        return out
    return {'post_graphics': post_graphics}


def main():
    t0, t1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (21.7, 24.4)
    out = os.path.join(X.OUT, 'E12_isolation_%.2f-%.2f.mp4' % (t0, t1))
    wind = X.sfx_on(os.path.join(X.ROOT, 'projects', 'speed-bought-mom-a-house', 'build', 'sfx', 'cm_wind.wav'), hp=120, tail=0.85)
    tp = X.tonal_prominence(wind); print('tonal cm_wind (trimmed hp120) %.1f dB' % tp); assert tp <= 20
    sfx = [{'path': wind, 't': T0 - 0.02, 'peak_db_under_voice': 13.0, 'hp': 120}]
    X.fxh.render_clip(t0, t1, out, hooks=hook(), sfx=sfx)
    lab = int(round(t0 * FPS))
    X.fxh.strip(out, int(round((23.15 - t0) * FPS)), int(round((23.75 - t0) * FPS)), out.replace('.mp4', '_strip.jpg'), w=162, cols=12, step=2, label_off=lab)


if __name__ == '__main__':
    main()
