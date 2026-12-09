import sys
import json,sys
sys.stdout.reconfigure(encoding="utf-8")
for f in sys.argv[1:]:
    d=json.load(open(f,encoding="utf-8"))
    print("=====",f, len(d.get("items",[])))
    for it in d.get("items",[]):
        s=it["snippet"]
        vid = it.get("id",{}).get("videoId") if isinstance(it.get("id"),dict) else s.get("resourceId",{}).get("videoId")
        if vid is None and isinstance(it.get("id"),str): vid=it["id"]
        st=it.get("statistics",{}); cd=it.get("contentDetails",{})
        print(vid, s["publishedAt"][:16], s["channelTitle"][:24], st.get("viewCount",""), cd.get("duration",""), cd.get("definition",""), "|", s["title"][:100])
