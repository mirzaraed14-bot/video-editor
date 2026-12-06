"""parity.py: the parity harness for presets/youtube-shorts/abundance-wisdom/layers/aw_layers.py on the Speed job.
Same render as the old demos/aw_layers.py main(), but every layer comes from the NEW reusable module with its spec from
demos/speed_spec.json. Re-render and diff against the old demo renders (PSNR >= 50 dB per frame).

usage (whisperx-venv python, under the GPU lock):   python demos/tools/parity.py <lens|isolate|depth|reveal|receipt|guess> <out.mp4>
"""
import json, os, subprocess, sys, time
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
DD = os.path.abspath(os.path.join(HERE, '..'))                 # R/demos
RD = os.path.abspath(os.path.join(HERE, '..', '..'))              # R
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
JOB = os.path.join(ROOT, 'projects', 'speed-bought-mom-a-house')
sys.path.insert(0, os.path.join(JOB, 'build'))
import finish as F                                          # noqa: E402  (its TL / primitives; nothing is written to the job)
sys.path.insert(0, os.path.join(ROOT, 'presets', 'youtube-shorts', 'abundance-wisdom', 'layers'))
import aw_layers as L                                       # noqa: E402
L.bind(F)

R, R2, CG = F.R, F.R2, F.CG
XS, YS, W, H, FPS, DEV = F.XS, F.YS, F.W, F.H, F.FPS, F.DEV
CLEAN = os.path.join(DD, 'work', 'clean_full.mp4')
CAPS = os.path.join(JOB, 'renders', 'caps_capcut.mov')

SPEC = json.load(open(os.path.join(DD, 'speed_spec.json'), encoding='utf-8'))
SPEC['depth']['planes_dir'] = os.path.abspath(os.path.join(RD, SPEC['depth']['planes_dir']))


# ------------------------------------------------------------------------------------------------ io
def seek_reader(path, n0, count, gray=False):
    vf = 'format=gray' if gray else 'scale=in_color_matrix=bt709:in_range=tv:out_range=pc:flags=accurate_rnd+full_chroma_int,format=rgb24'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '2', '-ss', '%.5f' % max((n0 - 0.5) / FPS, 0.0), '-i', path, '-frames:v', str(count),
                          '-vf', vf, '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    sz = W * H * (1 if gray else 3)
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz:
            return
        yield b


def writer(path):
    """R.writer's BT.709 tags with a LOW-MEMORY x264 (this PC runs at ~2 GB free RAM: the slow preset's lookahead failed to
    malloc on 5 Dec). Intermediate only: the mux step re-encodes once."""
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
           '-vf', 'scale=out_color_matrix=bt709:out_range=tv:in_range=pc:flags=accurate_rnd+full_chroma_int,format=yuv420p',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '9', '-threads', '4', '-x264-params', 'rc-lookahead=8',
           '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', path]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


def gray_t(b):
    return torch.frombuffer(bytearray(b), dtype=torch.uint8).to(DEV).view(1, H, W).float().div(255)



# ================================================================================================ the demos
DEMOS = {
    'receipt': dict(span=(3.0, 8.6), layer=L.receipt),
    'lens': dict(span=(9.3, 12.3), layer=L.lens),
    'depth': dict(span=(7.9, 9.95), layer=None),
    'isolate': dict(span=(23.0, 25.6), layer=L.isolate),
    'guess': dict(span=(26.5, 29.65), layer=L.guess),
    'reveal': dict(span=(26.5, 29.65), layer=L.reveal),
}



def main():
    name, out = sys.argv[1], sys.argv[2]
    R2.load_cal()
    rr = R2.Renderer()
    D = DEMOS[name]
    n0, n1 = int(round(D['span'][0] * FPS)), int(round(D['span'][1] * FPS))
    cnt = n1 - n0
    clean = seek_reader(CLEAN, n0, cnt)
    caps = seek_reader(CAPS, n0, cnt)
    ctx = {}
    lens_rd = None
    if name == 'lens':
        k0 = int(round(SPEC['lens']['t_open'] * FPS))
        lens_rd = seek_reader(CLEAN, int(round(SPEC['lens']['src_t'] * FPS)), int(round((SPEC['lens']['t_end'] - SPEC['lens']['t_open']) * FPS)) + 4)
    matte_rd = None
    if name == 'isolate':
        matte_rd = seek_reader(os.path.join(DD, 'work', 'matte_s13.mkv'), n0 - SPEC['isolate']['n0'], cnt, gray=True)
    layers = None
    if name == 'depth':
        L.depth_prepare(SPEC['depth'], ctx)
        layers = F.zoom_layers()
    w = writer(out)
    t0 = time.time()
    for i in range(cnt):
        n = n0 + i
        t = n / FPS + 1e-6
        x = R.to_t(next(clean))
        cb = next(caps, None)
        if name == 'lens' and t >= SPEC['lens']['t_open'] - 1e-4:
            b = next(lens_rd, None)
            if b is not None:
                ctx['lens_src'] = R.to_t(b)
        if matte_rd is not None:
            b = next(matte_rd, None)
            ctx['matte'] = gray_t(b) if b is not None else None
        if name == 'depth':
            sh = ctx['depth']['sh']
            if sh['t0'] <= t < sh['t1']:
                bx0, by0, bw, bh = ctx['depth']['box']
                ctx['depth']['A']['lay'][:, by0:by0 + bh, bx0:bx0 + bw] = L.depth_print(SPEC['depth'], ctx, t)
                x = F.frame(rr, torch.zeros(3, H, W, device=DEV), None, n, layers, None)
        elif D['layer'] is not None:
            x = D['layer'](rr, x, t, SPEC[name], ctx)
        if cb is not None:
            x = F.captions(rr, x, R.to_t(cb), t)
        w.stdin.write(R.to_bytes(x.clamp(0, 1)))
        if i % 60 == 0:
            print('%s frame %d/%d  %.1f fps' % (name, i, cnt, (i + 1) / max(time.time() - t0, 1e-3)), flush=True)
    w.stdin.close(); w.wait()
    print('DONE', name, out, cnt, 'frames')


if __name__ == '__main__':
    main()
