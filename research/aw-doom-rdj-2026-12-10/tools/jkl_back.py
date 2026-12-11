# jkl_back.py <uploads playlist> <stop date YYYY-MM-DD> <max pages> <out.json> : page a channel's uploads newest-first through yt_api.py (1 unit a page) until the stop date; keep id, title, date.
import json,subprocess,sys
pl,stop,mx,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
tok='';rows=[];n=0
while n<mx:
    a=[sys.executable,'-I','research/deep-research-2026-11-14/yt_api.py','aw-doom-rdj','playlistItems','part=snippet,contentDetails',f'playlistId={pl}','maxResults=50']+([f'pageToken={tok}'] if tok else [])
    r=subprocess.run(a,capture_output=True,text=True,encoding='utf-8')
    if r.returncode: print('STOP',r.returncode,r.stderr[-300:]);break
    d=json.loads(r.stdout);n+=1
    rows+=[(i['contentDetails']['videoId'],i['contentDetails'].get('videoPublishedAt',''),i['snippet']['title']) for i in d['items']]
    json.dump(rows,open(out,'w',encoding='utf-8'),ensure_ascii=False)
    tok=d.get('nextPageToken')
    if n%10==0: print(n,rows[-1][1],flush=True)
    if not tok or rows[-1][1][:10]<stop: break
print('pages',n,'last',rows[-1][1] if rows else None)
