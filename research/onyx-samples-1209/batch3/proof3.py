"""YouTube proof for the Luis + Seth beats (Data API search, 100 units each; stops on the first 429/403)."""
import sys, json, urllib.error
sys.path.insert(0, r"X:\Claude Projects\video-editor-client\video-editor\research\onyx-samples-1209")
from yt_get import get
sys.stdout.reconfigure(encoding="utf-8")
Q={"luis: Jay-Z's advice":["Juelz Santana Jay-Z advice let the beat talk","Jay-Z gave me advice in the studio rapper story","Juelz Santana Jay-Z story"],
   "luis: Dipset sound / Heatmakerz":["Juelz Santana I'm Ready Heatmakerz how it was made","Dipset Heatmakerz sample beat breakdown","Dipset 2003 Juelz Santana interview"],
   "seth: turkeys / Corrections":["Seth Meyers Corrections short","late night host turkey costume sketch","Seth Meyers Corrections jackals turkey"]}
out={}
for beat,qs in Q.items():
    seen={}
    for q in qs:
        try: r=get("search",part="snippet",q=q,type="video",maxResults=15,order="relevance")
        except urllib.error.HTTPError as e: print("STOP",e.code,q); json.dump(out,open("batch3/proof3.json","w",encoding="utf-8"),indent=1,ensure_ascii=False); sys.exit()
        for it in r.get("items",[]): seen[it["id"]["videoId"]]=q
    vs=[]
    ids=list(seen)
    for i in range(0,len(ids),50): vs+=get("videos",part="snippet,statistics,contentDetails",id=",".join(ids[i:i+50]))["items"]
    rows=sorted([(int(v["statistics"].get("viewCount",0)),v["id"],v["snippet"]["publishedAt"][:10],v["contentDetails"]["duration"],v["snippet"]["channelTitle"],v["snippet"]["title"]) for v in vs],reverse=True)
    out[beat]=rows; print("\n##",beat)
    for r in rows[:14]: print("  ",r)
json.dump(out,open("batch3/proof3.json","w",encoding="utf-8"),indent=1,ensure_ascii=False)
