# COLD-READ-2 of THEORY-BOOK.md version 2 (5 Dec 2026)

Read-only check. I opened the file named next to each number. Where a count was claimed over a .tsv I recomputed it in Python
(definitions as given: Short = 180 s or less; matured = 7+ days old at 2026-12-05 11:00 UTC; MJ-titled = regex
`michael|jackson|\bmj\b|moonwalk`). Binomial odds recomputed too. No web, no media played.

## 1. Counts

- Sections checked: status block, Page One, 1.1 (text after table), 1.4, Part 2 (Chris Story, SLY rows, money paragraph),
  chapters 1, 4, 5, 6, 8, 9, 10 in full, Part 4 in full (both tables and the worked example), Part 6, Part 7.
  Skipped on purpose: the placeholders `COLDREAD2_LINE`, `IG_LINE`, `COLDREAD2_ITEM`.
- Also spot-checked (not assigned, read while following references): 1.2, 1.3, ch. 2, 3, 7, 11, 12, Part 5. No errors found there
  beyond what is listed below.
- Numbers, quotes and file references checked: about 300.
- Confirmed as written: about 275.
- Wrong: 8 (section 2, items 1-8).
- Unsupported or no file found: 4 (items 9-12).
- Overstated wording: 14 (section 3).
- Binomial odds: all three confirmed (section 5).
- Recomputed from .tsv and matching the book: AW 70 matured since Aug / 5 at 1M+; MJ since Aug 31 / 3 / 8 at 500K / median 125,850;
  MJ May-Jul 38 / 11 / 19 / 476,820; MJ Oct-28 Nov 20 / 2 / 5 / 126,791; Chris Story 49 MJ-titled / 35 at 1M+ / 40 at 500K,
  first on 23 Apr 2026, 47 of 49 run 18-29 s (the two others: 35 s and 41 s); Chris Story Jul-28 Nov 39 / 25 / 30 / 1,692,184;
  Wendy 13 / 13 / 13 / 7,790,186 (22-40 s); SLY 450 / 61 / 95 / 131,036; AW 48 / 8 / 17 / 139,091; the seven Shorts 14 Oct-30 Dec 2025
  all under 56,000 (29,833; 55,047; 17,288; 20,016; 25,743; 51,773; 52,835).

## 2. WRONG or UNSUPPORTED (numbered)

