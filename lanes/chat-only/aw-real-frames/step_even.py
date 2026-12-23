"""Hidden stutter check: made frames that sit a third of the way along instead of halfway.
jitter_all.py can pass this. Median frame-to-frame change of the step, per shot and window, at 1080 px scale.
usage: python -I step_even.py <timeline.json> <last approved master> <new master>   (cv2 + numpy; CPU only)
FLAG = new over 1.6x old AND over 0.5 px above it. Then look at the steps one by one (shift.py style) before sending it back.
Idea: the Kai session's build/step_evenness.py, 22 Dec 2026."""
import subprocess,sys,json
import numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as TP
T=json.load(open(sys.argv[1],encoding='utf-8')); F=sys.argv[2:4]
B=((0,120,130,330),(410,120,130,330),(190,180,180,260)); Q=[cv2.createHanningWindow((w,h),cv2.CV_32F) for x,y,w,h in B]
def run(a):
    f,s,e=a
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-threads','2','-ss','%.5f'%max(0,s/60-.004),'-i',f,'-frames:v',str(e-s),'-an','-vf','scale=540:960:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    v=np.frombuffer(r,np.uint8).reshape(-1,960,540).astype(np.float32)
    return np.array([[cv2.phaseCorrelate(v[i-1][y:y+h,x:x+w],v[i][y:y+h,x:x+w],q)[0] for (x,y,w,h),q in zip(B,Q)] for i in range(1,len(v))])*2
S=[s for s in T['shots'] if s['t1']-s['t0']>.6]
jobs=[(f,round(s['t0']*60)+10,round(s['t1']*60)-10) for s in S for f in F]
with TP(4) as ex: R=list(ex.map(run,jobs))
n=0
for i,s in enumerate(S):
    m=[[float(np.median(np.hypot(*np.diff(r[:,k],axis=0).T))) for k in range(3)] for r in R[2*i:2*i+2]]
    bad=[b>1.6*a and b-a>.5 for a,b in zip(*m)]; n+=any(bad)
    print('%-4s %-5s %5d-%-5d old %s | new %s %s'%(s['id'],s.get('setup',''),round(s['t0']*60),round(s['t1']*60),' '.join('%.2f'%x for x in m[0]),' '.join('%.2f'%x for x in m[1]),'  <-- FLAG '+'/'.join(w for w,x in zip(('left','right','head'),bad) if x) if any(bad) else ''))
print('flagged shots:',n)
