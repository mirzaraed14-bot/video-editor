# Contact sheets of the fetched auto-frames, labelled with a short index, for an eye read of the format.
# Usage: python -I sheet.py <format_dir>
import json, sys, os
from PIL import Image, ImageDraw

base = sys.argv[1]
ids = json.load(open(os.path.join(base, 'ids.json'), encoding='utf-8'))
order = [('C%02d' % (i + 1), vid, t) for i, (t, vid) in enumerate(ids['chrisstory'])]
order += [('W%02d' % (i + 1), vid, '') for i, vid in enumerate(ids['wendy'])]
W, H = 320, 240
per = 12
for s in range(0, len(order), per):
    chunk = order[s:s + per]
    sheet = Image.new('RGB', (W * 4, (H + 18) * 3), 'white')
    for k, (lab, vid, _) in enumerate(chunk):
        p = os.path.join(base, 'thumbs', vid + '_hq2.jpg')
        x, y = (k % 4) * W, (k // 4) * (H + 18)
        d = ImageDraw.Draw(sheet)
        d.text((x + 4, y + 2), lab + ' ' + vid, fill='black')
        if os.path.exists(p) and os.path.getsize(p) > 1000:
            im = Image.open(p).convert('RGB').resize((W, H))
            sheet.paste(im, (x, y + 18))
        else:
            d.text((x + 10, y + 100), 'missing', fill='red')
    out = os.path.join(base, 'sheet_%d.jpg' % (s // per + 1))
    sheet.save(out, quality=88)
    print(out)
