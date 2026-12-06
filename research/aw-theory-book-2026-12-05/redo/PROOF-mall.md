# PROOF-mall: saved YouTube and Instagram proof for the Speed x Michael Jackson mall Short (files only, read 5 Dec 2026)
YOUTUBE PHRASINGS SAVED (rule needs 3 different phrasings; strict = different words, loose = every saved string near the topic): T1 MJ shopping/closed mall: strict 2 (`michael jackson supermarket shopping`, `michael jackson supermarket`, the second only adds a publishedAfter filter), loose 3 (+ `michael jackson shut down toy store for his kids`); none says mall, closed or store. T2 Speed lonely: strict 3 (`ishowspeed feels alone` 17 Nov, `ishowspeed feel alone lonely therapy` 30 Nov, `ishowspeed lonely` 4 Dec), loose 7; 0 for can't go out, normal life or "I'm a human". T3 Speed + MJ: 2 (both 29 Nov). T4 Aspire/Emma Grede: 2 (both 4 Dec). Only T2 reaches 3, and only for "lonely".
BIGGEST ON-TOPIC YOUTUBE NUMBERS (views, read 2026-12-05 unless the cell says otherwise; judged from titles, some are false hits, see Part A): T1 27,982,368 (PodCut Chronicles, `N2mVlKg4qVk`), 15,934,514 (Regis Galerie, read 2026-12-03), 15,688,368 (Chris Story), 12,663,225 (Marshmallows Diary), 8,169,476 (박랜덤).
T2: 926,590 (Lost Reality "At The End Of The Day I'm Still A Human Being...", `-MM3TgHqjzU`), 920,755 (DaPlug, `nVq2DON5YKw`), 92,790 (The Modern Take "Can't Enjoy a Normal Day Out"), 39,648 (read 2026-11-30), 27,417; unchecked: 11,595,577 "Saddest DM". T3: 30,242,669 (Nexxo Recaps), 26,410,067 and 24,220,530 (both read 2026-11-30), 19,864,241 (deagzzzshorts "Michael Jackson Of Streaming"), 13,616,302 (read 2026-11-30). T4: 793,236 (Emma Grede's own upload), 92,790, 32,829, 31,667, 27,417.
SAME ID, DIFFERENT NUMBERS (never merged): `N2JhM6zom4Q` 19,838,465 (`tables/pitch_mj.tsv:10`, 2026-12-05 16:43) vs 19,864,241 (`redo/api/refresh_1845.json`, 2026-12-05 18:39) vs 18,296,157 (2026-11-30); `DANTvdVdSgI` 6,867 (2026-12-04 15:04) vs 92,790 (2026-12-05 18:39).
INSTAGRAM, searches (tile loads / "No results") and reels with numbers, counted from the saved logs: T1 MJ shopping 4 / 2 near-phrasings, 7 reels (5 with 3 or more numbers, 1 over 100K likes: `CwWgV-yoixS` 141.2K likes; `DakEl-btN1H` 1.3m views). T2 Speed lonely/fame cost 5 / 0 (plus 17 Nov searches not itemised), 12 reels, 6 over 100K likes (best on the lonely line: `DdzHMk0H1ob` 380.1K likes; the 482.2K and 750K reels are growth and mood edits per `FRAMEWORK-MAP.md:65-69`).
IG T3 Speed + MJ 1 / 3 No results, 2 tiny reels (308 and 7 likes). IG T4 Aspire/Grede 2 tag loads, 4 reels-tab loads, 0 / 4 No results, 9 reels opened (episode reel `DgfS2_eOT5f` 7.1M views and 592K likes on 2026-12-04; 732.2K likes on 2026-12-05).
THE MALL LINE ON INSTAGRAM: `DggoVCkNdjG` (caramelmagazineusa, the Speed "mall alone" clip) 754k views in about 9 h with 47.3K likes (`aw-speed-2026-12-04/IG-LOG.md:20-21`, read 2026-12-04); 164.4K likes on 2026-12-05 (`redo/IG-SPEED-MJ.md:7`). The Michael closed-mall reel `CwWgV-yoixS` (insidehistory) 141.2K likes (`notes/IG-LOG.md:37`, read 2026-12-05).
VERDICTS.md (Part C): Speed "£1.79 To Ronaldo's Boots" corrected from "liked" to REJECTED (HUB:1763; his words `aw-speed-2026-11-17/README.md:41`); Pattinson corrected to DROPPED (HUB:599); Streamers Rated, Culkin, PC drama, Stevie/Bieber/Nick Part 2, Watkins rows got line refs; rows 13a-13c / items 11-13 added (alone card "too dry", capsules rework, "Millions Know Speed, Not Darren"); a Corrections block sits at the top.
PART D: 9 AW Shorts match your title words (none with shop, store, mall, supermarket, normal, lonely or alone); biggest 950,126 views (2024-12-29, 41 s), 566,356 (2026-08-15, 32 s), 368,160 (2026-07-08, 26 s); newest 3,253 (2026-12-05).
UNITS AND DATES: every YouTube number is views (never likes), every Instagram number says its unit, "read" dates are the saved file's date, and no new search, API call, web page or media was used.
FLAGS: slips in files I may not edit: `redo/CANDIDATES.md:12` calls the supermarket reel MJ-125, but it is MJ-113 (`redo/BANK-mj.md:198`); `redo/BANK-mj.md:421` says "6.19M IG views" while its source `research/aw-mj-viral-2026-12-02/work2/CLUSTERS.md:14` says "YT 6.19M". New YouTube searches were not run; nothing was played; no web.


---

# PART A. Saved YouTube search results

## A.0 How this was found (so you can repeat it)
- A YouTube `search` result does not carry its query or its views. The query is in the call log `research/deep-research-2026-11-14/yt_api_log.jsonl` (4,429 lines; 726 search calls, 719 distinct). The cache file name is the first 24 hex characters of sha256 of `search?` plus the sorted, url-encoded params (`yt_api.py` line 127), so every logged search maps to `research/deep-research-2026-11-14/yt_api_cache/<24 hex>.json`. Of the 719, 53 returned no results or have no cache file, and carry no videos.
- Saved copies of searches inside the job folders (`.../api/s_*.json`, `.../api/search/v_*.json`, `aw30-mjspeed/api/s*.json`) were matched to the log by their exact set of video ids. In all the folders you named I found 221 search files; every one with a query string is also in the log. No saved search sits in `research/aw-speed-pick-2026-11-13*` (no `api` folder) or in `research/aw-mj-2026-11-17/`, `research/aw-mj-2026-12-04/` or `research/aw-mj-viral-2026-12-02/` on these four topics (their queries are about Bashir, Diana, hospitals, tours, Christmas).
- Views: a search result has none. For every id I used the newest copy among 2,418 saved `videos` responses (47,611 ids) anywhere under `research/`; the cell shows that file and the file date as the read date. Where the same id has several readings I show the newest and name the others when they matter.
- "On-topic" lists were judged from the titles only (nothing played). The raw top-5 lists are what the query returned by views; most of it is off-topic (the search sorts by views, not by fit). Em dashes in titles are written " - ".
- The tables hold only what is on disk. Nothing was searched today.


## A.1 Michael Jackson shopping / supermarket / closed mall / closed store

**A.1.1 Saved queries**

| # | exact `q` | day ran | file holding the results | params | ids | strict / loose |
|---|---|---|---|---|---|---|
| 1 | `michael jackson supermarket shopping` | 2026-12-05 | `deep-research-2026-11-14/yt_api_cache/e851cd300f36d4819900e106.json`; saved copy `aw-theory-book-2026-12-05/api/search/v_mj_store.json` | videoDuration=short, order=viewCount | 50 | strict 1 |
| 2 | `michael jackson supermarket` | 2026-12-05 | `deep-research-2026-11-14/yt_api_cache/c982b4ea61e8a5a4342db592.json`; saved copy `aw-theory-book-2026-12-05/api/search/v_mj_store_recent.json` | videoDuration=short, order=viewCount, publishedAfter=2026-09-01T00:00:00Z | 50 | strict 1 again (same words, publishedAfter 2026-09-01) |
| 3 | `michael jackson shut down toy store for his kids` | 2026-11-22 | `deep-research-2026-11-14/yt_api_cache/7f4c34c15b9a0b807aa5b25f.json` | order=relevance | 25 | loose (a toy store, order relevance, not a supermarket or mall) |

Not saved anywhere (checked in the log): any search with `mall`, `closed`, `closed a store`, `first shopping`, `30 years`, `deli`, `Private Home Movies shopping`. The closed-store Shorts on other channels reached our files by a channel pull (Chris Story: `research/aw-theory-book-2026-12-05/api/chrisstory/`, `tables/chrisstory.tsv`), not by a search. `tables/pitch_mj_store.tsv` (header line 1: `# query: michael jackson supermarket shopping | pulled 2026-12-05`) and `tables/pitch_mj_store_recent.tsv` (`# query: michael jackson supermarket | pulled 2026-12-05`) were made by `tools/pitch_proof.py` from the two 5 Dec searches above; they hold the same 50 + 50 results with views, date and seconds.

**A.1.2 Raw top 5 per query (as returned, by views)**

**Query `michael jackson supermarket shopping`** | ran 2026-12-05 | session aw-theory-book | params {"type": "video", "videoDuration": "short", "order": "viewCount", "maxResults": "50"} | results held in `deep-research-2026-11-14/yt_api_cache/e851cd300f36d4819900e106.json` and saved copy `aw-theory-book-2026-12-05/api/search/v_mj_store.json` | 50 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 141,319,117 | 2009-06-26 | Giraldi Media | Michael Jackson Pepsi Generation | `po0jY4WvCIc` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) |
| 64,794,602 | 2026-06-07 | MichaelJacksonCJ | Own the vibe  -  that's the whole deal.#caijun #michaeljacksoncaijun#michael #mj | `I8MZPx0IlPo` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) |
| 27,982,368 | 2026-05-20 | PodCut Chronicles | Michael Jackson Rented a Whole Supermarket to Buy Cereal | `N2mVlKg4qVk` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) |
| 25,541,626 | 2024-09-26 | Ventures of the kurious mind | Eddie Griffin tells the story of Michael Jackson buying the Beatles 😂 | `cv9AshOUym0` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) |
| 20,062,421 | 2024-10-26 | Javierr | Why walk when you can moonwalk 😎😝 | `-4EyhlLxixc` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) |

