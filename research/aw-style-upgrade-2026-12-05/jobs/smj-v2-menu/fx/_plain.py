import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fxlib as X
for t0,t1,nm in ((19.6,22.2,'a'),(27.2,29.3,'b')):
    out=os.path.join(X.WORK,'e10','plain_%s.mp4'%nm)
    X.fxh.render_clip(t0,t1,out,audio=False,cta=True)
    n=int(round((t1-t0)*60))
    X.fxh.strip(out,0,n-1,out.replace('.mp4','_strip.jpg'),w=240,cols=10,step=6,label_off=int(round(t0*60)))
