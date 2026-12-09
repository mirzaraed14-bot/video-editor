# upscan.py <name> <channelId> [since=2025-12-09] [maxpages=10]
# Pages a channel's uploads playlist (1 unit/page), then reads stats with `videos` (1 unit per 50 ids).
# Saves the raw answers to research/aw-winner-hunt-2026-12-09/hp-speed/api/up_<name>_*.json and a TSV table.
# Run from the repo root. Never a search call.
import json, subprocess, sys, re, os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
name, cid = sys.argv[1], sys.argv[2]
since = sys.argv[3] if len(sys.argv) > 3 else "2025-12-09"
mp = int(sys.argv[4]) if len(sys.argv) > 4 else 10
OUT = "research/aw-winner-hunt-2026-12-09/hp-speed/api/"
API = ["python", "-I", "research/deep-research-2026-11-14/yt_api.py", "aw-hunt-hp-speed"]
def call(args):
    r = subprocess.run(API + args, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        sys.stderr.write(r.stderr); sys.exit(r.returncode)
    return json.loads(r.stdout)
pid = "UU" + cid[2:]
tok = None; ids = []; stop = False
for p in range(mp):
    d = call(["playlistItems", "part=snippet", "playlistId=" + pid, "maxResults=50"] + (["pageToken=" + tok] if tok else []))
    json.dump(d, open(OUT + "up_%s_pl%d.json" % (name, p), "w", encoding="utf-8"), ensure_ascii=False)
    for it in d.get("items", []):
        s = it["snippet"]
        if s["publishedAt"][:10] < since: stop = True; continue
        ids.append(s["resourceId"]["videoId"])
    tok = d.get("nextPageToken")
    if stop or not tok: break
rows = []
for i in range(0, len(ids), 50):
    d = call(["videos", "part=snippet,statistics,contentDetails", "id=" + ",".join(ids[i:i+50])])
    json.dump(d, open(OUT + "up_%s_v%d.json" % (name, i // 50), "w", encoding="utf-8"), ensure_ascii=False)
    for it in d.get("items", []):
        st = it.get("statistics", {}); sn = it["snippet"]
        m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", it["contentDetails"].get("duration", ""))
        sec = sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1))) if m else 0
        rows.append((int(st.get("viewCount", 0)), int(st.get("likeCount", 0) or 0), int(st.get("commentCount", 0) or 0),
                     sn["publishedAt"][:10], sec, it["id"], sn["title"]))
rows.sort(reverse=True)
with open(OUT + "up_%s.tsv" % name, "w", encoding="utf-8") as f:
    f.write("views\tlikes\tcomments\tpublished\tsec\tid\ttitle\n")
    for r in rows: f.write("\t".join(map(str, r)) + "\n")
print(name, "videos since", since, ":", len(rows), "pages", p + 1)
for r in rows[:25]: print("\t".join(map(str, r)))
