# COLD-READ of THEORY-BOOK.md (5 Dec 2026)

Read-only check. Method: every number looked up in the file the book names; sums, medians and binomial odds recomputed in Python from `tables/*.tsv`.

## 1. Counts
- Numbers checked: about 330 (every table cell in 1.1-1.3, Part 2, series table, Part 5, Part 6, plus every title/view/date quoted in chapters).
- Confirmed: about 315.
- Wrong or unsupported as written: 13 (section 2).
- Not checked: 7 (section 3).
- Recomputed OK: MJ 75 / 16 at 1M+ / 21%; non-MJ 84 / 5 / 6%; 71% = 31+11+29; 42 x 51% = 21.4; 30 x 71% = 21.3; 19 x 7% = 1.3; 29 AW MJ vs 12 Wendy MJ 2 Jul-23 Oct (6 at 1M+, median 176,541; 12/12, median 6,020,348); Aug-28 Nov 70 Shorts / 11 at 500K / median 75,416; MJ Oct-28 Nov 20 / 2 / 5 / 126,791; 13 event-labelled AW Shorts (2 at 1M+, median 87,605; the 4 MJ ones match); $15-18K / $0.19 = 79-95M views.
- Binomial: P(>=5 of 10 | p=.25) = 0.0781 = 1 in 12.8 (book "about 1 in 13" OK). P(<=2 of 10 | p=.5) = 0.0547 = 1 in 18.3 (book "about 1 in 18" OK).

