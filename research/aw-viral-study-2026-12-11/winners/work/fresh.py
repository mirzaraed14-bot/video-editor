import json,os,subprocess,random,collections
from PIL import Image,ImageDraw,ImageFont
S=json.load(open('work/sample.json',encoding='utf-8')); have={s['id'] for s in S}
M=json.load(open('MASTERS-ON-DISK.json',encoding='utf-8'))
items=[(i,m['path']) for i,m in (M.items() if isinstance(M,dict) else [(x['id'],x) for x in M]) if i not in have]
A=[(s['code'],s['path'],s.get('apath')) for s in S if s['path'] and s['code']!='S61']
print('fresh',len(items),'old',len(A))
allx=[(c,p,a) for c,p,a in A]+[(i,p,None) for i,p in items]
random.seed(99); random.shuffle(allx); key={}
os.makedirs('blind/open',exist_ok=True); os.makedirs('work/open',exist_ok=True)
for n,(c,p,a) in enumerate(allx,1):
    k=f'T{n:03d}'; key[k]=c; o=f'work/open/{k}.jpg'
    if not os.path.exists(o): subprocess.run(['ffmpeg','-v','error','-y','-ss','0','-t','3.2','-i',p,'-an','-vf','fps=2.5,scale=180:320,tile=8x1','-frames:v','1',o])
    w=f'work/open/{k}.wav'
    if not os.path.exists(w): subprocess.run(['ffmpeg','-v','error','-y','-t','9','-i',a or p,'-vn','-ac','1','-ar','16000',w])
json.dump(key,open('work/open_key.json','w'))
print(len(key),sum(os.path.exists(f'work/open/{k}.jpg') for k in key),sum(os.path.exists(f'work/open/{k}.wav') for k in key))
