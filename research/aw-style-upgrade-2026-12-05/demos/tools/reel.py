"""reel.py: the BEFORE/AFTER review reel for the aw-style-upgrade demos.
For each layer, in STYLE-LAYERS.md rank order: a 0.8 s slate (layer number + name), then the SAME span twice, full frame:
  A = demos/work/<key>_before.mp4  (the shipped v2, picture + mix as delivered), labelled  BEFORE · shipped v2
  B = demos/<key>.mp4              (the demo: same base picture + the new layer + its one SFX), labelled  AFTER · <layer>
Labels are PIL PNGs (this ffmpeg has no drawtext) in the top 200 px band, which a Short keeps free of key visuals anyway.
usage: python reel.py <out.mp4>"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DEMOS = os.path.abspath(os.path.join(HERE, '..'))
ROOT = os.path.abspath(os.path.join(DEMOS, '..', '..', '..'))
WORK = os.path.join(DEMOS, 'work', 'reel')
FB = os.path.join(ROOT, 'assets', 'fonts', 'Inter-Bold.otf')
FK = os.path.join(ROOT, 'assets', 'fonts', 'Inter-Black.otf')
GOLD = (250, 170, 20)
LAYERS = [  # key, layer name (rank order = STYLE-LAYERS.md)
    ('lens', 'MEMORY LENS'),
    ('reveal', 'HIDDEN ANSWER'),
    ('isolate', 'COLOUR ISOLATE'),
    ('receipt', 'PROOF CARD'),
    ('depth', 'PHOTO DEPTH'),
    ('guess', 'GUESS CARD (rule decision)'),
]
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-threads', '4', '-x264-params', 'rc-lookahead=10', '-pix_fmt', 'yuv420p',
       '-r', '60', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']
AUD = ['-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-ac', '2']


def pill(text, sub, accent, path):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f1, f2 = ImageFont.truetype(FB, 38), ImageFont.truetype(FB, 26)
    w1 = d.textlength(text, font=f1); w2 = d.textlength(sub, font=f2) if sub else 0
    w = int(max(w1, w2)) + 64; h = 108 if sub else 72
    x0, y0 = (1080 - w) // 2, 70
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=20, fill=(10, 10, 12, 205), outline=accent + (255,), width=3)
    d.text((540, y0 + 14), text, font=f1, fill=accent + (255,), anchor='mt')
    if sub:
        d.text((540, y0 + 64), sub, font=f2, fill=(235, 235, 235, 255), anchor='mt')
    im.save(path)


def slate(n, name, path):
    im = Image.new('RGB', (1080, 1920), (8, 8, 10))
    d = ImageDraw.Draw(im)
    d.text((540, 860), 'LAYER %d / %d' % (n, len(LAYERS)), font=ImageFont.truetype(FB, 40), fill=(170, 170, 170), anchor='mm')
    d.text((540, 960), name, font=ImageFont.truetype(FK, 64), fill=GOLD, anchor='mm')
    d.line([(390, 1030), (690, 1030)], fill=(255, 255, 255), width=3)
    im.save(path)


def run(a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + a, check=True)


def labelled(src, png, out):
    run(['-i', src, '-i', png, '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto[v]', '-map', '[v]', '-map', '0:a'] + ENC + AUD + [out])


def main():
    out = sys.argv[1]
    os.makedirs(WORK, exist_ok=True)
    segs = []
    for i, (key, name) in enumerate(LAYERS, 1):
        b, a = os.path.join(DEMOS, 'work', key + '_before.mp4'), os.path.join(DEMOS, key + '.mp4')
        sp, bp, ap = [os.path.join(WORK, '%s_%s.png' % (key, s)) for s in ('slate', 'b', 'a')]
        slate(i, name, sp)
        pill('BEFORE', 'shipped v2', (200, 200, 200), bp)
        pill('AFTER', name, GOLD, ap)
        s0 = os.path.join(WORK, '%02d_0slate.mp4' % i)
        run(['-loop', '1', '-framerate', '60', '-i', sp, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', '0.8',
             '-map', '0:v', '-map', '1:a'] + ENC + AUD + [s0])
        s1, s2 = os.path.join(WORK, '%02d_1before.mp4' % i), os.path.join(WORK, '%02d_2after.mp4' % i)
        labelled(b, bp, s1); labelled(a, ap, s2)
        segs += [s0, s1, s2]
        print('seg', i, key, flush=True)
    lst = os.path.join(WORK, 'list.txt')
    open(lst, 'w').write(''.join("file '%s'\n" % s.replace('\\', '/') for s in segs))
    run(['-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'copy'] + AUD + ['-movflags', '+faststart', out])
    print('REEL', out)


if __name__ == '__main__':
    main()
