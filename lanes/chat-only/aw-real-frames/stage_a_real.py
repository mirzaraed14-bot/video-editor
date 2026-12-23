# stage_a_real.py <job's build/stage_a.py> render <out.mov> [a:b]      GPU, through gpuq
# Runs a job's own stage_a.py, unchanged on disk, with one change in memory: every output frame is a REAL source frame, held until the next real one.
# No optical-flow in-between is ever made (22 Dec 2026: they melted Paris's nose and tore Letterman's collar for 2-3 frames at a time).
# The head lock follows the same real frame. A frame within 2 % of the next real frame uses that next one (Kai: s0 rounded to 0.002 frame before the grid).
import sys
path=sys.argv[1]; src=open(path,encoding='utf-8').read(); done=[]
def swap(old,new,need):
    global src
    n=src.count(old)
    if n!=1:
        if need: sys.exit('stage_a_real: expected 1 of %r in %s, found %d. Do not render; tell the hub.'%(old[:60],path,n))
        return
    src=src.replace(old,new); done.append(old[:40])
i0="fr = 0.0 if ib == ia else min(max((x - ia) / (ib - ia), 0.0), 1.0)"
swap(i0,i0+"; ia = ib if fr > 0.98 else ia; fr = 0.0",True)
swap("if a < 0.02 or i in cut_after:","if a <= 0.98 or i in cut_after:",False)           # interp_frame (slowed or 25p shots)
swap("i = int(math.floor(x)); a = x - i\n        img = src.get((i + 0.5) / src.fps)","i = int(math.floor(x + 0.02)); a = 0.0\n        img = src.get((i + 0.5) / src.fps)",False)   # slowed overlays
print('stage_a_real: real frames only,',len(done),'places patched in memory',flush=True)
sys.argv=[path]+sys.argv[2:]; g={'__name__':'__main__','__file__':path}; exec(compile(src,path,'exec'),g)
