"""E10 PAPARAZZI FLASH STROBE: real press-camera flashes going off in a crowd, two clips from one script.
  E10a  S12 (sepia archival fans, "crowd around you, they want autographs"), window 19.6-22.2, 9 flashes
  E10b  O2 (2003 Berlin mob, letterboxed band), window 27.2-29.3, 8 flashes, none before 27.55 (cyan blur clears), all inside the band
Each flash (drawn analytically on the GPU, screen-blended into the graded frame BEFORE the captions, so a caption is never touched):
  hot core (cool white, ~3 px + 7 px shoulder) + two Gaussian blooms (sigma 18 white, sigma 70 warm) + 4-6 tapering rays (30-160 px)
  + a local exposure lift (sigma 95 px, +16 % on frame 1, +10 % on frame 2). Peak on its first frame, exp decay tau 2.1 frames
  (0.035 s), lifetime 5 frames. Bursts: 2-3 flashes 0.07-0.10 s apart, then a 0.3-0.4 s gap. Positions are in dark crowd / body areas,
  picked clear of every face and of the caption line (y ~1040-1140).
SFX: one shutter click per flash, sliced from the library, a different pick per flash, 13-16 dB under the voice peak, hp 200 Hz.
usage (GPU lock): python e10_paparazzi.py [a|b]
"""
import math, os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X                                            # noqa: E402
import numpy as np                                           # noqa: E402
import torch                                                 # noqa: E402
F, R, W, H, FPS, DEV = X.F, X.R, X.W, X.H, X.FPS, X.DEV
TAU = 0.035 * FPS            # frames
LIFE = 5
MARG = 330

# rework 2 (coordinator): no star rays; fewer, bigger strobes: hot core + sigma 60/180 blooms + thin cool anamorphic streak + local lift
# (radius ~350, +25 % frame 1, +10 % frame 2, 0 by frame 4), plus "next to the lens" EDGE flashes (sigma 300, overexpose the edge for 1 frame).
# every effect term is multiplied by a soft face-protect mask (measured face ellipses, +25 %, feather 60 px).
# (t, x, y, kind, sfx pick, dB under voice, face-key list)   kind: 'src' in-scene strobe, 'edge' next to the lens
K = {  # face ellipses (cx, cy, rx, ry) in output px, measured by eye off the plain render at that frame
 1208: [(500, 390, 130, 170), (1030, 460, 70, 120)], 1227: [(680, 310, 120, 160)],
 1253: [(710, 140, 110, 180), (110, 610, 90, 140)], 1265: [(740, 130, 100, 140), (120, 600, 110, 150)],
 1287: [(790, 180, 110, 160), (150, 600, 110, 140)], 1297: [(840, 200, 120, 160), (150, 620, 120, 150)],
 1656: [(40, 660, 100, 130), (520, 700, 100, 120), (880, 680, 100, 130)],
 1680: [(150, 700, 100, 130), (480, 790, 90, 110), (920, 750, 100, 130)],
 1701: [(90, 670, 100, 120), (420, 780, 90, 110), (880, 670, 100, 120), (660, 750, 60, 70)],
 1710: [(110, 660, 110, 120), (500, 760, 90, 100), (880, 660, 100, 120)],
 1731: [(60, 600, 80, 100), (460, 810, 90, 90), (900, 660, 100, 120), (640, 720, 60, 70)]}
A_FLASHES = [(20.133, 1130, 1280, 'edge', 'cc0.048', 14.0, [1208]), (20.333, 240, 1370, 'src', 's5d', 15.0, [1208, 1227]),
             (20.883, 880, 1360, 'src', 'zen0.281', 14.5, [1253, 1265]), (20.967, 420, 1410, 'src', 'acs1', 14.0, [1253, 1265]),
             (21.45, -50, 1330, 'edge', 'cc1.654', 13.5, [1287]), (21.617, 800, 1380, 'src', 'zen1.515', 15.0, [1287, 1297])]
B_FLASHES = [(27.583, 150, 1290, 'src', 'cc6.508', 15.0, [1656]), (27.967, 1130, 1300, 'edge', 'ans5.589', 14.0, [1680, 1701]),
             (28.05, 700, 1340, 'src', 'cc9.588', 14.5, [1680, 1701]), (28.35, -50, 1250, 'edge', 'cc12.649', 13.5, [1701, 1710]),
             (28.483, 900, 1380, 'src', 's5d', 14.5, [1710, 1701]), (28.85, 300, 1400, 'src', 'acs1b', 14.0, [1731, 1710])]
CLIPS = {'a': (19.6, 22.2, A_FLASHES), 'b': (27.2, 29.3, B_FLASHES)}

