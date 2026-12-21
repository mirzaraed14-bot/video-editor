# RUN: speed-teacher-worst-student (AW Short, "Her Worst Student Got Famous 😭")

## ▶ STATUS (21 Dec 2026): v4 LETTERBOX in progress (his note via hub: "the video in it is in letterbox instead of full screen ... shouldn't be too zoomed out"). Base = v3c-bal (md5 = the Final Renders file).
- Every shot goes into ONE band y 300-1620 with still glow lines; finish-only keys in `build/v4/timeline_v4.json` (FINISH_TL), code path `finish.py picture_in_band`. S08/S12/S23/S24 re-placed at scale 1.23 (in `build/timeline.json`; originals in `build/v4/backup/`, old plate `renders/stageT_v3c.mov`, old parts `renders/topaz/_v3c/`).
- Resume: `GPUQ_MIN_COMMIT_MB=8000 bash lanes/chat-only/gpuq.sh "speed-teacher-v4-stills" bash build/v4/run_gpu1.sh` (stage A + parts + 50 proof stills `proof/v4/geo/st_*.png`), check stills, then `build/v4/run_gpu2.sh` (finish_v4.mp4), `python build/export_cta.py renders/finish_v4.mp4 renders/mix_bal.wav outputs/her-worst-student-got-famous-v4.mov`, QA, `win/deliver.sh`.
- Python for cv2/scipy (uv cache is broken on this PC): system python with PYTHONPATH = the cached `opencv_python_headless` + `scipy` (cp312) folders under `%LOCALAPPDATA%\uv\cache\archive-v0\` (`2eWsbvJq40REYcMt`, `L2DKYx_n6SFPekLD`).

## ▶ STATUS (16 Dec 2026, 06:10): v3c (speech-clean / DeepFilterNet3 dereverb) BUILT, audio only, on the v3b picture (video md5 `aeeac26209379bb68acc9b47616fb533` = v3b, `-c:v copy`). Waiting for the hub's pick.
- v3c (as the hub specified: ONE static gain): `outputs/her-worst-student-got-famous-v3c.mov` sha256 `08a600ef61c3f7fd2f78d1d0b8d546c06d57fbafc07addc0262d0a29cec4b970`, audio md5 `259364c44b98af1997acc5789a9c5edb` (= `renders/mix_c.wav`), -14.0 LUFS / -1.6 dBTP, static gain +7.20 dB (v3b +3.90). Copy in Exports as `Her Worst Student Got Famous v3c.mov` (same sha).
- v3c-bal (my variant, NOT in Exports): `outputs/her-worst-student-got-famous-v3c-bal.mov` sha256 `8c82ce635cad14d21377d8e9639c8f10aea47f8d18245fa45a1b280cc7702dd0`, audio md5 `a47d91ba35428f866dfad65f71b2bdb2` (= `renders/mix_bal.wav`), -14.0 LUFS / -1.6 dBTP, static gain +3.70 dB. Same speech-clean output, but each piece gets ONE static gain (build/v3/level_match.py, +0.5..+10.6 dB) so its speech level matches v3b's.
- WHY the variant: speech-clean lowers speech by -0.5..-10.6 dB PER PIECE (a16 -10.6, a23 -9.8, a19 -6.6, a24 -2.5, a13 -0.8), not evenly; with one static gain only 8/25 pieces land within 1 dB of v3b (a16 -6.3, a23 -6.5, a19 -3.2 in the final), with the variant 24/25 (worst a23 -1.5). The pre-limiter peaks are already 5-10 dB over the ceiling in v3b: the limiter was working hard before this.
- Chain: `workflows/speech-clean.py renders/dialogue_clean.wav renders/audio_clean/dialogue_clean_sc.wav` (md5 5df55300f950cef0e19001b658e239ad), `build/mix_v3.py` (SFX_SCALE keeps every cue at its v2 final level: SFX stem diff vs v2 <= 9.5e-07), proofs `proof/v3c/`.

## v3b status (05:15, superseded by v3c above): v3b DELIVERED FOR REVIEW to the hub (supersedes v3 below). v1, v2 and v3 kept untouched.
- v3b file: `outputs/her-worst-student-got-famous-v3b.mov` (sha256 `72f9f784d8deefeb5c3135c1f40e74ad5b04656ddf76882b05375cf91243a373`, 2711 frames, 45.183 s, 60 fps, -14.0 LUFS, -1.6 dBTP, audio md5 `4ec7bb43fff44054fc3308fad52c2be5` = `renders/mix_clean.wav`, QA PASS in `proof/qa_v3b/`). Review copy `X:\Claude Projects\Exports\Her Worst Student Got Famous v3b.mov` (same sha).
- v3 -> v3b picture: ONLY the S03/S04 head step (frames 128-368 differ, every other frame PSNR >= 60 dB vs v3): `nose_det` of S03/S04 refreshed from a fresh YuNet nose track (`build/v3/refresh_nose.py`, `--write` SHIFT -20,5), `calm_lock.py --only S03,S04`, Stage A 151:369 + Topaz `--only S03,S04` + finish chunk 0:500. Joint 3.783 s nose step (+130,+22) -> (+58,-10); S03 nose-path 2nd-diff rms 11.6 -> 6.7 px, S04 7.8 -> 7.9, S04 head drift range 213 px -> 52 px. RESIDUAL: +58 px x / +7 % box width at that jump cut (0.38 s of real head motion is cut out in the source, a2 ends src 18.95, a3 starts 19.333).
- v3 -> v3b AUDIO (Affan via hub: only the speakers + our transition SFX): `workflows/vocal-stem.py` (demucs, CPU) run on the EXACT audio the mix read (`seq_src/a_class_v1.mov`, `b_ad_v1.mov` decoded 48 kHz stereo, whole files; `renders/audio_clean/`), then the kit's fixed-profile denoise (`denoise_voice.py --db 14`, noise profile from the file's own gaps, zero lag, sample-exact length), then `build/v3/dialogue_v3.py` (= build/dialogue.py with AUDSRC switch: same pieces, gains, Level keys, joints; baseline rebuild from the movies reproduced `renders/dialogue.wav` bit-exact) -> `renders/dialogue_clean.wav` -> `build/mix_v3.py` (= build/mix.py; every SFX/CTA cue keyed off the v2 dialogue reference `vref`, `SFX_SCALE=0.9333` so the cues sit at their v2 level in the final file; one static gain, -14 LUFS / -1.6 dBTP). Proof: `proof/v3b/audio/` (mix_compare.txt, stem_levels_echo.txt, echo_*.txt, floor_*.txt).
- Measured: all 25 pieces lag 0 samples vs the v2 mix, length exact (2168800 samples); SFX stem clean vs v2 max sample diff 8.5e-06 (-101 dB), 16 events at the same time and level; speech-frame level delta -0.76..+0.58 dB (a13 -8.8 = the ad's music/beat removed after "cute"). The demucs separation removed almost nothing from the classroom pieces (no-vocals stem 25-45 dB under the voice, -44..-56 dBFS): the room chatter, other voices and the teacher's own room echo are "vocals" to the model. What did change: gap floor in the source windows -2..-12 dB (median ~-3), 4 kHz+ floor -5.6 dB in the final mix, 20-60 Hz band -15 dB, earshot noise floor -30.8 -> -34.7 dBFS, AudioSet Music 0.46 -> out of the top 5 (the ad beat in a13). Echo (energy 100-300 ms after a word end vs the word's peak): 14 words in the sources median -14.1 -> -20.9 dB; in the final dialogue 3 words survive the cuts: 'cute.' (timeline 19.23) -2.8 -> -56, 'said,' (28.57) -17.5 -> -26.2, 'way.' (24.52) -7.0 -> -7.5 = STILL CLEARLY THERE (a17, the teacher's line 'in a way', the tail is room reverb or another voice).
- OPEN (hub/Affan's call): (1) the classroom echo/chatter is mostly NOT separable by demucs (it is voice-like): same file, nothing stacked; (2) a13 'cute.': the 3-8 kHz energy of source 26.66-26.90 sits in the no-vocals stem, so the vocal stem may have clipped the word's final /t/ (can't tell it from the ad's hi-hat), and timeline 19.25-19.55 is -56..-80 dBFS between pieces whose floor is ~-35 (reads as a dropout); (3) the denoise profile restricted to the used windows is +3.1 dB (AC) / -1.2 dB (AD) vs the whole-file profile, and the gaps already sit at -12.7 of the -14 dB cap, so redoing it gains <= 1.3 dB: not redone; (4) fallback with the v3 picture and the clean audio: `outputs/her-worst-student-got-famous-v3-cleanaudio.mov` (sha256 `4fbe3f452e93fb47fcb4caf39f04e979c7bddec178d1371e5a51353f9c6419d1`, `-c copy`, video md5 = v3's, audio md5 = v3b's), NOT in Exports.
- LESSON: gate_tables.py prints the zoom depths of timeline.json, not the rendered ones (finish reads zoom_layers.json); calm-lock `nose_det` interpolated over missed YuNet detections can put the lock pin 100 px off the nose: `build/v3/refresh_nose.py` finds it; a bash fork failure (machine out of commit memory) killed the first v3b export: check `build/memfree.py` first.

## v3 status (superseded by v3b above): v3 DELIVERED FOR REVIEW (hub gate: four tables measured on the FINISHED file). v1 and v2 kept untouched.
- v3 file: `outputs/her-worst-student-got-famous-v3.mov` (sha256 `659df9e3c7e4c4819cd783f63e2dcfdf858c12d5695fea965a3181e0f350d122`, 2711 frames, 45.183 s, 60 fps, -14.1 LUFS, -1.6 dBTP, audio md5 `2473b9a4ff6afad27f2dc10a31396120` = v1 = v2, QA PASS). Review copy `X:\Claude Projects\Exports\Her Worst Student Got Famous v3.mov` (same sha). Tables: `proof/v3/gate_tables_v3.txt`, `proof/v3/zoom_measured_v3.txt`, stills `proof/v3/letterbox_stills_v3.jpg`, `proof/v3/lips_v2_vs_v3.png`, `proof/v3/e05_v2_vs_v3.png`.
- v2 -> v3 (what changed, and ONLY this: v3 differs from v2 on frames 535-1097, 1103-1778, 2209-2527): (1) letterbox: AW vignette off on the four letterbox shots (`no_vignette` ov names), twin scale 2.2 about y887 at opacity .60 (the old twin scale 1.98 about y920 covered only y21..1819, so the top 21 and bottom 101 rows were black whatever the opacity); all four shots < 20 % of the top/bottom 60 rows below 12/255 (worst 15.3 %). (2) zoom depths to the house table (<=1.45 s .86, <=2.5 s .78, 2.5-5 s .77, >5 s .67); wide letterbox layer kept at .86 = logged exception. (3) S17|S18 are ONE continuous take: calm lock `--join S17,S18` (one spline, pins only at the first/last shown frame), Stage A (348 frames) + Topaz for S17/S18 only; the head path across the cut is smooth (step -5/+6 px vs neighbours -20/+8).
- LESSON that cost a round: the finish reads zoom depths from `build/zoom_layers.json`, NOT from `build/timeline.json` (`build/gate_tables.py` prints timeline.json, so it showed 'ok' depths that were never in the picture in my first v3 pass). After any depth edit regenerate zoom_layers.json (see run_v3c.sh history) and check `build/v3/zoom_measure2.py <final>` (image registration on the finished file). Also: `topaz.py --redo` re-runs EVERY shot even with `--only` and overwrites the rest on a partial Stage A source; use `--only` alone, restore by `-c copy` from the old `renders/stageT_v2.mov`.
- Still open, his/the hub's call: wide shots (36.93-42.10) at .86 not .67; no swish at 18.30 (the ad's own native cut) and 19.55 (the E05 eye-line match cut is the transition); the two ad cutaways (S08, S12) are in AW letterbox; hug shots follow the midpoint of both faces.

## v2 status (superseded by v3 above)
- v2 delivered for review (his four revision notes). v1 kept untouched.
- v2 file: `outputs/her-worst-student-got-famous-v2.mov` (sha256 `49b294d53ff54b9d9d28e373b8fdb7ebef4d8f04420317baa05494f74e41b483`, 2711 frames, 45.183 s, 60 fps, -14.1 LUFS, -1.6 dBTP, audio md5 `2473b9a4ff6afad27f2dc10a31396120` = v1). Review copy: `X:\Claude Projects\Exports\Her Worst Student Got Famous v2.mov`. v1 (`...mov`, sha `c7d6e6e7...`) untouched.
- His notes -> fixes: (1) JITTER: the classroom plate is ~28 unique fps with 1/2/3-tick irregular repeats -> `build/v2/retime.py` keeps only the unique frames, smooths their capture times, Topaz Chronos x4 (two separate runs 30->60->120), every 60 fps tick takes the nearest sample -> `seq_src/a_class_clean_v1_rt.mov` / `b_ad_v1_rt.mov` (no dedup on the timeline any more) + `build/v2/calm_lock.py` whole-head lock re-run after make_timeline. (2) LIPS: Iris at 540 px input + blend 0.35 (v1 downscaled to 270 px), no Chronos on top, Iris only on the close-up shots (`build/topaz.py`). (3) END SYNC: v1 had merged his clips 22+23 into one wide shot (38-frame source jump lost) -> S23/S24 split at tl 39.183, plate offset -1/60 (clean plate is one frame earlier than the original). (4) GRADE: `rich()` stage in `build/finish.py` (timeline `rich` block; skinp 0.15).
- Re-run rules: make_timeline wipes the calm lock (re-run `calm_lock.py`); a shot change = `stage_a.py render` + `topaz.py --only S<nn>` + `build/v2/finish_per_chunk.sh`; Chronos x4 needs unique-frame input and two separate runs; wait_mem 8000 before each heavy step; one gpu.lock hold per step.
- Open calls for him: the two ad cutaways (S08, S12) are in AW letterbox; the two hug shots follow the midpoint of both faces.

## v1 status (superseded by v2 above) (15 Dec 2026, THE FULL EDIT IS DELIVERED FOR REVIEW; waiting for his notes)
- Review copy: `X:\Claude Projects\Exports\Her Worst Student Got Famous.mov` (= `outputs/her-worst-student-got-famous.mov`, 45.183 s, 60 fps, -14.1 LUFS, -1.6 dBTP, QA PASS). Facts, trade-offs, open calls: `DELIVERY.md`. Title/tags: `TITLE-AND-TAGS.md`.
- Picture lock = HIS live 45.183 s cut. Re-read read-only 15:34, identical to `premiere/readback_1247.tsv`. NEVER save / export / move his playhead; write nothing to his sequence without his go.
- Build chain (all in `build/`): `make_timeline.py` -> `clean_ac.sh` (plate: clock, chat, channel logo out) -> `dialogue.py` -> `stage_a.py` -> `topaz.py` -> `captions/capcut_pass.py` -> `fx/e05_eyes.py` (taps under gpu lock, `detect` on CPU) -> `mix.py` -> `win/finish_chunks.sh` (entry `fx/render_stw.py`) -> `export_cta.py` -> `qa.py` -> `win/deliver.sh`.
- Re-run rules: a change to one shot = `stage_a.py render` + `topaz.py --only S<nn>` + `ONLY="<first frame of its chunk>" bash win/finish_chunks.sh` (see `build/fix_logo.sh`) + `export_cta.py` + `qa.py`; an audio change = `mix.py` first. `layers.json` carries the Hidden Answer and `fx.picks=[E05]`.
- Creative layers (README § 14, 2 of 3): Hidden Answer 28.55-32.58; E05 eye-line match cut 19.55. Offered, not built: Colour Isolate, Ghost Dissolve.
- GPU: every job through `build/gpu_run.sh` (1 s poll on the shared gpu.lock, releases only its own). No git, no Premiere writes, no export of his.
- Skipped on purpose: music (AW Shorts ship without), end screen (off), a third creative layer.

## The plan (`analysis/make_cutjson.py` -> `cut.json` -> `plan_cut.py` -> `premiere/plan.json`)
53.03 s, 1080x1920 60 fps, V1/A1 17 pieces (13 rows), V2 two muted cutaways, 22 markers. File time = VOD time - 1048
(classroom) / - 1244 (chapel). Times below are source seconds (A = VOD, B = ad).

| Row | Timeline | Source in -> out | Who | Note |
|---|---|---|---|---|
| 1 | 0.00-3.97 | A 1249.73-1253.70 | Speed, chapel | follow keys |
| 2 | 3.97-6.73 | A 1058.62-1061.38 | hug, then Speed | picture jumps to Speed at 1060.25 (sound unbroken) |
| 3 | 6.73-8.00 | A 1065.68-1066.95 | O'Connor | |
| 4 | 8.00-10.90 | A 1070.95-1073.85 | O'Connor | |
| 5 | 10.90-14.40 | A 1075.60-1079.10 | O'Connor | V2 12.70-14.40: B 47.00-48.70 Brady on goat |
| 6 | 14.40-16.20 | A 1080.20-1082.00 | Speed, then O'Connor | picture jumps at 1080.83 |
| 7 | 16.20-19.58 | A 1082.32-1085.70 | O'Connor | V2 17.88-19.58: B 23.90-25.60 backflip |
| 8 | 19.58-21.18 | B 25.60-27.20 | Suni Lee (ad sound) | close-up from 25.95; ad music hit ~27.1 |
| 9 | 21.18-24.32 | A 1088.38-1091.52 | O'Connor | |
| 10 | 24.32-30.12 | A 1091.70-1097.50 | O'Connor | |
| 11 | 30.12-34.85 | A 1097.77-1102.50 | O'Connor | name: ear check |
| 12 | 34.85-39.53 | A 1102.62-1107.30 | O'Connor, then Speed | picture jumps at 1106.12 |
| 13 | 39.53-53.03 | A 1130.80-1144.30 | both, one take | fixed window x 877 (holds both faces all take) |

## Differences from the brief
- Length 53.03 s (brief ~52.55): row 8 starts 0.3 s earlier so her "Hm" is whole; rows 1 and 7 a few frames longer.
- Row 8 = B 25.60-27.20 (brief 25.9-27.2): "Hm" is at 25.62-25.89, before the close-up.
- Row 7 cutaway = B 23.90-25.60 (brief 24.0-25.8), so no ad frame plays twice; flip still lands inside row 7.
- Row 5 cutaway = B 47.00-48.70 (brief 47.9-49.6): the brief's window crosses a cut at 48.72 to a shoe close-up.
- Rows 2, 6, 12: the two people are too far apart for one 9:16 window, so the picture jumps to the speaker inside the row.
  Sound is one unbroken take.
- Clip levels are per speaker inside rows 2, 6 and 12 (one row level left one voice far louder), with a short ramp inside
  the pause before the other person speaks (5.26-5.37, 14.91-15.02, 38.27-38.35 s). The brief said one static gain per source.
- Row 10: the first 0.2 s is much louder than the rest of her line (not identified), so that stretch keeps +1.1 dB and
  the clip ramps to +5.4 dB by 0.30 s; otherwise it would clip.
- Row 8 opens on 0.33 s of the ad's wide shot (the flip shot carrying on) before Suni Lee's close-up.

## Levels (`proof/LOUDNESS.md`)
One static gain per source into a -1.8 dBFS limiter (chapel +10.1, classroom +6.9, ad +3.0), then clip trims per row.
**Rows 4, 5, 11 are very quiet in the source (about -36 LUFS: she is off the mic)**: clip trims +11.8 / +11.7 / +10.7 dB, so
room noise is louder there (denoise at the full edit). Row 11 lands at about -18 LUFS (peak limit). Row 2 trimmed -7.4.

## Gate (done, PASS)
- Stream clock: every A row's clock advances by its own length (`proof/clock_rows.jpg`). Upload jump cut before row 13 at
  VOD 1130.73; row 13 starts 4 frames after it.
- Sharpness (PITCH-CHECKLIST § 2): raw upscale is visibly softer than the Prince panels (`proof/anchor_compare.jpg`; its
  "row10 O'Connor" tile is really Speed). After the finish recipe (9:16 -> Iris -> Proteus, short tests) rows 1, 2, 13
  (`proof/anchor_finished.jpg`), 10 and Suni Lee (`proof/anchor_finished_rows8_10.jpg`) read at Prince level, no watermark.
  Small faces (rows 10, 13) come out smooth-skinned. No blurred-fill zoom-out test (the finished tiles did not read "just below").
- Minors: none seen on camera.
- Stream overlays that stay in frame (not steered round, per the logos rule): ISHOWSPEED badge (most A rows), stream clock and
  chat (2b), clock (row 1 first frames, 6a, 12b).

## Checks on the read-back (all from `premiere/readback.tsv` and the audio rebuilt from it, `proof/mix_readback.wav`)
- Source share: A 97.0 % (classroom 89.5 + chapel 7.5), ad 3.0 %. He approved A over 80 %.
- Loudness: chapel -17.00, classroom -17.05, ad -17.54 LUFS; whole cut -17.06, peak -1.80 dBFS. Rows 3 (-18.7) and 11 (-18.0)
  sit low because they hit the peak limit.
- Re-transcribed row by row: matches the table. Hear: row 1 "a note" for "a notebook"; row 11 "Aaron" for "Darren"; row 12
  "also" for "all of a sudden"; row 13 a SECOND "See?" that is not in the table (both passes hear it; one unbroken take).
  "Hm" (row 8) and the first "And" of row 10 are not transcribed but are on the timeline (-14 / -12 dBFS).
- Flash check: no 1-frame flashes, no gaps, row 13 starts after the jump. The scene-detector hits in rows 2, 3, 8, 10, 11, 12
  are camera or arm movement (looked at). Row 8 opens on 0.33 s of the wide shot carried straight on from the flip cutaway.
- Ad music in row 8: none under her words (-49 dBFS in the pause after "Hm"); a drum swell starts after "cute" and runs into
  the last 0.3 s of the row (-10 dBFS). Left in.
- Cutaway ends and the sequence end sit 0.1 ms past their frame (the placement nudge; the dorka kit too), so a cutaway may
  hold one extra frame of its own shot past the V1 cut.
- A REBUILD from `plan.json` does NOT reproduce the ramps: `place.tmpl.js` ignores the rows' `lkeys` (2a, 6a, 10, 12a).
  Teach its `level()` to use `lkeys` before any rebuild, or row 10 clips at its start.
- All clips speed 100 %. Premiere reads each clip's source OUT 0.25 s past its end (the placement pads, then trims the end);
  the earlier dorka kit reads the same. Use end minus start for length.

## Spots to check by ear
Row 11 name; row 8 Suni Lee's "Hm, that's cute" (drum swell after it); row 13 second "See?"; row 12 "all of a sudden"; row 1 "notebook", in and out; row 2 in and out; row 3 in; row 9 out;
row 10 in (quick soft "And"); row 12 out; row 13 in and out.

## Cost / log
- Quoted about 1.5 % of the week.
- 02:09 kit copied from `projects/dorka-last-pup-cup/`; downloads through pace.sh, no bot page, no captions.
- Source files (`raw/`): classroom and chapel h264 1920x1080 59.94; ad h264 1920x1080 ~23.976. Mezzanines 60 fps CFR.
