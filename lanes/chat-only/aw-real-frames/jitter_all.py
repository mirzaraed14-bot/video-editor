# jitter_all.py <timeline.json> <last version> <new version> [frames of zoom moves to leave out: 1364-1392,1978-2007]     CPU, needs numpy and opencv, about 25 s
# One line per shot: how unevenly the background (left, right) and the head move. New must stay close to old (up to about double, or under 1.5). 22 Dec: held 30 fps under a head lock came out 10 times rougher than smoothed.
import sys,json,subprocess,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as TP
T=json.load(open(sys.argv[1],encoding='utf-8')); files=sys.argv[2:4]; skip=[tuple(map(int,x.split('-'))) for x in (sys.argv[4].split(',') if len(sys.argv)>4 and sys.argv[4] else [])]; W,H=540,960
def run(f):
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-threads','4','-i',f,'-an','-vf','scale=540:960:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
    B=((0,120,130,330),(410,120,130,330),(190,180,180,260)); win=[cv2.createHanningWindow((w,h),cv2.CV_32F) for x,y,w,h in B]; out=[]; prev=None
    while True:
        b=p.stdout.read(W*H)
        if len(b)<W*H: break
        c=np.frombuffer(b,np.uint8).reshape(H,W).astype(np.float32); out.append([(0,0)]*3 if prev is None else [cv2.phaseCorrelate(prev[y:y+h,x:x+w],c[y:y+h,x:x+w],q)[0] for (x,y,w,h),q in zip(B,win)]); prev=c
    return 2*np.array(out)
with TP(2) as ex: M=list(ex.map(run,files))
print('shot  frames   jerk left/right/head   OLD              NEW            still head frames old/new')
for s in T['shots']:
    a,b=round(s['t0']*60)+10,round(s['t1']*60)-10
    if b-a<16: continue
    r=[]; st=[]
    for m in M:
        d=np.diff(m[a:b],axis=0); keep=np.array([not any(x-2<=a+1+i<=y+2 for x,y in skip) for i in range(len(d))]); e=(d**2).sum(2)[keep]; r.append(np.sqrt(np.median(np.sort(e,0)[:max(int(.98*len(e)),1)],axis=0)*0+np.sort(e,0)[:max(int(.98*len(e)),1)].mean(0))); st.append(100*(np.hypot(*m[a:b,2].T)<.15).mean())
    print('%-4s %-5s %4d-%4d  %5.1f %5.1f %5.1f   |  %5.1f %5.1f %5.1f   |  %3.0f%% %3.0f%%'%(s['id'],s['setup'],a,b,*r[0],*r[1],*st))
