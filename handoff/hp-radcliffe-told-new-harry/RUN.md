# RUN: What Radcliffe Told New Harry (AW Short, Radcliffe AP carpet + Dominic McLaughlin ET interview)

## ▶ STATUS: resume here (10 Dec 2026, ~01:55 PST machine clock; proofs done, Premiere kit built, placement NOT run: Premiere has no project open)
- **Stage:** the raw cut is fully planned and proven offline (edges, gapped re-read, window file, levels, minors, markers). **Nothing is in Premiere.** The machine rebooted at 01:36; Premiere restarted 01:53 with NO project open (title "Adobe Premiere Pro 2025", bridge `projectName: ""`). The first driver died with the reboot (it had only been waiting: never took the lock, touched nothing).
- **Now running:** `analysis/wait_then_run.sh` (log `logs/wait_then_run.log`): polls HIS Premiere window title by OS call (no bridge call, never `app.open`) until it names ABW11, then runs `AW_PROJECT=ABW11.prproj python -I premiere/run_window.py --run` (waits for Affan idle >= 150 s + `premiere.lock` + commit headroom >= 5 GB; the driver gives up after 3 h of waiting, the watcher after 8 h; both leave Premiere untouched).
- **If the watcher is gone:** start it again. If a sequence already exists in Premiere: never re-run `--run`; `--check` first, `--place` only if our sequence is EMPTY, `--readback` for a read-only look. After the window: `python -I premiere/verify_readback.py` -> `premiere/READBACK.md`, then the delivery note + one line to the hub `local_3ae3a4cf-7107-4cdf-a50e-e1b313072860`.
- **Gapped second ASR read: DONE** (`asr/gapped/*.words.json`, plan hash 5b3a04d0, 16 files). Every edge reads whole in the isolated beats and in all 12 one-tick (+-1/60 s) variants: C1 "I'm" ... "advice.", C2 "Because" ... "interviews.", C3 "Daniel" ... "with."; no neighbour piece anywhere. Mid-beat wording is NOT stable between reads (see Flags: "from", "back and forth"), which is an ear/caption matter, not an edge matter.
- **Brief:** the task text from the AW Shorts hub (`local_3ae3a4cf`) + `research/aw-hp-newcast-2026-12-09/VERDICT.md` (source of truth, read in full).
- **Sibling build at the same time:** the Paris swearing raw cut (`local_643099a8`, `projects/mj-paris-night-he-swore/`). Both use `premiere.lock`: wait, never take over.

## Job (sequence locked by Affan, hub chat 10 Dec ~00:15 PKT: "Paris + Harry Potter give me the raw cuts")
1. AP `jo9Pcia-YuQ` Radcliffe "I'm really, truly in the business of not giving Dominic advice."
2. AP `jo9Pcia-YuQ` Radcliffe "Because then if I say something to you, ... haunt this poor child through interviews."
3. ET `F10Zl6Gp3gc` Dominic "Daniel Radcliffe sent me a letter ... so much of your life with."
- Title: What Radcliffe Told New Harry (heart-eyes emoji in the title). No music bed, no censor words, no SFX, no captions, no CTA, no grade, no zoom, no Topaz at the raw cut.
- Optional label is a MARKER only ("OPTIONAL LABEL: His letter: by Nov 2025" over "sent me a letter"), never burned in.

## Edges (60 fps grid; file = the mezzanine's own time, decoded from t=0 at 29.97 fps)
| beat | brief | placed | why moved |
|---|---|---|---|
| C1 AP | 0.10-2.85 | 0.1000-2.9333 | out +83 ms: at 2.85 the cut sat on the s-tail, 6 dB over the pause (rms25 -47 dB, 3-8 kHz -63 dB at 2.9333) |
| C2 AP | 10.10-19.15 | 10.1667-19.1667 | in +67 ms: 10.10 is inside the decay of "know," (-34 dB); 10.1667 sits in the 90 ms pause (-47 dB). out +17 ms |
| C3 ET | 7.20-21.08 | 7.3167-21.1000 | in after the 40 ms blip at 7.24-7.28, before "Daniel" 7.336; out after "with." decayed (-49.6 dB, 3-8 kHz -63 dB), "I" onset not before ~21.15. Last ET frame shown 631; the first Arabella frame (632, 21.0877) is never shown |

