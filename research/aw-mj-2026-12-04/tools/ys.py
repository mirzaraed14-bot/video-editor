"""ys.py <tag> <query> [extra name=value ...]: one search (100 units) + one videos stats call, via yt_api.py label aw-mj-dec4.
Saves api/<tag>.json (search) and api/<tag>_v.json (stats); prints a compact table sorted by views."""
import json, os, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
API = os.path.join(ROOT, "research", "deep-research-2026-11-14", "yt_api.py")
OUT = os.path.join(os.path.dirname(__file__), "..", "api")
tag, q = sys.argv[1], sys.argv[2]
extra = sys.argv[3:]
def call(args):
    r = subprocess.run([sys.executable, "-I", API, "aw-mj-dec4"] + args, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        sys.stderr.write(r.stderr); sys.exit(r.returncode)
    return json.loads(r.stdout)
s = call(["search", "part=snippet", "type=video", "q=" + q, "maxResults=25"] + (extra or ["order=viewCount"]))
json.dump(s, open(os.path.join(OUT, tag + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
ids = [i["id"]["videoId"] for i in s.get("items", [])]
if not ids:
    print(tag, "0 results"); sys.exit(0)
v = call(["videos", "part=snippet,statistics,contentDetails", "id=" + ",".join(ids)])
json.dump(v, open(os.path.join(OUT, tag + "_v.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
rows = sorted(v["items"], key=lambda x: -int(x["statistics"].get("viewCount", 0)))
print(f"{tag}: q={q!r} {extra} -> {len(rows)}")
for x in rows[:12]:
    st = x["statistics"]; sn = x["snippet"]
    print(f"  {int(st.get('viewCount',0)):>11,} {x['contentDetails']['duration']:>9} {sn['publishedAt'][:10]} {x['id']} {sn['channelTitle'][:18]:18} | {sn['title'][:75]}")
