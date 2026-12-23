#!/usr/bin/env python3
"""alternating_steps.py <file> [file ...]: find stretches where every second frame moves much less than its neighbour.

That is 30 fps footage at 60 fps whose made frames sit far from the middle, or are nearly copies: it reads as a stutter.
Works on grey differences in the middle band (y 640-1080 of 1920, captions left out). For each 12-frame window with real
movement: ratio = the smaller of (mean of odd steps, mean of even steps) / the larger. Even motion is near 1; under 0.55 is listed.
A ratio alone is not proof: confirm in pixels (phase correlation) and compare with the last version Affan saw.
"""
import subprocess, sys
import numpy as np
W, H = 270, 120
def diffs(f):
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-an', '-vf', f'crop=iw:ih*440/1920:0:ih*640/1920,scale={W}:{H}:flags=area,format=gray',
                          '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    prev, d = None, [0.0]
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H: break
        x = np.frombuffer(b, np.uint8).astype(np.int16)
        if prev is not None: d.append(float(np.abs(x - prev).mean()))
        prev = x
    return np.array(d)
for f in sys.argv[1:]:
    d = diffs(f); bad = []
    for i in range(1, len(d) - 12):
        w = d[i:i+12]
        if w.max() > 4 * np.median(w) + 2: continue
        a, b = w[::2].mean(), w[1::2].mean(); lo, hi = min(a, b), max(a, b)
        if hi > 1.5 and lo / hi < 0.55: bad.append((i, lo / hi, hi))
    runs = []
    for i, r, m in bad:
        if runs and i <= runs[-1][1] + 2: runs[-1][1] = i; runs[-1][2] = min(runs[-1][2], r); runs[-1][3] = max(runs[-1][3], m)
        else: runs.append([i, i, r, m])
    print(f.replace('\\', '/').split('/')[-1], 'frames', len(d), 'stretches', len(runs), 'frames in them', sum(b - a + 12 for a, b, _, _ in runs))
    for a, b, r, m in runs: print(f'    {a}-{b+11} ({a/60:.2f}-{(b+11)/60:.2f} s) ratio {r:.2f}, bigger step {m:.1f}')
