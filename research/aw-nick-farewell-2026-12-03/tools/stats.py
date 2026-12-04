# stats.py <videos.json>... : id, views, likes, comments, duration, date, channel, title
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
rows = []
for f in sys.argv[1:]:
    for it in json.load(open(f, encoding="utf-8")).get("items", []):
        s = it["snippet"]; st = it.get("statistics", {}); cd = it.get("contentDetails", {})
        rows.append((int(st.get("viewCount", 0)), it["id"], st.get("likeCount", "?"), st.get("commentCount", "?"), cd.get("duration", ""), s["publishedAt"][:16], s["channelTitle"][:20], s["title"][:90]))
for r in sorted(rows, reverse=True): print(f"{r[0]:>10,} {r[1]} L{r[2]} C{r[3]} {r[4]} {r[5]} {r[6]} | {r[7]}")
