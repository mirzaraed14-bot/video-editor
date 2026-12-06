"""parity_diff.py: prove the refactored module (presets/youtube-shorts/abundance-wisdom/layers/aw_layers.py) draws the SAME
pixels as the demo harness that made the shipped demos.

For each layer: NEW = demos/work/parity/<k>_v.mp4 (parity.py, the new module + demos/speed_spec.json)
                OLD = demos/work/<k>_v.mp4        (demos/aw_layers.py, the picture-only render muxed into demos/<k>.mp4)
  1. frame counts equal;
  2. PSNR on EVERY frame (ffmpeg psnr, per-frame stats): min / mean, and how many frames sit under 50 dB;
  3. workflows/render-diff.py on 12 evenly spaced frames (mean abs RGB diff, hot-pixel share).
Writes demos/work/parity/PARITY.txt. Silent: picture only, no audio decoded.
usage: python demos/tools/parity_diff.py lens isolate depth reveal"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.abspath(os.path.join(HERE, '..'))
ROOT = os.path.abspath(os.path.join(D, '..', '..', '..'))
W = os.path.join(D, 'work')
P = os.path.join(W, 'parity')


def frames(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames',
                        '-of', 'csv=p=0', p], capture_output=True, text=True)
    return int(r.stdout.strip() or 0)


def psnr_all(new, old, tag):
    log = 'stats_%s.log' % tag
    subprocess.run(['ffmpeg', '-v', 'error', '-i', new, '-i', old, '-lavfi', '[0:v][1:v]psnr=stats_file=%s' % log, '-f', 'null', '-'],
                   cwd=P, capture_output=True, text=True)
    vals = []
    for line in open(os.path.join(P, log)):
        m = re.search(r'psnr_avg:(\S+)', line)
        if m:
            vals.append(float('inf') if m.group(1) == 'inf' else float(m.group(1)))
    return vals


out = ['# PARITY.txt: refactored layers/aw_layers.py vs the demo harness (demos/tools/parity_diff.py)',
       '# NEW = demos/work/parity/<k>_v.mp4   OLD = demos/work/<k>_v.mp4   (both: same x264 settings, crf 9)']
ok_all = True
for k in sys.argv[1:]:
    new, old = os.path.join(P, k + '_v.mp4'), os.path.join(W, k + '_v.mp4')
    fn, fo = frames(new), frames(old)
    v = psnr_all(new, old, k)
    fin = [x for x in v if x != float('inf')]
    n_inf = len(v) - len(fin)
    lo = min(v) if v else float('nan')
    under = sum(1 for x in v if x < 50.0)
    rd = subprocess.run([sys.executable, os.path.join(ROOT, 'workflows', 'render-diff.py'), new, old, '--frames', '12', '--quiet'],
                        capture_output=True, text=True, encoding='utf-8', errors='replace')
    rd_line = (rd.stdout.strip().splitlines() or ['?'])[-1]
    ok = fn == fo and len(v) == fo and under == 0 and rd.returncode == 0
    ok_all &= ok
    out.append('%-8s frames new %d / old %d | per-frame PSNR: %d frames, %d identical (inf), min %s dB, %d under 50 dB | render-diff exit %d: %s | %s'
               % (k, fn, fo, len(v), n_inf, 'inf' if lo == float('inf') else '%.2f' % lo, under, rd.returncode, rd_line, 'PASS' if ok else 'FAIL'))
out.append('RESULT: %s' % ('PASS' if ok_all else 'FAIL'))
open(os.path.join(P, 'PARITY.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
sys.exit(0 if ok_all else 1)
