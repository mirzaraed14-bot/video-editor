"""aw-mj22: newest uploads of a channel (by one of its video ids) with stats. usage: aod.py <videoId> <pages> <regex>"""
import json, subprocess, sys, re
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
API='../../deep-research-2026-11-14/yt_api.py'
def call(ep, **p):
    r=subprocess.run([sys.executable,'-I',API,'aw-mj22',ep]+['%s=%s'%kv for kv in p.items()],capture_output=True,text=True,encoding='utf-8')
    if r.returncode: raise SystemExit(r.stderr)
    return json.loads(r.stdout)
vid,pages,rx=sys.argv[1],int(sys.argv[2]),re.compile(sys.argv[3],re.I)
ch=call('videos',part='snippet',id=vid)['items'][0]['snippet']['channelId']
up=call('channels',part='contentDetails',id=ch)['items'][0]['contentDetails']['relatedPlaylists']['uploads']
ids=[];tok=None
for _ in range(pages):
    p=dict(part='contentDetails',playlistId=up,maxResults=50)
    if tok: p['pageToken']=tok
    r=call('playlistItems',**p); ids+=[i['contentDetails']['videoId'] for i in r['items']]; tok=r.get('nextPageToken')
    if not tok: break
out=[]
for i in range(0,len(ids),50): out+=call('videos',part='snippet,statistics,contentDetails',id=','.join(ids[i:i+50]))['items']
json.dump(out,open('api/ch_%s.json'%vid,'w',encoding='utf-8'))
print(len(out),'uploads',out[-1]['snippet']['publishedAt'][:10],'->',out[0]['snippet']['publishedAt'][:10])
for x in out:
    if rx.search(x['snippet']['title']): print('%10s %s %-9s %s %s'%(x['statistics'].get('viewCount'),x['snippet']['publishedAt'][:10],x['contentDetails']['duration'],x['id'],x['snippet']['title'][:130]))
