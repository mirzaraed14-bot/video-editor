"""E10 v2: face-ellipse mean luma, effect clip vs the effect-off render (work/e10/plain_*.mp4), same frame, frames 0-2 of each flash."""
import subprocess, numpy as np
src = open('fx/e10_paparazzi.py', encoding='utf-8').read()
ns = {}
exec(src[src.index('K = {'):src.index('CLIPS =')], {}, ns)
K, A, B = ns['K'], ns['A_FLASHES'], ns['B_FLASHES']
yy, xx = np.mgrid[0:1920, 0:1080]
def fr(clip, idx):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-vf', r'select=eq(n\,%d)' % idx, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3).astype(np.float32)
def em(im, e):
    cx, cy, rx, ry = e
    m = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
    l = 0.2126 * im[..., 0] + 0.7152 * im[..., 1] + 0.0722 * im[..., 2]
    return l[m].mean()
allw = []
for clip, plain, t0, FL in (('clips/E10a_paparazzi_19.60-22.20.mp4', 'work/e10/plain_a.mp4', 19.6, A), ('clips/E10b_paparazzi_27.20-29.30.mp4', 'work/e10/plain_b.mp4', 27.2, B)):
    base = int(round(t0 * 60)); res = []
    for (t, x, y, kd, p, db, ks) in FL:
        es = [e for k in ks for e in K[k]]
        for age in (0, 1, 2):
            n = int(round(t * 60)) - base + age
            a, b = fr(clip, n), fr(plain, n)
            w = max((em(a, e) / max(em(b, e), 1e-6) - 1) * 100 for e in es)
            res.append((n + base, kd, age, round(float(w), 1))); allw.append(w)
    print(clip.split('/')[-1], res)
print('worst face-luma change vs effect-off over all flash frames 0-2: %+.1f %%' % max(allw))