| # | Book line | Book text | What the file says | Correction |
|---|---|---|---|---|
| 1 | 785 | Chris Story "Why Michael Jackson Removed The Front Row" 2,857,967 "(14 Nov 2026, its newest MJ winner)" | `tables/chrisstory.tsv` / `block1_pool.md`: two newer MJ Shorts above 1M: "Met The Real Queen" 17 Nov 2,791,470 and "Funniest Pajama Photo" 18 Nov 3,844,134 | Drop "its newest MJ winner" (say "a recent MJ winner") |
| 2 | 541 | Bolt shape read from "14 transcripts" | `research/bolt-story-2026-11-12/STORY-FRAMEWORK.md:10` says 9 Shorts; `transcripts.txt` has 9 headings. Three of the 9 are weak Shorts (192K, 471K, 308K), so it is not "winners only" either | "9 transcripts (6 big, 3 weak)" |
| 3 | 407 | "Bolt's biggest is 'She Was Having A Panic Attack…', 77,821,842" | `tables/bolt.tsv`: Bolt's biggest is 122,632,803 ("He Thought He Was Saving His Family", 28 Dec 2025); 77,821,842 is the biggest of the last 180 days | "Bolt's biggest in the last 180 days" |
| 4 | 685-686 (Part 4 #9) | "since August the Shorts outside our main lane did a little better than the ones inside it, ch. 9" | `tables/aw_lanes.md` § 2 (Aug-5 Dec): MJ 31 Shorts, 3 at 1M+ (10%), 8 at 500K, median 125,850. Everything else 39 Shorts, 2 at 1M+ (5%), 3 at 500K, lower medians. Ch. 9's "away 4 of 38 vs home 1 of 32" is a different split (`aw_lane_runs.md`: away is not "outside MJ") | Say "by the home/away split, away did better; by MJ against the rest, MJ did better" |
| 5 | 415 | "SLY's MJ clips passed 1M 40% of the time in April and 33% in May" | `tables/monthly_rates.md`, MJ-only table: 40/98 = 41% and 34/99 = 34%. 40% and 33% are the whole SLY channel | Use 41% and 34%, or say "SLY's clips" |
| 6 | 718 | Music Media 1,858,649 (21 Oct 2025), cited to `mj_three_ways.md`, `series_stems.md` | Not in either file. It is in `tables/musicmedia.tsv` row 541 ("When Michael Jackson met Princess Diana", id AkJu8xSNFCI) | Cite `tables/musicmedia.tsv` |
| 7 | 33 | "the last three Shark Tank Shorts faded (86,538, 46,136 and 20,016 between 10 Aug and 23 Oct 2025)" | `tables/aw_tagged.tsv`, lane SharkTank/business: a fourth sits inside that window (39,274, 16 Aug 2025), and two later ones exist (692,881 on 19 Mar 2026; 20,715 on 10 Oct 2026) | "three of the four Shark Tank Shorts from 10 Aug to 23 Oct 2025 faded" or list all |
| 8 | 610 | "A pick costs 2-15% of the weekly meter" | `notes/OUR-BELIEFS.md` lines 161-166: 2-3% per Short on 23 Nov; the 15% was a research run that ended with NO pick | "A research run costs 2-15% of the weekly meter; the 15% run produced no pick" |
| 9 | 72 (Page One 5) | "We research each Short for hours" | `notes/OUR-BELIEFS.md:181` and `:236`: "No file line found giving hours or days per Short" | Delete "for hours", or cite the meter percentages |
| 10 | 835 (Part 7 item 1) | "downloads were blocked all day by another session's flag (… 5 Dec 15:18)" | `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED` is dated 5 Dec 15:18 and holds one bot-check error. Nothing shows the morning | "blocked from 15:18 on 5 Dec" |
| 11 | 679 | "No name in the hook, role first (B35). … We wrote it and then went 96% named." | B35 (`OUR-BELIEFS.md:63`) is a rule about the HOOK. The 96% is the share of TITLES with a named subject (`label_contrast2.md` § 4) | "went 96% named in titles; hooks were not labelled" |
| 12 | 709-710 | "the English tellings of the mall posted since 1 September have all stayed under 200,000" | `tables/pitch_mj_store_recent.tsv`: true for the English titles about the mall, but the same file has the Korean telling "마트를 통째로 빌려야 했던 마이클잭슨" at 7,229,266 (25 Sep) and "Joe Rogan On MJ's Craziest Moment" 4,994,286 (7 Oct, topic not checked). Limiting it to English hides the 7.2M one | Say it, then decide whether the hindsight caveat still holds |

## 3. OVERSTATED wording (plainer rewrite)

1. L50-56 Page One 3, "What wins is ONE act with a beginning and an end." Rewrite: "The channels whose titles name one act did better. I have not watched them, so I do not know how they tell it."
2. L56 "So the subject is not worn out." Rewrite: "The subject still worked in Oct-Nov for two channels. SLY and MJAR on the same subject fell to 10%, and Chris Story's whole channel fell from 60% to 23%." (Part 1.1 itself says it cannot separate cooling from the 1 Oct change.)
3. L59 insect example. Page One quotes only SLY's 8,986 (2 Nov 2026). SLY's first upload of the same moment got 1,150,284 (31 Oct 2025, in ch. 1). Add the 1.15M, or say "a re-upload".
4. L64-67 "So on MJ the edit is not the limit." Rewrite: "On the 15 MJ rows, 'stayed to watch' does not rank today's views. That is one measure of the edit." Also: the 'stayed' numbers were read on 10 Nov at very different ages (one at hours old), and it is a swipe measure only.
5. L70-73 "Nobody in these files can tell which single Short will pass 1M." Rewrite: "Title labels do not split Bolt's best 30 from his worst 30, and 16 of our 32 locked ranges were too high." (Our own result is mostly "too optimistic", which is a bias, not proof of no skill.)
6. L73 and L673 "The winners judge by the batch." No file quotes a winner saying this. Bolt spends about 10 hours per Short (OWNER-INTERVIEWS § 1) and the book's own "Against" says so. Rewrite: "The winners post many; the files do not say how they pick."
7. L38 "the same length". Bolt wins at 30-60 s (47-58% across bands), Wendy at 20-39 s, Music Media 20-39 s. Only Peakz and I Love Basketball cluster. Rewrite: "a narrow length range".
8. L381-382 (ch. 4 claim) "Grief travels when the wound is news to the viewer." No table tests "news". It is a reading of AW's May-Jul spike. Mark as reading. Also: inside AW since June, sad-labelled titles beat non-sad (10 of 55 = 18% against 4 of 57 = 7%, from `label_contrast2.md` § 3). The "Against" bullet says "as well as anything"; it is better than the rest.
9. L458 (ch. 6) "your viral-variation theory holds for kinds" with Grade B. The four winning series were picked after seeing the numbers (book admits it). Lifts over the channel's other Shorts: Peakz 75% against 70% on n = 8; MayGoesCrazy 91% against 71%; Speed 100% against 82%. Three other repeated openings showed no lift. Rewrite: grade B- or C, "consistent with, not a test".
10. L666-668 (Part 4 #3) "took the same man past 1M on 38 of 52 Shorts with things he did". Titles only. At least 7 Chris Story titles are about a fan or a photo, not something he did ("Biggest Fan", "Craziest Fan", "She Followed Michael Around the World", "He Was Born to Be a Jackson Fan", "I Ran Onstage To Hug Michael Jackson", "Favorite Fan", "Funniest Pajama Photo"). Rewrite: "whose titles name something he did or something a fan did".
11. L245-246 "nobody in the files claims a trick that pays more per view … Our gap is views, not pay." `notes/MONEY.md` also holds US median $0.328, music niches $0.97-1.48, a host saying Shorts RPMs "often look like 30 to 40 cents", and our own channel RPM $0.36 for 31 Aug-27 Sep (the book mentions that $0.36 but then still says the gap is views). Our audience is 47.2% US (`RESULTS.md:64`). Rewrite: "Most of the gap is views. Pay per view could be up to 1.5-2x higher with a US-heavy audience, which would cut the 80 million figure to 40-55 million."
12. L549 (ch. 8) "30-39 s is our best band (3 of 32 at 1M+, …)". By 1M+ rate the 40-49 s band is higher (2 of 20 = 10% against 3 of 32 = 9%). It is best by median and by 500K. Say "best by median and 500K".
13. L257-262 / L83 (ch. 1) Grade B for "told whole in under 30 seconds". The claim about HOW it is told is unseen: the one Wendy file is animated; Chris Story's biggest is called a "wordless hospital edit" (SEQ-hospitals-v3.md:37). Ch. 2 splits its grade ("B for the gap, C for the cause"); ch. 1 should do the same.
14. L813, L816-817, L33 (Part 6 odds). "5 or more at 500K AND 3 or more at 1M" is quoted as 1 in 13 / 1 in 14 separately. Together they are 1 in 36 (section 5). So the pass bar is stricter than the text suggests, and "failed" (2 or fewer) is NOT informative against our own baseline: at p = 25% it happens 53% of the time. Say so.

## 4. CONTRADICTIONS

1. Page One 2 lists "when one hits, they make the same kind again with a new event" as a difference we can see. Ch. 6 says "The rule 'after a hit, run it again' was not tested directly" and three repeated openings gave no lift.
2. Page One's "What we are doing wrong, shortest version" (8 items) says "full list in Part 4". The two lists differ: Page One 7 (never copied a winning package) and 8 (worked example) are not in Part 4's nine; Part 4's 7 (best quote), 8 (lengths), 9 (new subject) are not on Page One. Page One 5 says "judge by the batch" (ch. 10), Part 4 says the same, but Page One 6-8 have no Part 4 numbers.
3. Part 4 #9 against `aw_lanes.md` (item 4 above).
4. Ch. 3 reads a flat like rate as "ours stay among fans" (2.80 under 100K, 2.78 at 1M+). Part 1.4 says a like rate "does not predict reach in either direction". Both are in the book.
5. Ch. 10 and Part 6 say "No view prediction, no range." The same-day `PITCH-2026-12-05.md` (lines 10, 79-85) gives estimates "about 1 in 3 to pass 500K" and "about 1 in 4" for Shorts 1 and 2 of the block.
6. Page One says "by day 7"; Part 6 reads day 7 and day 30 and cites a Short that broke out on day 5. The base rates (25% and 10%) are measured on matured Shorts up to 8 weeks old, not at day 7. Day-7 rates are lower, so the "luck" odds are even smaller, but the comparison is not like for like.
7. Ch. 1 table is introduced as "three kinds of Short" and lists five rows (raw clips, aura edits, family wound, two one-act channels). Page One's "three kinds" has four rows. The kinds are three only if the two one-act channels count as one and MJAR is dropped.
8. Part 6 "a channel our size" (Chris Story 624,000, yes) but Wendy is 2,120,000 and holds three of the six watch links.
9. Part 7 item 6 lists era confounds for Wendy and Peakz only. `label_contrast2.md` header rule 3 also names Bolt (top 30 holds 16 November uploads) and Music Media (bottom 30 holds 13 November). Bolt is the base of ch. 10 ("titles look the same") and is not carried into Part 7.
10. Part 7 item 5 gives agreement for subject, lane, feeling, stranger and event. The key variable behind "they sell something that HAPPENS (40-85%, ours 12%)" is `watchable`, which is not in the agreement table (`label_contrast2.md` § 1). The 75% quoted is for `event`.
11. Minor: Page One says SLY shows him "100 times a month"; Part 2 says 90; Jul-28 Nov is 450 in about 4.9 months = 92. Part 2 AW row mixes windows (4 of 54 is last 90 days; the length bands are Aug-5 Dec, the column heading says last 180 days).

## 5. Binomial odds (n = 10)

- P(5 or more | p = 0.25) = 0.0781 = 1 in 12.8. Book "about 1 in 13": OK.
- P(3 or more | p = 0.10) = 0.0702 = 1 in 14.2. Book "1 in 14": OK.
- P(2 or fewer | p = 0.50) = 0.0547 = 1 in 18.3. Book "1 in 18": OK.
- Not in the book: both pass conditions together, using per-Short odds of 10% at 1M+, 15% at 500K-1M, 75% below: 0.028 = 1 in 36.
- Not in the book: P(2 or fewer at 500K | p = 0.25) = 0.53. A "fail" is about as likely as not if nothing changed.
- If the May-Jul rate (50% at 500K) is the baseline, P(5 or more) = 0.62. The book mentions the May-Jul rate in the "does NOT prove" line but not in the odds.

## 6. The three weakest points

1. **The core claim rests on titles and lengths. Nothing was watched.** "One act, told whole" is a reading. The one Wendy file is animated; Chris Story's biggest MJ Short is called "wordless"; at least 7 of its 49 MJ titles are about fans or photos. The test copies a build nobody has seen. Chapter 1 is graded B anyway. The book says this is its "biggest hole" (Part 7 item 1) but Page One and Part 4 write the conclusion as fact.
2. **The cross-channel evidence has many confounds and no inside-channel proof.** Channel size, audience, era (November collapse of Wendy, Music Media, Chris Story), the 1 Oct YouTube change, one model's labels, and a Wendy MJ group chosen by title (13 of 13). Inside Bolt nothing separates winners from losers; inside Hall of Game the stranger label runs backwards. Both reference channels (Chris Story 23%, Wendy 19% in Nov) are fading in the same weeks the test would run. The key variable (`watchable`) has no agreement figure. "Winners post one kind and judge by the batch" is not backed by any quote in `OWNER-INTERVIEWS.md`.
3. **The test cannot tell much at n = 10.** The pass bar compares day-7 results to matured base rates; the joint bar is 1 in 36 so a pass is strong but a "fail" (2 or fewer) is expected 53% of the time with no change; the control (Chris Story's own MJ Shorts) has no stated threshold; and the book leaves out the interview evidence against copying: Joe says "stall at ~30K views = copying niche leaders" (`OWNER-INTERVIEWS.md:106`), Bolt "does not watch competitors" (`:~20`), and vidIQ says about 100 Shorts to find a seed audience (`:121`) and "200+ Shorts before momentum" (`:120`).

## 7. What I could NOT check

- The blind labels themselves (I did not re-label titles). So "9 of 13 event-titled Shorts were one-off subjects" (ch. 1) and label counts such as "wound 31%" are checked only against `label_contrast2.md`, not against the titles.
- Whether Chris Story, Wendy, SLY or MJAR use narrator, captions or animation (nothing watched, no download allowed).
- Psychology references (Part 7 item 9, Part 8): no web.
- Digiday, TechCrunch, vidIQ, YouTube help pages (MONEY.md): only checked that the book matches the notes file, not the live pages.
- `FRAMEWORKS.md:44` and `MAGIC-FACTOR.md:12`: checked only through `OUR-BELIEFS.md` rows B40 and B11. That the 15 B40 winners are "all from the testimony lane" has no check.
- Frame sheets in `frames/`: images not opened; read `notes/FRAMES.md` only.
- That "Wendy's warm-emoji titles pile up in her weak October-November" (ch. 4): not tested.
- Parts 1.2, 1.3, 1.6, 5, ch. 2, 3, 7, 11, 12 were not assigned; I only read them where they shared numbers with assigned sections. 1.6 was spot-checked for item 8 only.
- Whether `the freshness search missed` the mall Shorts on 5 Sep (Part 4 worked example): `MJ-IDEAS.md:83` says the Shorts "run 3K-26K"; what the search covered is not recorded.
