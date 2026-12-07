"""fxlib.py: shared helpers for the smj-v2-menu effect demos (built on tools/fxh.py, the job's own finish.py engine).

Everything here is a pure function of (frame tensor, time); nothing is written into the job folder.
"""
import math, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MENU = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(MENU, 'tools'))
import fxh                                                   # noqa: E402  (sets FINISH_TL, imports finish read-only)
import numpy as np                                           # noqa: E402
import torch                                                 # noqa: E402

F, R = fxh.F, fxh.R
W, H, FPS, DEV = F.W, F.H, F.FPS, F.DEV
XS, YS = F.XS, F.YS
ROOT = fxh.ROOT
SFX = os.path.join(ROOT, 'assets', 'sfx')
WORK = os.path.join(MENU, 'work')
OUT = os.path.join(MENU, 'clips')
os.makedirs(WORK, exist_ok=True); os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.join(WORK, 'sfx'), exist_ok=True)


# ------------------------------------------------------------------ easing
def clamp01(u):
    return min(max(u, 0.0), 1.0)


def ease_out(u, p=3.0):
    u = clamp01(u)
    return 1 - (1 - u) ** p


def ease_in(u, p=2.4):
    return clamp01(u) ** p


def ease_io(u):
    u = clamp01(u)
    return u * u * (3 - 2 * u)


def back_out(u, s=1.7):
    u = clamp01(u) - 1.0
    return 1.0 + (s + 1.0) * u ** 3 + s * u ** 2


def lerp(a, b, w):
    return a + (b - a) * w


# ------------------------------------------------------------------ frames
def stage_frame(n):
    """the staged source frame n (stageT.mov) as a [3,H,W] tensor."""
    b = next(fxh.read_window(fxh.STAGE, n, 1))
    return R.to_t(b)


def engine_frame(n, transitions=False, captions=False, src=None):
    """frame n through the job's own frame() (lens off), optionally without its transition and without captions."""
    rr = fxh.renderer()
    layers = F.zoom_layers()
    orig = F.transitions
    if not transitions:
        F.transitions = lambda img, t: img
    try:
        x = src if src is not None else stage_frame(n)
        cap = R.to_t(next(fxh.read_window(fxh.CAPS, n, 1))) if captions else None
        with torch.no_grad():
            return F.frame(rr, x, cap, n, layers)
    finally:
        F.transitions = orig


# ------------------------------------------------------------------ a free-size RGBA layer placed with a pose
def place(layer, cx, cy, s, rot, pad='zeros'):
    """layer = [4,h,w] premultiplied RGBA (any size). Its centre lands on screen (cx, cy), scaled s, rotated rot (rad).
    returns (pre [3,H,W], a [1,H,W])."""
    h, w = layer.shape[-2:]
    ex, ey = XS + 0.5 - cx, YS + 0.5 - cy
    c, sn = math.cos(-rot), math.sin(-rot)
    u = w / 2 + (c * ex - sn * ey) / s - 0.5
    v = h / 2 + (sn * ex + c * ey) / s - 0.5
    o = R.sample(layer, u, v, pad=pad)
    return o[:3], o[3:4]


def place_mb(layer, pose, t, n=5, lo=None):
    """motion blur (180-degree shutter): average of n poses over the frame's open shutter. pose(t) -> (cx, cy, s, rot, k).
    lo: an optional pre-filtered copy used when the scale is small (anti-aliasing)."""
    sh = 0.5 / FPS
    p0, p1 = pose(t), pose(t - sh)
    moving = abs(p0[0] - p1[0]) + abs(p0[1] - p1[1]) > 0.6 or abs(p0[2] - p1[2]) > 0.004 or abs(p0[3] - p1[3]) > 0.002
    ks = [0.0] if not moving else [i / (n - 1) for i in range(n)]
    P = A = 0
    for f in ks:
        cx, cy, s, rot, k = pose(t - sh * f)
        L = lo if (lo is not None and s < 0.62) else layer
        p, a = place(L, cx, cy, s, rot)
        P = P + p * k; A = A + a * k
    return P / len(ks), A / len(ks)


def over(img, pre, a):
    return pre + img * (1 - a)


def shadow(img, a, dx, dy, sigma, k):
    sa = torch.roll(a, shifts=(int(round(dy)), int(round(dx))), dims=(1, 2))
    sa = R.fast_blur(sa, sigma) * k
    return img * (1 - sa.clamp(0, 1))


def rgba_from_pil(im):
    arr = np.asarray(im.convert('RGBA'), np.float32) / 255
    t = torch.tensor(arr, device=DEV).permute(2, 0, 1)
    t[:3] *= t[3:4]
    return t.contiguous()


def lum(x):
    return 0.2126 * x[0] + 0.7152 * x[1] + 0.0722 * x[2]


# ------------------------------------------------------------------ sfx: trimmed to the attack so a cue lands on its time
def sfx_on(name, thresh_db=-30.0, hp=None, tail=None):
    """assets/sfx/<name> (or an absolute path) decoded, trimmed to its onset (first sample within thresh_db of its peak),
    optionally high-passed / cut to `tail` seconds with a 30 ms fade; written to work/sfx/<stem>_on.wav. Returns the path."""
    src = name if os.path.isabs(name) else os.path.join(SFX, name)
    stem = os.path.splitext(os.path.basename(src))[0].replace(' ', '_')
    out = os.path.join(WORK, 'sfx', '%s_on%s%s.wav' % (stem, '_hp%d' % hp if hp else '', '_t%g' % tail if tail else ''))
    if os.path.exists(out):
        return out
    a = fxh._decode(src, af=('highpass=f=%g' % hp) if hp else None)
    pk = np.abs(a).max()
    on = int(np.argmax(np.abs(a).max(1) > pk * 10 ** (thresh_db / 20)))
    on = max(0, on - int(0.004 * fxh.SR))
    a = a[on:]
    if tail:
        n = int(tail * fxh.SR); a = a[:n].copy(); f = int(0.03 * fxh.SR)
        a[-f:] *= np.linspace(1, 0, f)[:, None]
    a.astype(np.float32).tofile(out + '.f32')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(fxh.SR), '-ac', '2', '-i', out + '.f32', '-c:a', 'pcm_s24le', out], check=True)
    os.remove(out + '.f32')
    return out


def tonal_prominence(path):
    """memory feedback-premium-sfx test: max FFT bin above 1 kHz vs its +-40-bin neighbourhood (median), p90 over the loud
    frames. Accepted cinematic cues measured 8-19 dB; anything > 20 dB read 'goofy' (a neon tube, a narrow riser): reject."""
    a = fxh._decode(path).mean(1)
    n, hop = 4096, 1024
    if len(a) < n:
        a = np.pad(a, (0, n - len(a)))
    win = np.hanning(n)
    fr = np.array([a[i:i + n] * win for i in range(0, len(a) - n + 1, hop)])
    rms = np.sqrt((fr ** 2).mean(1)); loud = rms > rms.max() * 10 ** (-20 / 20)
    sp = 20 * np.log10(np.abs(np.fft.rfft(fr[loud], axis=1)) + 1e-9)
    k0 = int(1000 / (fxh.SR / n))
    vals = []
    for row in sp:
        seg = row[k0:]
        i = int(np.argmax(seg))
        lo, hi = max(0, i - 40), min(len(seg), i + 41)
        vals.append(seg[i] - np.median(seg[lo:hi]))
    return float(np.percentile(vals, 90)) if vals else 0.0
