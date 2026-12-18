# vidIQ test: the result (AW hub test, 18 Dec 2026)

**Verdict: no separation.** vidIQ's outlier data did not tell AW's 10 biggest Shorts from its 10 worst. Both frozen rules scored at or below a coin flip: Rule A 10/20, Rule B 9/20. The best any exploratory measure reached was 13/20, and shuffled labels reach that 66-79 % of the time. A blind same-story check, run afterwards at no credit cost, also scored 9/20: same-story 1M+ tellings existed for 1 winner and 2 flops.

**Recommendation: drop vidIQ outliers as a pre-post filter for AW.** Don't spend the remaining 70 credits on the next 10 pitches with this method.

Sample and method: [SAMPLE.md](SAMPLE.md), frozen before the first call. Raw results: `raw/vidiq/<id>.md` (the tool's text) and `.json` (parsed). Scoring: `analyze.py` → `analysis.json` (re-run: `python -I analyze.py` in this folder).

**Spend:** 20 `vidiq_outliers` calls × 5 = 100 credits. Balance 170 → 70, checked with `vidiq_balance` before and after; 70 left until the 17 Jan 2027 renewal. No other paid vidIQ tool was called, and no call was retried. Affan's two-stage budget (60 credits, then 40 only on a hint of a difference) reached this session after all 20 calls had already run under the original brief's 100-credit cap, so it could not be applied. The blind same-story check reused the saved results and cost 0 credits. The YouTube API cost 15 units under the label `aw-vidiq18`, per `yt_api_log.jsonl`: 14 for the uploads list and 1 for the 20 descriptions. There were 0 searches. SAMPLE.md's "15 units" is that same total.

## The 20, scored

"Earlier" means published on a day before our Short's day and not on AW's channel. Every view and breakout figure is vidIQ's number today, 18 Dec.

| # | | Short | Posted | Views | Earlier results | Best breakout | Median breakout | Best earlier views | Earlier 1M+ | 1M+ in last 90 d |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | W | MJ Banned His Own Birthdays | 09-05 | 6.1M | 33 | 234× | 5.6× | 15.6M | 8 | 3 |
| 2 | W | Oldman: Sirius Mediocre | 11-17 | 2.4M | 39 | 5,890× | 9.6× | 7.9M | 6 | 4 |
| 3 | W | Only Time MJ Swore | 12-11 | 2.1M | 46 | 387× | 7.3× | 19.2M | 15 | 1 |
| 4 | W | MJ's Mother Refused To See His Body | 10-20 | 2.0M | 38 | 680× | 8.6× | 4.7M | 5 | 1 |
| 5 | W | Why MJ Built Neverland | 12-08 | 2.0M | 43 | 2,378× | 10.0× | 56.0M | 5 | 2 |
| 6 | W | Paris Jackson suicide attempt | 10-18 | 1.5M | 39 | 70× | 8.1× | 3.2M | 6 | 6 |
| 7 | W | MJ Became The Best Dad | 11-16 | 1.3M | 43 | 393× | 6.1× | 23.9M | 16 | 7 |
| 8 | W | Nick Walker Humiliated Before His Win | 09-30 | 645K | 30 | 467× | 11.0× | 826K | 0 | 0 |
| 9 | W | MJ's Kids Didn't Know Their Mom | 09-12 | 640K | 33 | 466× | 8.3× | 2.0M | 3 | 2 |
| 10 | W | How MJ's Family Found Out | 10-22 | 601K | 42 | 521× | 7.9× | 5.5M | 7 | 3 |
| 11 | F | The Police Did THIS To MJ | 09-24 | 13K | 37 | 879× | 12.0× | 56.0M | 6 | 2 |
| 12 | F | MJ's Marriage To Lisa Marie Fake? | 09-21 | 18K | 26 | 3,110× | 6.3× | 4.3M | 5 | 1 |
| 13 | F | MJ's Sister Betrayed Him | 11-05 | 22K | 44 | 3,001× | 11.0× | 18.5M | 11 | 3 |
| 14 | F | MJ's Doctor Accuses Him Of Suicide? | 10-31 | 29K | 39 | 158× | 8.7× | 3.2M | 3 | 0 |
| 15 | F | MJ Broke His Father's Cycle | 11-29 | 35K | 41 | 447× | 8.3× | 12.4M | 9 | 2 |
| 16 | F | Paris Jackson Electrocuted | 11-03 | 36K | 44 | 392× | 7.2× | 4.3M | 7 | 6 |
| 17 | F | The Tour MJ Never Played | 12-04 | 36K | 43 | 454× | 5.4× | 19.3M | 18 | 2 |
| 18 | F | Why MJ Fired His Own Father | 11-20 | 56K | 43 | 2,099× | 9.9× | 12.4M | 10 | 2 |
| 19 | F | Radcliffe Thought Snape Hated Him | 11-12 | 38K | 36 | 759× | 8.2× | 35.7M | 10 | 3 |
| 20 | F | Eminem Homeless When Hailie Was Born | 09-26 | 10K | 36 | 374× | 8.1× | 33.0M | 4 | 0 |
| | | **Median, winners** | | | 39 | 466.5× | 8.2× | 6.7M | 6 | |
| | | **Median, flops** | | | 40 | 606.5× | 8.3× | 15.5M | 8 | |

Each call returned 43-50 results, dated from Dec 2025 to Dec 2026. None came from AW's own channel.

## The two frozen rules

| Rule (fixed in SAMPLE.md) | Right | Chance of doing as well with random labels |
|---|---|---|
| **A**: best earlier breakout above the median of the 20 (466.5×) → winner | **10/20**: 5 winners and 5 flops right | 68 % |
| **B**: any earlier result at 1M+ views → winner | **9/20**: 19 of 20 Shorts have one. The single "flop" call is Nick Walker, a winner | 100 % |
| A, last 90 days only (median 212.5×) | 12/20 | 33 % |
| B, last 90 days only (17 of 20 have one) | 11/20 | 50 % |

The chance figures come from 10,000 random relabellings of the same 20 Shorts.

## Exploratory checks (not frozen, so each is judged against its own shuffle)

The best free cut-off on any of the measures below gets 11-13 of 20 right. Random labels give a cut-off at least as good 66-100 % of the time.

The measures:
- the number of earlier results;
- the best and median breakout scores;
- the best earlier views;
- the count of 1M+ results;
- the 90-day versions of these;
- the same measures kept to results whose title names the Short's subject, a mechanical filter.

Where there is a lean, it points the wrong way, though it is not significant. The flops had **bigger** earlier outliers: median best earlier views 15.5M vs 6.7M, and median count of 1M+ results 8 vs 6.

**Did the keywords collapse into one "Michael Jackson" search?** No. The 16 MJ calls returned 750 results, 643 of them distinct; only 83 videos showed up in more than one call, and none in more than 5 calls. Two calls share 1.1 videos on average. Each keyword pulled its own neighbourhood, but per the blind check below, that neighbourhood was mostly the person, not the story.

## Blind same-story check (added after the frozen rules)

The advisor flagged that Rule B saturated: 19 of 20 Shorts had some 1M+ result, so B never tested CALIBRATION's one measured lift, a **same-story** 1M+ telling (6/15 vs 2/14 in hindsight). This was checked from the saved results, at no credit cost:
- Two Sonnet judges worked separately. Each saw only the 20 keywords and every earlier result title, under codes and in shuffled order.
- They saw no winner/flop labels, no AW views and no view counts.
- Each judge marked the titles that tell the same specific event.
- The rule was fixed in `blind_score.py` before either judgment was read.
- Inputs and outputs are in `blind/`.

| | Winners | Flops |
|---|---|---|
| Any earlier same-story result, both judges agree | 4 of 10 | 5 of 10 |
| Earlier same-story result at 1M+ | 1 of 10 | 2 of 10 |

**Rule C, a same-story 1M+ telling existed before the post → winner: 9/20.** Random labels do as well 89 % of the time. The judges agreed on 37 of the 41 titles either one flagged.

The three Shorts with a same-story 1M+ telling:
- **winner**, MJ Became The Best Dad: "Why Michael Jackson Was The Best Father", 23.9M;
- **flop**, MJ's Sister Betrayed Him: "LaToya Jackson Really Did MICHAEL Dirty", 2.9M;
- **flop**, Why MJ Fired His Own Father: "MJ Fired His Own Dad", 2.8M.

The best free cut-off on the count or views of same-story results gets 11-12/20, which random labels match 92-100 % of the time.

## Why it fails for AW

1. **Its 1M+ hits are mostly lane neighbours, not the story.** 19 of 20 Shorts had an earlier 1M+ result, but only 3 of 20 had a same-story one. Examples of each Short's single biggest hit (`analysis.json`, `top_1m`):
   - Prince's birthdays (15.6M) for "MJ banned his birthdays";
   - "Why Michael Jackson Stopped Security" (56M) for the police flop;
   - a doctor explaining shock therapy (4.3M) for Paris's shock therapy.
2. **Even the same-story hits it does find don't separate.** Flops had them as often as winners: 5 vs 4 at any views, 2 vs 1 at 1M+.
3. **It misses most same-story tellings for our winners.** 6 of 10 winners have no same-story result at all in vidIQ's 50. vidIQ can't confirm a story was proven before, so it can't stand in for that check.

   This test does not disprove CALIBRATION's lift. It only shows that vidIQ's outlier search doesn't measure it.
4. **Breakout scores don't separate.** Medians are 8.2× for winners and 8.3× for flops. The extremes come from tiny channels. Some are on-topic: the 3,110× is "Michael Jackson and Lisa Marie Presley: A Revealing Marriage Story" (3.1M), and it sits on a flop.

## Biases, and which way each pushes

- **Views and breakout are today's, not as of our post date.** This inflates every result that kept growing after our Short, which should have made a real signal easier to see. None appeared.
- **Keywords were written knowing the outcome**, but frozen before any result came in. The rule was the same for all 20 (person + event, plain words).
- **Matching is on titles only.** vidIQ says its content search covers only the last 3 months, so older stories are matched on title words alone. The Paris suicide-attempt call alone lacked that note.
- **Dates are day-precise only.** A result posted the same day as our Short is excluded as not earlier.
- **Winners are older by about 2 weeks** (median post date 21 Oct vs 4 Nov). The number of earlier results came out level anyway: 39 vs 40.
- **Nick Walker news timing.** 45 of its 48 result titles are 2026 Mr. Olympia coverage, and 28 were posted 25-29 Sep, in the days just before our 30 Sep Short. It is the only Short with no earlier 1M+ result.
- **Coverage.** We only see the top 50 that vidIQ returns, which may miss a same-story original. AW's own channel came up 0 times in all 20 calls, even for keywords that are near-copies of our own winners' titles, so the index clearly misses some channels.
- **Age at the 7-day line.** Only Time MJ Swore was posted 11 Dec 04:00 UTC. Its views were read in the 18 Dec pull, so it was about 7 days old, right at the rule's edge. It already has 2.1M, so its group would not change.
- **Small sample.** 10 vs 10 can only detect a big gap. "No separation" means there is no strong signal, not proof that a weak one is absent. With a weak signal, a 10-pitch forward test would not detect it either.

## One-line recommendation

**Drop vidIQ outliers for AW picks.** It finds 1M+ hits around every famous person, winners and flops alike. The few same-story tellings it surfaces sit on flops as often as on winners. A forward test on 10 pitches would cost 50 more credits to chase a signal that 20 Shorts didn't show.
