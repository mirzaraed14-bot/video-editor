"""Build CLAIMS.md: every YouTube id cited in IDEAS.md, with the file and row its numbers were copied from.
Usage: python -I claims_ledger.py <IDEAS.md> <velio-videos.csv> <raw/youtube dir> <out CLAIMS.md>"""
import csv, os, re, sys
ideas, table, ytdir, out = sys.argv[1:5]
text = open(ideas, encoding="utf-8").read()
ids = []
for m in re.finditer(r"watch\?v=([\w-]{11})|\b([\w-]{11})\b(?=,| \()", text):
    i = m.group(1) or m.group(2)
    if i and ("@" + i) not in text and re.search(r"[A-Za-z]", i) and re.search(r"[\d_-]|[A-Z].*[a-z]", i) and i not in ids:
        ids.append(i)
rows = {r["id"]: r for r in csv.DictReader(open(table, encoding="utf-8"))}
yt = {}
ytline = {}
for d in ytdir.split(","):  # Pass 2: a comma-separated list of dirs (raw/youtube,raw/api)
  for f in sorted(x for x in os.listdir(d) if x.endswith(".md")):
    for n, line in enumerate(open(os.path.join(d, f), encoding="utf-8"), 1):
        for i in ids:
            if i in line:
                yt.setdefault(i, []).append("%s:%d" % (f, n))
                ytline.setdefault(i, line.strip())
lines = ["# CLAIMS.md: where every video number in IDEAS.md comes from (built by tools/claims_ledger.py)", "",
         "Velio rows: `velio-videos.csv` (copied field by field from `raw/velio/NNN-*.json`, the NNN listed).",
         "Browser rows: `raw/youtube/<file>:<line>` (YouTube pages read 18 Dec in his Chrome, muted).",
         "API rows (Pass 2): `API-NUMBERS.md:<line>` = `raw/api/API-NUMBERS.md`, exact counts from the YouTube Data API, label afterhours-velio18, 18 Dec.", "",
         "| id | title | views | subs | median | comments | published | source |", "|---|---|---|---|---|---|---|---|"]
missing = []
for i in ids:
    r = rows.get(i)
    src = []
    if r: src.append("velio-videos.csv (raw %s)" % r["files"])
    if i in yt: src.append(", ".join(yt[i][:3]))
    if not src: missing.append(i)
    lines.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (i, (r["title"][:60] if r else "(browser only) " + ytline.get(i, "")[:150]).replace("|", "/"),
        r["views"] if r else "in the quoted line", r["subs"] if r else "", r["median"] if r else "", r["comments"] if r else "",
        r["published"] if r else "", "; ".join(src) or "**NO SOURCE**"))
