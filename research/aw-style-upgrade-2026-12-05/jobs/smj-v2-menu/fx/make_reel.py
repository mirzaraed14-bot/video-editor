"""one review reel: every effect clip in beat order, each after a 1.2 s silent title card (1080x1920, 60 fps, AAC 256k).
usage: python make_reel.py   -> ../SMJ_v2_effects_reel.mp4"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
MENU = os.path.abspath(os.path.join(HERE, '..'))
CL = os.path.join(MENU, 'clips')
WK = os.path.join(MENU, 'work', 'reel')
os.makedirs(WK, exist_ok=True)
ITEMS = [
    ('E03b_redacted_row_2.40-7.30.mp4', 'E03b  HOOK', 'Redacted list, then struck', 'ref: Cleo Abram 4.35M (redacted list)'),
    ('E03_strike_row_2.40-7.30.mp4', 'E03a  HOOK', 'Strike row', 'own design (no 500K+ ref found)'),
    ('E05_match_cut_6.50-8.80.mp4', 'E05  SPEED -> MICHAEL', 'Eye-line match cut', 'own design (no 500K+ ref found)'),
    ('E09_notifications_13.90-17.50.mp4', 'E09  "YO, IS THAT SPEED?"', 'The line multiplies', 'loose ref: Wholesome Wendy 3.34M (phone receipt)'),
    ('E10a_paparazzi_19.60-22.20.mp4', 'E10a  MICHAEL: AUTOGRAPHS', 'Paparazzi flashes', 'own design (no 500K+ ref found)'),
    ('E17_light_leak_20.90-22.90.mp4', 'E17  2003 -> SPEED', 'Light-leak bridge', 'ref: Bolt Motivation 21.9M (49.5 s)'),
    ('E17b_light_leak_capped_20.90-22.90.mp4', 'E17b  2003 -> SPEED', 'Light-leak bridge, white capped (faces kept)', 'ref: Bolt Motivation 21.9M (49.5 s)'),
    ('E12_isolation_21.70-24.40.mp4', 'E12  "JUST ME"', 'Isolation shrink', 'own design (no 500K+ ref found)'),
    ('E07_photo_alive_24.90-28.60.mp4', 'E07  SHARPE -> BERLIN', 'Photo comes alive (replaces the lens)', 'loose ref: Wholesome Wendy 3.34M (real photo)'),
    ('E14_spotlight_pin_27.20-29.30.mp4', 'E14  BERLIN CROWD', 'Spotlight + tracked pin', 'ref: Johnny Harris 8.54M, Cleo Abram 9.99M'),
    ('E14b_spotlight_pin_noring_27.20-29.30.mp4', 'E14b  BERLIN CROWD', 'Spotlight + tracked pin, NO ring', 'ref: Johnny Harris 8.54M, Cleo Abram 9.99M'),
    ('E10b_paparazzi_27.20-29.30.mp4', 'E10b  BERLIN CROWD', 'Paparazzi flashes', 'own design (no 500K+ ref found)'),
    ('E16_counter_28.40-31.60.mp4', 'E16  "HUNDREDS OF THOUSANDS"', 'Crowd counter', 'loose ref: Bolt Motivation 19.9M (live readout)'),
    ('E18_then_now_split_28.60-32.12.mp4', 'E18  "HUNDREDS OF THOUSANDS"', 'Then-vs-now stacked split', 'ref: Instagram @talk_hollywood_ 35.1M'),
]
F1 = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 64)
F2 = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 50)
F3 = ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', 40)


def card(i, a, b, c):
    im = Image.new('RGB', (1080, 1920), (12, 12, 16)); d = ImageDraw.Draw(im)
    for y, txt, f, col in ((820, a, F1, (255, 255, 255)), (920, b, F2, (250, 197, 4)), (1010, c, F3, (170, 170, 180))):
        w = d.textlength(txt, font=f); d.text(((1080 - w) / 2, y), txt, font=f, fill=col)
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
out = os.path.join(MENU, 'SMJ_v2_effects_reel.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fl, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '15',
                '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', out], check=True)
print('reel', out)
