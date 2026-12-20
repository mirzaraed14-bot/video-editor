# Chrome top-up, 19 Dec 2026, about 23:10-23:40 PKT (YouTube Data API spent)

**Method:**
- Affan's Chrome, one tab, every page muted, no media played.
- The search results were fetched **in the page** (`fetch('/results?search_query=…')`) and `ytInitialData` was parsed.
- Each Short's counts were read by fetching `/shorts/<id>` in the page and parsing `viewCount`, `lengthSeconds`, `publishDate` and `ownerChannelName`.
- These were **unpaced** in-page fetches. One batch of about 20 watch-page fetches timed out (renderer, 45 s) and was redone in batches of 4-6.
- No downloads and no yt-dlp.

**Queries:**
- "paris jackson \"grown up to be\" neverland" (page load; nothing relevant)
- "paris jackson spoiled brat"
- "paris jackson chores rides neverland"
- "paris jackson chuck e cheese circus circus"
- "paris jackson would have grown up to be"
- "paris jackson neverland rides weekends shorts"
- "michael jackson kids earned neverland rides"

**Counts as read (id: views | length s | publish date | channel):**
```
SMWaOGc1i3g: 78275 | 38 | 2026-09-06 | Unsolved
dHpiOWKKpFE: 27102 | 5 | 2026-09-08 | +1 Trending News
SIvGrn_gyPw: 25805 | 4 | 2026-08-17 | Visible Stories shorts
KPfcer6rEaw: 9690 | 4 | 2026-08-12 | Infinity Trends
vtwhl6oGUK0: 8564 | 55 | 2026-08-13 | King Of Pop Edits
qWywirJUC_M: 5388 | 4 | 2026-08-17 | World Of Memories
Af6R5GilAtw: 4766 | 8 | 2026-08-18 | StarWave Media
Mi2bdpeksXU: 4348 | 5 | 2026-12-10 | Celebrity Vault
D8ZLq304rwM: 3693 | 10 | 2026-08-20 | CelebBuzz
G2gwkvrocNQ: 2851 | 5 | 2026-08-15 | Hollywood Buzz
wX9XYoA7-QQ: 2314 | 5 | 2026-09-13 | Love Light
vmJXKcGOaqY: 1735 | 5 | 2026-08-20 | StarBuzz News
fouoGFDf1go: 1640 | 60 | 2026-08-13 | Pop Briefing – With Alex Mercer
nQJZvxeBCyc: 633 | 7 | 2026-05-23 | STARNIX TV
OuX-dfHHyi4: 390 | 5 | 2026-10-03 | Loud Archive
fDAmLTIOjfU: 46 | 35 | 2026-05-31 | Retro Movie Archive
```
The search-results page also showed `mvUM-SbolrM` at 422,383 views, against 422,244 in the API pull.

**Transcripts NOT read:** the three longer Shorts (38 s, 55 s and 60 s), so whether they end on the punchline is unknown. Their titles point to "not for us" or "banned".
