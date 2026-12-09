# RUN: prithvi-dan-lok-seat

## ▶ STATUS: resume here (2026-12-08, **v3 DONE: the sound layer rebuilt, delivered next to v1 and v2, NOT sent**; build session local_c603df32, Sonnet 5.5)
- **MUSIC PASS 2026-12-08, SFX LIFT (Affan's standing rule: every swish clearly audible over the bed):** same takes, same placement, only each cue's level changed (`work/music/sfx_lift.py`: the kit's own SFX stem = premix - voice, each cue window scaled in place; bed.wav, voice and master chain as in the first pass). Each cue's 50 ms peak now +6.0 dB over the bed around its onset (was -1.6 to +5.2), 12.4 to 19.2 dB (median 16.3) under the voice's local peak (the 8 dB cap never won, 0 hits); lifts 0.8 to 7.6 dB. Table: `work/music/sfx_lift_table.json`. Re-mastered once: -12.0 LUFS / -1.6 dBTP; voice-to-bed floor (mastered mp4, 0.1 s grid, 398 windows) worst 12.27 / median 13.65 / best 18.39 LU. Video stream md5 = the no-music file's (e50f8374...), lag 0.0 ms, decode clean. ASR read-back (`work/asr/phaseB_v3_music.json`, under lock.sh gpu): prompt pass every word (one "Lok" heard as "log"); plain pass adds a doubled "sitting".
  **New output md5 8d81d2a583a8e1aa3dc9796cb2e80b66** (`outputs/` and `X:\Claude Projects\Exports\prithvi-dan-lok-seat.ig.v3.music.mp4`, overwritten); the superseded first music build was md5 03b425cbb5f0b3e45ed802602d9d2723 (never seen or sent). No-music v3 (411073a7...) untouched.
- **MUSIC PASS 2026-12-08 (Affan's song, quiet bed, no review video; builder session, Sonnet 5.5; nothing sent):** "Echo Sax End (Looped)" by Caleb Arredondo
  (`E:\C shit\Telegram Desktop\“Echo Sax End (Looped)” by Caleb Arredondo.mp3`, NOT the 320kbps sibling; copied to `assets/audio/Echo_Sax_End_Looped_Caleb_Arredondo.mp3`),
  in-point **1.684 s** (music-onset.py), 51.48 s of it. Sax instrumental: silero VAD over 1.684-53.7 s = 0 regions at 0.5, one 1.68-2.76 s region at 0.3 (the opening sax note, no vocal), under `lock.sh gpu`.
  Stems proven first: `ig/work/v3/mix/yt/work/mix.wav` = the v3 final's sound (-12.1 LUFS, lag 0, residual -53 dBFS RMS = AAC; v2's mix.wav only -36). Recipe = goodnight-same-behavior `music_bed.py` + lebatard file gate, own copy `work/music/music_mix.py`
  (flat, no ducking, no fade-in, 2 s tail fade, 1-4 kHz carve ~-5 dB, bed gain tracks the voice's 3 s loudness at 13.5 LU under with 2 s smoothing, refined on the MASTERED file; mastered once).
  Result: **-12.0 LUFS / -1.6 dBTP** (astats peak -1.58), voice-to-bed on the mastered mp4 (bed = bed x master gain, voice = decode - bed), native 0.1 s grid, 398 speech windows: **worst 12.24 (t=27.5) / median 13.64 / best 18.38 LU**.
  Video stream md5 = the no-music file's (e50f83747a11dd02376cdbc9642f8632, 1543 frames); audio lag vs the no-music file 0.0 ms (xcorr); decode clean. Table: `work/music/bed_table.json`.
  SFX vs bed (cue's loudest 50 ms vs the bed's 1 s power-mean 50 ms level at the crest): all 21 cues sit only -1.6 to +5.2 dB over the bed, i.e. every one is under 6 dB (the bed is ~13 LU under the voice, the cues 20 dB under its peak); not re-levelled, reported only.
  **Output:** `outputs/prithvi-dan-lok-seat.ig.v3.music.mp4` = `X:\Claude Projects\Exports\prithvi-dan-lok-seat.ig.v3.music.mp4`, md5 **03b425cbb5f0b3e45ed802602d9d2723** (the no-music v3, 411073a7..., untouched).
- **v3 (Affan's "sfx are still cheap sounding", via the Onyx hub): the SFX layer + mix only; the picture is v2's video stream, copied.**
  `outputs/prithvi-dan-lok-seat.sample-ig.v3.final.mp4` = `X:\Claude Projects\Exports\prithvi-dan-lok-seat.ig.v3.final.mp4`
  (md5 411073a7481608b7647256a64a77b7a5). 21 cues (entrances only) from a fresh Epidemic pull for this job (Affan's yes 12-08,
  `sfx/epidemic-v3/`), 9 crisp slices of 8 takes in three sizes (cloth chip / light airy card / longer airy scene), each crest on its
  move's measured fastest frame, 20 dB under the voice beside it. Every gate PASS. Log: "v3 BUILD LOG" (end).
- v2 untouched: `X:\Claude Projects\Exports\prithvi-dan-lok-seat.ig.v2.final.mp4` (md5 e035468b5fac67e54e3735abb9e60afc); its log below.
- **(12-07) v2 (Affan's "watered down" note, via the Onyx hub): the graphics layer rebuilt; the cut, voice and captions are v1's.**
  `outputs/prithvi-dan-lok-seat.sample-ig.v2.final.mp4` = `X:\Claude Projects\Exports\prithvi-dan-lok-seat.ig.v2.final.mp4`
  (md5 e035468b5fac67e54e3735abb9e60afc). 51.48 s, 1543 frames at 29.97, -12.1 LUFS / -2.1 dBTP, AAC 264k. 8 graphic groups (BRIEF.md
  "v2 storyboard, AS BUILT"), 22 SFX cues. Proof sheet `outputs/prithvi-dan-lok-seat.sample-ig.v2.proof.jpg`. Log: "v2 BUILD LOG" (end).
- v2 gates all PASS (V4); Opus cold read 0 blockers / 0 major / 3 minor (V5): the caption blink fixed from source + re-rendered, the
  joint-2 head shift (6 px, v1's tracker) and an early-looking caption (on the measured onset) kept with reasons.
- **v1 untouched:** `X:\Claude Projects\Exports\prithvi-dan-lok-seat.ig.final.mp4` (md5 83f45552269feb75b52467bf93689312), its files
  `ig/build.py`, `ig/sound.py`, `ig/qa.py`, `ig/sfx/`, `ig/work/picture30.mp4`.
- Re-run v2: `bash ig/run.sh build_v2.py` (picture, ~25 min) -> `bash ig/run.sh sound_v2.py --mux` -> `uv run --with numpy python ig/cue_check_v2.py`,
  `bash ig/run.sh qa_v2.py outputs/prithvi-dan-lok-seat.sample-ig.v2.final.mp4`, `python work/qc/proof_sheet_v2.py <final> <jpg>`.
- Open switches for Affan (one word each, v1's, still open): "keep the you know", "tighten pauses", "captions from frame 0",
  "card on him" / "card on Dan Lok", "hook to days", "label the board", "tighter follow", "stronger denoise". Details in 4., 5. and B8.
- Open with the hub (defaults built): photos on the cards (built: none, BRIEF typographic only, downloads off); the two full-window
  scenes in beat 2 (built: yes).
- Nothing played, nothing sent, no commits. Network: none used by this session.

| field | value |
|---|---|
| format | short-form 9:16 1080x1920, from a 16:9 night selfie (episode `1AuDYMM_Lek`) |
| lane | chat-only (code-built) |
| look | IG window (Affan's @affancuts look, gold #E3B04B, EB Garamond), BRIEF.md; no profile header, no corner tag |
| fps | native 29.97 (proxy probed 30000/1001; re-probe raw/ in Phase B) |
| runtime | **51.48 s** (1543 frames at 29.97) vs SEQUENCE "about 51 s" |

## Phase A log
### 1. Proxy -> episode time
- `proxy/1AuDYMM_Lek.660.mp4` starts at episode **659.9995 s** (xcorr vs `source/`, corr 1.00, residual 0.0 ms at 8 / 48 / 85 % of it: no
  drift). `work/sync/proxy_offset.json`, script `work/sync/xcorr_proxy.py` (also the Phase B RAW_T0 tool).
- Found on the way: ffmpeg INPUT seeking on this opus source lands on packet edges (669.9871 -> 670.000, +12.9 ms), so every script here
  decodes with OUTPUT seeking (`-i src -ss t`), measured sample-accurate.

### 2. The cut (episode seconds; `work/cut/spans.json` -> `work/cut/make_edl.py` -> `transcript/cuts.json`)
| span | episode in-out | words |
|---|---|---|
| A (beats 1-2a) | 672.277-694.530 | "I had a dream of meeting Dan Lok ... And then I got assigned the mini group" |
| B (beats 2b-4) | 695.555-718.228 | "of four or five people. ... But circumstances took shape that I had no control over." |
| C (beat 5) | 726.032-732.550 | "The fact that my mentor put me in his group ... but it happened." (hard out) |
- Edges measured by hand on the 5 ms RMS envelope, full band + > 3 kHz band (`work/cut/edges.py`), pads 15 ms in / 20 ms out; the reasons
  sit beside each edge in spans.json. Opening "I": onset 672.292 (its stamp 672.368 runs late); the 0.2 s before it is low city rumble
  with nothing above 3 kHz (no inhale at frame 0).
- **One cut inside beat 2 that SEQUENCE.md does not list: a filler "you know"** between "mini group" and "of four or five people"
  (695.19-695.54, plus the 0.62 s pause before it). WhisperX never stamped it, so the approved text (extracted from words.json) never had
  it; faster-whisper hears it ("the mini group, you know, of four or five people"). Cutting it makes the audio say the approved words
  exactly. Test splices with the in-point at 695.545 / .555 / .565 / .575 all read "the mini group of four or five people" (both reads,
  `work/asr/youknow_cut.json`). **Switch: "keep the you know"** restores it (+1.03 s, and the caption gains "you know").
- Beats 1-4 otherwise run continuously: the gaps between them (0.36 / 0.12 / 0.32 s) are his pacing and are kept. Inner pauses are kept
  as approved (SEQUENCE names no tightened hole). Measured quiet runs >= 0.45 s (`work/cut/holes.txt`): 0.80 after "days.", 0.56, 1.03
  after "somebody", 0.51, **1.20 after "picture on it."**, 0.46, 1.09 after "took shape" (5.65 s total). **Switch: "tighten pauses"**
  takes the four >= 0.8 s ones to ~0.4 s (about 49 s).
- `make_edl.py <job> <raw> <RAW_T0>` writes `transcript/cuts.json` (raw time, every segment `no_refine`) and a `transcript/words.json`
  shifted into raw time (clip renamed, path fixed; `source/words.json` untouched). Edges snap OUTWARD to the raw's frame grid (floor the
  in, ceil the out) so splice.sh's `round()` never moves an edge into a word; the filler joint has no room for that, so its two edges carry
  a measured window (out 694.500-694.537, in 695.540-695.575) and take the frame inside it nearest the target.
- **Phase B proof, done now:** a mock section raw (black 29.97 video + episode audio from 669.987, normalised with
  `aresample=async=1:first_pts=0` exactly as § 5.1; xcorr -> RAW_T0 669.986) spliced through the same EDL: frames = EDL (1544 vs 1543:
  its grid differs), every segment's content shift = the predicted grid shift to 0.01 ms (`work/cut/mock_check.py`), and its worst-case
  filler joint (out 694.5105) reads "the mini group of four or five people" (`work/asr/mock_reads.json`).
- splice.sh accepts an audio-only source only with a video stream, so Phase A splices a SHADOW job `work/shadow/prithvi-dan-lok-seat/`
  (same name, so the same /tmp EDL path): black 64x36 29.97 video + `source/` audio as FLAC, RAW_T0 = 0. `work/cut/run_splice.sh` copies
  the EDL to `/tmp/video-editor/<job>/`, clears the refined/snapped files and runs splice.sh with REFINE=0 (all pinned), UV_OFFLINE=1.
- Words: the cut's canonical transcript = SEQUENCE.md MAIN table, **178 of 178 words, IDENTICAL in order** (`work/cut/check_words.py`),
  after `corrections.local.json` (C -> seat, person -> person's, Pena -> Peña; each word occurs once in the kept spans).

### 3. Audio
- Static chain baked by splice.sh: voice-gain.py measured **+6 dB** (kept speech -> -17 LUFS pre-limiter) into the -6 dBFS limiter, AAC
  256k. audio-qa: timeline exact, 2 joints clean, ambience continuous, limiter pinned 0.0089 % (transparent).
- Room floor (outdoor night, city): steady floor in the pauses **-45.6 dBFS** median on the chained voice, above -50, so the fixed-profile
  denoise ran: `presets/youtube-shorts/onyx-samples-YOUTUBE/kit/denoise_voice.py --db 12` (BUILD-COMMON § 3.3 names the onyx-samples kit;
  the script lives in the -youtube kit). Proof (`work/audio/phaseA/verify_denoise.log`): length EXACT, lag 0, speech frames -0.03 dB
  median (p5 -0.10), steady floor median **-45.6 -> -54.2 dBFS** (p20 -48.7 -> -59.6). City bursts in the pauses stay audible-ish
  (p90 -41.3 -> -45.4): they are real traffic, louder than the profile. Re-run: `bash work/audio/denoise_step.sh <job> <out>`.
- ASR read-back (faster-whisper large-v3, plain + neutral prompt, under `lock.sh gpu`; `work/asr/phaseA_reads2.json`): start "I had a
  dream of meeting Dan Lok" whole; filler joint "the mini group of four or five people"; main joint "...no control over. The fact that my
  mentor..."; end "...I didn't ask him to do that, but it happened." with nothing after (two end slices). The suspect stamps read right:
  "I learned", "I had no idea" ("had" p 0.01 is real). Two decoder artifacts, not audio: the full-file read appends "and" after
  "happened" (the end slices and the envelope after the decay say nothing is there; re-check on the Phase B final mix), and a slice that
  ends exactly on "over." completes it as "over it" (the joint read has no "it").
- No profanity, no drug or self-harm word in the kept words (censor rule: nothing to censor).

### 4. Caption text (`work/plan/make_plan.py` -> `work/plan/plan.json` + `work/plan/PLAN.md`; never typed)
- 36 whole lines of 2-7 words (one line each, the widest 755 px of the 940 px limit), sentence case, `.` and `,` dropped (only ! ? and
  quotes allowed; none needed), gold on 9 lines: vision, person's seat, Dan Lok, vision board, Dan Peña, Tony Robbins, no plan, no control,
  happened. Every token is asserted against the cut's words, in order, from word 14 to the last (178 words).
- **Captions start on "you" (3.84 s)**, after the hook card leaves (3.55-3.77): BRIEF "no captions while the hook card is up" (Affan's
  War Dogs note, neon-window LESSONS 2026-10-23). The newer "captions from frame 1, hook below them" (memory feedback-hook-claim-only,
  2026-11-05) is a Scott-client Shorts rule and the neon-window LESSONS calls the conflict OPEN. **Switch: "captions from frame 0"**
  (captions for words 0-13, "I had a dream of meeting Dan Lok, someone I learned a lot from,", come back and the hook stays in zone A, clear of the caption line). **Switch: "hook to days"** keeps the card to 5.9 s and starts the
  captions on "And I had a vision" (6.45 s).
- One line holds the joint: "the mini group" / "of four or five people" breaks exactly at the filler joint (22.256 s).
- Mishear table (the canonical transcript after `corrections.local.json`, checked by the faster-whisper reads in 3.):

| WhisperX heard | the audio / the caption | how it was checked |
|---|---|---|
| "that person C." | "that person's seat" | faster-whisper full read "that person's seat"; SEQUENCE.md [ASR] fix; caption 11 |
| "Pena" | "Peña" | SEQUENCE.md spelling; caption 20 + card G3c |
| (not stamped) "you know" 695.19-695.54 | cut (not in the approved words) | faster-whisper hears it; test splices read clean (2.) |
| "had" p 0.01 (712.628) | "had" (real) | slice read "I had no idea" |
| "you know," 676.11 (beat 1) | kept: it IS in the approved words | caption 1 |

- Speaker: Prithvi in every beat (SEQUENCE.md). One face on **1543 of 1543** kept proxy frames (`work/plan/face_scan.json`), a solo
  selfie. The mouth-motion metric (`work/plan/lip_check.py`, mouth minus upper-face frame difference) separates speech from pauses in
  span C (3.21 vs 1.43) but not in A / B (2.87 vs 2.80, 2.56 vs 2.32): on the 480p AV1 proxy the handheld shake dominates. The layout
  stills show the mouth open on speech. Phase B re-checks the mouth on the first spoken word on the real raw (BUILD-COMMON § 5.1).
- Proper nouns as SEQUENCE.md: Dan Lok, Dan Peña, Tony Robbins. **Ñ:** the caption face (the DOAC kit's EB Garamond VF Latin subset)
  has NO ñ (nor ’ ? “ ”); the static `ig/fonts/EBGaramond-400-lnum.ttf` and `-700-lnum.ttf` have all of them (asserted in make_plan.py).
  Build: draw "ñ" per glyph from the static 400 in the captions (the kit's curly-quote fallback, extended), the cards in the static 700.
- Censor: nothing (no drug or self-harm word).

### 5. Graphics + SFX plan (`work/plan/PLAN.md` is the table; every time computed from a word)
- **Geometry, measured on the proxy** (`work/plan/face_scan.json`, YuNet on all 1543 kept frames, base px): his mouth sits HIGH in his
  frame (y 409 / 440 / 474 p5 / p50 / p95 of 1080), face box h 428 median, mouth x 730-846 (centred crop holds). With the kit's
  MOUTH_Y 520 the source's top edge would enter the window on 1448 of 1543 frames (up to 97 px of black). -> **MOUTH_Y 440** (canvas
  y896) plus a **y clamp** in `crop()` (the mouth y never lets the top edge in; x is already clamped): at 440 only 17 frames need it, by
  <= 17 px. His hair then sits close to the window top: that is the source's own headroom, there is no picture above it.
  **CAP_BASE 1028** (the kit's 132 px under the lips); chin p95 canvas y1040.
- Zones: A = the window's lower part over his suit, y1236-1450 (>= 196 px under the chin p95); B = the band under the window, y1488-1610.
- Graphics (enter = word start - 0.05 s, rise 0.34 s, exits riseOut 0.22 s, silent; type never pops, props glow, type does not):
  - **G1 hook card** HE PUT DAN LOK / ON HIS VISION BOARD (EB Garamond 700 caps 60-64 px, DAN LOK gold) on a dark-glass plate
    (the cards' family) in zone A: white type straight over his white shirt washed out on the stills. WHOLE on frame 0 (the IG
    preview); its gold underline under DAN LOK draws 0.05-0.45 s (the entrance its sound rides on); out 3.55-3.77.
  - **G2 tag ONE EMPTY SEAT** in zone B (tracked caps 52 px + a small outlined gold seat mark) on "could" ("somebody could not make it",
    16.20 s); holds through "I got that person's seat."; out 19.40-19.62.
  - **G3 the vision board** (beat 3 only): G3a the board (a faint dark-glass panel over zone A, no label) on "vision" (26.33); G3b
    **DAN LOK** on "his" ("with his picture on it", 27.44); G3c **DAN PEÑA** on "Dan" (30.18); G3d **TONY ROBBINS** on "Tony" (32.56).
    Name cards = dark-glass r14, white hairline, 700 caps 48 px. **No ticks and no VISION BOARD label:** SEQUENCE.md says "On screen:
    names only. The meetings are his own account, spoken." A check mark would put "he met them" on screen, and "tick on" in the table
    means "appear in turn". **Switch: "label the board"** adds VISION BOARD in zone B.
    The whole board leaves 34.56-34.78, before "And when I put" (**beat 4 = Prithvi only**, SEQUENCE.md).
    - Why DAN LOK is on "his picture" and not on his spoken name: beat 3 never says the name ("him" / "his"); the one "Dan Lok." is the
      last word of beat 2 (24.59), before the board exists and outside beat 3's row. **Switch: "card on him"** (25.91, the hub's H2 idea
      "naming him") or **"card on Dan Lok"** (24.59).
  - **END**: hard out on "happened." (cut ends 51.485 s; the word's measured decay ~732.53 episode = in the last frame); 25 ms voice fade.
- Checks in make_plan.py (all pass, numbers from `plan.json`): cue gaps >= 0.25 s (min 1.10), no take twice in a row, every
  graphic edge >= 2.64 s from a joint (G2 out: no stray frame at a cut), the card zone >= 150 px under the chin, every card
  glyph in the static 700. **Caption changes near a joint snap onto it** (within 0.15 s): "of four or five people" 22.226 -> 22.256; "The fact that my mentor" 44.974 -> 44.945,
  so no line sits a frame on the other take.
- Placement stills on proxy frames (`work/plan/layout/layout_sheet.jpg`, 7 moments; PROXY, never delivered): face box clear of every
  graphic, captions just under the lips and legible over chin and collar with the kit's two-layer shadow (`_shadow_v4`, drawn in the
  stills), the three cards fit zone A at 48 px, the hook fits on its plate at 62 px.
- **SFX (new to this look, local only, no downloads):** one crisp soft swish per entrance, crest on the motion's fastest frame (build measures
  it), HP 150 Hz, 16-20 dB under the local voice peak (BUILD-COMMON's "whooshes quieter still" than 8-14), cue_check per cue.

| crest (s) | graphic | take (`assets/sfx/epidemic/`) | attack / decay s | tonal dB | > 6 kHz | phone band |
|---|---|---|---|---|---|---|
| 0.15 | G1 underline | spi-m-mid02.wav ("Whoosh, Short, Mid Freq, Dry 02") | 0.07 / 0.09 | 9.6 | 0.0 % | 88.7 % |
| 16.27 | G2 seat tag | ph-cloth-02.wav ("Swish, Low, deep, Cloth Movement 02") | 0.07 / 0.12 | 8.9 | 0.2 % | 62.3 % |
| 26.40 | G3a board | rf-deep-drawer.wav ("Whoosh, Short, Deep Drawer, Dry") | 0.12 / 0.14 | 10.7 | 0.0 % | 64.1 % |
| 27.51 | G3b DAN LOK | rf-lowmid-thick.wav ("Whoosh, Short, Low Mid, Thick, Dry") | 0.12 / 0.10 | 10.4 | 0.9 % | 42.2 % |
| 30.25 | G3c DAN PEÑA | ph-cloth-02.wav | 0.07 / 0.12 | 8.9 | 0.2 % | 62.3 % |
| 32.63 | G3d TONY ROBBINS | rf-lowmid-thick.wav | 0.12 / 0.10 | 10.4 | 0.9 % | 42.2 % |

  - Measured silently with the kit's own analyse() (`work/sfx/sfx_cand.py`; `sfx_cand.unused.json` = the 15 takes no job's code
    names, `sfx_cand.library.json` = 27 more). Rejected: attack > 0.14 s (most winds / long whooshes), above-6 kHz > 12 % (bright
    swishes, paper), extra onsets (twirl, low 03), attack <= 0.03 s (ph-soft-short03 / -long02 read as ticks, C1530's rule). Skipped
    on freshness: cx-low-short01 and pi-short-wide-dry carry the same Epidemic titles as C1530's e13 / e14 (likely the same takes);
    hb2-swish-classic-filter (59 references in other jobs), mg-whoosh-dry (17). **Not a fresh pull:** no never-used local take passed,
    so the four takes are reused from other jobs' YouTube-look builds (spi-m-mid02: TOFU; ph-cloth-02, rf-deep-drawer, rf-lowmid-thick:
    Roofing), none from a window-look job. A truly fresh Epidemic pull needs a download, i.e. the hub. All six cues pass the tonal check
    (<= 10.7 dB, rule > 20 = reject).

### 6. Optional proxy check render: SKIPPED
- The copied kit's `build.py` is C1530's: a 59.94 base, its own faces.json, 19 beat-specific graphics. Rendering it for this job is the
  Phase B rewrite itself; doing it twice (proxy now, real later) buys nothing the layout stills do not already prove.

### 7. Phase B: resume list (do in this order when `raw/PULLED.txt` exists)
1. **Sync:** `work/raw-orig/<download>` -> `raw/prithvi-dan-lok-seat.<ext>` (video copied, audio `aresample=async=1:first_pts=0` to
   FLAC). `python work/sync/xcorr_proxy.py <job> raw/<file> 670` -> RAW_T0 (expect ~670.0: the pull starts 11:10), plus a mouth check
   on "I" (672.29 episode). Probe the raw's fps (expect 30000/1001) and resolution.
2. **Cut:** `python work/cut/make_edl.py <job> raw/<file> <RAW_T0>` -> `bash work/cut/run_splice.sh <job>` (REFINE=0). Frames must equal
   the EDL report. Then `bash work/audio/denoise_step.sh <job> work/audio/final` and mux the denoised voice back (picture copied).
   Read the 3 edges + 2 joints back with `work/asr/fw_read.py` under `lock.sh gpu` (and check the "and" after "happened" is gone).
3. **Kit:** copy build.py, sound.py, qa.py, cue_check.py, faces.py, glyphs.py, lnum_font.py, run.sh, fonts/, gen/ from
   `projects/_onyx-organic-2026-11/generic-topics-wont-go-viral/ig/` into `ig/` (NOT header.py, work/, renders, sfx/). Rewrite for this job:
   - the base is 29.97 (BFPS, faces.py's hard-coded `"fps": "60000/1001"`), and faces.py assumes a 1920x1080 base (scale x2 from 960):
     a 4K base needs its own factor;
   - CHUNKS / CAP_FROM 14 / gold from `work/plan/plan.json`; make_blocks must start at word 14 (it asserts from word 0 and sets frame 0);
   - MOUTH_Y 440, CAP_BASE 1028, the y clamp in `crop()` AND the top FEATHER to 0 (the source's top edge sits a median 44 px above
     the window at 440: the kit's 120 px feather would dim the top ~76 px over his hair, varying with his head), `_segments` fallback
     for "ñ" (static 400);
   - captions: snap a block edge within 0.15 s of a joint onto it (make_plan.py does; make_blocks does not);
   - the graphics G1-G3d and the END from plan.json (re-derive every time from the final words, never type them);
   - sound.py: SLICES from `assets/sfx/epidemic/` (the four takes above), PLAN = the six cues, no music bed, END_FADE 0.025.
4. **Gates / QC / deliver / log:** BUILD-COMMON § 5.3-5.8 (no before/after review for this job: a direct lead).

## Phase B BUILD LOG (2026-12-07)
### B1. Sync (BUILD-COMMON § 5.1)
- Hub pull: `work/raw-orig/1AuDYMM_Lek.670.mkv` (VP9 1920x1080 30000/1001, opus, 75.0 s; `raw/PULLED.txt`). Normalised to
  `raw/prithvi-dan-lok-seat.mkv`: video stream copied (its first frame = first keyframe at 5.144 s, 2093 frames), audio
  `aresample=async=1:first_pts=0` -> FLAC from 0 (74.994 s). Probed native rate 30000/1001.
- **RAW_T0 = 660.02** (xcorr of the raw's audio vs `source/`: corr 1.00 coarse and fine, residual 0.0 ms at 8 / 48 / 85 %, no drift;
  `work/sync/raw_offset.json`). The pull starts at 11:00.02, not 11:10 as the filename says: the xcorr is the authority.
- splice.sh subtracts the video stream's 5.144 s start (`video_offset()`): a frame-index trim, so the picture follows the EDL frame for frame.
- **Mouth check** (`work/sync/plosive_strip.py` -> `plosive_strip.png/.json`): mouth crops -4..+3 frames round 5 measured bilabial releases
  ("people" 23.14, "picture" 27.66, "put" 35.47, "plan" 38.23, "put" 46.775 cut s). The lips part ~2 frames before each release and are
  open on the frame before it: natural lip lead, inside the 1-frame gate. **No shift applied.** (`av_check.json`: the final picture vs the
  proxy's picture at the same episode time, best lag -1 frame; the mouth-opening vs voice-envelope correlation is flat, |r| <= 0.10,
  inconclusive: recorded, not used.)
### B2. Cut + audio
- `python work/cut/make_edl.py <job> raw/prithvi-dan-lok-seat.mkv 660.02` -> `transcript/cuts.json`: A 12.245567-34.501133 (667 fr),
  B 35.5355-58.224833 (680 fr), C 65.999267-72.539133 (196 fr) = **1543 frames, 51.4848 s**; the episode-time EDL is unchanged from Phase A.
- splice.sh, REFINE=0, **AMPLIFY_DB=5**: voice-gain measured +7 dB, and audio-qa warned of limiter pressure (high); at +5 dB the -6 dBFS
  limiter is transparent (0.0053 % of samples, 27 events). audio-qa all PASS. `outputs/prithvi-dan-lok-seat.mp4` 1543 frames, 178 words
  (`outputs/prithvi-dan-lok-seat.transcript.json`, corrections applied).
- Denoise (`presets/youtube-shorts/onyx-samples-youtube/kit/denoise_voice.py --db 12`, fixed profile): `work/audio/final/voice.dn.wav`,
  EXACT length, lag 0, speech frames -0.03 dB median; steady floor median -46.5 -> -54.9 dBFS (p20 -49.7 -> -60.5)
  (`verify_denoise.log`). The sample's voice is this file (lossless), not the splice's AAC.
### B3. Build (the window kit, rewritten; `ig/`)
- Copied from `projects/_onyx-organic-2026-11/generic-topics-wont-go-viral/ig/` (code, fonts, gen; NOT header.py / work / sfx). REPO depth
  fixed in build / qa / sound / faces.py; faces.py fps 30000/1001 -> `work/faces.json` (1543 of 1543 frames with a face).
- `ig/build.py` rewritten: native 29.97 base (no 60 fps step), 2 joints; MOUTH_Y 440 + a y clamp (`view()`), no feathers: the source's
  top / bottom edge enters the window on **0 of 1543** frames; mouth off its pin p50 17.6 / p95 38.6 / max 60.9 window px; captions from
  word 14, ink y 975-1048 on ONE baseline (1028), lips -> caption ink gap min 37 px / median 79 px; caption changes within 0.15 s of a
  joint moved onto it (22.256, 44.945); Ñ falls back to the static 400 (captions) / the static 700 has it (cards).
- Measured onsets (5 ms hop, voice band, `onset()` in build.py): 9 first words started earlier than the WhisperX stamp, by 0.024-0.126 s
  ("And" 6.487 -> 6.460, "I" 8.108 -> 8.045, "and" 11.831 -> 11.705, "and" 14.453 -> 14.375, "And" 23.617 -> 23.590, "And" 25.179 -> 25.155,
  "I" 29.540 -> 29.485, "I" 32.262 -> 32.210, "I" 37.647 -> 37.600); the captions start 0.03 s before them.
- Graphics (every time from a word; `ig/work/schedule.json`): G1 hook card HE PUT DAN LOK / ON HIS VISION BOARD (EB Garamond 700 caps
  64 px, DAN LOK gold, dark-glass plate r18) whole on frame 0, its gold underline draws 0.05-0.45 s, out 3.555-3.775; G2 the gold seat
  mark + ONE EMPTY SEAT (52 px, band B) 16.151 -> out 19.405; G3a the board (faint glass panel) 26.290; G3b DAN LOK 27.392 ("his"
  picture); G3c DAN PEÑA 30.131; G3d TONY ROBBINS 32.513 (48 px cards, the newest card's edge gold, handed on over 0.4 s); the whole
  board out 34.564-34.784, before "And when I put" (beat 4 = Prithvi only). No graphic edge within 1 s of a joint.
### B4. Sound (`ig/sound.py`, `ig/cue_check.py`) — PRE-FIX numbers; the shipped levels are in B6 (every cue -19.0, +1 dB)
- Six cues, one per entrance, four takes from `assets/sfx/epidemic/` (spi-m-mid02, ph-cloth-02 x2, rf-deep-drawer, rf-lowmid-thick x2;
  no take twice in a row; tonal 9.3-11.0 dB, no REJECT in --analyse). At 14-15 dB under the voice peak four cues read LOUD (-17.1 to
  -17.4 dB vs the voice beside them); per-cue trims 1.0-2.9 dB -> **every cue -20.0 dB** vs the voice beside it (the look's 19-23 band),
  phone band -19.8 to -24.2 (none WEAK), the SFX bus at its loudest -20.0: **PASS**. No music bed. 25 ms voice end fade.
- cue_check.py now measures the voice peak on the voice yt_mix.py mixes (`ig/work/mix/yt/work/voice.wav`), not the splice's AAC.
### B5. Gates on the final (BUILD-COMMON § 5.3)
| gate | result |
|---|---|
| no clipped word | **PASS.** faster-whisper large-v3 read-back of the FINAL mix under `lock.sh gpu` (`work/asr/phaseB_final.json`): start 0-3.2 "I had a dream of meeting Dan Lok, someone I learned a lot from."; joint 1 20.6-24.2 "...the mini group of four or five people and I was sitting"; joint 2 43.4-46.6 "...no control over the fact that my mentor"; end 48.6-51.48 "...but it happened." (both passes). Whole file: 178 of 178 words in order (prompt pass: "Lok" spelt "Locke" once). The plain whole-file pass adds a trailing "and" at p 0.12, timed past the file's end; the end slices read nothing after "happened.", and the episode has nothing between "happened." (732.59) and "So" (733.07): a hallucination at the hard out. |
| loudness / true peak | -12.1 LUFS integrated, true peak -2.1 dBTP (ebur128 on the final), LRA 2.9; after the fix round -12.1 / -2.2 |
| cue check | PASS (above) |
| captions = words, one base, punctuation | 36 blocks asserted token by token against the cut's words (word 14 -> 178); one baseline y1028; qa.py punctuation PASS (only apostrophes inside words) |
| safe zones / face / stray frames | qa.py: outside the window and band B pure black (max 2); graphics y1240-1610, x96-984 (>= 60 px from the edges); no graphic over his face on 473 frames (min 146 px clear); 2 picture spikes, both on the joints, frame lock lag 0 at both; head steps across the joints 7.9 and 17.0 px (PASS <= 30) |
| facts | on screen: HE PUT DAN LOK ON HIS VISION BOARD, ONE EMPTY SEAT, DAN LOK / DAN PEÑA / TONY ROBBINS: all SEQUENCE.md MAIN table / BRIEF job checks; names only |
| runtime | 51.48 s vs "about 51 s" (<= 55); "happened." ends in the last frame (0.0 s after the word) |
| format | 1080x1920 h264, 30000/1001, 1543 frames; AAC 48 kHz 264k (261 kbps measured; 256k measured 254.6) |
### B6. QC: ONE Opus cold read + ONE fix round
- Opus cold read (a subagent on `model: opus`; defects only, silence, read-only; frames decoded with `-an`, audio measured): **0 BLOCKER,
  0 MAJOR, 2 MINOR.** Clean on format, loudness, the end (decays to -62 dB, no click), both joints (max sample step 0.010 / 0.001 vs ~0.14
  around), no dropouts, captions = the 164 cut words from "you" in order, punctuation, gold, the joints (old line leaves on the cut frame),
  one baseline, hook text exact and gone (frame 113) before the first caption (115), graphics placement / eases / sizes / 60 px margins,
  safe zones, no stray or black frames, no source edge in the window, head steady across the joints, no bed.
  1. MINOR: the DAN LOK card lands on "his" (picture), not on a spoken "Dan Lok": BRIEF says each card is "anchored on its own spoken name".
     **Kept (the Phase A decision):** beat 3 never says his name; "Dan Lok." (24.59) closes beat 2, before the board exists, and the board
     must come first. The one-word switch "card on him" (25.91) stays open for Affan.
  2. MINOR: the SFX sat 15.0-17.9 dB under the voice peak, below BUILD-COMMON's 8-14 ("possibly faint"; G2 peaked -25.1 dBFS in its pause).
     **Fixed from source (`ig/sound.py` TRIM, every cue +1 dB):** each cue now -19.0 dB beside the voice (the look's 19-23 band, cue_check
     PASS, phone band -18.8 to -23.2, none weak); under the voice peak the landing cues sit at 14.0 / 14.6 / 15.6 dB and the swishes at
     16.7 / 16.9 / 16.9 ("whooshes quieter still"). Remixed + remuxed; the picture is bit-identical (video md5 6113d308... before and after).
- Re-checked on the fixed final: -12.1 LUFS, -2.2 dBTP, 1543 frames, AAC 261.5 kbps; ASR read-back of its mix
  (`work/asr/phaseB_final_v2.json`): 178 of 178 words, edges and joints as before (the joint-1 slice starts inside "assigned", so its first
  word reads "I in" at p 0.39 / 0.10 in the plain pass; the prompt pass and the whole file read it right).
- Pre-fix render kept as `work/qc/sample-ig.preqc.mp4` (md5s in `work/qc/md5_before_fix.txt`).
### B7. Delivered
- `outputs/prithvi-dan-lok-seat.sample-ig.final.mp4` and `X:\Claude Projects\Exports\prithvi-dan-lok-seat.ig.final.mp4`, md5 equal
  (83f45552269feb75b52467bf93689312); proof sheet `outputs/prithvi-dan-lok-seat.sample-ig.proof.jpg` (16 frames: hook, underline, first
  caption, the seat tag in and held, joint 1 both sides, the board and each card, the board gone, beat 4, joint 2 both sides, the last frame).
- Cost: $21.48 = 0.98 % of the week (`python workflows/session-cost.py --job prithvi-dan-lok-seat --quiet`, session 30f82121; the closing
  advisor call is not in the figure).
### B8. Pre-done checks (advisor), measured, nothing changed in the final
- **Face tracker at 29.97.** The kit's smoothing constants (SIG 24, PIN 30) are frame counts tuned on a 59.94 base, so at 29.97 they
  smooth over twice the time. Compared on this job's own faces (scratchpad `tracker_cmp.py`, no render):
  | | shipped SIG 24 / PIN 30 | rescaled SIG 12 / PIN 15 |
  |---|---|---|
  | mouth off its pin p50 / p95 / max (window px) | 17.6 / 38.6 / 60.9 | 13.7 / 31.3 / 48.4 |
  | crop acceleration p95 (px / frame^2) | 0.10 | 0.18 |
  | head steps at the joints (px) | 4.0 / 9.0 | 4.0 / 9.0 |
  A trade-off (tighter on the mouth, twice the crop acceleration), not a clear gain: shipped as is. **Switch: "tighter follow"** =
  SIG 12 / PIN 15 in `ig/build.py`, then the re-run chain in ▶ STATUS.
- **Noise floor in the 16 speech gaps (369 frames of 20 ms, dBFS):** denoised voice `work/audio/final/voice.dn.wav` p20 -60.5 / median
  -54.3 / p90 -46.6; the un-denoised cut `voice.cut.wav` median -46.4; the FINAL file p20 -52.2 / median -46.3 / p90 -38.7. The master
  (+6.8 dB to -12 LUFS) lifts the floor back above -50 in absolute terms: outdoor city ambience behind a night selfie, not hiss.
  **Switch: "stronger denoise"** = a deeper fixed-profile pass on `voice.cut.wav` (never afftdn), then `sound.py --mux`.
- Proof sheet rebuilt (`work/qc/proof_sheet.py` now decodes only its 16 frames; the whole-file decode used ~9.6 GB) and looked at: hook,
  seat tag, board + three cards, both joints, the last frame as planned.

## v2 BUILD LOG (2026-12-07): Affan's note "watered down" -> the graphics layer rebuilt
Relayed by the Onyx hub (local_c15be84c): "These shorts all look so watered down ... no cool overlays or motion graphics or creative
visual effects, how we do it for Scott Clary ... It looks like the first draft." The hub's reading for this job: the STYLE, not the cut.
Kept from v1, untouched: the cut (`transcript/cuts.json`), the voice (`work/audio/final/voice.dn.wav`), the captions (`ig/work/blocks.json`,
one base y1028), the window, the face tracker, the hook card. v1's files are untouched (`ig/build.py`, `ig/sound.py`, `ig/qa.py`,
`ig/sfx/`, `ig/work/picture30.mp4`, the v1 final md5 83f45552... re-checked after the v2 mux).
### V1. Plan (BRIEF.md "v2 (2026-12-07)": the catalog pass + the as-built storyboard G1-G8)
- Read: Scott `ENGINE.md` + `UPGRADES.md` (scenes inside the IG window as pure functions of time), `research/effects-catalog/CATALOG.md`
  and its four reference sheets. Picked: FX-21 (the line-drawn set, the subject in colour), FX-23 (pointer tag), FX-47 (eyelid oval),
  FX-66 (typographic card wall), FX-03/70 (threads that stop short, then one that lands).
- Advisor before the build: fork the build (never overwrite v1); beat 4's picture is "Prithvi", so G7 is an overlay, not a scene; the
  gold path to DAN LOK only; no silhouettes on the cards; the qa face list + cutaway spans updated; motion checked on consecutive frames.
- Defaults built while the hub's two questions were open: no photos on the cards (BRIEF: typographic only; downloads off); the two
  full-window scenes in beat 2 only (8.05-11.66 s, 19.61-25.29 s), where nothing of his face is lost but "I attended a seminar ... and
  then I got assigned the mini group".
### V2. Build (`ig/build_v2.py`: imports `ig/build.py` read-only; out `ig/work/v2/`)
- 8 graphic groups, 22 graphic events, every one on its word (measured onsets minus 0.05 s); schedule `ig/work/v2/schedule_v2.json`.
- Found and fixed in the frame checks before the full render: the card names did not fit equal cards (ROBBINS 248 px at 0.12 tracking)
  -> cards 290 px, tracking 0.08, board x66-1014 (66 px off the edges); small glow masks clipped to SQUARE halos (a 40 px disc with a
  sigma-6 glow) -> `glow_of` pads by 3 sigma and `comp` shifts it back; the G8 plate read muddy on his white shirt -> dark 0.80; the G8
  slide stepped (6 samples) -> 12; the table icon read as a sun -> a small group icon; the hall's near rows read heavy -> defocused
  (sigma 2.6) and dimmed (0.78): a shallow depth of field.
- Motion checked on consecutive frames at every entrance, exit and fastest move (110 frames, `ig/work/v2/check/`, not kept).
- Full render: 1543 frames, `ig/work/v2/picture30.mp4` (crf 12), log `ig/work/v2/build_full.log`.
### V3. Sound (`ig/sound_v2.py`, `ig/cue_check_v2.py`; slices `ig/sfx_v2/`, cues `ig/sfx_v2/cues.json`, mix `ig/work/v2/mix/`)
- One soft premium cue per graphic event: 22 cues from 11 clean local takes (no reject flag in `work/sfx/sfx_cand.json`; no take twice in a
  row; crests >= 0.25 s apart); exits, the dissolves back to his face and the light sweep are silent. No new pull (downloads off).
- Levels from cue_check_v2 (per-cue TRIM in sound_v2.py): swishes / landings -19.5 to -21.6 dB beside the voice, whooshes -20.6 to
  -21.0, the whole SFX bus at its loudest -19.3 (PASS <= -18); phone band -19.2 to -26.0, none weak; 14.8-21.8 dB under the voice PEAK
  (the Opus read). Mix -12.1 LUFS / -2.3 dBTP.
### V4. Gates on the v2 final (BUILD-COMMON § 5.3)
| gate | result |
|---|---|
| no clipped word | faster-whisper large-v3 read-back of the v2 mix under `lock.sh gpu` (`work/asr/phaseB_v2_mix.json`): 178 of 178 words (prompt pass), start / joint 1 / joint 2 / end slices as v1; the plain pass's trailing "and" at p 0.12 past the end = the same hallucination as v1 |
| loudness / true peak | -12.1 LUFS integrated, -2.1 dBTP, LRA 2.9 (ebur128 on the final) |
| cue check | PASS (V3) |
| captions | unchanged from v1 (36 blocks = the cut's words, one base y1028); qa_v2 punctuation PASS |
| safe zones / face / stray frames | `ig/qa_v2.py`: outside the window and band B pure black (max 2); 1 picture spike, on joint 2, frame lock lag 0; joint 1 (frame 667) hidden under the G5 scene (listed, not measured); no overlay over his face on 1049 frames (min 144 px clear, median 211); head step across joint 2 16.4 px vs median 3.7 (PASS <= 30); motion 0.1 % near-zero steps |
| facts | on screen: the hook, ONE EMPTY SEAT, DAN LOK (2 tags + a card), DAN PEÑA, TONY ROBBINS, MINI GROUP (his own words, 21.67 s); no photos |
| runtime / format | 51.48 s, 1543 frames at 30000/1001, 1080x1920 h264; AAC 48 kHz 264k (261.8 kbps measured) |
### V5. QC: ONE Opus cold read + ONE fix round (report: `work/qc/v2/opus_v2.md`)
- Opus cold read (a subagent on `model: opus`; defects only, silence, read-only) against SEQUENCE MAIN + the BRIEF v2 storyboard:
  **0 BLOCKER, 0 MAJOR, 3 MINOR.** Clean on format, loudness, the end, both joints (no click), captions = the cut's words, gold,
  baseline, hook, allowed text only (PEÑA with Ñ), type sizes, safe zones, G1-G8 on their words, G7 out exactly on frame 1347, no overlay
  on his face, motion on the fast moves, no artifacts, nothing of ours on screen.
  1. Captions blinked for one frame at every line change (the old line cuts out, the new one faded up from 0: its first frame at 0-10 %).
     **Fixed from source:** `build_v2.draw_captions_v2`, the first frame of a new line at >= 50 % (`CAP_A0`), then the same ease; full
     re-render. Parity: re-render vs the pre-fix picture, the real changes are the caption fade-in frames; every other frame differs only by
     encoder drift at sharp edges (<= 37 px of 518k at half size, mean |d| <= 0.33). The final's line changes read back with no empty frame.
  2. Head shifts 6 px vertically across joint 2. **Kept:** v1's cut and tracker, untouched by this note; qa_v2 16.3 px vs a median 3.7
     (PASS <= 30); switch "tighter follow" (B8) still open.
  3. The caption at 11.675 s leads the "and" stamp (11.831). **Not a defect:** 11.675 = the measured onset 11.705 minus the kit's 0.03 s
     lead; the WhisperX stamp runs late (Phase B build log, "onsets moved earlier").
- Pre-fix files kept: `work/qc/v2/picture30.preqc.mp4`, `work/qc/v2/sample-ig.v2.preqc.mp4` (md5s in `work/qc/v2/md5_before_fix.txt`).
- Re-checked on the fixed final: -12.1 LUFS / -2.1 dBTP, 1543 frames, AAC 261.8 kbps; qa_v2 all PASS (outside black max 1; 1 spike on
  joint 2, lag 0; no overlay on his face, min 144 px; head 16.3 px); cue_check_v2 PASS (-19.5 / bus -19.3); the audio is the same mix as V4.
### V6. Delivered (v1 untouched next to it)
- `outputs/prithvi-dan-lok-seat.sample-ig.v2.final.mp4` = `X:\Claude Projects\Exports\prithvi-dan-lok-seat.ig.v2.final.mp4`, md5 equal
  (e035468b5fac67e54e3735abb9e60afc). v1 re-checked after: both copies still 83f45552269feb75b52467bf93689312.
- Proof sheet `outputs/prithvi-dan-lok-seat.sample-ig.v2.proof.jpg` (`work/qc/proof_sheet_v2.py`, 16 frames: one per graphic moment,
  joint 2 both sides, the last frame), looked at.
- Cost: the session now reads $36.95 = 1.68 % of the week (`python workflows/session-cost.py --job prithvi-dan-lok-seat --quiet`,
  session 30f82121), so v2 = about $15.47 = 0.70 %; the closing advisor call is not in the figure.

## v3 BUILD LOG (2026-12-08): Affan's "sfx are still cheap sounding" -> the SOUND LAYER rebuilt, the picture untouched
Relayed by the Onyx hub (local_c15be84c) on 12-07: "sfx are still cheap sounding despite having epidemic sound brh wth". The hub's reading:
v2's takes all came from the shared `assets/sfx/epidemic/` pool (rf-deep-drawer, rf-lowmid-thick, the cx/cd3 whooshes) and one cue sat on a
non-entrance (g4fill, "the seats fill"); the batch brief now carries the full Onyx sound lock (BUILD-COMMON § 2 Sound). Sound only: the
picture, cut, captions and graphics are v2's.
### W1. Source: a fresh Epidemic pull for this job (Affan's yes in this session, 2026-12-08)
- BUILD-COMMON still says "no downloads"; the new Sound lock asks for a fresh Epidemic pull. Asked Affan once: yes. 15 WAVs (96 kHz,
  15 MB) via the epidemic-sound connector into `sfx/epidemic-v3/` (`MANIFEST.tsv` = name, Epidemic id, title). Titles screened before
  download (no impact / hit / boom / thud / sub / swell / riser / reversed / stinger / trailer / cinematic / scifi / magic, no foley).
  Searches: "swish short soft", "cloth swish fast", "swoosh airy short light", "whoosh soft short", plus similar-to the approved Skool
  scene/chip takes.
- Calibration (never placed): `sfx3_measure.py` on the Patron set he approved (pt2-*, yt/sfx/s1-s6) and the Skool crisp swishes: tonal p90
  10.3-12.8, > 6 kHz mostly <= 5 %, loud part 0.13-0.29 s.
### W2. Takes: measured, then picked (`ig/sfx3_scan.py` -> `ig/work/v3/scan/scan.json`)
- Every pass of every file cut the crisp way (onset -> crest + 0.20 s, 4 ms fade-in, last 0.13 s quarter-sine) and measured.
- Kept, 9 slices from 8 takes, three sizes:
  | size | slice | Epidemic title (id) | attack | tonal p90 | > 6 kHz |
  |---|---|---|---|---|---|
  | chip (cloth) | cl-jacket-p0 | Cloth, Movement, Jacket, Sports Gear, Fast, Single (b4c664b4) | 0.060 | 12.3 | 1.8 % |
  | chip (cloth) | cl-throw-p0 | Cloth, Handle, Shorts, Throw (ec69ae2b) | 0.125 | 12.6 | 3.4 % |
  | chip (cloth) | cl-grab-p0 | Cloth, Handle, Grab, Fast (7b34345f) | 0.105 | 11.0 | 3.2 % |
  | chip (cloth) | cl-soft02-p0 | Whoosh, Soft, Short 02 (e62847da, a cloth flap) | 0.040 | 11.9 | 0.0 % |
  | card (light airy) | ai-classic-p0 | Swooshes, Swish, Short, Classic, Noise, Filter, Dry (61fa6548) | 0.125 | 10.0 | 1.1 % |
  | card (light airy) | wi-windcool02-p2 | Swooshes, Whoosh, WInd, Cool, Short 02 (0dd68a32), pass 2 | 0.125 | 11.2 | 0.8 % |
  | scene (longer airy) | wi-windcool02-p3 | the same file, pass 3 | 0.115 | 10.2 | 0.4 % |
  | scene (longer airy) | wi-organicsoft-p1 | Swooshes, Whoosh, Organic, Wind, Soft, Short (808aa0f8), pass 1 | 0.160 | 11.4 | 0.6 % |
  | scene (longer airy) | wi-windsoft01-p1 | Swooshes, Whoosh, Wind, Soft, Short 01 (7bb9a5be), pass 1 | 0.160 | 12.2 | 0.1 % |
  ai-classic measures like the Patron "swish-classic" he approved (crest 0.18, loud 0.14 s, 1.1 % > 6 kHz, tonal 10.0 vs 10.3). Two scene
  passes attack in 0.16 s (the lock's "~0.14"; the approved Skool scene-8 is 0.16).
- Downloaded, NOT used (measured out): ai-softairy and wi-airylight01 / wi-airylong03 (attack 0.22-0.42 s), ai-office02 (tonal 14.1 and
  38 % hiss above 6 kHz), ai-softlong01 / ai-softlong02 / cl-soft03 (tonal 13.2-16.0).
### W3. Cues: entrances only, crest on the fastest frame (`ig/sfx_v3_motion.py` -> `ig/work/v3/crests.json`; `ig/sound_v3.py`)
- 21 cues = v2's 22 minus g4fill (the seats filling: a fill, silent). Silent as before: the light sweep, the colour turns (DAN LOK going
  gold, the seat going gold), the card ticks, the threads stopping short, the ring pulse on "happened" (it would also sit on the hard out),
  every exit and the dissolves back to his face.
- The crest of each cue = the move's fastest frame MEASURED on the shipped picture (mean frame difference inside the graphic's region),
  or the easing's fastest point where the motion is too small to measure (g1 underline 0.08 s, g4me 0.10, g7seat 0.08, g7draw = mid-way of
  its ease-in-out at 41.69, g8 0.03, g8me 0.07). Moved from v2 by the measurement: g3 (the eyelid opening is an ease-in: 8.76, v2 8.52),
  g7 (the threads: 37.96, v2 37.75), g7draw (41.69, v2 41.55).
- Sizes: chip = g1, g3tag, g4empty, g4me, g5me, g5four, g5dan, g7seat, g8me; card = g4, g5label, g6, c1, c2, c3, g8; scene = g2, g3, g5,
  g7, g7draw. No take twice in a row; crests >= 0.25 s apart.
- Level: each cue placed so its loudest 50 ms sits 20 dB under the voice's loudest 50 ms within 1 s (`TARGET`, the lock: never closer than
  19 LU). The lock's other number, "peak about 15 dB under the LOCAL voice peak", lands at -14.4 to -21.0 (median about -18.5): at -15 the
  50 ms level would cross -19, so the 19 LU floor wins.
### W4. Gates on the v3 final
| gate | result |
|---|---|
| picture untouched | the video stream is COPIED from the v2 final: stream md5 v2 = v3 = e50f83747a11dd02376cdbc9642f8632, so v2's picture gates (V4) and the Opus picture read (V5) hold as they are |
| frames / runtime | 1543 frames at 30000/1001, video and audio 51.4848 s, both start at 0.000 |
| loudness / true peak | -12.1 LUFS integrated, -2.2 dBTP, LRA 2.9 (ebur128 on the final) |
| AAC | 48 kHz, 262.7 kbps |
| cue check (`ig/cue_check_v3.py`) | every cue -19.9 to -20.1 dB vs the voice beside it; the whole SFX bus at its loudest -19.9 (PASS <= -19); phone band -17.5 to -24.3, none weak (< -28) |
| tonal / shape | every slice tonal p90 10.0-12.6, attack 0.04-0.16 s, gone 0.20 s after its crest (W2) |
| joints / end | no cue spans joint 1 (22.256) or joint 2 (44.945); the voice track is v2's (same file + 25 ms end fade): joints and the hard out on "happened" unchanged |
| no clipped / masked word | faster-whisper large-v3 read-back of the v3 final under `lock.sh gpu` (`work/asr/phaseB_v3_mix.json`): prompt pass every word of the cut (178; "PEÑA" read as "Pena"), start / joint 1 / joint 2 / end slices word for word as v2; the plain pass drops the "you know" at 3.85 s (no cue within 2.5 s of it: whisper's filler habit, the prompt pass reads it) and adds the same trailing "and" as v1/v2 |
### W5. Delivered (v1 and v2 untouched next to it)
- `outputs/prithvi-dan-lok-seat.sample-ig.v3.final.mp4` = `X:\Claude Projects\Exports\prithvi-dan-lok-seat.ig.v3.final.mp4`, md5 equal
  (411073a7481608b7647256a64a77b7a5). Re-checked after: v2 both copies e035468b5fac67e54e3735abb9e60afc, v1 both copies
  83f45552269feb75b52467bf93689312.
- No new Opus read: the picture is v2's stream byte for byte and v2's Opus read covered it; the sound is measured (W4).
- Re-run v3: `bash ig/run.sh sfx3_scan.py` -> `bash ig/run.sh sfx_v3_motion.py` -> `bash ig/run.sh sound_v3.py --mux` ->
  `python -X utf8 ig/cue_check_v3.py`.
- Cost: the session now reads $43.29 = 1.97 % of the week (`python workflows/session-cost.py --job prithvi-dan-lok-seat --quiet`,
  session 30f82121), so v3 = about $6.34 = 0.29 %.
