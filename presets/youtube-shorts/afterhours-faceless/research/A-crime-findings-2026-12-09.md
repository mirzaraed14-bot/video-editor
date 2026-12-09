# A: "GTA 6 cut crime" — findings, 9 Dec 2026 (~19:30 PKT)

## Premise check (the STOP that comes first)
The story everyone ran is "GTA 6 cut crime in Greensboro". The department's own sources say something narrower:

| What | Source (opened myself) | Says |
|---|---|---|
| GPD post, 1 Dec 2026 7:27 PM, 655.7K views | https://x.com/GSO_Police/status/2127771639928566214 | "In a few key metrics, our **calls for service** dropped after GTA 6 was released last week...which is good." "For the record, we cannot confirm if GTA 6 WAS the cause, but it's awfully suspicious." |
| The chart in that post | `evidence/gpd_x_calls_chart_2026-12-01.png` | Title "CALLS FOR SERVICE (GTA 6)". Bars have no printed values; read off the gridlines: auto theft ~52 → ~35 (−33 %), robbery ~6 → ~3 (−50 %), vehicle burglary ~17 → ~16 (−6 %), vandalism ~8 → ~6 (−25 %), fights ~8 → ~4 (−50 %). Note on chart: "data is from a week before to a week after release". |
| GPD Weekly Profile Report, citywide, week ending **29 Nov 2026** | https://www.greensboro-nc.gov/departments/police/crime-data/weekly-crime-data → "Last Week's Report" (PUBLIC_WPR.pdf, showpublisheddocument/43815). Saved: `evidence/gpd_wpr_week_ending_2026-11-29_property.png`, `_page1.jpg` | 240 Motor Vehicle Theft: **Week 36, Prior Week 24, +50 %**; 28 days 146 vs 82 (+78 %). 120 Robbery: **Week 3, Prior Week 2, +50 %**. Property total 168 vs 211 (−20 %). Disclaimer on the report: NIBRS Group A offenses, "does not represent all criminal activity or calls for service". |
| Secondary (amber, not needed once primary is read) | Yahoo / Backfire News, Kyle Matthews, 5 Dec 2026: https://www.yahoo.com/news/articles/greensboro-police-called-50-drop-203000164.html | Same reading; adds that the windows don't match (report week incl. Thanksgiving; prior week incl. launch day 19 Nov). |

**Verdict:** "GTA 6 cut crime in half" is broken. The 50 % robbery drop is ~6 calls → ~3 calls, and the same department's crime report for the week ending 29 Nov logged MORE stolen cars (24 → 36) and more robberies (2 → 3). The honest claim is the reverse: the viral 50 % was a handful of phone calls. Neither set of numbers proves anything about the game (the report windows also differ), so the Short must not say "GTA 6 made car theft go UP" either.

## On-camera sources (all HD per the videos API, `api/v03_crime.json`)
| id | Channel | Dur | Views 9 Dec | Usable lines (YouTube transcript panel, start times) |
|---|---|---|---|---|
| VOCdULE75lQ | NBC News (Nightly, 2 Dec) | 2:58 | 16,591 | 0:13 "…references to the game are surfacing in real life crimes." · 2:05 Tom Llamas: "…elsewhere in North Carolina, there's actually a police department that says the crime rates have dropped since the game came out." · 2:17 Priscilla Thompson: "…Greensboro… drop in calls for service for things like auto theft, robberies, fights, and more… some of those categories dropping by as much as 50%." · 2:31 "…they can't make the connection between the game's release and the drop." |
| OCWRvocG1II | Fox News Clips ("Gutfeld!", 5 Dec) | 4:20 | 42,725 | 0:14 Greg: "Greensboro North Carolina police department say crime's down significantly since the release of Grand Theft Auto Six, robbery's down 50%, fights down 50%, auto thefts down 33, vandalism 25." · 0:58 Greg: "We've been told violent games would increase violence." · 2:32 Kennedy: "…this is anecdotal evidence, this is the only PD that has seen a correlation…" · 2:59 Todd: "This has nothing to do with the game itself." · 3:04 "…the amount of time these people are inside playing the game, they're not outside committing crimes." · 3:55 Greg: "during the Super Bowl all the streets are empty." Lots of crude material around these: never used. |
| 0uT__EXuvU4 | WCNC Charlotte (2 Dec) | 0:28 | 554 | 0:11 "Take a look at this graph they posted on X." · 0:13 "You can see crimes common in the game like auto theft, robbery, and vandalism have all gone down." · 0:19 "In the tongue in cheek post, they say, for the record, we cannot confirm if GTA 6 was the cause, but it's awfully suspicious." (0:03 anchor misspeaks "gone up": never used.) |
| Mj5FoF467OQ | FOX 11 LA (21 Nov) | 4:58 | 37,728 | 0:57 "The San Juan, Texas Police Department is just one agency warning GTA fans to keep it in the game." (rolling auto-captions, timing rough) |
| QdBZY2fkU-0 / VQRLujxTm3c | Rockstar Games, GTA VI Trailer 1 / 2 | | 314.6M / 196.3M | first-party gameplay cutaways |

