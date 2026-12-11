"""Batch 3 (12-10): find the permitted Shorts + candidate source episodes for Luis (I'm An Artist) and Seth Meyers. Data API, Onyx key in a header, never printed."""
import json, sys, re, unicodedata
sys.path.insert(0, r"X:\Claude Projects\video-editor-client\video-editor\research\onyx-samples-1209")
from yt_get import get
sys.stdout.reconfigure(encoding="utf-8")
def norm(s): return re.sub(r"[^a-z0-9 ]+", " ", unicodedata.normalize("NFKD", s).lower()).split()
SHOWS = [("luis", "@imanartistnotasalesman", "Dipset was the best in 2003", ["dipset","cam","jim jones","juelz","freekey","diplomats","harlem"]),
         ("seth", "@latenightseth", "Corrections: Turknical Difficulties", ["corrections","turknical","turkey","thanksgiving"])]
out = {}
for tag, h, title, kws in SHOWS:
    c = get("channels", part="contentDetails,snippet,statistics", forHandle=h)["items"][0]
    up = c["contentDetails"]["relatedPlaylists"]["uploads"]; want = set(norm(title)); best=None; tok=None; pages=0; hits=[]
    while pages < 12:
        pl = get("playlistItems", part="snippet", playlistId=up, maxResults=50, **({"pageToken": tok} if tok else {})); pages += 1
        for it in pl.get("items", []):
            t = it["snippet"]["title"]; vid = it["snippet"]["resourceId"]["videoId"]; d = (it["snippet"].get("description") or "")
            sc = len(want & set(norm(t))) / max(1, len(want))
            if best is None or sc > best[0]: best = (sc, t, vid, it["snippet"]["publishedAt"])
            low = (t + " " + d).lower()
            if any(k in low for k in kws): hits.append((vid, it["snippet"]["publishedAt"][:10], t[:90]))
        tok = pl.get("nextPageToken")
        if (best and best[0] >= 0.9 and pages >= 2) or not tok: break
    out[tag] = {"channel": c["snippet"]["title"], "subs": c["statistics"].get("subscriberCount"), "best": best, "pages": pages, "kw_hits": hits[:40]}
ids = ",".join([v["best"][2] for v in out.values()] + [h[0] for v in out.values() for h in v["kw_hits"]][:48])
vs = {it["id"]: it for it in get("videos", part="contentDetails,statistics,snippet", id=ids).get("items", [])}
for v in out.values():
    b = vs.get(v["best"][2]); v["short"] = {"id": v["best"][2], "title": v["best"][1], "dur": b["contentDetails"]["duration"], "views": b["statistics"].get("viewCount"), "desc": b["snippet"]["description"][:600]} if b else None
    v["kw_hits"] = [(i, d, t, vs[i]["contentDetails"]["duration"] if i in vs else "?", vs[i]["statistics"].get("viewCount") if i in vs else "?") for i, d, t in v["kw_hits"]]
json.dump(out, open(r"X:\Claude Projects\video-editor-client\video-editor\research\onyx-samples-1209\batch3\shorts3.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for k, v in out.items():
    print("==", k, v["channel"], v["subs"], "pages", v["pages"]); print(" SHORT", json.dumps(v["short"], ensure_ascii=False))
    for h in v["kw_hits"]: print("  ", h)
