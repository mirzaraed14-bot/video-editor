import json,sys
sys.stdout.reconfigure(encoding="utf-8")
for f in sys.argv[1:]:
    print("##",f)
    d=json.load(open(f,encoding="utf-8"))
    for i in d.get("items",[]):
        s=i.get("snippet",{}); st=i.get("statistics",{}); c=i.get("contentDetails",{})
        vid=i["id"] if isinstance(i["id"],str) else i["id"].get("videoId")
        print(vid, st.get("viewCount","-"), c.get("duration","-"), c.get("definition",""), c.get("caption",""), s.get("publishedAt","")[:10], "|", s.get("channelTitle"), "|", s.get("title"))
