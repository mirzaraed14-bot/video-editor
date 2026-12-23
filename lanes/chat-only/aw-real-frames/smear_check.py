# smear_check.py <timeline> <stageA_real.mov> <stageT.mov> [S.. S..]   (needs numpy)
# WHERE TO LOOK: the places where the Topaz picture strays furthest from the real footage (a hand wiped off a mouth, a ghosted finger, a bent nose).
# Each finished frame is compared with the real frame before it and the one after it, in small blurred blocks, and the closer of the two counts, relative to the shot's own usual level.
# It lists spots to view at full size; it does not judge them. Found on Speed's teacher S19, 22 Dec (her hand crossing her mouth).
import sys,json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
T=json.load(open(sys.argv[1],encoding='utf-8')); want=set(sys.argv[4:]); W,H=270,480; B=15
def rd(p): return np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-an','-vf','scale=%d:%d:flags=area,format=gray,gblur=sigma=1.5'%(W,H),'-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,H,W).astype(np.int16)
with ThreadPoolExecutor(2) as ex: A,Z=ex.map(rd,sys.argv[2:4])
bl=lambda d: np.abs(d).reshape(H//B,B,W//B,B).mean((1,3))
for s in T['shots']:
    if want and s['id'] not in want: continue
    a,b=round(s['t0']*60),min(round(s['t1']*60),len(A),len(Z)); ch=[a]+[i for i in range(a+1,b) if np.abs(A[i]-A[i-1]).mean()>=.08]
    if len(ch)<4: print(s['id'],'still, skipped'); continue
    off=np.median([(Z[i]-A[i]).mean() for i in ch]); r=np.zeros((b-a,H//B,W//B))
    for i in range(a,b):
        p=max(c for c in ch if c<=i); q=min([c for c in ch if c>i] or [p]); e=bl(Z[i]-A[p]-off); r[i-a]=e if i in ch else np.minimum(e,bl(Z[i]-A[q]-off))
    base=np.median(r,axis=0)+1.; m=(r-base); m[:, :2]=0; pk=m.max((1,2)); o=[]; used=np.zeros(b-a,bool)
    for _ in range(3):
        k=int(np.argmax(np.where(used,-1,pk))); y,x=np.unravel_index(np.argmax(m[k]),m[k].shape); lo=hi=k
        if pk[k]<6: break
        while lo>0 and pk[lo-1]>.5*pk[k]: lo-=1
        while hi<b-a-1 and pk[hi+1]>.5*pk[k]: hi+=1
        used[max(0,lo-3):hi+4]=True; o.append('%d-%d (peak %d: %.0f at x%d y%d)'%(a+lo,a+hi,a+k,pk[k],(x+.5)*B*4,(y+.5)*B*4))
    print(s['id'],s.get('setup',''),'look at:','; '.join(o) or 'nothing over 6')
