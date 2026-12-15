import json,sys,subprocess,os
sys.stdout.reconfigure(encoding='utf-8')
# usage: ls.py <search.json> <out_videos.json>  -> fetch stats for ids via yt_api videos (1 unit) and print sorted
s=json.load(open(sys.argv[1],encoding='utf-8'))
ids=[i['id']['videoId'] for i in s.get('items',[]) if i.get('id',{}).get('videoId')]
if not ids: print('no ids'); sys.exit()
r=subprocess.run([sys.executable,'-I','research/deep-research-2026-11-14/yt_api.py','aw-hp14','videos','part=snippet,statistics,contentDetails','id='+','.join(ids[:50])],capture_output=True,text=True,encoding='utf-8')
open(sys.argv[2],'w',encoding='utf-8').write(r.stdout)
v=json.loads(r.stdout)
rows=[]
for it in v.get('items',[]):
    sn=it['snippet']; st=it.get('statistics',{})
    rows.append((int(st.get('viewCount',0)),sn['publishedAt'][:10],it['id'],it['contentDetails']['duration'],sn['channelTitle'][:22],sn['title'][:90]))
rows.sort(reverse=True)
for r_ in rows: print('%10d %s %s %-9s %-22s %s'%r_)
