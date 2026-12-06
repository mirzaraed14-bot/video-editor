"""mux.py: one demo clip with sound, plus its BEFORE clip, both cut from the same span of the Speed Short.
  AFTER  = the demo render (aw_layers.py, picture only) + the shipped v2 mix over the same span + one quiet SFX per NEW graphic
  BEFORE = outputs/speed-bought-mom-a-house.v2.mov over the same span (picture + mix exactly as shipped)
SFX rules kept (memory: SFX on every graphic / premium SFX / whooshes 10 dB under / voice-first mix; README: no music bed on AW
Shorts): each new sound sits at a level RELATIVE TO THE VOICE as build/mix.py measures it (95th-percentile 50 ms RMS of the mix
vs the sound's 99th), its loudest 50 ms landing on the given time; nothing else is added; a -1.5 dBFS limiter guards the sum.
usage: python mux.py <demo.mp4> <t0> <t1> <after.mp4> <before.mp4> [sfx_name:time:db ...]"""
import os, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
JOB = os.path.join(ROOT, 'projects', 'speed-bought-mom-a-house')
V2 = os.path.join(JOB, 'outputs', 'speed-bought-mom-a-house.v2.mov')
SFX = os.path.join(JOB, 'build', 'sfx')
SR = 48000
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-threads', '4', '-x264-params', 'rc-lookahead=10', '-pix_fmt', 'yuv420p',
       '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart']


def dec(p, ss=None, dur=None):
    a = ['ffmpeg', '-v', 'error']
    if ss is not None:
        a += ['-ss', '%.5f' % ss]
    a += ['-i', p]
    if dur is not None:
        a += ['-t', '%.5f' % dur]
    x = subprocess.run(a + ['-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).reshape(-1, 2).astype(np.float64)


def rms_peak(x, q, win=0.05):
    m = x.mean(1); n = int(win * SR)
    e = np.sqrt(np.convolve(m ** 2, np.ones(n) / n, 'valid'))
    return np.percentile(e[e > 1e-5], q)


def main():
    demo, t0, t1, after, before = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
    cues = [c.split(':') for c in sys.argv[6:]]
    dur = t1 - t0
    vref = rms_peak(dec(V2), 95)                                   # the shipped mix's voice level (as mix.py measures it)
    a = dec(V2, t0, dur)
    n = int(round(dur * SR)); a = np.pad(a, ((0, max(0, n - len(a))), (0, 0)))[:n]
    log = []
    for k, tc, db in cues:
        s = dec(os.path.join(SFX, k + '.wav'))
        pk = int(np.argmax(np.convolve((s ** 2).mean(1), np.ones(2400) / 2400, 'same')))
        g = vref * 10 ** (float(db) / 20) / rms_peak(s, 99)
        st = int(round((float(tc) - t0) * SR)) - pk
        seg = s[max(0, -st):] * g; st = max(st, 0)
        e = min(n, st + len(seg)); a[st:e] += seg[:e - st]
        log.append('%s @ %.2f s, %s dB rel. voice' % (k, float(tc), db))
    wav = after + '.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af',
                    'alimiter=limit=0.8414:level=0:attack=2:release=50', '-c:a', 'pcm_s24le', wav], input=a.tobytes(), check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', demo, '-i', wav, '-map', '0:v', '-map', '1:a'] + ENC +
                   ['-c:a', 'aac', '-b:a', '320k', '-shortest', after], check=True)
    os.remove(wav)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.5f' % (t0 - 0.5 / 60), '-i', V2, '-t', '%.5f' % dur] + ENC +
                   ['-c:a', 'aac', '-b:a', '320k', before], check=True)
    print('AFTER', after, '| BEFORE', before, '|', '; '.join(log) or 'no new sound')


if __name__ == '__main__':
    main()
