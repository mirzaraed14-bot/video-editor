import os,sys,json,subprocess,time
from concurrent.futures import ThreadPoolExecutor
roots=["X:/Claude Projects","E:/Premiere Pro Exports","E:/Shorts","E:/Adobe Media Encoder","E:/Downloads","E:/New folder","E:/Bullshit Folder","E:/TRANSFER","E:/YT Downloads","E:/TOPAZ","E:/Recordings","C:/Users/affan/Downloads","C:/Users/affan/Videos","C:/Users/affan/Desktop","C:/Users/affan/Documents"]
skip={'node_modules','.git','$RECYCLE.BIN','parts','chunks','hf-graphics','topaz','topaz_v2'}
files=[]
for r in roots:
    for dp,dn,fn in os.walk(r):
        dn[:]=[d for d in dn if d not in skip and not d.startswith('.')]
        for f in fn:
            if f.lower().endswith(('.mp4','.mov','.mkv','.webm')):
                p=os.path.join(dp,f).replace('\\','/')
                try: s=os.path.getsize(p); m=os.path.getmtime(p)
                except OSError: continue
                if s>2_000_000: files.append((p,s,m))
print(len(files),file=sys.stderr)
def probe(t):
    p,s,m=t
    try:
        o=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','json',p],capture_output=True,text=True,timeout=40).stdout
        j=json.loads(o); st=j['streams'][0]
        return dict(p=p,s=s,m=time.strftime('%Y-%m-%d',time.localtime(m)),w=st['width'],h=st['height'],fps=st['r_frame_rate'],d=float(j['format']['duration']))
    except Exception as e: return None
with ThreadPoolExecutor(12) as ex: out=[x for x in ex.map(probe,files) if x]
out=[x for x in out if x['h']>x['w'] and 15<x['d']<90]
json.dump(out,open('work/disk_vertical.json','w',encoding='utf-8'),indent=0,ensure_ascii=False)
print(len(out))
