# RUN: aj-near-and-dear (AW Short, "Anthony Joshua near and dear")

## ▶ STATUS: resume here (14 Dec 2026, shake note)
**His note "camera is shaking too much on the overlay when he's getting out" is fixed: shots x1 (7.53-10.4) and x2 (12.7-15.0).
Preview = `preview/Anthony Joshua near and dear - full edit (preview v3).mp4`. Premiere V1 has `fe/aj_full_x1_v3.mov` + `fe/aj_full_x2_v3.mov`
(14 clips, no gaps, end frame 2118, read back and frames checked; audio and other layers unchanged; not saved, not exported). Closing-shot question still open (leave that shot as is until he answers).**
- Method: `fe/cam.py` / `cam2.py` (camera path from the static background) -> `cam_mix.json` -> `CAMF=cam_mix.json stab.py render 1.14 1.14`
  (smooth virtual camera, similarity only, no face warping) -> `render.py range 452 624 ...` and `range 762 900 ...`.
  Measured on the car door: typical frame-to-frame jolt 3.8 px -> 0.7 px, the big jolts 21 px -> 2-3 px.

## Earlier: preview notes round (14 Dec 2026)
**His 5 notes on the phone preview are fixed in the files; preview = `preview/Anthony Joshua near and dear - full edit (preview v2).mp4`.
Premiere "full edit" updated 14 Dec ~01:05 and read back (frames in `fe/frames/`, his view restored). Not saved, not exported.
End scraps removed: V1 14 clips and V3 1 clip, sequence ends exactly 35.3 s. Open question to him: steady the closing shot too?**
- New files: `fe/aj_full_picture_v2.mov` (opening p1/p2/sky on ONE static framing: the source camera never moves, the per-frame head tracking was the shake;
  house glow bars on SUV, friends, table tennis), `fe/aj_full_captions_v3.mov` (house morph, DELAY 0; 0.45 s fade-out at 2.32 and 33.67),
  `fe/sfx3/` + `fe/mix_full_v3.wav` (`sfx2.py`: the template's soft swishes, one per entrance; subscribe prompts now 23.8 and 29.5 s so the click clears the swish).
- p3-p7 still use head tracking (he named only the opening shots).

- Picture/layers are code-built in `fe/`: `plan.py` (shots) -> `prep.py` (Topaz) -> `track.py` (head lock) -> `render.py` (AE grade layer 43, zooms,
  eye-zoom flash into the flashback, SUV + BBC friends stills, colour drains on "killed") -> `capalpha.py` (captions) + `lt.py` (date lower third) + `sfx.py`.
  `place_full.py` = the one Premiere window (clone of his raw cut; A1/A2 untouched; V1 picture segments, V2 lower third + 2 subscribe prompts, V3 captions, A3-A5 SFX).
- A re-render gets a NEW file name (never overwrite a file Premiere imported).
- New footage/stills: X upload x.com/acdmma_/status/2005636288368759067 (`dl_x/x_acd.mp4`), NY Daily News crop of the AP wreck photo (`dl_pics/nydn.jpg`),
  BBC photo of Joshua between Latz and Sina (`dl_pics/p_bbc.jpg`). He asked for the friends photo and the wreck photo by name; the rest of the hard line stands.
- The pool photo he pointed at is Joshua + Latz only (`dl_pics/p_myl.jpg`), so the three-person BBC photo is used. No HQ clip of AJ and Latz having fun found:
  table tennis stays. Row 7 (Roberto) still out: `youtube.BLOCKED` up.

**Superseded, first full-edit pass (13 Dec ~18:10):** V1 14 picture clips, no gaps, end 35.300 (shot 5 = `aj_full_suv_v2.mov`); V2 `aj_full_lowerthird_v2.mov` + 2 subscribe
prompts (23.2 s, 29.1 s: moved off the rescue and "killed" lines, a judgement call); V3 `aj_full_captions_v2.mov`; A1/A2 identical to his; A3/A4/A5 SFX.
His active sequence and playhead restored after every window. Frames read back from Premiere: `fe/frames/`. Mix check from a rebuilt mix (not a Premiere
export): -17.2 LUFS, peak -1.6 dBFS. The v1 captions / lower third / full-picture SUV shot are superseded (ffmpeg 8-bit alpha showed dark streaks in
Premiere: encode overlays with `-alpha_bits 16`).

## RAW CUT record (before his edits): what was on the timeline (source times; full table in `premiere/READBACK.md`)
| Row | Timeline s | Sound | Picture |
|---|---|---|---|
| 1-2 | 0.00-3.10 | presser 05:03.10-05:06.20 | same |
| 3 | 3.10-5.20 | Sky 00:00.00-00:02.10 | same |
| 4 | 5.20-13.60 | ITV 00:00.60-00:09.00 | same |
| 5 | 13.60-18.63 | BBC 00:13.25-00:18.28 | ITV 00:09.00-00:14.03 (video only) |
| 6 | 18.63-20.68 | ITV 00:34.73-00:36.78 | ITV 00:14.03-00:16.08 (video only) |
| 8 | 20.68-23.13 | presser 05:29.50-05:31.95 | same |
| 9 | 23.13-29.33 | presser 05:33.00-05:39.20 | presser; V2 table tennis 25.43-29.33 (ITV 01:13.0-01:16.9, video only) |
| 10 | 29.33-31.83 | presser 05:39.80-05:42.30 | same |
| 11 | 31.83-44.08 | presser 05:43.10-05:55.35 | presser; V2 Netflix 34.53-39.43 (02:49.4-02:54.3, A2 muted) |

## Where it differs from BUILD-BRIEF.md, and why
- Rows 5, 6, 8, 11: in/out points moved by 0.1-0.3 s, because the brief's times would have clipped a word ("Two", "accident", "36", "dear"). Rows 5-6 picture runs
  longer with the sound; it still ends before ITV's dissolve to the wreck photo (16.20 s).
- Netflix crop: left edge x=241, not 300-330. The brief's crop cut Joshua's face at 02:49.4-02:52.2. Fury is still out of frame.
- Sky crop centre x=907 (the anchor's face), not the brief's figure.
- Presser voice: clip Level alone could not reach the news rows' loudness (peak-limited). `seq_src/aj_presser_v2.mov` carries a baked per-row gain into a
  -1.8 dBFS limiter (max 7.6 dB of limiting on peaks; 1-5 % of samples reduced more than 3 dB). Picture is a stream copy of v1. Clip Level on these rows is 0 dB.
- Table tennis is a pre-built 1080x1920 composite (strip fitted to width over blurred bands): `seq_src/aj_tt_v1.mov`, scale 100.
- Labels are MARKERS only (positions and text in the marker names). The cost was not quoted before the job (SESSION-START asks for it).

## Checks run
- **Readback vs plan and brief:** every clip's start, end, source in, Motion, Level and enabled state: no mismatches (`premiere/READBACK.md`).
- **Frames from Premiere** at 7 points (`proof/frames/contact.jpg`): crops as planned, no black gaps.
- **Hard line (pass):** ITV 00:00.60-00:16.08, every one of 388 frames; table tennis, all 98; Netflix, every 2nd of 294; all at about 27-36 % size.
  Native-size samples: ITV about every 0.8 s, 2 Netflix, 1 table tennis. NOT every frame at native size. Seen: one continuous shot of Joshua, alive, being
  helped out of the vehicle among onlookers filming him; no other victim, blood, wreck still or friends' photos (`proof/gate/`).
- **Audio:** every row -17 LUFS, whole mix -17.08 LUFS, peak -1.8 dBFS (`proof/LOUDNESS.md`, `analysis/mix_check.py`). R5/R6 picture has no audio stream, the
  table-tennis clip has none, Netflix A2 is muted: no stray voice under rows 5, 6, 9, 11.
- **Words:** the rebuilt timeline audio transcribed row by row (`analysis/mix_asr.py`): every line's words are there. Nothing was listened to by ear.
- **SOP rule 1** (`source_share.py`, ITV's two files added together): presser 60.1 %, ITV 23.7 %, BBC 11.4 %, Sky 4.8 %. Voices: Joshua and the Sky anchor on
  camera, ITV and BBC voices. Pass.

## For the next pass
- Captions come from the final-mix words. Whisper mishears "Latz is cool" as "that's his call", "Sina" as "seeing him"/"Cena", "until" as "tall"; use the brief's § Words.
- ITV's burned-in "/ @AKINYEMIABDULQ1" credit shows in the crop at about 6.8-9.5 s on the timeline: the "ITV News" label goes after it (marker is placed there).
- Row 1: he is smiling as he looks down and drops his head. It is the brief's in-point; with sound off it can read as a laugh.

## Files
`raw/` (copies) · `seq_src/` (clips on the timeline; netflix is used straight from `raw/`) · `premiere/` (`plan.json`, placement scripts, `readback.tsv`,
`READBACK.md`) · `analysis/` · `proof/` · `asr/`.
Build order: `analysis/plan_cut.py` → `analysis/level_presser.py` → `premiere/run_window.py --run` (one-shot, refuses over an existing sequence) → `analysis/verify.py`.