**Query `michael jackson supermarket`** | ran 2026-12-05 | session aw-theory-book | params {"type": "video", "videoDuration": "short", "order": "viewCount", "maxResults": "50", "publishedAfter": "2026-09-01T00:00:00Z"} | results held in `deep-research-2026-11-14/yt_api_cache/c982b4ea61e8a5a4342db592.json` and saved copy `aw-theory-book-2026-12-05/api/search/v_mj_store_recent.json` | 50 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 25,290,627 | 2026-09-01 | Techno Hari | Ranking The Funniest MJ Impersonator  #michaeljackson #funny #61 | `E6bZPGGetSs` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store_recent.json` (2026-12-05) |
| 18,284,697 | 2026-09-08 | MoralesShorts | Ranking Best Michael Jackson Hee Hee Moments | `7Lg0mOSQyZo` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store_recent.json` (2026-12-05) |
| 7,229,266 | 2026-09-25 | 멜로디와사람들 | 마트를 통째로 빌려야 했던 마이클잭슨 | `MDEtTmBgnzY` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store_recent.json` (2026-12-05) |
| 4,994,286 | 2026-10-07 | Mindlab | Joe Rogan On MJ's Craziest Moment🤯 | `3jNoILzvx3o` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store_recent.json` (2026-12-05) |
| 1,740,443 | 2026-11-21 | J Bollywood Timeline | Michael Jackson & Mr.Bean (Rowan Atkinson) Through The Years✨ | `msnlwN1WgX0` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store_recent.json` (2026-12-05) |

**Query `michael jackson shut down toy store for his kids`** | ran 2026-11-22 | session mj-short | params {"type": "video", "maxResults": "25", "order": "relevance"} | results held in `deep-research-2026-11-14/yt_api_cache/7f4c34c15b9a0b807aa5b25f.json` | 25 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 55,768,178 | 2023-12-09 | Michael Jackton | Have you ever played this game? #michaeljackton #kingofpop #zerogravity #game #m | `Iv2ZZwF7-XA` | `aw-mj-2026-11-23/api/s05.videos.json` (2026-11-23) |
| 41,767,125 | 2023-05-27 | VICTOR PEPPER | Michael Jackson left alone😢 @miguelmavf  #tiktok | `THj022GDcrM` | `aw-theory-book-2026-12-05/api/search/vstats_mj_diana.json` (2026-12-05) |
| 39,262,576 | 2024-09-26 | Your Favorite Silly Monsters  | Michael Jackson Thriller music video #thriller #michaeljackson #halloween #horro | `ZpRXioI8Yx4` | `deep-research-2026-11-14/yt_api_cache/d489c165bb2f71c78d92a1c3.json` (2026-12-02) |
| 28,482,232 | 2025-10-23 | SLY | MICHAEL JACKSON ALMOST LAUGHS WHILE HELD AT GUNPOINT DURING EARTH SONG 😂 | `l_UGbKCdKzo` | `aw-theory-book-2026-12-05/api/sly/v_23.json` (2026-12-05) |
| 21,726,397 | 2023-06-07 | JulseyHipHop | Michael Jackson Meets A Super Fan | `4Zmt4R3nTNM` | `aw-theory-book-2026-12-05/api/search/vstats_mj_security.json` (2026-12-05) |

**A.1.3 Raw top 5 across all three saved queries**

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 141,319,117 | 2009-06-26 | Giraldi Media | Michael Jackson Pepsi Generation | `po0jY4WvCIc` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) |
| 64,794,602 | 2026-06-07 | MichaelJacksonCJ | Own the vibe  -  that's the whole deal.#caijun #michaeljacksoncaijun#michael #mj | `I8MZPx0IlPo` | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) |
| 55,768,178 | 2023-12-09 | Michael Jackton | Have you ever played this game? #michaeljackton #kingofpop #zerogravity #game #m | `Iv2ZZwF7-XA` | `aw-mj-2026-11-23/api/s05.videos.json` (2026-11-23) |
| 41,767,125 | 2023-05-27 | VICTOR PEPPER | Michael Jackson left alone😢 @miguelmavf  #tiktok | `THj022GDcrM` | `aw-theory-book-2026-12-05/api/search/vstats_mj_diana.json` (2026-12-05) |
| 39,262,576 | 2024-09-26 | Your Favorite Silly Monsters  | Michael Jackson Thriller music video #thriller #michaeljackson #halloween #horro | `ZpRXioI8Yx4` | `deep-research-2026-11-14/yt_api_cache/d489c165bb2f71c78d92a1c3.json` (2026-12-02) |

**A.1.4 On-topic top 5 (titles judged), with the saved query that returned each**

| views | published | channel | title | id | returned by saved search (day) | views read in file (date) | note |
|---|---|---|---|---|---|---|---|
| 27,982,368 | 2026-05-20 | PodCut Chronicles | Michael Jackson Rented a Whole Supermarket to Buy Cereal | `N2mVlKg4qVk` | `michael jackson supermarket shopping` (2026-12-05) | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) | `tables/pitch_mj_store.tsv:5` shows the same 27,982,368, 6 s |
| 15,934,514 | 2015-02-10 | Regis Galerie | Michael Jackson goes shopping in Las Vegas | `HRnCX-8hA4A` | `michael jackson shut down toy store for his kids` (2026-11-22), plus 3 other queries (Bashir x2, `michael jackson i love to tour`) | `deep-research-2026-11-14/yt_api_cache/89ca24384ad94bb20e9e9d5c.json` (2026-12-03) | 2015 upload, the PHM shopping footage; the toy-store query is the only topic query that returned it |
| 15,688,368 | 2026-06-28 | Chris Story | Michael Jackson Closed a Store 😱 | `NKuSxLuSmgo` | `michael jackson supermarket shopping` (2026-12-05) | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) | `tables/pitch_mj_store.tsv:8`, 22 s |
| 12,663,225 | 2026-05-25 | Marshmallows Diary | Michael Jackson Had to Rent a Supermarket to Shop Like a Normal Person | `ByP3RmxEvqg` | `michael jackson supermarket shopping` (2026-12-05) | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) | `tables/pitch_mj_store.tsv:9`, 6 s |
| 8,169,476 | 2021-12-29 | 박랜덤 | 난생 처음 마트를 간 마이클 잭슨 | `ndofcAO6prg` | `michael jackson supermarket shopping` (2026-12-05) | `aw-theory-book-2026-12-05/api/search/vstats_mj_store.json` (2026-12-05) | `tables/pitch_mj_store.tsv:11`, 56 s; Korean title (first time in a mart) |

Next in line from the second search: `MDEtTmBgnzY` 7,229,266 views (멜로디와사람들, Korean, "had to rent the whole mart", 2026-09-25, 25 s; `michael jackson supermarket` 2026-12-05, `tables/pitch_mj_store_recent.tsv:5`). On disk but NOT from a search (do not count as search proof): Chris Story's "Michael Jackson Closed a ..." series from the channel pull (`tables/chrisstory.tsv`, read 2026-12-05): Gym `9jZaYXvCDiI` 11,304,838 (line 94), Restaurant `sJIGQ1KZnPI` 8,981,005 (line 118), Cinema `Oo4MX5uoSQ8` 7,523,239 (line 136), McDonald's `lGvjHY6N7xs` 5,976,228 (line 74). Chris Tucker "going to the mall with Michael Jackson" `Wkm_VABjNi0` 5,667,511 views (Film Cafe, 2026-06-03), read 2026-11-17 in `deep-research-2026-11-14/yt_api_cache/5a24c43b59d58f8370ccfa63.json` (a `videos` call, no search of ours returned it). "Why Michael Jackson Closed The Toy Store" `9-xsA7xchrY` 1,503,213 views (Chris Story, 2026-11-01, 24 s; `redo/BANK-mj.md:233`).

**A.1.5 Phrasings for T1.** Strict: 2 (`michael jackson supermarket shopping`; `michael jackson supermarket`). The second is the first with one word dropped plus `publishedAfter=2026-09-01`, so it is a date-filtered re-run, not a new phrasing. Loose: 3 (adding the toy-store query). The rule needs 3: **not met on a strict count.** Missing wordings: closed mall, closed store, "first shopping experience in 30 years", "dream to go in a supermarket". Note `WORKING.md:53` already cites 27,982,368 / 15,688,368 / 12,663,225 as "closed-mall Shorts" (they come from query 1, `tables/pitch_mj_store.tsv:5, 8, 9`); the numbers are right.


## A.2 IShowSpeed lonely / fame cost / can't go out / normal life / "I'm a human"

**A.2.1 Saved queries**

| # | exact `q` | day ran | file holding the results | params | ids | strict / loose |
|---|---|---|---|---|---|---|
| 1 | `ishowspeed feels alone` | 2026-11-17 | `deep-research-2026-11-14/yt_api_cache/1132fa88962b1b53a6cf2c2d.json`; saved copy `aw-speed-2026-11-17/pass3/api/s_f1a_alone.json` | videoDuration=short, order=viewCount | 50 | strict 1 |
| 2 | `ishowspeed feel alone lonely therapy` | 2026-11-30 | `deep-research-2026-11-14/yt_api_cache/8bf71a98bec5c1f9400dad03.json`; saved copy `aw30-mjspeed/api/k03.json` | order=viewCount | 4 | strict 2 (no videoDuration filter, 4 results) |
| 3 | `ishowspeed lonely` | 2026-12-04 | `deep-research-2026-11-14/yt_api_cache/2e5bd3d35737aef74c5b71c1.json`; saved copy `aw-speed-2026-12-04/api/s2_ishowspeed_lonely.json` | order=viewCount | 50 | strict 3 (no videoDuration filter, all lengths) |
| 4 | `ishowspeed i need a therapist` | 2026-11-17 | `deep-research-2026-11-14/yt_api_cache/35e324e766725b7d67620ae3.json`; saved copy `aw-speed-2026-11-17/pass3/api/s_f1a_therapist.json` | videoDuration=short, order=viewCount | 10 | loose (therapist) |
| 5 | `ishowspeed nobody understands me` | 2026-11-17 | `deep-research-2026-11-14/yt_api_cache/72b2bec662b5fcd86fdfeadb.json`; saved copy `aw-speed-2026-11-17/pass3/api/s_fr_nobody.json` | videoDuration=short, order=viewCount | 2 | loose (2 results) |
| 6 | `ishowspeed lonely akon car` | 2026-11-17 | `deep-research-2026-11-14/yt_api_cache/984af7241cae319308013f58.json`; saved copy `aw-speed-2026-11-17/pass3/api/s_akon.json` | videoDuration=short | 50 | loose (the Akon song joke, not fame cost) |
| 7 | `ishowspeed singing lonely paris car` | 2026-11-17 | `deep-research-2026-11-14/yt_api_cache/33f04b18033e7e113b1b8c0a.json`; saved copy `aw-speed-2026-11-17/pass3/api/s_paris.json` | (none) | 50 | loose (the Akon song joke, not fame cost) |

Not saved anywhere: any search with `fame`, `famous`, `normal`, `can't go`, `mall`, `deli`, `hotel`, `human`, `everybody else`. The closest are the two Emma Grede searches in A.4, whose results carry the titles "Can't Enjoy a Normal Day Out" and "being lonely". The 17 Nov `FRAMEWORK-MAP.md:55-62` also lists planned searches (`ishowspeed lonely despite success`, `ishowspeed same person`, `ishowspeed real side` ...) that are not in the log.

