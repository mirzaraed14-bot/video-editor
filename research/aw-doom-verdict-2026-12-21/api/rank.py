import json,glob,os,subprocess,sys,re
O='research/aw-doom-verdict-2026-12-21/api/'
ids={}
for f in sorted(glob.glob(O+'s_*.json')):
    d=json.load(open(f,encoding='utf8'))
    for i in d.get('items',[]): ids.setdefault(i['id']['videoId'],[]).append(os.path.basename(f)[2:-5])
L=sorted(ids); out=[]
for k in range(0,len(L),50):
    r=subprocess.run([sys.executable,'-I','research/deep-research-2026-11-14/yt_api.py','aw-doom-verdict21','videos','part=snippet,statistics,contentDetails','id='+','.join(L[k:k+50])],capture_output=True,text=True,encoding='utf8')
    out+=json.loads(r.stdout)['items']
json.dump(out,open(O+'videos_all.json','w',encoding='utf8'),ensure_ascii=False)
def sec(t):
    m=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',t);return sum(int(x or 0)*y for x,y in zip(m.groups(),(3600,60,1))) if m else 0
rows=[(int(v['statistics'].get('viewCount',0)),v['id'],v['snippet']['publishedAt'][:10],sec(v['contentDetails'].get('duration','')),v['contentDetails'].get('definition','?'),v['snippet'].get('defaultAudioLanguage','?'),v['snippet']['channelTitle'],v['snippet']['title']) for v in out]
rows.sort(reverse=True)
with open(O+'ranked.tsv','w',encoding='utf8') as fh:
    for r in rows: fh.write('\t'.join(map(str,r))+'\n')
print(len(rows))
