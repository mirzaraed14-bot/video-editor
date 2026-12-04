# RUN: "Family Friendly Nick's Final Day" (AW Short, NickEh30 Part 3, GTA 6)

## ▶ STATUS: resume here (4 Dec 2026, 03:34 PKT): STOP 2 final (v5, face colour fixed) BUILT, waiting for Affan's review
- **Final:** `outputs/aw-nickeh30-final-day-v5.mp4`, copy `X:\Claude Projects\Exports\aw-nickeh30-final-day-v5.mp4`. 37.233 s, 1080x1920 at 60 fps, 2234 frames, -13.7 LUFS, -1.3 dBTP,
  sha256 `78030c4dbbdbd23bf26e7082ff6035743c4dcbc4bf73b5e23632ee00669f44c9`.
- **Fallback: v4** (`outputs/aw-nickeh30-final-day-v4.mp4`, copy also in Exports, sha256 `b89a9bab722aa6c800ae38e9983f845f672c3d1458dceabdefc8d8aaf08f5203`): the same edit with the old grade
  (lipstick-red lips). v1-v3 are superseded (their export copies are in `X:\Claude Projects\Exports\_superseded\`): v1 had a game icon cut off at
  the edge of the Day 1 face cam and two captions spilling a frame past a cut; v2 had the picture 1-2 frames late in places on seven
  face clips; v2 and v3 had two late captions.
- Built **in code from HIS trimmed sequence** (37.233 s, 2234 frames): `premiere/READBACK-his-trim.md`. Read-only read-back 23:18
  (3 Dec), read again 00:16 (4 Dec): identical. At 02:37 this PC had had no keyboard or mouse input since 00:08, so that re-read
  still stood. Nothing in Premiere was written, switched, saved or exported; his playhead untouched.
- **Next: his review.** Nothing is running or waiting from this build. Questions for him are in "STOP 2: defaults taken".

## v5: the lips (the hub's v4 gate, 4 Dec)
- **Defect:** lips bright red with a red outline (clearest on 12b and 14b), skin orange; the camera picture has neither.
- **Stage:** the grade (`v1/build/finish.py grade`), not Topaz: camera crop, Iris output and composed plate match. The PRE sharpen bands
  ran per RGB channel (red outline round the lips, teeth turned cyan, a* about +5 -> -15); the look and post LUT then raised lip and skin
  saturation (lips up to 1.9 x the camera picture, on Valkyrae's close-up).
- **How many shots:** measured on all 19 face shots, v4 broke the rule on lips or teeth on every one of them, not only the four reported
  (Valkyrae's close-up, Vpa, worst), so all 19 are changed.
- **Fix:** on every face shot the PRE sharpen bands act on **luma only**, on the face picture's rows (`levels.json pre_sharp_luma`); a
  saturation pull-back on warm skin and lip pixels on ten shots (`face_sat`: 2 0.85, Va 0.82, Vpa 0.72, Vpb 0.82, 8c1 and 8d 0.88, 12a, 12b, 14a and 14b 0.85);
  PRE sharpen at 0.4 on Vpa (at full strength it left Valkyrae's lips plum-dark). Same-camera jump-cut pairs carry the same values.
- **Numbers, against the camera picture itself, same pixels, all 19 face shots** (`v1/proof/camera_aligned_v5.tsv`, `build/aligncheck.py`):
  lip saturation 0.95-1.28 x (v4 1.18-1.95), lip redness a* -3.5 to +4.7 (v4 +3.8 to +26.8), skin saturation 1.03-1.41 x (v4 1.16-1.58),
  teeth a* -5.0 to +1.5, so never cyan (v4 -22 to -6). Before the grade the composed picture is 0.99-1.07 x on lips, 1.00-1.17 x on skin.
- **Over my limit (lips 1.20 x, skin 1.25 x) against the camera, 6 shots:** lips 01_2 1.28, Va 1.26, 8d 1.25, Vpb 1.23; skin 11_7a2 1.41,
  8b 1.35. On the composed-picture basis the fix was tuned on (`face_colour_v5.md` / `.tsv`), only 11_7a2 skin is over (1.36). On 11_7a2
  the cheek sample is a small shadowed strip beside the mic (real on that patch, not re-sampled on wider skin), and its grade is that of
  7a1 and 7a3 either side (`proof/cheek_11_7a2.png`).
- **Skin hue (the "orange" on 12b):** its saturation is fixed (1.27 x -> 1.04 x) but its hue is not: camera 55, v4 58, v5 60. Skin in v5 sits
  0-7 degrees warmer than the camera, median 5 (v4 2-8, median 4); that comes with the house look and LUT, left alone. 12b looked natural
  on the still at frame 1887.
- **Pictures:** `lip_compare_v5.jpg` (composed | v4 | v5 on five frames), `pairs_v5_1..4.jpg`, `face_colour_v5.jpg`; where the red came in:
  `lip_stages.png` (before Topaz | after | composed | v4), `lip_grade_split.png` (the grade taken apart).
- **Flicker:** none added that a number finds (not a viewing): on the ten shots with the pull-back, frame-to-frame colour change on the
  face rows is below v4's on every one (`proof/flicker_v5.tsv`).
- **Everything else as v4:** same plate, captions and audio (audio stream md5 identical, `927183f45094552b84e3cf821e0f7f07`); the timeline differs only
  in the two new keys and Vpa's pre_sharp. Of the six game-only shots, Vb and Vc encode identically to v4, and a graded frame from each of the
  other four is bit-identical before encoding (their small encode differences in `proof/samecheck_v5.tsv` are the encoder following changed
  shots). The gameplay half of the splits differs by 1 level at most (frames 1080, 1990).
- v4's build files are in `v1/build/bak_v4/` (finish.py, levels.json, timeline.json, make_timeline.py, centers.json, zoom_layers.json).

## STOP 2: what the final does
- **His trim vs STOP 1:** 25 V clips in the same order; 6, 8c4, TG1, TG2 removed; only Motion values changed.
- **Layouts:** split with a white glowing seam line on 1, 4a, 4b, 7a-7b, 8b and 13 (Day 1); letterbox on every single-panel shot he
  framed (2, 4c, Vb, Vc, 8a, 8c1-8d); full frame on Va, Vpa, the slow-motion Vpb and the green-screen goodbye (12, 14).
  His Motion framing is kept on every clip.
- **Day 1 split (beat 13):** `nick_c61_1118_1631.mp4` from t 45.25 s = **Day 1 VOD 2932380541, about 6155.3 s** (clip audio matches the
  Day 1 VOD at r = 1.000: `day1/prove_day1.json`). Gameplay top, face cam bottom (cam crop x 76, which drops a game icon that sat cut
  off at the frame edge). Local file; nothing was pulled from Twitch or YouTube.
- **Green-screen still replaced:** the real video from that same frame (source e frame 16830, full decode) at **0.8x**, under
  Valkyrae's audio.
- **Captions:** 54, one base at **y 1012** (glyphs about 993-1031) on every layout. Timed from wav2vec2 on the final dialogue stem,
  8 onsets set by hand from the envelope (`captions/fix_times.py`), "SH*T" asterisked.
- **Labels:** NICKEH30 (2.0-4.3 s), VALKYRAE (7.4-12.6), VALKYRAE · 29 NOV (12.7-17.1).
- **Motion:** 18 push-in runs; 7 house transitions (7.33 peach, 12.65 pink, 17.17 purple, 25.28 green, 29.68 peach, 32.58 pink,
  34.62 purple).
- **Sound:** his A1 at his in/outs, 6 ms de-click ramps on every butt joint, whooshes peaking on the 7 transitions, soft swishes on the
  2 split entrances and 3 labels, a sub drop on the slow-motion entrance, 2 subscribe cues. **No music.** `v1/audio/mix1_report.json`.
- **Subscribe prompts:** 17.25-20.05 s over the gameplay just above the seam; 29.75-32.55 s in the kit position over his chest and hands.
- **Picture:** Topaz Iris-3 on the face shots; a grade level per shot (`v1/build/levels.json`; the v5 face-colour change above). Chronos duplicate-frame repair stays on
  01_2, 22_13, 23_14a, 24_14b only (plus the 0.8x slow motion). It is off on 03_4b, 10_7a1, 12_7a3, 15_8b, 16_8c1, 19_8d, 21_12b
  (it re-timed new frames by 1-2 f, picture late: `proof/tz_lag.tsv`; `topaz.py` NO_FI) and on 02_4a, 05_Va, 08_Vpa, 11_7a2, 20_12a
  (wrong frame count back). Those clips keep the source's held frames.

## STOP 2: QA (v4, rerun on v5)
- **v5 rerun (every clip):** A/V sync PASS 25/25, `sync.tsv`, `tz_lag.tsv` and `caption_sync.tsv` identical to v4's (`proof/v4/`); head joins within
  0.3 px of v4's (14a>14b still unfittable); 2234 frames decoded, no single-frame flash, no mid-shot brightness step, near-black only in the
  purple dips; shot sheets `proof/shots_1..4.jpg` regenerated. The word check below was not rerun: the audio stream is bit-identical.
- **A/V sync, every clip: PASS 25/25** (`proof/sync.tsv`): picture at offset 0 against the raw sources (sampled frames), audio within
  0.1 ms. The 0.8x slow motion and the Day 1 picture carry no lip claim (their audio is checked). Topaz timing frame by frame
  (`proof/tz_lag.tsv`): every new input frame at offset 0 except 1 of 64 on the Day 1 crop.
- **Captions:** against forced alignment median -0.033 s, worst 0.083, none over 0.1 (`proof/caption_sync.tsv`; two energy flags,
  "WHAT A RUN" and "TO STREAM IT", are the detector hitting a later consonant). That table cannot see a word the aligner put LATE,
  so every caption start was also looked at on a spectrogram (`proof/caption_starts_1..3.png`): v3 had two late ones, "ENDS HIS
  SPREE" (0.2 s) and "AND I" (0.35 s), fixed in v4. The only stretch of 0.12 s or more with no caption is the laughter split,
  23.27-25.27 s (`proof/caption_gaps.txt`).
- **Word check: large-v3 NOT RUN** (4.7-4.9 GB RAM free with Premiere open; the rule needs 8). Stand-in: faster-whisper medium.en +
  wav2vec2 on the final mix (run on v3; v4's audio stream is bit-identical, md5 `927183f45094552b84e3cf821e0f7f07`): 122-123 of the
  129 caption words matched (`proof/WORDCHECK.md`). Differences: "gonna" for "going to" (twice) and the spelling "Nick A30"; a faint
  "So" at 1.88 s (CTC score 0.02; by ear to settle); "Oh" plus six "no" where the captions show four (22.2-23.3 s); no "I" heard at
  35.27 s (his trim leaves it very short). "the" crossing the 26.40 s cut is an aligner artifact (room tone before the cut).
- **File:** all frames decoded; no single-frame flash, no mid-shot brightness step; the near-black frames (1029-1034, 2075-2078) are
  the purple dip. Shot sheets `proof/shots_1..4.jpg` (first, middle, last frame of every shot): no child, no promo frame, no chat or
  viewer counts.

## STOP 2: the hub's four extra items
1. **Head lock**, every same-camera join in his cut, glasses/eyes box on the delivered file (`proof/head_joins_face.txt`):
   - 4a>4b +2/-1 px; 7a1>7a2 -1/0; 7a2>7a3 -1/0; 7a3>7b +4/+1; 12a>12b -2/-1 (he drifts +3 px a frame there). Scale within 1.1 %.
   - **14a>14b has no usable fit** (template r 0.29): he turns his head between the two takes. YuNet eyes about -9/+17 px, eye
     distance x0.83. Reframing cannot fix a head turn.
   Use this file, not `head_joins.tsv`: that script's wider box also takes in the background and read -1.5 px and -7.9 px on
   identical frames of the 12a>12b join.
2. **Time bases from a full decode** (select by decoded frame index) for every source, the slow-motion start and the Day 1 clip;
   beat 2 uses the true base 31224.968.
3. **Joins:** 6 ms ramps (4 ms asked) on every butt-joined edge. Labels and subscribe prompts fade in and out a few frames or more
   off the picture cuts rather than exactly on them. No single-frame picture flash was found (that test reads whole-frame brightness,
   so it cannot see a caption). **Captions do not all end on the cuts:** each holds until the next one starts, so some linger on the
   next shot after their words have ended (defaults, item 12). Longest face-only run is 4.5 s (12.65-17.17: Valkyrae's cam, then
   the slow-motion shot of Nick), with a label and captions on it.
4. **Subscribe prompts** never on chin, mouth or caption (checked on graded frames); free RAM and commit read before heavy steps.
   (Same positions and times in v5.)

## STOP 2: defaults taken (overrule with a word)
1. Slow motion on the replaced still is 0.8x.
2. The Day 1 moment under beat 13 is my pick; his mouth moves a little there while the final-day line plays.
3. **No hook card, no "DAY 1" label, no stats card** on beat 13. Want any?
4. Caption base y 1012: between his nose and upper lip on the three letterbox face shots; on splits it sits just under the seam line,
   not on it; on the full-frame faces it sits below the mouth, over the chin or neck.
5. The "VALKYRAE · 29 NOV" label stays over the slow-motion shot of Nick, because it is still Valkyrae's audio.
6. "sh*t" is asterisked in the caption; the audio is **not** bleeped.
7. The motto reads "And I never back down, never give up, and keep on being amazing." (his trim took "hope you guys").
8. The thin game sliver his crop left on 8c1/8d is dropped (face only).
9. A1 was muted in his sequence; read as a Tella setting, the final uses it.
10. The house pink transition is a white flash: it whites the whole frame, Valkyrae's face and the Day 1 cam included, for a moment at
    12.65 and 32.58 s. (His "faces never flashed out" note was about grades.) Swap those two for a non-white transition?
11. A 35 ms fade-in on the head of beat 13.
12. A caption holds until the next one starts, so seven linger 2-7 frames (up to about 0.1 s) past a cut after their words end:
    GUY EVER (9.12), CHILL AND COOL (Valkyrae's line, onto Nick's split, 17.17), REAPER (18.98), ENDS HIS SPREE (20.95), NOW (22.12, onto
    the letterbox gameplay), MURDERER (28.12, onto Nick's face), JUST LIKE THAT (29.68, onto the green screen). End them on the cut?
13. v5 sharpens **luma only** on faces; on the full-frame face shots that is the whole picture, background included. **Vpa**
    (Valkyrae's cam) also has the first sharpen at 0.4, so that whole frame is softer than v4. You once turned down an unsharpened
    grade as too soft: say if Vpa reads soft.

## STOP 2: not verified
- **Nothing was heard** (silence rule): mix balance, whoosh and swish timing, the de-click ramps, the 35 ms fade-in, the words.
  Three spots to listen to first: **34.6-35.4 s** ("AND I" now starts on the voicing right after the cut; neither speech model
  heard the "I" at 35.27); **1.88 s** (the faint "So" before "I'm"); **22.2-23.3 s** ("Oh" plus six "no" heard, four captioned).
- **large-v3 word check not run.** To run it when RAM allows, from this folder:
  `bash v1/build/asr_final.sh projects/nickeh30-final-day/outputs/aw-nickeh30-final-day-v5.mp4` (that path is read from the repo
  root; the script writes `v1/proof/WORDCHECK.md` itself, over the stand-in's).
- **Motion not watched at real speed:** zooms, transitions, the slow motion and the follow crops were checked on stills and numbers.
- The twelve clips without Chronos duplicate repair (seven switched off, five that returned the wrong frame count) keep the cam's
  held frames; whether that reads as stutter is untested at speed.
- Valkyrae's face on Va is a small crop of her box scaled up, so it is soft.
- Minors, promo frames and chat were checked on sampled frames, not on all 2234.
- Face colour was measured on up to 3 frames a shot and looked at on stills, not in motion (the flicker figure is a number, not a
  viewing). Lips sit 4-9 degrees of hue warmer than the camera's (less pink, more brick; v4 0-8). Lips against skin are darker than in
  the camera by up to 7 L* (8d 7, 7a1 and 8c1 6, Vpa 5, 12a 3; v4 5, 6, 4, 7, 0); they looked natural on stills at frames 1717 and 1887.
  Skin brightness is as v4 (from 10 L* under to 11 over the camera's, by shot): the grade's lift was not changed.

## STOP 2: rebuild
`v1/build/`: cut.py → crops.py → topaz.py → pieces.py → plate.py → faces.py → audio1.py → make_timeline.py + `finish.py centers` →
`captions/` (align, fix_times, make_plan, then postplan exactly once, caps.sh) → mix.py → final.sh <tag> → qa_run.sh <tag>,
headface.py, captions/gap_scan.py, wordcheck.py, facecolour.py (masks, grade, stats), aligncheck.py, flickcheck.py, samecheck.py, pairs.py. Word check: asr_final.sh (large-v3) or asr_med.py (weaker stand-in).

---

## STOP 1 history (status as of 3 Dec 2026, ~17:40 PKT; superseded by the STOP 2 block above)
- **STOP 1 raw cut is PLACED** in Affan's open project (ABW11): sequence **`Family Friendly Nick's Final Day - raw cut`**
  (id `970b096f-14d3-445a-aab4-f8ec272c1b04`), bin of the same name. **Project NOT saved: he presses Ctrl+S.**
  At 17:36 the project file on disk was still the 15:52:58 one; Premiere (same process) was responding; the newest auto-save
  found was 16:39:35, after the placement. The sequence was last read back right after placement.
- The timeline holds the **v1 audio, which can click at some cuts**. Click-free **v2 files are made and proved but NOT in
  Premiere** (see § De-click). **Swap only after Affan says yes** (the sequence was already handed to him).
- **Word check on the joined A1: NOT RUN.** The waiter gave up at 17:35 (see § Word check). Nothing is waiting or running
  from this build now. To run it later: `bash premiere/asr_when_free.sh`, then `python -I premiere/asr_diff.py`
  (writes `proof/WORDCHECK.md`).
- Swap, after his yes **and** a word check on the current joined A1: `python -I premiere/run_swap.py --go` from this folder
  (it refuses without the check).
- Hub's answers (~16:51): placement logged in HUB.md; the 31224.968 base is accepted; it will put the +2.89 s and the
  shorter cuts to Affan, so nothing is trimmed here; never start large-v3 under 7 GB free while ABW11 is unsaved; do not
  close or nudge his apps; fix the old "STOP 1 NOTES" marker only in a next Premiere window (the swap's markers already
  carry the corrected text). Closing hub line sent and delivered 17:39 (no further
  line is owed).
- Next: Affan's review. No head lock, Topaz, zooms, grade, captions, graphics or SFX before he answers.

## What was placed
- 24 clips on V1 with linked A1, one baked mezzanine per clip, **55.45 s** (3327 frames), 1080x1920 at 60 fps, speed 1,
  clip level 0 dB, nothing on V2-V4 or A2-A4, 16 ASCII markers (hook card, labels, CTAs, later-stop graphics, by-ear list).
- Window 16:36:22-16:36:45 PKT under `premiere.lock` (idle gate before and inside the lock; he had been idle 694 s).
  His active sequence **`Sequence 35`** (`46b8fc60-32f8-41be-a7f7-c53530f48cf8`) and playhead ticks `27370224000000` are
  identical before and after (`premiere/run_window.log`). `Sequence 02` (the clone template) still has 26 clips. Sequences 93 → 94.
- Never saved, exported or `app.open`ed. The open project file on disk was last written 15:52:58, before the window
  (checked again 16:50: unchanged; Premiere responding, 28.7 GB committed).
- The AW hub's low-memory warning arrived **after** the placement. Free commit was not read before the window; it read
  1.2-1.3 GB within about a minute of it, under the hub's 3 GB line.
- The shared `dialog-watch.py` was **not running** (0 processes) during the window. We did not start our own; all 24 imports returned.
- Premiere reads each clip's out-point ~0.2 s long after the end is pinned (known quirk, `lanes/premiere/lab-notes.md`).
  Start, end and in-point are exact (`premiere/READBACK.md`).

## Clips (timeline order)
"Diff" = my edge minus the brief's, in seconds. Edges were measured on the silent envelope against the existing large-v3 words.

| clip | timeline (s) | source span | diff in / out | picture | gain (dB) |
|---|---|---|---|---|---|
| 1 | 0.000-1.900 | VOD 31066.218-31068.118 | -0.05 / +0.07 | game top, his cam below | +3.8 |
| 2 | 1.900-4.600 | VOD 31258.318-31261.018 | -0.01 / +0.11 | same layout | +0.5 |
| 4 | 4.600-8.033 | VOD 31834.335-31837.768 | -0.10 / +0.14 | same | +4.5 |
| 6 | 8.033-11.383 | VOD 32307.385-32310.735 | -0.12 / +0.21 | same (very dark source) | +8.2 |
| Va | 11.383-13.167 | s1390 file 24.283-26.067 | -0.01 / - | Valkyrae's box, full height | +1.4 (one window V) |
| Vb | 13.167-15.283 | audio s1390 26.067-28.183 | | execMethod kill over a dark blurred twin | |
| Vc | 15.283-16.700 | audio s1390 28.183-29.600 | - / +0.09 | nickCrazy penthouse throw | |
| Vpa | 16.700-19.433 | valkvod file 12.383-15.117 | +0.11 / - | Valkyrae's own cam | +4.1 (one window Vp) |
| Vpb | 19.433-21.733 | audio valkvod 15.117-17.417 | - / +0.12 | STILL of Nick (VOD ~33140.5), 2.5 %/s push-in | |
| 7a | 21.733-26.683 | VOD 32897.135-32902.085 | -0.07 / +0.01 | game top, cam below | +1.1 (beat 7) |
| 7b | 26.683-27.850 | VOD 32904.535-32905.702 | -0.15 / +0.26 | same | |
| 8a | 27.850-31.717 | VOD 32929.052-32932.918 | 0 / 0 | same | +3.2 (one window 8a+8b) |
| 8b | 31.717-36.800 | VOD 32932.918-32938.002 | 0 / 0 | the roll, continuous with 8a | |
| 8c1-8c4 | 36.800-42.017 | VOD 32949.318-32956.452 (3 pauses cut) | -0.10 / +0.14 | same | +4.2 |
| 8d | 42.017-43.583 | VOD 32957.668-32959.235 | -0.12 / +0.09 | same | +5.9 |
| 12 | 43.583-46.733 | VOD 33142.318-33145.468 | -0.09 / 0 | his face, full height, follow crop | +6.1 |
| 13 | 46.733-48.767 | VOD 33180.935-33182.968 | -0.05 / +0.04 | dark blurred still, no face | +6.9 |
| TG1 | 48.767-50.467 | 8jdUt file 2.867-4.567 | -0.01 / 0 | game top, his cam inset below | -1.3 (TG) |
| TG2 | 50.467-51.633 | 8jdUt file 8.467-9.633 | -0.01 / 0 | game top, his cam box below | |
| 14a | 51.633-52.567 | VOD 33283.485-33284.418 | **-0.46** / +0.01 | his face | +7.1 (beat 14) |
| 14b | 52.567-55.450 | VOD 33285.335-33288.218 | -0.05 / 0 | his face | |

Every beat is -14.0 to -14.4 LUFS with true peak at or under -1.5 dBFS; the limiter touches at most 0.15 % of samples
(`premiere/gains.json`). No music bed. No end screen. Nick's outro promo (VOD ~33289.5) is past 14b and its handle.

## Proofs
- `proof/VERIFY_MEZZ.md`: all 24 mezzanines PASS. Picture at in / middle / out matches a fresh full decode of the claimed
  source frame (PSNR 39-41.5 dB, peak at offset 0; some neighbours are identical frames; Vpb and 13 are stills). Audio
  cross-correlates with the full-decoded source at **lag 0 samples** (r >= 0.9917). Continuous joins (8a|8b, Va|Vb|Vc,
  Vpa|Vpb) are sample-identical.
  - Limit: the picture reference is composed by the same `render.py`, so it proves source frame and timing, not layout.
  - Limit: Va's in-point picture margin is only ~0.3 dB; its lip sync rests on audio lag 0 plus the earlier mouth check.
- `premiere/READBACK.md`: PASS (24 + 24, no gap, V1 = A1, in = handle, speed 1, markers as planned).
- `proof/sheet_01..15_*.jpg`: one silent frame sheet per beat (every 5th kept frame, every frame at the edges, some handle
  frames; not every frame was viewed). No child on any sheet. No promo frame or burned live caption. Kills inside the crop,
  no pool frames. TG title gone and held frame clean. Beat 6 shows the game's own PlayStation "PICK UP" prompt (kept).

## Word check (joined A1, one large-v3 pass)
- `proof/joined_a1.wav` rebuilt from the **v2** files (55.45 s, exactly the kept audio of the 24 clips).
- **NOT RUN. `proof/joined_asr.json` does not exist, so "Done =" item 3 is incomplete on this one point.**
- The waiter (`premiere/asr_when_free.sh`) needed free commit >= 7 GB, free RAM >= 8 GB (his rule after Premiere hung),
  VRAM >= 3500 MiB and neither GPU nor ASR lock held. It ran 16:49-17:35 and gave up (log `premiere/asr_joined.log`):
  - 16:49-17:05: free commit 2.6-4.5 GB.
  - 17:06-17:24: free commit 7.5-16.7 GB, free RAM 4.6-6.8 GB; another session held a lock 17:17-17:22.
  - 17:25-17:35: free commit 5.6-8.4 GB, free RAM 1.7-3.9 GB.
  - Free RAM peaked at 6.9 GB in the whole wait, never 8. VRAM was never the blocker.
- At 17:37 both locks were held by another session (`gta6-more-story seam ASR`, taken 17:35:18); free commit 3.9 GB, free
  RAM 2.4 GB. Premiere's own commit read 15.5 GB at 17:36 against 28.7 GB at 16:50; Photoshop was still open (6.0 GB).
- To run it: wait until the other ASR job is done and RAM is free. Saving and closing Premiere (and Photoshop) is the
  surest way to free it; closing Photoshop alone frees little RAM (~0.3 GB working set).
- Hub's rule: run it BEFORE any new placement. If it hears talk inside a span that the plan lacks, keep it, list it as
  by-ear item 0 and tell the hub. Planned edge words missing, or neighbour words heard ("Because", "it.", "I'm", "thing.",
  "All"), are failures; very short pieces it drops ("And I", "now") count as not heard, not as a fault.

## De-click (hub's point 2): v2 files ready, not placed
- v1 joins measured: sample steps up to 5.8x the local signal at most hard cuts (`premiere/join_audio.py`).
- v2: 4 ms raised-cosine ramp at every kept edge that butt-joins other audio (mirrored into the handle). **The four
  sample-continuous splits (8a|8b, Va|Vb, Vb|Vc, Vpa|Vpb) get no ramp** (it would dig a notch into continuous sound), so
  Vb stays v1. Gains and loudness unchanged.
- Proof: every hard cut now steps by exactly 0 (`premiere/join_audio.json`); `proof/VERIFY_V2.md` PASS for all 24 (video
  stream bit-identical to v1, audio lag 0 samples, continuous splits sample-identical).
- `premiere/run_swap.py --go` (not run, not tested against Premiere): refuses unless the word check ran, he is idle,
  free commit >= 3 GB, he is not on our sequence and it still reads exactly as placed; empties it and lays the v2 files with
  the same placement script (no `changeMediaPath`: it raises import modals), then restores his view and reads back. A
  read-back cannot see an Audio Gain change: ask him first whether he adjusted anything. The v1 records are kept
  (`premiere/readback.v1.tsv`, `READBACK.v1.md`, `place_rows.v1.json`).

## Same-camera joins on Nick's cam (hub's point 3; report only, head lock is a later stop)
Head jump from the last frame before the cut to the first after, SIFT on the upper head, in 1080x1920 output pixels
(`premiere/join_cam.json`; pictures in `premiere/joinf/`):

| join | jump (px) | dx / dy | scale | roll |
|---|---|---|---|---|
| 7a-7b | 5 | -1 / -5 | -0.7 % | -0.9° |
| 8c1-8c2 | 24 | -23 / +7 | -0.4 % | -0.9° |
| 8c2-8c3 | 9 | +8 / +4 | +1.7 % | +0.6° |
| 8c3-8c4 | 26 | +26 / +5 | -0.9 % | +1.0° |
| 14a-14b | 37 | -34 / -15 | -1.6 % | -0.6° |
| 7b-8a (extra) | 56 | +55 / +10 | +1.4 % | +2.7° |
| 8b-8c1 (extra; weak fit, 30 points) | 44 | +41 / +17 | -2.5 % | +6.9° |
| 8c4-8d (extra) | 34 | -9 / +33 | +1.2 % | 0.0° |

## Deviations from the brief
1. **`v31225` time base: the brief and `R/asr/align_sections.txt` say 31225.963; the true value is 31224.968** (0.995 s off:
   an input seek on an edit-listed mp4). Proved by full-decode cross-correlation (r = 1.000) and a mouth check. Beat 2 uses
   the true base. Anything else built from `v31225` should use it too.
2. **Length 55.45 s, not 52.56 s (+2.89).** § 8 of the sequence allows at most about +1.26 s from its edge moves, so
   **about 1.6 s goes beyond that.** The three biggest extras: 8c pauses cut less (about +0.36), 14a's drawn "And"
   (+0.46) and 7b's voiced "now" (+0.26). The remaining ~0.55 s is spread over edges moved 0.05-0.12 s on the envelope.
   Per beat mine / brief: 1 1.90/1.78; 2 2.70/2.58; 4 3.43/3.20; 6 3.35/3.03; V 5.32/5.22; Vp 5.03/5.03; 7 6.12/5.64;
   8a 3.87/3.86; 8b 5.08/5.08; 8c 5.22/4.62; 8d 1.57/1.36; 12 3.15/3.06; 13 2.03/1.95; TG 2.87/2.84; 14 3.82/3.31.
3. 8c: pauses kept 0.35 / 0.70 / 0.40 s as asked, but the words run longer on the envelope than in the word file, so less
   is cut (+0.60 s).
4. 14a starts at VOD 33283.485 (brief 33283.94): "And" is drawn out and starts earlier than the word file says. 7b ends
   at VOD 32905.70: "now" is voiced past the aligner's end.
5. V ends at file 29.600. A voiced burst about 29.65-29.78 has no word token and is left out.
6. TG window 1: top crop x 460-1540 (the brief's x ~840 cuts his game character). Window 2: the top crop follows the
   growing box from x 460 to the brief's 875x778 at x 1045.
7. TG "COMING UP" title: the top panel holds game frame 206 until the title is gone. The title's glow also washed over his
   cam inset on 17 frames (source 177-182, 191-201): the top band of the inset is patched from neighbouring frames; his
   mouth stays live.
8. TG hold: from source frame 574 the picture holds frame 573 (574 already glitches). TG2 has no in-handle and a 12-frame
   held out-handle; every other clip has 0.3 s handles each side.
9. Beats 12 and 14 follow his face (smoothed). In 14b he is briefly off centre (up to 50 source px, ~89 px on screen;
   8 of 173 frames over 25 px). Head lock is a later stop.
10. VOD beats: his cam panel is centred on his face per beat, soft-edged over a darkened blurred twin.
11. Valkyrae's V face is a 505x898 crop of her box scaled 2.1x, so it is soft.
12. Beat 13's fill is a heavily blurred, darkened still (his face cannot be read).
13. CTA markers moved with the longer cut: 22.03-24.83 and 42.02-44.82.
14. Marker text is ASCII ("VALKYRAE - 29 NOV"); the graphic should use the middle dot.
15. **One placed marker is out of date:** "STOP 1 NOTES" says TG2 has no handles. It now has the 12-frame held out-handle
    (still no in-handle). Premiere was not reopened for it.

## Not heard, and the by-ear list (nothing was played)
- Who says it: V and Vp (Valkyrae), TG (Typical Gamer).
- Edges within 0.06 s of a neighbouring word: beat 2 in ("Because"), 8a in ("it."), 12 out ("I'm"), 13 in ("thing."),
  14 out ("All"). Beat 2 in and 13 in could not move to a dip.
- Beat 7 "now" in loud room and game audio.
- V in (24.294; "It's..." ends 23.254) and V out (the 29.65-29.78 burst). V's picture cuts at 26.07 and 28.18 are picture
  only; the audio runs on.
- Vp edges sit on the room floor by measurement.
- TG in (2.88 onset) and the tail after "me": default out 9.633; alternative 9.767.
- 14a's drawn "And".
- V and TG are measured off YouTube mixes: whether anything plays under a voice is unheard. No music under Nick: measured only.

## Defaults taken (overrule any with a word)
- **Valkyrae in.** Fallback, not built: V and Vp out; beat 10 (Kai Cenat meme) + PT (penthouse throw with Nick's "Yes! We did
  it.", `nickCrazy` 16.60-19.75) in; the brief's figure is 47.24 s. V and Vp are separate clips, so a swap is easy.
- His kills play under V's words; her face is never on screen with them.
- Full length kept (55.45 s). Shorter cuts, listed not applied: TG out → 52.58 s; then 8d out too → 51.02 s.

## Open gates (say them again at delivery)
- The joined-A1 word check was not run, so "lines stay whole" rests on the envelope and the old word files. Unchecked
  tight edges: beat 2 in, 8a in, 12 out, 13 in, 14 out.
- The anchor test was not run.
- Nothing has been heard by ear.
- The streamers' own VODs were not located for Valkyrae's critique (V) or for Typical Gamer (TG).
- A Joe Bart Short (`kTnh0xZ2oUA`, not used) has been seen but not heard.
- Cold read 5's fixes were not re-read by a fresh reader.
- Lock: centre 70K, range 20K-300K, P(>=500K) about 5 %. Title for later stops: "Family Friendly Nick's Final Day".

## Cost
- This build session: $21.29 API-priced = **0.97 % of the week** at 17:37 PKT (`workflows/session-cost.py`, $22 per %),
  Fable advisor calls included ($6.89 of it). Account weekly meter (all models) at ~16:45: 53 %.

## For him or the hub, outside this build
- The open `ABW11.prproj` sits inside six nested "Adobe Premiere Pro Auto-Save" folders on E:, so Ctrl+S writes there.

## Files
- `premiere/beats.py` (all numbers) → `levels.py` → `render.py` → `proofsheets.py` → `verify_mezz.py` → `run_window.py`
  (`--readback` is read-only; `--run` refuses while our sequence exists) → `verify_readback.py`.
- Sources copied into `raw/`. Nothing was downloaded. If a clip is re-rendered, bump `ver`: never overwrite an imported file.
- To undo STOP 1: delete the sequence and its bin in Premiere (nothing is saved).
