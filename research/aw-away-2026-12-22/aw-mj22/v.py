import json,subprocess,sys
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
tag=sys.argv[1]; ids=sys.argv[2]
r=subprocess.run([sys.executable,'-I','../../deep-research-2026-11-14/yt_api.py','aw-mj22','videos','part=snippet,statistics,contentDetails','id='+ids],capture_output=True,text=True,encoding='utf-8')
sys.stderr.write(r.stderr[-200:]); d=json.loads(r.stdout)
json.dump(d,open(f'api/{tag}.json','w',encoding='utf-8'))
for i in d['items']:
    s=i['snippet']; print('##',i['id'],i['statistics'].get('viewCount'),i['statistics'].get('likeCount'),i['contentDetails']['duration'],i['contentDetails']['definition'],s['publishedAt'][:10],s['channelTitle'],'|',s['title']); print('   ',s.get('description','')[:700].replace('\n',' / '))
