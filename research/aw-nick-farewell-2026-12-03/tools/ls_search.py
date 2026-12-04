# ls_search.py <search.json>... : prints id, date, channel, title (utf-8)
import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
for f in sys.argv[1:]:
    print("==", f)
    d = json.load(open(f, encoding="utf-8"))
    for it in d.get("items", []):
        s = it["snippet"]; print(it["id"].get("videoId"), s["publishedAt"][:16], s["channelTitle"][:22], "|", s["title"][:95])
