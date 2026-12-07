"""E17 LIGHT-LEAK BRIDGE, archive -> present: the sepia fan crowd (S12, Michael 2003 "they want autographs") into Speed in
his hotel-room line (S13) at the cut 21.8833, replacing the purple dip there.

Rebuilt from Bolt Motivation Pfxp6mysc90 (21.9M) at 49.45-49.87 s, measured at 60 fps: a lavender-white horizontal streak
enters (4 f), a warm orange flare rises from one edge (2 f), the frame goes near-white through yellow/orange bands (5 f),
full white (6 f, the cut is under it), the next shot appears tinted with an orange leak across its top corner (8 f), clean
by +25 f (0.42 s). Here the full white stays on the OUTGOING archive only (his rule: nothing washes a face); on Speed the
leak is kept to the frame's edges, away from his face, and decays in 0.30 s.
usage (GPU lock): python e17_light_leak.py [t0 t1]
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X                                            # noqa: E402
import torch                                                 # noqa: E402
F, R, W, H, FPS, DEV = X.F, X.R, X.W, X.H, X.FPS, X.DEV
XS, YS = X.XS, X.YS

C = 21.883333333                 # V1 cut S12 -> S13 (purple dip today)
PRE, POST = 0.30, 0.34
# variant switch (default 1.0 = the original E17, unchanged): scales the outgoing white-out peak (wh) so a fan's face keeps
# its features. E17_WHITE_CAP unset -> original clip name; set -> E17b_light_leak_capped_*.mp4. E17_OUT overrides the path.
WHITE_CAP = float(os.environ.get('E17_WHITE_CAP', '1.0'))
FACE = (600.0, 560.0, 250.0, 350.0)  # Speed's face ellipse on S13 (cx, cy, rx, ry), measured on the v2 sheet
LAV = torch.tensor([0.86, 0.82, 1.00], device=DEV)[:, None, None]
ORA = torch.tensor([1.00, 0.52, 0.16], device=DEV)[:, None, None]
YEL = torch.tensor([1.00, 0.86, 0.42], device=DEV)[:, None, None]
MAG = torch.tensor([1.00, 0.42, 0.72], device=DEV)[:, None, None]


def band(y0, half):
    """a broad, flat-topped horizontal band (super-Gaussian), like Bolt's scanned film-leak bands (not a thin line)."""
    return torch.exp(-((YS + 0.5 - y0) / half) ** 4)[None]


def g(x0, y0, sx, sy):
    return torch.exp(-((XS + 0.5 - x0) ** 2) / (2 * sx * sx) - ((YS + 0.5 - y0) ** 2) / (2 * sy * sy))[None]


def screen(img, L):
    return 1 - (1 - img) * (1 - L.clamp(0, 1))


def leak(img, t):
    u = t - C                                                  # seconds from the cut
    if u < 0:                                                  # ---- outgoing archive: streak -> flare -> white
        p = (u + PRE) / PRE                                    # 0 .. 1
        st = X.ease_out(p / 0.30) * (1 - X.clamp01((p - 0.75) / 0.25) * 0.3)
        sweep = X.lerp(-300, 1500, X.ease_io(p))               # the streak's bright end travels across
        hx = 0.55 + 0.45 * torch.exp(-((XS + 0.5 - sweep) ** 2) / (2 * 640.0 ** 2))[None]
        L = LAV * (band(470, 62) * 0.80 + band(1290, 84) * 0.66) * hx * st
        fl = X.ease_in(X.clamp01((p - 0.25) / 0.55), 1.6)      # the warm flare rises from the left edge
        L = L + (ORA * g(-120 + 380 * fl, 820, 420, 760) * 1.25 + YEL * g(140 + 260 * fl, 520, 360, 420) * 0.9) * fl
        wh = X.ease_in(X.clamp01((p - 0.55) / 0.45), 2.0)      # ... to near-white ON the cut
        img = screen(img, L * WHITE_CAP)                       # cap scales the leak light AND the white-out peak (1.0 = original)
        wh = wh * WHITE_CAP
        return img * (1 - 0.92 * wh) + 0.98 * wh
    p = u / POST                                               # ---- incoming Speed: a hard cut OUT of the white (no veil over
    # him: a veil with a face mask showed a dark oval around his head, v2 strip 1313-1314); the warm leak stays on the frame
    # edges under a broad, edge-free Gaussian guard (no visible oval), decaying in 0.34 s
    d2 = ((XS + 0.5 - FACE[0]) / 360.0) ** 2 + ((YS + 0.5 - FACE[1]) / 480.0) ** 2
    keep = (1 - 0.9 * torch.exp(-d2 / 2.0))[None]
    k = (1 - X.ease_out(p, 2.2))
    L = (ORA * g(1180 - 120 * p, -60 + 90 * p, 430, 520) * 1.15 + YEL * g(980, 120, 300, 300) * 0.7
         + ORA * g(-80, 1700, 380, 420) * 0.55 + MAG * g(540, 1640, 900, 420) * 0.40 * math.exp(-u / 0.07)) * k * keep
    return screen(img, L)


def hook():
    def transitions(img, t, orig):
        if C - PRE <= t < C + POST:
            return leak(img, t)
        return orig(img, t)
    return {'transitions': transitions}


def main():
    t0, t1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (20.9, 22.9)
    out = os.path.join(X.OUT, 'E17_light_leak_%.2f-%.2f.mp4' % (t0, t1))
    if 'E17_WHITE_CAP' in os.environ:
        out = os.path.join(X.OUT, 'E17b_light_leak_capped_%.2f-%.2f.mp4' % (t0, t1))
    if os.environ.get('E17_OUT'):
        out = os.environ['E17_OUT']
    sfx = []
    for name in ('Film Burn Transition.wav', 'Embers Transition.wav'):
        p = X.sfx_on(os.path.join(X.SFX, name), hp=120)
        print('tonal', name, '%.1f dB' % X.tonal_prominence(p))
    sfx.append({'path': X.sfx_on(os.path.join(X.SFX, 'Film Burn Transition.wav'), hp=120), 't': C - 0.28, 'peak_db_under_voice': 12.0})
    X.fxh.render_clip(t0, t1, out, hooks=hook(), sfx=sfx)
    n0 = int(round(t0 * FPS))
    X.fxh.strip(out, int(round((C - 0.35) * FPS)) - n0, int(round((C + 0.40) * FPS)) - n0, out.replace('.mp4', '_strip.jpg'),
                w=162, cols=12, step=1, label_off=n0)
    # face-skin check: mean luma in the face ellipse core, cut frame .. +6 vs +40
    import subprocess, numpy as np
    for k in (0, 1, 2, 3, 6, 12, 40):
        n = int(round(C * FPS)) + k - n0
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', out, '-vf', "select=eq(n\\,%d),crop=260:300:470:420" % n, '-frames:v', '1',
                              '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
        print('face luma +%2d f: %.1f' % (k, np.frombuffer(raw, np.uint8).mean() if raw else -1))


if __name__ == '__main__':
    main()