**A.2.2 Raw top 5 per query (as returned, by views)**

**Query `ishowspeed feels alone`** | ran 2026-11-17 | session speed-beats | params {"type": "video", "videoDuration": "short", "order": "viewCount", "maxResults": "50"} | results held in `deep-research-2026-11-14/yt_api_cache/1132fa88962b1b53a6cf2c2d.json` and saved copy `aw-speed-2026-11-17/pass3/api/s_f1a_alone.json` | 50 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 91,288,122 | 2025-06-17 | deagzzzshorts | iShowSpeed Almost Ruined A Fan's Career 😭😭 #ishowspeed #fan #edit | `AACID2AMoK4` | `aw-speed-2026-11-17/pass3/api/v_trolls.json` (2026-11-17) |
| 40,772,294 | 2024-03-14 | nuqi | iShowSpeed Reacts To Messi Movie 🤣💓 | `gxk-CnQQcXk` | `aw-speed-2026-11-17/pass3/api/v_trolls.json` (2026-11-17) |
| 34,803,619 | 2024-03-02 | nuqi | iShowSpeed's Revenge... ⚡😈 | `7C1Hj4AtLqo` | `aw-speed-2026-11-17/pass3/api/v_alive.json` (2026-11-17) |
| 28,758,805 | 2025-05-11 | deagzzzshorts | The Side of iShowSpeed Nobody Talks About ❤️‍🩹❤️‍🩹 #ishowspeed #speed #edit | `e-DYcpaCaTA` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 28,059,443 | 2025-06-20 | deagzzzshorts | iShowSpeed Cries After Leaving Amy 💔💔 #ishowspeed #amy #edit | `QyygS1hHt-c` | `aw-speed-2026-11-17/pass3/api/v_f1a_alone.json` (2026-11-17) |

**Query `ishowspeed feel alone lonely therapy`** | ran 2026-11-30 | session aw30-mjspeed | params {"type": "video", "maxResults": "50", "order": "viewCount"} | results held in `deep-research-2026-11-14/yt_api_cache/8bf71a98bec5c1f9400dad03.json` and saved copy `aw30-mjspeed/api/k03.json` | 4 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 39,648 | 2026-09-29 | WONDER UPDATED | IShowSpeed Opens Up About Feeling Alone 💔 #viral #trending #ishowspeed | `D631I3OUODc` | `deep-research-2026-11-14/yt_api_cache/70b7d612e2d09659b07a9c24.json` (2026-11-30) |
| 24,490 | 2025-09-20 | faixxxshortsss | Ishowspeed Says He Needs A Therapist Since He Feel Alone🥺❤‍🩹#ishowspeed #therapy | `2cS7TUzKYdI` | `deep-research-2026-11-14/yt_api_cache/70b7d612e2d09659b07a9c24.json` (2026-11-30) |
| 22,409 | 2025-09-24 | Viral Shorts | iShowSpeed Shocks Fans: Admits Feeling Lonely on Stream! | `uSIqdZGgZ5I` | `deep-research-2026-11-14/yt_api_cache/70b7d612e2d09659b07a9c24.json` (2026-11-30) |
| 10,869 | 2025-09-19 | Detox | IShowSpeed say he need a therapist because he feels nobody understand him & feel | `_U15S2qRAY8` | `deep-research-2026-11-14/yt_api_cache/70b7d612e2d09659b07a9c24.json` (2026-11-30) |

**Query `ishowspeed lonely`** | ran 2026-12-04 | session aw-speed-dec4 | params {"type": "video", "order": "viewCount", "maxResults": "50"} | results held in `deep-research-2026-11-14/yt_api_cache/2e5bd3d35737aef74c5b71c1.json` and saved copy `aw-speed-2026-12-04/api/s2_ishowspeed_lonely.json` | 50 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 160,674,724 | 2024-12-17 | Live Speedy | iShowSpeed Reacts To iShowSponge | `TaPj2FWEgj4` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 159,485,405 | 2025-04-09 | IShowSpeed | One Way Out 🕳️ #ishowspeed | `43U-qppkN64` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 141,747,408 | 2025-03-17 | Txmshorts | When the precious memory kicks in 😭 #ishowspeed #speed #edit | `RN6pAxO2jbU` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 123,982,369 | 2024-11-10 | deagzzzshorts | No way she did that 💀💀 #ishowspeed #edit | `tnE-1xs64ls` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 101,533,068 | 2026-02-26 | Speededitshorts | Speed Met the Cutest Girl 💖💖#ishowspeed #cutegirl #omegle | `w-kWM-tsgtc` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |

**Query `ishowspeed i need a therapist`** | ran 2026-11-17 | session speed-beats | params {"type": "video", "videoDuration": "short", "order": "viewCount", "maxResults": "50"} | results held in `deep-research-2026-11-14/yt_api_cache/35e324e766725b7d67620ae3.json` and saved copy `aw-speed-2026-11-17/pass3/api/s_f1a_therapist.json` | 10 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 24,490 | 2025-09-20 | faixxxshortsss | Ishowspeed Says He Needs A Therapist Since He Feel Alone🥺❤‍🩹#ishowspeed #therapy | `2cS7TUzKYdI` | `deep-research-2026-11-14/yt_api_cache/70b7d612e2d09659b07a9c24.json` (2026-11-30) |
| 10,869 | 2025-09-19 | Detox | IShowSpeed say he need a therapist because he feels nobody understand him & feel | `_U15S2qRAY8` | `deep-research-2026-11-14/yt_api_cache/70b7d612e2d09659b07a9c24.json` (2026-11-30) |
| 10,294 | 2024-09-03 | I show meat | Speed really needs a therapist 😭 #fans #ishowspeed #fanspeed #ishowspeedshorts # | `nQg441O7mwo` | `aw-speed-2026-11-17/pass3/api/v_f1a_therapist.json` (2026-11-17) |
| 5,303 | 2023-01-18 | Crook Chronicles  | iShowspeed and gf do therapy with Kai Cenat #shorts | `IXYJRZ7k0sw` | `aw-speed-2026-11-17/pass3/api/v_f1a_therapist.json` (2026-11-17) |
| 2,840 | 2025-09-19 | Stevenson Etienne  | #ishowspeed on #Twitch / @ishowspeed on day he needs a therapist | `Wec4wXZEgkQ` | `aw-speed-2026-11-17/pass3/api/v_f1a_therapist.json` (2026-11-17) |

