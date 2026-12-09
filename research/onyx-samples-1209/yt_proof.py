"""YouTube proof for the 12-09 sequences (Data API, metadata only; key sent as a header by yt_get.py, never printed).
1) each show's recent Shorts: median views of the last 50 uploads <= 180 s, and where the permitted Short ranks;
2) beat searches: >= 3 phrasings per story, Shorts (videoDuration=short) + any length, top 8 with views."""
import json, re, statistics, sys
sys.stdout.reconfigure(encoding="utf-8")
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from yt_get import get
SHORTS = {"100q":"V5SqZOziegc","trailblazers":"s-f59MpBZtk","weaponized":"aX9xIZDdYF0","hyperfixated":"2ghBQbfUBQg","sartain":"F7arwXnowjY","ninjas":"xy8aJiW20Hk"}
Q = {
 "100q": ["Nicky Perfect hostage negotiator", "women police officers couldn't wear trousers", "Met police 1988 women skirts uniform", "female police officer 1980s sexism Met"],
 "trailblazers": ["Arielle Zuckerberg", "Mark Zuckerberg sister investor", "being a Zuckerberg in Silicon Valley", "Zuckerberg sister last name"],
 "weaponized": ["2017 New York Times UFO story", "Leslie Kean New York Times UFO article how it happened", "AATIP New York Times 2017 Elizondo story", "Pentagon UFO program revealed 2017"],
 "hyperfixated": ["Harvey Guillen coming out", "inviting in instead of coming out", "Harvey Guillen inviting people in", "rephrase coming out"],
 "sartain": ["Michael Sartain Mean Girls", "Mean Girls movie told us something", "Mean Girls hidden message", "Michael Sartain"],
 "ninjas": ["Ninjas Are Butterflies AI", "AI is smarter than we think", "AI smarter than we think podcast", "AI lying to researchers"],
}
def dur(s):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s); h, mi, se = (int(x or 0) for x in m.groups()); return h*3600+mi*60+se
def vids(ids):
    out = []
    for i in range(0, len(ids), 50):
        r = get("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i+50]))
        for v in r.get("items", []):
            out.append({"id": v["id"], "title": v["snippet"]["title"], "ch": v["snippet"]["channelTitle"], "date": v["snippet"]["publishedAt"][:10],
                        "secs": dur(v["contentDetails"]["duration"]), "views": int(v["statistics"].get("viewCount", 0)),
                        "likes": int(v["statistics"].get("likeCount", 0)), "comments": int(v["statistics"].get("commentCount", 0))})
    return out
res = {}
for slug, sid in SHORTS.items():
    me = vids([sid])[0]
    ch = get("videos", part="snippet", id=sid)["items"][0]["snippet"]["channelId"]
    pl = get("playlistItems", part="contentDetails", playlistId="UU" + ch[2:], maxResults=50)
    up = vids([x["contentDetails"]["videoId"] for x in pl.get("items", [])])
    sh = [v for v in up if v["secs"] <= 180]
    med = statistics.median([v["views"] for v in sh]) if sh else None
    rank = 1 + sum(1 for v in sh if v["views"] > me["views"])
    srch = {}
    for q in Q[slug]:
        for kind, extra in (("shorts", {"videoDuration": "short"}), ("any", {})):
            r = get("search", part="snippet", q=q, type="video", maxResults=8, **extra)
            ids = [x["id"]["videoId"] for x in r.get("items", [])]
            srch[f"{kind}: {q}"] = sorted(vids(ids), key=lambda v: -v["views"]) if ids else []
    res[slug] = {"short": me, "channel": ch, "recent_shorts_n": len(sh), "recent_shorts_median": med, "rank_in_recent_shorts": rank,
                 "top_recent_shorts": sorted(sh, key=lambda v: -v["views"])[:5], "searches": srch}
    print(slug, "shorts n", len(sh), "median", med, "permitted", me["views"], "rank", rank, flush=True)
json.dump(res, open("yt_proof.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("ok")
