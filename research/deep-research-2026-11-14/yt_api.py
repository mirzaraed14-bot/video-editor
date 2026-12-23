#!/usr/bin/env python3
"""yt_api.py: the one door to the YouTube Data API v3 for the AW research runs (Affan's key, 14 Nov 2026).

    python -I research/deep-research-2026-11-14/yt_api.py <session> <endpoint> name=value ...

    <session>  : hp-cast | hp-films | bolt-celeb | ig-mj | ig-icons | ig-sports | speed | hub
                 sirius-build = the "Was Oldman A Good Sirius?" finish build (16 Nov 2026)
                 mj-beats, speed-beats = the AW MJ and IShowSpeed beat-mining research sessions (17 Nov 2026)
                 gta-farewell = the AW GTA 5 farewell Short research (17 Nov 2026)
                 gta6-news, gta6-story = the AW GTA 6 launch-day Shorts research (19 Nov 2026)
                 affanwiz = the AffanWiz research session (Affan's OK 15 Nov 2026: channel listings only, 0 searches)
    <endpoint> : search | videos | channels | commentThreads | playlistItems

Examples (from the repo root):
    ... yt_api.py hp-cast search type=video q="tom felton broadway" videoDuration=short order=viewCount maxResults=50
    ... yt_api.py hp-cast videos part=snippet,statistics,contentDetails id=ID1,ID2,ID3   (up to 50 ids; never add maxResults)
    ... yt_api.py hp-cast channels part=snippet,statistics,contentDetails id=UCxxxx
    ... yt_api.py hp-cast playlistItems part=contentDetails playlistId=UUxxxx maxResults=50
        (a channel's latest uploads: its uploads playlist is 'UU' + the channel id after 'UC'; 1 unit, so never `search` for that)

It prints the JSON answer on stdout and a one-line tally on stderr. It never prints the key.
What it enforces:
  - search = 100 units, everything else 1. The day's allowance is 10,000 units (100 searches), shared by every caller,
    reset at midnight Pacific. Each session gets 12 searches per Pacific day (the hub 20); all callers together stop at 95.
  - A request already answered in the last 12 hours comes from the cache, free.
  - Every call is logged in yt_api_log.jsonl next to this file (never the key).
  - HTTP 403 quotaExceeded writes yt_api.QUOTA, and every later call stops (exit 75) until the next Pacific day.
Nothing here touches youtube.com itself, and nothing plays or downloads media.
"""
import datetime
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
KEYFILE = r"X:\Claude Projects\Abundance Wisdom\API Key Abundance Wisdom YT Searcher.txt"
LOG = os.path.join(HERE, "yt_api_log.jsonl")
CACHE = os.path.join(HERE, "yt_api_cache")
QUOTA = os.path.join(HERE, "yt_api.QUOTA")
COST = {"search": 100, "videos": 1, "channels": 1, "commentThreads": 1, "playlistItems": 1}
SESSIONS = {"aw-mj22", "aw-speed22", "aw-hp22", "aw-doom22", "aw-doom-roast22", "aw-doom-verdict21", "aw-nv2-19", "aw-humble19", "aw-paris-rides19", "aw-doom-cast19", "aw-doom-thor19", "aw-doom-more19", "aw-dog19", "aw-hp-series19", "aw-hp-xmas19", "aw-damon19", "aw-fresh19", "afterhours-velio18", "affanwiz-velio18", "aw-velio-lf18", "aw-velio-ideas18", "aw-vidiq18", "aw-pewds17", "aw-adin17", "aw-doom17", "aw-rdj-rake17", "aw-nvlf-edit17", "aw-neverland16", "aw-rdj16", "aw-mj-praise15", "aw-hp15", "aw-speed15", "aw-doom15", "aw-mj15", "aw-doom14", "aw-mj14", "aw-dog14", "aw-speed14", "aw-hp14", "aw-aj-crash", "aw-kai-doom", "aw-paris-jp", "aw-doom-story", "aw-next-three", "aw-study-winners", "aw-study-channels", "aw-study-tutorials", "aw-doom-chrises", "aw-doom-rdj", "aw-doom-cast", "aw-hp-series", "aw-mj-speed", "aw-rdj-doomsday", "aw-hp-newcast", "aw-hunt-teardown", "aw-hunt-mj-family", "aw-hunt-mj-kids", "aw-hunt-hp-speed", "hp-cast", "hp-films", "bolt-celeb", "ig-mj", "ig-icons", "ig-sports", "speed", "hub", "affanwiz",
            "sirius-build", "dad-build", "mj-beats", "speed-beats", "gta-farewell", "gta6-news", "gta6-story", "mj-short", "hp-short", "aw-gta6-reviews", "aw-travis-ch1", "aw-nick-gta6", "mj-winner", "gta6-drama", "aw30-gta6", "aw30-hp", "aw30-mjspeed", "gta6-pc-longform", "aw-bond", "aw-buffett", "aw-caine", "aw-gta6-pc", "aw-mj-viral", "gta6-eggs-lore", "gta6-story-dlc", "gta6-online-40", "gta6-topic-1209", "gta6-missing", "gta6-faceless", "gta6-theory", "gta6-dead", "aw-nick-farewell", "aw-hp-angle", "aw-mj-dec4", "aw-speed-dec4", "aw-style-upgrade", "aw-theory-book", "aw-gambon", "aw-heath-caine", "aw-rickman-rowling", "aw-speed-mandarin"}  # aw-theory-book: the AW competitor theory book (hub brief 5 Dec 2026, Affan 1M ask), default cap 12  # aw-style-upgrade: the AW editing-style upgrade research (hub brief 5 Dec 2026, Affan 1M ask), default cap 12  # aw-nick-farewell: the AW NickEh30 "ends his GTA 6 marathon" Short (Affan 3 Dec, hub brief), cap 25;  # gta6-pc-longform: Afterhours video 48 (GTA 6 PC drama long-form), metadata + the record-day re-check under his 27 Nov "use api brh", default cap 12 (hub 30 Nov 2026);  # mj-winner: the AW MJ BEST Dad winner teardown (hub brief 27 Nov 2026), default cap 12  # aw-nick-gta6: the AW NickEh30 "family friendly" GTA 6 humor Short (hub brief 25 Nov 2026), default cap 12
