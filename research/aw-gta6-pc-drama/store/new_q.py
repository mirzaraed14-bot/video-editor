import sqlite3, re, sys, time, datetime as dt
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:X:/Claude Projects/GTA 6/watcher/data/watcher.sqlite?mode=ro", uri=True)
since = time.mktime((2026,11,30,6,0,0,0,0,0))
pat = re.compile(r"\bpc\b|port|recomp|leak|cyberle|multiplayer|claude|dmca|take.?two|emulat|60 ?fps|online", re.I)
gta = re.compile(r"gta|grand theft|rockstar", re.I)
rows = c.execute("select id,title,channel,is_short,duration,upload_ts,first_seen from videos").fetchall()
out=[]
for (i,t,ch,sh,du,up,fs) in rows:
    if not t or not gta.search(t) or not pat.search(t): continue
    if (up or fs or 0) < since: continue
    s = c.execute("select ts,views from sightings where video_id=? order by ts desc limit 1",(i,)).fetchone()
    v = s[1] if s else 0
    kind = "S" if (sh==1 or (du and du<=180) or '#short' in t.lower()) else "L"
    out.append((v,kind,i,ch,t,up or fs))
out.sort(reverse=True)
for v,k,i,ch,t,u in out[:45]:
    print(f"{v:>10,} {k} | {dt.datetime.utcfromtimestamp(u):%m-%d %H:%M} | {ch[:22]:22} | {t[:95]} | {i}")
print(len(out),"titles since 30 Nov 06:00 UTC")
