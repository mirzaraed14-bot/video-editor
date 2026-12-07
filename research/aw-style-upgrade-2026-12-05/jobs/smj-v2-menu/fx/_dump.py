import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X
from PIL import Image
for n in [int(a) for a in sys.argv[1:]]:
    f = X.engine_frame(n, transitions=False, captions=True)
    Image.fromarray((f.clamp(0,1).permute(1,2,0).cpu().numpy()*255).astype('uint8')).save(os.path.join(X.WORK, 'f%d.png' % n))