## 2. WRONG or UNSUPPORTED
| # | Book location (quote) | Book says | File says | File / where |
|---|---|---|---|---|
| 1 | Page One 4: "whether it ended at 5K or 1.9M" and 1.4 "Against 5,309: 73.5%" | the 5,309 Short is a Short that "ended" at 5K | That Short ("Son Saw His Dad AGAIN") was hours old on 10 Nov and is now 572,659. The file itself calls the 5,309 a wrong early read | `Abundance Wisdom\RESULTS.md:23`; `tables/aw_lanes.md` MJ row 71 |
| 2 | 1.4 "your Ask Studio table, 30 Shorts" | 30 | 29 rows | RESULTS.md lines 30-58 |
| 3 | Ch.1 Against: "Our biggest 2026 Shorts are told wounds: 10,376,585, 6,628,105, 6,060,235" | these are the biggest 2026 | Jonah Hill 15,651,581 (17 Jan) and MrBeast 12,882,099 (8 Feb) are bigger (the book cites both in Ch.9). Should read "since June" | `tables/same_subject_pairs.txt` (Jonah Hill, MrBeast blocks) |
| 4 | Part 2 money: "$0.15-0.30 per 1,000 views (six creators in Digiday...)" | six creators at 0.15-0.30 | Digiday's six creators were "consistently under $0.20"; 0.15-0.30 is ONE creator (Bennett Santora). Other rows: 0.18, 0.20, 0.18. Vendor medians 0.07-0.20; spread about 10x | `notes/MONEY.md` rows 55-59, line 73 |
| 5 | Part 2: "Ours is $0.19, so our gap is views, not pay" | $0.19 | Same file has the later, larger sample: channel RPM $0.36 for 31 Aug-27 Sep (6.7M views) and S**CIDE $0.107. At $0.36 the "$15-18K" target needs about 42-50M views, not 80-95M | `RESULTS.md:111`, `:89` |
| 6 | Page One 6 "$15-18K a month" | a stated target | $15,000 is a MONEY.md target; $18,000 is just the $0.20 x 90M-views row of an arithmetic model, not a target | `notes/MONEY.md` lines 160-173 |
| 7 | Part 4 rule table + Part 5: "No title feature separates winners inside any of the six channels", "no gap in any channel" | no gap anywhere | Wendy: warm emoji 51% vs 74% (n 107 / 175), Why/How/What 19/22 (86%) vs 64%, laugh 9/10 (90%) vs 65%, shock 80% vs 64%. Peakz hype emoji 13/13 (100%) vs 61%. ILB laugh 81% vs 69% | `tables/all_channels.md` § 3 |
| 8 | Ch.4 Evidence: "touched is 32 in the best 180 against 50 in the worst (-18)" | listed as a gap | Noise floor for 180 v 180 is 19 (the book's own rule), so -18 does not count. Also it points AGAINST the chapter claim that "warm" travels (Wendy touched 16 v 30) | `tables/label_contrast2.md` header rule 1; § 2 wendy, pooled 180 |
| 9 | Page One test "20-35 seconds or a full 50-58" vs Part 6 / Ch.8 "Under 30 s ... Not 35-45" | two different windows | 30-35 s is allowed in one place and banned in the other | Page One last para; Part 6 Block 1 |
| 10 | 1.4 "the number of people the feed offers... carries nearly all the difference (FINDINGS.md:336)" and Part 4 "reach carries the difference (B64). Yes." | supported rule | Line 336 is Open Question #1: "Not yet answerable - needs absolute feed impressions" (n = 10 videos) | `FINDINGS.md:336`; `notes/OUR-BELIEFS.md` B64 |
| 11 | Ch.4 AW today / Ch.11: "the biopic had the world looking (FINDINGS.md:110)", "best months sat on the biopic" | line backs views | Line 110 only says "The Michael biopic release drove a documented earnings spike" | `FINDINGS.md:110` |
| 12 | Ch.5 Why: "viewers swipe on seen-it", `ENGINE.md:90` | verbatim quote | Not in the file. Closest: "a great build cannot fix 'I've seen this one.'" (a 3-for-3 working hypothesis) | `ENGINE.md:88-91` |
| 13 | Ch.9: "Seven non-MJ entries ... stayed at 49-66%, against 67-78% on MJ (Fitzwater 78.0%, is the exception)" | non-MJ get swiped more | Seven OTHER non-MJ entries stayed 67-78%: Diana 73.7, Patrick Stewart 74.0, Bieber 70.7, CBum 69.6, Nick Walker 67.6, Kanye 67.1, Fitzwater 78.0. RESULTS:63 says celebrity family-wound entries "hold". Fitzwater is inside the 67-78 band, not an exception | `RESULTS.md` 10 Nov table, line 63 |

Also: Page One 3 "All 12 are things Michael DID on camera" is stated as fact; Part 7 item 1 says Wendy's footage type is unknown and the one Wendy file on disk is animated (`notes/FRAMES.md`). Treat as unsupported (see 5).
Also: Part 4 #5 / Ch.9 "last 13 Shorts ... none reached 500K, median 38,314" uses 7 Shorts under 7 days old that 1.1 itself calls "too young to judge". Matured part: 0 of 6, median 86,925.
Trivial: 2024 median is 690,589.5 (book 690,589, table rounds). Frames: Oldman is labelled "speaking at a panel" yet "face_talking_3s = no" in `FRAMES.md`, so "5 of our 6 open on a person talking" counts it out of the 5 in one place and in the other as a person at a panel.

## 3. Not checked
1. Frame images in `frames/` (only the text table `FRAMES.md` / `frames.tsv` was read).
2. HUB.md / LESSONS.md lines behind OUR-BELIEFS rows (read through OUR-BELIEFS only).
3. "FIRED His Own Father" being the "same fact" as "CRUEL Father" (Ch.5, Part 4 #4): no file read shows the two stories are the same.
4. `tables/stats_bolt.md` best/worst-20 listing for the two Bolt flops (view counts match the TSV).
5. The 93/92/83/82/75% agreement table was matched to the file, but the labelling itself was not re-done.
6. `ON-DISK.md` (not cited by a number).
7. Digiday / TubeTalk / interview pages themselves (only the saved notes were read; web access limited to Job 2).

## 4. References
- Berger and Milkman 2012, J. Marketing Research 49(2) 192-205: EXISTS. Authors, year, journal, volume match. Search confirms high-arousal positive (awe) and negative (anger, anxiety) content is more viral and low-arousal (sadness) less. The "about 7,000 NYT articles" figure did not appear in the search results (source says NYT articles over three months); I recall about 6,956, not web-confirmed. Use is fair.
- Loewenstein 1994, Psychological Bulletin 116(1): web search returned nothing; from memory it exists (pp. 75-98) and is the information-gap paper. Use fair. NOT web-confirmed.
- Sokolov 1963, Perception and the Conditioned Reflex: book, not searched (not a journal). The orienting reflex is a response to novelty / stimulus change, not specifically "the eye follows motion"; mild stretch.
- Reber, Schwarz and Winkielman 2004, PSPR 8(4) 364-382: EXISTS. Full title is "Processing fluency and aesthetic pleasure: Is beauty in the perceiver's processing experience?" (book truncates it). Use fair.
- Green and Brock 2000, JPSP 79(5): search returned nothing; from memory it exists (pp. 701-721). Use is a stretch: transportation means absorption in a narrative, it does not show that a "complete story" or length pulls viewers to the end. NOT web-confirmed.
- Kahneman, Fredrickson, Schreiber, Redelmeier 1993, Psychological Science 4(6) 401-405: EXISTS. It shows a better (less painful) END is preferred and duration neglect. "Peak-end rule" is usually credited to Fredrickson and Kahneman 1993 (JPSP) / Kahneman later; "ends on a peak" is not what this paper tested. Use is loose.
- Ferster and Skinner 1957, Schedules of Reinforcement: exists (not searched). "A variable reward on a fixed format is the strongest habit there is" goes beyond it: it reports pigeon response patterns under schedules; variable ratio gives high steady rates and slow extinction. Hyperbole plus an analogy.
- Fiske, Seibt and Schubert 2019, Emotion Review 11(1) 74-86: EXISTS (DOI 10.1177/1754073917723167). Kama muta = being moved by sudden intensification of communal closeness; kindness is a typical trigger. Use is fair. Book says "2017-2019" for the research; fine.

## 5. Cold-read findings

### Claims that go further than the evidence
- Page One 3 "All 12 are things Michael DID on camera... The cleanest proof". Based on titles only; Part 7 admits footage type unknown, and Wendy's one file on disk is animated. If her Shorts are animated tellings, the proof turns into "a told story won". Titles like "Why Michael Jackson Was The Best Father", "Why Nobody Recognised Michael Jackson" do not promise an on-camera event.
- Page One 5 / Ch.10 "Nobody predicts single Shorts, including Bolt... on paper his best 30 and worst 30 look the same". That shows TITLE LABELS do not separate them (labeller agreed 75% on event). It does not show Shorts cannot be predicted.
- Page One 4 / 1.4 "the edit is not what holds us back". Stayed % is read off one 10 Nov snapshot with young Shorts (see #1) and shows only that stayed % does not rank. Ch.2 then sets "stayed 80% or more" as a test target while 1.4 and B62 say retention above 70% predicts nothing. Contradiction.
- Page One 1 "In 2024 this channel made what Bolt makes today". AW 2024 was 45% event titles (Bolt 85%); "reveal" was the largest 2024 type (43%) and told Shorts were 52 of 94.
- Ch.3 "ceiling is the number of people who can care"; "ours stay among fans" from like rates. Inference only; likes per view also varies with country and view definition.
- Ch.7 "just at the noise floor" for named subjects is pooled but driven by Wendy (+11 / +10). Hall of Game and Music Media megastar and named gaps go the other way.
- Ch.8 Grade A for length: Bolt 58% (n 76) vs 47% (n 36) is not a reliable gap; Peakz has only 12 Shorts outside 40-60 s; Peakz series are 59 s, so length and series are mixed.
- Part 6: "5 of 10 at 500K holds" equals the 50% rate the MJ lane had in May-Jul (19 of 38) with told wounds. A pass could mean "the mine came back", not "events".
- Ch.6 Grade A: the series table lists the 6 favourable stems. `series_stems.md` also has Bolt "He/She/They" (63% vs 65%, n 214), ILB "When/Can/What if" (76% vs 69%), AW "Why" (11% vs 25%): no lift. Stems were found after the fact (survivorship); "after a hit, run it again" was not tested.
- Part 5 "Kind acts beat wounds ruled out": uses 1M+ (0 of 8) while the book's winner line is 500K; kind acts are 3 of 8 (38%) at 500K and median 251,120 vs wounds 7 of 35 (20%), 79,880.

### Contradictions
- Ch.2 stayed target vs 1.4 / B62 (above).
- Page One 2 says "feeling that is not grief ... warm surprise" travels; Ch.4's own pooled data (touched -18, Wendy touched 16 v 30) and the Wendy warm-emoji gap (51% v 74%) say warm does not. "Awe" has no label in the data at all.
- "Mine emptied in August" (Page One, Part 4 #3) vs Oct MJ lane 2 of 10 at 1M+ (1.54M, 2.02M; both told wounds) and 20% in Oct (`aw_lanes.md` § 3).
- Page One 1 attributes the fall to the 2026 product, but Feb-Mar 2026 (18 Shorts, 1 at 1M+, medians 19,184 and 33,464) fell BEFORE the family-wound lane began (3 Apr). 2025 was 41%.
- Test says megastar the audience knows while Ch.3 / Ch.5 / Bolt framework say strangers and not-famous win (Bolt "star Shorts do worse", `STORY-FRAMEWORK.md`).
- STATUS line says "fact-checked (see COLD-READ.md)" - true only now; update after fixes.

### Counter-evidence in the files but missing from the chapter
- Ch.1: AW's recent best Shorts are told and warm (Son Saw His Dad AGAIN 572,659; BEST Dad 635,890), `RESULTS.md:359`. Event-labelled MJ Shorts hit 2 of 4 at 1M+ (small, but favourable) is not framed as support.
- Ch.3: Wendy's best 30 are LESS stranger-readable (19 v 27, gap -8 = the 30v30 floor); I Love Basketball has stranger "yes" only 45% yet the best small-channel rate (71%). Only Hall of Game is mentioned.
- Ch.7: Hall of Game megastars 5 v 10, Music Media 5 v 9, MM named 15 v 20 (all in the best v worst).
- Ch.8: AW's own last 180 days: 30-39 s has the best median (about 128-144K) and 7 of the 45-47 1M+ hits; 50-60 s 1 of 19. Since Aug, under 30 s is 0 of 5 (median 39,135). Wendy 50-60 s: 7 of 9 (78%). ILB 30-39 s is 76% (best band).
- Ch.9: Aug-28 Nov, "home" Shorts 1 of 32 (3%) vs "away" 4 of 38 (11%) (`aw_lane_runs.md`): the home-audience idea is not supported in the period that matters. Only the all-2026 12% v 14% is quoted.
- Part 4 #5 "We scatter": two-lane blocks 31 Jul-19 Aug (median 44,246) and 21 Aug-21 Sep (87,605) did badly; the hits track MJ share, not lane count.
- Ch.12: "ReelCandy fell to 33K" - the file says the newest buckets are younger so they read low (age artifact).
- 1.4 likes: Music Media (3.09), MJAR (3.26), Zack (3.30) are above AW's 2.85 and omitted.
- Predictions: `PREDICTIONS-SUMMARY.md` warns the 33 rows are not independent, mostly Aug-Sep, mostly range-only and wide; the book's 12 of 32 omits that.

### Unclear or jargon
- "entry ticket", "the mine", "base rate", "ring", "lane", "retention is a threshold near 70%" are used before being defined; Part 7 file paths and B-numbers (B02, B64...) mean nothing without `OUR-BELIEFS.md`.
- "Wound, loss or reveal is 71% of AW 2026. Wounds are 0-7%": compares a 3-category sum with a single category.
- Ch.8 "Bolt shape" cannot be understood without `STORY-FRAMEWORK.md`.
- Page One: "event" vs "told" depends on a title-only labeller (75% agreement); that caveat sits only in Part 7.

### Chapter completeness (claim / why / evidence+file / counter / AW today / test / priority / grade)
- Ch.1-10: all eight present.
- Ch.11 (Wave): evidence tiny (one wave, no control); test "None now"; grade B- (a grade not defined in the legend).
- Ch.12 (Original-Storytelling): test "None of its own"; evidence is press only; grade C fine.
- Ch.7: test "None of its own". Ch.3: test is "a check", priority 6.
- Ch.2 and Ch.8 each carry two grades; ok.
- Priorities collide: Ch.5 and Ch.9 both "Priority 5" while Ch.8 is "Priority 5 (block 2)"; Ch.3 is 6, so 4 chapters share or crowd 5-6.

### The 3 weakest points of the argument
1. The headline "proof" (Wendy 12 of 12 = events DID on camera) rests on titles, and the book admits it never saw whether her Shorts are real footage or animation. If they are animated narrated stories, the Event Theory has no clean case and the test (events on camera, no narrator) copies the wrong thing.
2. The cause of the decline is asserted, not isolated. The slump began Feb-Mar 2026 before the wound lane existed, the MJ lane still produced two 1M+ hits in October, "home vs away" and "scatter" go the wrong way since August, and the biopic/zeitgeist confound is acknowledged but not weighed. "We changed what we sell" is one of several stories that fit the same numbers.
3. The test cannot discriminate. It bundles six changes, uses a pass line (5 of 10 at 500K) equal to what the old told-wound mine did in May-Jul, takes a 25% control from an unstable period, and the evidence behind several chapters (Series, Length, Studio retention) is selectively quoted or built on one-off snapshots (see section 2 and the counter-evidence list).
