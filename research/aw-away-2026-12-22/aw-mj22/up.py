import json,subprocess,sys
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
API='../../deep-research-2026-11-14/yt_api.py'
def call(ep,**p):
    r=subprocess.run([sys.executable,'-I',API,'aw-mj22',ep]+['%s=%s'%k for k in p.items()],capture_output=True,text=True,encoding='utf-8')
    sys.stderr.write(r.stderr[-300:])
    return json.loads(r.stdout)
pl=call('playlistItems',part='snippet,contentDetails',playlistId='UUbLhNRQjyvNTqluyjKiJ8jw',maxResults=50)
ids=[i['contentDetails']['videoId'] for i in pl['items']]
v=call('videos',part='snippet,statistics,contentDetails',id=','.join(ids))
json.dump(v,open('api/aw_up_22dec.json','w',encoding='utf-8'))
for i in v['items']:
    print(i['snippet']['publishedAt'][:16],i['statistics'].get('viewCount'),i['contentDetails']['duration'],i['id'],i['snippet']['title'])
