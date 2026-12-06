"""qa.py: the checks quoted in ADOPT.md § E, written to demos/work/qa.txt (silent: audio is decoded to numbers, never played).
  1. base picture = shipped v2: PSNR of the clean re-render vs outputs/...v2.mov on face shots (top 1080x800)
  2. AFTER and BEFORE start on the same frame: PSNR of after#10 vs before#9/#10/#11 (bottom band, captions included)
  3. loudness: integrated LUFS + sample peak, BEFORE vs AFTER, and the reel
  4. SFX level: (AFTER - BEFORE) aligned to the sample, 50 ms RMS at each cue vs the voice's loudest 50 ms within +-1 s
usage: python qa.py   (run from the research folder)"""
import os, re, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.abspath(os.path.join(HERE, '..'))
ROOT = os.path.abspath(os.path.join(D, '..', '..', '..'))
V2 = os.path.join(ROOT, 'projects', 'speed-bought-mom-a-house', 'outputs', 'speed-bought-mom-a-house.v2.mov')
W = os.path.join(D, 'work')
DEMOS = {'receipt': (3.0, [4.53, 5.80]), 'lens': (9.3, [10.08]), 'depth': (7.9, []), 'isolate': (23.0, [23.45]),
         'guess': (26.5, [27.62, 28.80]), 'reveal': (26.5, [27.62, 28.80])}
out = []


def ff(args):
    return subprocess.run(['ffmpeg', '-hide_banner', '-nostats'] + args, capture_output=True, text=True).stderr


def psnr(a_args, b_args, crop):
    e = ff(a_args + b_args + ['-filter_complex', '[0:v]%s,format=yuv420p[a];[1:v]%s,format=yuv420p[b];[a][b]psnr' % (crop, crop),
                              '-frames:v', '1', '-f', 'null', '-'])
    m = re.search(r'average:([0-9.inf]+)', e)
    return m.group(1) if m else '?'


def dec(p):
    x = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).astype(np.float64)


out.append('# qa.txt (demos/tools/qa.py), 5 Dec 2026')
out.append('## 1. clean re-render vs shipped v2, face shots, top 1080x800 (dB PSNR)')
for t in (5.0, 8.9, 10.5, 13.0, 24.0, 28.0):
    out.append('%5.1f s  %s' % (t, psnr(['-ss', str(t), '-i', os.path.join(W, 'clean_full.mp4')], ['-ss', str(t), '-i', V2], 'crop=1080:800:0:0')))
out.append('## 2. AFTER frame 10 vs BEFORE frame 9 / 10 / 11, bottom 1080x700 (dB PSNR; the best = same frame)')
for k in ('lens', 'isolate', 'receipt', 'reveal', 'depth', 'guess'):
    r = []
    for b in (9, 10, 11):
        e = ff(['-i', os.path.join(D, k + '.mp4'), '-i', os.path.join(W, k + '_before.mp4'), '-filter_complex',
                '[0:v]select=eq(n\\,10),crop=1080:700:0:1220,setpts=N[a];[1:v]select=eq(n\\,%d),crop=1080:700:0:1220,setpts=N[b];[a][b]psnr' % b,
                '-frames:v', '1', '-f', 'null', '-'])
        m = re.search(r'average:([0-9.inf]+)', e); r.append('#%d %s' % (b, m.group(1) if m else '?'))
    out.append('%-8s %s' % (k, '  '.join(r)))
out.append('## 3. loudness (ebur128): integrated LUFS / sample peak dBFS')
for k in DEMOS:
    row = []
    for f in (os.path.join(W, k + '_before.mp4'), os.path.join(D, k + '.mp4')):
        e = ff(['-i', f, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'])
        i = re.findall(r'I:\s+(-?[0-9.]+) LUFS', e); p = re.findall(r'Peak:\s+(-?[0-9.]+) dBFS', e)
        row.append('%s %s / %s' % ('before' if 'before' in f else 'after', i[-1] if i else '?', p[-1] if p else '?'))
    out.append('%-8s %s' % (k, '   '.join(row)))
e = ff(['-i', os.path.join(D, 'BEFORE-AFTER.mp4'), '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'])
out.append('reel     %s / %s' % (re.findall(r'I:\s+(-?[0-9.]+) LUFS', e)[-1], re.findall(r'Peak:\s+(-?[0-9.]+) dBFS', e)[-1]))
out.append('## 4. added SFX: 50 ms RMS of (AFTER - BEFORE) at each cue vs the voice\'s loudest 50 ms within +-1 s')
for k, (t0, cues) in DEMOS.items():
    if not cues:
        out.append('%-8s no added sound' % k); continue
    a = dec(os.path.join(D, k + '.mp4')); b = dec(os.path.join(W, k + '_before.mp4')); n = min(len(a), len(b)) - 3000
    lag = max(range(-900, 901), key=lambda s: np.dot(a[1000 + s:n + s], b[1000:n]))
    d = a[1000 + lag:n + lag] - b[1000:n]
    w = 2400
    e_ = np.sqrt(np.convolve(d ** 2, np.ones(w) / w, 'same')); vb = np.sqrt(np.convolve(b[1000:n] ** 2, np.ones(w) / w, 'same'))
    r = []
    for c in cues:
        i = int((c - t0) * 48000) - 1000; lo, hi = max(0, i - 24000), min(len(e_), i + 24000)
        j = lo + int(e_[lo:hi].argmax()); v = vb[max(0, j - 48000):j + 48000].max()
        r.append('cue %.2f: %.1f dBFS, voice %.1f dBFS, %.1f dB under' % (c, 20 * np.log10(e_[j]), 20 * np.log10(v), 20 * np.log10(v / e_[j])))
    out.append('%-8s lag %d samples | %s' % (k, lag, ' | '.join(r)))
open(os.path.join(W, 'qa.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
