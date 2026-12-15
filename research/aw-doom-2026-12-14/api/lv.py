import json,sys,re
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
d=json.load(open(sys.argv[1],encoding='utf-8'))
rows=[]
for it in d.get('items',[]):
    s=it['snippet']; st=it.get('statistics',{}); dur=it['contentDetails']['duration']
    rows.append((int(st.get('viewCount',0)), it['id'], s['publishedAt'][:13], dur, s['channelTitle'][:20], s['title'][:90]))
for r in sorted(rows,reverse=True): print(f"{r[0]:>11,} {r[1]} {r[2]} {r[3]:>10} {r[4]:<20} | {r[5]}")