# ------------------------------------------------------------------ sfx slices
SL = {'cc0.048': ('Camera Clicks.mp3', 0.048, 0.34), 'cc0.801': ('Camera Clicks.mp3', 0.801, 0.34), 'cc1.654': ('Camera Clicks.mp3', 1.654, 0.30),
      'cc2.165': ('Camera Clicks.mp3', 2.165, 0.30), 'cc6.508': ('Camera Clicks.mp3', 6.508, 0.30), 'cc9.588': ('Camera Clicks.mp3', 9.588, 0.30),
      'cc12.649': ('Camera Clicks.mp3', 12.649, 0.30), 's5d': ('Shutter 5Dm4.mp3', 0.079, 0.40), 'acs1': ('Analogue Camera Snap 1.wav', 0.241, 0.50),
      'acs1b': ('Analogue Camera Snap 1.wav', 1.097, 0.50), 'zen0.281': ('Shutter Zenit.mp3', 0.281, 0.55), 'zen1.515': ('Shutter Zenit.mp3', 1.515, 0.55),
      'ans2.983': ('Analog Shutter.wav', 2.983, 0.50), 'ans5.589': ('Analog Shutter.wav', 5.589, 0.50)}


def slice_sfx(key):
    nm, on, dur = SL[key]
    out = os.path.join(X.WORK, 'sfx', 'e10_%s.wav' % key)
    if os.path.exists(out):
        return out
    a = X.fxh._decode(os.path.join(X.SFX, nm))
    i0 = max(0, int((on - 0.003) * X.fxh.SR)); n = int(dur * X.fxh.SR)
    s = a[i0:i0 + n].copy(); f = int(0.04 * X.fxh.SR)
    s[-f:] *= np.linspace(1, 0, f)[:, None]
    s.astype(np.float32).tofile(out + '.f32')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(X.fxh.SR), '-ac', '2', '-i', out + '.f32', '-c:a', 'pcm_s24le', out], check=True)
    os.remove(out + '.f32')
    return out


# ------------------------------------------------------------------ the flash
COOL = (0.93, 0.97, 1.0); WHITE = (0.98, 0.985, 1.0); WARM = (1.0, 0.86, 0.66)
LOG = []


def make_flash(t, x, y, kind, faces, seed):
    rng = random.Random(seed)
    return {'n0': int(round(t * FPS)), 'x': float(x), 'y': float(y), 'kind': kind, 'faces': faces,
            'I': rng.uniform(0.95, 1.05), 'core': rng.uniform(5.0, 8.0), 'L': rng.uniform(300, 600)}


def col(c):
    return torch.tensor(c, device=DEV, dtype=torch.float32)[:, None, None]


def face_protect(faces, x0, y0, x1, y1):
    """[1,h,w] weight 1 = free, 0 = on a face: measured ellipses +25 %, soft edge 60 px (2 px inside it is 0)."""
    xs = (torch.arange(x0, x1, device=DEV, dtype=torch.float32) + 0.5)[None, :]
    ys = (torch.arange(y0, y1, device=DEV, dtype=torch.float32) + 0.5)[:, None]
    wf = torch.zeros(y1 - y0, x1 - x0, device=DEV)
    for cx, cy, rx, ry in faces:
        rx, ry = rx * 1.25, ry * 1.25
        d = (torch.sqrt(((xs - cx) / rx) ** 2 + ((ys - cy) / ry) ** 2) - 1.0) * 0.5 * (rx + ry)
        u = (d / 60.0).clamp(0, 1)
        wf = torch.maximum(wf, 1 - u * u * (3 - 2 * u))
    return (1 - wf)[None]


def apply_flash(img, f, a, y_floor=None):
    """img [3,H,W] -> screen-blended flash at age a (frames, 0 = peak), face-protected; with y_floor, nothing lands on or
    below that row (E10b: the letterbox band's bottom line, so no light spills onto the dark area outside the picture)."""
    edge = f['kind'] == 'edge'
    tau = 1.4 if edge else 1.9
    amp = math.exp(-a / tau) * f['I']
    M = 760 if edge else 540
    x0, x1 = max(0, int(f['x'] - M)), min(W, int(f['x'] + M)); y0, y1 = max(0, int(f['y'] - M)), min(H, int(f['y'] + M))
    xs = (torch.arange(x0, x1, device=DEV, dtype=torch.float32) + 0.5)[None, :] - f['x']
    ys = (torch.arange(y0, y1, device=DEV, dtype=torch.float32) + 0.5)[:, None] - f['y']
    r2 = xs * xs + ys * ys
    g = lambda s: torch.exp(-r2 / (2 * s * s))
    prot = face_protect(f['faces'], x0, y0, x1, y1)
    if y_floor is not None:                                                    # 6 px feather ending 2 px above the line
        yabs = torch.arange(y0, y1, device=DEV, dtype=torch.float32)[None, :, None] + 0.5
        prot = prot * ((y_floor - 2.0 - yabs) / 6.0).clamp(0, 1)
    if edge:
        light = amp * (col(WHITE) * g(300.0)[None] * 0.95 + col(WARM) * g(120.0)[None] * 0.35)
        strk = torch.exp(-ys * ys / (2 * 2.0 ** 2)) * torch.exp(-(xs.abs() / 300.0) ** 1.6)
        light = light + amp * col(COOL) * strk[None] * 0.35
        lift = {0: 0.30, 1: 0.12, 2: 0.04}.get(a, 0.0) * f['I'] * g(260.0)[None]
    else:
        rc = f['core']                                                         # hot core, a 10-16 px disc
        disc = ((rc + 1.5 - torch.sqrt(r2)) / 3.0).clamp(0, 1)
        core = disc + 0.5 * g(rc * 0.9)
        b1, b2 = g(60.0), g(180.0)
        L = f['L'] * (0.6 + 0.4 * math.exp(-a / tau))
        sy = 1.4 + xs.abs() * 0.004
        strk = torch.exp(-ys * ys / (2 * sy * sy)) * torch.exp(-(xs.abs() / (0.5 * L)) ** 1.6 * 3.0)
        light = amp * (col(COOL) * core[None] * 1.1 + col(WHITE) * b1[None] * 0.60 + col(WARM) * b2[None] * 0.34 + col(COOL) * strk[None] * 0.50)
        lift = {0: 0.25, 1: 0.10, 2: 0.03}.get(a, 0.0) * f['I'] * g(140.0)[None]
    win = img[:, y0:y1, x0:x1]
    win = win * (1 + lift * prot)
    win = 1 - (1 - win.clamp(0, 1)) * (1 - (light * prot).clamp(0, 0.985))
    out = img.clone(); out[:, y0:y1, x0:x1] = win
    return out


