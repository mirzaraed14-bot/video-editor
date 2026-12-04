import sqlite3, json, sys
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:X:/Claude Projects/GTA 6/watcher/data/watcher.sqlite?mode=ro", uri=True)
for i in sys.argv[1:]:
    r = c.execute("select title, channel, detail_json from videos where id=?", (i,)).fetchone()
    if not r: print(i, "not in store"); continue
    t, ch, dj = r
    d = ""
    if dj:
        try:
            j = json.loads(dj); d = (j.get("description") or j.get("snippet",{}).get("description") or "")
        except Exception as e: d = dj[:300]
    print(f"=== {i} | {ch} | {t}\n{d[:700]}\n")
