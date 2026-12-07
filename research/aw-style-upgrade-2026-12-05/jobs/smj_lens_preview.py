"""smj_lens_preview.py: real-speed PREVIEW of L1 (Memory Lens) on "Speed and Michael can't go shopping", from the RAW framing.

Not a deliverable: the ProRes overlay is rendered after picture lock from the build session's plate. This is the clip Affan
judges the timing on (memory: approve motion effects from a real-speed clip). V1 is rebuilt from the mezzanines with the
7 Dec 11:50 readback's in-points and Motion values (no head lock / zoom / grade / captions yet), floor frame mapping.

usage (whisperx-venv python, under the GPU lock):  python smj_lens_preview.py <out.mp4> [t0 t1]
"""
import math, os, subprocess, sys, time
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
JOB = os.path.join(ROOT, 'projects', 'speed-mj-cant-go-shopping')
sys.path.insert(0, os.path.join(ROOT, 'projects', 'speed-bought-mom-a-house', 'build'))
import finish as F                                          # noqa: E402  (primitives only; nothing is written to that job)
sys.path.insert(0, os.path.join(ROOT, 'presets', 'youtube-shorts', 'abundance-wisdom', 'layers'))
import aw_layers as L                                       # noqa: E402
L.bind(F)
R, R2 = F.R, F.R2
W, H, FPS = F.W, F.H, F.FPS

P4 = os.path.join(JOB, 'seq_src', 'smj_p4_v1.mov')
PHM = os.path.join(JOB, 'seq_src', 'smj_phm_w1290_v1.mov')
MEDIA = {P4: (3840, 2160, 24000 / 1001), PHM: (1440, 1080, 25.0)}
# V1 clips around the bridge (readback.tsv, 7 Dec 11:50): tl_start, tl_end, file, src_in, scale %, position x
V1 = [(4.4667, 6.0333, P4, 17.6667, 88.89, 0.6646), (6.0333, 6.8667, P4, 19.9667, 88.89, 0.6646),
      (6.8667, 7.5333, P4, 21.75, 88.89, 0.6646), (7.5333, 13.5833, PHM, 10.0667, 177.78, 0.4424)]
SPEC = {"cx": 770.0, "cy": 1428.0, "r": 165.0, "s": 1.9, "ox": 540.0, "oy": 640.0,
        "t_dot": 6.3166, "t_open": 6.4333, "t_exp": 7.22, "t_end": 7.533333}
CUT, PHM_IN = 7.5333, 10.0667          # lens content = PHM at PHM_IN - (CUT - t), V1 clip 6's own framing


class Src:
    """frames of one media file, framed like Premiere (scale %, position x; y centred), floor-mapped to media time."""
    def __init__(self, path, scale, posx, m0, m1):
        sw, sh, self.fps = MEDIA[path]
        s = scale / 100.0
        w2, h2 = int(round(sw * s)), int(round(sh * s))
        x = int(round(w2 / 2 - posx * W))
        y = int(round(h2 / 2 - 0.5 * H))
        self.i = math.floor(m0 * self.fps + 1e-6) - 1
        start = (self.i + 1) / self.fps - 0.25 / self.fps
        vf = 'scale=%d:%d:flags=bicubic,crop=%d:%d:%d:%d,format=rgb24' % (w2, h2, W, H, x, y)
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', '%.6f' % max(start, 0), '-i', path, '-t', '%.3f' % (m1 - m0 + 1),
                                   '-an', '-vf', vf, '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
        self.cur = None

    def get(self, m):
        want = math.floor(m * self.fps + 1e-6)
        while self.i < want:
            b = self.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3:
                break
            self.cur, self.i = b, self.i + 1
        return self.cur


def main():
    out = sys.argv[1]
    t0, t1 = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (5.5, 8.5)
    R2.load_cal()
    rr = R2.Renderer()
    srcs = {}
    for k, (a, b, f, s_in, sc, px) in enumerate(V1):
        lo, hi = max(a, t0), min(b, t1)
        if lo < hi:
            srcs[k] = Src(f, sc, px, s_in + lo - a, s_in + hi - a)
    lens = Src(PHM, 177.78, 0.4424, PHM_IN - (CUT - SPEC['t_open']), PHM_IN)
    n0, n1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS),
                          '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv:in_range=pc:flags=accurate_rnd+full_chroma_int,format=yuv420p',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-threads', '4', '-x264-params', 'rc-lookahead=8',
                          '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-an', out],
                         stdin=subprocess.PIPE)
    ctx, tt = {}, time.time()
    for n in range(n0, n1):
        t = n / FPS + 1e-6
        k = next(i for i, c in enumerate(V1) if c[0] - 1e-6 <= t < c[1] - 1e-6)
        a, b, f, s_in, sc, px = V1[k]
        x = R.to_t(srcs[k].get(s_in + (t - a)))
        if SPEC['t_open'] - 1e-4 <= t < CUT:
            ctx['lens_src'] = R.to_t(lens.get(PHM_IN - (CUT - t)))
        x = L.lens(rr, x, t, SPEC, ctx)
        w.stdin.write(R.to_bytes(x.clamp(0, 1)))
    w.stdin.close(); w.wait()
    print('DONE', out, n1 - n0, 'frames', '%.1f s' % (time.time() - tt))


if __name__ == '__main__':
    main()
