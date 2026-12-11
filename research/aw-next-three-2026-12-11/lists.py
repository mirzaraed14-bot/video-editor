import json,sys
sys.stdout.reconfigure(encoding='utf8')
d=json.load(open('research/aw-viral-study-2026-12-11/aw_last50_2026-12-11_1550PKT.json',encoding='utf8'))
print("LAST50")
for x in d['items']:
    print(x['statistics'].get('viewCount'), x['snippet']['publishedAt'][:10], x['snippet']['title'][:80])
ds=json.load(open('research/aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json',encoding='utf8'))
it=ds if isinstance(ds,list) else ds.get('items',ds)
it=it if isinstance(it,list) else list(it.values())
out=[]
for x in it:
    if 'snippet' in x: out.append((x['snippet']['publishedAt'][:10],int(x['statistics'].get('viewCount',0)),x['snippet']['title']))
    else: out.append((str(x.get('published') or x.get('publishedAt') or x.get('date'))[:10],x.get('views'),x.get('title')))
print("2026 before")
for o in sorted(out):
    if '2026-01'<=o[0]<'2026-09-20': print(o[0],o[1],o[2][:80])
f=json.load(open('research/aw-viral-study-2026-12-11/channels/work/flair_all.json',encoding='utf8'))
print("FLAIR",type(f),len(f)); 
fi=f if isinstance(f,list) else list(f.values())
print(str(fi[0])[:600])
