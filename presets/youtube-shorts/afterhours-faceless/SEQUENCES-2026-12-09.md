# Afterhours faceless pilot — two text sequences (A story, B news), 9 Dec 2026 (rev 3.5: word-for-word script added; rev 3.4: word-timed in/outs, B beat 2 replaced after the 1080p check)

**NOT max effort yet:** (1) WhisperX word timings are IN (21:25): the "Word-timed in/outs" tables under A-1 and B-1 replace the
≈ panel times (several were 2-5 s off); A's hook sentence starts before the pulled section, so its first word is still unmeasured;
(2) **B-1 beat 2 REPLACED (21:50, rev 3.4):** the old span (0:07-0:12) shows the MOST ANTICIPATED ballot at 0/30 votes, so it is
dropped. The new beat 2 is ImDontai on the fan ballot's **GAME OF THE YEAR** page (GTA VI on it, face cam on, "VOTES CAST 23/30",
1080p, checked frame by frame) saying "Grand Theft Auto is my game of the year" (37:16.03-37:20.95, WhisperX). He does not click
a VOTE button on screen by 37:30, so nothing claims he cast the vote;
mouth, and the A hook card states the correction: both are his calls (§ His calls); (4) the Fable advisor reviewed rev 2; rev 3
and 3.1 apply its fixes and the second cold read's, and were not re-reviewed by it.
**Done:** every source opened in Chrome (muted) and its numbers read from the YouTube Data API (`research/api/`); the police chart
measured to the pixel; the police crime report read row by row; A's pulled clips checked frame by frame (who is on camera, when);
TGA's FAQ, nominee list and Wikipedia's Game of the Year and VGX tables read; ImDontai's transcript re-read and his pulled
clips checked at 1080p (see (2): the 0:08 frame is the Most Anticipated ballot); Instagram sampled (§ Instagram); a fresh Sonnet cold read
(13 defects: 11 fixed, 2 left as his calls) and a second one on rev 3 (7 defects, all fixed here); 2 hooks and 2 orders per
sequence; the Fable advisor before the pick and on rev 2.

Nothing is built. The build is a NEW Sonnet session on Affan's go.
**Time basis:** every in/out below is SOURCE time (the YouTube timestamp). Pulled clips start at their section offset:
file time = source time − offset (Fox `gutfeld_a` 0:10, `gutfeld_b` 2:30; NBC `nbc_b` 2:00; WCNC 0:00; Keighley 8:08;
TGA 2018 4:10; ImDontai `dontai_goty2` 36:20). Captions are the speakers' own words, censored per memory if needed.

---

## § A — STORY: robbery's 50 % was 3 calls

**Premise note, said first:** the claim everyone ran ("GTA 6 cut crime in half") does not hold as worded. The police chart counts
**calls for service**, and its "−50 %" robbery bar is **6 calls → 3** (fights 8 → 4). Fox's on-air graphic relabelled the same five
numbers "CRIME STATS". This Short is the correction. It never says the game raised or lowered crime.

- **Title (pick one):** T1 **"Robbery's 50% Was 3 Calls"** (25 chars, 5 words) · T2 "Fox's Crime Stats Were Calls" (28 chars, 5 words)
- **Premise (one line):** Fox News aired "crime in one city has been cut in half" after GTA 6's release; the police chart behind it
  counted calls, robbery's 50 % was 6 calls → 3, and in the same police's crime report one extra robbery moved a weekly count
  2 → 3 (+50 %) while its 28-day count fell 37 → 21.
- **Format:** A (AW story), 9:16, stacked split (source top, receipt or GTA VI gameplay bottom), captions whole-run on the split's
  white line, hook card under the captions from frame 1.

### Sources (all HD per the YouTube Data API: `research/api/v03_crime.json`, `v04_trailers.json`)
| Tag | Link | Speaker (on-screen label) | On camera? (checked in the pulled clip) | Pulled |
|---|---|---|---|---|
| FOX | https://www.youtube.com/watch?v=OCWRvocG1II | Greg Gutfeld, host · Kennedy, panelist ("Gutfeld! · Fox News") | Gutfeld 0:10-0:32: in a box beside Fox's full-screen graphic (New York Post headline, then "GREENSBORO, NC CRIME STATS"). Kennedy 2:30-2:47: solo, on camera | `projects/ahf-gta6-crime-calls/src/yt/gutfeld_a.mp4` (0:10-1:05), `gutfeld_b.mp4` (2:30-4:03); **720p** HLS |
| NBC | https://www.youtube.com/watch?v=VOCdULE75lQ | Tom Llamas, anchor · Priscilla Thompson, correspondent ("NBC News · Top Story") | Llamas + Thompson double box to ≈2:11; Thompson solo ≈2:12-2:37; end card from ≈2:38. NBC's chyron reads "VIOLENT SUSPECTS ALLEGEDLY REFERENCE GRAND THEFT AUTO 6": **crop above it** | `nbc_b.mp4` (2:00-2:58, 1080p) |
| WCNC | https://www.youtube.com/watch?v=0uT__EXuvU4 | WCNC Charlotte anchor ("WCNC Charlotte") | anchor on camera 0:00-0:09; from ≈0:10 a full-frame shot of the police X post (chart + text) with her voice | `wcnc_full.mp4` (0:00-0:28, 1080p; audio = original English per the pull log, not the auto-dub) |
| T1 | https://www.youtube.com/watch?v=QdBZY2fkU-0 | — (Rockstar Games, GTA VI Trailer 1, 1080p) | 1:03 Lucia with cash · 1:06 dirt bikes · 1:07.6 Weazel News "DIRT-BIKE DIRT-BAGS" · 1:09 masked store robbery · 1:10-1:13 getaway car (seen in Chrome, muted) | the build pulls 1:03.0-1:12.5 |

