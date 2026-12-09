# TEARDOWN: what separated the winning months from the falling months (AW Shorts, 9 Dec 2026)

Teardown session for the AW winner hunt. Research only: nothing was built. Every number comes from a file named next to it.
The tables come from `tools/teardown.py` (output in `work/tables.md`), `tools/blind_compare.py` and `tools/cells.py` (output in
`work/cells.md`). Each Short is listed by shape in `SHAPES-APPENDIX.md`.

## What was done
- **Data.**
  - Views: `aw_uploads_2026-12-09.json` (read 9 Dec); `aw-mj-viral-2026-12-02/api/uploads.json` (2 Dec, 18:38 UTC);
    `aw-theory-book-2026-12-05/tables/aw.tsv` (5 Dec, plus the UTC posting times).
  - No downloads, no Instagram, no API calls.
- **Definitions.**
  - A **hit** = 500K+ views on 9 Dec.
  - A **Short** = 180 s or less.
  - **Matured** = posted before 30 Nov (at least 10 days old). Younger Shorts are listed but never counted.
- **MJ lane.** 79 MJ Shorts in 2026, of which 76 are matured.
  - Apr-Jul: 44. Aug-Nov: 32.
  - "TRASHED His Only Peaceful Place" (`iKjiGOpAYtE`) is left out. No title or file says it is MJ.
- **Shapes.**
  - **My pass.** I tagged every MJ Short by story shape from its content note (BEATS.md Table C, winners-table.md,
    WINNERS.md). Where no file describes the content, the title alone decided. Each Short is also marked
    **first telling** (F) or **follow-up** (U) of an earlier 2026 AW Short, by the WINNERS.md § 3 rule, and flagged when **his
    child speaks on camera**.
  - **Blind check.** A second pass (Sonnet, views hidden; `work/blind_tags.tsv`) tagged the same Shorts.
    - Shape: agrees on 70 of 76 (72 of 76 counting its second choice).
    - First telling vs follow-up: agrees on 53 of 61.
    - Every table below gives both codings where they differ (`work/shape_crosswalk.tsv`).
- **Advisor.** Called before writing and again on the draft. What it changed is at the end.

## The answer in six lines
1. **The MJ lane halved:** Apr-Jul 22/44 hits (50 %) → Aug-Nov 8/32 (25 %), Sep-Nov 7/29 (24 %), Nov 2/11 (18 %). The hits also got
   smaller: 13 Shorts at 1M+ in Apr-Jul, 3 in Aug-Nov. The median hit fell from 1,499,395 to 641,994.
2. **First tellings held. Follow-ups collapsed.**
   - First tellings: 11/25 (44 %) → 5/12 (42 %).
   - Follow-ups of an earlier AW Short: 9/16 (56 %) → 3/19 (16 %). The blind pass says the same: 6/8 → 1/10, counting only
     the Shorts whose notes gave it no hint (§ 1d).
   - One qualifier on "first tellings held": within story shapes, first tellings went 10/13 → 5/8. The Apr-Jul total is pulled
     down by 12 thin, trivia or conspiracy first tellings that hit 1/12.
   - Meanwhile the share of MJ Shorts that were follow-ups rose from 16 of 44 to 19 of 32.
   - Counterfactual: if follow-ups had kept their Apr-Jul rate, Aug-Nov with its own mix works out to about 50 % (49-52 %,
     depending on which first-telling rate is used), so there is no fall. Mix alone (Apr-Jul mix, Aug-Nov rates) explains only
     about 4-5 points (≈ 29 % vs the actual 25 %).
3. **The best cell since August:** a first telling where his child speaks on camera, **5/7** (71 %). That is five kids-story
   Shorts and two biopic Shorts; n is small and the cell was found by looking.
   - Every other kind of MJ Short since August: **3/25** (12 %).
   - First tellings with no child on camera: 0/5.
4. **The outside-world and conflict shapes that carried Apr-Jul went to zero:** injustice, family conflict/exposé, conspiracy,
   Murray and other were 16/36 in Apr-Jul and 0/13 in Aug-Nov (blind 0/12). Most of those 13 were follow-ups or first tellings
   without his child.
5. **Length, cadence, posting hour and title emoji do not separate hits from misses inside Aug-Nov.** The titles did change a lot
   between July and November, but within the later period, titles with and without each feature hit at the same rate.
6. **SOP rule 1 finding (for Affan, not a proposal):** nothing in AW's own numbers shows multi-source Shorts getting more views.
   - One of the 8 MJ hits since August is confirmed blocked by rule 1(a): "Michael Jackson's Mother Refused To See His Body"
     (2,020,800, one source), the second biggest of the period.
   - The source counts are confounded with the first-telling + child cell.
   - Details in § 5.

---

