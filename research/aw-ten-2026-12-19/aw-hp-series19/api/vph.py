import json,sys,html,datetime
sys.stdout.reconfigure(encoding="utf-8")
now=datetime.datetime(2026,12,19,16,20,tzinfo=datetime.timezone.utc)
rows=[]
for f in sys.argv[2:]:
    try: items=json.load(open(f,encoding="utf-8"))["items"]
    except Exception: continue
    for it in items:
        s=it["snippet"];st=it["statistics"]
        p=datetime.datetime.fromisoformat(s["publishedAt"].replace("Z","+00:00"))
        h=(now-p).total_seconds()/3600; v=int(st.get("viewCount",0))
        rows.append((v/h,v,it["id"],s["publishedAt"][:10],s["channelTitle"][:20],it["contentDetails"]["duration"],it["contentDetails"].get("definition"),html.unescape(s["title"])[:85]))
rows.sort(reverse=True)
out=open(sys.argv[1],"w",encoding="utf-8")
for r in rows:
    line=f"{r[0]:9.0f}/h {r[1]:>10} {r[2]} {r[3]} {r[4]:20} {r[5]:9} {r[6]} | {r[7]}"; print(line); out.write(line+"\n")