### Order A-1 (recommended): claim → spread → turn → doubt → small numbers → the police's own words
| # | Source | In → Out | Spoken (caption) | Picture | ≈s |
|---|---|---|---|---|---|
| 1 HOOK | FOX | 0:14.0 → ≈0:23.5 | "Greensboro North Carolina police department say crime's down significantly since the release of Grand Theft Auto Six, robbery's down 50%, fights down 50%" (ends at the list comma) | Top: the Fox frame as aired, fitted 16:9, blurred letterbox (the "cut in half" headline, then Fox's "CRIME STATS" list). Bottom: T1 1:03.0 → 1:12.5. Hook card under the captions: **ROBBERY'S 50% = 3 CALLS** ("3 CALLS" coloured) | 9.5 |
| 2 | WCNC | 0:11.0 → ≈0:18.8 | "Take a look at this graph they posted on X. You can see crimes common in the game like auto theft, robbery, and vandalism have all gone down." | Full-frame cutaway: WCNC's shot of the police post, cropped to the chart (1080p source) | 7.8 |
| 3 TURN | NBC | ≈2:17.5 → ≈2:31.0 | "The Greensboro, North Carolina police department says that they have actually seen a drop in calls for service for things like auto theft, robberies, fights, and more since this game was released, some of those categories dropping by as much as 50%." (one continuous sentence) | Top: Thompson on camera. Bottom: at "calls for service", R2 **FOX: "CRIME STATS" · POLICE: "CALLS FOR SERVICE"**; at "as much as 50%", R1, the police chart rebuilt, zooming to **ROBBERY 6 → 3 · FIGHTS 8 → 4** | 13.5 |
| 4 | FOX | ≈ inside 2:32-2:42: her whole clause containing "this is anecdotal evidence" | "…this is anecdotal evidence…" (whole clause, start and end at her pauses) | Top: Kennedy on camera. Bottom: R1 holds on robbery 6 → 3. **Kept only if WhisperX finds that clause whole at her pauses AND it stops before "this is the only PD that has seen a correlation"** (an unverified claim we won't caption); otherwise A-1 runs without it (≈45.3 s, 3 voices) | ≈2.5 |
| 5 | NBC | ≈2:31.0 → ≈2:37.5 | "But of course, the police department says that they can't make the connection between the game's release and the drop." | Top: Thompson (out before the ≈2:38 end card). Bottom: R3 **SMALL NUMBERS: ONE ROBBERY = +50%**, two small lines under it: "same police, crime report: robbery 2 → 3 (week ending Nov 22 → Nov 29)" and "over 28 days: 37 → 21" | 6.5 |
| 6 END | WCNC | 0:19.0 → ≈0:27.0 | "In the tongue in cheek post, they say, for the record, we cannot confirm if GTA 6 was the cause, but it's awfully suspicious." | Top: the police post as WCNC aired it (no push: its small text goes soft). Bottom: the quote rebuilt as a card, **"WE CANNOT CONFIRM IF GTA 6 WAS THE CAUSE"** · "Greensboro Police · X · Dec 1". Loops into the hook's "robbery's down 50%" | 8.0 |

Runtime ≈ 47.8 s. **Source share (rule 1):** NBC 20.0 s (42 %), WCNC 15.8 s (33 %), Fox 12.0 s (25 %): none over 80 %.
Voices (rule 2): Gutfeld, the WCNC anchor, Thompson, Kennedy. Spoken open (Gutfeld) and spoken end (WCNC reading the police) (rule 6).
The "6 → 3" number is carried by the card and captions, not a voice: this is a stitched AW Short with no narrator by design.

### Word-timed in/outs for A (WhisperX medium.en on the pulled clips, 21:25 PKT, `projects/ahf-gta6-crime-calls/work/words_research.json`): these REPLACE the ≈ times above
Source time; word edges, before the build's 20/15 ms pads. Four of A-1's six "≈" times were 2-5 s off; the fixes are below.
| # | In → Out (source) | First word → last word | ≈s | Change vs the rows above |
|---|---|---|---|---|
| 1 HOOK | **before 0:10.09** → 0:18.16 | "…Police Department says crime's down significantly since the release of Grand Theft Auto 6. Robbery's down 50%, fights down 50%," | ≈ 8-11 | **The sentence starts BEFORE the pulled section** (`gutfeld_a` begins at 0:10, mid-sentence at "of Police Department"); 0:14.0 would start at "of Grand Theft Auto". The build pulls 0:00-0:32 and finds the first word and the shot. Fallback if the shot before 0:10 is not Gutfeld + the graphic: start at "Robbery's" **0:15.42 → 0:18.16** (2.7 s, a sentence start). |
| 2 | 0:11.17 → 0:18.80 | "Take a look at this graph…" → "…have all gone down" | 7.6 | none |
| 3 TURN | **2:13.27 → 2:27.50** | "The Greensboro, North Carolina Police Department says…" → "…as much as 50 percent." | 14.2 | in was ≈2:17.5 (mid-sentence), out ≈2:31.0 (would have run into beat 5) |
| 4 | **2:30.27 → 2:31.47** | "This is anecdotal evidence," | 1.2 | **Kept: the condition is met** (the clause is whole and ends before "and this is the only PD…" at 2:31.53). It starts 0.27 s into the pull, so the build checks from 2:28 that no word comes before "This". |
| 5 | **2:27.68 → 2:33.64** | "But of course, the police department says that they can't make the connection between the game's release and the dropping calls." | 6.0 | was ≈2:31.0 → ≈2:37.5 (would have caught "Tom. All right, Priscilla Thompson for us"). **Caption fixed:** "…and the dropping calls", not "…and the drop". Note 3 → 4 → 5 is not source order: 3 ends 2:27.50, 5 starts 2:27.68, Kennedy sits between. |
| 6 END | 0:19.30 → 0:26.99 | "In the tongue-in-cheek posts, they say, for the record, we cannot confirm if GTA six was the cause, but it's awfully suspicious." | 7.7 | none |

A-1 runtime with the fallback hook ≈ 39.4 s (NBC 20.2 s 51 %, WCNC 15.3 s 39 %, Fox 3.9 s 10 %); with the whole-sentence hook ≈ 45-48 s. Rule 1 passes either way.
**A-2's Llamas hook, word-timed:** "Elsewhere in North Carolina, there's actually a police department that says the crime rates have dropped since the
game came out." = **2:04.28 → 2:10.17**, inside the double box (ends ≈2:11), so **A-2's rule-3 risk is gone**.

### Order A-2 (variant): the anchor first
1 NBC ≈2:09.0 → ≈2:16.5, Tom Llamas: "elsewhere in North Carolina, there's actually a police department that says the crime rates have
dropped since the game came out." (picture: the Llamas/Thompson double box, which ends ≈2:11. **Rule 3 risk:** if WhisperX puts his
line past ≈2:11, his voice runs over Thompson's solo shot. That is one reason A-1 is the recommended order) + hook card **ROBBERY'S 50% = 3 CALLS** → 2 FOX 0:14.0 → ≈0:23.5 (the numbers) → 3, 4, 5, 6 as in A-1.
WCNC beat 2 is dropped, so **R1 first appears in beat 3** at "as much as 50%" (full chart, then the zoom). Runtime ≈ 47.5 s;
NBC 27.5 s (58 %), Fox 12.0 s, WCNC 8.0 s.

### Hook variants
- H1 (A-1): Gutfeld's numbers in his voice, over Fox's own "cut in half" headline, + card ROBBERY'S 50% = 3 CALLS.
- H2 (A-2): Llamas's calm anchor line + the same card. H1 is louder and states the number the payoff answers; H2 is more credible.

### Receipts (rebuilt as graphics from the primary source, never screenshots of text) and claim sheet A
| On screen / caption | Source (opened by this session) | Mark |
|---|---|---|
| Beat 1 spoken claim + Fox's aired graphics ("Crime in one city has been cut in half…" New York Post headline; "GREENSBORO, NC CRIME STATS SINCE GTA 6 RELEASE: ROBBERIES DOWN 50%, FIGHTS DOWN 50%, AUTO THEFTS DOWN 33%, VANDALISM DOWN 25%, VEHICLE BURGLARIES DOWN 6%") | Fox upload OCWRvocG1II, frames in `gutfeld_a.mp4` 0:00-0:22 (= source 0:10-0:32). SHOWN as the claim being corrected | green (as aired) |
| Beat 2 spoken claim (WCNC) | WCNC upload 0uT__EXuvU4 | green (as aired) |
| Hook card "ROBBERY'S 50% = 3 CALLS"; R1 "ROBBERY 6 → 3 · FIGHTS 8 → 4" | GPD X post https://x.com/GSO_Police/status/2127771639928566214 (1 Dec 2026 7:27 PM, 655.7K views) chart, `research/evidence/gpd_x_calls_chart_2026-12-01.png`. Bars carry no printed values: measured at 3.47 px per call (0 at y327, auto theft 52 → 35 matches its printed −33 %); robbery 5.5 → 2.6, fights 7.5 → 3.5; **the only whole numbers that also match the printed −50 % are 6 → 3 and 8 → 4** (method in `research/A-crime-findings-2026-12-09.md`) | green (derived, method on file) |
| R2 "FOX: 'CRIME STATS' · POLICE: 'CALLS FOR SERVICE'" | Fox's aired graphic header (above) vs the GPD chart title "CALLS FOR SERVICE (GTA 6)" | green |
| R3 "SMALL NUMBERS: ONE ROBBERY = +50%" · "robbery 2 → 3 (week ending Nov 22 → Nov 29)" · "over 28 days: 37 → 21" | GPD Weekly Profile Report, citywide, week ending 29 Nov 2026, row 120 Robbery: Week 3, Prior Week 2, Week % +50 %; 28 Days 21, Prior 28 Days 37, −43 % (`evidence/gpd_wpr_week_ending_2026-11-29_property.png`). Both directions are on screen: the card makes the small-numbers point, never a trend. Re-checked 9 Dec ~19:47 PKT: the city's "Last Week's Report" link still serves this report (no 6 Dec report yet; re-read before the build) | green (dated) |
| Beat 6 card "WE CANNOT CONFIRM IF GTA 6 WAS THE CAUSE" | the GPD post text, verbatim ("WAS" is capitalised in the post) | green |
| "can't make the connection" / "we cannot confirm if GTA 6 was the cause, but it's awfully suspicious" | NBC spoken; the GPD post text, verbatim | green |
| Kennedy's clause ("…this is anecdotal evidence…") | Fox panel, on camera 2:30-2:47 (frames checked); her opinion, captioned as her words; exact clause from WhisperX before use; never past "anecdotal evidence" into "the only PD that has seen a correlation" | amber until word-timed |
| NEVER on screen | "GTA 6 didn't cut crime", "crime went up", "robbery went up" (as a trend), "car thefts rose because of GTA 6", "total crime fell". From that report ONLY the R3 robbery row is shown, with both its weekly and 28-day counts, for the small-numbers point; its other rows (stolen cars 24 → 36, all property crime 211 → 168) are never shown: alone, each would read as a trend the windows can't support | red |
| NEVER used | NBC 0:22-0:59 (a D.C. carjacking, a Charlotte shooting, 2 killed); WCNC 0:03 (the anchor misspeaks "gone up"); Fox lines around the spans (crude material) | red |

**Description (rule 4, unique):** "Fox News aired that crime in one North Carolina city was cut in half after GTA 6 came out. The
police chart behind it counted calls for service: robbery's 50% was 6 calls down to 3. Sources: Fox News (Gutfeld!), NBC News,
WCNC Charlotte, Greensboro Police Department (X post, 1 Dec 2026; Weekly Profile Report, week ending 29 Nov 2026). Gameplay:
Rockstar Games, GTA VI Trailer 1. #gta6 #gtavi #shorts"

**Locked prediction A (Afterhours' own Shorts, `research/api/ah_uploads_all_2026-12-09.tsv`, lifetime views read 9 Dec; no day-7
data is on file, so lifetime is the yardstick):** centre **2,400** (his last 30 Shorts since 1 Aug: median 2,357); range
**1,200-7,700** (their P10-P90: 1,183-7,715); 95th percentile **11,500** (11,472; all 51 Shorts: 161,831); p(500K+) ≈ **3 %**
(PLAYBOOK § 4: (hits + 0.96)/(n + 4) = 1.96/55 on all 51, 0.96/34 = 2.8 % since 1 Aug). Faceless is a new cell (n = 0).
- *5K pre-mortem (why it stalls):* posted ~9 days after the police post, past the crest; the correction rides on cards, so retention
  can dip in beats 3-5; Afterhours' last 30 Shorts never passed 20,828; the audience came for his face.
- *5M pre-mortem (how it explodes):* YouTube serves it into the feed where "GTA 6 is reducing IRL crime??" (CarterPCs) did
  3.03-3.05M (two reads on 9 Dec: `table.json` 3,028,987; `research/A-crime-findings-2026-12-09.md` 3,050,186); "3 calls" flips
  what viewers just believed; the comments fight; the receipts are crisp enough to share.
- *Demand note:* the 500K+ proof (CarterPCs, Ben Esherick 855,616) is for the claim told STRAIGHT. The correction angle has no
  measured hit on YouTube (GrandMystiq "Did GTA 6 Really Cut Real Crime by 50%? #shorts" YDrqDeQRsmw: 1,076 views,
  `research/api/v05_tga_sources.json`). Unproven, said plainly.

---

## § B — NEWS: The Game Awards — fans decide 10 %

**Time window:** The Game Awards stream **Thu 10 Dec 2026, 7:30 PM ET = Fri 11 Dec 05:30 PKT** (thegameawards.com/faq). Post
before the show. Fan voting closes Wed 9 Dec 6 PM PT (= **Thu 10 Dec 07:00 PKT**; Keighley at ≈9:22: selections "through December
9th"). It is still open as this file is written (9 Dec evening PKT), but the Short will almost surely post after it closes, so
nothing says "vote now". Keighley's clips carry the dated label "nominee reveal · 17 Nov", so his "you can help decide" reads as a
quote from then, true whether it posts before or after the close. No time words on screen.

- **Title (pick one):** T1 **"Fans Decide 10% Of GOTY"** (23 chars, 5 words) · T2 "Jury Holds 90% Of GOTY" (22 chars, 5 words)
- **Premise (one line):** Keighley told fans they "can help decide", and ImDontai, on the fan ballot's Game of the Year page, says "Grand Theft Auto is my game of the year", but Game of the Year is 90 % a jury of 100+ outlets; Rockstar has never won it at The Game Awards (Red Dead Redemption 2 lost in 2018), and GTA VI is up now.
- **Format:** B1 stitched receipts (PLAYBOOK § 3): official TGA voices + a streamer + receipt cards.

### Sources (all HD per the API: `research/api/v05_tga_sources.json`)
| Tag | Link | Speaker (label) | Pulled |
|---|---|---|---|
| TGA26 | https://www.youtube.com/watch?v=_e0oJSfmIFU (7,781,634 views) | Geoff Keighley ("The Game Awards · nominee reveal, 17 Nov") | `projects/ahf-gta6-goty-ten-percent/src/yt/tga26_keighley.mp4` (8:08-9:42), in the pull queue |
| DON | https://www.youtube.com/watch?v=lRRlZCcTi0w (156,105 views) | ImDontai, streamer ("ImDontai · fan vote stream, 3 Dec"); face cam kept and labelled; chat and viewer counts blurred | `dontai_goty2.mp4` (36:20-37:30), pulled 21:47 (`dontai_open` 0:00-0:16 and `dontai_goty` 35:38-36:25 are research only: never used) |
| TGA18 | https://www.youtube.com/watch?v=U_ZM-9T88hU (3,802,430 views) | Jeff Kaplan, presenter ("The Game Awards 2018") | `tga18_goty.mp4` (4:10-4:40), in the queue |

### Order B-1 (recommended): the promise → a fan's vote → the real split → the record → the one exception
| # | Source | In → Out | Spoken (caption) | Picture / card | ≈s |
|---|---|---|---|---|---|
| 1 HOOK | TGA26 | ≈9:16.0 → ≈9:20.0 | "Until then, you can help decide who takes home an award." (whole sentence) | Keighley, dated label. Hook card under the captions: **FANS DECIDE 10%** ("10%" coloured) | 4.0 |
| 2 | DON | 37:16.03 → 37:20.95 | "Look, I'ma just say, Grand Theft Auto is my game of the year" (ends before "because" at 37:21.59, a 0.6 s pause; no swear in it; the swear at 37:13.7 is before the in) | His stream, 1080p: the fan ballot's **GAME OF THE YEAR** page with GTA VI on it, VOTES CAST 23/30, face cam ON (bottom left). Label "ImDontai". Chat blurred. No card: his words and his screen carry it | 4.9 |
| 3 | TGA26 | ≈8:19.8 → ≈8:28.3 | "To have a team's work recognized by our global jury as one of the defining entertainment experiences of the year." (whole sentence) | Keighley. R1: **GAME OF THE YEAR = JURY 90% · FANS 10%** + "jury: 100+ global media & influencer outlets" | 8.5 |
| 4 | TGA18 | ≈4:20.5 → ≈4:27.0 | "The Game Award for Game of the Year goes to… God of War" (rev 3.5: not "And the…"; the word before the in is heard as "Alright,", left out) | Kaplan on stage. R2 **2018: RED DEAD REDEMPTION 2 LOST** → R3 **ROCKSTAR AT THE GAME AWARDS: 0 GAME OF THE YEAR WINS · GTA VI IS NOMINATED NOW** | 6.5 |
| 5 END | TGA26 | ≈9:33.0 → ≈9:38.5 | "Players Voice, with the winner decided 100% by you guys, the fans." | Keighley. Card **PLAYERS' VOICE: 100% FANS** (loops to the hook) | 5.5 |

Runtime (word-timed) ≈ 24.9 s. **Source share:** TGA26 15.5 s (62 %), DON 4.9 s (20 %), TGA18 4.5 s (18 %).
Voices: Keighley, ImDontai, Kaplan. "And there's still one category to come" (≈9:31) is left out: stale after voting closed.

### Word-timed in/outs for B (WhisperX, 21:25 PKT, same file): these REPLACE the ≈ times above
| # | In → Out (source) | Words | ≈s | Change |
|---|---|---|---|---|
| 1 HOOK | **9:17.84 → 9:20.8** | "Until then, you can help decide who takes home an award." | 3.0 | was ≈9:16.0 (2 s early) |
| 3 | **8:20.84 → 8:28.3** | "To have a team's work recognized by our global jury as one of the defining entertainment experiences of the year." | 7.5 | in was ≈8:19.8 |
| 4 | **4:23.00 → 4:27.47** | "The Game Award for Game of the Year goes to… God of War." (the word before, ending 4:22.76, is heard as "Alright,", not "And") | 4.5 | was ≈4:20.5 (Kaplan's "Lottie Dottie, who gets the Gottie" joke is before it, left out) |
| 5 END | 9:33.91 → 9:38.93 | "Players' Voice, with the winner decided 100% by you guys, the fans," | 5.0 | **ends at a comma, mid-sentence.** The sentence goes on: "…will reveal the 30 nominees on Monday, November 30th" (WhisperX heard "3rd"; Monday is the 30th). The cut keeps the phrase whole but not the sentence: **his call** (keep the cut, or end on the card alone). |
| 2 | **37:16.03 → 37:20.95** | "Look, I'ma just say, Grand Theft Auto is my game of the year" | 4.9 | **replaced** (was 0:07-0:12, Most Anticipated page at 0/30 votes) |

B-1 word-timed ≈ 24.9 s, three voices, TGA26 62 %: rule 1 passes with room. B-3 (no ImDontai, fallback only) would be ≈ 20.0 s at TGA26 78 %, rule 1 by 2 points: any
extra Keighley time breaks it, so the build adds no other Keighley span unless a third source comes in.
**ImDontai's Game of the Year page, the minutes before the new beat 2 (35:38-37:16, research clips `dontai_goty` + `dontai_goty2`):** "…The Legend of Zelda: Ocarina of Time. I love this game so
much… This my game of the year." (36:03.3-36:04.1), then a slur ("[n-word]'s like, wait, but GTA around the corner", 36:05.9-36:08.2),
then "I damn near teared up… But then it dropped." (36:22.5-36:23.3, "it" = GTA). There is an f-word at 35:39.5. No vote is cast on screen
by 36:25 (all six VOTE buttons unchanged). **The slur span is never used**, not even censored. The next minute (pulled, `dontai_goty2`) has his pick in words at 37:16-37:21: that is the new beat 2.

### Order B-2 (variant): the record first
1 TGA18 (God of War wins; hook card **ROCKSTAR: 0 GOTY WINS AT TGA**) → 2 TGA26 ≈9:16.0-≈9:20.0 → 3 DON → 4 TGA26
≈8:19.8-≈8:28.3 + R1 → 5 TGA26 ≈9:33.0-≈9:38.5. Same spans, ≈30.0 s.

### Order B-3 (fallback only, if the pulled clip disagrees with the browser check)
B-1 without beat 2: ≈24.5 s, TGA26 18.0 s (73 %), TGA18 6.5 s (27 %), two voices (Keighley, Kaplan): rules 1 and 2 still pass.

### Claim sheet B
| On screen / caption | Source (opened by this session) | Mark |
|---|---|---|
| "FANS DECIDE 10%", "GAME OF THE YEAR = JURY 90% · FANS 10%" | thegameawards.com/faq: "Winners are determined by a blended vote between the voting jury (90%) and public fan voting (10%)" | green |
| "jury: 100+ global media & influencer outlets" | same FAQ: "an international jury of over 100 global media and influencer outlets" | green |
| Keighley's lines (beats 1, 3, 5) | official nominee reveal _e0oJSfmIFU (transcript panel, 9 Dec) | green |
| ImDontai "Grand Theft Auto is my game of the year" (spoken) | VOD lRRlZCcTi0w 37:16.03-37:20.95 (WhisperX on the pulled 1080p clip `dontai_goty2.mp4`); his screen is the fan ballot's GAME OF THE YEAR page, GTA VI on it, VOTES CAST 23/30 (frame at 37:18.5 checked full size). He does not click VOTE on screen by 37:30: no card or caption says he voted. NOT used: the 0:07-0:12 "…went and voted for GTA" (Most Anticipated page, 0/30 votes) and the 36:05 slur line | green as quoted |
| "2018: RED DEAD REDEMPTION 2 LOST" | official U_ZM-9T88hU (God of War wins) + Wikipedia "The Game Award for Game of the Year", 2018 nominees include RDR2 | green |
| "ROCKSTAR AT THE GAME AWARDS: 0 GAME OF THE YEAR WINS · GTA VI IS NOMINATED NOW" | Wikipedia GOTY table (Rockstar Games: 0 wins; one earlier nomination, RDR2 2018) + thegameawards.com GOTY nominees (GTA VI, 2026) | green |
| "PLAYERS' VOICE: 100% FANS" | Keighley ≈9:33 ("decided 100% by you guys, the fans"); The Game Awards' own Instagram post, 30 Nov: Players' Voice "100% fan voted" (`research/IG-2026-12-09.md`) | green |
| NEVER on screen | "Rockstar never won at The Game Awards" (it has won other categories there, e.g. Best Performance 2018, official pl2ZPoevd0I); "Keighley's show never gave Rockstar Game of the Year" (**Spike's VGX 2013, his earlier show, gave Game of the Year to GTA V**: Wikipedia "Spike Video Game Awards", read 9 Dec; expect this in the comments, the card says "The Game Awards" only); "your vote is 10 %"; "GTA 6 will lose"; "vote now" | red |
| If GTA VI's nomination count is used | 8 (thegameawards.com: 7 by title + Manni L. Perez, Best Performance). NOT 9 | green |

**Description (rule 4, unique):** "Fans vote at The Game Awards (ImDontai's Game of the Year: GTA), but for Game of the Year a
jury of 100+ outlets carries 90% of the result. Here's that award's record with Rockstar. Sources: The Game Awards (2026 nominee reveal; 2018 Game of the Year),
ImDontai's voting stream, thegameawards.com FAQ. #gta6 #thegameawards #shorts"

**Locked prediction B:** same yardstick and numbers as A (nothing on file separates them): centre **2,400**, range
**1,200-7,700**, 95th percentile **11,500**, p(500K+) ≈ **3 %**.
- *5K pre-mortem:* the 10 % angle measured 35,604 (Tiene Explicación) and "Rockstar never won" 52,648 (No-Life News) on bigger
  feeds (`table.json`); a ~1-day window; the hit TGA Shorts were a streamer moment (2,115,697) and skits (3,118,222 / 1,922,113),
  not explainers.
- *5M pre-mortem:* it lands in the pre-show surge (official hype trailer qiQQC3mxq_E 18,381,927 views since 6 Dec,
  `research/api/v05_tga_sources.json`); "fans decide 10 %" starts the GTA vs Zelda comment war; the loop (hook ↔ "decided 100%
  by you guys") replays.

### After the show (NOT sequenced: the result isn't known)
The Game of the Year moment itself is the bigger B. Plan only: the official TGA upload of the announcement (posted within hours) +
one streamer watch-party reaction, two branches: GTA VI wins ("Rockstar's first Game of the Year at The Game Awards", R3 updated) or
loses ("Rockstar: 0 for 2 at The Game Awards"). Sequenced only after the result, on his go.

## Word-for-word script (rev 3.5, 9 Dec, for his OK)
Every spoken word in play order, copied from the WhisperX word files (`projects/ahf-gta6-crime-calls/work/words_research.json`,
`words_dontai2.json`). Times are source times. [Brackets] = the card on screen. Caption fixes to what WhisperX heard are listed
under each Short; nothing else is changed.

### A-1: robbery's 50 % was 3 calls (≈ 39.4 s with the short hook)
1. **FOX** (0:15.42 → 0:18.16): "Robbery's down 50%, fights down 50%," [ROBBERY'S 50% = 3 CALLS]
   Long-hook option, if the build finds the sentence start before 0:10: "…of Police Department says crime's down significantly
   since the release of Grand Theft Auto 6. Robbery's down 50%, fights down 50%," (the words before "of Police Department" are
   not measured yet).
2. **WCNC** (0:11.17 → 0:18.80): "Take a look at this graph. They posted on X. You can see crimes common in the game like auto
   theft, robbery and vandalism have all gone down." [the police chart]
3. **NBC, Priscilla Thompson** (2:13.27 → 2:27.50): "The Greensboro, North Carolina Police Department says that they have
   actually seen a drop in calls for service for things like auto theft, robberies, fights and more since this game was released.
   Some of those categories dropping by as much as 50 percent." [FOX: "CRIME STATS" · POLICE: "CALLS FOR SERVICE"] → [ROBBERY 6 → 3 · FIGHTS 8 → 4]
4. **FOX, Kennedy** (2:30.27 → 2:31.47): "This is anecdotal evidence," [ROBBERY 6 → 3 holds]
5. **NBC, Thompson** (2:27.68 → 2:33.64): "But of course, the police department says that they can't make the connection between
   the game's release and the dropping calls." [SMALL NUMBERS: ONE ROBBERY = +50%]
6. **WCNC** (0:19.30 → 0:26.99): "In the tongue-in-cheek posts, they say, for the record, we cannot confirm if GTA 6 was the
   cause, but it's awfully suspicious." [WE CANNOT CONFIRM IF GTA 6 WAS THE CAUSE · Greensboro Police · X · Dec 1]

Caption fixes: "posted an X" → "posted on X"; "tongue and cheek" → "tongue-in-cheek"; "GTA six" → "GTA 6"; "games released" →
"game's release". No censoring needed.

A-2 variant opener (NBC, Tom Llamas, 2:04.28 → 2:10.17): "Elsewhere in North Carolina, there's actually a police department
that says the crime rates have dropped since the game came out." (his sentence starts with "…but" at 2:04.14; the cut starts after it).

### B-1: The Game Awards, fans decide 10 % (≈ 24.9 s)
1. **Geoff Keighley**, nominee reveal, 17 Nov (9:17.84 → 9:20.74): "Until then, you can help decide who takes home an award." [FANS DECIDE 10%]
2. **ImDontai**, his stream (37:16.03 → 37:20.95): "Look, I'ma just say, Grand Theft Auto is my game of the year" [no card]
3. **Keighley** (8:20.84 → 8:28.28): "To have a team's work recognized by our global jury as one of the defining entertainment
   experiences of the year." [GAME OF THE YEAR = JURY 90% · FANS 10% / jury: 100+ global media & influencer outlets]
4. **TGA 2018, Kaplan** (4:23.00 → 4:27.47): "The Game Award for Game of the Year goes to… God of War." [2018: RED DEAD
   REDEMPTION 2 LOST] → [ROCKSTAR AT THE GAME AWARDS: 0 GAME OF THE YEAR WINS · GTA VI IS NOMINATED NOW]
5. **Keighley** (9:33.90 → 9:38.93): "Players' Voice, with the winner decided 100% by you guys, the fans," [PLAYERS' VOICE: 100% FANS]

Caption fixes: "Flair's Voice" → "Players' Voice". Beat 4: rev 3.4 had "And the Game Award…"; WhisperX hears the word before the
in-point as "Alright," (ends 4:22.76), and the cut leaves it out. No censoring needed (ImDontai's swear at 37:13.7 is before the in).

---

## His calls (open)
- **Which to build first:** ANSWERED 10 Dec: **A first** (his button "A first (crime)"). The build runs A-1 on the recommended defaults below; B waits (must post before Fri 11 Dec 05:30 PKT).
- **Titles:** A T1/T2, B T1/T2.
- **A hook card:** (a) **ROBBERY'S 50% = 3 CALLS** (recommended: the claim this Short makes, key word coloured, per the hook memory);
  or (b) **GTA 6 CUT CRIME 50%?** (the claim being corrected, saving "3 calls" for beat 3). Same timing either way.
- **A payoff in a voice:** "6 → 3" lives on cards and captions only (no narrator in the AW style). Fine as is, or does he want one
  line of his own voice? (That would make it format B2, not A.)
- **AW-brand flags** carried from the README (emoji in titles, Prince anchor test, EDITOR § 1).

## Not sequenced today (his call)
- **The 8 Dec patch / money glitch:** overlaps long-form video 52's cold open (PLAYBOOK § 6). His order.
- **NickEh30 saga:** stale in the files (no hit after 2 Dec).

## Instagram (paced, read-only, 16 page loads, no block; `research/IG-2026-12-09.md`; a SAMPLE, not a census, views not read)
- **A:** the claim is live on Instagram, told STRAIGHT as a joke or question: benesherick "gta 6 reduces crime?" (4 Dec) 14.6k
  likes · 115 comments · 3,099 shares; carterpcs_ "GTA 6 is reducing IRL crime??" (7 Dec) 30k likes · 329 comments · 2,013 shares.
  No debunk post in the sample (4 of ~24 grid posts opened; "greensboro police gta" and "gta 6 crime rate" returned no results).
  So the hook beat (the claim) is proven on Instagram; the correction payoff is unproven there too.
- **B:** the 17 Nov nomination posts are the big signal (rap 81.5k likes, nixstahh 71.3k likes · 15.3k shares), comments mostly
  "easy win". The Game Awards' own 30 Nov post (14.8k likes) calls Players' Voice "100% fan voted" and never mentions the 90/10 split.
  No fan-vs-jury post and no "Rockstar never won" post in the sample (~5 posts opened). The belief the Short corrects is proven;
  the correction itself is untested on Instagram.
- Listed under **Done** at the top, with these limits.
