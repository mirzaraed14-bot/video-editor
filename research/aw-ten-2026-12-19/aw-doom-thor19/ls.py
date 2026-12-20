import json,sys,html
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open(sys.argv[1],encoding='utf-8'))
for i in d.get('items',[]):
    vid=i['id']['videoId'] if isinstance(i['id'],dict) else i['id']
    s=i['snippet']; st=i.get('statistics',{}); cd=i.get('contentDetails',{})
    print(vid, s['publishedAt'][:10], st.get('viewCount',''), cd.get('duration',''), s['channelTitle'][:22],'|', html.unescape(s['title'])[:100])
if 'error' in d: print(d['error'])
