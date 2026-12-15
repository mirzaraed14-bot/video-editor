# RUN: mj-shut-down-toy-stores (AW Short, "Michael Shut Down Toy Stores")

## ▶ STATUS: resume here (15 Dec 2026 ~13:35 PKT, THE FULL EDIT IS IN PROGRESS, code-built, his go received)
His go: "go full edit base style + creative" + his Tella (`guide/guide.vtt`, frames `guide/frames`, direction resolved in BRIEF.md).
He EDITED the raw-cut sequence in place (33.017 s, 12 V1 + 7 V2 slots, 19 A1 clips); `premiere/readback.tsv` is that live cut (read-only, 12:50).
His Premiere is NOT touched by the build: the full edit is a code render under `full/` (Paris recipe). His sequence stays as he left it.
Chain: `full/his_cut.py` (cut.json + a1.wav, sound placed 22.7 ms earlier than its picture = the sync fix in code) -> `full/plates.py`
(Topaz per take, nose tracks; l0 = Prince listening, file 1041.874-1043.334) -> `full/overlays.py` -> `full/build.py`
(stageA.mp4 + timeline.json) -> `full/captions/` (words.py, make_plan.py, render_caps.py, capcut_pass.py) -> `finish.py render` -> `render.sh`
-> `mix_v3.py` -> `deliver.sh` -> `gate.py`. GPU steps go through `full/glock.sh` (gpu.lock + a memory gate). Logs: `full/logs/`.
SLOTS (frames at 60 fps): 0-83 Prince listening (l0) | 504-661 Prince's own footage (no private toy-store clip exists: fallback, said so to him) |
775-968 AI cardboard clip B (Higgsfield Kling, vintage grade in code, letterboxed on its own band) | 1225-1323 Prince's own footage
(no clean child-Prince video exists, helper report in `sourcing/prince-kid/SHORTLIST.md`) | 1725-1847 crowd, Take Two 1721.75 s, letterboxed, 3 soft flashes.
Done: his_cut.py, words/captions plan (55 captions), plates.py + build.py (head-lock solver, per-shot bands) + mix_v3.py adapted, gate.py pointed at the KIIS
original (plain sample-count decode), Higgsfield cardboard clips (2 x 8.75 credits, he said yes; B chosen).
YouTube: pace.sh pull of the Tom's Toys clip hit a bot page, `youtube.BLOCKED` written, hub told (13:27). NO more YouTube from this job.
Waiting: gpu.lock (another job holds it); my chain `full/glock.sh ... plates.py && overlays.py ovB ovD` is queued (log `full/logs/gpu_chain1.log`).
Not done: plates, overlays, stage A, captions render, finish render, mix, delivery, gate, report.

## (old) STATUS at the raw cut, kept for the record (15 Dec 2026 ~05:50 PKT, THE RAW CUT IS DONE: waiting for his creative direction)
- `Michael Shut Down Toy Stores - raw cut` in ABW12.prproj (bin of the same name), 47.05 s, 1080x1920 60 fps, V1/A1 10 clips, 11 markers.
  Read-back = plan, no mismatches (`premiere/READBACK.md`). His active sequence ("Her Worst Student Got Famous - raw cut") and
  playhead restored identical. NEVER saved, nothing exported: the sequence is in the open project only until he saves.
- Sync test (hub, ~06:00): picture 0 ms against the source; sound 22.7 ms LATE (stray first audio stamp). Not swapped: asked him; corrected copy `seq_src/kiis_v2.mov` is ready.
- **Stop here.** Nothing past the raw cut, and no write to the sequence, without his go.

## The plan (`analysis/make_cutjson.py` -> `cut.json` -> `analysis/plan_cut.py` -> `premiere/plan.json`)
One continuous take; clips split at the source's own camera cuts and at row boundaries (sound unbroken, no jump cuts).
Source times are file seconds (mezz time = file time - 1424).

| Row | Timeline s | Source in -> out | Clips | Picture |
|---|---|---|---|---|
| 1 HOOK | 0.00-4.12 | 1431.983-1436.100 | 1 | host |
| 2 | 4.12-18.53 | 1436.100-1450.517 | 2a-2f | Prince, host 7.58-8.33 and 12.88-14.38, host from 18.22 |
| 3 | 18.53-21.52 | 1450.517-1453.500 | 3 | host |
| 4 | 21.52-32.47 | 1453.500-1464.450 | 4 | Prince |
| 5 END | 32.47-47.05 | 1464.450-1479.033 | 5 | Prince |

