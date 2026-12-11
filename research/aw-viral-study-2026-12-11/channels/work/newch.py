import json,glob,os,re,collections,sys
idx={}
for f in glob.glob('research/deep-research-2026-11-14/yt_api_cache/*.json')+glob.glob('research/aw-theory-book-2026-12-05/api/**/*.json',recursive=True):
    try:d=json.load(open(f,encoding='utf8'))
    except Exception: continue
    if not isinstance(d,dict): continue
    mt=os.path.getmtime(f)
    for it in d.get('items') or []:
        if not isinstance(it.get('id'),str) or 'statistics' not in it or 'contentDetails' not in it or 'snippet' not in it: continue
        s=it['snippet']; m=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',it['contentDetails'].get('duration','') or '')
        sec=(int(m[1] or 0)*3600+int(m[2] or 0)*60+int(m[3] or 0)) if m else 0
        r=(mt,int(it['statistics'].get('viewCount',0) or 0),s.get('publishedAt','')[:10],sec,s.get('channelTitle','?'),s.get('channelId','?'),s.get('title',''),it['id'])
        if it['id'] not in idx or idx[it['id']][0]<mt: idx[it['id']]=r
print(len(idx))
by=collections.defaultdict(list)
for r in idx.values():
    if '2026-09-25'<=r[2]<='2026-12-04' and 0<r[3]<=180: by[(r[4],r[5])].append(r)
rows=[]
for k,v in by.items():
    n=len(v);h=sum(x[1]>=500000 for x in v)
    if h>=3: rows.append((h,n,k,sorted(v,key=lambda x:-x[1])[:3],sorted(x[3] for x in v)[n//2]))
rows.sort(key=lambda r:(-r[0]))
for h,n,k,t,md in rows[:140]: print(f"{h}/{n}\t{md}s\t{k[0][:28]}\t{k[1]}\t"+' | '.join(x[6][:52] for x in t))
