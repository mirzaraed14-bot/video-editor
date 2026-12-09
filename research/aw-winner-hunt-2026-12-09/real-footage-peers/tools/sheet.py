# Contact sheets of the fetched auto-frames, labelled channel + id + frame, 12 per sheet (format eye-check).
# Usage: python -I -X utf8 sheet.py <dir>   (reads work/api/up_*.json for channel names, thumbs/*.jpg)
import json, glob, os, sys
from PIL import Image, ImageDraw
base = sys.argv[1]
ch = {}
for f in glob.glob(os.path.join(base, 'work/api/up_*.json')):
    j = json.load(open(f, encoding='utf-8'))
    for r in j['uploads']: ch[r['id']] = (j['channel'], r['views'])
files = sorted(glob.glob(os.path.join(base, 'thumbs/*.jpg')), key=lambda p: (ch.get(os.path.basename(p)[:11], ('?', 0))[0], p))
W, H, per = 320, 240, 12
for s in range(0, len(files), per):
    sheet = Image.new('RGB', (W * 4, (H + 18) * 3), 'white'); d = ImageDraw.Draw(sheet)
    for k, p in enumerate(files[s:s + per]):
        vid, fr = os.path.basename(p)[:11], os.path.basename(p)[12:-4]
        c, v = ch.get(vid, ('?', 0)); x, y = (k % 4) * W, (k // 4) * (H + 18)
        d.text((x + 4, y + 2), '%s %s %s %dK' % (c[:14], vid, fr, v // 1000), fill='black')
        sheet.paste(Image.open(p).convert('RGB').resize((W, H)), (x, y + 18))
    out = os.path.join(base, 'sheet_%d.jpg' % (s // per + 1)); sheet.save(out, quality=88); print(out)
