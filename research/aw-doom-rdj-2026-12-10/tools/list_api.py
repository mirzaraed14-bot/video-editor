import json,sys,os
sys.stdout.reconfigure(encoding='utf-8')
seen={}
for a in sys.argv[1:]:
  files=[a] if a.endswith('.json') else [os.path.join(a,f) for f in os.listdir(a) if f.endswith('.json')]
  for p in files:
    try: d=json.load(open(p,encoding='utf-8'))
    except Exception: continue
    items=d.get('items',[]) if isinstance(d,dict) else []
    for it in items:
        vid=it.get('id')
        if isinstance(vid,dict): vid=vid.get('videoId')
        sn=it.get('snippet',{}); st=it.get('statistics',{}); cd=it.get('contentDetails',{})
        if not vid: continue
        r=seen.setdefault(vid,{})
        if sn.get('title'): r['t']=sn['title']
        if sn.get('channelTitle'): r['ch']=sn['channelTitle']
        if sn.get('publishedAt'): r['d']=sn['publishedAt'][:16]
        if st.get('viewCount'): r['v']=int(st['viewCount'])
        if st.get('likeCount'): r['l']=int(st['likeCount'])
        if cd.get('duration'): r['dur']=cd['duration']
        if cd.get('definition'): r['def']=cd['definition']
mn=int(os.environ.get('MINV','20000'))
for vid,r in sorted(seen.items(),key=lambda x:-x[1].get('v',0)):
    if r.get('v',0)<mn: continue
    print(f"{r.get('v',0):>10,} {r.get('d','')} {r.get('dur',''):>9} {vid} [{r.get('ch','')[:22]}] {r.get('t','')[:100]}")