NBC 0:22-0:59 covers the D.C. carjacking and a Charlotte shooting (two killed): **never used** (real victims under a joke Short).

## Demand evidence (500K+)
- CarterPCs "GTA 6 is reducing IRL crime??" DLRL8VgVS78, 3,050,186, 28 s, 7 Dec (face-led take, believes the claim).
- Ben Esherick "GTA 6 MAKES THE WORLD SAFER??" ye686pm70oo, 855,616, 28 s, 3 Dec.
- 速報 UToioBZYbPw 642,319 (JP reaction compilation, 3 Dec). GPD's post itself 655.7K views.
- Debunk angle on YouTube so far: YDrqDeQRsmw "Did GTA 6 Really Cut Real Crime by 50%? #shorts" ~1K at 20 h. Thin = open lane, unproven demand.

## Pulls queued (pace.sh, HLS, background, `projects/ahf-gta6-crime-calls/src/yt/pull.sh`)
wcnc_full 0:00-0:28 · nbc_b 2:00-2:58 · gutfeld_a 0:10-1:05 · gutfeld_b 2:30-4:03 · nbc_a 0:04-0:26
- 2026-12-09 19:46 PKT: re-checked the city page; "Last Week's Report" still = showpublisheddocument/43815/639316289765130000 = week ending 29 Nov (no 6 Dec report yet).
- 2026-12-09 19:47 PKT: WCNC pull audio = ORIGINAL English (yt-dlp log xtags acont=original:lang=en-US), not the auto-dub.

## Chart bars measured (9 Dec, after the cold read)
`evidence/gpd_x_calls_chart_2026-12-01.png` (571×425): axis 0 at y327, 60 at y≈119 → 3.47 px per call. Bar heights (px → calls):
auto theft 180 → 51.9, 120 → 34.6 (printed −33 %: 52 → 35 ✓) · robbery 19 → 5.5, 9 → 2.6 · vehicle burglary 58 → 16.7, 54 → 15.6
(17 → 16, −6 % ✓) · vandalism 26 → 7.5, 19 → 5.5 (8 → 6, −25 % ✓) · fights 26 → 7.5, 12 → 3.5. Whole-number pairs matching the
printed −50 %: robbery **6 → 3** only (5 → 3 = −40 %, 5 → 2 = −60 %, 6 → 2 = −67 %); fights **8 → 4** only.
Crime report (same file set), row 120 Robbery: Week 3, Prior Week 2 (+50 %); 28 days 21 vs 37 (−43 %).
Fox's aired graphic (gutfeld_a frames, source 0:20-0:32) is titled "GREENSBORO, NC CRIME STATS SINCE GTA 6 RELEASE", source line
"GREENSBORO, NC POLICE DEPT. DATA FROM WK BEFORE TO WK AFTER GTA 6 RELEASE": the police's calls-for-service numbers relabelled.
