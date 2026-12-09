import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from yt_get import get
sys.stdout.reconfigure(encoding="utf-8")
for vid in ["F7arwXnowjY","1BBJwWz4OqE"]:
    v=get("videos",part="snippet,statistics,contentDetails",id=vid)["items"][0]
    s=v["snippet"]; print("=====",vid,s["channelTitle"],s["channelId"],s["publishedAt"][:10],v["statistics"].get("viewCount"))
    print(s["title"]); print(s["description"][:900]); print("tags:",s.get("tags",[])[:15])
ch=get("videos",part="snippet",id="F7arwXnowjY")["items"][0]["snippet"]["channelId"]
for q in ["Buss","David Buss","Mean Girls","women hierarchy","calibrated"]:
    r=get("search",part="snippet",channelId=ch,q=q,type="video",maxResults=10)
    print("--",q); [print("  ",i["id"]["videoId"],i["snippet"]["publishedAt"][:10],i["snippet"]["title"][:100]) for i in r["items"]]
