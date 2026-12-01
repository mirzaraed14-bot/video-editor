# show.py <json> : print a saved search+videos file as a sorted table
import json,sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
for p in sys.argv[1:]:
    d=json.load(open(p,encoding="utf-8"))
    print("=====",p,"q=",d.get("q"),d.get("extra"))
    rows=[]
    for it in d["videos"].get("items",[]):
        s=it["snippet"];st=it["statistics"]
        rows.append((int(st.get("viewCount",0)),it["id"],s["publishedAt"][:10],it["contentDetails"]["duration"],st.get("likeCount","-"),s["channelTitle"][:20],s["title"][:95]))
    for x in sorted(rows,reverse=True)[:30]:
        print(f"{x[0]:>11,} {x[1]} {x[2]} {x[3]:>9} L{x[4]:>8} {x[5]:<20} {x[6]}")
