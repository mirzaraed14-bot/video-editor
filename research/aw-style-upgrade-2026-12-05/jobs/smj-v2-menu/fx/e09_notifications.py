"""E09 "IS THAT SPEED?" NOTIFICATION FLOOD, Speed S08-S10 (13.9-17.5) -> hard cut to O1 (black, pending) at 17.2167.

One iMessage-like bubble pops at 14.85 on "Yo, is that Speed?" (below the chin, off the face), then on "domino's effect" (16.13)
the bubbles multiply, each pop faster than the last, stacking around the head and the frame edges; older ones drift up and
dim. Bubbles are screen-space (post_graphics slot: under the captions); none enters the face / caption band; all gone on the cut.
usage (GPU lock): python e09_notifications.py [t0 t1]
"""
import math, os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X                                            # noqa: E402
import torch                                                 # noqa: E402
from PIL import Image, ImageDraw, ImageFont                  # noqa: E402
F, R, W, H, FPS, DEV = X.F, X.R, X.W, X.H, X.FPS, X.DEV

CUT = 17.216666666666665
N_CUT = int(round(CUT * FPS))                                # 1033: first O1 frame
T1 = 14.85                                                   # "Yo, is that Speed?" (14.83-15.67)
T_FLOOD = 16.13                                              # "domino's effect" (15.67-17.12)
S10 = 16.8333
GREY, BLUE = (233, 233, 235), (10, 132, 255)
FONT = 'C:/Windows/Fonts/seguisb.ttf'
LINES = ["yo is that speed??", "BRO IT'S SPEED", "speed is at the mall", "wait where", "SPEEDDD", "no way", "is he still there?",
         "WHERE", "omg", "he's right there", "i'm literally coming", "send location", "no shot", "TELL ME YOU SAW HIM",
         "he's by the food court", "wait what", "everyone's running", "SPEED??", "yoooo", "hold on", "wait is that him", "get over here"]
FS = [40, 38, 36, 42, 44, 38, 36, 40, 42, 38, 36, 38, 40, 36, 34, 40, 38, 44, 42, 36, 36, 38]


