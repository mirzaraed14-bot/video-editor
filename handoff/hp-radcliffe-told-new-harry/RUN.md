# RUN: What Radcliffe Told New Harry (AW Short, Radcliffe AP carpet + Dominic McLaughlin ET interview)

## ▶ STATUS: resume here (10 Dec 2026, THE FULL EDIT IS DELIVERED, waiting for his review)
- **Direction:** his Tella `harry-potter-fan-edit-direction-69y8erez` + his own re-cut (read-only, `premiere/detail.tsv`, 31.033 s). Plan: `BRIEF.md`; catalog pass: `CATALOG-PASS.md`; title/description: `TITLE-AND-TAGS.md`. He asked: enhanced AW style, no questions, out today. His Premiere is NOT written to.
- **Order:** `build/make_timeline.py` -> `build/finish.py centers` -> `stage_a.py track` (only if sources change) -> `stage_a.py render renders/stageA.mov` (gpu_run) -> `build/topaz.py [--only S..]` -> `captions/capcut_pass.py` -> `win/finish_chunks.sh` -> `build/mix.py renders/mix.wav` -> `build/export_cta.py renders/finish.mp4 renders/mix.wav outputs/<name>.mov` -> `build/qa.py` -> `win/deliver.sh` to `X:/Claude Projects/Exports/`.
- **Inputs from sourcing:** `build/overlay_src.json` (slots S1, S2, S3a, S3b) + `build/beat_src.json` (B1-B7) + `build/film_levels.json`, picked from `dl/SHOTS.md`; motion numbers `edit-research/EDIT-STYLE.md` -> `build/beat_style.json`.
- **Careful:** `renders/stageA.mov` holds the OLD framing of S13b (it was re-rendered alone into `renders/s13b_stageA.mov` -> `build/one_shot.py` -> `renders/topaz/S13b.mov`). Re-run `stage_a.py render` before any `topaz.py --redo` or `--only S13b`.
- **19:28 PKT DELIVERED:** `X:\Claude Projects\Exports\What Radcliffe Told New Harry.mov` (sha256 e2fe66ba...; 31.033 s, 60 fps, -14.1 LUFS, QA PASS) + voice/effects stems. Note: `DELIVERY-NOTE.md`. Next = his review (taste); nothing else pending.

## Raw cut (delivered earlier, history)

### Raw cut status (10 Dec 2026, 02:18 PST machine clock: THE RAW CUT IS IN PREMIERE, read-back PASS, waiting for Affan's review)
- **Where:** `ABW11.prproj`, bin `What Radcliffe Told New Harry`, sequence `What Radcliffe Told New Harry - raw cut` (id 0e341f64-9089-4424-b6b1-ba21499b7956). 1080x1920 at 60 fps, **25.6333 s**, V1+A1 three clips, 14 markers. NOT saved by this job (his title shows `*`), nothing exported, his active sequence (Sequence 39) and playhead identical before and after, "Sequence 02" untouched.
- **Read-back:** `premiere/READBACK.md` = PASS (in-points to 0.0 ms, Position keys 0.0 ms / 0.00000, no ET frame past 631).
- **Next:** Affan's review. **No further writes to this sequence without his go** (it is delivered). The full edit comes only on his word.
- **Brief:** the task text from the AW Shorts hub (`local_3ae3a4cf`) + `research/aw-hp-newcast-2026-12-09/VERDICT.md` (source of truth, read in full). Delivery note: `DELIVERY-NOTE.md`.

## Job (sequence locked by Affan, hub chat 10 Dec ~00:15 PKT: "Paris + Harry Potter give me the raw cuts")
1. AP `jo9Pcia-YuQ` Radcliffe "I'm really, truly in the business of not giving Dominic advice."
2. AP `jo9Pcia-YuQ` Radcliffe "Because then if I say something to you, ... haunt this poor child through interviews."
3. ET `F10Zl6Gp3gc` Dominic "Daniel Radcliffe sent me a letter ... so much of your life with."
- Title: What Radcliffe Told New Harry (heart-eyes emoji in the title). No music bed, no censor words, no SFX, no captions, no CTA, no grade, no zoom, no Topaz at the raw cut.
- Optional label is a MARKER only ("OPTIONAL LABEL: His letter: by Nov 2025" over "sent me a letter"), never burned in.

## Edges (60 fps grid; file = the mezzanine's own time, decoded from t=0 at 29.97 fps)
| beat | brief | placed | timeline | why moved |
|---|---|---|---|---|
| C1 AP | 0.10-2.85 | 0.1000-2.9333 | 0.0000-2.8333 | out +83 ms: at 2.85 the cut sat on the s-tail, 6 dB over the pause |
| C2 AP | 10.10-19.15 | 10.1667-19.1667 | 2.8333-11.8333 | in +67 ms: 10.10 is inside the decay of "know," (-34 dB), 10.1667 is in the pause (-47.5 dB); out +17 ms |
| C3 ET | 7.20-21.08 | 7.3000-21.1000 | 11.8333-25.6333 | in +100 ms: after the 40 ms blip at 7.24-7.28 (-45.7 dB at 7.30), 45 ms before "Daniel"; out +20 ms, after "with." decayed (-49.6 dB), before "I" |
- Real length 25.6333 s (brief nominal 25.68).

