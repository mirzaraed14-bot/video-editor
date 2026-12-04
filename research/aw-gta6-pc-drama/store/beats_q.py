import sqlite3, re, sys, time, datetime as dt
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:X:/Claude Projects/GTA 6/watcher/data/watcher.sqlite?mode=ro", uri=True)
now = c.execute("select max(ts) from sightings").fetchone()[0]
rows = c.execute("select id,title,channel,is_short,duration,upload_ts,first_seen from videos").fetchall()
gta = re.compile(r"gta|grand theft|rockstar", re.I)
since = time.mktime((2026,11,18,0,0,0,0,0,0))
BEATS = {
 "leak/stolen build/exe/cyberleek": [r"\bleak", r"cyberle", r"\bexe\b", r"stolen", r"\bbuild\b.*(pc|xbox)|xbox build"],
 "2022 hacker / Kurtaj / original leaker": [r"kurtaj", r"original .*leaker|leaker .*(free|released|guilty|sentenc|prison|jail)", r"hacker .*(free|released|guilty|sentenc|prison|jail)"],
 "booting/playable/port": [r"\bport", r"running on pc|on pc", r"playable", r"boot"],
 "multiplayer on PC": [r"multiplayer", r"online .*pc|pc .*online"],
 "fps claims (60/120/170/240)": [r"\b(60|120|144|170|180|240) ?fps", r"frame ?gen", r"dlss"],
 "real or fake / debunk": [r"\bfake", r"real or", r"not really", r"scam", r"\bhoax"],
 "takedown/DMCA/Rockstar responds": [r"dmca", r"take.?two", r"takedown|taken down|shut(s)? down|deleted|nuked", r"rockstar (respond|react|is not happy|panick|shut)"],
 "AI / Claude": [r"\bclaude", r"\bai\b.*(port|pc)|(port|pc).*\bai\b", r"vibe.?cod", r"anthropic"],
 "malware/virus/fake download": [r"malware|virus|trojan", r"download"],
 "meme coin / crypto": [r"meme ?coin|crypto|\$cyber|token"],
 "Xbox 60fps glitch": [r"xbox.*(60|unlock|glitch|quick resume)|quick resume"],
 "Rockstar was slow / PC release date": [r"pc (release|version|date)|release .*pc|coming to pc"],
}
def latest(i):
    s = c.execute("select ts,views from sightings where video_id=? order by ts desc",(i,)).fetchall()
    if not s: return 0,0,None
    v=s[0][1]; t=s[0][0]
    # views ~24h before the last sighting
    old=[x for x in s if x[0] <= t-20*3600]
    g = v-old[0][1] if old else None
    return v,t,g
out=[]
for beat, pats in BEATS.items():
    comp=[re.compile(p,re.I) for p in pats]
    hits={}
    for (i,t,ch,sh,du,up,fs) in rows:
        if not t or not gta.search(t): continue
        if (up or fs or 0) < since: continue
        if not any(p.search(t) for p in comp): continue
        if beat!="2022 hacker / Kurtaj / original leaker" and not re.search(r"\bpc\b|port|leak|cyberle|exe|hack|multiplayer|fps|claude|\bai\b|dmca|take.?two|malware|virus|coin|xbox|download|fake", t, re.I): continue
        hits[i]=(t,ch,sh,du)
    vs=[]
    for i,(t,ch,sh,du) in hits.items():
        v,ts,g=latest(i); vs.append((v,g,i,t,ch,sh,du,ts))
    vs.sort(key=lambda x: x[0], reverse=True)
    n100=sum(1 for x in vs if x[0]>=100000)
    lf=[x for x in vs if not (x[5]==1 or (x[6] and x[6]<=180) or '#short' in x[3].lower())]
    print(f"\n## {beat}: {len(vs)} titles, {n100} at 100K+ (long-form {len(lf)}, at 100K+ {sum(1 for x in lf if x[0]>=100000)})")
    for x in vs[:6]:
        kind = "S" if (x[5]==1 or (x[6] and x[6]<=180) or '#short' in x[3].lower()) else "L"
        g = f"+{x[1]:,}/24h" if x[1] is not None else "n/a"
        print(f"  {x[0]:>10,} {kind} {g:>14} | {x[4][:20]:20} | {x[3][:80]} | {x[2]} | last {dt.datetime.utcfromtimestamp(x[7]):%m-%d %H:%M}")
print("\nstore last sighting UTC:", dt.datetime.utcfromtimestamp(now))
