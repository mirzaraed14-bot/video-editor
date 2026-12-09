# AW winner hunt: TEARDOWN session

## ▶ STATUS: resume here (9 Dec 2026, evening)

**1. TEARDOWN.md: done**
- Shapes, length, cadence, age, Jul→Nov changes, SOP rule 1, peers and the rubric.
- Advisor-checked; the hub has been messaged.

**2. OUTSIDE-PROOF.md: done, hub messaged**
- It asks whether outside proof (the same moment already did 1M+ elsewhere) predicted an AW hit.
- Coverage:
  - 40 of 88 MJ / HP / Speed Shorts were matched to a file dated before the post.
  - The 46 Apr-Jul Shorts can't be tested; no file is that old.
- Results:
  - Proof logged before: 2/8 with, 6/24 without. All 8 are November, so the month can't be separated.
  - Proof that existed before (hindsight): 6/15 vs 2/14.
  - No cell reaches 70 % shrunk; the best cell stays at 54 %.
- Advisor: 2 calls, both logged in § 10.

**3. PEERS.md: done, hub messaged**
- Chris Story vs AW, MJ Shorts posted 1 Sep-29 Nov, 500K+ on both sides: **16/22 vs 7/29**.
- Their non-MJ Shorts went 16/61, so the gap is not a channel-wide advantage.
- On their channel, where every Short is one act: no famous name 19 %, another famous name 50 %, MJ 73 %.
- They tell different stories (MJ did one thing), not AW's stories packaged better.
- Measured lever: MJ + one act, together (Wendy 13/13 too). It is **untested on AW**: AW has 0 such Shorts and 0 under 26 s.
- API use: 2 playlistItems + 2 videos units, 0 searches. Pulls saved in `work/peers/`.
- Advisor: 1 call, logged in § 9.

**Rules:** research only, nothing committed.

## Files
| file | what |
|---|---|
| `TEARDOWN.md` | the deliverable |
| `SHAPES-APPENDIX.md` | every 2026 MJ Short by BRIEF shape, with views, F/U (mine and blind) and blind shape |
| `tools/teardown.py` | the shape tags (the `MJ` and `HPS` dicts) and every table; writes `work/tables.md` and `work/tagged_shorts.tsv` |
| `tools/blind_compare.py` | crosswalks my shape codes onto the BRIEF's 9 shapes and compares them with the blind pass; writes `work/shape_crosswalk.tsv` |
| `tools/cells.py` | the rubric cells for both codings (output saved as `work/cells.md`) |
| `work/blind_input.tsv` / `work/blind_tags.tsv` | the views-free input given to the blind tagger, and its tags |
| `OUTSIDE-PROOF.md` | outside proof vs hit rate (second deliverable) |
| `tools/proof.py` → `work/proof_tables.md` | every OUTSIDE-PROOF table and the full Aug-Dec row list |
| `work/proof_targets.tsv`, `proof_A.tsv`/`proof_B.tsv` (+ notes) | the 88 Shorts, and the two Sonnet helpers' file lookups |
| `work/proof_hand.tsv` | my hand sort of every row: same moment / long-form-source / topic, logged date, file:line |
| `PEERS.md` | Chris Story vs AW (third deliverable) |
| `tools/peers.py` → `work/peers_tables.md`, `work/peers/` | the peer tables, and the saved API pulls |
| `work/proof_existed_17nov.tsv` | outside tellings that existed before each Short, from BEATS.md Table A (17 Nov) |

**Re-run** (from the repo root, read-only):
```
python -I research/aw-winner-hunt-2026-12-09/teardown/tools/teardown.py
python -I research/aw-winner-hunt-2026-12-09/teardown/tools/blind_compare.py
python -I research/aw-winner-hunt-2026-12-09/teardown/tools/cells.py
python -I research/aw-winner-hunt-2026-12-09/teardown/tools/proof.py > research/aw-winner-hunt-2026-12-09/teardown/work/proof_tables.md
python -I research/aw-winner-hunt-2026-12-09/teardown/tools/peers.py > research/aw-winner-hunt-2026-12-09/teardown/work/peers_tables.md
```

## Advisor log
- **Call 1 (before writing):**
  - pooled cells, a blind pass, the shape crosswalk;
  - bound the age effect;
  - count rule 1 sources;
  - use 5/12 vs 3/19, not the "core shapes only" cut;
  - anchor every p on Aug-Nov or Sep-Nov.
- **Call 2 (on the draft):**
  - split at 14 Sep;
  - recounted the blind F/U without its 5 hinting notes;
  - labelled the rubric cells by their contents and dropped the two-pick example;
  - tightened the rule 1 line;
  - fixed the age bound (+22 % / +68 % late growth for hits);
  - added the HP and Speed table;
  - added the within-shape first-telling qualifier;
  - noted the § 1c overlap.
