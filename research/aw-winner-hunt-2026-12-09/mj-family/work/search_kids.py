"""Kid-voice x wider-family searches for the mj-family re-aim (9 Dec 2026).

Run from the repo root:
    python -I research/aw-winner-hunt-2026-12-09/mj-family/work/search_kids.py k01 "query" [k02 "query" ...]
Each pair = 1 search (100 units) + 1 videos call (1 unit), label aw-hunt-mj-family.
Shorts only, published after 2025-12-09, ordered by views. Saves api/<tag>.json and api/v_<tag>.json, prints rows >= 100K.
"""
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.getcwd()
API = os.path.join(ROOT, "research", "deep-research-2026-11-14", "yt_api.py")
OUT = os.path.join(ROOT, "research", "aw-winner-hunt-2026-12-09", "mj-family", "api")
LABEL = "aw-hunt-mj-family"


def call(endpoint, **params):
    args = [sys.executable, "-I", API, LABEL, endpoint] + ["%s=%s" % (k, v) for k, v in params.items()]
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("yt_api failed (%s): %s" % (r.returncode, r.stderr.strip()))
    return json.loads(r.stdout)


argv = sys.argv[1:]
for tag, q in zip(argv[0::2], argv[1::2]):
    s = call("search", part="snippet", q=q, type="video", maxResults=50, order="viewCount",
             videoDuration="short", publishedAfter="2025-12-09T00:00:00Z")
    json.dump({"q": q, "search": s}, open(os.path.join(OUT, tag + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
    ids = [it["id"]["videoId"] for it in s.get("items", []) if it.get("id", {}).get("videoId")]
    v = call("videos", part="snippet,statistics,contentDetails", id=",".join(ids)) if ids else {"items": []}
    json.dump(v, open(os.path.join(OUT, "v_" + tag + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
    print("==", tag, q, len(ids))
    rows = []
    for it in v.get("items", []):
        n = int(it.get("statistics", {}).get("viewCount", 0))
        if n >= 100000:
            sn = it["snippet"]
            rows.append((n, it["id"], sn["publishedAt"][:10], sn["channelTitle"][:18], sn["title"][:95]))
    for r in sorted(rows, reverse=True):
        print("  {:>11,} {} {} {} | {}".format(*r))
