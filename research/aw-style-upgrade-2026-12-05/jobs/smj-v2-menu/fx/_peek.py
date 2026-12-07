import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X
from PIL import Image
import numpy as np
D=os.path.join(X.WORK,'e10')
for n in [int(a) for a in sys.argv[1:]]:
    x=X.engine_frame(n, transitions=True, captions=True)
    im=(x.clamp(0,1)*255).byte().permute(1,2,0).cpu().numpy()
    Image.fromarray(im).save(os.path.join(D,'peek_%d.jpg'%n),quality=90)
