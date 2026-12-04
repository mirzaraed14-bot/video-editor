# ls_videos.py <json>... : videos endpoint results sorted by views: id, views, likes, comments, published, duration, channel, title.
import json, sys, html
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
rows = []
for f in sys.argv[1:]:
    for it in json.load(open(f, encoding="utf-8")).get("items", []):
        s, st, cd = it["snippet"], it["statistics"], it["contentDetails"]
        rows.append((int(st.get("viewCount", 0)), it["id"], st.get("likeCount", "-"), st.get("commentCount", "-"), s["publishedAt"][:16], cd["duration"], s["channelTitle"][:22], html.unescape(s["title"])[:95]))
for r in sorted(rows, reverse=True):
    print(f"{r[0]:>9,} {r[1]} L{r[2]:>6} C{r[3]:>4} {r[4]} {r[5]:>8} {r[6]:22} | {r[7]}")