#  # aw-travis-ch1: the AW GTA 6 Travis Scott "BURN" Short v3, continued on the PC from the Mac (Affan 23 Nov), default cap 12  # aw-gta6-reviews: the AW GTA 6 creators'-verdict Short, continued on the PC from the Mac (Affan 23 Nov), default cap 12  # mj-short / hp-short: the AW daily MJ and HP Short sessions (week of 23 Nov 2026, WEEK-PLAN.md), default cap 12 each  # gta-farewell: the AW GTA 5 farewell Short (Affan 17 Nov), cap 20  # mj-beats / speed-beats: the AW MJ + IShowSpeed research sessions (Affan 17 Nov 2026), default cap 12 each  # dad-build: mj-the-dad-he-never-had overlay sourcing (16 Nov 2026), default cap 12; sirius-build: the Oldman v6 finish (Affan's review 1, 16 Nov), default cap 12
# 18 Dec (hub): aw-velio-lf18 added, 20 searches: AW long-form ideas with Velio (Affan: "for abundance wisdom I want long form and short form ideas").
# 18 Dec (hub): aw-velio-ideas18 added, 20 searches: 5 AW ideas with Velio as a new source (Affan: "give me 5 abundance wisdom ideas").
# 18 Dec ~05:50 PKT (hub): Affan "Give me banger ideas ... really push it with velio": aw-velio-ideas18 20 -> 24, aw-velio-lf18 20 -> 22, afterhours-velio18 3 and affanwiz-velio18 3 (new). Pacific 17 Dec had 69 of 90 used, so these 21 fill the day; the caps are per Pacific day.
# 18 Dec ~02:40 PKT (hub): aw-vidiq18 added, 0 searches (playlistItems/videos only): the vidIQ winners-vs-flops test (Affan: "Start the test").
# 9 Dec ~13:05 PKT (hub): aw-hunt-teardown raised 2 -> 16, re-tasked as the ONE ACT peer-winners lane.
# 9 Dec (hub, Pacific day 9 Dec at 85/95): the last 10 split, aw-hunt-mj-family 16 -> 21 (new Paris sittings), aw-hunt-teardown 16 -> 20 (Prince/Bigi), 1 spare.
# 10 Dec ~20:10 PKT (hub): 5 research lanes added on Affan's "launch new sessions for today: 3 Avengers Doomsday, 1 Harry Potter new series, MJ or Speed": aw-doom-chrises 14, aw-doom-rdj 12, aw-doom-cast 14, aw-hp-series 12, aw-mj-speed 14 (Pacific 10 Dec had 13 of 90 used).
# 10 Dec ~02:00 PKT (hub): aw-rdj-doomsday added, 20 searches (Affan: an RDJ / Avengers: Doomsday Short while the film trends; usable from the 13:00 PKT 10 Dec reset).
# 9 Dec ~21:15 PKT (hub): aw-hp-newcast added, 20 searches (Affan: an HP Short on the NEW HBO cast today; usable from the 13:00 PKT 10 Dec reset).
# 11 Dec ~16:10 PKT (hub): viral study lanes added (Affan: break down Neverland and all the winners, other channels' systems, the tutorials).
# 11 x 8 = 88 of 90: the AW hub 19 Dec ~20:55 PKT (Pacific 19 Dec had 0 used) for Affan's "10 more shorts ... deploy ... Opus 5.5 on high effort for each of these topics"
# 22 Dec ~08:05 PKT (hub): 5 lanes x 12 on Affan's words to Main Brain, 07:53 PKT ("deploy some sessions"); 27 of 90 used on Pacific 21 Dec.
CAP = {"aw-mj22": 12, "aw-speed22": 12, "aw-hp22": 12, "aw-doom22": 12, "aw-doom-roast22": 12, "aw-doom-verdict21": 30, "aw-nv2-19": 8, "aw-humble19": 8, "aw-paris-rides19": 8, "aw-doom-cast19": 8, "aw-doom-thor19": 8, "aw-doom-more19": 8, "aw-dog19": 8, "aw-hp-series19": 8, "aw-hp-xmas19": 8, "aw-damon19": 8, "aw-fresh19": 8, "afterhours-velio18": 3, "affanwiz-velio18": 3, "aw-velio-lf18": 22, "aw-velio-ideas18": 24, "aw-vidiq18": 0, "aw-pewds17": 20, "aw-adin17": 20, "aw-doom17": 25, "aw-rdj-rake17": 16, "aw-nvlf-edit17": 12, "aw-neverland16": 25, "aw-rdj16": 14, "aw-mj-praise15": 22, "aw-hp15": 18, "aw-speed15": 14, "aw-doom15": 14, "aw-mj15": 14, "aw-doom14": 10, "aw-mj14": 10, "aw-dog14": 10, "aw-speed14": 10, "aw-hp14": 10, "aw-aj-crash": 6, "aw-kai-doom": 8, "aw-paris-jp": 0, "aw-doom-story": 14, "aw-next-three": 15, "aw-study-winners": 0, "aw-study-channels": 12, "aw-study-tutorials": 6, "aw-doom-chrises": 14, "aw-doom-rdj": 12, "aw-doom-cast": 14, "aw-hp-series": 12, "aw-mj-speed": 14, "aw-rdj-doomsday": 20, "aw-hp-newcast": 20, "aw-hunt-teardown": 20, "aw-hunt-mj-family": 21, "aw-hunt-mj-kids": 16, "aw-hunt-hp-speed": 16, "aw-heath-caine": 25, "aw-rickman-rowling": 25, "aw-speed-mandarin": 25, "aw-gambon": 25, "aw-theory-book": 15, "aw-hp-angle": 25, "aw-mj-dec4": 25, "aw-speed-dec4": 25, "aw-nick-farewell": 25, "aw-mj-viral": 25, "aw-gta6-pc": 25, "aw-buffett": 25, "aw-caine": 25, "aw-bond": 25, "aw30-gta6": 25, "aw30-hp": 20, "aw30-mjspeed": 30, "gta6-drama": 30, "hp-short": 37, "aw-nick-gta6": 30, "hub": 20, "ig-mj": 18, "affanwiz": 0, "mj-beats": 42, "speed-beats": 30, "gta-farewell": 20, "gta6-news": 30, "gta6-story": 30}  # aw30-gta6 25 / aw30-hp 20 / aw30-mjspeed 30: the AW hub 30 Nov ~07:40 PKT for the 3-a-day research sessions (Affan via Main Brain); # gta6-drama 30: the AW hub 27 Nov ~07:40 PKT for the GTA 6 writer/Mandy drama news Short (Affan: "deploy a session for this"); # hp-short 12 -> 25 by the AW hub 26 Nov ~03:45 PKT (Pacific 25 Nov) for the HP day-2 pick (Affan: "find another topic"); 25 -> 37 at ~05:25 PKT on his "try to make a text sequence for the emma watson angle" (the Sirius finalist had spent 21; all callers 49 of 95, Pacific 25 Nov)  # aw-nick-gta6 12 -> 30 by the AW hub 25 Nov ~19:00 PKT: its STOP 0 was NOT max effort for lack of 3 YouTube phrasings per beat (Pacific 25 Nov had 12 of 95 used)  # gta6-news / gta6-story: the two AW GTA 6 launch-day Short research sessions (Affan 19 Nov: "two shorts today ... deploy research sessions for each"), 30 each; Pacific 19 Nov had 0 of 95 used  # mj-beats/speed-beats 30: Affan's 17 Nov "run the 2nd deep checks ... go on yt and instagram to stress test bits" (Pacific 16 Nov had 24 of 95 used); mj-beats 30 -> 42 on his 17 Nov "fully go all out before we pick a topic for this format" (61 of 95 used)  # ig-mj +6 on 15 Nov ~02:35 for his "go all out" MJ arc, from the idle lanes' unused searches  # aw-hp-angle / aw-mj-dec4 / aw-speed-dec4 25 each: the AW hub 4 Dec 2026 for Affan's "deploy 3 research sessions" (HP angle after Sirius passed 1M, MJ, IShowSpeed episode _Or7gHGYb9Q)
# affanwiz: the AffanWiz research session (creator-shorts). Affan OK'd this key for it on 15 Nov 2026 for channel
# listings only, so its search cap is 0: the 100 searches a day stay with the AW sessions.
# aw-bond 25: the AW "former Bonds on Robert Pattinson" Short research (Affan 1 Dec 2026, his link a7R_RN7bnKc), set by the AW hub
# aw-buffett 25 / aw-caine 25: the AW Warren Buffett and Michael Caine tribute Shorts research (Affan 2 Dec 2026: "deploy a session for warren buffets death ... and also deploy a session for michael caine"), set by the AW hub
# aw-mj-viral 25: the AW Michael Jackson viral-angle research from the 500K+ winners (Affan 2 Dec 2026: "deploy a michale jackson research session ... read my previous winners aka more than 500k views"), set by the AW hub
# aw-gta6-pc 25: the AW GTA 6 PC-port drama compilation Short research (Affan 2 Dec 2026: "deploy a session for this as well"), set by the AW hub
# gta6-dead: Afterhours video 54 "Is GTA 6 dead?" (Affan 15 Dec 2026 rant: honeymoon over, Twitch viewers, no post-story incentive), set by the Afterhours hub, default cap 12
# gta6-theory: Afterhours GTA 6 story-theory long-form research (Affan 15 Dec 2026: viral ending / hard drive / Raul theory videos), set by the Afterhours hub, default cap 12
# gta6-faceless: Afterhours faceless GTA 6 Shorts pilot in the AW system (Affan 9 Dec 2026: "deploy a research session ... figure out a text based sequence that we can make today"), set by the Afterhours hub, default cap 12
# gta6-missing: Afterhours video 52 research (what GTA 6 is missing / nothing to spend money on, money-glitch patch), Affan 9 Dec 2026 "go with the first one, research it fully", set by the Afterhours hub, default cap 12
# gta6-topic-1209: Afterhours topic check, Gemini's Dec 8 patch angles vs others (Affan 9 Dec 2026: "run your own research to see which has more probability of going viral"), set by the Afterhours hub, default cap 12
# gta6-online-40: Afterhours video 51 (Rockstar's $40 GTA 6 Online price leak, C1540), Affan 8 Dec 2026 "start the build", set by the Afterhours hub, default cap 12
# gta6-eggs-lore / gta6-story-dlc: Afterhours videos 49 (Easter eggs with series history) and 50 (more story coming, Jason + Lucia), Affan 2 Dec 2026: "deploy two sessions", set by the Afterhours hub, default cap 12 each
# aw-theory-book 15: the AW competitor theory book (Fable session, Affan 5 Dec 2026); +3 searches on 5 Dec for the third phrasing his max-effort gate asks per topic on the Speed + Michael mall pitch, set by the AW hub
# aw-heath-caine / aw-rickman-rowling / aw-speed-mandarin 25 each: the AW Gemini stress test (Affan 9 Dec 2026: "Deploy three sessions for research"), set by the AW hub 9 Dec ~03:40 PKT; Pacific 8 Dec had 7 of 95 searches used
# aw-gambon 25: the AW Gambon x Felton Short research (Affan 8 Dec 2026: "make this into a text sequence", his inspiration dpaJPydk5bE + an edit sheet), set by the AW hub
# aw-hunt-* (teardown 2, three lanes 16 each): the AW winner hunt (Affan 9 Dec 2026: "Yes start the winter hunt and don't stop until you give me at least 70% success rate"), set by the AW hub 9 Dec ~08:20 PKT; Pacific 8 Dec had 47 of 95 searches used.
# 15 Dec ~22:20 PKT (hub): 5 research lanes, 14 searches each, on Affan's "deploy sessions around our niches ... 5 shorts more today": aw-mj-praise15 (music stars praising MJ, his idea), aw-hp15, aw-speed15, aw-doom15, aw-mj15 (Pacific 15 Dec had 13 of 90 used).
# 15 Dec ~23:10 PKT (hub): aw-mj-praise15 14 -> 22 to find Affan's named stars (Bieber, Beyonce, Jay-Z, Drake, Kanye) + The Weeknd/Usher on camera; Pacific 15 Dec at 61 of 90.
# 16 Dec ~01:00 PKT (hub): aw-hp15 14 -> 18 for Affan's ask: the new-HP-cast Fallon interview (McLaughlin, Stanton, Stout).
# 16 Dec ~17:45 PKT (hub): aw-rdj16, 14 searches, on Affan's ask to cook a Short from the Kimmel RDJ Doomsday interview (16 Dec).
# 16 Dec ~19:40 PKT (hub): aw-neverland16, 25 searches, Affan's 9-min AW long-form script "Why Michael Jackson ACTUALLY Built Neverland".
# 17 Dec ~07:20 PKT (hub): aw-nvlf-edit17, 12 searches, the Neverland long-form EDIT session (Affan 17 Dec: recorded C1562, "do research before you start the edit"): format examples + stats only.
# 17 Dec ~17:30 PKT (hub): aw-rdj-rake17, 16 searches, on Affan's "deploy a session for this" (his screenshot of The Rake / The Luxury Dispatch RDJ interview, 58:22). Pacific 17 Dec had 0 of 95 used.
# 17 Dec ~17:55 PKT (hub): aw-doom17, 25 searches, Affan's "search for all new Avengers doomsday interviews ... do a full fledged research session and give me text sequences that we can actually build". Pacific 17 Dec: 16 + 25 of 95 allotted.
# 17 Dec ~19:10 PKT (hub): aw-pewds17 20 (PewDiePie's dog Edgar) + aw-adin17 20 (Adin Ross gives Drake his 2011 jewelry), Affan's "deploy a research session" x2. Pacific 17 Dec had 15 used; allotted 16+25+20+20 = 81 of 95.
# 21 Dec ~20:15 PKT (hub): aw-doom-verdict21 added, 30 searches: Affan "deploy a research session" for the Doomsday reviewers' verdict Short.
DEFAULT_CAP = 12
# 9 Dec ~18:30 PKT (hub): lowered 95 -> 90. The key's 10,000 units/day ran out first: Pacific 9 Dec hit 9,675 units at 90 searches (search = 100 units, plus videos/playlistItems). 90 keeps ~300 units for free metadata calls.
ALL_CAP = 90
CACHE_HOURS = 12

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass


