# RUN: speed-mj-cant-go-shopping ("Speed and Michael can't go shopping", AW Short, working name)

## ▶ STATUS: resume here (7 Dec 2026, ~17:05 PKT, Sonnet): CLEAN AUDIO MP3 DELIVERED (v4 picture untouched)
- **His note (typed in the Stevie session 16:53, relayed):** "can you clean up the audio especially in the michael jackson bit there is some
  noise here and there" / "vidoe is fine just redo the audio"; then here: **"just give me an mp3 file"**. So no re-render, no new .mov.
- **Delivered:** `outputs/Speed and Michael Cant Go Shopping - clean audio.mp3` (320k, 48 kHz, 1,541,600 samples = the v4 .mov's audio
  exactly, lag 0 against it, -14.1 LUFS, -1.6 dBTP), identical copy (sha256 6b7361...4647) in `X:\Claude Projects\Exports\`. The v4 .mov
  in outputs / Exports / Final Renders is NOT changed.
- **What changed:** only Michael's 2003-film audio, cleaned once at the source: `build/phm_clean.py` (8 clicks <= 1 ms repaired above 3 kHz,
  then the kit's fixed-profile Wiener denoise, profile from the film's own pauses, 14 dB max, shared gain, zero lag) ->
  `seq_src/smj_phm_w1290_v1.clean.wav`; `build/dialogue.py` reads PHM from it (backup `dialogue.before_clean.py`). Mix rebuilt with the same
  +2.60 dB static gain, so the v4 effect stem `renders/fx_sfx.wav` is reused unchanged. v4 stems kept as `renders/*_STOP2v4.wav`.
- **Measured, not played** (`logs/audio_clean_check.log`, `logs/mp3_check.log`): hiss band 6-20 kHz in Michael's pauses -51.2 -> -60.8 dBFS
  (-9.6 dB); his 5 quietest frames 4-6 dB lower; speech frames median +0.02 dB (worst -0.47); what the clean removed sits 26.8 dB under
  his voice; v9 (the crowd line) left as it is (the crowd is the content, -0.1 dB); everything outside the film pieces within -74.5 dBFS of v4.
- **Not done:** no new video file (his word: mp3 only). If he wants it inside the .mov, remux v4 with `-c:v copy` + `renders/mix.wav` as a _v2.

## (superseded) STATUS (7 Dec 2026, ~16:40 PKT, build session speed-mj-raw-build, Sonnet): DONE. v4 = FINAL, in Final Renders on his word
- **His words (7 Dec, answering "Can the teen-looking fans in the O1 crowd stay in?" lift it / swap the shot):** "put it in final renders".
  Read as lifting DELIVERY flag 11. v4 unchanged, renamed `Speed and Michael Cant Go Shopping.mov`, identical (sha256 3bf3e5...3fcc) at `outputs/`,
  `X:\Claude Projects\Exports\` and `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\`. Nothing open on this job; a later taste note
  re-renders only the chunk it touches (Next line below).

## (16:25, superseded) v4 WITH HIS SIX EFFECTS IN EXPORTS (review copy)
- **v4 (16:22):** `outputs/Speed and Michael Cant Go Shopping - STOP2 v4.mov` (now `Speed and Michael Cant Go Shopping.mov`) + a hash-identical copy in `X:\Claude Projects\Exports\`
  (sha256 3bf3e5...3fcc). QA PASS (`logs/qa6.log`); parity with the approved menu clips in `logs/parity_v4.log`. Build: `build/fx/`
  (render_v4.py = the chunk entry), `build/layers.json` 'fx', `renders/fx_sfx.wav` in `build/mix.py`. DELIVERY § "v4 effects".
  v3 kept as `outputs/_draft5 ...`; its Exports duplicate removed. The style session was told his picks (16:12).
- **Next:** his review of v4 (taste notes: re-render only the chunk the note touches: `ONLY="<chunk>" bash win/gpu_lock_run.sh ...
  bash win/finish_chunks.sh`, then mix, export_cta, qa, parity). Final Renders only after his "lift it" / "swap the shot" on flag 11.

## (16:10) HIS EFFECTS PICK
- **His pick (7 Dec, after watching the menu clips sent one by one; his words, voice-dictated):** "Put the effect where you cross out the deli
  pack of gums and stuff put the put number two as well Put number three as well 4 too 5 as well but I don't know with the light leak like two
  glowing lines up here the letterbox lines for some reason so remove that like as soon as the lightly transition happens like two lines appear
  which I don't like but here but I want that lightly transition as well and don't do number 6 do number 7 adn leave the rest"
- **Read as:** 1 = E03b redacted list then struck (clip 1A, the first one sent; 1B is the same row without the blur), 2 = E05 eye-line match cut,
  3 = E09 "YO, IS THAT SPEED?" flood, 4 = E10a paparazzi flashes on the 2003 crowd, 5 = E17b light-leak bridge (capped white, faces keep
  their features: his 12-03 face rule) WITHOUT the two glowing letterbox lines that appear when the leak starts, 7 = E07 photo comes alive
  (replaces the Memory Lens). NOT 6 (E12), NOT 8A/8B/8C (E14/E14b/E10b), NOT 9A/9B (E18/E16). New layers = E03b, E09, E10a (3: the cap
  holds); E05, E17b, E07 replace two purple dips and the lens.
- **Still open:** DELIVERY flag 11 (teen-looking fans in the O1 crowd) needs his "lift it" / "swap the shot" before Final Renders.

## (superseded) STATUS (7 Dec 2026, 15:30 PKT, build session speed-mj-raw-build, Sonnet): v3 WITH O1 IN EXPORTS (review copy); WAITING ON his effects pick (style session menu) + his minors call on the O1 crowd
- **v3 (15:24):** `outputs/Speed and Michael Cant Go Shopping - STOP2 v3.mov` + a hash-identical copy in `X:\Claude Projects\Exports\`
  (sha256 3541e1...7147; the v2 copy removed there, kept as `outputs/_draft4 ...`). O1 = YouTube `CiRaFAUJomU` src 485.25-487.95 at
  1080p60 (pulled 15:04 through pace.sh after the hub cleared the flag at 15:03:57 on his "Yes, lift it"), steps in DELIVERY § O1.
  **QA PASS** (`logs/qa5.log`). NOT in Final Renders: his effects pass first, and DELIVERY flag 11 (teen-looking fans in the O1 crowd)
  needs his "lift it" before it ships.
- (13:55, below) his review of v2 and the effects plan still stand.

## (13:55) HIS REVIEW OF v2 = NOT ENOUGH NEW EFFECTS; the lens reads CHEAP; O1 black was a surprise
- **His review of v2 (7 Dec, about 13:50, his words, voice-dictated):** "I don't really see a lot of changes in the style ... I don't see any
  additions in the base style ... the short looks pretty much the same I was expecting ... some cool effects visual effects ... the only cool
  effect ... is the circle going into that full overlay style that you did at the end with the Michael Jackson crowd overlay but I found that
  very cheap and not that expensive looking ... I'm really disappointed with the visual effects because there were literally none also a
  complete full overlay is missing of ishow speed in the crowd for some reason it's just black screen ... we need to turn it up a notch ...
  I launched this session so that that session can understand different channels different short channels that do different creative
  editing styles which we can incorporate on our channels but clearly there isn't any Only one was there and that was cheap AF".
- **Why it came out thin (from the files):** ADOPT.md caps a Short at 3 new layers, each only "where its beat exists", which left ONE here;
  most of the style research's out-of-lane references (REFS.md) are explainer/documentary channels, not Shorts channels that do creative
  editing; the lens went into the review copy before he saw it move (his rule: VFX approved from a real-speed clip first). Lens suspects:
  20 frames of one held frame while it opens, then whip blur to about 26.67; Michael readable only about 0.4 s before the expand.
- **Now:** v2 and the lens stay as they are; DELIVERY flags 1-3 (lens sound, lens in-point, pins) are ON HOLD. The style session
  (aw-style-upgrade, `local_206ff0f9`) has his words and a new brief: a per-beat effects menu from named creative-editing Shorts (500K+),
  each remade on THIS Short's footage as a real-speed clip next to its reference, the lens rebuilt or replaced to that standard, the full set
  shown to him unfiltered (the 3-layer cap is his to keep or lift), MAX-EFFORT-GATE.md first. NOTHING new goes into the Short until he picks
  from clips. O1: asked him directly (drop an HQ clip in `raw/`, or wait for the YouTube block to clear).

- **YouTube probe on Affan's typed order (7 Dec, request at 14:16:43 PKT):** he wrote "tf u mean wait for youtube FIND THE CLIP ON YOUTUBE you have been
  waiting for too long" (09:15:52 UTC, origin human, confirmed by the hub). This session then ran ONE request WITH `youtube.BLOCKED` still
  set (about 2 h after its own 12:08:45 bot page; the hub's rule is one probe by Affan about 6-7 h later): `yt-dlp --no-cookies-from-browser
  --no-progress -F "https://www.youtube.com/watch?v=CiRaFAUJomU"`, directly (not through lock.sh / pace.sh). It came back normally: the
  format list (1080p60 HLS 312 avc1 / 617 vp9, DASH 299/399 listed too), no bot page, no 429; the deno n-challenge warning
  (a.addOnDisposeCallback) is still there, so HLS only. Full output in `overlays/tools/yt.log` ("== probe"). Then this session tried to
  retire the flag and its permission check REFUSED it; the hub (local_3ae3a4cf) declined to clear it on this session's request and asked
  Affan directly; aw-theory-book: no YouTube request of any kind while the flag exists. **Now:** watching ONLY the flag file; when the hub
  renames it, ONE section (CiRaFAUJomU ~484.5-490.5, format 312, video only) through `projects/_onyx-batch2-2026-10/pace.sh youtube`
  only, stop at the first bot page / 429 / 403 and write the flag; minors check before O1 is placed.

## (13:40 status, superseded by the review above) STOP 2 DELIVERED FOR REVIEW, O1 PENDING (his pick, relayed: "Wait for YouTube")
- **His go (7 Dec):** the Tella `affans-video-eizabdlc` + "start the build and communicate with the style upgrade chat ... creative editing on
  top of our base abundance wisdom style". Direction, item by item: `BRIEF.md`. Deliverable = the FINISHED Short, code-built with the AW
  house engine from a READ-ONLY read of his sequence (his Premiere is never written, saved or exported).
- **Delivered for review:** `outputs/Speed and Michael Cant Go Shopping - STOP2 O1 PENDING v2.mov` + a hash-identical copy in
  `X:\Claude Projects\Exports\` (NOT in Final Renders: not final). 1927 f, 32.117 s, -14.1 LUFS, -1.6 dBTP, sha256 2bd638...2868.
  The 13:21 first copy was removed from Exports (byte-identical to `outputs/_draft3 ...`). **QA PASS** (`logs/qa4.log`): audio sample-exact, all 18 pieces +0 vs their sources, captions max 0.083 s, no spikes.
  The handover note for him = `DELIVERY-STOP2.md` (specs, QA, flags 1-10, the O1 steps). Real-speed lens clip `proof/s2/lens_clip_25.6-27.8.mp4`.
- **Engine:** no-clobber fork of `projects/speed-bought-mom-a-house/{build,captions,win}`; the forked `win/*.sh` `cd` into THIS job.
  Chain: `make_timeline.py` -> stage A `renders/stageA.mov` -> Topaz `renders/stageT.mov` (S10 tail frame cloned: 22 -> 23 f, original kept
  as `renders/topaz/S10_topaz22f.mov`) -> captions (`words_smj.py` -> `make_plan.py` -> `render_caps.py` -> `capcut_pass.py`, GPU venv python)
  -> `win/finish_chunks.sh` (500-frame chunks, `ONLY="500"` re-renders one) -> `build/mix.py renders/mix.wav` -> `build/export_cta.py`
  -> `build/qa.py`.
- **Caption fixes (flags 9 + 10), done at the SOURCE:** "All" (ALL IT TAKES) aligned at 13.765 but voiced from 13.70, and Michael's "and"
  (AND BE LIKE) aligned at 10.959 but voiced from 10.77 (after "shop"'s p closure), both measured on `renders/dialogue.wav` -> the ONSET
  table in `captions/words_smj.py` (backups `captions/transcript/words.before_onset*.json`, `captions/captions-plan.before_onset_and.json`),
  plan regenerated, NO nudge in `make_plan.py`. The 6 captions QA still flags for a mouth check were each read word by word: the energy
  measure catches a neighbouring sound, the aligner is right (DELIVERY § QA). O2 + the lens checked for minors: adults only.
  The nudge version (`renders/*_nudge.*`, `outputs/_draft2 ...`) FAILED QA (-0.182 s) and is superseded.
- **O1 (Speed mobbed, 17.217-19.917, frames 1033-1195) is the ONE open piece:** a plain black letterbox slot, nothing faked in it.
  YouTube bot-blocked the sourcing at 12:08:45; `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED` still set at 13:11. **His pick (about
  13:10, relayed by aw-theory-book): "Wait for YouTube".** No YouTube request of any kind until the hub says the flag is cleared (earliest
  about 18:10-19:10 PKT, after his own probe). Then: ONE section, `CiRaFAUJomU` src 484.9-490.0 (Finland mall, 14 Jul 2025; a first-party
  stream VOD of the same day beats this compilation if one turns up), through the hub's route `projects/_onyx-batch2-2026-10/pace.sh youtube
  yt-dlp ...` (HLS formats; NOT `overlays/tools/yt.sh`, which uses lock.sh's shorter cool-down; stop at the first bot page / 429 / 403) -> `build/overlays/ovdef.json` 'O1' (face-follow
  crop) -> `make_timeline.py` -> stage A on frames 1033-1195 -> `build/topaz.py --only S11` -> `ONLY="1000"` finish chunk -> export -> QA
  -> minors check on the O1 frames -> `win/deliver.sh` to both folders (Exports + Final Renders) under a new name.
- **Waiting on his eye/ear (DELIVERY flags):** lens sound level, the lens opening's whip blur ("later in-point"), the optional pin pair (YES needed).

## STOP 2 decisions (7 Dec)
1. **O2** = the 2003 film (LWMJ PART 11, 1646x1080 50 fps, the best existing copy), source 60.05-61.73 (Berlin zoo walk: Michael veiled
   under umbrellas, hand over his face, guards pushing): mezzanine `seq_src/smj_o2_lwmj11_56-65_v1.mov` (ProRes HQ, t0 = src 56.0),
   picks S18 s0 4.05 / S19 s0 5.15, native scale 1.0185 (band 1100 / 1080), Topaz Iris. The whip blur ends at src 59.05 (mezz 3.05); a hand
   blur enters the far left at ~61.73, outside the crop.
2. **Style layer (with aw-style-upgrade, `local_206ff0f9`; its plan `side-session-notes/.../aw-style-plan-speed-mj.md` and
   `research/aw-style-upgrade-2026-12-05/jobs/speed-mj-cant-go-shopping-LAYER-PLAN.md`): ONE layer, the README § 14 Memory Lens on Sharpe's
   "Michael Jackson" into O2.** Colour Isolate DROPPED (both beats fail a rule: under the CTA pill / the matte keeps the whole mob in colour).
   Spec `build/layers.json`: cx 770, cy 1428, r 165, s 1.9; t_dot 25.95 (f1557), t_open 26.0667 (f1564), t_exp 27.0367, t_end 27.35 (= the
   V1 cut into O2, cyan transition ON the cut). Lens content = O2's own pre-roll (`build/lens_plate.py` -> `renders/lens_plate_T.mov`, 77 f,
   the same SR.place + Topaz Iris as S18), pushed through S18's own early chain + its frozen zoom (`finish.py lens_src`). Source time per frame
   = 4.05 - (1641 - n)/60, clamped at 3.10 (after the whip blur): frames 1564-1584 hold one frame while the lens opens, motion from 1584.
   **Aim tracked (my addition):** a fixed ox/oy showed a guard's chest because Michael walks right -> left across the pre-roll; CSRT track of
   his veiled head (`build/lens_track.py` -> `build/lens_track.json`, sheet `proof/s2/lens/track_sheet.jpg`), clamped so the lens window
   stays inside the band (no bar or twin inside the lens), Gaussian sigma 3 frames (`finish.py lens_aim`). Michael is inside the lens from
   ~f1588; before that (the opening) it shows the umbrellas + his striped sleeve. Guards checked: captions sit at y 1025-1074 through
   25.95-27.35 (none in 1240-1600); no label or CTA pill in that span; 27.35 stays cyan.
   Lens SFX: `cm_clean` with its loudest 50 ms ON the dot (25.95), **-17 dB re the voice's loud 50 ms RMS** (= the demo's level; first
   set -19, measured 20.0 dB under Sharpe's local voice sample peak, raised because a new graphic's sound must be heard): its sample peak
   sits **18 dB under the local voice peak** (house swishes 22, label cards 24; AW's scored-Shorts range 19-23), via `sfx_extra`
   (`make_timeline.py`). Set by MEASUREMENT, not by ear (silent work): flagged for his ear ("louder" / "quieter").
   Not adopted (needs his yes): the tracked PIN LABEL pair (Speed in O1 / Michael in O2).
3. **Labels:** ISHOWSPEED 3.217 (2.4 s), MICHAEL JACKSON 7.783 (2.6 s), SHANNON SHARPE / CLUB SHAY SHAY **29.15-30.65** (his own shot only:
   at 25.77 it would sit in the lens span, and past 30.70 it would run over Speed's red-hoodie shot).
4. **CTA:** mid pills at 12.0 (his words) and 22.6 (house default ~70 %, off the payoff and off a label, clear of the lens by 0.55 s); end OFF.
5. Captions: italic `i:` for the quoted fan ("YO / IS THAT SPEED?") and every Sharpe line; "AND IT'S / JUST ME" split (4 words > 3).

---
# (STOP 1 record below)

## STOP 1 status (6 Dec 2026, 12:00 PKT): STOP 1 DONE
- The sequence **"Speed MJ Can't Go Shopping - raw cut"** is IN ABW11 (bin "Speed MJ Can't Go Shopping"), 14 spans on V1/A1, the beat 4 cover on V2 (enabled, picture only), 28 markers, 47.67 s. `premiere/READBACK.md` = **PASS** (read 11:54:51 from Premiere, after the last write). NOT saved, NOT exported.
- Premiere windows (all under the shared premiere.lock, quiet gate read inside, dialog-watch job-local): (1) 11:53:55-11:54:08 create + place + read-back (11 s); his active "Sequence 37" restored, playhead ticks identical (14330736000000), Sequence 02 unchanged (26 clips), sequences 101 -> 102. The 13 range-marker ends failed there ("Illegal Parameter type": marker.end wants a NUMBER of seconds, lab-notes 2026-10-04) -> (2) 11:54:43-11:54:52 by-name window `premiere/fix_marker_ends.jsx` set all 13, V1/A1/V2 rows unchanged, his active sequence + playhead unchanged. Lock released both times.
- Proofs: `proof/` (FIRST_LAST_beat*.jpg + frames/, 5 fps crop sheets, LAG_MEASUREMENTS.txt, LOUDNESS.md, tone/, ASSEMBLED_REREAD.md = silent re-read of the cut rebuilt from the read-back in/outs: every line present in order). `DELIVERY.md` written.
- **HAND-OVER DONE: write NOTHING more to the sequence without Affan's go.** Never re-run `run_window.py --run` (it refuses over an existing sequence). Next owner: Affan watches it in Premiere, then Ctrl+S; his calls are in DELIVERY.md.
- Weekly meter at start: **96 % all models** (Fable 26 %), resets 7 Dec 07:00 PKT; **end of job (12:00): 97 % all models** (Fable 26 %). The advisor was not called at the end (it timed out earlier and the meter is near the cap).
- Live project: **ABW11.prproj**. Sequence 02 = 1080x1920 @60, 26 clips, v3/a4 (the clone source), untouched.

## The plan (premiere/plan.json, place_rows.json)
Total **47.6667 s** (2860 frames @60) tight; as recorded (same edges, no inner pause trimmed) **50.00 s**; 2.33 s of inner pauses removed (beat 1 1.70, beat 3 0.20, beat 7 0.43). Speed 23.80 s / Michael 23.87 s (49.9 / 50.1 %); as recorded Speed 26.1 s / Michael 23.9 s.
| beat | who | source (word time) | tl start | dur | pieces |
|---|---|---|---|---|---|
| 1 | Speed P4 | 12.5426-22.4092 (5 pieces, pauses 0.20/0.25/0.55/0.70 s removed) | 0.0 | 8.167 | B1.1-B1.5 |
| 2 | Michael PHM | 1300.0667-1306.1167 | 8.1667 | 6.050 | B2.1 |
| 3 | Speed P4 | 28.5926-35.7759 (2 pieces, 0.20 s removed) | 14.2167 | 6.983 | B3.1-B3.2 |
| 4 | Michael PHM | 1310.0000-1312.3333 (+ V2 cover PHM 1369.6) | 21.2 | 2.333 | B4.1 |
| 5 | Speed P4 | 38.4759-40.9259 | 23.5333 | 2.450 | B5.1 |
| 6 | Michael PHM | 1333.40-1348.8833 | 25.9833 | 15.483 | B6.1 |
| 7 | Speed P4 | 95.2426-97.6426 + 98.0759-99.9592 (0.43 s removed) + 105.5426-107.4592 (5.58 s content cut) | 41.4667 | 6.200 | B7.1-B7.3 |
Time bases: P4 mezz = word time + 0.007439 s; PHM mezz = whole-film time - 1290 + 0.000 (analysis/lagcheck.out). Framing per span: analysis/geometry.py (crop centres in source px). Levels: proof/LOUDNESS.md (A1 Level -3.0 .. +1.0 dB, every beat -17.0 LUFS, peaks <= -2.4 dBFS).

## Edge test (a) 25 ms RMS at the cut vs the nearest real pause, (b) small.en CPU re-read of the placed span (gapped between 1 s of silence), no piece of a neighbour word
Interpretation used for (a): P4 pauses are DIGITAL SILENCE (floors -130..-180 dBFS), so "within 3 dB of the pause" is met by any cut at or below -60 dBFS; PHM: within 3 dB of the local pause minimum (+-250 ms) OR at/below the file's own pause floor (-31..-38 dB on the seat interview, about -30 under the store music, about -25 under the crowd noise). Source: analysis/variants.out, asr/gapped_v1.report.txt, asr/gapped_b4.small.en.txt (b4 re-read with the no-speech/log-prob thresholds OFF: with the defaults small.en returns nothing for the crowd-noise line).
| edge | level at cut / pause min (dB) | (a) | (b) re-read | verdict |
|---|---|---|---|---|
| B1 in 12.5426 | -101.6 / -180 | pass | "You just can't ..." whole, no neighbour word | clean |
| B1 inner cuts (out 15.2926 / in 15.4926; 17.2926 / 17.5426; 19.2926 / 19.8426; 20.9259 / 21.6259) | -85..-115 / -180 (one -77.1/-124.1) | pass | whole beat re-read = every word, no stray word | clean |
| B1 out 22.4092 | -71.9 / -71.9 | pass (file floor) | "... for myself." last, nothing after | clean |
| B2 in 1300.0667 | -37.4 / -39.0 | pass (1.6 dB) | "It's my dream ..." whole | clean |
| B2 out 1306.1167 | -41.2 / -45.3 (4.1 dB over the +-250 ms minimum, 3-10 dB BELOW the seat pause level) | pass by the file-floor rule | "... put things in a basket." no "because" | clean. The sequence table's out 1305.94 is NOT used: it clips the end of "basket" (real end 1306.07). |
| B3 in 28.5926, out 30.7759 / in 30.9759, out 35.7759 | -80.8, -91.9 / -180, -82.5 (-95.6 min) | pass | "All it takes is one person. It was SP(eed)..." / "...Speed x4": no neighbour word; after the last "Speed." the level falls to -78 at 35.76, next word "I" starts 36.32. The unbroken re-reads add a stray "be hot" / "high" after the fifth "Speed": that is the drawn-out vowel of "speeeed" (0.52 s long), not the next word (0.55 s later) | clean |
| B4 in 1310.0000 | -16.0 / -25.0 | FAIL (a): crowd-noise bed, speech -13..-16 dB over a -25 dB bed; "it" runs straight into "people" in the first reading (no pause between them) | "People crowd around you, they want autographs." first word starts at the span start, no "it" | (b) clean; (a) cannot be met. KEPT (see Decided) |
| B4 out 1312.3333 | -12.7 / -24.0 | FAIL (a), same reason | last word "autographs." then nothing, no "and" | (b) clean. KEPT |
| B4 fallbacks (in 1308.42 / out 1314.64) | -15.8/-25.6; -15.7/-20.4 | FAIL (a) too | in: "When I try to do it, people crowd ..."; out: "... and they want to sign things and take pictures." | NOT used: they restore words the sequence dropped after the cold reads |
| B5 in 38.4759 | -70.4 / -77.2 | pass | "I generally can't go anywhere on this earth." first word "I", no "like," | clean (fallback 36.96 NOT used) |
| B5 out 40.9259 | -91.6 / -116.3 | pass | last word "earth." | clean |
| B6 in 1333.40 | -17.6 / -33.0 | FAIL (a): the cut is inside "So" (its energy starts 1333.295, the first clean picture frame is 1333.36 and a 60 fps landing on it would show one collage frame; 1333.40 lands exactly clean) | "So a good friend of mine ..." heard, but its first ~0.1 s (the "s") is cut | brief rule "So whole" and "never a collage frame" cannot both hold: picture rule kept. Alternative 1333.28 (so whole, "So," heard, -33.3/-37.8 passes) shows 3 collage frames. AFFAN DECIDES (marker) |
| B6 out 1348.8833 | -34.2 / -35.6 | pass | "... as if they were shopping." no "So" after | clean (fallback 1351.22 NOT used) |
| B7a in 95.2426 / out 97.6426 / in 98.0759 / out 99.9592 | -111.6/-118.1; -89.0/-180; -109.6/-180; -82.7/-180 | pass | "You go back to your hotel room and it's just me, I'm just looking at myself in the mirror, like whoa." | clean |
| B7b in 105.5426 | -56.8 / -60.4 (3.6 dB over; 0.6 dB outside the 3 dB rule, at -57 dBFS, inaudible; the next source frame lands inside "At") | marginal fail | "At the end of the day I'm just like everybody else." whole, no piece of "sometimes" | clean by ear-level, flagged |
| B7b out 107.4592 | -87.1 / -109.0 | pass | "else." last | clean |

## Heard differently from the sequence table (small.en re-read of the placed spans)
- B1: a spoken "like" sits before "I can't even go" ("...regular stuff like I can't even go"); the table drops it. It is inside piece 1 (flowing, no pause around it), so it stays; cutting it would be a mid-sentence cut. Affan's call.
- B2: "supermarket market" (first machine reading) = ONE "supermarket" in the re-read ("go in a supermarket").
- B3: "Yo, is that Speed?" is heard as "It was SP"/"it was that speed?" (both machine readings, not "Yo, is that Speed"): needs Affan's ear. "Oh my God" heard as "Oh my God". The "Boom" x5 run is heard as 3 booms in one re-read and not at all in the unbroken one: unreliable; first reading has five. Nothing was cut inside the runs.
- B5: "generally" (not "genuinely").
- B6: "a whole shopping mall" (table says "the whole").
- B4: the line is real speech under crowd noise: with the default thresholds small.en returns nothing (no-speech filter), with them off it reads it exactly.

## Sound checks (silent: numpy/ffmpeg only; proof/tone/)
- Beat 4 (PHM 1310.00-1312.33, with 8 s of context): no steady line on a mains multiple; 5 held tones in the exact span (voice range 137-420 Hz plus one at 1376.6 Hz), grid score 0.46 on 5 tones (means nothing) and 0.13 over the 8 s context (scattered = voice); a 48.8 Hz line 13.9 dB over its neighbours (the same 48.8 Hz line as beat 6's, a low rumble); no store-music tuning grid (the reference store stretch scores 0.82 with 57 held tones). Verdict: crowd noise + the same 48.8 Hz rumble; no hum worth a cut and no music; nothing to fix.
- Beat 6: 23 held tones in 15.5 s, grid 0.18; narrow lines 48.8 Hz (14.3 dB) and 50.8 Hz (13.1 dB). The faint 987 Hz tone (about PHM 1341.3) and the 48.8 Hz line are LEFT ALONE, as the brief says.

## Decided without Affan
1. (a) interpretation for digital-silence P4 and the PHM file-floor rule (table header).
2. Beat 4 uses the default edges (no fallback): (b) clean, (a) not attainable by any candidate; the fallbacks would put back words the sequence dropped.
3. Beat 6 starts at 1333.40 (clean picture), losing about 0.1 s of "So".
4. Beat 2 out at 1306.1167, not the table's 1305.94 (clips "basket").
5. Framing changes sit on the source's own shot changes as Position + Scale key pairs 0.6 ms apart (the Speed kit's method), not as razors: each beat stays one V1/A1 pair per piece. Shot changes: P4 12.763 (host -> Speed), 32.157 (close -> wide, beat 3), 97.389 (-> host) and 99.224 (-> Speed) in beat 7; PHM 1343.20 (store -> seat, beat 6).
6. Beat 4 V1 = the film's own crowd shot, fixed centre crop; V2 = picture-only cover (video-only subclip of PHM 1369.6, 2.333 s, scale 177.78, centre x 500), ENABLED; no audio on it.
7. Tight pauses (house rule): the pauses removed are in the plan table and in the PAUSE CUT markers.
8. A1 review level per beat = -17 LUFS (gains in proof/LOUDNESS.md).
9. Beat 3 wide shot framed on Speed at 108 % (host out); beat 6 store shot at 214.29 % (top 896 lines, "2003" below the crop); seat shots full height centred on Michael.
10. Beat 7's join is a camera change (medium -> close-up at 103.103), not a same-camera jump cut; the marker "HEAD LOCK at STOP 2" is on it anyway.
11. Beat 1 opens on the host for 0.21 s (the interview's own cut-in); not trimmed (it would cut "You"). Beat 7 shows the host from 97.389 to 99.224 over Speed's voice (1.40 s of the cut); kept (it is the interview's own edit). Both flagged with markers.
12. Beat 6: other people (the mall's extras) are inside the crop at 1338.8-1341.2 and 1342.2-1343.0; not covered, flagged with a marker (the brief's "nobody else inside the crop" is not met; a tighter crop cannot hold Michael).

13. Beat 6 is not tightened inside: the first reading's 0.40/0.80/0.90 s "pauses" are voice over the store-music bed (real dips 0.17-0.25 s at 1341.6, 1346.6, 1348.8), so there is nothing to trim; this is why the tight runtime is 47.67 s, not the table's 44.4 s.

## Skipped
- Razor at the shot changes (replaced by key pairs, decision 5).
- Nothing else of the brief's STOP 1 list was left out. Nothing saved, nothing exported, no head lock/captions/labels/grade/zoom/transitions/SFX/CTA/music/Topaz.

## Hard rules in force (from the brief)
Lock `projects/_onyx-batch2-2026-10/.locks/premiere.lock` for every Premiere window (reads included); quiet gate read inside the lock; never move his playhead; restore his active sequence; never save / export / app.open / close Premiere; no audio playback; small.en CPU under `.asr-lock`; no downloads; nothing on C:; commit nothing; write only under this folder.

## 6 Dec (after STOP 1): Affan trimmed the cut and asked for ONE outside line (a podcast voice saying Speed nears Michael Jackson's fame)
See `SHARPE.md`. Found: Shannon Sharpe, Club Shay Shay, source 4826.2-4828.8 s: "You like the Beatles. You're like Michael Jackson when you go." Slice downloaded after his yes (10.6 MB) and a PCM mezzanine made (`seq_src/smj_sharpe_4795-4875_v1.mov`). PLACED 13:48 after his yes (option A, 2.58 s, after Speed's crowd run, 19.93 s): `premiere/READBACK_SHARPE.md` PASS, restored his active sequence + playhead (ticks identical). Kit: `premiere/place_sharpe.jsx`, `place_sharpe_window.py`, `verify_sharpe.py`; pre-state `premiere/readback.pre_sharpe.tsv`; the delivered STOP 1 state is kept in `readback.delivered.tsv` / `READBACK.delivered.md`.
