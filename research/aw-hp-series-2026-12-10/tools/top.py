import json,sys,html,re
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8')); n=int(sys.argv[2]) if len(sys.argv)>2 else 22
r=sorted(d.get('items',[]),key=lambda i:-int(i['statistics'].get('viewCount',0)))
for i in r[:n]:
    s=i['snippet']; c=i['contentDetails']
    print(f"{i['id']} {int(i['statistics'].get('viewCount',0)):>11,} {s['publishedAt'][:10]} {c['duration'][2:]:>8} {c['definition']} {s['channelTitle'][:20]:20} | {html.unescape(s['title'])[:95]}")
