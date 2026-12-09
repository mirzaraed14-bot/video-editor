# mj-kids lane (AW winner hunt, 9 Dec 2026)

## ▶ STATUS: resume here
- **R2 VERDICT written (9 Dec, night): `VERDICT-R2.md`.** "The Night Michael Jackson SWORE 😭", 30.31 s, p = 50 % (locked at the cell).
  - The hub ruled Call Her Daddy (`jR8-dzLECUE`, 534.12-539.96) in as source 2.
  - Pick: V1 (hook → CHD no-TV rule → the night → the swear). Runner-up: V3 (25.79 s).
  - Waiting on Affan's OK on the text sequence. Open: no human ear on any line, and an unidentified sound at timeline 27.35-28.55.
  - Background: `R2-PHASE2.md` (step 1 pass, Feldman out, same-moment proof).
- **Phase 2 on C5 is done (9 Dec, evening): C5 Bigi DIED at 10 %.** See `C5-PHASE2.md`.
  - The clean original is Instagram only: the Heal LA × Prince collab reel `DdNA4day7EY`, 1080p. The only YouTube copy is a fan cut with burned-in captions.
  - Bigi is seen speaking for about 2 s. The rest is his voice over event footage, with a music bed under it.
  - It's about Prince's charity, so it falls outside the child cell. Nothing for this moment reaches 1M views or 100K likes.
  - Steps 3 and 5 were skipped because it died. The revive path is in the file and is the hub's call.
- **Paris C6+ is listed** in `SHORTLIST.md` § Phase 2:
  - **C6 "Michael Jackson's Kids' Normal Day": 15 % headline** (theme reading: the same warm good-dad thread the teardown scored U for "Daughter Said THIS" and Cycle). **50 % only if the hub rules the events F** (the Irish forests and the toy stores were never an AW Short).
    - Prince on KIIS (walks in the Irish forests, then shutting down toy stores) plus Paris on Zane Lowe (Ireland's "haunted woods").
    - Two HD sources, both crisp. No outside proof found.
  - C7 (spiders) and C8 ("Sugar Sugar") have one source each, so they fail rule 1 for now.
  - Every other Paris file on E: was killed or parked, with reasons.
- **Found on the way:** R2's swear story has an Instagram telling at 181k likes (`DcxAGqtIEwB`). It's an unmeasured note.
- **Round 2 (afternoon):** still stands. Best honest p is 50 % flat (R2, R3, R4). R1 is 15 % on the conflict row.
- **Waiting on:** the hub. Next is C6 phase 2 if it's picked:
  - hear the three windows by ear (silently, ffmpeg only);
  - write the rule 7 sequence;
  - call the advisor, then a cold read.

## Machine state (9 Dec, end of phase 2 incl. R2)
- **YouTube API:** aw-hunt-mj-kids used 16/16 searches. After that, only free `videos` and `commentThreads` calls (R2 phase 2 made 10 of them, the last `api/v_r2_chd.json`). The hub has closed the key's searches for today (9,675 / 10,000 units).
- **YouTube via pace.sh (HLS only):** 8 calls and 6 files in phase 2, counted from `dl/*.log` and C5-PHASE2.md. No block, no flag written:
  - `UG9goo6j_vI` (C5 fan cut): 1 call;
  - CNN `u-rtftB-7qs`: 4 calls (1 failed with format not available, rc=1; 1 format list; 2 sections);
  - `vUaJSVA6Faw` (16 s): 1 call;
  - `6PEhHjKjVcI` (21 s): 1 call;
  - Extra `mvUM-SbolrM` 0:00-2:00: 1 call (`dl/extra_mvUM.log`).
  - The Zane Lowe original came from the disk copy, with no pull.
- **YouTube in the browser:** 10 result-page loads (Y1-Y10), read-only, ≥ 30 s apart, no bot page. Tabs closed.
- **ASR (gpu.lock, one at a time):** 8 runs: `asr_bigi`, `asr_paris`, `r2`, `feldman_asr`, `feldman_asr2`, `proof_asr`, `proof_asr2`, `extra_asr`.
- **Instagram:** 17 loads in round 2, plus 27 in phase 2 (IG-LOG rows 19-45), no block. Every tab is closed (the last, 606183237).
- **Audio:** nothing played. Analysis was ffmpeg `-f null`, silencedetect and earshot only.

## Files
- `SHORTLIST.md`: phase 2 (top: C5 result, Paris C6+), round 2, phase 1.
- `R2-PHASE2.md`: R2 phase 2 record (step 1 pass, rule 1 open, Feldman out, same-moment proof).
- `C5-PHASE2.md`: C5 Bigi phase 2 record (why it died, revive path).
- `dl/`: the C5 fan cut + frames, `asr_bigi/`, `asr_paris/` (copies of 7 Paris files + transcript), `paris_frames/` (face checks).
- `work/KIDS-LINES.md`: machine-read windows around dad/father/moonwalk in the four kids clips (not heard).
- `api/v_kids1-5.json`: free `videos` reads for the round 2 proof.
- `work/FILE-MINE.md`: everything earlier AW research files say about this lane (31 + 8 + 24 rows, an other-lane list, and a best 8).
- `work/IG-LOG.md`: every Instagram load and what it gave.
- `api/k01-k16.json`: the 16 searches (search + videos, views read 9 Dec). `api/cm_<id>.json`: top comments. `api/aw_lane_desc.json`:
  descriptions of AW's own lane Shorts. `api/jayshetty_uploads.json`: the Jay Shetty uploads list (the Paris episode is not on YouTube).
- `tools/ys.py` (one search + videos call), `tools/desc.py` (title, date, views, description for saved ids), `tools/cm.py` (top comments for one id).
