"""extract.py [ids...] : silent. For each sample row with a file -> frames/<CODE>/{open,body1..,mini}.jpg, cuts.json, a.wav (codes hide the title and the views)."""
import sys,os,subprocess,json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor
W,H=216,384
f=ImageFont.truetype('arialbd.ttf',18); f2=ImageFont.truetype('arialbd.ttf',13)
def run(s):
    code,p=s['code'],s['path']; out=f'frames/{code}'
    if os.path.exists(f'{out}/mini.jpg'): return code+' have'
    os.makedirs(out,exist_ok=True)
    pr=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','json',p],capture_output=True,text=True).stdout)
    D=float(pr['format']['duration']); a,b=map(int,pr['streams'][0]['r_frame_rate'].split('/')); fps=a/b
    # one decode: 15 fps at W x H, plus the wav
    c=['ffmpeg','-v','error','-nostdin','-y','-i',p,'-map','0:v:0','-vf',f'fps=15,scale={W}:{H},format=rgb24','-f','rawvideo','-']
    q=subprocess.run(c,capture_output=True); o=q.stdout; k=len(o)//(W*H*3)
    if not os.path.exists(f'{out}/a.wav'): subprocess.run(['ffmpeg','-v','error','-nostdin','-y','-i',s.get('apath') or p,'-map','0:a:0?','-ac','1','-ar','16000',f'{out}/a.wav'],capture_output=True)
    if k<30: return f'{code} FAILED {p} {q.stderr[-300:]}'
    X=np.frombuffer(o[:k*W*H*3],np.uint8).reshape(k,H,W,3)
    at=lambda t: X[min(k-1,int(round(t*15)))]
    def sheet(T,name,cols,w=W,h=H,fo=f,q=80):
        rows=-(-len(T)//cols); S=Image.new('RGB',(cols*(w+4),rows*(h+4)),'white')
        for i,t in enumerate(T):
            im=Image.fromarray(at(t)); im=im.resize((w,h),Image.LANCZOS) if w!=W else im
            d=ImageDraw.Draw(im); d.rectangle((0,0,fo.size*3.1,fo.size+3),fill='black'); d.text((2,0),f'{t:.1f}s',font=fo,fill='yellow'); S.paste(im,((i%cols)*(w+4),(i//cols)*(h+4)))
        S.save(f'{out}/{name}.jpg',quality=q)
    op=[i/2 for i in range(10)]; bo=[i+.5 for i in range(5,int(D)) ]+[max(0,D-0.15)]
    sheet(op,'open',5)
    for j in range(0,len(bo),21): sheet(bo[j:j+21],f'body{j//21+1}',7)
    sheet(op+bo,'mini',13,118,210,f2,78)
    Y=X[:,27:246,::1][:, ::4, ::4].astype(np.float32)   # upper 2/3, above most captions
    d=np.abs(Y[1:]-Y[:-1]).mean((1,2,3)); cuts=[]
    for i in range(len(d)):
        lo=np.median(d[max(0,i-8):i+9])
        if d[i]>14 and d[i]>3.0*lo+4 and d[i]==d[max(0,i-2):i+3].max():
            t=(i+1)/15
            if not cuts or t-cuts[-1]>0.25: cuts.append(round(t,2))
    json.dump(dict(dur=round(D,2),fps=round(fps,2),cuts=cuts,n_cuts=len(cuts),cuts_per_10s=round(len(cuts)/D*10,2),cuts_first3s=sum(c<=3 for c in cuts)),open(f'{out}/cuts.json','w'))
    return f'{code} {D:.1f}s {fps:.0f}fps cuts {len(cuts)}'
S=[s for s in json.load(open('work/sample.json',encoding='utf-8')) if s['path'] and (len(sys.argv)<2 or s['id'] in sys.argv[1:])]
S.sort(key=lambda s:s['path'])
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(run,S): print(r,flush=True)
print('DONE')
