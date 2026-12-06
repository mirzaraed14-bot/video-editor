"""demo_sheet.py <video> <span_t0> <out.jpg> <crop:w:h:x:y|full> t1 t2 ... : silent stills from a demo at SHORT times, 6 per row."""
import subprocess, sys, os, tempfile
from PIL import Image, ImageDraw
v, a0, out, crop = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
ts = [float(x) for x in sys.argv[5:]]
vf = ('crop=%s,' % crop.split(':', 1)[1] if crop != 'full' else '') + 'scale=360:-2'
tiles = []
d = tempfile.mkdtemp()
for i, t in enumerate(ts):
    p = os.path.join(d, '%02d.png' % i)
    subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.4f' % (t - a0), '-i', v, '-frames:v', '1', '-an', '-vf', vf, '-y', p], check=True)
    im = Image.open(p).convert('RGB'); ImageDraw.Draw(im).text((4, 4), '%.2f' % t, fill=(255, 255, 0)); tiles.append(im)
w, h = tiles[0].size; cols = 6; rows = (len(tiles) + cols - 1) // cols
sheet = Image.new('RGB', (w * cols, h * rows))
for i, im in enumerate(tiles):
    sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out, quality=90)
