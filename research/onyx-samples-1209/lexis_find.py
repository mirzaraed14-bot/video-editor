import json,sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from yt_get import get
sys.stdout.reconfigure(encoding="utf-8")
ch="UCreezV3duaRT8lps0CNCcAw"
for q in ["Isabella Torres","Isabella","burnout","listen to your body"]:
    r=get("search",part="snippet",channelId=ch,q=q,type="video",maxResults=15,order="relevance")
    print("== q:",q)
    ids=[i["id"]["videoId"] for i in r.get("items",[])]
    if not ids: continue
    for v in get("videos",part="snippet,contentDetails,statistics",id=",".join(ids))["items"]:
        print("  ",v["id"],v["snippet"]["publishedAt"][:10],v["contentDetails"]["duration"],v["statistics"].get("viewCount"),v["snippet"]["title"][:80])
