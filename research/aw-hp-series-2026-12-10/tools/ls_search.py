import json,sys,html
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'))
ids=[]
for it in d.get('items',[]):
  s=it['snippet']; ids.append(it['id']['videoId'])
  print(it['id']['videoId'], s['publishedAt'][:16], s['channelTitle'][:24], '|', html.unescape(s['title'])[:100])
if len(sys.argv)>2: open(sys.argv[2],'w').write(','.join(ids))
