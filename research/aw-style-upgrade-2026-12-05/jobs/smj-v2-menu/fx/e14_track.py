"""E14 head track (CPU, run with: uv run --with opencv-contrib-python-headless --with numpy --with pillow python -I e14_track.py)
CSRT on the clean O2 frames (work/e14_frames, from fxlib.engine_frame(n, transitions=False)); init on 1700, tracks both ways.
Writes work/e14_track.json {n: [x,y]} raw + smoothed (Gaussian sigma 3 frames) and a strip work/e14_track_strip.jpg."""
import json, os, sys
import numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); M = os.path.abspath(os.path.join(H, '..')); D = os.path.join(M, 'work', 'e14_frames')
N0, N1, NI = 1641, 1742, 1700
img = lambda n: cv2.imread(os.path.join(D, 'f%d.png' % n))
box0 = (360, 640, 170, 200)
tr = cv2.TrackerCSRT_create(); tr.init(img(NI), box0)
boxes = {NI: box0}
for n in range(NI + 1, N1 + 1):
    ok, b = tr.update(img(n)); boxes[n] = tuple(b) if ok else boxes[n - 1]
    if not ok: print('lost fwd', n)
tr = cv2.TrackerCSRT_create(); tr.init(img(NI), box0)
for n in range(NI - 1, N0 - 1, -1):
    ok, b = tr.update(img(n)); boxes[n] = tuple(b) if ok else boxes[n + 1]
    if not ok: print('lost bwd', n)
ns = list(range(N0, N1 + 1))
raw = np.array([[boxes[n][0] + boxes[n][2] / 2, boxes[n][1] + boxes[n][3] / 2] for n in ns])
sg = 3.0; k = np.exp(-0.5 * (np.arange(-9, 10) / sg) ** 2); k /= k.sum()
pad = np.pad(raw, ((9, 9), (0, 0)), mode='edge')
sm = np.stack([np.convolve(pad[:, i], k, mode='valid') for i in (0, 1)], 1)
json.dump({'raw': {str(n): [round(float(a), 1), round(float(b), 1)] for n, (a, b) in zip(ns, raw)},
           'smooth': {str(n): [round(float(a), 1), round(float(b), 1)] for n, (a, b) in zip(ns, sm)}},
          open(os.path.join(M, 'work', 'e14_track.json'), 'w'))
tiles = []
for n in ns[::6]:
    im = img(n).copy(); x, y, w, h = boxes[n]
    cv2.rectangle(im, (int(x), int(y)), (int(x + w), int(y + h)), (0, 255, 255), 4)
    cx, cy = sm[n - N0]; cv2.circle(im, (int(cx), int(cy)), 10, (0, 0, 255), -1)
    cv2.putText(im, str(n), (20, 440), cv2.FONT_HERSHEY_SIMPLEX, 2.5, (0, 255, 255), 6)
    tiles.append(cv2.resize(im[350:1550], (240, 267)))
rows = [np.hstack(tiles[i:i + 9] + [np.zeros_like(tiles[0])] * (9 - len(tiles[i:i + 9]))) for i in range(0, len(tiles), 9)]
cv2.imwrite(os.path.join(M, 'work', 'e14_track_strip.jpg'), np.vstack(rows))
print('raw x range %.0f-%.0f y %.0f-%.0f ; max smooth-raw dev %.1f' % (raw[:, 0].min(), raw[:, 0].max(), raw[:, 1].min(), raw[:, 1].max(), np.abs(raw - sm).max()))
