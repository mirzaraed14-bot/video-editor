#!/usr/bin/env python3
"""standing_frames.py <file> [file ...]: count single frames that freeze while the picture is moving.

Topaz can repeat a frame inside a moving shot; jitter_all and step_even miss it (Humble v4, 22 Dec 2026).
For every frame: how much the picture changed since the frame before (grey, 270x480), against the usual change
of the four steps either side. STANDING = under 35 % of that, while the picture around it clearly moves (over 0.8 grey levels).
Cuts are skipped. Works on a finished master (a slow zoom hides some, so also run it on the job's stageT file).
Prints runs that repeat in a rhythm too: footage slower than 60 fps that was never smoothed shows up as many hits.
"""
import subprocess, sys
import numpy as np
W, H = 270, 480
def diffs(f):
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-an', '-vf', f'scale={W}:{H}:flags=area,format=gray',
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
    d = diffs(f); hit = []
    for i in range(5, len(d) - 5):
        n = np.r_[d[i-4:i], d[i+1:i+5]]
        if n.max() > 6 * max(np.median(n), .5): continue          # a cut or flash beside it
        m = np.median(n)
        if m > 0.8 and d[i] < 0.35 * m: hit.append((i, d[i], m))
    print(f.replace('\\', '/').split('/')[-1], 'frames', len(d), 'STANDING', len(hit))
    print('   ', ' '.join(f'{i}({a:.1f}/{m:.1f})' for i, a, m in hit[:60]))
