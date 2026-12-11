import os,re,json,sys
ids={}
base='research/aw-theory-book-2026-12-05/tables'
for lab in ['bolt','peakz','hallofgame','ilovebasketball','musicmedia','bzclips','chaznba','frankiebasket','score81','nbaimpact','athletesclub','demflix','worstplayer','visualmindset','maygoescrazy']:
    p=f'{base}/{lab}.tsv'
    if not os.path.exists(p): continue
    for l in open(p,encoding='utf8'):
        m=re.search(r'(?<![\w-])([\w-]{11})(?![\w-])',l)
        for x in re.findall(r'(?<![\w-])([\w-]{11})(?![\w-])',l)[:1]: ids[x]=lab
d='research/aw-winner-hunt-2026-12-09/real-footage-peers/work/api'
for r,_,fs in os.walk(d):
    for f in fs:
        if f.endswith('.json'):
            try: t=open(os.path.join(r,f),encoding='utf8').read()
            except: continue
            for x in set(re.findall(r'"(?:videoId|id)":\s*"([\w-]{11})"',t)): ids.setdefault(x,f[:-5])
print(len(ids))
out=[]
for root in ['projects','research','X:/Claude Projects/Abundance Wisdom']:
    for r,ds,fs in os.walk(root):
        ds[:]=[q for q in ds if q not in('node_modules','.git')]
        for f in fs:
            if f.lower().endswith(('.mp4','.mkv','.webm','.mov')):
                for x in re.findall(r'(?<![A-Za-z0-9-])([\w-]{11})(?![A-Za-z0-9-])',f):
                    if x in ids: out.append((ids[x],x,os.path.join(r,f),os.path.getsize(os.path.join(r,f))//1000))
for o in sorted(set(out)): print(*o,sep='\t')
