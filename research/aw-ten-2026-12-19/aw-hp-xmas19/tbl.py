import json,sys,glob,subprocess,os
A=sys.argv[1]
ids={}
for f in sorted(glob.glob(A+'/s*_*.json')):
    d=json.load(open(f,encoding='utf-8'))
    for it in d.get('items',[]):
        ids.setdefault(it['id']['videoId'],os.path.basename(f).split('_')[0])
have={}
for f in glob.glob(A+'/v*.json'):
    for it in json.load(open(f,encoding='utf-8')).get('items',[]): have[it['id']]=it
need=[i for i in ids if i not in have]
n=len(glob.glob(A+'/v*.json'))
for k in range(0,len(need),50):
    n+=1; out=f'{A}/v{n}.json'
    r=subprocess.run([sys.executable,'-I','research/deep-research-2026-11-14/yt_api.py','aw-hp-xmas19','videos','part=snippet,statistics,contentDetails','id='+','.join(need[k:k+50])],capture_output=True,text=True,encoding='utf-8')
    open(out,'w',encoding='utf-8').write(r.stdout)
    for it in json.loads(r.stdout).get('items',[]): have[it['id']]=it
rows=[]
for i,src in ids.items():
    it=have.get(i)
    if not it: continue
    s=it['statistics']; rows.append((int(s.get('viewCount',0)),int(s.get('likeCount',0) or 0),it['snippet']['publishedAt'][:10],src,i,it['snippet']['channelTitle'][:22],it['snippet']['title'][:90]))
rows.sort(reverse=True)
with open(A+'/TABLE.txt','w',encoding='utf-8') as f:
    for r in rows: f.write('%10d %8d %s %-3s %s %-22s %s\n'%r)
print(len(rows))
