import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X
from PIL import Image, ImageDraw
import numpy as np
ts = [float(a) for a in sys.argv[2:]]
out = sys.argv[1]
tiles = []
for t in ts:
    n = int(round(t*X.FPS))
    f = X.engine_frame(n, transitions=True, captions=True)
    a = (f.clamp(0,1).permute(1,2,0).cpu().numpy()*255).astype(np.uint8)
    im = Image.fromarray(a).resize((540, 960))
    d = ImageDraw.Draw(im)
    for y in range(0, 1920, 200):
        d.line([0, y/2, 540, y/2], fill=(255,255,0), width=1); d.text((2, y/2+1), str(y), fill=(255,255,0))
    for x in range(0, 1080, 200):
        d.line([x/2, 0, x/2, 960], fill=(0,255,255), width=1); d.text((x/2+2, 12), str(x), fill=(0,255,255))
    d.text((300, 940), '%.3f' % t, fill=(255,255,255))
    tiles.append(im)
cols = 4
rows = (len(tiles)+cols-1)//cols
S = Image.new('RGB', (540*cols, 960*rows))
for i, im in enumerate(tiles): S.paste(im, ((i%cols)*540, (i//cols)*960))
S.save(out, quality=88)