## 1. Shapes

### 1a. MJ hit rate by month (`work/tables.md`)
| month | MJ Shorts | hits | rate | median views |
|---|---|---|---|---|
| Apr | 6 | 3 | 50 % | 477,398 |
| May | 11 | 4 | 36 % | 85,293 |
| Jun | 10 | 6 | 60 % | 644,681 |
| Jul | 17 | 9 | 53 % | 521,830 |
| Aug | 3 | 1 | 33 % | 11,228 |
| Sep | 8 | 2 | 25 % | 132,139 |
| Oct | 10 | 3 | 30 % | 166,325 |
| Nov | 11 | 2 | 18 % | 90,325 |

These match CALIBRATION.md and WINNERS.md (Jun 6/10, Jul 9/17, Sep 2/8, Oct 3/10, Nov 2/11).

**Size of the hits (MJ, matured):**

| period | hits | at 1M+ | median of the hits | median of all MJ Shorts | hits under 650K |
|---|---|---|---|---|---|
| Apr-Jul | 22/44 | 13 | 1,499,395 | 477,398 | 3 |
| Jun-Jul | 15/27 | 8 | 1,216,894 | 637,695 | |
| Aug-Nov | 8/32 | 3 | 641,994 | 123,099 | 5 |
| Sep-Nov | 7/29 | 3 | 647,041 | 126,000 | 4 |

### 1b. Hit rate per shape, the BRIEF's 9 shapes (MJ, matured)
My coding first, then the blind coding. Each Short, with views, is in `SHAPES-APPENDIX.md`.

| shape | Apr-Jul (mine) | Aug-Nov (mine) | Apr-Jul (blind) | Aug-Nov (blind) |
|---|---|---|---|---|
| 1 family grief / death aftermath | 2/3 | 2/6 | 1/2 | 2/6 |
| 2 family love 🥹 | 2/2 | 1/3 | 3/3 | 1/3 |
| 3 injustice / humiliation of MJ | 5/6 | 0/4 | 5/7 | 0/2 |
| 4 family conflict / exposé | 6/7 | 0/3 | 6/6 | 0/3 |
| 5 conspiracy / rumour | 0/2 | 0/4 | 0/2 | 0/3 |
| 6 Murray / the trial | 3/5 | 0/1 | 3/5 | 0/1 |
| 7 biopic / Jaafar | 2/3 | 1/3 | 2/3 | 1/3 |
| 8 his kids' own story | 0/0 | 4/7 | 0/0 | 4/8 |
| 9 other (thin sympathy, trivia, humour) | 2/16 | 0/1 | 2/16 | 0/3 |
| **MJ lane** | **22/44 (50 %)** | **8/32 (25 %)** | **22/44** | **8/32** |

