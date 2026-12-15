# RUN: speed-teacher-worst-student (AW Short, "Her Worst Student Got Famous 😭")

## ▶ STATUS: resume here (15 Dec 2026, THE FULL EDIT IS BEING BUILT: his go "go full edit bas style + creative effort editing", ~12:40 PKT)
- Picture lock = HIS live 45.183 s cut (read-only read-back 12:47, `premiere/readback_1247.tsv`: V1 25 clips, V2 2 commercial covers; spans = in + dur).
  Re-read and diff it right before the final render (`python -I premiere/run_window.py --readback`, premiere.lock). NEVER save / export / move his playhead.
- Build = forked Dorka engine (`build/FORKED_FROM.txt`): `build/make_timeline.py` (his cut -> timeline.json / track.json / pieces.json), `build/levels.json` (measured per-clip dB
  on top of his A1 keys), `build/clean_ac.sh` (classroom plate with the burned-in clock + chat median-filtered out -> `seq_src/a_class_clean_v1.mov`), `captions/` (words_stw.py,
  captions.txt), `build/layers.json` (Hidden Answer), `build/fx/` (E05 eye-line match cut at 19.55: `e05_eyes.py` then `render_stw.py`).
- Order: dialogue.py (done) -> stage A -> Topaz -> caption pass (capcut_pass) -> `e05_eyes.py` -> mix.py -> `win/finish_chunks.sh` -> export_cta.py -> qa.py -> `win/deliver.sh` (review copy to Exports only).
- Creative layers (README § 14, max 3): A1 Hidden Answer at "What's his name? ... Darren Watkins" (tl 28.55-32.58); A2 E05 at 19.55. Offered, not built: Colour Isolate, Ghost Dissolve.
- Faces: lips target y858 by zoom (OC 2.30, Speed 2.70, SP1 1.78, hug 1.94 / 2.80) + <=200 px mirror-filled top band; the cost is zoom vs his 177.78.
- GPU: all jobs through `build/gpu_run.sh` (1 s poll on the shared gpu.lock). No git, no Premiere writes, no export.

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