**Query `ishowspeed nobody understands me`** | ran 2026-11-17 | session speed-beats | params {"type": "video", "videoDuration": "short", "order": "viewCount", "maxResults": "50"} | results held in `deep-research-2026-11-14/yt_api_cache/72b2bec662b5fcd86fdfeadb.json` and saved copy `aw-speed-2026-11-17/pass3/api/s_fr_nobody.json` | 2 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 28,758,805 | 2025-05-11 | deagzzzshorts | The Side of iShowSpeed Nobody Talks About ❤️‍🩹❤️‍🩹 #ishowspeed #speed #edit | `e-DYcpaCaTA` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 0 | 2026-09-23 | VYRAL | I finally realized why nobody understands me! | `crOMTGZToto` | `aw-speed-2026-11-17/pass3/api/v_fr_nobody.json` (2026-11-17) |

**Query `ishowspeed lonely akon car`** | ran 2026-11-17 | session speed-beats | params {"type": "video", "videoDuration": "short", "maxResults": "50"} | results held in `deep-research-2026-11-14/yt_api_cache/984af7241cae319308013f58.json` and saved copy `aw-speed-2026-11-17/pass3/api/s_akon.json` | 50 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 141,747,408 | 2025-03-17 | Txmshorts | When the precious memory kicks in 😭 #ishowspeed #speed #edit | `RN6pAxO2jbU` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 44,574,314 | 2025-08-22 | Hoanftbl | Always Messi..😂 | `YY-uAB5aB38` | `aw-speed-2026-11-17/pass3/api/v_akon.json` (2026-11-17) |
| 37,302,363 | 2026-08-25 | Nexxo Recaps | No one expected he would pull it off at the end 😳 #ishowspeed | `dGYxCES8zbw` | `aw-speed-2026-11-17/pass3/api/v_akon.json` (2026-11-17) |
| 16,416,812 | 2025-02-14 | AidenManEdits | Bro got @IShowSpeed to name a CAR 💀🙏 and its GOOD 🗣️🔥 #cars #edit #ishowspeed #s | `P_JKRkhBM84` | `aw-speed-2026-11-17/pass3/api/v_akon.json` (2026-11-17) |
| 7,290,856 | 2025-07-06 | YourAverageEditor | Lonely Lonely I Guess I'm lonely train #shorts #funny #kpop #viral #viralvideo # | `H7XTldh0nvM` | `aw-speed-2026-11-17/pass3/api/v_akon.json` (2026-11-17) |

**Query `ishowspeed singing lonely paris car`** | ran 2026-11-17 | session speed-beats | params {"type": "video", "maxResults": "50"} | results held in `deep-research-2026-11-14/yt_api_cache/33f04b18033e7e113b1b8c0a.json` and saved copy `aw-speed-2026-11-17/pass3/api/s_paris.json` | 50 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 32,218,757 | 2025-08-30 | IShowSpeed | HOW DID HE DO THAT ??? | `9Q5MSy27KBQ` | `deep-research-2026-11-14/yt_api_cache/41fef1bc7594d2efae9cbc94.json` (2026-11-30) |
| 30,272,225 | 2025-09-22 | Justin Bieber | Justin Bieber - SPEED DEMON | `4WcD2ncHMVs` | `aw-speed-2026-11-17/pass3/api/v_paris.json` (2026-11-17) |
| 27,753,605 | 2022-06-28 | Dripped Shorts | DaBaby Exposes a Fake Fan 😂 | `HrQgyNtIMH4` | `aw-speed-2026-11-17/pass3/api/v_paris.json` (2026-11-17) |
| 27,307,911 | 2025-09-05 | LEOCRI FOOTBALL | Couldn’t Handle Neymar’s Dance 👑🔥 | `l3gxjy9NDJY` | `aw-speed-2026-11-17/pass3/api/v_paris.json` (2026-11-17) |
| 19,546,655 | 2025-05-07 | Music Media | Eminem is SCARED of Ariana Grande 😨🤬 | `DeHouzQ4BW8` | `aw-speed-2026-11-17/pass3/api/v_paris.json` (2026-11-17) |

**A.2.3 Raw top 5 across the seven saved queries**

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 160,674,724 | 2024-12-17 | Live Speedy | iShowSpeed Reacts To iShowSponge | `TaPj2FWEgj4` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 159,485,405 | 2025-04-09 | IShowSpeed | One Way Out 🕳️ #ishowspeed | `43U-qppkN64` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 141,747,408 | 2025-03-17 | Txmshorts | When the precious memory kicks in 😭 #ishowspeed #speed #edit | `RN6pAxO2jbU` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 123,982,369 | 2024-11-10 | deagzzzshorts | No way she did that 💀💀 #ishowspeed #edit | `tnE-1xs64ls` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 101,533,068 | 2026-02-26 | Speededitshorts | Speed Met the Cutest Girl 💖💖#ishowspeed #cutegirl #omegle | `w-kWM-tsgtc` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |

**A.2.4 On-topic top 5 (titles judged)**

| views | published | channel | title | id | returned by saved search (day) | views read in file (date) | note |
|---|---|---|---|---|---|---|---|
| 926,590 | 2025-01-25 | Lost Reality | At The End Of The Day I'm Still A Human Being... | `-MM3TgHqjzU` | `ishowspeed lonely` (2026-12-04) | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) | `aw-speed-2026-12-04/SEQUENCES.md:257` lists it with the lonely lane; 925,272 on 2026-12-04 (`aw-speed-2026-12-04/api/v2_1.json`) |
| 920,755 | 2026-08-10 | DaPlug | IShowSpeed Asks Kai Cenat If He Feels Lonely! ❤️‍🩹 | `nVq2DON5YKw` | `ishowspeed feels alone` (2026-11-17); `ishowspeed lonely` (2026-12-04) | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) | 920,185 on 2026-11-17, 920,727 on 2026-12-04 (same file as above) |
| 92,790 | 2026-12-04 | The Modern Take | Why iShowSpeed Can't Enjoy a Normal Day Out @EmmaGrede #ishowspeed | `DANTvdVdSgI` | `ishowspeed emma grede` (2026-12-04) | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) | Emma Grede clip, "Normal Day Out"; 6,867 on 2026-12-04 15:04 (`aw-speed-2026-12-04/api/v_clips2.json`) |
| 39,648 | 2026-09-29 | WONDER UPDATED | IShowSpeed Opens Up About Feeling Alone 💔 #viral #trending #ishowspeed | `D631I3OUODc` | `ishowspeed feels alone` (2026-11-17); `ishowspeed feel alone lonely therapy` (2026-11-30) | `deep-research-2026-11-14/yt_api_cache/70b7d612e2d09659b07a9c24.json` (2026-11-30) | 39,597 on 2026-11-17 |
| 27,417 | 2026-12-04 | Mindstance | IShowSpeed gets brutally honest about being lonely #shorts @EmmaGrede | `t6LeDcCKWW4` | `ishowspeed emma grede` (2026-12-04) | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) | "brutally honest about being lonely"; 5,505 on 2026-12-04 15:04 |

Hits the title test would let in but that are NOT loneliness: `e-DYcpaCaTA` "The Side of iShowSpeed Nobody Talks About" 28,758,805 views (2026-12-05 `redo/api/refresh_1845.json`), returned by 3 of these searches, is his brother's "I hate you" moment, per `aw-speed-2026-12-04/SEQUENCES.md:259`; the Akon "Lonely" and "Mr Lonely" song edits (for example `D34GBZC_9aA` 4,576,220 views, `H7XTldh0nvM` 7,290,856) are song memes. Not checked: `CuT5-vT1bVg` "iShowSpeed's Saddest DM" 11,595,577 views (deagzzzshorts, 2025-09-05, read 2026-12-05 in `redo/api/refresh_1845.json`; 11,595,213 on 2026-12-04; `SEQUENCES.md:258` says "not checked"). `FRAMEWORK-MAP.md:86` (17 Nov): "YT loneliness stays at or under 920K".

**A.2.5 Phrasings for T2.** Strict: 3 (`feels alone`, `feel alone lonely therapy`, `lonely`), loose: 7. The rule's 3 is met for the word "lonely" only. For the three mall beats (can't go out, normal life, "I'm a human") there is no saved search of its own: 0 of 3.


## A.3 IShowSpeed together with Michael Jackson (any crossover)

**A.3.1 Saved queries**

| # | exact `q` | day ran | file holding the results | params | ids | strict / loose |
|---|---|---|---|---|---|---|
| 1 | `ishowspeed michael jackson` | 2026-11-29 | `deep-research-2026-11-14/yt_api_cache/612016e8783b38ff342456fd.json`; saved copy `aw30-mjspeed/api/s07_speed_mj.json` | videoDuration=short, order=viewCount | 50 | strict 1 (videoDuration short) |
| 2 | `ishowspeed driver drove michael jackson` | 2026-11-29 | `deep-research-2026-11-14/yt_api_cache/27dc432397acb4e86b6ad6d5.json`; saved copy `aw30-mjspeed/api/s09_speed_driver.json` | videoDuration=short, order=viewCount | 50 | strict 2 (a driver story, narrower) |

