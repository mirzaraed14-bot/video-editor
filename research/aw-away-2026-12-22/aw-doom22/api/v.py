# python v.py <name> id,id,...  -> stats + saves
import json,sys,os
sys.argv=[sys.argv[0]]+sys.argv[1:]
import importlib.util,subprocess
R=r'X:\Claude Projects\video-editor-client\video-editor';H=os.path.dirname(os.path.abspath(__file__))
n,ids=sys.argv[1:3]
p=subprocess.run([sys.executable,'-I',os.path.join(R,'research','deep-research-2026-11-14','yt_api.py'),'aw-doom22','videos','part=snippet,statistics,contentDetails','id='+ids],capture_output=True,cwd=R)
o=p.stdout.decode('utf-8','replace');d=json.JSONDecoder().raw_decode(o[o.find('{'):])[0]
json.dump(d,open(os.path.join(H,f'v_{n}.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
for i in d['items']:
    print(i['id'],f"{int(i['statistics'].get('viewCount',0)):,}",i['snippet']['publishedAt'][:16],i['contentDetails']['duration'],i['contentDetails']['definition'],i['snippet']['channelTitle'],'|',i['snippet']['title'],'\n   ',i['snippet']['description'][:500].replace('\n',' '))
