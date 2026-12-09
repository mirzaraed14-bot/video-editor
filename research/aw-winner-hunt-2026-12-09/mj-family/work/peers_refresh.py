"""Refresh peer channels' recent uploads (free endpoints only) and list family/death MJ Shorts.

Run from the repo root:
    python -I research/aw-winner-hunt-2026-12-09/mj-family/work/peers_refresh.py
Uses only playlistItems + videos (1 unit each) through yt_api.py, label aw-hunt-mj-family. No searches.
Writes api/peers_<channel>.json pages, api/peers_videos.json, and work/peers_family.md.
"""
import json
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.getcwd()
API = os.path.join(ROOT, "research", "deep-research-2026-11-14", "yt_api.py")
OUT = os.path.join(ROOT, "research", "aw-winner-hunt-2026-12-09", "mj-family")
LABEL = "aw-hunt-mj-family"


def call(endpoint, **params):
    args = [sys.executable, "-I", API, LABEL, endpoint] + ["%s=%s" % (k, v) for k, v in params.items()]
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("yt_api failed (%s): %s" % (r.returncode, r.stderr.strip()))
    return json.loads(r.stdout)


# channels already known (from api/v01_peers.json) + seed videos for the rest
CHANNELS = {
    "UCDh0HyrAEfzl4LBVknIW2kQ": "SLY",
    "UCyXARW-O6pbCO4K7ci_QpkQ": "zozyblue",
    "UCi-G8k4nbPV0N1e-4b2WQKw": "FlairShow",
    "UCi-QjAwOXu6mmrNsmPeUa0Q": "Celeb Scope",
    "UC0FgKmDb3zXYzYHhC85t3iw": "Rap Vision",
    "UCsDpzsxAwPej0RZqDDdrq9g": "Wholesome Wendy",
    "UCz15BRxZmc0H08TdN4NmMvA": "Chris Story",
    "UC9mmFBDFJ2m7XrRvEJBaZ0w": "Illumi Nation",
    "UCvZuCs_n15U7eb7yuJXEi_w": "King Of Pop Edits",
    "UCruSVi0roBPBAiGB8H8wBPA": "MJ Classified",
}
SEED_VIDEOS = ["wE-iBo3Uklc", "24sETkh1yQA", "arPcduE3FDw", "bSUHsIHzXCM", "R_3NS3dr90M", "TTjeMSPOyg8",
               "AGpFxe3wi0Y", "K8zrj1ksuMs", "r5drlQZTBPw", "F7c5UjPwCSw", "IK7gn5ofMaI", "NJFKeHCL4aA"]
PAGES = int(os.environ.get("PAGES", "4"))

seed = call("videos", part="snippet", id=",".join(SEED_VIDEOS))
for it in seed.get("items", []):
    CHANNELS.setdefault(it["snippet"]["channelId"], it["snippet"]["channelTitle"])

vids = []
for cid, name in CHANNELS.items():
    token = None
    for page in range(PAGES):
        params = {"part": "contentDetails", "playlistId": "UU" + cid[2:], "maxResults": 50}
        if token:
            params["pageToken"] = token
        try:
            d = call("playlistItems", **params)
        except SystemExit as e:
            print("skip", name, e)
            break
        for it in d.get("items", []):
            vids.append(it["contentDetails"]["videoId"])
        token = d.get("nextPageToken")
        if not token:
            break
    print(name, "ids so far", len(vids))

vids = list(dict.fromkeys(vids))
rows = []
for i in range(0, len(vids), 50):
    d = call("videos", part="snippet,statistics,contentDetails", id=",".join(vids[i:i + 50]))
    rows.extend(d.get("items", []))
json.dump(rows, open(os.path.join(OUT, "api", "peers_videos.json"), "w", encoding="utf-8"), ensure_ascii=False)

FAM = re.compile(r"katherine|joe jackson|joseph|la ?toya|janet|rebbie|jermaine|tito|jackie|marlon|randy|brother|sister|"
                 r"mother|mom\b|mama|father|dad\b|family|siblings|nephew|funeral|memorial|casket|grave|died|death|passed|"
                 r"last words|goodbye", re.I)
MJ = re.compile(r"michael|\bmj\b|jackson", re.I)


def secs(iso):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso)
    h, mi, s = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + s


out = []
for it in rows:
    s = it["snippet"]
    t = s["title"] + " " + s.get("description", "")[:300]
    if not MJ.search(t) or not FAM.search(t):
        continue
    v = int(it["statistics"].get("viewCount", 0))
    d = secs(it["contentDetails"]["duration"])
    out.append((v, s["publishedAt"][:10], it["id"], d, s["channelTitle"], s["title"].replace("|", "/")))
out.sort(reverse=True)
with open(os.path.join(OUT, "work", "peers_family.md"), "w", encoding="utf-8") as f:
    f.write("# Peer channels, family/death MJ uploads (playlistItems + videos, label aw-hunt-mj-family, 9 Dec 2026)\n\n")
    f.write("Channels: %s. Pages per channel: %d. Videos read: %d.\n\n" % (", ".join(CHANNELS.values()), PAGES, len(rows)))
    f.write("| views | date | id | s | channel | title |\n|---|---|---|---|---|---|\n")
    for r in out:
        f.write("| %s | %s | %s | %d | %s | %s |\n" % ("{:,}".format(r[0]), r[1], r[2], r[3], r[4], r[5]))
print("rows", len(rows), "family", len(out))