def ell_mean(img, e):
    cx, cy, rx, ry = e
    x0, x1, y0, y1 = int(cx - rx), int(cx + rx), int(cy - ry), int(cy + ry)
    x0, y0 = max(x0, 0), max(y0, 0)
    ys_, xs_ = torch.meshgrid(torch.arange(y0, min(y1, H), device=DEV), torch.arange(x0, min(x1, W), device=DEV), indexing='ij')
    m = (((xs_ - cx) / rx) ** 2 + ((ys_ - cy) / ry) ** 2 <= 1).float()
    return float((X.lum(img)[y0:y0 + m.shape[0], x0:x0 + m.shape[1]] * m).sum() / m.sum().clamp(min=1))


BAND = {'on': False, 'log': []}


def band_floor(img):
    """the top row of the letterbox band's bottom white line on this frame (the band grows during O2: y ~1510 -> 1545)."""
    rows = X.lum(img)[1350:1750, 100:980].mean(1)
    hit = torch.nonzero(rows > 0.70)                                          # the line reads 0.74 while the cyan blur clears
    return 1350.0 + float(hit[0]) if len(hit) else 1500.0                     # never unclipped: 1500 is above every measured line


def hook(flashes):
    LIFE = 4
    def post_graphics(rr, img, t, n, layers):
        yf = None
        if BAND['on'] and any(0 <= n - f['n0'] < LIFE for f in flashes):
            yf = band_floor(img); BAND['log'].append((n, yf))
        for f in flashes:
            a = n - f['n0']
            if 0 <= a < LIFE:
                before = img
                img = apply_flash(img, f, a, yf)
                if a <= 1:
                    es = f['faces']
                    worst = max((ell_mean(img, e) / max(ell_mean(before, e), 1e-6) - 1) * 100 for e in es)
                    LOG.append((f['n0'], a, round(worst, 2)))
        return img
    return {'post_graphics': post_graphics}


def build(key):
    t0, t1, spec = CLIPS[key]
    BAND['on'] = key == 'b'
    flashes = [make_flash(t, x, y, kd, [e for k in ks for e in K[k]], seed=int(t * 100) * 7 + i) for i, (t, x, y, kd, _, _, ks) in enumerate(spec)]
    sfx = []
    for f, (t, x, y, kd, pick, db, ks) in zip(flashes, spec):
        p = slice_sfx(pick)
        tp = X.tonal_prominence(p)
        print('sfx %-10s tonal %.1f dB (reject > 20)' % (pick, tp)); assert tp <= 20
        sfx.append({'path': p, 't': f['n0'] / FPS, 'peak_db_under_voice': db, 'hp': 200})
    out = os.path.join(X.OUT, 'E10%s_paparazzi_%.2f-%.2f.mp4' % (key, t0, t1))
    X.fxh.render_clip(t0, t1, out, hooks=hook(flashes), sfx=sfx)
    n_first = min(f['n0'] for f in flashes) - int(round(t0 * FPS))
    n_last = max(f['n0'] for f in flashes) - int(round(t0 * FPS)) + 4
    X.fxh.strip(out, max(0, n_first - 2), n_last + 1, out.replace('.mp4', '_strip.jpg'), w=162, cols=14, step=1, label_off=int(round(t0 * FPS)))
    print('flash frames:', [f['n0'] for f in flashes]); print('FACE LUMA vs effect-off (frame, age, worst %):', LOG)
    if BAND['on']:
        print('band floor per flash frame:', BAND['log'])


if __name__ == '__main__':
    for k in (sys.argv[1:] or ['a', 'b']):
        build(k)
