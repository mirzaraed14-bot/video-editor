import json,sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'))
r=[(int(i['statistics'].get('viewCount',0)),int(i['statistics'].get('likeCount',0) or 0),i['id'],i['contentDetails']['duration'],i['snippet']['publishedAt'][:10],i['snippet']['channelTitle'][:20],i['snippet']['title'][:90]) for i in d['items']]
r.sort(reverse=True)
for x in r: print(*x)
