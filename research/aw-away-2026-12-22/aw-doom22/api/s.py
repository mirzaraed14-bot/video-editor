# usage: python s.py <name> <q> [key=val ...]  -> saves api/s_<name>.json + stats, prints ranked
import json,subprocess,sys,os
R=r'X:\Claude Projects\video-editor-client\video-editor'
H=os.path.dirname(os.path.abspath(__file__))
def api(*a):
    p=subprocess.run([sys.executable,'-I',os.path.join(R,'research','deep-research-2026-11-14','yt_api.py'),'aw-doom22',*a],capture_output=True,cwd=R)
    o=p.stdout.decode('utf-8','replace')
    i=o.find('{')
    if i<0: print(o[:500],p.stderr.decode('utf-8','replace')[:500]); sys.exit(1)
    return json.JSONDecoder().raw_decode(o[i:])[0]
n,q=sys.argv[1:3]
ex=sys.argv[3:]
d=api('search','part=snippet','type=video','maxResults=50','order=viewCount','q='+q,*ex)
ids=[i['id']['videoId'] for i in d.get('items',[])]
v=api('videos','part=snippet,statistics,contentDetails','id='+','.join(ids)) if ids else {'items':[]}
json.dump({'q':q,'extra':ex,'items':v['items']},open(os.path.join(H,f's_{n}.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
for i in sorted(v['items'],key=lambda i:-int(i['statistics'].get('viewCount',0))):
    print(i['id'],f"{int(i['statistics'].get('viewCount',0)):>11,}",i['snippet']['publishedAt'][:10],i['contentDetails']['duration'],i['snippet']['channelTitle'][:22],'|',i['snippet']['title'][:95])
