# hold_check.py <timeline.json> <stageA_real.mov>     CPU, needs numpy. How long each real frame is held, per shot. Good: only 1-3 for 24-60 fps footage. Runs of 4+ mean a slowed or very low-rate shot.
import sys,json,subprocess,numpy as np
from collections import Counter
T=json.load(open(sys.argv[1],encoding='utf-8')); W,H=216,384; N=T['frames']
p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i',sys.argv[2],'-an','-vf','scale=%d:%d:flags=area,format=gray'%(W,H),'-f','rawvideo','-'],stdout=subprocess.PIPE); prev=None; d=[]
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    c=np.frombuffer(b,np.uint8).astype(np.int16); d.append(999. if prev is None else float(np.abs(c-prev).mean())); prev=c
print('frames',len(d),'of',N)
for s in T['shots']:
    a,b=round(s['t0']*60),round(s['t1']*60); runs=[]; c=1
    for i in range(a+1,min(b,len(d))):
        if d[i]<.08: c+=1
        else: runs.append(c); c=1
    runs.append(c); r=len(runs)/(b-a)*60; long=[x for x in runs[1:-1] if x>=4]
    print('%-4s %-5s %4d frames, about %2.0f real fps, holds %s%s'%(s['id'],s['setup'],b-a,r,dict(sorted(Counter(runs).items())),'   <-- LOOK: %d holds of 4+'%len(long) if long else ''))
