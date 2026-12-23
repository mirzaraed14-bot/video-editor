import json,glob,subprocess,sys,re
O='aw-away-2026-12-22/aw-doom-roast22/api/'
old={v['id'] for v in json.load(open('aw-doom-verdict-2026-12-21/api/videos_all.json',encoding='utf8'))}
ids=set()
for f in glob.glob(O+'s[0-9]*.json'):
    d=json.load(open(f,encoding='utf8'))
    ids|={i['id'].get('videoId') for i in d.get('items',[])}
ids|=old
L=sorted(x for x in ids if x);out=[]
for k in range(0,len(L),50):
    r=subprocess.run([sys.executable,'-I','deep-research-2026-11-14/yt_api.py','aw-doom-roast22','videos','part=snippet,statistics,contentDetails','id='+','.join(L[k:k+50])],capture_output=True,text=True,encoding='utf8')
    out+=json.loads(r.stdout)['items']
json.dump(out,open(O+'videos_all.json','w',encoding='utf8'),ensure_ascii=False)
def sec(t):
    m=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',t);return sum(int(x or 0)*y for x,y in zip(m.groups(),(3600,60,1))) if m else 0
rows=sorted([(int(v['statistics'].get('viewCount',0)),v['id'],v['snippet']['publishedAt'][:10],sec(v['contentDetails'].get('duration','')),v['snippet'].get('defaultAudioLanguage','?'),v['snippet']['channelTitle'],v['snippet']['title'],'new' if v['id'] not in old else '') for v in out],reverse=True)
open(O+'ranked.tsv','w',encoding='utf8').write('\n'.join('\t'.join(map(str,r)) for r in rows))
print(len(rows))