Crossover videos also appear inside single-name searches, but those are not Speed-plus-Michael phrasings: `michael jackson` (2026-11-16, 11-29, 11-30 and 12-05; `tables/pitch_mj.tsv` is the 12-05 one), `ishowspeed streamer of the year speech` (2026-11-29) and `ishowspeed messi` (2026-11-29). Not saved: `michael jackson of streaming`, `speed new michael jackson`, `bro is michael jackson`.

**A.3.2 Raw top 5 per query (as returned, by views)**

**Query `ishowspeed michael jackson`** | ran 2026-11-29 | session aw30-mjspeed | params {"type": "video", "maxResults": "50", "videoDuration": "short", "order": "viewCount"} | results held in `deep-research-2026-11-14/yt_api_cache/612016e8783b38ff342456fd.json` and saved copy `aw30-mjspeed/api/s07_speed_mj.json` | 50 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 207,809,428 | 2025-03-20 | Ironaldox | IShowSpeed free KFC code 😂❤️ ￼ | `2hU04zBz0Ic` | `deep-research-2026-11-14/yt_api_cache/2f5e73abb756a00019f8fb29.json` (2026-11-30) |
| 160,674,724 | 2024-12-17 | Live Speedy | iShowSpeed Reacts To iShowSponge | `TaPj2FWEgj4` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 129,199,560 | 2026-03-31 | IShowSpeed | I SWEAR I DIDNT MEAN TO DO THAT #ishowspeed | `nqkP_TUiD4Q` | `deep-research-2026-11-14/yt_api_cache/2f5e73abb756a00019f8fb29.json` (2026-11-30) |
| 110,337,272 | 2024-08-26 | silent | IShowSpeed vs Mbappe vs Vini Jr vs Ronaldo - Meeting Wax Figure | `EuSZ7phx57E` | `deep-research-2026-11-14/yt_api_cache/2f5e73abb756a00019f8fb29.json` (2026-11-30) |
| 90,561,510 | 2025-03-31 | IShowSpeed | Super idol🇨🇳 #ishowspeed | `fZWufgrkCcw` | `deep-research-2026-11-14/yt_api_cache/2f5e73abb756a00019f8fb29.json` (2026-11-30) |

**Query `ishowspeed driver drove michael jackson`** | ran 2026-11-29 | session aw30-mjspeed | params {"type": "video", "maxResults": "50", "videoDuration": "short", "order": "viewCount"} | results held in `deep-research-2026-11-14/yt_api_cache/27dc432397acb4e86b6ad6d5.json` and saved copy `aw30-mjspeed/api/s09_speed_driver.json` | 50 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 2,090,035 | 2024-07-07 | Jeffington | POV: IShowSpeed Finding a Nice Car in Roblox Driving Empire!!👀🔥 #roblox #driving | `TDiUHpZ0fIo` | `deep-research-2026-11-14/yt_api_cache/2c6719a821837c92021b8467.json` (2026-11-30) |
| 1,747,117 | 2024-07-07 | CarterDaCar | IShowSpeed Crashes In Roblox Driving Empire! #drivingempire  #roblox #robloxgame | `rtZXqLJvHQQ` | `deep-research-2026-11-14/yt_api_cache/2c6719a821837c92021b8467.json` (2026-11-30) |
| 1,219,010 | 2024-06-13 | Ishoww | Speed meets Michael Jackson 😂😂 #ishowspeed #shorts #funnymemes | `62b6vygJUJc` | `deep-research-2026-11-14/yt_api_cache/2c6719a821837c92021b8467.json` (2026-11-30) |
| 425,543 | 2025-07-09 | Yayo | Speed surpassed Michael Jackson at 20 years old😳🔥 #Speed #ishowspeed #imyayo | `VnNsc6If9FE` | `aw30-mjspeed/api/v05.json` (2026-11-30) |
| 219,835 | 2025-07-15 | iboclips | IShowSpeed’s Driver Who Once Drove For Michael Jackson, Says The Crowd For Speed | `RX8Y0YXxcYk` | `aw30-mjspeed/api/v05.json` (2026-11-30) |

**A.3.3 Raw top 5 across both saved queries**

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 207,809,428 | 2025-03-20 | Ironaldox | IShowSpeed free KFC code 😂❤️ ￼ | `2hU04zBz0Ic` | `deep-research-2026-11-14/yt_api_cache/2f5e73abb756a00019f8fb29.json` (2026-11-30) |
| 160,674,724 | 2024-12-17 | Live Speedy | iShowSpeed Reacts To iShowSponge | `TaPj2FWEgj4` | `aw-speed-2026-12-04/api/v2_1.json` (2026-12-04) |
| 129,199,560 | 2026-03-31 | IShowSpeed | I SWEAR I DIDNT MEAN TO DO THAT #ishowspeed | `nqkP_TUiD4Q` | `deep-research-2026-11-14/yt_api_cache/2f5e73abb756a00019f8fb29.json` (2026-11-30) |
| 110,337,272 | 2024-08-26 | silent | IShowSpeed vs Mbappe vs Vini Jr vs Ronaldo - Meeting Wax Figure | `EuSZ7phx57E` | `deep-research-2026-11-14/yt_api_cache/2f5e73abb756a00019f8fb29.json` (2026-11-30) |
| 90,561,510 | 2025-03-31 | IShowSpeed | Super idol🇨🇳 #ishowspeed | `fZWufgrkCcw` | `deep-research-2026-11-14/yt_api_cache/2f5e73abb756a00019f8fb29.json` (2026-11-30) |

**A.3.4 On-topic top 5 (titles judged)**

| views | published | channel | title | id | returned by saved search (day) | views read in file (date) | note |
|---|---|---|---|---|---|---|---|
| 30,242,669 | 2026-09-24 | Nexxo Recaps | Bro is the Modern Michael Jackson 🥶 #ishowspeed | `ptmgfStjoBs` | `ishowspeed michael jackson` (2026-11-29); also `michael jackson` (2026-12-05) | `aw-theory-book-2026-12-05/api/search/vstats_mj.json` (2026-12-05) | `tables/pitch_mj.tsv:7`; `#ishowspeed`, "Modern Michael Jackson" |
| 26,410,067 | 2026-06-15 | RYZO | Ranking Ishowspeed Michael Jackson dance funny moments 😂 #shorts #ytshorts #isho | `NxJtHbhZKcA` | `ishowspeed michael jackson` (2026-11-29) | `aw30-mjspeed/api/v02.json` (2026-11-30) | dance moments, read 2026-11-30 |
| 24,220,530 | 2026-06-21 | wklerClips | Bro might be the new Micheal Jackson🤯 #ishowspeed #edit | `5ZIcUZG3HI0` | `ishowspeed michael jackson` (2026-11-29) | `aw30-mjspeed/api/v02.json` (2026-11-30) | "new Micheal Jackson", read 2026-11-30 |
| 19,864,241 | 2026-11-13 | deagzzzshorts | Bro is Michael Jackson Of Streaming 👑🔥 | `N2JhM6zom4Q` | `ishowspeed michael jackson` (2026-11-29); `michael jackson` (2026-11-29, 2026-12-05); `ishowspeed streamer of the year speech` (2026-11-29) | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) | "Michael Jackson Of Streaming"; 19,838,465 in `tables/pitch_mj.tsv:10` (2026-12-05 16:43); 18,296,157 on 2026-11-30 (`aw30-mjspeed/api/v01.json`); 6,942,403 on 2026-11-17; the cited 18.30M of `COMPARE.md:22` is the 11-30 reading |
| 13,616,302 | 2026-05-26 | Its Nominal | Michael Jackson & Ishowspeed Networth Comparison 😯 #shorts | `Md0IDczOsCg` | `ishowspeed michael jackson` (2026-11-29) | `deep-research-2026-11-14/yt_api_cache/2f5e73abb756a00019f8fb29.json` (2026-11-30) | net worth comparison, read 2026-11-30 |

Also saved: `62b6vygJUJc` "Speed meets Michael Jackson" 1,219,010 views (Ishoww, 2024-06-13; returned by `ishowspeed driver drove michael jackson`, 2026-11-29; read 2026-11-30 in `deep-research-2026-11-14/yt_api_cache/2c6719a821837c92021b8467.json`); `iqzeVW-E45g` "Messi x IShowSpeed x Michael Jackson x Ronaldo: THEN vs NOW" 1,750,519 (Chronofiy, 2026-11-14; returned by `ishowspeed messi`).

**A.3.5 Phrasings for T3.** Strict: 2. The rule's 3 is **not met**. Also note `aw30-mjspeed/COMPARE.md` (30 Nov) priced the "Michael Jackson of streaming" claim at 60-90K (`redo/CANDIDATES.md:19`).


## A.4 IShowSpeed on the Aspire podcast / Emma Grede

**A.4.1 Saved queries**