Notes:
- **Shape 4 splits in two** in my coding:
  - abuse inside the family, told by the victim (La Toya, Janet, Joe's beatings): 4/5 in Apr-Jul, none made since;
  - feud / betrayal: 2/2 → 0/3.
- **Conspiracy / rumour never hit in 2026:** 0/6 across both periods.
- **The mix moved.** Aug-Nov made 7 kids Shorts (none in Apr-Jul) and 6 grief Shorts, and dropped thin sympathy (6 → 0) and
  trivia (10 → 1).
- **Sensitivity.** If "Son Saw His Dad AGAIN" is counted as love instead of biopic, love becomes 2/4 and biopic 0/2.

### 1c. Shapes grouped (MJ, matured; `work/tables.md` § Story groups)
| group | Apr-Jul | Aug-Nov | Sep-Nov |
|---|---|---|---|
| family wound or warmth (grief, love, abuse told by the victim, kids) | 8/10 | 7/16 | 6/15 |
| family conflict / exposé | 6/7 | 0/3 | 0/3 |
| outside world (injustice, Murray) | 8/11 | 0/5 | 0/5 |
| low-yield (conspiracy, thin sympathy, other) | 2/18 | 0/5 | 0/3 |
| biopic | 2/3 | 1/3 | 1/3 |

Abuse told by the victim sits in two rows: in family wound and in family conflict. The groups overlap, so the rows do not add up
to the lane.

### 1d. First telling vs follow-up: the split that explains the fall (`work/cells.md`)
| cell | Apr-Jul (mine / blind) | Aug-Nov (mine / blind) | Sep-Nov (mine) |
|---|---|---|---|
| first telling | 11/25 (44 %) / 10/28 (36 %) | 5/12 (42 %) / 6/14 (43 %) | 4/10 (40 %) |
| follow-up of an earlier AW Short | 9/16 (56 %) / 8/10 (80 %) | 3/19 (16 %) / 1/13 (8 %) | 3/18 (17 %) |
| his child speaks on camera | 0/1 | 6/12 (50 %) | 5/11 (45 %) |
| first telling + his child speaks | 0/0 | 5/7 (71 %) | 4/6 (67 %) |
| first telling, no child on camera | 11/25 (44 %) | 0/5 | 0/4 |
| family (grief, love, kids), first telling | 1/2 / 1/2 | 4/5 / 5/6 | 3/4 / 4/5 |
| family, follow-up | 3/3 / 1/1 | 3/11 (27 %) / 1/7 (14 %) | 3/11 |

- **The blind first-telling/follow-up column was not fully blind.** Five of its notes hinted at a follow-up: "told in May",
  "a week after FRAUD", "birthdays again", "BEST Dad storyline again", "BEST Dad replica". With those 5 removed:
  - follow-ups: Apr-Jul 6/8 (blind) → Aug-Nov 1/10;
  - first tellings: 10/28 → 6/14.

  The direction is the same. The blind shape column was not affected.
- WINNERS.md (aw-mj-viral) counted the same split on Aug-Nov independently: first telling 5/12 vs follow-up 3/17; first telling
  with his child speaking 5/7; without a child 0/5. My counts agree.
- **Every family first telling since August was a kids story.** Grief and love since August were all follow-ups.
- **Follow-up runs since August, in order (views on 9 Dec).** In each run, the later Shorts did worse:
  - death aftermath, 20-29 Oct: Mother Refused 2,020,800 → Found Out 599,060 → Kids Wouldn't Leave 188,460 → Dad Couldn't Save
    281,509 → Mother Still CRIES 108,332 → Told His Sister 120,198 (2 hits, then 4 misses);
  - "saw him again" / 🥹, 10-29 Nov: Son Saw 572,938 (first telling) → Siblings Saw AGAIN 218,359 → BEST Dad 647,041 → Daughter
    Said THIS 51,039 → Broke His Father's Cycle 33,480;
  - birthdays: BANNED His Own Birthdays 6,060,678 (5 Sep) → HATED His Own Birthday 144,191 (26 Oct);
  - Paris: Attempted S\*\*CIDE 1,539,350 (18 Oct) → ELECTROCUTED 34,779 (3 Nov).
- **Caution.** This is the strongest pattern in the data, but it rests on a judgment call (what counts as a follow-up). The two
  codings agree on 53 of 61 such calls and point the same way, also with the hinting notes removed.
- **Not used.** A "core shapes only" cut (leaving out conspiracy, thin sympathy and other) gives follow-ups 9/11 → 3/18. The
  advisor said not to use it, because it removes the Apr-Jul misses. The rubric uses the unfiltered 3/19.

### 1e. Hits that contradict their shape's average
- **Family conflict did hit, in July.** "Michael Jackson's FRAUD Sister?!" 666,590 and "Michael Jackson's Family United Against
  La Toya" 1,707,272 (both feud, 10 and 17 Jul). "Conrad Murray DESTROYED Jackson Family" 2,134,624 (Murray).
  - The three conflict Shorts since August all missed. Two were follow-ups: BETRAYED 21,356 and FIRED His Own Father 54,301. The
    third was a first telling without his child: JEALOUS 126,000.
  - So the files support a follow-up penalty more than a conflict-shape penalty.
- **Follow-ups that still hit (Aug-Nov):**
  - Mother Refused To See His Body, 2,020,800. WINNERS.md marks it a follow-up; it is Katherine at the morgue, five months
    after the May funeral Short "Parents AVOIDED His Casket" (4,867,978).
  - Found Out He Was Gone, 599,060, posted 2 days after it.
  - BEST Dad, 647,041.
- **First tellings with his child on camera that missed:**
  - SURPRISED Jaafar, 284,273: biopic, his son on camera;
  - FORCED To Mask His Kids, 77,508.
- **"Other" hits (Apr-Jul):** Funniest Story EVER 504,819; Most Controversial Opinion 660,621.

### 1f. HP and Speed, by shape (every 2026 Short; `work/tables.md` § Lanes)
| posted | lane | shape | sec | views 9 Dec | |
|---|---|---|---|---|---|
| 8 Jul | Speed | loss / heartbreak (Ronaldo) | 26 | 368,171 | miss |
| 22 Jul | Speed | journey | 28 | 44,124 | miss |
| 12 Nov | HP | someone else hated me (Radcliffe / Snape) | 44 | 37,368 | miss |
| 14 Nov | Speed | family conflict (mom) | 39 | 73,715 | miss |
| 17 Nov | HP | own verdict on own work (Oldman) | 32 | 1,333,263 | **HIT** |
| 25 Nov | HP | own verdict on own work (Radcliffe) | 31 | 150,280 | miss |
| 1 Dec | HP | own verdict on own work (Bonnie Wright) | 30 | 39,981 | too young (8 days) |
| 5 Dec | Speed | family conflict (mom) | 33 | 27,230 | too young |
| 8 Dec | HP | on-set blooper (Draco) | 49 | 25,958 | too young |

- **HP matured:** 1/3. Own verdict 1/2; someone else hated me 0/1.
- **Speed matured:** 0/3.
- Too small to give per-shape rates.

## 2. Length (seconds vs hit rate; `work/tables.md` § Length)
| seconds | MJ Apr-Jul | MJ Aug-Nov | all Shorts Jan-Jul | all Shorts Aug-Nov |
|---|---|---|---|---|
| 30 or less | 5/11 | 0/2 | 6/16 | 0/9 |
| 31-35 | 3/9 | 2/8 | 4/16 | 3/11 |
| 36-40 | 7/12 | 4/12 | 7/23 | 6/24 |
| 41-50 | 5/8 | 1/9 | 7/19 | 1/16 |
| 51-180 | 2/4 | 1/1 | 4/15 | 1/11 |

- **Median MJ length** hardly moved: 36 s (Apr-Jul) → 37 s (Aug-Nov). Median hit: 37.5 s and 37 s.
- **MJ Aug-Nov:** 40 s or less 6/22 (27 %); 41 s or more 2/10 (20 %). One Short either way would change it, so **no length
  effect in the MJ lane**.
- **All Shorts Aug-Nov:** 40 s or less 9/44; 41 s or more 2/27. That gap comes mostly from other lanes, which are longer and
  rarely hit. It is a lane effect, not a length effect.

## 3. Cadence (`work/tables.md` § Cadence, § Spacing)
| month | all Shorts / week | MJ Shorts / week | all-Shorts hit rate | MJ hit rate |
|---|---|---|---|---|
| Apr | 2.1 | 1.4 | 3/9 | 3/6 (50 %) |
| May | 4.1 | 2.5 | 4/18 | 4/11 (36 %) |
| Jun | 3.5 | 2.3 | 7/15 | 6/10 (60 %) |
| Jul | 6.1 | 3.8 | 9/27 | 9/17 (53 %) |
| Aug | 3.8 | 0.7 | 2/17 | 1/3 (33 %) |
| Sep | 3.0 | 1.9 | 3/13 | 2/8 (25 %) |
| Oct | 4.5 | 2.3 | 3/20 | 3/10 (30 %) |
| Nov | 4.9 | 2.6 | 3/21 | 2/11 (18 %) |

- **Volume did not drive it.** July had the most Shorts (6.1 a week, 3.8 MJ) and a 53 % MJ rate. November had fewer (4.9 and
  2.6) and 18 %.
- **Spacing does not separate hits in Aug-Nov:**
  - by MJ Shorts in the 7 days before: 0-1 → 3/12; 2 → 2/5; 3+ → 3/15;
  - by days since the last MJ Short: 0-1 → 0/5; 2-3 → 5/16; 4+ → 3/11.

  Apr-Jul had 4+ days at 9/13, but Aug-Nov had 3/11, so that does not hold across periods either.
- **One related measure from another file does show a gap.** In the theory book, a Short in the same lane as most of the 10
  before it hit 2/32 (6 %) in Aug-28 Nov, against 9/38 (24 %) when it was not (`aw-theory-book-2026-12-05/tables/aw_lane_runs.md`).
  Its lanes come from title keywords and do not match mine; my MJ-only spacing shows no such effect. **Unresolved, so no
  adjustment.**
- **Plans vs what was posted:**
  - Plans: two Shorts a day (`X:\Claude Projects\Abundance Wisdom\HANDOFF-NOV3.md:30`); three a day from 23 Nov (`HUB.md:1656`,
    `WEEK-PLAN.md:26`).
  - Posted (uploads file): 4.5 a week in Oct, 4.9 a week in Nov.

## 4. Age effect
**Growth from 2 Dec to 9 Dec, by age on 2 Dec** (every Short with both reads; `work/tables.md` § Age effect):

| age (days) | n | median growth in the week | largest |
|---|---|---|---|
| 0-7 | 6 | 22.9 % | Warren Buffett Reunites, 1,216 → 16,060 |
| 8-14 | 3 | 0.47 % | FIRED His Own Father, 53,765 → 54,301 |
| 15-30 | 13 | 0.32 % | Gary Oldman MEDIOCRE, 1,001,992 → 1,333,263 (+33 %) |
| 31-60 | 20 | 0.14 % | Dad Couldn't Save Him, 275,576 → 281,509 |
| 61-120 | 29 | 0.09 % | Drug Addiction REVEALED, 11,143 → 11,228 |
| 121-400 | 93 | 0.02 % | Tommy Mottola, 102,450 → 103,552 |

- **No Short crossed 500K in that week.**
- **November's misses are final.** Every November Short posted 1-20 Nov and under 500K grew 1.1 % or less in the week.
  - The biggest MJ one: Siblings Saw Him AGAIN, 218,359 (+0.1 %).
  - Those posted 24-29 Nov are still moving but would need 3x to 15x to reach the line: Radcliffe HATED 150,280 (+8.4 %),
    NickEh30 145,794 (+56.5 %), Daughter Said THIS 51,039 (+20.3 %), Broke His Father's Cycle 33,480 (+18.8 %).
- **Late crossers exist, so judge a Short at day 30, not day 7** (`X:\Claude Projects\Abundance Wisdom\RESULTS.md`):
  - Kids Didn't Know Their MOM: 448.2K at day 8, 487,388 at about day 15, 523,319 at about day 30.
  - NO Idea How Famous: 442.4K at day 11, 566,380 now.
  - So 2 of the 8 Aug-Nov MJ hits were still under the line at day 11-15.
- **A fair same-age comparison can only be bounded.**
  - The files have no early reads for the Jun-Jul Shorts.
  - A typical Short grows about 0.1 % a week after day 30, but a hit can keep growing.
    - Kids MOM went from 523,319 at day 30 to 636,947 now (+22 %).
    - BANNED went from 3.6M at day 20 to 6,060,678 (+68 %).
  - **Bound with MOM's +22 %:** any Apr-Jul hit under 610K might have sat under 500K at day 30. Those are Funniest Story
    504,819 and Murray Blamed 521,830, which leaves Apr-Jul at 20/44 (45 %). ALWAYS Innocent 637,695 / 1.22 ≈ 523K is still a hit.
    The worst case, counting the three closest hits as misses, is 19/44 (43 %).
  - **Bound with BANNED's +68 %** (an extreme): 8 Apr-Jul hits sit under 840K. Even counting all 8 as misses leaves 14/44 (32 %).
  - **Sep-Nov is final either way:** its biggest MJ miss, 281,509, is far under 500K / 1.22 ≈ 410K.
  - Both bounds stay above Sep-Nov's 7/29 (24 %). **Age does not explain the fall.**
- **View counting changed in September, and it works against the fall being an artefact.** YouTube changed how Shorts views
  are counted around 5-9 Sep ("recent counts may be higher"; `X:\Claude Projects\Abundance Wisdom\FINDINGS.md:330`, `:100`). If
  anything, that inflates the later Shorts, so the measured fall is a floor.

## 5. What changed between July and November (facts with files)
**The timing first. Split the MJ lane at 14 Sep, the day the division of labour was agreed:**

| period | MJ hits | first telling + his child on camera | every other MJ Short | follow-ups |
|---|---|---|---|---|
| 1 Aug-13 Sep | 3/7 | 3/4 | 0/3 | 0/2 |
| 14 Sep-29 Nov | 5/25 | 2/3 | 3/22 | 3/17 |

- **The lane rate does drop at 14 Sep:** 3/7 → 5/25. So the production change cannot be cleared on timing alone.
- **But inside each cell, nothing fell.**
  - First telling + child: 3/4 → 2/3.
  - Every other Short: 0/3 → 3/22.
- **What changed at 14 Sep is the mix:** 4 of 7 Shorts were first tellings with his child before, 3 of 25 after.
  - The ideas, angles and beats were the creator's side of the 14 Sep split (`PLAYBOOK.md:6-17`).
  - So the measured change is which stories were made, not how they were made.
  - The samples are small (7 and 25), so this is a reading, not a proof.
- **The later production steps did not move the rate either.** Head lock was first scripted on 23 Sep, the first Short was
  built in code on 20 Oct, and the house template arrived on 12 Nov. The rate was 1/6 in 14 Sep-19 Oct, then 4/19 from 20 Oct
  to 29 Nov, and that later stretch includes the code-built 2,020,800 hit.

| what | July | November | file |
|---|---|---|---|
| who made it, from what | no job folders; maker and sources not documented for most Apr-Jul MJ rows | Claude raw cut → Affan re-cut → code finish, with job folders | `aw-mj-viral-2026-12-02/winners-table.md` (caveats); `presets/youtube-shorts/abundance-wisdom/PLAYBOOK.md:6-17` (division of labour, 14 Sep) |
| head lock | not documented | first scripted 23 Sep; in code from 20 Oct | `LESSONS.md:772`, `LESSONS.md:1059` |
| code pipeline | none | first full code build 20 Oct: "Mother Refused To See His Body", posted 20 Oct 23:11 UTC, **2,020,800 (a hit)**; house template `projects/mj-son-step-outside/` from 12 Nov | `LESSONS.md:1053`; `projects/katherine-day-michael-died/RUN.md`; `aw.tsv`; `HUB.md:17-18` |
| does the builder separate hits? | n/a | no: Affan re-cut most Oct-Nov MJ Shorts, hits and misses alike (Paris birthday, Joe, Mother CRIES, ELECTROCUTED, BETRAYED, Burnt Hair, JEALOUS, Siblings Saw…) | the job RUN.md files |
| captions | not documented | "Revised Light pop" preset; green, then a colour-mix rule; labels low; CapCut morph pass made part of every AW Short (2 Dec) | `LESSONS.md:423`, `LESSONS.md:12` |
| other look changes | not documented | subscribe prompts from 3 Nov (end screen off 4 Nov); stacked splits and cutaways from 12 Nov; mostly 30 fps from late Oct to 7 Nov, then 60 | `presets/youtube-shorts/abundance-wisdom/README.md` § 12-13, `LESSONS.md` |
| titles: two emoji | 30 of 44 Apr-Jul MJ titles | 8 of 32 Aug-Nov | `work/tables.md` § Title features |
| titles: 😭 or 😢 | 19 of 44 | 4 of 32 | same |
| titles: 💔 as the only emoji | 2 of 44 | 17 of 32 (Oct: 8 of 10) | same |
| titles: start with Why / How / What | 3 of 44 | 11 of 32 | same |
| titles: median length | 39 characters | 42.5 characters | same |
| length | median 36 s | median 37 s | `work/tables.md` § Length |
| posting hour (UTC, median) | Jun 15, Jul 14 | Oct 14.5, Nov 12 | `aw.tsv`; no file sets a posting hour |
| cadence | 6.1 Shorts a week (3.8 MJ) | 4.9 a week (2.6 MJ) | uploads file |
| follow-up share | 16 of 44 MJ Shorts | 19 of 32 | § 1d |
| Fair Use text in the description | no start date in the files | still on the descriptions until the SOP | `HUB.md:152` |
| YouTube | | view counting changed about 5-9 Sep; Shorts recommendations changed 1 Oct ("prioritize original content") | `Abundance Wisdom\FINDINGS.md:330`; `research/aw-strategy-2026-11-10.md:42-43` |

**Title features, Aug-Nov only, with vs without:**
- two emoji: 2/8 vs 6/24;
- 💔 only: 4/17 vs 4/15;
- Why/How/What: 3/11 vs 5/21.

None separates hits from misses. The title style changed, but these data cannot show it caused anything.

**Posting hour:** no bucket holds up across both periods.
- In Apr-Jul, 00-05 UTC went 4/4. In Aug-Nov the same bucket went 0/4.
- Weekday is noise too (n = 3-10 per day).

**The 1 Oct change.** The strategy file found "no extra drop outside the death lane" after 1 Oct
(`research/aw-strategy-2026-11-10.md:66-67`). The fall also began in August, before that date.

### SOP rule 1: a finding for Affan
**Rule 1** (SOP.md, 9 Dec): no single source at 80 %+ of the dialogue, and at least 2 people on camera.
**Its stated reasons** are YouTube's 1 Oct Shorts change and YPP reused-content flags. Views cannot measure YPP risk, so this
is only half the picture. I am not proposing to break the rule.

The view numbers, plainly:

**MJ Aug-Nov hits by number of source files** (counts from the job files; `source_share.py` re-run on spot checks):

| sources | hits | the Shorts |
|---|---|---|
| 1-2 | 3/6 | Mother Refused (1, hit); Son Saw (78.7 % / 21.3 %, hit); S\*\*CIDE (2 reels, hit); ELECTROCUTED (65.5 / 34.5, one speaker); Mask; SURPRISED Jaafar |
| 3 | 2/7 | BANNED and Kids MOM hit; DISRESPECTFUL, Lisa Marie, BETRAYED, Skin, Kids Wouldn't Leave missed |
| 4+ | 3/12 | NO Idea, Found Out, BEST Dad hit; AFRAID, Told Sister, CRIES, Burnt Hair, FIRED, Daughter Said THIS, Broke Cycle, GANGSTER, Siblings Saw missed |
| unknown | 0/7 | |

- **More sources did not mean more views.** The most stitched Shorts (6-7+ files) went 1/5: BEST Dad hit; FIRED, Daughter Said
  THIS, Broke Cycle and CRIES missed. They were also follow-ups, so the two can't be told apart.
- **Mother Refused, 2,020,800, is one source:** `raw/katherine-60min.mp4`, Katherine on 60 Minutes Australia, 2013. It was
  posted after 1 Oct and fails rule 1(a).
- **Son Saw His Dad AGAIN, 572,938, passes by 1.3 points:** 78.7 % one source.
- **Jun-Jul hits the rules would have blocked:**
  - rule 1(a): Never Hit His Kids, 651,667 (Bashir 2003 part 3 only);
  - rule 3, which bans audio-only clips: Joe LOVED, 736,232, and FINAL CALL, 688,863. Both use Michael's voicemail.
  - Sources for the other Jun-Jul hits are not in the files.
- **Plainly:** AW's own numbers show no view gain from more sources.
  - One of the 8 Aug-Nov MJ hits is confirmed blocked by rule 1(a): Mother Refused.
  - The 1-2 source group is confounded: 4 of its 6 Shorts are first tellings with his child.
  - The source share was not measured for every Short, and rule 1(b) (2 people on camera) was not checked Short by Short.
  - So this is not proof that rule 1 costs hits. It is proof that the files give it no view support.
  - Whether the YPP and reuse protection is worth Mother Refused-type Shorts is Affan's call.

## 6. Peers: is it only the topic?
Rates of 1M+ (not 500K+) by month, matured Shorts (`aw-theory-book-2026-12-05/tables/monthly_rates.md`):

- **The fall is not across the board:**
  - falling: chrisstory 62 % Jun → 23 % Nov; musicmedia 71 % → 31 %; wendy 82 % → 19 % (Nov); sly 16 % → 10 %;
  - flat or rising: hallofgame 57 % → 60 %; ilovebasketball 76 % → 75 %; bzclips 14 % → 66 %; peakz 23 % → 54 %.
- **MJ still makes 1M+ Shorts elsewhere.** chrisstory's MJ-titled Shorts ran 8/8 in Jun, 6/8 in Jul, 5/9 in Aug, 7/10 in Sep,
  3/5 in Oct and 4/7 in Nov. So the MJ topic did not die. AW's MJ-titled Shorts at 1M+ ran 3/10 (Jun) → 0/10 (Nov).
- **Some platform-wide drop in Oct-Nov can't be ruled out:** several big peers fell then too.

---

## 7. Rubric (paste into CALIBRATION.md)
- **Anchor.** Every p is on Aug-Nov or Sep-Nov, never Apr-Jul. The lane does not run at the Apr-Jul rate any more.
- **Small cells are shrunk** toward the lane base with 4 pseudo-Shorts at 24 %: p = (hits + 0.96) / (n + 4). That weight is my
  choice, not a measurement. The raw rate is shown next to it.
- **The three MJ cells split the lane.** First telling with his child on camera, first telling without, and follow-up together
  cover all 32 Aug-Nov MJ Shorts (plus one unsure call). Weighted, they come back to about 22 %, which is the base.

| cell | measured: Aug-Nov (mine / blind) | Sep-Nov | shrunk | **proposed p** | n | replaces in CALIBRATION.md |
|---|---|---|---|---|---|---|
| **MJ lane base** | 8/32 (25 %) | 7/29 (24 %); Nov 2/11 | | **24 %** | 29 | base 20 % |
| MJ: first telling **and his child speaks on camera** (since Aug: 5 kids stories + 2 biopic) | 5/7 (71 %) / 5/7 | 4/6 | 54 % | **50 %** | 7 | the +5 "family + grief or love" (grief and love since Aug were all follow-ups, 3/9) |
| MJ: first telling, **no child on camera** (since Aug: 3 conspiracy, Burnt Hair, JEALOUS; **no family first telling without a child has been made since Aug, so that case is untested**) | 0/5 / — | 0/4 | 11 % | **10 %** | 5 | |
| MJ: **follow-up** of an earlier AW Short (any shape) | 3/19 (16 %) / 1/13 (8 %) | 3/18 | 17 % | **15 %** | 19 | the −8 "already told" and the −5 conflict penalty |
| MJ: injustice, conflict, conspiracy, Murray, other (any telling) | 0/13 / 0/12 | 0/11 | 6 % | (inside the 10 % / 15 % cells) | 13 | the −10 conspiracy (conspiracy is 0/6 in all of 2026) |
| MJ: biopic / Jaafar | 1/3 | 1/3 | 28 % | **use the F/U cells** | 3 | |
| HP | 1/3 (Oldman 1,333,263; Snape 37,368; Radcliffe HATED 150,280) | 1/3 | | **15 %** (keep) | 3 | "1 of 4" counted Bonnie (8 days old, 39,981) |
| HP: the famous face's own verdict on their own work | 1/2 (Oldman hit, Radcliffe HATED missed; Bonnie, too young, at 39,981) | | | hub judgment | 2 | |
| Speed | 2026: 0/3 (Ronaldo loss 368,171; World Cup 44,124; mom KICKED 73,715) | 0/1 | | **10 %** (keep) | 3 | |
| Test slot / other lanes | 2/35 (6 %) | 1/21 (5 %); 1/18 without the 3 GTA Shorts | | **5 %** | 21 | 6 % |
| Length | MJ: 40 s or less 6/22; 41 s+ 2/10 | | | **no adjustment** | 32 | |
| Cadence / spacing | MJ in prior 7 days: 0-1 → 3/12; 3+ → 3/15 | | | **no adjustment** | 32 | |
| Title emoji / form | two emoji 2/8 vs 6/24; 💔-only 4/17 vs 4/15 | | | **no adjustment** | 32 | |
| Posting hour | no bucket holds across periods | | | **no adjustment** | 32 | |

**Not measured here** (the hub's judgment stays on top of the cell p):
- outside telling at 1M+ (+5 / +8);
- first-party HD (+3);
- soft face (−5).

**Batch math is unchanged:** 1 − Π(1 − p). The CALIBRATION caveat applies with more force to the 50 % cell:
- its n is 7;
- it was found after looking at the data;
- picks in one lane rise and fall together.

So the hub should not plan a batch on two such picks alone. Four follow-ups at 15 % give 48 %.

---

## What the advisor changed
- **First call (before writing).**
  - Build pooled cells (family × first telling / follow-up) instead of additive shape adjustments.
  - Run a blind, views-hidden coding pass and report agreement.
  - Crosswalk my shape codes onto the BRIEF's 9 shapes.
  - Bound the age effect instead of claiming a same-age comparison the files can't support.
  - Count rule 1 sources Short by Short.
  - Use the unfiltered 5/12 vs 3/19 and leave the "core shapes only" cut out of the rubric.
  - Explain CALIBRATION's HP 1/4 (Bonnie too young) and other 1/18 vs 1/21 (GTA).
  - Anchor every p on Aug-Nov or Sep-Nov.
- **Second call (on this draft).**
  - Split the MJ lane at 14 Sep. Section 5 had said no production change lines up with the drop; the split shows the lane
    rate does drop there (3/7 → 5/25), while each cell holds, so the change is in the mix.
  - Found that 5 notes given to the blind pass hinted at a follow-up, and recounted without them.
  - Labelled the rubric cells by what is in them. The no-child cell holds no family Short.
  - Took the "two 50 % picks" batch example out.
  - Tightened the rule 1 line to what was counted.
  - Fixed the age bound with RESULTS.md's late growth for hits (+22 % / +68 %).
  - Added the HP and Speed shape table.
  - Added the within-story-shape qualifier on first tellings (10/13 → 5/8).
  - Noted the overlap in the § 1c groups.

## Addendum (9 Dec, hub question): the best cell's 7 members, by date

Cell: MJ, first telling, his child speaks on camera, Aug-Nov. Views on 9 Dec, from `work/tagged_shorts.tsv`. The child is
from the tag note, plus `X:\Claude Projects\Abundance Wisdom\MASKS-CUT.md:15` for Mask.

| posted (UTC) | title | views 9 Dec | 500K+ | child |
|---|---|---|---|---|
| 15 Aug | Michael Jackson's Daughter Had NO Idea How Famous He Was | 566,380 | hit | Paris |
| 5 Sep | Michael Jackson BANNED His Own Birthdays | 6,060,678 | hit | Paris |
| 7 Sep | Michael Jackson's Son SURPRISED Jaafar Jackson | 284,273 | miss | Prince |
| 12 Sep | Why Michael Jackson's Kids Didn't Know Their MOM | 636,947 | hit | Paris |
| 29 Sep | Michael Jackson Was FORCED To Mask His Kids | 77,508 | miss | Paris |
| 18 Oct | Why Michael Jackson's Daughter Attempted S\*\*CIDE | 1,539,350 | hit | Paris |
| 10 Nov | Michael Jackson's Son Saw His Dad AGAIN | 572,938 | hit | Prince |

**Does the rate hold in Oct-Nov alone? Yes, but on 2 Shorts.**
- Aug-Sep: 3/5. Oct-Nov: **2/2**. Both misses are early (7 and 29 Sep), not recent.
- 2/2 shrunk is 49 %, the same as the rubric's 50 %, and it rests on 2 Shorts.

**Thin spots:**
- Only 2 members since 1 Oct, and **none since 10 Nov**.
- At **1M+** the cell is **2/7** (BANNED, S\*\*CIDE).
- Two of the five hits sit within 15 % of the 500K line (566K, 573K), and a third is at 637K.
- By child, first tellings only: Paris 4/5, Prince 1/2.

**The child alone does not carry it.** Follow-ups with his child on camera went **1/5** in Aug-Nov:
- hit: BEST Dad 647K;
- misses: Skin 128K, HATED Birthday 144K, ELECTROCUTED 35K, Daughter Said THIS 51K.
