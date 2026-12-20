import json,sys,html
sys.stdout.reconfigure(encoding="utf-8")
for f in sys.argv[1:]:
    d=json.load(open(f,encoding="utf-8"))
    print("==",f,len(d.get("items",[])))
    for it in d.get("items",[]):
        s=it["snippet"]; vid=it["id"]["videoId"] if isinstance(it["id"],dict) else it["id"]
        st=it.get("statistics",{})
        print(vid, s["publishedAt"][:16], s["channelTitle"][:22], st.get("viewCount",""), "|", html.unescape(s["title"])[:100])
