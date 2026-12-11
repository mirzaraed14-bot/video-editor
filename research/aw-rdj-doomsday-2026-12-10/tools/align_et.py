# align_et.py: map every 0.5 s window of ET's cut (etF8xH7_YJg) onto the goop episode audio (rTeQVm19__4 chunks) by
# normalised cross-correlation, then group windows into constant-offset runs = ET's edit decision list in goop time.
# usage: uv run -q --with numpy --with scipy python -I tools/align_et.py <et.wav> <chunk.wav>:<chunk_start_s> [...]
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve
def rd(p):
    sr, x = wavfile.read(p); x = x.astype(np.float32)
    if x.ndim > 1: x = x.mean(1)
    return sr, x / (np.abs(x).max() + 1e-9)
sr, et = rd(sys.argv[1])
# stitch goop chunks onto one absolute timeline (seconds from episode start)
parts = []
for a in sys.argv[2:]:
    p, s0 = a.rsplit(':', 1); s, x = rd(p); assert s == sr; parts.append((float(s0), x))
t0 = min(s0 for s0, _ in parts); t1 = max(s0 + len(x) / sr for s0, x in parts)
g = np.zeros(int((t1 - t0) * sr) + 1, np.float32)
for s0, x in parts: i = int((s0 - t0) * sr); g[i:i + len(x)] = x
W, H = int(1.0 * sr), int(0.25 * sr)
cs = np.concatenate([[0.0], np.cumsum(g.astype(np.float64) ** 2)])
roll = np.sqrt(np.maximum(cs[W:] - cs[:-W], 1e-12))
rows = []
for i in range(0, len(et) - W, H):
    w = et[i:i + W]
    if np.sqrt((w ** 2).mean()) < 0.01: continue  # silence: no evidence
    w = w - w.mean(); c = fftconvolve(g, w[::-1], 'valid')
    e = roll[:len(c)] * np.linalg.norm(w) + 1e-9
    n = c / e; k = int(n.argmax())
    rows.append((i / sr, t0 + k / sr - i / sr, float(n[k])))
for t, off, sc in rows: print(f"ET {t:6.2f}  goop {t+off:8.3f}  offset {off:8.3f}  score {sc:.2f}")
