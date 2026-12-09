import json, sys, urllib.parse, urllib.request, re
sys.stdout.reconfigure(encoding="utf-8")
KEY=open(r"X:\Claude Projects\Abundance Wisdom\Onyx YT API Key.txt",encoding="utf-8").read().strip()
def get(ep, **p):
    req=urllib.request.Request("https://www.googleapis.com/youtube/v3/"+ep+"?"+urllib.parse.urlencode(p),headers={"X-goog-api-key":KEY})
    return json.load(urllib.request.urlopen(req,timeout=30))
d=json.load(open("shorts.json",encoding="utf-8"))
KW={"100q":["nicky","perfect","police","policing"],"trailblazers":["zuckerberg"],"weaponized":["blumenthal","68","new york times"],
    "hyperfixated":["harvey","guill"],"sartain":["mean girls","full","podcast","ep"],"ninjas":["ai","robot","artificial"]}
res={}
for tag,v in d.items():
    up="UU"+v["channel_id"][2:]; tok=None; cands=[]
    for _ in range(8):
        pl=get("playlistItems",part="snippet",playlistId=up,maxResults=50,**({"pageToken":tok} if tok else {}))
        for it in pl["items"]:
            t=it["snippet"]["title"]; low=t.lower()
            if any(k in low for k in KW[tag]) or tag in ("sartain","ninjas","trailblazers"):
                cands.append((it["snippet"]["resourceId"]["videoId"],t,it["snippet"]["publishedAt"][:10]))
        tok=pl.get("nextPageToken")
        if not tok: break
    # durations
    out=[]
    for i in range(0,len(cands),50):
        chunk=cands[i:i+50]
        vs=get("videos",part="contentDetails,statistics",id=",".join(c[0] for c in chunk))
        dur={x["id"]:(x["contentDetails"]["duration"],x["statistics"].get("viewCount")) for x in vs["items"]}
        for c in chunk:
            du,vw=dur.get(c[0],("?","?"))
            m=re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?",du or "")
            secs=(int(m.group(1) or 0)*3600+int(m.group(2) or 0)*60+int(m.group(3) or 0)) if m else 0
            out.append({"id":c[0],"title":c[1],"date":c[2],"secs":secs,"views":vw})
    res[tag]=out
json.dump(res,open("uploads_scan.json","w",encoding="utf-8"),indent=1,ensure_ascii=False)
for tag,out in res.items():
    longs=[o for o in out if o["secs"]>600]
    sh=d[tag]["published"][:10]
    print("=====",tag,"short published",sh,"| long uploads scanned:",len(longs))
    if tag in ("100q","weaponized","hyperfixated","trailblazers"):
        for o in [o for o in longs if any(k in o["title"].lower() for k in KW[tag])][:6]: print(" ",o["date"],o["id"],o["secs"]//60,"min",o["views"],o["title"][:110])
    else:
        for o in sorted(longs,key=lambda o:o["date"],reverse=True)[:12]: print(" ",o["date"],o["id"],o["secs"]//60,"min",o["views"],o["title"][:110])
