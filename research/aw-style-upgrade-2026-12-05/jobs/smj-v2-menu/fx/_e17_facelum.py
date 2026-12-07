"""E17b face-luma probe: mean luma inside the two fan face ellipses, clip vs work/e17/plain.mp4, same frame.
Fan faces (full-size plain frame ~1310): LEFT (150, 690, rx 105, ry 150), RIGHT (840, 200, rx 110, ry 150)."""
import subprocess, sys, numpy as np
yy, xx = np.mgrid[0:1920, 0:1080]
EL = {'L': (150, 690, 105, 150), 'R': (840, 200, 110, 150)}
def fr(clip, idx):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-vf', r'select=eq(n\,%d)' % idx, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3).astype(np.float32)
def em(im, e):
    cx, cy, rx, ry = e
    m = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
    return (0.2126 * im[..., 0] + 0.7152 * im[..., 1] + 0.0722 * im[..., 2])[m].mean()
if __name__ == '__main__':
    clips = sys.argv[1:]
    for n in range(1304, 1315):
        p = fr('work/e17/plain.mp4', n - 1254)
        row = ['%d' % n, 'plain L%.1f R%.1f' % (em(p, EL['L']), em(p, EL['R']))]
        for cc in clips:
            c, o = (cc.split('@') + ['1254'])[:2]
            a = fr(c, n - int(o))
            row.append('%s L%.1f R%.1f' % (c.split('/')[-1][:12], em(a, EL['L']), em(a, EL['R'])))
        print(' | '.join(row))