| # | exact `q` | day ran | file holding the results | params | ids | strict / loose |
|---|---|---|---|---|---|---|
| 1 | `ishowspeed emma grede` | 2026-12-04 | `deep-research-2026-11-14/yt_api_cache/532ec7558aae8e368e09b0aa.json`; saved copy `aw-speed-2026-12-04/api/s_ishowspeed_emma_grede.json` | publishedAfter=2026-12-02T00:00:00Z, order=viewCount | 50 | strict 1 (publishedAfter 2026-12-02, all lengths) |
| 2 | `ishowspeed aspire podcast` | 2026-12-04 | `deep-research-2026-11-14/yt_api_cache/6e830e977ea37e3981c01d9d.json`; saved copy `aw-speed-2026-12-04/api/s_ishowspeed_aspire_podcast.json` | publishedAfter=2026-12-02T00:00:00Z, order=viewCount | 50 | strict 2 (publishedAfter 2026-12-02, all lengths) |

Related saved queries from the same Emma Grede episode (not about the podcast name): `ishowspeed bought his mom a house`, `ishowspeed mom kicked him out`, `ishowspeed mom paycheck` (all 2026-12-04, session aw-speed-dec4; the paycheck clip `mg_qotuPD2g` 8,415 views, read 2026-12-04 in `aw-speed-2026-12-04/api/v2_2.json`, shows up in `ishowspeed emma grede`). Clip pulls by id: `aw-speed-2026-12-04/api/v_clips1.json`, `v_clips2.json`.

**A.4.2 Raw top 5 per query (as returned, by views)**

