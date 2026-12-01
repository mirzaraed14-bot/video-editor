# ys.py: one search + stats in a compact table. usage: python -I ys.py <tag> <q> [publishedAfter] [duration] [order]
import json, subprocess, sys, os
sys.stdout.reconfigure(encoding='utf-8')
ROOT = r"X:\Claude Projects\video-editor-client\video-editor"
API = os.path.join(ROOT, r"research\deep-research-2026-11-14\yt_api.py")
OUT = os.path.join(ROOT, r"research\aw30-gta6\api")
tag, q = sys.argv[1], sys.argv[2]
after = sys.argv[3] if len(sys.argv) > 3 else "2026-11-28T00:00:00Z"
dur = sys.argv[4] if len(sys.argv) > 4 else "short"
order = sys.argv[5] if len(sys.argv) > 5 else "viewCount"
def call(*a):
    r = subprocess.run([sys.executable, "-I", API, "aw30-gta6", *a], capture_output=True, text=True, encoding="utf-8", cwd=ROOT)
    sys.stderr.write(r.stderr)
    return json.loads(r.stdout)
args = ["search", "part=snippet", "type=video", f"q={q}", f"order={order}", "maxResults=50", "regionCode=US"]
if after != "-": args.append(f"publishedAfter={after}")
if dur != "any": args.append(f"videoDuration={dur}")
s = call(*args)
ids = [i["id"]["videoId"] for i in s.get("items", [])]
if not ids: print("no results", s); sys.exit()
v = call("videos", "part=snippet,statistics,contentDetails", "id=" + ",".join(ids))
rows = []
for it in v["items"]:
    st = it["statistics"]; sn = it["snippet"]
    rows.append((int(st.get("viewCount", 0)), int(st.get("likeCount", 0) or 0), int(st.get("commentCount", 0) or 0), sn["publishedAt"][:16], it["contentDetails"]["duration"], sn["channelTitle"][:22], it["id"], sn["title"][:80]))
rows.sort(reverse=True)
json.dump({"q": q, "after": after, "dur": dur, "rows": rows}, open(os.path.join(OUT, f"{tag}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for r in rows[:30]:
    print(f"{r[0]:>10,} {r[1]:>8,} {r[2]:>6,} {r[3]} {r[4]:>8} {r[5]:<22} {r[6]} {r[7]}")
