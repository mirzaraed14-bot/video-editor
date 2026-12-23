#!/usr/bin/env python3
"""block_burst.py <old master> <new master>: find short bursts where the new picture breaks into blocks or blobs.

Low-bitrate footage breaks into blocks in fast moves. A real frame shows them; the old Topaz pass had hidden them
(Speed teacher v8, 28.3-28.6 s, 22 Dec 2026: seen by nobody until it was looked at full size).
Measure: colour (Cb + Cr) of the talking band, 8x8 px blocks at 540 px wide; how blotchy the colour is from block to block in the
new file minus the same in the old file, frame by frame. BURST = that difference stands out from its own usual level in the
surrounding 2 seconds (over 3 robust sigmas and over 0.10), for 3 frames or more. Cuts and light leaks also hit: LOOK at every hit full size.
"""
import subprocess, sys
import numpy as np
from concurrent.futures import ThreadPoolExecutor
W, H = 270, 152
def blotch(f):
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-an', '-vf', 'crop=iw:608:0:656,scale=540:304:flags=area,format=yuv420p',
                          '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE); o = []; n = 540*304*3//2
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        c = np.frombuffer(b, np.uint8)[540*304:].reshape(2, H, W).astype(np.float32)
        o.append(float(np.abs(np.diff(c, axis=1)).mean() + np.abs(np.diff(c, axis=2)).mean()))
    return np.array(o)
with ThreadPoolExecutor(2) as ex: a, b = ex.map(blotch, sys.argv[1:3])
n = min(len(a), len(b)); r = b[:n] - a[:n]
med = np.array([np.median(r[max(0, i-60):i+61]) for i in range(n)]); dev = r - med
mad = np.array([np.median(np.abs(dev[max(0, i-60):i+61])) for i in range(n)]) * 1.48 + .01
hit = np.where((dev > 3 * mad) & (dev > .10))[0]; runs = []
for i in hit:
    if runs and i - runs[-1][1] <= 4: runs[-1][1] = i
    else: runs.append([i, i])
runs = [x for x in runs if x[1] - x[0] >= 2]
print(sys.argv[2].replace('\\', '/').split('/')[-1], 'frames', n, 'bursts', len(runs))
for s, e in runs: print(f'    {s}-{e} ({s/60:.2f}-{e/60:.2f} s) +{dev[s:e+1].max():.2f}, usual spread {np.median(mad[s:e+1]):.2f}')
if len(sys.argv) > 3:
    q, w = map(int, sys.argv[3].split('-')); print('    dev', ' '.join(f'{v:.2f}' for v in dev[q:w:2]))
