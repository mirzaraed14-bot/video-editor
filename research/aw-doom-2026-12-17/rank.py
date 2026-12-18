import json,glob,sys,datetime,re
sys.stdout.reconfigure(encoding='utf-8')
now=datetime.datetime.now(datetime.timezone.utc)
pat=sys.argv[1] if len(sys.argv)>1 else 'api/v*.json'
rows={}
for f in glob.glob(pat):
    d=json.load(open(f,encoding='utf-8'))
    for it in d.get('items',[]):
        s=it['snippet'];st=it.get('statistics',{});cd=it.get('contentDetails',{})
        pub=datetime.datetime.fromisoformat(s['publishedAt'].replace('Z','+00:00'))
        age=(now-pub).total_seconds()/3600
        v=int(st.get('viewCount',0))
        dur=cd.get('duration','')
        m=re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',dur)
        secs=0
        if m:
            dd,h,mi,se=[int(x or 0) for x in m.groups()];secs=dd*86400+h*3600+mi*60+se
        rows[it['id']]=(v/max(age,1),v,age,secs,s['channelTitle'],s['title'],it['id'],cd.get('definition',''),s['publishedAt'][:16])
out=sorted(rows.values(),reverse=True)
print('now UTC',now.isoformat()[:16],'n',len(out))
for r in out[:int(sys.argv[2]) if len(sys.argv)>2 else 80]:
    vph,v,age,secs,ch,t,i,dfn,p=r
    print(f"{vph:9.0f}/h {v:>10,} {age:6.0f}h {secs//60:3d}:{secs%60:02d} {dfn} {p} {i} | {ch[:28]} | {t[:95]}")
