import json,glob,re,sys
sys.stdout.reconfigure(encoding="utf-8")
seen={}
for f in glob.glob("deep-research-2026-11-14/yt_api_cache/*.json")+glob.glob("aw-doom-*/api/*.json")+glob.glob("aw-rdj-*/**/*.json",recursive=True):
    try: d=json.load(open(f,encoding="utf-8"))
    except Exception: continue
    def walk(o):
        if isinstance(o,dict):
            sn=o.get("snippet")
            if isinstance(sn,dict) and "title" in sn:
                i=o.get("id"); i=i.get("videoId") if isinstance(i,dict) else i
                if i:
                    e=seen.setdefault(i,{})
                    e.update(t=sn["title"],p=sn.get("publishedAt","")[:10],c=sn.get("channelTitle",""))
                    if o.get("statistics"): e["v"]=o["statistics"].get("viewCount")
                    if o.get("contentDetails"): e["d"]=o["contentDetails"].get("duration")
            for v in o.values(): walk(v)
        elif isinstance(o,list):
            for v in o: walk(v)
    walk(d)
pat,since,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
rows=[(k,v) for k,v in seen.items() if v["p"]>=since and re.search(pat,v["t"],re.I)]
rows.sort(key=lambda r:-int(r[1].get("v") or 0))
print(len(seen),len(rows))
def s(d):
    m=re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?",d or ""); return sum(int(x or 0)*y for x,y in zip(m.groups(),(3600,60,1))) if m else 0
for k,v in rows[:n]: print(k,v["p"][5:],v.get("v"),s(v.get("d")),v["c"][:18],"|",v["t"][:90])
