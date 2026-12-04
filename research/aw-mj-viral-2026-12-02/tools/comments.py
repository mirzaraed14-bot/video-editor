# comments.py: top relevance comments for every 2026 AW Short at 500K+ (1 unit per video); saves api/cm_<id>.json
import json,subprocess,sys,html,re
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
API=["python","-I","research/deep-research-2026-11-14/yt_api.py","aw-mj-viral"]
B="research/aw-mj-viral-2026-12-02/"
up=json.load(open(B+"api/uploads.json",encoding="utf-8"))
rows=sorted([u for u in up if u["date"]>="2026-01-01" and u["views"]>=500000],key=lambda u:u["date"])
for u in rows:
    r=subprocess.run(API+["commentThreads","part=snippet","videoId="+u["id"],"order=relevance","maxResults=20","textFormat=plainText"],capture_output=True,text=True,encoding="utf-8")
    if r.returncode: print("!!",u["id"],r.stderr[-200:]); continue
    d=json.loads(r.stdout); json.dump(d,open(B+f"api/cm_{u['id']}.json","w",encoding="utf-8"),ensure_ascii=False)
    cs=[(int(i["snippet"]["topLevelComment"]["snippet"].get("likeCount",0)),i["snippet"].get("totalReplyCount",0),i["snippet"]["topLevelComment"]["snippet"]["textDisplay"]) for i in d.get("items",[])]
    cs.sort(reverse=True)
    print(f'## {u["date"]} {u["views"]:,} {u["title"][:60]}')
    for l,rc,t in cs[:3]: print(f'   [{l} likes, {rc} replies] {re.sub(r"\s+"," ",t)[:120]}')
