# usage: python -I vlist.py <videos.json> [n] [since YYYY-MM-DD]  -> sorted by views
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
f = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 50
since = sys.argv[3] if len(sys.argv) > 3 else ""
d = json.load(open(f, encoding="utf-8"))
items = d.get("items", [])
r = sorted(items, key=lambda x: -int(x.get("statistics", {}).get("viewCount", 0)))
for it in r:
    s = it["snippet"]
    if s["publishedAt"][:10] < since: continue
    st = it.get("statistics", {})
    print(it["id"], s["publishedAt"][:10], st.get("viewCount"), st.get("likeCount"), it.get("contentDetails", {}).get("duration"), s["channelTitle"][:22], "|", s["title"][:95])
    n -= 1
    if n <= 0: break
