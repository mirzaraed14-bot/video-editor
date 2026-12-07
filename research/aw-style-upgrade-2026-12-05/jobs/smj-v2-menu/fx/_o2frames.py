import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X
from PIL import Image
D=os.path.join(X.WORK,'e14_frames')
for n in range(1641,1743):
    x=X.engine_frame(n, transitions=False, captions=False)
    im=(x.clamp(0,1)*255).byte().permute(1,2,0).cpu().numpy()
    Image.fromarray(im).save(os.path.join(D,'f%d.png'%n))