def bubble_img(text, fs, blue):
    S = 2
    f = ImageFont.truetype(FONT, fs * S)
    tmp = ImageDraw.Draw(Image.new('RGB', (4, 4)))
    tw = int(tmp.textlength(text, font=f))
    asc, desc = f.getmetrics()
    px, py, r, m = 30 * S, 20 * S, 30 * S, 18 * S
    bw, bh = tw + 2 * px, asc + desc + 2 * py
    im = Image.new('RGBA', (bw + 2 * m, bh + 2 * m), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = BLUE if blue else GREY
    x0, y0, x1, y1 = m, m, m + bw, m + bh
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=col + (255,))
    def q(p0, p1, p2, k=14):
        return [((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1])
                for u in [i / k for i in range(k + 1)]]
    if blue:                                                  # tail bottom-right
        P = q((x1 - 14 * S, y1 - 28 * S), (x1 - 10 * S, y1 - 6 * S), (x1 + 6 * S, y1 + 0.5 * S)) + q((x1 + 6 * S, y1 + 0.5 * S), (x1 - 8 * S, y1 + 3 * S), (x1 - 26 * S, y1 - 6 * S))
    else:                                                     # tail bottom-left
        P = q((x0 + 14 * S, y1 - 28 * S), (x0 + 10 * S, y1 - 6 * S), (x0 - 6 * S, y1 + 0.5 * S)) + q((x0 - 6 * S, y1 + 0.5 * S), (x0 + 8 * S, y1 + 3 * S), (x0 + 26 * S, y1 - 6 * S))
    d.polygon(P, fill=col + (255,))
    d.text((x0 + px, y0 + py - 2 * S), text, font=f, fill=(255, 255, 255, 255) if blue else (17, 17, 19, 255))
    im = im.resize((im.width // S, im.height // S), Image.LANCZOS)
    return im


def schedule():
    ts = [T1]
    t, iv = T_FLOOD, 0.18
    while t < CUT - 0.03:
        ts.append(t); t += iv; iv = max(0.03, iv * 0.84)
    return ts


QUOTE = "Yo, is that Speed?"          # his own words, 14.83-15.67: the only text on any bubble (verbatim-only rule)


def build():
    ts = schedule()
    rng = random.Random(21)
    zs = ['bot', 'left', 'top', 'right', 'bot', 'top', 'right', 'bot', 'left', 'top', 'bot', 'right', 'bot', 'top', 'left', 'bot', 'right']
    bubs, placed = [], []
    for i, t in enumerate(ts):
        zone = 'bot' if i == 0 else (('bot' if rng.random() < 0.8 else 'top') if t < S10 else zs[i % len(zs)])
        blue = (i % 3 != 0) if i else False
        im = bubble_img(QUOTE, rng.choice([38, 40, 42, 44]), blue)
        w, h = im.size
        b = {'t': t, 'layer': X.rgba_from_pil(im), 'w': w, 'h': h, 'blue': blue, 'text': QUOTE, 'zone': zone}
        bw, bh = w - 36, h - 36
        cands = []
        for _ in range(60):
            if i == 0:
                cands.append((690.0, 1355.0)); break
            if zone == 'bot':
                cy = rng.uniform(1295, 1550); cx = rng.uniform(bw * 0.42, 1080 - bw * 0.42)
            elif zone == 'top':
                cy = rng.uniform(298, 312) if t < S10 else rng.uniform(300, 520); cx = rng.uniform(bw * 0.42, 1080 - bw * 0.42)
            elif zone == 'left':                                # wide shot: face front x>=313 only below y800: stay above it, ~25 % cropped by the edge
                cx = bw / 2 - 0.25 * bw; cy = rng.uniform(560, 735)
            else:
                cx = 1080 - bw / 2 + 0.25 * bw; cy = rng.uniform(560, 900)
            cands.append((cx, cy))
        def score(c):
            return min([math.hypot(c[0] - p['cx'], (c[1] - p['cy']) * 1.5) for p in placed] or [999])
        b['cx'], b['cy'] = max(cands, key=score)
        placed.append(b); bubs.append(b)
    return bubs


def aging(a):
    return 34 * X.ease_out((a - 0.18) / 1.6), 0.22 * X.ease_io((a - 0.3) / 1.2)


def hook(bubs):
    def post_graphics(rr, img, t, n, layers):
        if n >= N_CUT or t < T1 - 1e-6:
            return img
        for b in bubs:
            if t < b['t'] - 1e-6:
                continue
            dur = 0.18 if b['t'] == T1 else 0.15
            def pose(tt, b=b, dur=dur):
                u = (tt - b['t']) / dur
                if u < 0:
                    return (b['cx'], b['cy'], 0.6, 0.0, 0.0)
                s = X.lerp(0.6, 1.0, X.back_out(u, 1.5))
                dr, _ = aging(tt - b['t'])
                cy = b['cy'] + 16 * (1 - X.ease_out(u)) - dr
                return (b['cx'], cy, s, 0.0, X.clamp01(u / 0.35))
            pre, a = X.place_mb(b['layer'], pose, t, n=5)
            _, dim = aging(t - b['t'])
            img = X.shadow(img, a, 0, 9, 13, 0.30)
            img = X.over(img, pre * (1 - dim), a)
        return img
    return {'post_graphics': post_graphics}


def variant(path, rate, tag):
    out = os.path.join(X.WORK, 'sfx', '%s_r%03d.wav' % (tag, int(rate * 100)))
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-af', 'asetrate=%d,aresample=48000' % int(48000 * rate), '-c:a', 'pcm_s24le', out], check=True)
    return out


def main():
    t0, t1 = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (13.9, 17.5)
    bubs = build()
    print('bubbles:', len(bubs), 'times:', ['%.3f' % b['t'] for b in bubs])
    for b in bubs: print('  %.3f %-26s c=(%.0f,%.0f) body %dx%d' % (b['t'], b['text'], b['cx'], b['cy'], b['w'] - 36, b['h'] - 36))
    out = os.path.join(X.OUT, 'E09_notifications_%.2f-%.2f.mp4' % (t0, t1))
    base = [X.sfx_on('Mac SFX 05.wav', hp=150), X.sfx_on('Mac SFX 06.wav', hp=150)]
    rng = random.Random(4)
    sfx = [{'path': base[0], 't': T1, 'peak_db_under_voice': 12.0}]
    tp = {}
    for i, b in enumerate(bubs[1:], 1):
        r = rng.choice([0.92, 0.96, 1.0, 1.05, 1.1])
        p = variant(base[i % 2], r, 'm%d' % (i % 2))
        if p not in tp: tp[p] = X.tonal_prominence(p)
        sfx.append({'path': p, 't': b['t'], 'peak_db_under_voice': rng.uniform(15.0, 18.0)})
    tp[base[0]] = X.tonal_prominence(base[0]); tp[base[1]] = X.tonal_prominence(base[1])
    for k, v in tp.items(): print('tonal %-60s %.1f dB' % (os.path.basename(k), v))
    assert max(tp.values()) <= 20, 'tonal reject'
    buzz = X.sfx_on('Phone Vibrate (synth).wav', hp=100, tail=0.95)
    tp_b = X.tonal_prominence(buzz); print('tonal buzz %.1f' % tp_b); assert tp_b <= 20
    sfx.append({'path': buzz, 't': T_FLOOD + 0.05, 'peak_db_under_voice': 21.0})
    X.fxh.render_clip(t0, t1, out, hooks=hook(bubs), sfx=sfx)
    lab = int(round(t0 * FPS))
    f_a, f_b = int(round((14.80 - t0) * FPS)), int(round((15.10 - t0) * FPS))
    X.fxh.strip(out, f_a, f_b, out.replace('.mp4', '_strip_first.jpg'), w=162, cols=10, step=1, label_off=lab)
    X.fxh.strip(out, int(round((16.10 - t0) * FPS)), int(round((17.25 - t0) * FPS)), out.replace('.mp4', '_strip_flood.jpg'), w=162, cols=12, step=2, label_off=lab)


if __name__ == '__main__':
    main()
