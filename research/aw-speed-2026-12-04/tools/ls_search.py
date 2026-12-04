# ls_search.py <json>... : print id, date, channel, title of YouTube API search results (utf-8 safe).
import json, sys, html
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
for f in sys.argv[1:]:
    d = json.load(open(f, encoding="utf-8")); its = d.get("items", [])
    print("==", f, len(its))
    for it in its:
        s = it["snippet"]; vid = it["id"].get("videoId") if isinstance(it["id"], dict) else it["id"]
        print(vid, s["publishedAt"][:16], s["channelTitle"][:24], "|", html.unescape(s["title"])[:100])
