#!/usr/bin/env python3
"""pitch_proof.py: YouTube proof for one pitch beat: a search (100 units, or a saved one) + one videos call (1 unit).

    python -I research/aw-theory-book-2026-12-05/tools/pitch_proof.py <label> ["<query>"] [publishedAfter]

With a query: runs ONE search through yt_api.py (session aw-theory-book; type=video, videoDuration=short, order=viewCount,
maxResults=50) and saves it to api/search/v_<label>.json. Without a query: reuses the saved api/search/v_<label>.json.
Then one `videos` call for the 50 ids -> api/search/vstats_<label>.json and tables/pitch_<label>.tsv (views, date, seconds,
channel, id, title; highest first). Run from anywhere. Never prints the key (yt_api.py holds it).
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = os.path.join(os.path.dirname(ROOT), "deep-research-2026-11-14", "yt_api.py")


def call(endpoint, **params):
    cmd = [sys.executable, "-I", API, "aw-theory-book", endpoint] + ["%s=%s" % kv for kv in params.items()]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        sys.stderr.write("yt_api failed (%d): %s\n" % (p.returncode, p.stderr.strip()[:300]))
        sys.exit(p.returncode)
    return json.loads(p.stdout)


def secs(iso):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?$", iso or "")
    if not m:
        return -1
    d, h, mi, s = (int(x) if x else 0 for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


label = sys.argv[1]
sp = os.path.join(ROOT, "api", "search", "v_%s.json" % label)
if len(sys.argv) > 2:
    params = dict(type="video", q=sys.argv[2], videoDuration="short", order="viewCount", maxResults=50, part="snippet")
    if len(sys.argv) > 3:
        params["publishedAfter"] = sys.argv[3]
    d = call("search", **params)
    with open(sp, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False)
else:
    d = json.load(open(sp, encoding="utf-8"))
ids = [x["id"]["videoId"] for x in d.get("items", []) if x.get("id", {}).get("videoId")]
v = call("videos", part="snippet,statistics,contentDetails", id=",".join(ids[:50]))
with open(os.path.join(ROOT, "api", "search", "vstats_%s.json" % label), "w", encoding="utf-8") as f:
    json.dump(v, f, ensure_ascii=False)
rows = []
for it in v.get("items", []):
    st, sn = it.get("statistics", {}), it["snippet"]
    rows.append((int(st.get("viewCount", 0)), sn["publishedAt"][:10], secs(it["contentDetails"].get("duration")),
                 sn.get("channelTitle", "").replace("\t", " "), it["id"], sn["title"].replace("\t", " ").replace("\n", " ")))
rows.sort(reverse=True)
out = os.path.join(ROOT, "tables", "pitch_%s.tsv" % label)
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write("# query: %s | pulled 2026-12-05 | source api/search/v_%s.json + vstats_%s.json\n" % (sys.argv[2] if len(sys.argv) > 2 else "(saved search)", label, label))
    f.write("views\tpublished\tseconds\tchannel\tid\ttitle\n")
    for r in rows:
        f.write("%d\t%s\t%d\t%s\t%s\t%s\n" % r)
print("%s: %d rows -> %s" % (label, len(rows), out))
