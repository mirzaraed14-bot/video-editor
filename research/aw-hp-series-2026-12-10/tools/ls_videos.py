import json,sys,html,re
sys.stdout.reconfigure(encoding='utf-8')
rows=[]
for f in sys.argv[1:]:
  d=json.load(open(f,encoding='utf-8'))
  for it in d.get('items',[]):
    s=it['snippet']; st=it.get('statistics',{}); dur=it.get('contentDetails',{}).get('duration','')
    rows.append((int(st.get('viewCount',0)),it['id'],s['publishedAt'][:16],s['channelTitle'][:22],dur,int(st.get('likeCount',0) or 0),html.unescape(s['title'])[:90]))
seen=set()
for r in sorted(rows,reverse=True):
  if r[1] in seen: continue
  seen.add(r[1]); print(f"{r[0]:>11,} {r[1]} {r[2]} {r[4]:>8} {r[3]:22} | {r[6]}")
