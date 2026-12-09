"""window_proof.py <src> <t0> <t1>: frame-by-frame proof that ET's photo card and captions stay out of the y0-1000 window.
Decodes every frame of t0-t1 at full size (gray, rows 0-1100) and reports per frame:
  card_top = the first row >= 900 where 50 %+ of x100-980 is bright (>225) or a strong horizontal edge spans 50 %+ of the width;
  win_rows_changed = whether rows 900-1000 carry a sharp straight horizontal edge (a card border) that the no-card frames do not."""
import subprocess, sys, numpy as np
src, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
W, H = 1080, 1100
cmd = ['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-i', src, '-t', f'{t1 - t0:.3f}',
       '-vf', 'crop=1080:1100:0:0', '-f', 'rawvideo', '-pix_fmt', 'gray', '-']
raw = subprocess.run(cmd, capture_output=True).stdout
n = len(raw) // (W * H)
fr = np.frombuffer(raw[: n * W * H], np.uint8).reshape(n, H, W).astype(np.int16)
fps = 30000 / 1001
rows = []
for i in range(n):
    f = fr[i]
    bright = (f[:, 100:980] > 225).mean(axis=1)            # share of bright pixels per row
    edge = np.abs(np.diff(f[:, 100:980], axis=0)) > 60     # vertical step between rows
    edge_share = edge.mean(axis=1)                          # share of the row width with a step
    cand = [y for y in range(880, H - 1) if bright[y] > 0.5 or edge_share[y] > 0.5]
    top = cand[0] if cand else None
    win_bright = int((f[900:1000, :] > 235).sum())
    win_edge = float(edge_share[900:1000].max())
    rows.append((t0 + i / fps, top, win_bright, win_edge))
tops = [r[1] for r in rows if r[1] is not None]
print(f'frames={n}  t={t0:.2f}-{t1:.2f}')
print('min card/caption top row found (>=880):', min(tops) if tops else 'none')
print('max straight-edge share inside y900-1000:', round(max(r[3] for r in rows), 3))
print('max bright(>235) pixel count inside y900-1000:', max(r[2] for r in rows))
first = next((r for r in rows if r[1] is not None), None)
last = [r for r in rows if r[1] is not None and r[1] < 1100]
print('first frame with a top row:', first and (round(first[0], 3), first[1]))
print('last frame with a top row < 1100:', last and (round(last[-1][0], 3), last[-1][1]))
for r in rows[::15]:
    print(f'  t={r[0]:7.3f} top={r[1]} win_bright={r[2]} win_edge={r[3]:.3f}')