## Differences from the brief
- 47.05 s (brief 47.7): cut right after "things"; the take goes on with "you know" (starts ~15 ms later).
- LOW label slot at 4.13 s, not on row 1: row 1's picture is the host, Prince first appears at 4.12 s.
- 10 clips for 5 rows (source camera cuts + row boundaries).
- 1920x1080 mezzanine with Motion Scale/Position (not a 1080x1920 file): keyed Position does not work on the latter (lab-notes 2026-12-14).
- Host rows carry clip trims +1.0 (row 1) and +1.3 dB (row 3) on top of the one +2.2 dB source gain.
- OPTIONAL TRIM is a marker span (8.17-10.27 s), not a clip split. Removing it gives 44.95 s; picture goes host -> Prince.
- Words as heard: row 2 "It's crazy" (brief "That's crazy"), "window" (brief "windows"); row 5 "a toy store, you know," (brief "the toy store,").

## Checks
- Source share 100 % (one video), as he approved.
- Voice -16.85 LUFS whole cut, peak -1.80 dBFS (`proof/LOUDNESS.md`).
- Placed audio re-transcribed row by row (`asr/rb*.words.json`): starts on "Give", ends on "MJ things". "Heal" is not heard by the
  machine (there is voiced sound where it goes) -> EAR CHECK marker. The row-3 pass dropped "you really", the first pass heard it.
- Flash check 0 (`analysis/flash_check.py`). Framing on 3 frames per clip: `proof/framing.jpg`. Sharpness gate PASS against
  the approved ABC panel: `proof/anchor_compare.jpg`.
- Lip sync: lips open with the sound on "privacy" and "benefit" (`proof/mouth.jpg`); the proxy script's +60 ms (corr 0.27) is
  mouth lead, not an offset.
- Marks that stay in frame (not steered round, logos rule): Prince's vest patches (Heal Los Angeles Foundation, Patagonia).
  KIIS and dtla studio logos fall outside the crop. No children on camera.
- Full-edit note: the word pass over 64 s skipped ~3 s of row 5; per-row passes recovered it.

## Sync test against the source (15 Dec, `analysis/sync_test.py`, no Premiere write)
- Picture: 0 ms (median -0.3, 285 frame changes, all within +-9 ms; the 7 camera cuts -1.3..+6.6 ms). The Marlon one-frame fault is not here.
- Sound: kiis_m and kiis_v1 sit 1090 samples (22.7 ms) late against the source's sample count. Cause: first audio packet pts 0.0227 /
  dts 0 (packet 2 is at 0.0232), padded by `first_pts=0`. Same quirk as lab-notes 2026-12-14 (Call Her Daddy). Under what is noticeable.
- Corrected copy READY, not used: `seq_src/kiis_v2.mov` = kiis_v1 with the sound advanced 1090 samples (video stream identical).
  Verified 0 samples against the source; the lip proxy reads +40 ms on it (+60 on v1; corr 0.27, so indicative only).
- **Swap, ONLY on his go** (premiere.lock, 150 s idle, our sequence not open, his sequence + playhead recorded and restored):
  1. `changeMediaPath` kiis_v1.mov -> kiis_v2.mov.
  2. Clip 1 on V1 + A1: slip 2 frames earlier (in 7.9833 -> 7.95, same timeline place and length); redo its Level keys.
  3. Clip 5 on V1 + A1: end 1 frame earlier (out 55.0167, sequence 47.0333 s); redo its end fade keys.
  A bare media swap is WRONG: it clips the start of "Give" and lets in the start of "you know".
- Full edit, if not swapped before: take the audio from kiis_v2 (or the source by sample count) with in 7.95 / out 55.0167.

## Spots to check by ear
Start ("Give" 20 ms after "...that question"); "Heal" (38.6 s); end ("things" whole, no "you know").

## Log
- Kit copied from `projects/speed-teacher-worst-student/`. Source on disk (E:, 1920x1080 23.976, AAC 44.1k), no download.
- Premiere window 05:40:43-05:41:03, lock released; dialog-watch started and stopped by the driver (`premiere/run_window.log`).
- No advisor, no helpers, no commit.
