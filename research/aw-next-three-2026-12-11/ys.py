# ys.py <tag> <order> <dur short|any|medium|long> "query" : search + stats, saves to api/, prints a table
import subprocess,sys,json,os
sys.stdout.reconfigure(encoding='utf8')
tag,order,dur,q=sys.argv[1:5]; extra=sys.argv[5:]
Y=['python','-I','research/deep-research-2026-11-14/yt_api.py','aw-next-three']
D='research/aw-next-three-2026-12-11/api/'
a=['search','type=video','part=snippet','q='+q,'order='+order,'maxResults=50']+extra
if dur!='any': a.append('videoDuration='+dur)
r=subprocess.run(Y+a,capture_output=True,text=True,encoding='utf8')
if r.returncode: print(r.stderr[-600:]); sys.exit(1)
d=json.loads(r.stdout); open(D+tag+'.json','w',encoding='utf8').write(r.stdout)
ids=[i['id']['videoId'] for i in d['items']]
r2=subprocess.run(Y+['videos','part=snippet,statistics,contentDetails','id='+','.join(ids)],capture_output=True,text=True,encoding='utf8')
v=json.loads(r2.stdout); open(D+tag+'_v.json','w',encoding='utf8').write(r2.stdout)
for x in sorted(v['items'],key=lambda x:-int(x['statistics'].get('viewCount',0))):
    print(f"{int(x['statistics'].get('viewCount',0)):>11,} {x['snippet']['publishedAt'][:10]} {x['contentDetails']['duration']:>9} {x['contentDetails']['definition']} {x['id']} {x['snippet']['channelTitle'][:20]:20} {x['snippet']['title'][:95]}")
print(r.stderr.strip()[-200:])