def die(msg, code):
    sys.stderr.write("yt_api: " + msg + "\n")
    sys.exit(code)


def pacific_day():
    # November is PST (UTC-8); the allowance resets at midnight Pacific.
    return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=8)).strftime("%Y-%m-%d")


def read_log():
    rows = []
    if os.path.exists(LOG):
        with open(LOG, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        rows.append(json.loads(line))
                    except ValueError:
                        pass
    return rows


def append_log(row):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def main():
    if len(sys.argv) < 3:
        die("usage: yt_api.py <session> <endpoint> name=value ... (see the top of this file)", 64)
    session, endpoint = sys.argv[1], sys.argv[2]
    if session not in SESSIONS:
        die("unknown session %r (one of: %s)" % (session, ", ".join(sorted(SESSIONS))), 64)
    if endpoint not in COST:
        die("unknown endpoint %r (one of: %s)" % (endpoint, ", ".join(COST)), 64)
    params = {}
    for a in sys.argv[3:]:
        if "=" not in a:
            die("arguments are name=value, got %r" % a, 64)
        k, v = a.split("=", 1)
        if k.lower() == "key":
            die("never pass a key: this script reads it from the key file itself", 64)
        params[k] = v
    if "part" not in params:
        params["part"] = "snippet" if endpoint in ("search", "commentThreads") else "snippet,statistics,contentDetails"
        if endpoint == "playlistItems":
            params["part"] = "snippet,contentDetails"
    if endpoint == "videos" and "id" in params and "maxResults" in params:
        del params["maxResults"]  # Google rejects maxResults together with id
    day = pacific_day()

    if os.path.exists(QUOTA):
        with open(QUOTA, encoding="utf-8") as f:
            if f.read().strip() == day:
                die("today's allowance is used up (yt_api.QUOTA); it comes back at midnight Pacific", 75)

    os.makedirs(CACHE, exist_ok=True)
    ck = hashlib.sha256((endpoint + "?" + urllib.parse.urlencode(sorted(params.items()))).encode("utf-8")).hexdigest()[:24]
    cpath = os.path.join(CACHE, ck + ".json")
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    if os.path.exists(cpath) and time.time() - os.path.getmtime(cpath) < CACHE_HOURS * 3600:
        with open(cpath, encoding="utf-8") as f:
            data = f.read()
        append_log({"t": stamp, "day": day, "session": session, "endpoint": endpoint, "params": params,
                    "units": 0, "cached": True, "ok": True})
        sys.stdout.write(data + "\n")
        sys.stderr.write("yt_api: %s from the cache (0 units)\n" % endpoint)
        return

    rows = [r for r in read_log() if r.get("day") == day and not r.get("cached") and r.get("endpoint") == "search"]
    mine = sum(1 for r in rows if r.get("session") == session)
    cap = CAP.get(session, DEFAULT_CAP)
    if endpoint == "search":
        if mine >= cap:
            die("%s has used its %d searches for Pacific day %s: use videos/playlistItems, reuse the log, or ask the hub"
                % (session, cap, day), 75)
        if len(rows) >= ALL_CAP:
            die("all callers together have used %d searches today; the rest is the hub's reserve" % len(rows), 75)

    with open(KEYFILE, encoding="utf-8-sig") as f:
        key = f.read().strip()
    url = "https://www.googleapis.com/youtube/v3/" + endpoint + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"X-goog-api-key": key, "Accept": "application/json"})
    row = {"t": stamp, "day": day, "session": session, "endpoint": endpoint, "params": params,
           "units": COST[endpoint], "cached": False}
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace").replace(key, "***")
        reason = ""
        try:
            reason = json.loads(body)["error"]["errors"][0].get("reason", "")
        except Exception:
            pass
        row.update({"ok": False, "http": e.code, "reason": reason})
        append_log(row)
        if e.code == 403 and reason in ("quotaExceeded", "dailyLimitExceeded"):
            with open(QUOTA, "w", encoding="utf-8") as f:
                f.write(day)
            die("HTTP 403 quotaExceeded: today's allowance is used up; stop until midnight Pacific", 75)
        die("HTTP %d %s: %s" % (e.code, reason, body[:400]), 2)
    except Exception as e:  # network trouble
        row.update({"ok": False, "error": type(e).__name__})
        append_log(row)
        die("network error: %s" % str(e).replace(key, "***")[:200], 3)
    row["ok"] = True
    append_log(row)
    with open(cpath, "w", encoding="utf-8") as f:
        f.write(data)
    sys.stdout.write(data + "\n")
    if endpoint == "search":
        sys.stderr.write("yt_api: search (100 units); %s %d/%d searches today, all callers %d/%d\n"
                         % (session, mine + 1, cap, len(rows) + 1, ALL_CAP))
    else:
        sys.stderr.write("yt_api: %s (1 unit)\n" % endpoint)


if __name__ == "__main__":
    main()
