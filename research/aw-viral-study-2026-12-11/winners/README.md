# Lane: our own winners, watched (aw-study-winners, 11 Dec 2026)

> **▶ STATUS (resume here), 11 Dec 17:45 PKT: DONE, downloads ON HOLD by the hub.** 74 Shorts watched, 73 tagged blind; report `WINNERS-WATCHED.md`,
> table `WINNERS-TABLE.tsv`. The opening test (bottom of this file) waits until the hub says resume.

## When the hub resumes the opening test
**Already here, not watched or tagged:** Police HUMILIATED (`CDLI_ff2AQc`), Rumor BROKE (`1Xpr2Lc1FfM`), MrBeast Knew It (`oDNWD8cfr4Q`).

**Download only these 6** (picked by one rule, not by guessing the result: Michael winners, no note of how they open; biggest first):
1. Jaafar On His Uncle's Moonwalk, 2.63M, `K9EVU1xwyv8`
2. Nephew On Remaking Thriller, 1.52M, `-7mDkjhQqPs`
3. MTV Humiliated MJ To Tears, 1.47M, `DVp1dcrtClk`
4. Why MJ Never Hit His Kids, 652K, `OJvwtaDtezE`
5. MJ Was ALWAYS Innocent, 638K, `M0AyiRBU_E8`
6. Murray Blamed MJ's Addiction, 522K, `LM3_gboKx1Q`

Funniest MJ Story (505K, `9rbVcBa8PDc`) fits the rule too, but it was never in the 16 allowed downloads. If only 4 fit, take the first 4. **Skip the other 6:** Parents AVOIDED and Joe LOVED (older notes already say how they open), KSI, Jelly Roll, Hacker / MrBeast,
MrBeast Found Chandler (not Michael, and we have few non-Michael winners to compare).

**Count:** Police HUMILIATED plus these 6 = 7 unseen Michael winners. The line set beforehand was 35 %, so **3 of 7 or more keeps the lead alive, 2 or fewer drops
it.** With 7 Shorts a pass is still weak proof. Report Rumor BROKE and MrBeast separately.

**Steps:** delete `pulls/STOP` (hub only) → `bash work/pull_resume.sh` in the background → `work/sample.py`, `work/extract.py`, `work/asr.py` → tag the openings blind
with `blind/open/GUIDE.md`, shuffled with some misses → `work/open_test.py`.

## What is on disk
- `MASTERS-ON-DISK.json`: 115 of our 2026 Shorts matched to a file on this PC by picture + length (mostly
  `E:/Shorts/Abudance Wisdom Shorts Exports/Final Renders/`). 21 of the 39 winners have a master; a 22nd (CRUEL Father) is an older YouTube copy.
- `work/sample.json`: the fixed sample with blind codes (S01...). `frames/<code>/`: sheets, cuts, words. `work/growth_api.json`: every dated
  view read of our Shorts found in the saved API answers.

## The sample (fixed BEFORE watching, so no cherry-picking)
- **MJ late (census):** every MJ Short posted 1 Aug - 29 Nov 2026: 8 winners, 24 losers. All 32 on disk.
- **MJ early:** Apr - Jul 2026: 22 winners (12 on disk, 9-10 pulled) and every loser that is on disk (14 of 22).
- **Other people:** all 9 winners (3 on disk, 6 pulled) and 12 losers picked by the closest match (same person, then same kind of story).
- **Neverland** (8 Dec): climbing, not a winner; compared, never counted.
- Winner = 500K+ public views on 9 Dec 2026.

## What is tagged per Short (two taggers: me, seeing the views; Sonnet agents, blind: codes only)
first frame · first words · what the first 3 s do (question / accusation / confession-claim / scene / narrator) · speakers in order · voices ·
source videos · is the subject himself heard · is family heard · do speakers talk ABOUT each other or answer each other · belief at the start,
belief at the end, second it flips · last line · how it ends · length · cuts per 10 s (measured) · overlays · captions.

## Test written down BEFORE looking (11 Dec, after the first 73 were counted)
On the first 73, one opening stood out: **someone off screen or beside them says something TO a person (a question, an insult, an accusation)
and the first picture is that person's face.** Winners 10 of 22, losers 6 of 50 (Neverland left out; it opens this way too). It was found by
searching 78 traits, so it needs fresh Shorts:
- **Losers it was not found on:** every 2026 Short on this PC that was not in the sample (about 42, all under 500K).
- **Winners it was not found on:** the pulled ones as they land (Jonah Hill excluded: I had seen it before writing this).
- **It holds if** fresh winners show it at 35 %+ and fresh losers at 15 % or less. Tagged blind, codes shuffled with the first 73.

**Result so far (11 Dec 17:13):** re-tagged blind, the 72 gave winners 11 of 22, misses 9 of 50. Unseen misses 4 of 43 (passes the 15 % line, but only 2 of the 43
are Michael Shorts). Unseen winners: none yet, so the test is half done (`work/open_test.py`).
