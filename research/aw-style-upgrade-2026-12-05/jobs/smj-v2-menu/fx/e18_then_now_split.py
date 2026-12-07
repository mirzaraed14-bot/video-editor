"""E18 THEN-vs-NOW STACKED SPLIT on Sharpe's "hundreds and hundreds of thousands of people" (29.05 -> the end, 32.117).

Reference (Instagram pass 2, IG-REFS.md): @talk_hollywood_ DScv7wRDEcL, 35.1m views: Costner NOW on top as one continuous clip,
Whitney's archive cutting underneath, a hard seam with the caption sitting on it. Ours: Sharpe NOW on top (his own three shots
and push-ins, untouched), the 2003 Berlin walk carrying on underneath from exactly where O2 cuts away (src 61.73), then the
archive's own cut to the press / fan crowd (src 64.06 -> Short 31.38).
House rules (AW README § 13 + his 2026-10-12 split rule): the seam is the base caption y (1090, measured: caption rows 1070-1110)
with a white separator line on it, so the captions already sit on the line; each panel framed on its own; one push per panel.
Order: built in the transitions slot (after the grade and the zoom, before the labels and captions). The base transitions
(peach 29.05, cyan 30.7) act on Sharpe's panel only, so the archive panel never jumps. Sharpe's name label (29.15-30.65)
is moved into his own panel (y0 1262 -> 910) so it never sits on Michael's crowd. No extra SFX: the split arrives ON the
existing 29.05 transition sound (timeline sfx_transitions).
usage (GPU lock): python e18_then_now_split.py [t0 t1]
"""
import math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X                                            # noqa: E402
import numpy as np                                           # noqa: E402
import torch                                                 # noqa: E402
F, R, W, H, FPS, DEV = X.F, X.R, X.W, X.H, X.FPS, X.DEV
XS = X.XS

SEAM = 1090                                                  # base caption centre y
PH = H - SEAM                                                # panel height 830
T0, T_END = 29.05, 32.1167
MEZZ = os.path.join(X.ROOT, 'projects', 'speed-mj-cant-go-shopping', 'seq_src', 'smj_o2_lwmj11_56-65_v1.mov')   # t0 = src 56.0, 50 fps
MZ0 = 5.73                                                   # mezz time at T0 (src 61.73, where O2 leaves off)
MZ_CUT = (8.03, 8.06)                                        # the archive's own cut (2-frame mix): jump straight to 8.06
SX0, SW = 241, 1405                                          # source window x 241..1646 (clear of the left hand blur), 1.30:1 = panel
FOCUS = (469.0, 307.0)                                       # Michael's head in panel px (src ~850, ~400), the push pivot
PUSH = 0.04                                                  # one slow push per panel over the whole split
LT_Y0 = 910                                                  # label: name ~954, relation ~1028, ends ~1045 (caption top 1070)
O2_T = 28.5                                                  # grade O2's look: its shot, saturation and temperature


def load_panel():
    """the archive window, decoded once at panel size (1080 x 830), 50 fps, mezz 5.70 .. 8.86."""
    a0, dur = 5.70, 3.16
    cmd = ['ffmpeg', '-v', 'error', '-ss', '%.3f' % a0, '-i', MEZZ, '-t', '%.3f' % dur,
           '-vf', 'crop=%d:1080:%d:0,scale=%d:%d:flags=lanczos' % (SW, SX0, W, PH), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, PH, W, 3)
    return a0, fr


def panel_at(P, t):
    a0, fr = P
    mz = MZ0 + (t - T0)
    if MZ_CUT[0] < mz < MZ_CUT[1]:
        mz = MZ_CUT[1]
    i = min(len(fr) - 1, max(0, int(round((mz - a0) * 50))))
    x = torch.tensor(fr[i], device=DEV, dtype=torch.float32).permute(2, 0, 1) / 255
    z = 1 + PUSH * X.ease_io(X.clamp01((t - T0) / (T_END - T0)))             # one slow push about Michael
    gx = (torch.arange(W, device=DEV, dtype=torch.float32) + 0.5 - FOCUS[0]) / z + FOCUS[0]
    gy = (torch.arange(PH, device=DEV, dtype=torch.float32) + 0.5 - FOCUS[1]) / z + FOCUS[1]
    grid = torch.stack([(gx[None, :].expand(PH, W) / W) * 2 - 1, (gy[:, None].expand(PH, W) / PH) * 2 - 1], -1)[None]
    return torch.nn.functional.grid_sample(x[None], grid, mode='bilinear', padding_mode='border', align_corners=False)[0]


def hooks(P, box):
    def pre_grade(rr, x, t, n, sh):                          # only to hold the renderer for the transitions slot
        box['rr'] = rr
        return x

    def transitions(x, t, orig):
        xt = orig(x, t)
        if not (T0 <= t < T_END + 0.02):
            return xt
        rr = box['rr']
        arch = torch.zeros(3, H, W, device=DEV)
        arch[:, SEAM:] = panel_at(P, t)
        sh = F.shot_at(O2_T)
        arch = F.grade(rr.grade, arch, F.saturation(O2_T), sh)                  # O2's own grade on the archive panel
        arch = F.warmth(arch, F.temperature(O2_T))
        out = torch.cat([xt[:, :SEAM], arch[:, SEAM:]], 1)
        if 'line' not in box:
            F.bars(rr, torch.zeros(3, H, W, device=DEV), (SEAM,))
            box['line'] = F._BARS[(SEAM,)]
        pre, al = box['line']
        half = 600.0 * X.ease_out((t - T0) / 0.25, 3.0)                       # the line draws out from the centre, 0.25 s
        m = ((half + 28.0 - (XS + 0.5 - 540).abs()) / 28.0).clamp(0, 1)[None]
        return pre * m + out * (1 - al * m)
    return {'pre_grade': pre_grade, 'transitions': transitions}


def main():
    t0, t1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (28.6, 32.1167)
    for c in F.TL.get('lower_thirds', []):                   # Sharpe's label into his own panel for this render only
        if c['name'] == 'SHANNON SHARPE':
            c['y0'] = LT_Y0
    P = load_panel()
    out = os.path.join(X.OUT, 'E18_then_now_split_%.2f-%.2f.mp4' % (t0, t1))
    X.fxh.render_clip(t0, t1, out, hooks=hooks(P, {}), sfx=[])
    n0 = int(round(t0 * FPS))
    X.fxh.strip(out, int(round((29.00 - t0) * FPS)), int(round((29.45 - t0) * FPS)), out.replace('.mp4', '_strip_in.jpg'),
                w=162, cols=14, step=2, label_off=n0)
    X.fxh.strip(out, int(round((29.4 - t0) * FPS)), int(round((32.10 - t0) * FPS)), out.replace('.mp4', '_strip_hold.jpg'),
                w=162, cols=14, step=12, label_off=n0)


if __name__ == '__main__':
    main()
