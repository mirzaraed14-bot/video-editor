import json, sys, subprocess, os, glob
sys.stdout.reconfigure(encoding="utf-8")
D = "research/aw-gta6-pc-drama/api"
files = sys.argv[1:]
ids = []; bysearch = {}
for f in files:
    j = json.load(open(f"{D}/{f}.json", encoding="utf-8"))
    l = [it["id"]["videoId"] for it in j.get("items", []) if it["id"].get("videoId")]
    bysearch[f] = l; ids += [i for i in l if i not in ids]
statf = f"{D}/stats_{'_'.join(files)[:60]}.json"
stats = {}
for k in range(0, len(ids), 50):
    chunk = ids[k:k+50]
    r = subprocess.run([sys.executable, "-I", "research/deep-research-2026-11-14/yt_api.py", "aw-gta6-pc", "videos",
                        "part=snippet,statistics,contentDetails", "id=" + ",".join(chunk)], capture_output=True, text=True, encoding="utf-8")
    for it in json.loads(r.stdout).get("items", []):
        stats[it["id"]] = it
json.dump(stats, open(statf, "w", encoding="utf-8"))
for f, l in bysearch.items():
    rows = []
    for i in l:
        it = stats.get(i)
        if not it: continue
        v = int(it["statistics"].get("viewCount", 0)); lk = int(it["statistics"].get("likeCount", 0) or 0); cm = int(it["statistics"].get("commentCount", 0) or 0)
        rows.append((v, lk, cm, i, it["snippet"]["channelTitle"], it["snippet"]["title"], it["snippet"]["publishedAt"][:16], it["contentDetails"]["duration"]))
    rows.sort(reverse=True)
    print(f"\n## {f}")
    for r in rows[:14]:
        print(f"{r[0]:>10,} {r[1]:>8,}L {r[2]:>6,}C | {r[6]} | {r[7]:>9} | {r[4][:20]:20} | {r[5][:80]} | {r[3]}")
