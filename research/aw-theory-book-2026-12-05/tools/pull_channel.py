#!/usr/bin/env python3
"""pull_channel.py: one channel's uploads -> raw API JSON + a TSV table (theory book, 5 Dec 2026).

    python -I research/aw-theory-book-2026-12-05/tools/pull_channel.py <label> <UC channel id> [max_uploads]

Every call goes through research/deep-research-2026-11-14/yt_api.py (session aw-theory-book): playlistItems + videos only,
1 unit each, never `search`. Raw answers are saved under api/<label>/ and the table under tables/<label>.tsv.
Run from the repo root.
"""
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = os.path.join(os.path.dirname(ROOT), "deep-research-2026-11-14", "yt_api.py")
SESSION = "aw-theory-book"


def call(endpoint, **params):
    cmd = [sys.executable, "-I", API, SESSION, endpoint] + ["%s=%s" % kv for kv in params.items()]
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


def main():
    label, cid = sys.argv[1], sys.argv[2]
    cap = int(sys.argv[3]) if len(sys.argv) > 3 else 10000
    out = os.path.join(ROOT, "api", label)
    os.makedirs(out, exist_ok=True)
    ch = call("channels", part="snippet,statistics,contentDetails,brandingSettings", id=cid)
    with open(os.path.join(out, "channel.json"), "w", encoding="utf-8") as f:
        json.dump(ch, f, ensure_ascii=False)
    it = ch["items"][0]
    uploads = it["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, token, page = [], None, 0
    while len(ids) < cap:
        params = dict(part="contentDetails", playlistId=uploads, maxResults=50)
        if token:
            params["pageToken"] = token
        d = call("playlistItems", **params)
        with open(os.path.join(out, "pl_%02d.json" % page), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False)
        ids += [x["contentDetails"]["videoId"] for x in d.get("items", [])]
        token = d.get("nextPageToken")
        page += 1
        if not token:
            break
    ids = ids[:cap]
    rows = []
    for i in range(0, len(ids), 50):
        d = call("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]))
        with open(os.path.join(out, "v_%02d.json" % (i // 50)), "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False)
        for v in d.get("items", []):
            st, sn = v.get("statistics", {}), v["snippet"]
            rows.append([v["id"], sn["publishedAt"], str(secs(v["contentDetails"].get("duration"))),
                         st.get("viewCount", ""), st.get("likeCount", ""), st.get("commentCount", ""),
                         sn["title"].replace("\t", " ").replace("\n", " ")])
    os.makedirs(os.path.join(ROOT, "tables"), exist_ok=True)
    tsv = os.path.join(ROOT, "tables", label + ".tsv")
    with open(tsv, "w", encoding="utf-8", newline="\n") as f:
        f.write("# %s | %s | subs %s | channel views %s | videos %s | pulled %s (machine clock) | source api/%s/v_*.json\n" % (
            it["snippet"]["title"], cid, it["statistics"].get("subscriberCount"), it["statistics"].get("viewCount"),
            it["statistics"].get("videoCount"), time.strftime("%Y-%m-%d %H:%M"), label))
        f.write("id\tpublishedAt_utc\tseconds\tviews\tlikes\tcomments\ttitle\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    print("%s: %s | subs %s | %d uploads listed, %d rows -> %s" % (
        label, it["snippet"]["title"], it["statistics"].get("subscriberCount"), len(ids), len(rows), tsv))


if __name__ == "__main__":
    main()
