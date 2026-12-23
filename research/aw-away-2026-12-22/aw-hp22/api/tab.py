import json,sys,subprocess,os,re
sys.stdout.reconfigure(encoding='utf-8')
D=os.path.dirname(os.path.abspath(__file__))
for f in sys.argv[1:]:
    j=json.load(open(os.path.join(D,f),encoding='utf-8'))
    ids=[i['id']['videoId'] for i in j.get('items',[]) if 'videoId' in i['id']]
    out=os.path.join(D,'v_'+f)
    if ids and not os.path.exists(out):
        r=subprocess.run([sys.executable,'-I','research/deep-research-2026-11-14/yt_api.py','aw-hp22','videos','part=snippet,statistics,contentDetails','id='+','.join(ids)],capture_output=True,text=True,encoding='utf-8')
        open(out,'w',encoding='utf-8').write(r.stdout)
    v=json.load(open(out,encoding='utf-8'))
    print('==',f,len(ids))
    for i in sorted(v['items'],key=lambda x:-int(x['statistics'].get('viewCount',0))):
        print(f"{int(i['statistics'].get('viewCount',0)):>11,} {i['id']} {i['snippet']['publishedAt'][:10]} {i['contentDetails']['duration'][2:]:>8} {i['contentDetails']['definition']} | {i['snippet']['channelTitle'][:22]} | {i['snippet']['title'][:95]}")
