# scan every transcript-like file once, index lines -> pickle, then grep
import os,json,re,sys,pickle
roots=['research','projects','X:/Claude Projects/Abundance Wisdom']
out=[]
seen=set()
def add(f,a,b,t): out.append((f,a,b,t))
for r in roots:
    for dp,dn,fn in os.walk(r):
        dn[:]=[d for d in dn if d not in('node_modules','.git','frames','hf-graphics','api','yt_api_cache')]
        for n in fn:
            p=os.path.join(dp,n).replace('\\','/')
            l=n.lower()
            try:
                if l.endswith('.json') and os.path.getsize(p)<12e6 and re.search('word|scan|asr|transcript|scout|seg',p.lower()):
                    d=json.load(open(p,encoding='utf8'))
                    segs=None
                    if isinstance(d,dict): segs=d.get('segments') or d.get('segs') or d.get('lines') or (d.get('clips')) 
                    elif isinstance(d,list): segs=d
                    if not segs: continue
                    if isinstance(segs,dict): continue
                    W=[]
                    for s in segs:
                        if isinstance(s,dict):
                            if 'text' in s and 'start' in s: add(p,s['start'],s.get('end'),s['text'].strip())
                            elif 'words' in s and isinstance(s['words'],list): W+=s['words']
                            elif ('w' in s or 'word' in s) and 'start' in s: W.append(s)
                        elif isinstance(s,(list,tuple)) and len(s)>=3 and isinstance(s[2],str): add(p,s[0],s[1],s[2])
                    cur=[]
                    for w in W:
                        if not isinstance(w,dict): continue
                        cur.append(w)
                        if len(cur)>=22:
                            add(p,cur[0].get('start'),cur[-1].get('end'),' '.join(str(x.get('w') or x.get('word')) for x in cur)); cur=[]
                    if cur: add(p,cur[0].get('start'),cur[-1].get('end'),' '.join(str(x.get('w') or x.get('word')) for x in cur))
                elif l.endswith(('.txt','.srt','.vtt')) and os.path.getsize(p)<3e6:
                    for i,line in enumerate(open(p,encoding='utf8',errors='ignore')):
                        line=line.strip()
                        if line: add(p,None,None,line[:400])
            except Exception as e: pass
pickle.dump(out,open('research/aw-next-three-2026-12-11/tscan.pkl','wb'))
print(len(out), len(set(o[0] for o in out)))
