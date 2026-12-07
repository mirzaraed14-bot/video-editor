"""fxh.py: render harness for effect-demo clips on the finished Speed-MJ Short (tooling only).

Run with the whisperx-venv python, GPU work under the shared lock, from the repo root:
  bash projects/_onyx-batch2-2026-10/lock.sh gpu "$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" \
      research/aw-style-upgrade-2026-12-05/jobs/smj-v2-menu/tools/fxh.py plain 25.5 28.0 out.mp4
From another script:  sys.path.insert(0, '<...>/smj-v2-menu/tools'); import fxh; fxh.render_clip(t0, t1, out, hooks={...}, sfx=[...])

The job folder projects/speed-mj-cant-go-shopping is READ-ONLY here. Its finish.py is imported with FINISH_TL pointing at
tools/timeline_nolens.json (build/timeline.json minus layers.lens), so the Memory Lens never draws; hooks replace that slot.
"""
import json, math, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
MENU = os.path.abspath(os.path.join(HERE, '..'))
ROOT = os.path.abspath(os.path.join(MENU, '..', '..', '..', '..'))
JOB = os.path.join(ROOT, 'projects', 'speed-mj-cant-go-shopping')
WORK = os.path.join(MENU, 'work')
STAGE = os.path.join(JOB, 'renders', 'stageT.mov')
CAPS = os.path.join(JOB, 'renders', 'caps_capcut.mov')
FINISH = os.path.join(JOB, 'renders', 'finish.mp4')
MIX = os.path.join(JOB, 'renders', 'mix.wav')
DIALOGUE = os.path.join(JOB, 'renders', 'dialogue.wav')
CTA_FILE = 'E:/Shorts/Abudance Wisdom Shorts Exports/CTA/aw-cta-mid-60.mov'
CTA_LEN = 2.8
SR = 48000
TAG = ['-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
RGB2YUV = 'scale=out_color_matrix=bt709:out_range=tv:in_range=pc:flags=accurate_rnd+full_chroma_int,format=yuv420p'
YUV2RGB = 'scale=in_color_matrix=bt709:in_range=tv:out_range=pc:flags=accurate_rnd+full_chroma_int,format=rgb24'   # == aw_render.reader

# ---- 1. timeline copy without the lens (made BEFORE finish is imported)
def _make_timeline():
    tl = json.load(open(os.path.join(JOB, 'build', 'timeline.json'), encoding='utf-8'))
    if isinstance(tl.get('layers'), dict):
        tl['layers'].pop('lens', None)
    p = os.path.join(HERE, 'timeline_nolens.json')
    json.dump(tl, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return p, tl

TL_PATH, TL_RAW = _make_timeline()
os.environ['FINISH_TL'] = TL_PATH
sys.path.insert(0, os.path.join(JOB, 'build'))
import numpy as np                                          # noqa: E402
import torch                                                # noqa: E402
import finish as F                                          # noqa: E402  (read-only import; writes nothing)
R, R2 = F.R, F.R2
W, H, FPS = F.W, F.H, F.FPS
assert 'lens' not in F.TL.get('layers', {}), 'lens still in timeline'
_RR = {}


def renderer():
    if 'rr' not in _RR:
        R2.load_cal()
        _RR['rr'] = R2.Renderer()
    return _RR['rr']


# ---- 2. windowed readers
def read_window(path, a, count):
    """generator of rgb24 byte frames a..a+count-1 (exact: -ss lands 0.25 frame before frame a, frames before it are dropped)."""
    ss = ['-ss', '%.6f' % ((a - 0.25) / FPS)] if a > 0 else []
    p = subprocess.Popen(['ffmpeg', '-v', 'error'] + ss + ['-i', path, '-frames:v', str(count), '-vf', YUV2RGB, '-f', 'rawvideo', '-'],
                         stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    try:
        while True:
            b = p.stdout.read(W * H * 3)
            if len(b) < W * H * 3:
                return
            yield b
    finally:
        p.stdout.close(); p.kill(); p.wait()


def verify_readers(a=1000, k=4):
    """windowed read vs from-zero sequential read: returns {name: max abs diff} (0 = bit-exact)."""
    out = {}
    for name, path in (('stageT', STAGE), ('caps', CAPS)):
        win = list(read_window(path, a, k))
        seq = {}
        for i, (_, b) in enumerate(R.reader(path)):
            if i >= a:
                seq[i] = b
            if i >= a + k - 1:
                break
        d = 0
        for j in range(k):
            d = max(d, int(np.abs(np.frombuffer(win[j], np.uint8).astype(np.int16) - np.frombuffer(seq[a + j], np.uint8).astype(np.int16)).max()))
        out[name] = d
    return out


# ---- 5. audio
def _decode(path, ss=None, t=None, af=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss is not None:
        cmd += ['-ss', '%.6f' % ss]
    if t is not None:
        cmd += ['-t', '%.6f' % t]
    cmd += ['-i', path] + (['-af', af] if af else []) + ['-vn', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


_AUD = {}


def _full(name, path):
    if name not in _AUD:
        _AUD[name] = _decode(path)
    return _AUD[name]


def _db(x):
    return 20 * math.log10(max(float(x), 1e-9))


def build_audio(t0, t1, sfx, log=print):
    s0, s1 = int(round(t0 * SR)), int(round(t1 * SR))
    mix = _full('mix', MIX)
    seg = np.zeros((s1 - s0, 2), np.float32)
    avail = mix[s0:s1]
    seg[:len(avail)] = avail
    dlg = _full('dlg', DIALOGUE)
    clip_peak = float(np.abs(dlg[s0:s1]).max()) if s1 > s0 else 0.0
    for sx in sfx or []:
        t = float(sx['t'])
        a, b = int(round((t - 0.5) * SR)), int(round((t + 1.0) * SR))
        vp = float(np.abs(dlg[max(a, 0):max(b, 0)]).max()) if b > 0 else 0.0
        src = 'dialogue[%.2f,%.2f]' % (t - 0.5, t + 1.0)
        if vp < 1e-4:
            vp, src = clip_peak, 'clip voice peak'
        hp = sx.get('hp')
        snd = _decode(sx['path'], af=('highpass=f=%g' % hp) if hp else None)
        sp = float(np.abs(snd).max())
        target = vp * 10 ** (-float(sx['peak_db_under_voice']) / 20)
        g = target / max(sp, 1e-9)
        o = int(round(t * SR)) - s0
        i0, i1 = max(o, 0), min(o + len(snd), len(seg))
        if i1 > i0:
            seg[i0:i1] += (snd[i0 - o:i1 - o] * g)
        log('sfx %-28s t=%.3f voice peak %.1f dBFS (%s)  sfx peak %.1f -> %.1f dBFS (%.1f dB under voice, gain %+.1f dB)%s' % (
            os.path.basename(sx['path']), t, _db(vp), src, _db(sp), _db(sp * g), sx['peak_db_under_voice'], _db(g), '  hp %g' % hp if hp else ''))
    pk = float(np.abs(seg).max())
    if pk > 1.0:
        log('WARN audio peak %.2f dBFS > 0: clamped' % _db(pk))
        seg = np.clip(seg, -1, 1)
    log('clip audio peak %.1f dBFS' % _db(pk))
    return seg


# ---- 3/4. render
def _cta_windows(t0, t1):
    tl = TL_RAW
    mids, dys = tl['cta']['mid'], tl['cta'].get('mid_dy', [0] * len(tl['cta']['mid']))
    return [(tm, dy) for tm, dy in zip(mids, dys) if tm < t1 and tm + CTA_LEN > t0]


def render_clip(t0, t1, out, hooks=None, sfx=None, cta=True, audio=True, log=print, crf=14):
    """frames round(t0*60) .. round(t1*60)-1 through finish.frame(). hooks (all optional):
       post_graphics(rr,x,t,n,layers)->x   replaces finish.lens_layer (after all graphics, before captions)
       pre_grade(rr,x,t,n,sh)->x           after the letterbox / viewer cutout, before the grade
       transitions(x,t,orig)->x            wraps finish.transitions
       src(n,x)->x                         alters the stageT source frame
       post_captions(rr,x,t,n)->x          on frame()'s output (after captions + end fade)"""
    hooks = hooks or {}
    n0, n1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    cnt = n1 - n0
    st = {'n': n0}
    orig = {k: getattr(F, k) for k in ('lens_layer', 'viewer_cutout', 'transitions')}
    rr = renderer()
    layers = F.zoom_layers()
    if hooks.get('post_graphics'):
        F.lens_layer = lambda rr_, img, t, n, layers_: hooks['post_graphics'](rr_, img, t, n, layers_)
    else:
        F.lens_layer = lambda rr_, img, t, n, layers_: img          # lens OFF (the nolens timeline would do the same)
    if hooks.get('pre_grade'):
        def _vc(rr_, img, t):
            x = orig['viewer_cutout'](rr_, img, t)
            return hooks['pre_grade'](rr_, x, t, st['n'], F.shot_at(t))
        F.viewer_cutout = _vc
    if hooks.get('transitions'):
        F.transitions = lambda img, t: hooks['transitions'](img, t, orig['transitions'])
    # audio + writer
    tmpa = out + '.a.f32'
    if audio:
        seg = build_audio(t0, t1, sfx, log)
        seg.tofile(tmpa)
    cws = _cta_windows(t0, t1) if cta else []
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-']
    for tm, dy in cws:
        cmd += ['-ss', '%.4f' % max(0.0, t0 - tm), '-i', CTA_FILE]
    if audio:
        cmd += ['-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', tmpa]
    fc = ['[0:v]%s[b0]' % RGB2YUV]
    for k, (tm, dy) in enumerate(cws, 1):
        fc.append('[%d:v]setpts=PTS-STARTPTS+%.4f/TB[m%d]' % (k, max(0.0, tm - t0), k))
        fc.append('[b%d][m%d]overlay=x=0:y=%d:eof_action=pass:format=auto,format=yuv420p[b%d]' % (k - 1, k, dy, k))
    fc.append('[b%d]setsar=1[v]' % len(cws))
    cmd += ['-filter_complex', ';'.join(fc), '-map', '[v]']
    if audio:
        cmd += ['-map', '%d:a' % (len(cws) + 1), '-c:a', 'aac', '-b:a', '256k', '-ar', '48000']
    cmd += ['-t', '%.6f' % (cnt / FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-threads', '4',
            '-x264-params', 'rc-lookahead=8', '-pix_fmt', 'yuv420p'] + TAG + ['-movflags', '+faststart', out]
    w = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    srcs, caps = read_window(STAGE, n0, cnt), read_window(CAPS, n0, cnt)
    t_start, last_s = time.time(), None
    try:
        with torch.no_grad():
            for i in range(cnt):
                n = n0 + i
                st['n'] = n
                sb = next(srcs, None)
                last_s = sb if sb is not None else last_s
                cb = next(caps, None)
                x = R.to_t(last_s)
                if hooks.get('src'):
                    x = hooks['src'](n, x)
                x = F.frame(rr, x, R.to_t(cb) if cb is not None else None, n, layers)
                if hooks.get('post_captions'):
                    x = hooks['post_captions'](rr, x, n / FPS + 1e-6, n)
                w.stdin.write(R.to_bytes(x))
        w.stdin.close(); w.wait()
    finally:
        for k, v in orig.items():
            setattr(F, k, v)
        if os.path.exists(tmpa):
            os.remove(tmpa)
    log('DONE %s  %d frames  %.1f s (%.1f fps)' % (out, cnt, time.time() - t_start, cnt / max(time.time() - t_start, 1e-3)))
    return out


# ---- 6. parity
def _frames_of(path, a, count):
    return read_window(path, a, count)


def parity(log=print):
    lines = []
    def P(s):
        lines.append(s); log(s)
    P('reader exactness (windowed vs from-zero sequential, max abs diff): %s' % verify_readers())
    for (ta, tb) in ((2.0, 4.0), (20.5, 22.5)):
        out = os.path.join(WORK, 'parity_%g_%g.mp4' % (ta, tb))
        render_clip(ta, tb, out, cta=False, audio=False, log=log)
        n0, cnt = int(round(ta * FPS)), int(round((tb - ta) * FPS))
        mx, mn = [], []
        for ours, ref in zip(read_window_plain(out, cnt), read_window(FINISH, n0, cnt)):
            d = np.abs(np.frombuffer(ours, np.uint8).astype(np.int16) - np.frombuffer(ref, np.uint8).astype(np.int16))
            mx.append(int(d.max())); mn.append(float(d.mean()))
        P('window %.1f-%.1f s (%d frames): per-frame mean abs diff  avg %.3f  max %.3f | max abs diff  worst %d | frames compared %d' % (
            ta, tb, cnt, np.mean(mn), np.max(mn), np.max(mx), len(mn)))
        P('   worst-mean frame index %d (abs frame %d)' % (int(np.argmax(mn)), n0 + int(np.argmax(mn))))
    open(os.path.join(WORK, 'PARITY.txt'), 'w').write('\n'.join(lines) + '\n')
    return lines


def read_window_plain(path, count):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-frames:v', str(count), '-vf', YUV2RGB, '-f', 'rawvideo', '-'],
                         stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    try:
        while True:
            b = p.stdout.read(W * H * 3)
            if len(b) < W * H * 3:
                return
            yield b
    finally:
        p.stdout.close(); p.kill(); p.wait()


# ---- 7. strip sheet
def strip(clip, f0, f1, out, w=216, cols=10, step=1, label_off=0):
    """consecutive frames f0..f1 (clip frame indexes, inclusive, every `step`) in a labelled grid; labels = index + label_off."""
    from PIL import Image, ImageDraw, ImageFont
    h = int(round(w * 16 / 9))
    sel = list(range(f0, f1 + 1, step))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', clip, '-vf', 'select=between(n\\,%d\\,%d),scale=%d:%d:flags=area,format=rgb24' % (f0, f1, w, h),
                          '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    raw = p.stdout.read(); p.wait()
    fb = w * h * 3
    n = len(raw) // fb
    try:
        font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', max(11, w // 16))
    except OSError:
        font = ImageFont.load_default()
    tiles = [(f0 + i) for i in range(n) if i % step == 0]
    rows = (len(tiles) + cols - 1) // cols
    S = Image.new('RGB', (cols * w, rows * h), (20, 20, 20))
    d = ImageDraw.Draw(S)
    for j, fi in enumerate(tiles):
        im = Image.frombytes('RGB', (w, h), raw[(fi - f0) * fb:(fi - f0 + 1) * fb])
        x, y = (j % cols) * w, (j // cols) * h
        S.paste(im, (x, y))
        lab = str(fi + label_off)
        d.rectangle([x, y, x + len(lab) * (w // 16) + 8, y + w // 16 + 6], fill=(0, 0, 0))
        d.text((x + 3, y + 2), lab, fill=(255, 220, 0), font=font)
    S.save(out, quality=88)
    return out


# ---- 8. pair + ref card
def ref_card(lines, out, size=(1080, 1920), font_path='C:/Windows/Fonts/segoeui.ttf', fs=54):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('RGB', size, (14, 14, 18))
    d = ImageDraw.Draw(im)
    try:
        f = ImageFont.truetype(font_path, fs)
    except OSError:
        f = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', fs)
    maxw, y = size[0] - 160, 220
    for ln in lines:
        words, cur = ln.split(' '), ''
        rows = []
        for wd in words:
            if d.textlength((cur + ' ' + wd).strip(), font=f) <= maxw:
                cur = (cur + ' ' + wd).strip()
            else:
                rows.append(cur); cur = wd
        rows.append(cur)
        for r in rows:
            d.text((80, y), r, fill=(245, 245, 245), font=f); y += int(fs * 1.35)
        y += int(fs * 0.6)
    im.save(out)
    return out


def _label_png(text, out, font_path='C:/Windows/Fonts/segoeuib.ttf', fs=30):
    from PIL import Image, ImageDraw, ImageFont
    try:
        f = ImageFont.truetype(font_path, fs)
    except OSError:
        f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', fs)
    tmp = ImageDraw.Draw(Image.new('RGB', (4, 4)))
    tw = int(tmp.textlength(text, font=f)) + 28
    im = Image.new('RGBA', (min(tw, 607), fs + 22), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=12, fill=(0, 0, 0, 200))
    d.text((14, 8), text, fill=(255, 255, 255, 255), font=f)
    im.save(out)
    return out


def _dur(path):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip())


def pair(ref, ours, out, ref_label='REFERENCE', ours_label='OURS', loop=False):
    """ref: (video_path, in_s, out_s) or a .png path. 1920x1080: ref | ours, each fitted 9:16 into a 607x1080 area. audio = ours."""
    D = _dur(ours)
    lr, lo = _label_png(ref_label, os.path.join(WORK, '_lab_ref.png')), _label_png(ours_label, os.path.join(WORK, '_lab_ours.png'))
    gap = (1920 - 2 * 607) // 3
    xl, xr = gap, 2 * gap + 607
    fit = 'scale=607:1080:force_original_aspect_ratio=decrease:force_divisible_by=2:flags=bicubic,pad=607:1080:(ow-iw)/2:(oh-ih)/2:color=0x0c0c10,fps=60,setsar=1,format=yuv420p'
    inp = []
    if isinstance(ref, (tuple, list)):
        rp, a, b = ref
        if loop:
            seg = os.path.join(WORK, '_ref_seg.mp4')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', rp, '-an', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', seg], check=True)
            inp += ['-stream_loop', '-1', '-i', seg]
            rf = fit
        else:
            inp += ['-ss', str(a), '-t', str(b - a), '-i', rp]
            rf = fit + ',tpad=stop_mode=clone:stop_duration=%.3f' % (D + 1)
    else:
        inp += ['-loop', '1', '-framerate', '60', '-i', ref]
        rf = fit
    inp += ['-i', ours, '-i', lr, '-i', lo]
    fc = ('color=c=0x0c0c10:s=1920x1080:r=60:d=%.3f[bg];[0:v]%s[L];[1:v]%s[R];[bg][L]overlay=%d:0:shortest=0[t1];[t1][R]overlay=%d:0[t2];'
          '[t2][2:v]overlay=%d:14[t3];[t3][3:v]overlay=%d:14,format=yuv420p[v]') % (D, rf, fit, xl, xr, xl + 10, xr + 10)
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inp + ['-filter_complex', fc, '-map', '[v]', '-map', '1:a?', '-t', '%.3f' % D,
                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k'] + TAG + [out], check=True)
    return out


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else ''
    if c == 'parity':
        parity()
    elif c == 'plain':
        render_clip(float(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
    elif c == 'strip':
        strip(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], step=int(sys.argv[6]) if len(sys.argv) > 6 else 1,
              label_off=int(sys.argv[7]) if len(sys.argv) > 7 else 0)
    else:
        print(__doc__)
