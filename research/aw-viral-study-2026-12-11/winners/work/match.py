import json,subprocess,numpy as np,re,sys
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('../../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json',encoding='utf-8'))
def dur(s):
    m=re.match(r'PT(?:(\d+)M)?(?:(\d+)S)?',s); return int(m[1] or 0)*60+int(m[2] or 0)
T=[x for x in d if x['date']>='2026-01' and dur(x['dur'])<=90]
W,H=45,80
def norm(a):
    a=a.astype(np.float32); a=a-a.mean(); n=np.linalg.norm(a); return a/(n+1e-6)
ref={}
for x in T:
    L=[]
    for n in (1,2,3):
        im=Image.open(f"work/yt/{x['id']}_{n}.jpg").convert('L'); w,h=im.size
        vw=h*9/16; im=im.crop((int((w-vw)/2)+3,2,int((w+vw)/2)-3,h-2)).resize((W,H),Image.BILINEAR)
        L.append(norm(np.asarray(im)).ravel())
    ref[x['id']]=(dur(x['dur']),L)
C=json.load(open('work/disk_vertical.json',encoding='utf-8'))
C=[c for c in C if 0.5<c['w']/c['h']<0.63 and any(-1.6<=c['d']-v[0]<=1.6 for v in ref.values())]
print(len(C),file=sys.stderr,flush=True)
def frames(p,t):
    o=subprocess.run(['ffmpeg','-v','error','-nostdin','-ss',f'{max(0,t-1.0):.2f}','-t','2','-i',p,'-an','-vf',f'fps=5,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True,timeout=120).stdout
    a=np.frombuffer(o,np.uint8); k=len(a)//(W*H)
    return [norm(f).ravel() for f in a[:k*W*H].reshape(k,-1)] if k else []
def job(c):
    try: F=[np.array(frames(c['p'],c['d']*q)) for q in (.25,.5,.75)]
    except Exception as e: return []
    out=[]
    for i,(dd,L) in ref.items():
        if abs(c['d']-dd)>1.6: continue
        s=[float((f@l).max()) if len(f) else 0 for f,l in zip(F,L)]
        out.append((i,round(float(np.mean(s)),3),[round(z,2) for z in s],c['p'],round(c['d'],2),c['m'],c['w'],c['h'],c['fps']))
    return out
res=[]
with ThreadPoolExecutor(8) as ex:
    for n,r in enumerate(ex.map(job,C)):
        res+= [z for z in r if z[1]>0.5]
        if n%400==0: print(n,file=sys.stderr,flush=True)
best={}
for r in res: best.setdefault(r[0],[]).append(r)
for k in best: best[k]=sorted(best[k],key=lambda r:-r[1])[:8]
json.dump(best,open('work/matches.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
for x in sorted(T,key=lambda x:x['date']):
    b=best.get(x['id'],[]); t=b[0] if b else None
    print(('HIT ' if int(x['views'])>=5e5 else '    ')+x['id'],x['date'],x['dur'],x['views'],x['title'][:45],'|',t[1] if t else '-',t[2] if t else '',t[3] if t else '',t[4] if t else '',sep=' ; ')
