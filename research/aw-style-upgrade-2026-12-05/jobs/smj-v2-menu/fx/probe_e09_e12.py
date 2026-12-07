import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X
from PIL import Image
import numpy as np
ts = [14.0, 14.85, 15.5, 16.2, 17.0, 17.15, 22.0, 23.0, 23.5, 23.9]
tiles = []
for t in ts:
    n = int(round(t*X.FPS))
    f = X.engine_frame(n, transitions=True, captions=True)
    a = (f.clamp(0,1).permute(1,2,0).cpu().numpy()*255).astype(np.uint8)
    Image.fromarray(a).save(os.path.join(X.WORK, 'probe_%05.2f.jpg' % t), quality=90)
    print(t, n, flush=True)
for t in ts:
    tiles.append(Image.open(os.path.join(X.WORK, 'probe_%05.2f.jpg' % t)).resize((324, 576)))
S = Image.new('RGB', (324*5, 576*2))
for i, im in enumerate(tiles):
    S.paste(im, ((i % 5)*324, (i//5)*576))
S.save(os.path.join(X.WORK, 'probe_sheet.jpg'), quality=88)
for nm in ['Pop 1.wav','Pop 2.wav','Bubble Pop.wav','Mouse Click 1.wav','Mouse Click 2.wav','Mac SFX 01.wav','Mac SFX 03.wav','Mac SFX 04.wav','Mac SFX 05.wav','Mac SFX 06.wav','Mac SFX 07.wav','Mac SFX 08.wav','Phone Vibrate (synth).wav','Deep Whoosh 1.wav','Deep Whoosh 2.wav','Deep Whoosh 3.wav','Deep Whoosh 4.wav']:
    try: print(nm, round(X.tonal_prominence(os.path.join(X.SFX, nm)),1))
    except Exception as e: print(nm, 'ERR', e)
for nm in ['cm_wind.wav','cm_softs.wav','cm_brush.wav','cm_clean.wav','cm_wide.wav']:
    print(nm, round(X.tonal_prominence(os.path.join(X.ROOT,'projects','speed-bought-mom-a-house','build','sfx',nm)),1))