## Premiere fault found and fixed (before hand-off)
- First window (02:15) landed C2 at 10.1333 and C3 at 7.3000 while the plan said 10.1667 / 7.3167: **Premiere floors a requested in-point to its SOURCE frame (29.97) and only then to the 60 fps grid.** C2 would have been 33 ms early at both ends. The verifier caught it (`premiere/READBACK_v1_fail.md`).
- Fix: `analysis/plan_cut.py` now models the rule (`request_for`: C2 asks for source frame 305 to land on 10.1667; 7.3167 is not reachable at all, so C3 is 7.3000); `premiere/clear_ours.jsx` + `run_window.py --replace` emptied ONLY our own sequence (refused unless exactly as placed and he was not in it) and placed again (02:18, 9 s). Position keys then sit at true source time.
- **Follow-up for the hub (not written here, hub-owned):** this rule belongs in `lanes/premiere/lab-notes.md`; any 29.97 source on a 60 fps timeline is affected.

## Picture
- AP: 9:16 crop of the 16:9 frame, Scale 177.78, Position keyed on the tracked face (YuNet every frame), keys LINEAR. Window edges from the keyed path (`proof/window_left_check.txt`): C1 frames 77-88 (lower third on screen) left min x679.5 vs the lower third's right edge x648; C2 held at x500 vs the watermark x490 (10 px). C2 head swing: face partly clipped on AP frames 457-462 (0.1 s), marker.
- ET: `seq_src/hpr_et_win_v1.mov` = the y0-1000 window at 1:1 (no upscale) at y460-1460 on a blurred dark fill (raw-cut stand-in for the AW letterbox); ET logo (x880-1000, y155-280) delogo+blur (deviation from a flat blur box, which left a visible patch). `proof/window_proof.txt`: card/caption top never above y1012; placed frames 218-631 clean. `proof/window_file_proof.txt`: the placed file matches the plain mezzanine (PSNR 46-53 dB on 15 sampled frames, audio identical, lag 0). Frames shown 218-631; first Arabella frame 632 never shown (632-646 are clone holds of 631).
- Cutaway of the co-stars listening kept: ET frames 381-430, timeline about 17.25-18.92.
- Minors: on the 29 sampled ET window frames the only young faces are the new trio (`proof/minors_sheet_et.jpg`, viewed). AP shows Radcliffe plus small, partly cropped people at the edges (21 sampled frames, `proof/minors_sheet_1-3.jpg`, viewed). Nobody's age can be told from a crop. **C1 timeline 1.50-1.90 s: one unidentified bystander at the right edge, part of their face inside the crop; marker, Affan's call.**

## Sound (review levels, static gain per clip; no limiter, music or SFX at the raw cut)
| beat | raw LUFS | gain | after | peak after |
|---|---|---|---|---|
| C1 | -29.40 | +12.4 dB | -17.00 | -5.30 dBFS |
| C2 | -29.00 | +12.0 dB | -17.00 | -2.10 dBFS |
| C3 | -19.30 | +0.6 dB (peak-capped) | -18.70 | -1.80 dBFS |
- Noise floor after gain: AP -31.0 / -34.5 dBFS, ET -45.5 dBFS. **Joint AP->ET: voice -1.7 LU, room tone drops 11 dB**; C1->C2 0.0 LU (`proof/levels.txt`). Butt-joined: check by ear.

## Second reading (gapped ASR) and lips
- `asr/gapped/*.words.json`: every edge reads whole in the isolated beats and one-tick variants ("I'm"..."advice.", "Because"..."interviews.", "Daniel"..."with."); the C3 edges now placed (7.3000 / 21.1000) are exactly the `var_C3_in-1` read.
- `proof/lipcheck.txt` (measured on frames 219-631 / the AP spans): C2 and C3 within +-2 frames; C1 inconclusive (86 frames). A1 in-points read back identical to V1.

## Ear checks / flags
- "from" between "child" and "through" (AP file 17.983-18.183, timeline 10.65): 2 of 3 reads hear it. Not cut.
- "and then ... back and forth" (ET, timeline 14.93-17.10): three reads, three wordings; settle by ear before captions.
- C3 1.7 LU quieter than the AP beats (peak cap).
- Same-camera jump cut at 2.8333: face centred both sides, about 5 % narrower after; head-lock check at the full edit.
- Not done / not heard: source C not heard (VERDICT open item); the 13:00 PKT 10 Dec API checks and the 2 s finish-recipe anchor test are VERDICT follow-ups.

## Kit
`premiere/`: `plan.json` (analysis/plan_cut.py), `marks.json` (analysis/make_marks.py), `build_place.py` -> `place.jsx` + `marks_00.jsx`, `run_window.py` (--check / --readback are read-only; --run / --place / --replace), `clear_ours.jsx`, `verify_readback.py` -> `READBACK.md`. Superseded first-placement evidence: `*_v1_*`.

## Constraints that applied
`premiere.lock` for every window; never save, export or `app.open`, never move his playhead; silent work; nothing on C: from this job; no downloads; writes only in this folder; HUB.md, LESSONS.md, memory and yt_api.py never written.

## Log
- 10 Dec: sources decoded, edges measured, proofs, kit forked. Placement waited on Affan idle; a 01:36 reboot left Premiere with no project (watcher `analysis/wait_then_run.sh` fired at 01:58 when he opened ABW11). 02:15 placed, read-back FAIL on two in-points; 02:18 replaced, PASS.
