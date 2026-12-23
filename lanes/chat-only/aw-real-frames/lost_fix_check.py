# lost_fix_check.py <last version> <new version> [min]     CPU, about 15 s per pair
# Lists spans where the new picture differs from the last one in a whole AREA (banner back, patch gone, crop changed), not in fine detail or motion.
# 22 Dec: Dumbledore v4 was rebuilt from stageA_real and lost v3's painted-out TV banner. Every span listed must be looked at side by side.
import sys,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
W,H=54,96; lim=float(sys.argv[3]) if len(sys.argv)>3 else 14
def rd(f):
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-threads','4','-i',f,'-an','-vf','scale=%d:%d:flags=area,format=rgb24'%(W,H),'-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3).astype(np.float32)
with TP(2) as ex: a,b=ex.map(rd,sys.argv[1:3])
n=min(len(a),len(b)); print('frames',len(a),len(b))
d=np.abs(a[:n]-b[:n]).mean(3)                                  # per cell
g=d.reshape(n,12,8,6,9).mean((2,4))                            # 12 x 6 blocks of 160 x 180 px
m=g.reshape(n,-1); area=(g>lim).sum((1,2)); hit=area>=2; i=0
while i<n:
    if hit[i]:
        j=i
        while j+1<n and hit[j+1:j+7].any(): j+=1
        p=i+int(np.argmax(m[i:j+1].max(1))); r,c=divmod(int(m[p].argmax()),6)
        if j-i>=3: print('frames %d-%d (%.2f-%.2f s)  worst %d: %.0f at x%d y%d, %d of 72 blocks'%(i,j,i/60,j/60,p,m[p].max(),c*180+90,r*160+80,area[p]))
        i=j+1
    else: i+=1
print('mean difference %.2f'%d.mean())
