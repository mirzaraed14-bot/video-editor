import json,glob,os,datetime as dt,re
W={x['id']:x for x in json.load(open('../../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json',encoding='utf-8'))}
L=json.load(open('../aw_last50_2026-12-11_1550PKT.json',encoding='utf-8'))
pub={i['id']:i['snippet']['publishedAt'] for i in L['items']}
for i in L['items']: W.setdefault(i['id'],dict(id=i['id'],title=i['snippet']['title'],date=i['snippet']['publishedAt'][:10]))
reads={}
def walk(o,t):
    if isinstance(o,dict):
        i=o.get('id')
        if isinstance(i,str) and i in W and isinstance(o.get('statistics'),dict) and 'viewCount' in o['statistics']:
            reads.setdefault(i,set()).add((t,int(o['statistics']['viewCount'])))
            p=o.get('snippet',{}).get('publishedAt')
            if p: pub[i]=p
        for v in o.values(): walk(v,t)
    elif isinstance(o,list):
        for v in o: walk(v,t)
n=0; keys=set()
FILES=glob.glob('../../deep-research-2026-11-14/yt_api_cache/*.json')+['../aw_last50_2026-12-11_1550PKT.json']
for d in glob.glob('../../aw*/'):
    FILES+=glob.glob(d+'*.json')+glob.glob(d+'*/*.json')+glob.glob(d+'*/*/*.json')
FILES=[f for f in FILES if os.path.getsize(f)<8e6 and ((h:=open(f,'rb').read()).find(b'viewCount')>=0)]
print(len(FILES))
for f in FILES:
    try: j=json.load(open(f,encoding='utf-8'))
    except Exception: continue
    if isinstance(j,dict): keys|=set(list(j.keys())[:6])
    t=None
    if isinstance(j,dict):
        for k in ('t','time','fetched','fetched_at','ts','when'):
            if k in j: t=j[k]; break
    if isinstance(t,(int,float)): t=dt.datetime.fromtimestamp(t,dt.timezone.utc)
    elif isinstance(t,str):
        try: t=dt.datetime.fromisoformat(t.replace('Z','+00:00')); t=t if t.tzinfo else t.astimezone(dt.timezone.utc)
        except Exception: t=None
    if t is None: t=dt.datetime.fromtimestamp(os.path.getmtime(f),dt.timezone.utc)
    walk(j,t); n+=1
print(n,'files; keys',keys)
out={}
for i,s in reads.items():
    if i not in pub: continue
    p=dt.datetime.fromisoformat(pub[i].replace('Z','+00:00'))
    r=sorted((round((t-p).total_seconds()/3600,1),v) for t,v in s)
    c=[]
    mx=0
    for h,v in r:
        if v<mx: continue   # mtime later than true read -> drop lower/out of order
        if c and v==c[-1][1]: continue
        c.append((h,v)); mx=v
    out[i]=dict(title=W[i]['title'],pub=pub[i],curve=c)
json.dump(out,open('work/growth_api.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
for i,o in sorted(out.items(),key=lambda z:z[1]['pub']):
    if o['pub']>='2026-10-10' : print(i,o['pub'][:16],o['title'][:38],[(h,v) for h,v in o['curve']][:14])
