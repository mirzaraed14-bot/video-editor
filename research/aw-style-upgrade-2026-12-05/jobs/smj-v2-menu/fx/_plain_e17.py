import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X
out = os.path.join(X.WORK, 'e17', 'plain.mp4')
X.fxh.render_clip(20.9, 22.9, out, audio=False, cta=True)
print('ok')
