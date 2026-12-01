# market.py: every video with stats in any cached API answer (yt_api_cache + research/**/api), deduped, by person; Shorts (<=3 min)
import json,glob,re,sys,os
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
files=glob.glob("research/deep-research-2026-11-14/yt_api_cache/*.json")+glob.glob("research/**/api/**/*.json",recursive=True)
V={}
def walk(o):
    if isinstance(o,dict):
        if o.get("kind")=="youtube#video" and "statistics" in o and "snippet" in o: 
            V[o["id"]]=o
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
for f in files:
    try: walk(json.load(open(f,encoding="utf-8")))
    except Exception: pass
def dur(s):
    m=re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?",s or ""); 
    return 0 if not m else int(m[1] or 0)*3600+int(m[2] or 0)*60+int(m[3] or 0)
P={"mj":r"michael jackson|\bmj\b|jackson","speed":r"speed|darren","bieber":r"bieber"}
who=sys.argv[1]; n=int(sys.argv[2]); after=sys.argv[3] if len(sys.argv)>3 else "2000"
rows=[]
for i,o in V.items():
    t=o["snippet"]["title"]; d=o.get("contentDetails",{}).get("duration")
    if not re.search(P[who],t,re.I): continue
    if d and dur(d)>180: continue
    if o["snippet"]["publishedAt"][:10]<after: continue
    rows.append((int(o["statistics"].get("viewCount",0)),i,o["snippet"]["publishedAt"][:10],o["snippet"]["channelTitle"][:16],t[:85]))
rows.sort(reverse=True)
print(len(V),"videos in cache;",len(rows),who)
for r in rows[:n]: print(f"{r[0]:>12,} {r[1]} {r[2]} {r[3]:<16} {r[4]}")
