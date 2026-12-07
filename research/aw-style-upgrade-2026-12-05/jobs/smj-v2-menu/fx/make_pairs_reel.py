"""the reference-vs-ours reel: every *_PAIR.mp4 (reference left, ours right, our audio) in beat order, each after a 1.2 s
silent title card (1920x1080, 60 fps, AAC 256k).
usage: python make_pairs_reel.py   -> ../SMJ_v2_reference_pairs.mp4"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
MENU = os.path.abspath(os.path.join(HERE, '..'))
CL = os.path.join(MENU, 'clips')
WK = os.path.join(MENU, 'work', 'reel_pairs')
os.makedirs(WK, exist_ok=True)
ITEMS = [
    ('E03b_PAIR.mp4', 'E03b  HOOK: redacted list, then struck', 'left: Cleo Abram "King Tut\'s Tomb", 4,353,582 views, 18.7-23.6 s', 'right: ours, 2.4-7.3 s'),
    ('E09_PAIR.mp4', 'E09  "YO, IS THAT SPEED?": the line multiplies', 'left: Wholesome Wendy "Ryan Reynolds", 3,342,421 views, phone receipt (LOOSE)', 'right: ours, 13.9-17.5 s. The flood is our addition.'),
    ('E17_light_leak_PAIR.mp4', 'E17  2003 -> SPEED: light-leak bridge', 'left: Bolt Motivation "Fastest Mascot", 21,947,428 views, 48.65-50.65 s', 'right: ours, 20.9-22.9 s'),
    ('E17b_light_leak_capped_PAIR.mp4', 'E17b  2003 -> SPEED: light-leak, white capped', 'left: Bolt Motivation "Fastest Mascot", 21,947,428 views, 48.65-50.65 s', 'right: ours, white capped so faces keep their features'),
    ('E07_PAIR.mp4', 'E07  SHARPE -> BERLIN: photo comes alive (replaces the lens)', 'left: Wholesome Wendy "Ryan Reynolds", 3,342,421 views, real photo (LOOSE)', 'right: ours, 24.9-28.6 s. The print becoming the footage is ours.'),
    ('E14_PAIR.mp4', 'E14  BERLIN CROWD: spotlight + tracked pin', 'left: Johnny Harris "How a nuclear bomb really works", 8,541,383 views', 'right: ours, 27.2-29.3 s. The darkening is our addition.'),
    ('E16_counter_PAIR.mp4', 'E16  "HUNDREDS OF THOUSANDS": crowd counter', 'left: Bolt Motivation, 19,870,412 views, live readout (LOOSE)', 'right: ours, 28.4-31.6 s'),
]
F1 = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 58)
F2 = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 40)


def card(i, a, b, c):
    im = Image.new('RGB', (1920, 1080), (12, 12, 16)); d = ImageDraw.Draw(im)
    for y, txt, f, col in ((420, a, F1, (255, 255, 255)), (530, b, F2, (250, 197, 4)), (600, c, F2, (170, 170, 180))):
        w = d.textlength(txt, font=f); d.text(((1920 - w) / 2, y), txt, font=f, fill=col)
    png = os.path.join(WK, 'card_%02d.png' % i); im.save(png)
    mp4 = os.path.join(WK, 'card_%02d.mp4' % i)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '60', '-t', '1.2', '-i', png, '-f', 'lavfi', '-t', '1.2',
                    '-i', 'anullsrc=r=48000:cl=stereo', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '60', '-c:a', 'aac',
                    '-b:a', '256k', '-shortest', mp4], check=True)
    return mp4


parts = []
for i, (clip, a, b, c) in enumerate(ITEMS):
    p = os.path.join(CL, clip)
    if not os.path.exists(p):
        print('missing', clip); continue
    parts += [card(i, a, b, c), p]
args, fl = [], ''
for k, p in enumerate(parts):
    args += ['-i', p]
    fl += '[%d:v]fps=60,format=yuv420p,setsar=1[v%d];[%d:a]aresample=48000,aformat=channel_layouts=stereo[a%d];' % (k, k, k, k)
fl += ''.join('[v%d][a%d]' % (k, k) for k in range(len(parts))) + 'concat=n=%d:v=1:a=1[v][a]' % len(parts)
out = os.path.join(MENU, 'SMJ_v2_reference_pairs.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fl, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '16',
                '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', out], check=True)
print('reel', out)