## Picture
- AP: 9:16 crop of the 16:9 frame, Scale 177.78, Position keyed on the tracked face (YuNet every frame), window left edge (from the keyed path, `proof/window_left_check.txt`): C1 frames 77-88 (lower third on screen) min 679.5 vs the lower-third right edge x648 (margin 31.5 px), C1 frames 3-76 min 619.6 vs the bug x315; C2 held at x500 vs the watermark x490 (margin 10 px, only on the 20 clamped frames). Position keys are set LINEAR so the window cannot overshoot a clamp key. C2 head swing: face partly clipped on AP frames 457-462 (0.1 s), reported in a marker.
- ET: `seq_src/hpr_et_win_v1.mov` = the y0-1000 window at 1:1 (1080 wide, no upscale) at y460-1460 on a blurred dark fill (raw-cut stand-in for the AW letterbox); ET logo (x880-1000, y155-280) delogo+blur (deviation: a flat box left a visible patch); frames 632-646 are clone holds of 631. `proof/window_proof.txt`: min card top y1012, placed frames 219-631 clean.
- Cutaway of the co-stars listening kept: ET frames 381-430 (hard cuts at 380->381 and 430->431 in the source).
- Minors: on the 29 sampled ET window frames the only young faces are the new trio (Dominic, Arabella, Alastair; `proof/minors_sheet_et.jpg`, viewed). AP shows Radcliffe plus small, partly cropped people at the edges (21 sampled frames, `proof/minors_sheet_1-3.jpg`, viewed); detection counts are in `minors_counts.txt` / `minors_inwindow.txt`. Not proven by detection: nobody's age can be told from a crop. **C1 frames 48-59 (timeline 1.50-1.90 s): one unidentified bystander at the right edge of the crop, part of their face inside it; marker placed, Affan's call.**

## Sound (review levels, static gain per beat, no limiter at the raw cut, no music/SFX)
| beat | raw LUFS | gain | after | peak after |
|---|---|---|---|---|
| C1 | -29.40 | +12.4 dB | -17.00 | -5.30 dBFS |
| C2 | -29.00 | +12.0 dB | -17.00 | -2.10 dBFS |
| C3 | -19.30 | +0.6 dB (peak-capped at -1.8 dBFS) | -18.70 | -1.80 dBFS |
- AP noise floor after gain -31.0 / -34.5 dBFS (C1 / C2), ET -45.0 dBFS. **Joint AP->ET: voice -1.7 LU, room tone drops 10.5 dB**; C1->C2 (same file) 0.0 LU, floor -3.5 dB. Butt-joined, check by ear (`proof/levels.txt`). C3 file proof (`proof/window_file_proof.txt`): the placed `hpr_et_win_v1.mov` has 647 frames, frames 632-646 are clone holds of 631 (mean abs diff 0.010), window y460-1460 vs the plain y0-1000 PSNR 46-53 dB on 15 sampled frames (logo box excluded), audio identical to the plain mezzanine (lag 0, correlation 1.000000, same RMS and peak).

## Proofs on disk (`proof/`)
`window_proof.txt`, `levels.txt`, `lipcheck.txt` (C2 and C3 within +-2 frames of sync, best correlations 0.34-0.58; C1 inconclusive: 86 frames, 0.31; the cutaway frames 381-430 excluded, mouths closed; the clips come from one decode of one file each, A and V share the pts), `minors_counts.txt`, `minors_inwindow.txt`, `minors_sheet_{1,2,3,et}.jpg`, `sheet_*` (edge frames), logo box crops, AP overlay crops.

## Flags for the delivery note
- "from" between "child" and "through" (AP 17.983-18.183): heard by 2 of 3 reads (full-source and assembled), not by the isolated-beat read; ear check, marker at timeline 10.65 s; not cut.
- "and then ... back and forth" (ET file 10.40-12.56, timeline 14.92-17.08): three reads, three wordings ("I've sort of been back and forth" / "I've had a bit of back and forth" / "had a sort of bit of back and forth" = ET's own burned-in text). Settle by ear before the captions; marker placed.
- C3 is peak-capped: 1.7 LU quieter than the AP beats.
- ET window sits on a dark blurred fill until the full edit.
- Same-camera jump cut C1->C2: head centred both sides; face box width 364-372 px before vs 340-358 px after (about 5 % narrower), height unchanged: check head-lock at the full edit.
- Not done / not heard: source C not heard (VERDICT open item); API checks at 13:00 PKT 10 Dec and the 2 s finish-recipe anchor test are VERDICT follow-ups, not mine.

## Kit
`premiere/` forked from `projects/gambon-felton-ferrari/premiere` (+ Position-key block from `bieber-cried-onstage`): `plan.json` (analysis/plan_cut.py), `marks.json` (analysis/make_marks.py, 14 markers, all on the 60 fps grid), `build_place.py` -> `place.jsx` + `marks_00.jsx`, `run_window.py` (quiet gate, headroom, his active sequence + playhead read before and restored after, never saves/exports), `verify_readback.py` -> `READBACK.md`.

## Constraints in force
- `premiere.lock` for every Premiere window. Never save, export, `app.open`, never move his playhead or active sequence.
- Work in silence (`ffmpeg -f null` only). One ASR job at a time under gpu.lock. Nothing on C:. No downloads. Write only in this folder.
- Hub-only files (HUB.md, LESSONS.md, memory, yt_api.py) are never written here.

## Log
- 10 Dec: read VERDICT.md, the Paris BUILD-BRIEF, SESSION-START, the Neverland kit and lab-notes; job folder made; mezzanines + ET window built; edges measured; plan, level and picture proofs done; Premiere kit forked and built.
