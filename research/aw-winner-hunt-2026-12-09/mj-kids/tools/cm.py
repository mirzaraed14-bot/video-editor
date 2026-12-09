# cm.py <id> [id ...]: one commentThreads call per id (1 unit, label aw-hunt-mj-kids), saves api/cm_<id>.json, prints top 12
import json,subprocess,sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
API=["python","-I","research/deep-research-2026-11-14/yt_api.py","aw-hunt-mj-kids"]
for vid in sys.argv[1:]:
    r=subprocess.run(API+["commentThreads","part=snippet",f"videoId={vid}","order=relevance","maxResults=25","textFormat=plainText"],capture_output=True,text=True,encoding="utf-8")
    try: d=json.loads(r.stdout)
    except Exception: print("==",vid,"ERR",r.stderr[-200:]); continue
    json.dump(d,open(f"research/aw-winner-hunt-2026-12-09/mj-kids/api/cm_{vid}.json","w",encoding="utf-8"),ensure_ascii=False)
    print("==",vid)
    for it in d.get("items",[])[:12]:
        c=it["snippet"]["topLevelComment"]["snippet"]; print(f"{c['likeCount']:>7} {c['textDisplay'][:160].replace(chr(10),' ')}")
