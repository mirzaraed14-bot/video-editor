import json,subprocess,re,statistics as st,sys,datetime as dt
Y=['python','-I','X:/Claude Projects/video-editor-client/video-editor/research/deep-research-2026-11-14/yt_api.py','aw-study-tutorials']
def call(*a):
    r=subprocess.run(Y+list(a),capture_output=True); return json.loads(r.stdout.decode('utf8'))
def sec(d):
    m=re.match(r'P(?:(?:\d+)D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',d or 'PT0S')
    if not m: return 0
    return sum(int(x or 0)*y for x,y in zip(m.groups(),(3600,60,1)))
CH={'ludwig':'UCrPseYLGpNygVi34QpGNqpA','dylan':'UC6xukNiILsejJpNKxNb6HsA','bolt':'UCy2vByAZhHucf8wV1Lr8hKw','hoyos':'UC6YjT1TJaANveVGQ4vl1CIg','cleangirl':'UC5BJDVr4m9QEzQlvy_mKGsA','johnscott':'UClBWUacoEffhFMKMNn7u8cg','sprouht':'UC-q5vNvj81OmWK0pzaLB-kg','shortpocket':'UC274PEnFIQktbCbxDzzS-7Q'}
now=dt.datetime(2026,12,11,tzinfo=dt.timezone.utc)
for name in (sys.argv[1:] or CH):
    cid=CH.get(name,name); ids=[];tok=None
    for p in range(6):
        a=['playlistItems','part=contentDetails','playlistId=UU'+cid[2:],'maxResults=50']+([f'pageToken={tok}'] if tok else [])
        q=call(*a); ids+=[i['contentDetails']['videoId'] for i in q.get('items',[])]; tok=q.get('nextPageToken')
        if not tok: break
    out=[]
    for k in range(0,len(ids),50): out+=call('videos','part=snippet,statistics,contentDetails','id='+','.join(ids[k:k+50]))['items']
    rows=[dict(id=x['id'],date=x['snippet']['publishedAt'],sec=sec(x['contentDetails'].get('duration')),views=int(x['statistics'].get('viewCount',0)),likes=int(x['statistics'].get('likeCount',0)),title=x['snippet']['title']) for x in out]
    json.dump(rows,open(f'api/up_{name}.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    S=[r for r in rows if 0<r['sec']<=180]
    age=lambda r:(now-dt.datetime.fromisoformat(r['date'].replace('Z','+00:00'))).days
    M=[r for r in S if 7<=age(r)<=187]
    print(f"\n## {name}: {len(rows)} uploads read, {len(S)} Shorts, oldest {rows[-1]['date'][:10]}")
    if not M: print('no matured Shorts in 180 d'); M=[r for r in S if age(r)>=7]
    v=sorted(r['views'] for r in M); days=180
    print(f"matured last 180 d: n={len(M)} ({len(M)/6:.1f}/month) | 1M+ {sum(x>=1e6 for x in v)} | 500K+ {sum(x>=5e5 for x in v)} | median {int(st.median(v)):,} | top {v[-1]:,}")
    for lo,hi in ((0,20),(21,30),(31,40),(41,50),(51,60),(61,180)):
        b=[r['views'] for r in M if lo<=r['sec']<=hi]
        if b: print(f"  {lo}-{hi}s: n={len(b)} 500K+ {sum(x>=5e5 for x in b)} median {int(st.median(b)):,}")
    mon={}
    for r in S: mon.setdefault(r['date'][:7],[]).append(r['views'])
    print('  by month:',' '.join(f"{m}:{len(a)}({sum(x>=5e5 for x in a)})" for m,a in sorted(mon.items())[-12:]))
