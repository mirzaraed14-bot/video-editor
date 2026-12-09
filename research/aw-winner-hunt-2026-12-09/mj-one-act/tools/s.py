# s.py <tag> <q> [extra name=value ...]: ONE search (100 units, counts against the 16) + ONE videos read of the results (1 unit).
# Saves api/s_<tag>.json and api/s_<tag>_v.json, prints views/likes/date/duration/channel/title/id sorted by views.
# Run from the repo root.
import json, subprocess, sys, re
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
tag, q = sys.argv[1], sys.argv[2]
extra = sys.argv[3:]
OUT = "research/aw-winner-hunt-2026-12-09/mj-one-act/api/"
API = ["python", "-I", "research/deep-research-2026-11-14/yt_api.py", "aw-hunt-hp-speed"]
def call(args):
    r = subprocess.run(API + args, capture_output=True, text=True, encoding="utf-8")
    sys.stderr.write(r.stderr)
    if r.returncode != 0: sys.exit(r.returncode)
    return json.loads(r.stdout)
args = ["search", "part=snippet", "type=video", "q=" + q, "maxResults=50"]
if not any(a.startswith("order=") for a in extra): args.append("order=viewCount")
d = call(args + extra)
json.dump(d, open(OUT + "s_%s.json" % tag, "w", encoding="utf-8"), ensure_ascii=False)
ids = [it["id"]["videoId"] for it in d.get("items", []) if it.get("id", {}).get("videoId")]
if not ids: print("no results"); sys.exit(0)
v = call(["videos", "part=snippet,statistics,contentDetails", "id=" + ",".join(ids[:50])])
json.dump(v, open(OUT + "s_%s_v.json" % tag, "w", encoding="utf-8"), ensure_ascii=False)
rows = []
for it in v.get("items", []):
    st = it.get("statistics", {}); sn = it["snippet"]
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", it["contentDetails"].get("duration", ""))
    sec = sum(int(x or 0) * k for x, k in zip(m.groups(), (86400, 3600, 60, 1))) if m else 0
    rows.append((int(st.get("viewCount", 0)), int(st.get("likeCount", 0) or 0), sn["publishedAt"][:10], sec, sn["channelTitle"][:22], sn["title"][:95], it["id"]))
rows.sort(reverse=True)
for r in rows: print("\t".join(map(str, r)))
