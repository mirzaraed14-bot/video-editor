import json,subprocess,sys
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
vid=sys.argv[1]
r=subprocess.run([sys.executable,'-I','../../deep-research-2026-11-14/yt_api.py','aw-mj22','commentThreads','part=snippet','videoId='+vid,'maxResults=100','order=relevance'],capture_output=True,text=True,encoding='utf-8')
sys.stderr.write(r.stderr[-200:]); d=json.loads(r.stdout)
json.dump(d,open(f'api/cm_{vid}.json','w',encoding='utf-8'))
L=[i['snippet']['topLevelComment']['snippet'] for i in d['items']]
for s in sorted(L,key=lambda s:-s['likeCount'])[:int(sys.argv[2])]: print(s['likeCount'],s['textOriginal'][:260].replace('\n',' / '))
