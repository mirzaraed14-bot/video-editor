"""Find each permitted Short's id via the YouTube Data API (metadata only, Onyx key, never printed).
channels.list forHandle/id (1 unit) -> uploads playlist pages (1 unit each) -> title match."""
import json, sys, urllib.parse, urllib.request, re, unicodedata
KEY = open(r"X:\Claude Projects\Abundance Wisdom\Onyx YT API Key.txt", encoding="utf-8").read().strip()
API = "https://www.googleapis.com/youtube/v3/"
def get(ep, **p):
    req = urllib.request.Request(API + ep + "?" + urllib.parse.urlencode(p), headers={"X-goog-api-key": KEY})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
def norm(s):
    s = unicodedata.normalize("NFKD", s).lower()
    return re.sub(r"[^a-z0-9 ]+", " ", s).split()
SHOWS = [
  ("100q", {"forHandle": "@100Questions"}, "We couldn't wear trousers What policing was really like in 1988 Nicky Perfect Explains"),
  ("trailblazers", {"id": "UCOOerepxJVap0tn8E_y6XYw"}, "What It's Like Being a Zuckerberg in Silicon Valley"),
  ("weaponized", {"forHandle": "@JeremyCorbell"}, "How the 2017 New York Times UFO story came together"),
  ("hyperfixated", {"forHandle": "@JosephAShepherd"}, "Harvey Guillen on Rephrasing Coming Out"),
  ("sartain", {"forHandle": "@michaelsartain"}, "The Movie Mean Girls Told Us Something"),
  ("ninjas", {"forHandle": "@ninjasarebutterfliesshow"}, "AI is smarter than we think"),
]
out = {}
for tag, sel, title in SHOWS:
    ch = get("channels", part="contentDetails,snippet,statistics", **sel)
    if not ch.get("items"):
        out[tag] = {"error": "channel not found"}; continue
    c = ch["items"][0]; up = c["contentDetails"]["relatedPlaylists"]["uploads"]
    want = set(norm(title)); best = None; tok = None; pages = 0
    while pages < 40:
        pl = get("playlistItems", part="snippet", playlistId=up, maxResults=50, **({"pageToken": tok} if tok else {}))
        pages += 1
        for it in pl.get("items", []):
            t = it["snippet"]["title"]; w = set(norm(t))
            score = len(want & w) / max(1, len(want))
            if best is None or score > best[0]:
                best = (score, t, it["snippet"]["resourceId"]["videoId"], it["snippet"]["publishedAt"])
        if best and best[0] >= 0.9: break
        tok = pl.get("nextPageToken")
        if not tok: break
    out[tag] = {"channel": c["snippet"]["title"], "channel_id": c["id"], "subs": c["statistics"].get("subscriberCount"),
                "match_score": round(best[0], 2), "title": best[1], "id": best[2], "published": best[3], "pages": pages}
ids = ",".join(v["id"] for v in out.values() if "id" in v)
vs = get("videos", part="contentDetails,statistics", id=ids)
for it in vs.get("items", []):
    for v in out.values():
        if v.get("id") == it["id"]:
            v["duration"] = it["contentDetails"]["duration"]; v["views"] = it["statistics"].get("viewCount")
            v["likes"] = it["statistics"].get("likeCount"); v["comments"] = it["statistics"].get("commentCount")
json.dump(out, open("shorts.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for k, v in out.items(): print(k, json.dumps(v, ensure_ascii=False))