**Query `ishowspeed emma grede`** | ran 2026-12-04 | session aw-speed-dec4 | params {"type": "video", "publishedAfter": "2026-12-02T00:00:00Z", "order": "viewCount", "maxResults": "50"} | results held in `deep-research-2026-11-14/yt_api_cache/532ec7558aae8e368e09b0aa.json` and saved copy `aw-speed-2026-12-04/api/s_ishowspeed_emma_grede.json` | 50 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 793,236 | 2026-12-03 | Emma Grede | What's Next for the World's Biggest Streamer? (IShowSpeed on Building a Media Em | `_Or7gHGYb9Q` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 92,790 | 2026-12-04 | The Modern Take | Why iShowSpeed Can't Enjoy a Normal Day Out @EmmaGrede #ishowspeed | `DANTvdVdSgI` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 32,829 | 2026-12-03 | Averagen't Clip | IShowSpeed and the Teenage Life He Never Got to Experience @EmmaGrede | `Kzx2l1EjHSs` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 31,667 | 2026-12-03 | Ouroboros | IShowSpeed's secret to going viral 🤯@EmmaGrede Watch the full podcast on YT | `JgNtK4XiEp4` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 27,417 | 2026-12-04 | Mindstance | IShowSpeed gets brutally honest about being lonely #shorts @EmmaGrede | `t6LeDcCKWW4` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |

**Query `ishowspeed aspire podcast`** | ran 2026-12-04 | session aw-speed-dec4 | params {"type": "video", "publishedAfter": "2026-12-02T00:00:00Z", "order": "viewCount", "maxResults": "50"} | results held in `deep-research-2026-11-14/yt_api_cache/6e830e977ea37e3981c01d9d.json` and saved copy `aw-speed-2026-12-04/api/s_ishowspeed_aspire_podcast.json` | 50 ids

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 793,236 | 2026-12-03 | Emma Grede | What's Next for the World's Biggest Streamer? (IShowSpeed on Building a Media Em | `_Or7gHGYb9Q` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 32,829 | 2026-12-03 | Averagen't Clip | IShowSpeed and the Teenage Life He Never Got to Experience @EmmaGrede | `Kzx2l1EjHSs` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 4,352 | 2026-12-04 | LifeGlitchhyt  | IShowSpeed admitted this about streaming 💀 @EmmaGrede  #aspirewithemmagrede | `lETOmt9STA4` | `aw-speed-2026-12-04/api/v_clips1.json` (2026-12-04) |
| 3,887 | 2026-12-03 | Spike Clips | IShowSpeed Hit 1 MILLION Subs In ONE WEEK At 16 🤯 | `7lmZ76y4F74` | `aw-speed-2026-12-04/api/v_clips1.json` (2026-12-04) |
| 2,340 | 2026-12-03 | Unlock Cast | Why IShowSpeed Connects With Fans Around the World 🌍@EmmaGrede#aspirewithemmagre | `nrVAFptCf8c` | `aw-speed-2026-12-04/api/v_clips1.json` (2026-12-04) |

**A.4.3 Raw top 5 across both saved queries**

| views | published | channel | title | id | views read in file (date) |
|---|---|---|---|---|---|
| 793,236 | 2026-12-03 | Emma Grede | What's Next for the World's Biggest Streamer? (IShowSpeed on Building a Media Em | `_Or7gHGYb9Q` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 92,790 | 2026-12-04 | The Modern Take | Why iShowSpeed Can't Enjoy a Normal Day Out @EmmaGrede #ishowspeed | `DANTvdVdSgI` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 32,829 | 2026-12-03 | Averagen't Clip | IShowSpeed and the Teenage Life He Never Got to Experience @EmmaGrede | `Kzx2l1EjHSs` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 31,667 | 2026-12-03 | Ouroboros | IShowSpeed's secret to going viral 🤯@EmmaGrede Watch the full podcast on YT | `JgNtK4XiEp4` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |
| 27,417 | 2026-12-04 | Mindstance | IShowSpeed gets brutally honest about being lonely #shorts @EmmaGrede | `t6LeDcCKWW4` | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |

**A.4.4 On-topic top 5 (all five are about the episode)**

| views | published | channel | title | id | returned by saved search (day) | views read in file (date) | note |
|---|---|---|---|---|---|---|---|
| 793,236 | 2026-12-03 | Emma Grede | What's Next for the World's Biggest Streamer? (IShowSpeed on Building a Media Em | `_Or7gHGYb9Q` | `ishowspeed emma grede` and `ishowspeed aspire podcast` (both 2026-12-04) | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) | the full episode, Emma Grede's own channel |
| 92,790 | 2026-12-04 | The Modern Take | Why iShowSpeed Can't Enjoy a Normal Day Out @EmmaGrede #ishowspeed | `DANTvdVdSgI` | `ishowspeed emma grede` (2026-12-04) | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) | 6,867 on 2026-12-04 15:04 (`aw-speed-2026-12-04/api/v_clips2.json`), 92,790 on 2026-12-05 18:39: never merged |
| 32,829 | 2026-12-03 | Averagen't Clip | IShowSpeed and the Teenage Life He Never Got to Experience @EmmaGrede | `Kzx2l1EjHSs` | `ishowspeed aspire podcast` and `ishowspeed emma grede` (both 2026-12-04) | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |  |
| 31,667 | 2026-12-03 | Ouroboros | IShowSpeed's secret to going viral 🤯@EmmaGrede Watch the full podcast on YT | `JgNtK4XiEp4` | `ishowspeed emma grede` (2026-12-04) | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) |  |
| 27,417 | 2026-12-04 | Mindstance | IShowSpeed gets brutally honest about being lonely #shorts @EmmaGrede | `t6LeDcCKWW4` | `ishowspeed emma grede` (2026-12-04) | `aw-theory-book-2026-12-05/redo/api/refresh_1845.json` (2026-12-05) | 5,505 on 2026-12-04 15:04 |

**A.4.5 Phrasings for T4.** Strict: 2 (`emma grede`, `aspire podcast`); the rule's 3 is **not met**. Both ran on 4 Dec, one day after the 3 Dec upload; the clip counts they carried are day-1 counts, and the 5 Dec refresh in `redo/api/refresh_1845.json` is the newest.


## A.5 Phrasing count, side by side

| topic | strict (different words) | loose (all saved near the topic) | reaches 3? | gap to fill (not run, 100 units each) |
|---|---|---|---|---|
| T1 MJ shopping / closed mall | 2 | 3 | no | `michael jackson closed mall`, `michael jackson first shopping experience`, `michael jackson grocery store dream` |
| T2 Speed lonely / fame cost | 3 (lonely only) | 7 | yes for "lonely"; no for can't go out / normal life / "I'm a human" | `ishowspeed cant go to the mall`, `ishowspeed fame cost normal life`, `ishowspeed im a human lonely everybody else` |
| T3 Speed + MJ | 2 | 2 | no | `michael jackson of streaming`, `speed new michael jackson` |
| T4 Aspire / Emma Grede | 2 | 2 | no | `ishowspeed aspire with emma grede clip`, `emma grede ishowspeed lonely` |

The "gap" column is a suggestion for the rule, not something that exists in the files.


---

# PART B. Saved Instagram proof

Source files read (file dates from the file system): `research/aw-theory-book-2026-12-05/notes/IG-LOG.md` (5 Dec 17:32), `research/aw-theory-book-2026-12-05/redo/IG-SPEED-MJ.md` (5 Dec 18:55, was still being written when I started; read again at ~18:55), `research/aw-speed-2026-12-04/IG-LOG.md` (4 Dec; its own line 2 says the clock times in it are estimates, the order is right), `research/aw30-mjspeed/IG.md` (30 Nov), `research/aw-speed-2026-11-17/pass3/FRAMEWORK-MAP.md` (17 Nov), `research/aw-mj-viral-2026-12-02/work2/IG-VIRAL.md` (3 Dec; its heading says 2026-12-03). Checked and holding nothing on these four topics: `redo/IG-GAPS.md` (Diana and paparazzi only), `redo/BANK-mj.md` and `BANK-speed.md` (they only re-copy the rows below), `aw-mj-viral-2026-12-02/work/IG.md`, `aw-mj-viral-2026-12-02/work2/IG-TOUR.md`, `aw-mj-2026-11-17/ig-proof.md`, `aw-mj-2026-12-04/work/IG.md` and `IG-BEATS.md` (hospitals), `aw30-mjspeed/IG-dad.md`, `aw-speed-pick-2026-11-13/ig/`. Stats order on the post pages is likes / comments / reposts / shares unless a cell says otherwise; "views" come from a Reels-tab tile, and most reels have none.

## B.0 Counts

| topic | searches that loaded tiles | searches that said "No results" | other loads (tags, reels tabs) | reels / posts with numbers | of those, over 100K likes or 1M views |
|---|---|---|---|---|---|
| T1 MJ shopping / supermarket / closed mall | 4 (`notes/IG-LOG.md:13, 24, 26` = supermarket 24 tiles, shopping 24 tiles, mall 12 tiles; `IG-SPEED-MJ.md:20` "michael jackson shopping") | 2 near phrasings (`michael jackson prison fame`, `michael jackson normal life`, `IG-SPEED-MJ.md:20`) | 0 | 7 distinct (5 with 3 or more numbers) | 1 over 100K likes (`CwWgV-yoixS` 141.2K); 1 with 1M+ views (`DakEl-btN1H` 1.3m) |
| T2 Speed lonely / fame cost / normal life | 5 (`IG-SPEED-MJ.md:20`: `speed lonely`, `speed hotel room` ("all older, none opened"), `speed darren` (not marked "No results"); `aw-speed-2026-12-04/IG-LOG.md:14, 19`: tags `#aspirewithemmagrede`, `#ishowspeed`) | 0 on these phrases (12-04 `speed bought his mom a house` and `ishowspeed mom` said "No results", `IG-LOG.md:15-16`, near the topic only) | 2 reels tabs: @speednation10 (`IG-LOG.md:18`), @caramelmagazineusa (`IG-LOG.md:21`); the 17 Nov searches in `FRAMEWORK-MAP.md` are not itemised (only the reels are) | 12 distinct | 6 (best on the lonely line `DdzHMk0H1ob` 380.1K likes; see the 17 Nov correction `FRAMEWORK-MAP.md:65-75`) |
| T3 Speed + MJ | 1 (`IG-SPEED-MJ.md:20`: `speed michael jackson`) | 3 (`aw30-mjspeed/IG.md:22-23`: `ishowspeed michael jackson`, `speed next michael jackson`; `IG-SPEED-MJ.md:20` `ishowspeed michael jackson`) | 0 | 2 on topic (+1 off topic) | 0 |
| T4 Aspire / Emma Grede | 0 keyword; 2 tag loads (`IG-LOG.md:14, 19`) | 4 keyword (`ishowspeed emma grede` 12-04 `IG-LOG.md:7` and 12-05 `IG-SPEED-MJ.md:20`; `ishowspeed podcast` `IG-LOG.md:13`; `ishowspeed aspire` `IG-SPEED-MJ.md:20`) | 4 reels-tab loads (2 Aspire pages `IG-LOG.md:8, 10`; 2 fan pages `:18, :21`) | 9 opened (`IG-LOG.md:9, 11, 12, 17, 20` and `IG-SPEED-MJ.md:8-12`) | 2 (`DgfS2_eOT5f` 592K likes and 7.1M views; `DggoVCkNdjG` 164.4K likes). `Dgfg-SiSLAK` has 227k views and 10.7K likes |

Rows below may repeat across topics (one reel can carry two topics).

## B.1 T1: Michael Jackson shopping / supermarket / closed mall

| shortcode | account | post date | numbers (units) | views | what the caption says | file:line |
|---|---|---|---|---|---|---|
| `CwWgV-yoixS` | insidehistory | 2023-08-25 | 141.2K likes / 1.3K comments / 13 reposts / 383 shares | not read | "In 2003, Michael Jackson's friend once shut down a whole shopping mall" (friend closed mall in Florida) | `notes/IG-LOG.md:37` (read 2026-12-05) |
| `DakEl-btN1H` | lover_of_aestheticss (5,757 followers) | 2026-07-09 | 78.2K likes / 478 comments / 976 reposts / 18.3K shares | 1.3m (Reels tab tile) | Russian caption: MJ shops in a whole supermarket closed for him, Florida 2003; cousins dressed as employees; on-screen "My good friend, owner of this shopping center, 2003" | `aw-mj-viral-2026-12-02/work2/IG-VIRAL.md:32` (read 2026-12-03); `notes/IG-LOG.md:58` (same likes etc., views "not read (coordinator saw 1.3m on 2 Dec)") |
| `DYdmNAJo_8-` | hiphop_firstnewsmusic | 2026-05-18 | 40.6K likes / 819 comments / 1.2K reposts / 17.1K shares | not read | "In 2003, Michael Jackson told a friend his biggest dream" (grocery shopping like a normal person) | `notes/IG-LOG.md:40` |
| `DYZWiAJtOce` | fboy | 2026-05-16 | 66.4K likes / 2.2K comments / 2.1K reposts / 25.4K shares | not read | "Too rich", MJ buying things without asking price | `notes/IG-LOG.md:61` |
| `Df4WcNzov_O` | factsorshocked | 2026-11-18 | 2.1K likes / 21 comments / 28 reposts | not read | "Michael Jackson once arranged an unusual experience" (grocery shopping in a closed supermarket) | `notes/IG-LOG.md:38` |
| `DeHopVzsMXF` | ight | 2026-10-05 | 206 / 1.8K (two numbers shown, order not stated) | not read | "I love him", candid clip, Regis Galerie at the Venetian, Las Vegas | `notes/IG-LOG.md:60` |
| `DgM5BmSoO90` | princessshaddy | 2026-11-26 | 2 (only) | not read | "He could fill stadiums around the world. What he couldn't do was buy cereal" (text post) | `notes/IG-LOG.md:39` |

Searches: `notes/IG-LOG.md:13` #5 `michael jackson supermarket` (24 tiles, "mixed, several shopping-closed stories"), `:24` #16 `michael jackson shopping` (24 tiles), `:26` #18 `michael jackson mall` (12 tiles, "mixed"); `redo/IG-SPEED-MJ.md:20` `michael jackson shopping` (tiles; no shopping reel row was added there). Per-beat read in `notes/IG-LOG.md:71`: "1 over 100K" and "Views: not read for any reel" (line 77). YouTube twin of `DakEl-btN1H`: the line sits in the AW Short of 2026-08-15 `Michael Jackson's Daughter Had NO Idea How Famous He Was` (TSV:75, 566,356 views; `aw-mj-viral-2026-12-02/work/winners-table.md:38`).

## B.2 T2: IShowSpeed lonely / fame cost / can't go out / normal life / "I'm a human"

| shortcode | account | post date | numbers (units) | views | what it says | file:line |
|---|---|---|---|---|---|---|
| `DggoVCkNdjG` | caramelmagazineusa | 2026-12-04 02:28 UTC | 4 Dec reading: 47.3K likes / 837 comments / 1.3K reposts / 2.5K shares "in ~8 h"; 5 Dec reading: 164.4K likes / 2.4K comments / 4.5K reposts / 7.1K shares (never pair the two) | 754k "in ~9 h" (Reels tab, 2026-12-04) | "realities of fame ... going to the mall alone ... dinner with his family" (the Aspire fame-cost line) | `aw-speed-2026-12-04/IG-LOG.md:20` (4 Dec comments: "He the MJ of Streaming" 60 likes; "Low key flex keep going speed" 6 likes) and `:21`; `redo/IG-SPEED-MJ.md:7` (5 Dec) |
| `DdzHMk0H1ob` | pubity | 2026-09-27 | 380.1K likes / 3.2K comments / 6K (third number unlabelled, "raw, 3 numbers"), read 2026-12-05; earlier reading 381.2K likes / 3,197 comments (17 Nov, `FRAMEWORK-MAP.md:29`) | not read | "wakes up feeling alone despite having everything", Speed vs Darren | `redo/IG-SPEED-MJ.md:13`; `FRAMEWORK-MAP.md:29` |
| `DcBjlLpT6BO` | unpluggedmelodies03 | 2026-08-14 | 226.2K likes / 656 comments / 10.2K reposts / 13.2K shares (5 Dec); 227.3K likes / 13.2K shares (17 Nov) | not read | Speed in a Paris car, Akon "Lonely" plays (song joke, not fame cost) | `redo/IG-SPEED-MJ.md:14`; `FRAMEWORK-MAP.md:26` |
| `DH-7YwrN9ZY` | completingdailydose | Apr 2025 | 286K likes / 2,676 shares (read pass 1, 17 Nov file) | not read | "Ishowspeed feels lonely" (Akon "Lonely" meme; the same moment as the row above, `FRAMEWORK-MAP.md:68`) | `FRAMEWORK-MAP.md:25` |
| `DS_2fUKjYMX` | unpaid_bro | 2026-01-02 | 482.2K likes / 216.3K shares | not read | "Same person btw": young hyper Speed vs calm grown-up (growth, not loneliness, `FRAMEWORK-MAP.md:66-67`) | `FRAMEWORK-MAP.md:24` |
| `DCIJe7yoLO3` | x0dryy | Nov 2024 | 750K likes | not read | "Never Give Up", a mood edit (`FRAMEWORK-MAP.md:69`) | `FRAMEWORK-MAP.md:27` |
| `DdxhXQ8iGCv` | coolrap.tv | 2026-09-27 | 24.2K (unit not stated in the file) | not read | loneliness X posts as text | `FRAMEWORK-MAP.md:28` |
| `DggZdm9xH28` | kid.kevv4 | 2026-12-04 00:19 | 7 likes / 3 comments (raw) | not read | "so famous you can't even take a walk without creating a crowd" | `redo/IG-SPEED-MJ.md:16` |
| `DgjYOXuhvj5` | 322rascal | 2026-12-05 04:05 | 12 / 1 (raw) | not read | "losing the freedom to enjoy the simplest things in life" | `redo/IG-SPEED-MJ.md:11` |
| `DgjkXhgB-lX` | clipsneirol.art | 2026-12-05 05:51 | 4 / 1 | not read | "It's only natural for me to feel lonely sometimes." | `redo/IG-SPEED-MJ.md:9` |
| `DggXd9NBys6` | elzop_007 (AI-generated profile) | 2026-12-04 00:00 | 34 likes, 0 comments | not read | "Millions of fans, but does that mean you can never feel lonely?" | `aw-speed-2026-12-04/IG-LOG.md:17` |
| `DghMPdCN9Wr` | ameliaemma.n04 | 2026-12-04 07:41 | 620 likes / 10 comments / 10 reposts / 41 shares | not read | Emma Grede asks how he separates Speed from Darren | `redo/IG-SPEED-MJ.md:12` |

Also read, not on a target line: `DgizqRFNGTs` 15xkenny, 2026-12-04, 2 / 15 (raw), school days (`redo/IG-SPEED-MJ.md:10`). `redo/IG-SPEED-MJ.md:21`: "No MJ 'can't go to the store / prison' reel found." The 17 Nov `FRAMEWORK-MAP.md:75` says "F1a is NOT proven at his bar yet" (about 3 to 4 distinct loneliness beats).

## B.3 T3: IShowSpeed together with Michael Jackson

| shortcode | account | post date | numbers (units) | views | what it says | file:line |
|---|---|---|---|---|---|---|
| `DgLnRPZhyFo` | killuaxpilgrim | 2026-11-26 | 308 likes / 34 comments / 12 reposts / 96 shares | not read | no caption; comments compare Speed to MJ ("He even looks and acts like MJ") | `redo/IG-SPEED-MJ.md:17` |
| `DggZdm9xH28` | kid.kevv4 | 2026-12-04 00:19 | 7 likes / 3 comments (raw) | not read | the famous-walk clip; a comment says "Loved MJ!" (found by `speed michael jackson`) | `redo/IG-SPEED-MJ.md:16` |
| (comment, not a reel) | under `DggoVCkNdjG` | 2026-12-04 | "He the MJ of Streaming" 60 likes | n/a | | `aw-speed-2026-12-04/IG-LOG.md:20` |
| `DgQoD9FTPI_` (off topic) | plug.fitneser | 2026-11-27 | 53.4K likes / 135 comments / 1.8K reposts / 697 shares | not read | "Rakai realizes he doesn't have Michael Jackson money" (a money joke, not Speed + MJ) | `redo/IG-SPEED-MJ.md:15` |

Searches: `aw30-mjspeed/IG.md:22-23` (30 Nov): `ishowspeed michael jackson` "No results", `speed next michael jackson` "No results"; `IG.md:5` "A (Speed x MJ) EMPTY ... IG refuses most MJ + extra-words phrasings"; `IG.md:24` `speed driver michael jackson`, `speed michael jackson crowd` "not run". `redo/IG-SPEED-MJ.md:20` (5 Dec): `ishowspeed michael jackson` "No results", `speed michael jackson` loaded tiles. No Speed + MJ reel with real numbers exists in the saved logs.

## B.4 T4: IShowSpeed on the Aspire podcast / Emma Grede

| shortcode | account | post date | numbers (units) | views | what it says | file:line |
|---|---|---|---|---|---|---|
| `DgfS2_eOT5f` | emmagrede + aspirewithemmagrede (collab) | 2026-12-03 14:00 UTC | 4 Dec reading: 592K likes / 2.9K comments / 14.4K reposts / 43.3K shares; 5 Dec reading: 732.2K likes / 3.5K comments / 18.3K reposts / 54.6K shares | 7.1M (Reels-tab tile, 2026-12-04) | the episode promo, "Watch full film 59:46" | `aw-speed-2026-12-04/IG-LOG.md:9` (also `:8`); `redo/IG-SPEED-MJ.md:8` |
| `Dgfg-SiSLAK` | aspirewithemmagrede | 2026-12-03 16:04 UTC | 10.7K likes / 158 comments / 214 reposts / 930 shares | 227k | FIFA and Fox clip | `aw-speed-2026-12-04/IG-LOG.md:11` |
| `DgfuF8bSOJW` | aspirewithemmagrede | 2026-12-03 18:00 UTC | 1.7K likes / 47 comments / 66 reposts / 170 shares | 37.1k | "focus on what you're already great at" | `aw-speed-2026-12-04/IG-LOG.md:12` |
| `DggoVCkNdjG` | caramelmagazineusa | 2026-12-04 | see B.2 | 754k | the mall and dinner lines | `aw-speed-2026-12-04/IG-LOG.md:20-21`; `redo/IG-SPEED-MJ.md:7` |
| `DghMPdCN9Wr`, `DgjkXhgB-lX`, `DgjYOXuhvj5`, `DgizqRFNGTs`, `DggXd9NBys6` | small accounts | 2026-12-04 to 12-05 | see B.2 (all under 1K likes) | not read | clip-farm posts | see B.2 |

Aspire reels-tab tiles (views, 2026-12-04): @aspirewithemmagrede `DgfuF8bSOJW` 37.1k, `Dgfg-SiSLAK` 227k, `DgdkR87y5FQ` 119k, `DgdYLqpSpyi` 155k, `Dgc8MpsycMu` 68.3k, pinned `DLSavzwRV-M` 1.4m, `DLS2FHpSUOd` 2.5m, `DMI7kOwStMc` 1.3m (`IG-LOG.md:10`); @emmagrede `DgfS2_eOT5f` 7.1m, `DgaJPN9uTKe` 1.3m, `DgdAtB2Km8p` 246k (`IG-LOG.md:8`). `aw-speed-2026-12-04/SEQUENCES.md:159` (4 Dec): "Instagram first ... NOT FOUND ... Keyword search returns nothing for Speed today." `redo/IG-SPEED-MJ.md:20`: "Search index lags: almost nothing found for the new Aspire clips except tiny ones."


---

# PART D. AW Shorts whose title holds Speed, IShowSpeed, shop, store, mall, supermarket, normal, prison, fame, famous, lonely or alone

Source: `research/aw-theory-book-2026-12-05/tables/aw.tsv` (header line 1: Abundance Wisdom, subs 543000, "pulled 2026-12-05 15:53 (machine clock)"). Case-insensitive match on the title column. Views are the counts in that pull, the file's own date. The TSV holds 298 rows; 9 match. No title has shop, store, mall, supermarket, normal, lonely or alone. (`famous` and `prison` matches: row 70 and row 184 are about other people, kept because they match your words.)

| TSV line | published (UTC date) | seconds | views | title |
|---|---|---|---|---|
| 3 | 2026-12-05 | 33 | 3,253 | Why Speed Left His Mom's House 💔 |
| 18 | 2026-11-14 | 39 | 73,389 | Why IShowSpeed’s Mom KICKED Him Out 💔 |
| 70 | 2026-08-22 | 30 | 19,696 | This Woman Deserves LIFE IN PRISON 🤬🩸 |
| 75 | 2026-08-15 | 32 | 566,356 | Michael Jackson’s Daughter Had NO Idea How Famous He Was 😳💀 |
| 90 | 2026-07-22 | 28 | 44,110 | IShowSpeed’s Emotional World Cup Journey 🥹🐐 |
| 95 | 2026-07-16 | 33 | 75,190 | Tragic Prison of Michael Jackson 💔😢 |
| 103 | 2026-07-08 | 26 | 368,160 | Speed’s PAINFUL Words After Ronaldo’s Loss 💔😭 |
| 184 | 2025-08-27 | 52 | 144,076 | Rampage Jackson's Son THROWN Into PRISON!! 😱 |
| 207 | 2024-12-29 | 41 | 950,126 | IShowSpeed On Becoming The Youngest Self Made Millionaire 🔥 |

Which word matched: Speed / IShowSpeed in lines 3, 18, 90, 103 and 207; Prison in lines 70, 95 and 184; Famous in line 75. Line 95 "Tragic Prison of Michael Jackson" (75,190 views, 2026-07-16, 33 s) sits closest to the fame-as-a-prison idea; `redo/CANDIDATES.md:18` already notes that the prison lane lost on AW three times (74K, 81K, 89K).