lines += ["", "## Non-video figures", "| claim | source |", "|---|---|",
 "| Crime System 10.7k (09-03), RISKIEST 34.8k (09-05), DIRTIEST 13.6k (09-10), CAN'T 17.7k (09-12) | `presets/youtube/affan-afterhours/ERAS.md` lines 18-22 |",
 "| his channel's 30 video titles, views, ages | `raw/youtube/channel-videos-2026-12-18.md` |",
 "| he got the best ending | `presets/youtube/affan-afterhours/JOBS.md` row 53 |",
 "| video 28 shelved as a repeat (14 Nov) | `X:/Claude Projects/GTA 6/FEEDBACK.md` line 34 |",
 "| launch slate #15 / N7 (criminal profile / good-person test) | `X:/Claude Projects/GTA 6/research/launch-top-20-longforms-2026-11-10.md` lines 114, 151, 192 |",
 "| video 50's script covers the map (Donkin quote, Liberty City report) | `X:/Claude Projects/GTA 6/research/story-dlc-2026-12-02/SCRIPT.md` lines 62, 81-84, 136 |",
 "| six-stars job waiting on his OK since 20 Nov | `X:/Claude Projects/GTA 6/research/six-stars-2026-11-20/README.md` STATUS block |",
 "| theory-lane idea #12 'What Niko Became' | `X:/Claude Projects/GTA 6/research/theory-2026-12-15/THEORY-IDEAS.md` line 63 |",
 "| T2 lane names Lucia (15 Dec) | `presets/youtube/affan-afterhours/JOBS.md` row T2 |",
 "| 53's claim sheet: $2M savings GREEN, 'Hot Together' + Professional profiles AMBER | `X:/Claude Projects/GTA 6/research/why-jason-didnt-jump-2026-12-15/CLAIM-SHEET.md` lines 192-205 (C17, C18) |",
 "| 53's current sequence doesn't mention savings or profiles | grep of `.../why-jason-didnt-jump-2026-12-15/SEQUENCE-V.md` for savings/profile/hot together: no hits (18 Dec) |",
 "| CNN / David Urban coverage: 5 headlines name GTA 6, 3 say 'video games'; date unconfirmed | `raw/web/cnn-urban-2026-12-18.md` |",
 "| channel sizes for Dhruv, The GTA Assassin, Colion Noir, HealthyGamerGG, SECTION VI | `raw/youtube/searches-2026-12-18.md`, 'Channel sizes for the fresh rows' |",
 "| his recent runtimes 8:19-11:40, PC 5:37, Crime System 6:06 (ERAS) / 6:07 (tab) | `raw/youtube/channel-videos-2026-12-18.md` rows; `ERAS.md` line 18 |",
 "| phrasing tallies per card | `raw/youtube/searches-2026-12-18.md`, 'Phrasing tally' (end of file) |",
 "| latro-me medians 321-16,084; gamgamfruit implied 383 and 6,117; noise rows apexfilmshq 6,481.9x / 293, gta6sol 3,726.1x / 27, mcxvi03 495.9x / 50, brogan2k 1,517.2x / 59 | `velio-videos.csv` columns median, median_kind, multiplier (rebuilt 18 Dec from raw/velio 001-053) |",
 "| saved-database queries capped at 20 rows; title filters Gliding 9, Profile 13, Banned 6, Violen 1, Blame 1, CNN 0 | `raw/velio/033-050` (rowCount vs rows) |",
 "| WantedGator 'investigation-led' verdict and the two transcript quotes; Radio Riddle transcript missing | `raw/velio/051-get_video_structure_breakdown_help.full.txt` |",
 "| Velio-tool titles (cards 1, 3, 4) | `raw/velio/052-get_title_writing_help.json`, field analysis |",
 "| card 1 hook option and codevice's 'go fishing' line | `raw/velio/053-get_hook_writing_help.json`, field analysis |",
 "| Gliding Man: 7 channels in 6 days; Q-Online rows; TGG/Assassin descriptions | `raw/youtube/searches-2026-12-18.md`, 'Fourth batch' and 'Q-Online' |",
 "| Gliding Man pitched 19 Nov, never made | `X:/Claude Projects/GTA 6/research/eggs-lore-2026-12-02/CARDS.md` row 13 |",
 "| Kotaku Online 'summer 2027' = 54's D16; 'money is pointless' = 54's D11 | `X:/Claude Projects/GTA 6/research/is-gta6-dead-2026-12-15/CLAIM-SHEET.md` |",
 "| youtube.BLOCKED flag written 05:12:42 PKT by another session | `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED` (read 18 Dec) |",
 "| card 2's chain: Velio call 031 at 23:46:09 UTC (its concept text names the Tetris effect); YouTube psychosis 23:47, real-life effect 23:48, violence + Dhruv 23:52, CNN web search + 'GTA 6 blamed' 23:58 UTC; Q18 00:12:53, Q-Online 00:19:48 UTC; SECTION VI age from the 23:47-23:52 Niko searches | `raw/session-times.md` (extracted from this session's log by `tools/session_times.py`) |",
 "| card 2 is V+: the Tetris-effect thread was already in our files | `X:/Claude Projects/GTA 6/research/topic-check-2026-12-09/answer-patch.md` line 24; CANDIDATES.md C3 |",
 "| research time | this session's log: first entry 2026-12-17T23:28:31Z; IDEAS.md mtime at the final save (stated in IDEAS.md) |",
 "| Trending topics' top videos 8 days to a month old; 4 of 8 topics in the kill log | `raw/velio-app/trending-2026-12-18.md` rows 8, 22, 23, 27, 36, 46, 55, 66 |",
 "| The GTA Assassin: posted 14:27 UTC 16 Dec (Velio), watch page 164,934 read 23:52 UTC 17 Dec (~33 h); Velio's 140,297 from 054 at 00:39 UTC 18 Dec; DarkViperAU posted 04:00 UTC 16 Dec, under 2 days old at 054 | `raw/velio/054` (published_at); `raw/youtube/searches-2026-12-18.md` Q15; `raw/session-times.md` (23:52 UTC; 054 at 00:39:49 UTC) |",
 "| DarkViperAU real medians 79.9k-180.1k | `raw/velio-app/trending-2026-12-18.md`, @darkviperau rows |",
 "| AI-and-GTA-6 lane already his (10 Nov AI Ports Short, 30 Nov Claude Short) | `presets/youtube/affan-afterhours/JOBS.md` lines 31 and 98 |",
 "| early layer: Formats tab 18 cards, samtheashen tier list 113.9k / 166x / 2.3k subs / 4 days | `raw/velio-app/formats-2026-12-18.md` |",
 "| early layer: Trending tab 147 rows + 8 topics, newest row 6 days, real medians (Berserker 2.2k, renzigta6 1.8k, roddy_game 18.1k, jasonpixelgta 30k, harmnone 146.1k) | `raw/velio-app/trending-2026-12-18.md` |",
 "| early-layer scans and filters: rowCounts Wrong About 7, Tipped 2, Epic 1, ' AI' 6, Types 1, Tier 0, Snitch 0, Mod 35, PC 50 | `raw/velio/054-067` (rowCount vs rows) |",
 "| PC/mod channels: 18 in 14 days | `raw/velio/pc-mod-channels-2026-12-18.md` (the written title rule, the 18 counted and the 5 left out) |",
 "| Jason Pixel 'Everyone Was WRONG About Raul' 702,234 (27 Nov) | `X:/Claude Projects/GTA 6/research/theory-2026-12-15/LANDSCAPE.md` line 7 |",
 "| Epic Games story: Vogel claim, Sweeney backing, Zelnick 'zero part', outlets, ~15 Dec | `raw/web/epic-ai-2026-12-18.md` (search summary only; pages not opened) |",
 "| slot 5's Epic lead grep-clean: no Sweeney / Epic Games story in our files | Grep of `X:/Claude Projects/GTA 6/research/**/*.md` for sweeney / epic games: 3 files, all Game Awards store links or a creator code (18 Dec) |",
 "| ports' credits: 'much of this fork's code was written with Claude Code'; last PC Short ~2.5K | `X:/Claude Projects/GTA 6/research/pc-news-short-2026-11-30/CLAUDE-FACTS.md` lines 75, 101 |",
 "| his PC video 'GTA 6 PC Situation Is Getting Out Of Hand...' 1K | `raw/youtube/channel-videos-2026-12-18.md` line 9 |",
 "| card 1 Timing: 7 Lucia videos since 27 Nov, 3 in 14 days | the card 1 table rows (dates in `velio-videos.csv` / searches file) |", ""]
if missing: lines.append("**Ids with no source found: %s**" % ", ".join(missing))
open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("%d ids, %d with no source: %s" % (len(ids), len(missing), missing))
