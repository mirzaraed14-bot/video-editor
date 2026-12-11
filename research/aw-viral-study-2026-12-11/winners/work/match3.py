import json,subprocess,numpy as np,re,sys,datetime as dt
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
d=json.load(open('../../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json',encoding='utf-8'))
def dur(s):
    m=re.match(r'PT(?:(\d+)M)?(?:(\d+)S)?',s); return int(m[1] or 0)*60+int(m[2] or 0)
T=[x for x in d if x['date']>='2026-01' and dur(x['dur'])<=90]
W,H=45,80
def norm(a):
    a=a.astype(np.float32); a=a-a.mean(); return (a/(np.linalg.norm(a)+1e-6)).ravel()
ref={}
for x in T:
    L=[]
    for n in (1,2,3):
        im=Image.open(f"work/yt/{x['id']}_{n}.jpg").convert('L'); w,h=im.size; vw=h*9/16
        L.append(norm(np.asarray(im.crop((int((w-vw)/2)+3,2,int((w+vw)/2)-3,h-2)).resize((W,H),Image.BILINEAR))))
    ref[x['id']]=(dur(x['dur']),np.array(L),dt.date.fromisoformat(x['date']))
C=json.load(open('work/disk_vertical.json',encoding='utf-8'))
lo,hi=int(sys.argv[1]),int(sys.argv[2]); tol=float(sys.argv[3]); root=sys.argv[4]; outn=sys.argv[5]
only=set(sys.argv[6].split(',')) if len(sys.argv)>6 else None
cand={}
def hasaud(p): return b'audio' in subprocess.run(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream=codec_type','-of','csv=p=0',p],capture_output=True).stdout
for c in C:
    if root not in c['p'] or not 0.5<c['w']/c['h']<0.63: continue
    m=dt.date.fromisoformat(c['m'])
    ids=[i for i,(dd,_,p) in ref.items() if (not only or i in only) and lo<=(p-m).days<=hi and abs(c['d']-dd)<=tol]
    if ids and hasaud(c['p']): cand[c['p']]=(c,ids)
print(len(cand),round(sum(c['s'] for c,_ in cand.values())/1e9,1),'GB',file=sys.stderr,flush=True)
def job(a):
    c,ids=a
    try: o=subprocess.run(['ffmpeg','-v','error','-nostdin','-i',c['p'],'-an','-vf',f'fps=4,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True,timeout=300).stdout
    except Exception: return []
    a=np.frombuffer(o,np.uint8); k=len(a)//(W*H)
    if not k: return []
    F=np.array([norm(x) for x in a[:k*W*H].reshape(k,-1)])
    out=[]
    for i in ids:
        s=(F@ref[i][1].T).max(0); out.append((i,round(float(s.mean()),3),[round(float(z),2) for z in s],c['p'],round(c['d'],2),c['m'],c['w'],c['h'],c['fps']))
    return out
import os
best={}
if os.path.exists(outn+'.part'):
    for k,v in json.load(open(outn+'.part',encoding='utf-8')).items(): best.setdefault(k,[]).extend([tuple(z) for z in v])
done=lambda i: any(z[1]>2 for z in best.get(i,[]))
def pr(c):
    n=c['p'].split('/')[-1].lower(); return (0 if 'final' in n and 'yt' in n else 1 if 'final' in n else 2 if c['p'].endswith('.mp4') else 3, c['s'])
hits=lambda ids: any(int(x['views'])>=5e5 and x['id'] in ids for x in T)
order=sorted(cand.values(),key=lambda a:pr(a[0]))
def job0(a):
    a=(a[0],[i for i in a[1] if not done(i)])
    if not a[1]: return []
    r=job(a)
    for z in r: best.setdefault(z[0],[]).append(z)
    return []
with ThreadPoolExecutor(4) as ex:
    for n_,r in enumerate(ex.map(job0,order)):
        if n_%20==0: print(n_,file=sys.stderr,flush=True); json.dump(best,open(outn+".part","w",encoding="utf-8"),ensure_ascii=False)
for k in best: best[k]=sorted(best[k],key=lambda r:-r[1])[:6]
json.dump(best,open(outn,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
for x in sorted(T,key=lambda x:x['date']):
    if only and x['id'] not in only: continue
    b=best.get(x['id']); t=b[0] if b else None
    print(('HIT ' if int(x['views'])>=5e5 else '    ')+x['id'],x['date'],x['dur'],x['views'],x['title'][:42],(t[1],t[2],t[3].split('/')[-1],t[4],t[5],f'{t[6]}x{t[7]}') if t else '-',sep=' ; ')
