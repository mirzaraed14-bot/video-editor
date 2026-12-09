import json,sys,os,re,statistics
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from yt_get import get
sys.stdout.reconfigure(encoding="utf-8")
ch="UCreezV3duaRT8lps0CNCcAw"; up="UU"+ch[2:]
c=get("channels",part="statistics,snippet",id=ch)["items"][0]; print(c["snippet"]["title"],"subs",c["statistics"].get("subscriberCount"),"videos",c["statistics"].get("videoCount"))
ids=[];tok=None
for _ in range(2):
    pl=get("playlistItems",part="contentDetails",playlistId=up,maxResults=50,**({"pageToken":tok} if tok else {}))
    ids+=[i["contentDetails"]["videoId"] for i in pl["items"]]; tok=pl.get("nextPageToken")
    if not tok: break
rows=[]
for i in range(0,len(ids),50):
    for v in get("videos",part="statistics,contentDetails,snippet",id=",".join(ids[i:i+50]))["items"]:
        m=re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?",v["contentDetails"]["duration"]); s=int(m.group(1) or 0)*3600+int(m.group(2) or 0)*60+int(m.group(3) or 0)
        rows.append((v["snippet"]["publishedAt"][:10],v["id"],s,int(v["statistics"].get("viewCount",0)),v["snippet"]["title"][:70]))
rows.sort(reverse=True)
sh=[r for r in rows if r[2]<=180][:50]; lo=[r for r in rows if r[2]>600][:12]
med=statistics.median([r[3] for r in sh]); rank=sorted([r[3] for r in sh],reverse=True).index(next(r[3] for r in sh if r[1]=="1BBJwWz4OqE"))+1 if any(r[1]=="1BBJwWz4OqE" for r in sh) else None
print("recent shorts",len(sh),"median",med,"permitted rank",rank)
for r in lo: print("  LONG",r)
for r in sh[:12]: print("  SHORT",r)
