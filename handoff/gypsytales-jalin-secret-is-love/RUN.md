# RUN: gypsytales-jalin-secret-is-love

## ▶ STATUS: resume here (2026-12-08, build session, Sonnet 5.5 xhigh): v5 DONE (sound only), NOT SENT
- **MUSIC PASS 2026-12-08, SFX LIFT (Affan's standing rule: every swish clearly audible over the bed; `work/music/sfx_lift.py`).** Same takes and placement; only each cue's level changed, on the v5 stems
  (voice.wav + premix.wav - voice.wav as the cue stem, per-cue gain windows), then the bed exactly as before (`music_mix.py`), mastered once. Per-cue lift (dB): cue2 +2.5, cue3 +1.6, cue6 +1.0, cue7 +5.9, cue8 +1.1, the rest 0.
  In the mastered file: loudest 50 ms of every cue is +6.1 to +27.6 dB over the bed (louder of the bed's same 50 ms / its 400 ms around the onset; median 6.2; cue 10 27.6 because the bed is in its tail fade), and 9.5-15.3 dB under the voice's local 50 ms peak
  (median 13.2); the 8 dB cap won at no cue. Floor: voice-to-bed worst 12.19 / median 13.71 / best 18.33 LU (0.1 s grid, mastered). -12.0 LUFS / -1.3 dBTP wav; mp4 -1.1 dBTP. Video stream md5 ff3a18e5... equal, lag 0 vs no-music v5.
  **This replaces the first music files; old md5s: sample 9a58a491775359d01435ab6984674d8b (kept as `outputs/...sample-yt.v5.music.v1-quietsfx.mp4`), review e252291ccf43ce4d06a63c93194b8b97 (`...review-ba.music.v1-quietsfx.mp4`).**
  NEW sample `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.yt.v5.music.mp4` md5 **018845fab6061b64106cdad3df8a2b59**; NEW review `...review-ba.music.mp4` md5 **14383b35d7334c36e422aed789be0d1d** (qc_ba ALL PASS 13/13; BEFORE bit-identical to the v3 review).
  ASR read-back (large-v3, `lock.sh gpu`, `work/music/asr_*.json`): no-music v5 152/155; first music version 149 ("This was" heard as "it wasnt", "and" at word 93 dropped); this version 150 ("This" heard as "it", "and" dropped). The two losses are from the BED (the no-music v5 has them);
  the lift did not cause them (cue 2's +2.5 dB moved the read from 149 to 150). Not fixed: the bed sits at the 12 LU floor around 4.7 s and 21 s; a deeper dip there would need Affan's call on the floor.
- **MUSIC PASS 2026-12-08 (Affan: his song under the v5 sample, then the review on it; build only, nothing sent).** Song: "Echo Sax End (Looped)" by Caleb Arredondo
  (E:\C shit\Telegram Desktop\, the non-320kbps file; copy `assets/audio/Echo_Sax_End_Looped_Caleb_Arredondo.mp3`), in-point 1.684 s. Silero VAD on 1.684-43.7 s under `lock.sh gpu`:
  0 regions at 0.5, one at threshold 0.3 (0-1.07 s, the sax's first note) = instrumental (`work/music/vad_scan.json`).
  - **Stems proven:** `yt/work/premix.wav` (voice + the 10 v5 cues, pre-master) through +9.90 dB and the kit's limiter (ceiling -1.5 dBFS) nulls against `yt/work/mix.wav` at -87.6 dBFS peak;
    mix.wav vs the v5 mp4's decoded audio: lag 0 samples, corr 0.99997 (AAC residual -57 dBFS rms). The kit was NOT re-run; yt/work untouched.
  - **Recipe:** `work/music/music_mix.py` (Lebatard's master + goodnight's level curve). 1-4 kHz carved ~-5 dB; no fade-in; 2 s tail fade; bed = 3 s loudness 13.5 LU under the VOICE's own 3 s loudness
    (2 s smoothing), capped at 12.3 LU in speech windows, then lowered where the MASTERED file measured under 12.2. Mastered once: -12.0 LUFS, limiter ceiling -1.5 dBFS.
    **Why not a constant bed:** the voice has a quiet stretch (22-24.5 s, 3 s loudness down to -29 LUFS against -18..-20 normally); a constant bed 12 LU under that line sits ~22 LU under normal speech.
    So the bed follows the voice's 3 s loudness slowly (goodnight's recipe), it never ducks on words.
  - **Numbers (mastered output, 0.1 s grid, 323 speech windows):** voice-to-bed worst 12.19 / median 13.70 / best 18.30 LU (decomposition read); the difference read (mastered minus no-bed premix through the same chain) 12.19 / 13.74 / 18.30.
    Sample mp4: -12.0 LUFS, -1.1 dBTP (the AAC adds 0.2 dB to the -1.3 of the wav).
  - **Sample:** `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.yt.v5.music.mp4` = `outputs/...sample-yt.v5.music.mp4`, md5 **9a58a491775359d01435ab6984674d8b**. Video stream md5 ff3a18e5927cd77714afc062f2285b78
    = the v5 file's (922 frames, 38.455 s); audio lag vs the no-music v5: 0 samples (corr 0.983). v5 (0b2d6d6f...), v4, v3 untouched.
  - **Review:** `ba.json` ours.video -> the music sample; `build_ba.py` + `qc_ba.py` **ALL PASS**: `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.review-ba.music.mp4` = `outputs/...review-ba.music.mp4` = `review-ba/...review-ba.mp4`,
    md5 **e252291ccf43ce4d06a63c93194b8b97**, 69.82 s. BEFORE half bit-identical to the v3 review (residual -240 dBFS), end card unchanged, AFTER = the music sample at -5.91 dB, lag +0.25 ms (the kit's frame-grid placement; sample vs no-music is 0).
    AFTER now shows the v4 picture + v5 sound (the old review showed v3). Old review kept: `review-ba/...review-ba.v3-nomusic.mp4` (a01838d1..., also the Exports `review-ba.mp4`); ba.v3-nomusic.json, ba-report.v3-nomusic.json.
  - **SFX against the bed (report only, nothing re-levelled; `work/music/sfx_vs_bed.py`)**, cue's loudest 50 ms vs the bed in the same 50 ms / the bed's 400 ms: cue 1 +6.5 / n.a.; 2 +3.7 / +4.3; 3 +6.0 / +4.6; 4 +6.1 / +6.9; 5 +14.0 / +7.9; 6 +5.2 / +5.2; 7 +0.3 / +3.8 (the bed has a hit there);
    8 +6.9 / +5.1; 9 +10.4 / +9.4; 10 +27.6 / +27.9 (bed in its tail fade). Under 6 dB on at least one read: cues 2, 3, 6, 7, 8.
- **v5 = Affan's "sfx are still cheap sounding despite having epidemic sound" (via the Onyx hub): the SOUND layer rebuilt, nothing else.**
  `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.yt.v5.mp4` (md5 0b2d6d6f9d4878b034cefd1be9494546 = `outputs/...sample-yt.v5.mp4`),
  38.455 s, 922 frames, v4's video stream byte for byte, −12.0 LUFS / −1.4 dBTP, AAC 267 kbps. 10 cues (v4: 18), one family of crisp
  swishes from a fresh Epidemic pull (Affan said "Yes, download them" in chat, 2026-12-08), each 19.1-21.3 dB under the voice beside it
  (50 ms), 15.0-17.1 dB under the local voice peak, 23.6-28.4 LU under his loudness. Every gate PASS (cue_check, ASR 152/155, sync 0, picture 922/922 = v4): § BUILD LOG B9.
- v4 (`...yt.v4.mp4`, md5 3cc0e6d8…) and the v3 final (`...yt.final.mp4`, md5 7217e628…) sit beside it, untouched.
- **The BEFORE/AFTER review still shows v3** (`review-ba.mp4`, md5 a01838d1…); it waits for Affan's footage answer (hub, 12-07).
- **Open for Affan. Item 1 blocks SENDING (not the build):**
  1. Every v4/v5 graphic is THEIR Short's footage (fights, his training, his portrait: work/v4/SOURCES.md); the BRIEF says their footage
     needs his yes, and the beat-2 yes/no on it (item 4) is still open.
  2. An HQ fight-card poster: no network was allowed, so the frame-1 card is built from their Short's tale-of-the-tape (their f12).
  3. "UFC 234" was taken off the card (SEQUENCE.md: no year and no event number); the tab reads UFC. One word puts 234 back.
  4. Beat 2 (from v3): the episode has no fight inset there, so it plays as the episode shows it (B1).
  5. v5 cue 7 sits on the HE WALKED AWAY label's own entrance (the kit calls its labels "stamps"; the hub's silent list names stamps).
     One word makes it silent.
- Nothing was played. The only network use was the approved Epidemic search + 8 downloads. Nothing went outward, nothing committed.

## Plan owners
BRIEF.md (the what), SEQUENCE.md (the MAIN table is the contract), projects/_onyx-batch-2026-12-05/BUILD-COMMON.md (the how).
The look: presets/youtube-shorts/onyx-samples-youtube/ (README, PLAYBOOK, CLIENT-SHORT-RECIPE, kit/yt_*.py).

## 1. Proxy -> episode time (xcorr, work/phaseA/xcorr_proxy.py -> work/phaseA/proxy_offsets.json)
| proxy | episode start | corr | drift |
|---|---|---|---|
| proxy/j6e7umYbh80.7830.mp4 | 7829.9995 s | 0.894 | 0.5 ms |
| proxy/j6e7umYbh80.9830.mp4 | 9829.9995 s | 0.736 (mid 0.907) | 1.5 ms |

## 2. Cut list (EPISODE seconds) and the EDL
- `work/cut/spans.json` holds the 11 spans of the MAIN table: SEQUENCE edges (a/b), measured pins, keep_interior, notes.
- `work/cut/make_edl.py`:
  - `build <job> [--t0 json]` turns the pins into one clip per raw. For each raw it writes `transcript/words.json` (the
    source words, shifted by −T0, keyed by basename) and `transcript/cuts.json`, in the job folder and in the /tmp path
    that splice.sh reads.
  - It edge-snaps every pinned edge to the raw's frame grid: floor or ceil, whichever loses or adds the quietest material.
  - `absorb` writes measured pins back into spans.json.
- **Three raws, three T0s:**
  - `work/cut/sync_raw.py <job>` takes each raw's guess from its file name (the hub names the files
    `j6e7umYbh80.<section_start>.mkv`).
  - It xcorrs a head window and a tail window against `source/`, writes `work/cut/raw_t0.<jobdir>.json`, and flags any
    disagreement over 2 ms.
  - splice.sh takes one `-i` per clip, so the multi-raw shape works with no concat.
- **Proven before Phase B on a shadow job:** `work/phaseA/shadow/gypsytales-jalin-phaseA/`.
  - Its stand-in raws sit at the hub's exact sections: 7778 / 7856 / 9836, with source audio over proxy video (black for
    beat 2).
  - sync_raw found T0 = 7778.0000 / 7856.0000 / 9836.0000, corr 1.0.
  - make_edl, then the real splice.sh: 38.33 s, 919 frames
    (`work/phaseA/shadow/gypsytales-jalin-phaseA/outputs/gypsytales-jalin-phaseA.mp4`).

| id | speaker | pin (episode s) | note |
|---|---|---|---|
| 1 HOOK | JALIN | 7889.805-7894.515 | first take kept: the later "secret is love" takes change words (not a repeat) |
| 2 | JALIN | 7782.465-7784.07 | IN hand-pinned: polish took the p-release of "nope." as the onset of "This" |
| 3a | HOST | 7858.85-7860.095 | |
| 3b | JALIN | 7862.22-7864.72 | OUT is 0.55 frame before a camera cut (7864.743): check the last frame in Phase B |
| 3c | JALIN | 7867.964-7870.2 | "at silver" = Anderson Silva (SEQUENCE [ASR]) |
| 3d | JALIN | 7871.08-7872.615 | "time" runs into the host's "well" (7872.628): cut 13 ms before it |
| 4 | HOST | 7896.685-7900.87 | xfade 0.010 into it (shortens 3d's tail) |
| 5 | JALIN | 7902.62-7905.36 | first take kept (the later take changes words) |
| 6 | JALIN | 7907.64-7913.555 | keep_interior 7908.805-7909.785: the APPROVED pause after "and" |
| 7 THE LOOP | JALIN | 9838.33-9843.695 | keep_interior 9841.535-9842.336: the approved pause after "I don't love" |
| 8 BUTTON | JALIN | 9860.447-9866.626 | OUT hand-pinned past the k-release of "back" (polish cut it at 9866.585) |

- **Button check:** F0 on "back" falls from 109 to 86 Hz. His sentence-final floor is 77-86 Hz (beat 1's "love.").
  Voicing ends at 9866.43 and the next word ("and") starts at 9866.93. No run-on, so the MAIN ending holds and the fallback
  is not used. Tool: work/phaseA/f0_button.py.
- **Repeats:** no repeated line in the MAIN table needed a last-take swap. The other takes of beats 1 and 5 change words, so
  the approved words win.

## 3. Audio (shadow cut, the real splice.sh static chain)
- **Runtime:** 38.33 s against SEQUENCE's "about 40 s": within 2 s, under 55 s. Beat 2 has no 3 s hold (§ Beat 2).
- **Levels** (`work/phaseA/levels_phaseA.txt`, from work/cut/levels.py):
  - speech RMS per beat runs from −18.3 to −27.0 dBFS;
  - beat 4 (host) is −25.9 and beat 6 is −27.0 (his quiet "just love" run);
  - every beat's sample peak sits at the −6 dBFS limiter ceiling (beat 6: −7.0);
  - fixed on 2026-12-07: levels.py read 3 dB high through ffmpeg's `-ac 1` downmix of identical stereo. It now takes
    channel 0, and the peaks match astats (−5.94 dBFS) and ebur128;
  - the static chain is kept (rule): SFX levels are set against the LOCAL voice;
  - pause floor: median −61.9 dBFS, 10th percentile −81.9. That is under −50, so no denoise is needed (re-measure on the 4K
    raw's audio in Phase B);
  - the cut is −18.6 LUFS integrated, TP −5.9 dBTP, before the kit's −12 LUFS master.
- **LIMITER PRESSURE:** splice.sh's audio-qa printed this warning on the shadow splice. Its count was not saved to a file.
  Phase B re-reads it on the real splice; if it repeats, set AMPLIFY_DB 2 dB under the measured gain.
- **ASR read-back** (faster-whisper large-v3, under `lock.sh gpu`; `work/phaseA/asr_phaseA.json`):
  - whole cut: 154 of 154 words, ratio 0.987. The only difference is "at silver" → "anderson silva": the read-back hears
    the SEQUENCE fix.
  - 10 joint slices: no clipped first or last word, no inhale, no click.
  - Short slices mishear "was"→"is" and "win"→"one". The whole read and a source slice (7781.5-7785.0) both say
    "This was my first win".
  - **Joint 6 (3d OUT → beat 4) stays OPEN.** It is the tightest edge (13 ms before the host's "well"), and its slice heard
    "Right." where the cut has "Bro,". The whole read has no inserted word. Phase B rechecks it on the real frame grid
    (envelope plus slice).
- **Pauses** (measured gaps under −40 dBFS that are 120 ms or longer, against the words):
  - beat 6's pause sits after "and": 22.13-22.97 cut time; WhisperX has 22.07-23.05;
  - beat 7's pause sits after "I don't love": 30.12-30.64; WhisperX has 30.02-30.82;
  - both are approved (keep_interior); dead-air-qa will flag them as approved.

## 4. Captions (`work/captions/make_chunks.py` -> `work/captions/chunks.json`)
- 52 chunks over the 154 cut words, checked word by word (0 mismatches). Max 19 chars. 22 chunks wiped (42 %). Only `?` used.
- Voices: main = JALIN (white, red wipe on emphasis); yellow = HOST (3a, 4).
- **Key word LOVE:** beat 6 wipes JUST LOVE / LOVE THIS / LOVE THE SPORT / LOVE THE ART / JUST LOVE.
- THE SECRET IS LOVE wipes in beats 1 and 4. In beat 8 it is split SAID THE SECRET / IS LOVE(wipe), because the name stays
  whole.
- Mishear table:

| ASR | caption | why |
|---|---|---|
| at silver | ANDERSON SILVA | SEQUENCE [ASR] fix; our read-back hears "anderson silva" |
| israel | ISRAEL | caps only |
| win (their Short's ASR: "one") | WIN | source words.json, our whole read and a source slice all say "win" |

- **Speaker by lip motion:**
  - host 3a (7858.85-7860.1) and host 4 (7897.86-7900.74): mouth moving (`work/phaseA/frames/lip_host.png`);
  - beat 4's first 1.17 s plays the host's voice over Jalin listening, so those chunks are yellow;
  - every other span shows Jalin talking (`work/phaseA/frames/basecut_2fps.jpg`).
- **Censor check:** no drug or self-harm word in the 154.

## 5. Picture, graphics, SFX plan (`work/plan/graphics-sfx-plan.json`; camera cuts in `work/phaseA/camera_cuts.json`)
- **Camera cuts** (proxy frame-diff, episode clock):
  - 1 = Jalin close;
  - 3a = host;
  - 3b = Jalin wide;
  - 3c and 3d = Jalin close, from the SAME shot (a jump cut);
  - 4 = Jalin close → host at 7897.859 → Jalin wide at 7900.737 (3 frames);
  - 5 and 6 = Jalin wide, from the SAME shot;
  - 7 and 8 = Jalin close, from different shots (shot from 9860.363).
- **Shots:**
  - every studio span is a kit A shot (face-tracked full-height 9:16 crop), so the head holds one place across every jump
    cut;
  - beat 4's last 3 frames use the kit's `freeze` (the host's last frame), so the camera changes once, at the 4→5 joint;
  - whips only at 1→2 (into the fight) and 6→7 (32 minutes later); every other joint is a hard cut;
  - no per-shot push-ins: at most one slow push-in, on beat 8.
- **Overlays** (anchored to words):
  - hook ANDERSON SILVA TOLD HIM / ONE THING (from 'And', y 1357/1442, gone by ~3.2 s);
  - label ADESANYA VS SILVA ('israel' to the 3b→3c cut, low band);
  - tag HE WALKED AWAY ('stepped' to the 7→8 cut, beside the head, low);
  - watermark GYPSY TALES;
  - one caption base just under Jalin's lips;
  - names only: no year, no event number.
- **SFX:**
  - one grep of every job and preset file, 2026-12-07:
    - none of the 7 files is used on an Onyx sample;
    - 5 are used by no job at all;
    - pt-whoosh-medium and pt-whoosh-passby appeared once, on a Scott Clary Short;
    - rf-lowmid-thick was dropped, as it is a candidate in the sister job prithvi-dan-lok-seat;
  - 7 cues: hook whoosh (pt-whoosh-medium) + landing (cd2-impact-distant), whip into the fight (pt-whoosh-passby), fight
    hit on 'win' (cd2-boom-short), label (cd-swell-hit), the time jump (mc-rev-cymbal), tag (mc-downer-boom);
  - 10-14 dB under the LOCAL voice peak, none within 0.25 s of another; exits are silent.

### Beat 2 (the fight inset): a measured problem; the source swap is Affan's call
- **Where we can see it, the episode's inset is BLURRED AT SOURCE** (beat 2's own frames are not on disk yet):
  - Laplacian variance is 3.8-4.9 inside the inset and 97-365 on the studio, every second of ep 7830-7856
    (`work/phaseA/frames/inset_7830_1fps.jpg`, `proxy7830_t12_full.png`);
  - the box is ~x 5-347, y 283-475 on the 854x480 proxy (bottom-left, 40 % x 40 %);
  - made big, it is a smear at any resolution.
- **Proposal, if the pull shows beat 2 blurred too and Affan says yes:** the same fight as it appears in THEIR Short
  (`reference/nVjeT0iZt9M.mp4`, sharp: Laplacian 800-1250). Without his yes, the episode's own picture at 7782.5 as
  pulled.
  - Shot ref 7.629-12.759; take ~7.70-9.33 (1.63 s).
  - Crop below their burned captions (y >= 0.50).
  - Not the tale-of-the-tape card: its age, height and reach numbers are not in SEQUENCE.
  - Play it at its native 608 px width (no upscale), as a sharp panel over a blurred copy. Pre-composite it in the job
    folder: the kit's FIT always fits to the width, a 1.78x upscale.
  - Check every edge frame for promo frames, lower thirds and QR codes.
- **Phase B:** if the 4K pull shows the inset SHARP at 7782.5, use the episode's own inset per SEQUENCE.
- **No 3 s hold:**
  - 7787.4-7790.6 is digital silence (−80 dBFS);
  - the host's "So," starts 0.44 s after "UFC.";
  - "nope." ends 0.26 s before "This";
  - so beat 2 = the line plus natural margins, 1.6 s. This is a measured deviation, stated in the report.

## Phase B (when raw/PULLED.txt exists)
1. Normalise each `work/raw-orig/j6e7umYbh80.<start>.mkv` into `raw/` (video copied, audio
   `aresample=async=1:first_pts=0` to FLAC). Then run `python work/cut/sync_raw.py .` and do a mouth check on the first
   word of each raw. Probe the fps (expected 23.976).
2. Run `python work/cut/make_edl.py build . --t0 work/cut/raw_t0.<jobdir>.json`, then splice.sh. Then:
   - the ASR read-back (`lock.sh gpu` + work/cut/asr_readback.py);
   - work/cut/levels.py and the floor;
   - the limiter decision;
   - the 3b-OUT last-frame check and the 8-IN first-frame check.
3. Beat 2: look at the 4K inset at 7782.5. If it is sharp, use it (SEQUENCE). If it is blurred, use THEIR Short's fight
   only on Affan's yes; otherwise use the episode picture as pulled.
   - Joint 6 recheck (3d OUT, 13 ms before "well"): envelope plus a slice on the real frame grid, with the 3b-OUT and 8-IN
     checks.
4. Build with the kit (`yt/spec.json`): the shots of § 5, `kit_chunks` from work/captions/chunks.json, the hook, stamps
   and tags, the watermark, the SFX of the plan. Then the BUILD-COMMON § 5 gates, the Opus cold read, the BEFORE/AFTER review
   and delivery.

## BUILD LOG (Phase B, 2026-12-07, build session, Sonnet 5.5 xhigh)
### B1. Sync (hub pull: 3 AV1 3840x2160 23.976 + opus files in work/raw-orig/, raw/PULLED.txt)
- **Normalised** into `work/raw-norm/gypsy-{7778,7856,9836}.mkv` (video copied, audio `aresample=async=1:first_pts=0` to FLAC).
- **Audio T0 per file** (`work/cut/t0_map.py`, every 3 s window, corr ~1.0): 7778 = 7770.021, 7856 = 7850.0205, 9836 = 9830.0205
  (`work/cut/raw_t0.gypsytales-jalin-secret-is-love.json`). The Phase A `sync_raw.py` head window gave wrong T0s (e.g. 7776.77); superseded.
- **Video start, measured from the first PACKET:** 7778 = 7.749 s, 7856 = 5.827 s, 9836 = 1.801 s. The mkv stream header says
  0.000 for 7778 and 7856 (the section pulls start the picture at the first keyframe kept). The hub flagged only 9836.
- **Kit choke → H.264 intermediates (hub-allowed):** splice.sh on the 4K AV1 raws dropped 119 of 920 frames SILENTLY (801 out,
  `work/cut/base_bad_801frames.mp4`, `splice_phaseB.log`): one decoded input per raw feeding many out-of-order segments overflows
  ffmpeg's queues. Fix: `work/cut/make_seg_raws.py`, one libx264 **CRF 12** intermediate per span in `raw/seg-*.mkv`, cut on the full
  raw's own frame grid (first packet + k/FPS), audio decoded from 0 and atrim-ed by timestamp (FLAC).
  - Two bugs found and fixed in that script: (1) it first read the header's 0.000 start, so segs 1-6 began 29-33 ms late (picture
    ahead of sound by 0.7-0.8 frame); found by frame-diffing seg-2 (cuts at 23/71 vs 24/72) per the advisor; (2) an input `-ss` on
    the FLAC landed one span 12.9 ms off; replaced by atrim.
  - **Proof per span:** frame count exact; frame j = full-raw frame k0+j (passthrough decode, error 0.05-0.08 vs 0.6-17.7 at ±1,
    `work/cut/seg_picture_identity.json`); frame k0 sits at s0 within 1.1 ms (assert); audio samples bit-identical to the full raw at
    round(s0·48000) (max diff 0.0); audio xcorr T0 within 1 ms on all 11 (`work/cut/seg_t0_xcorr.txt`).
- **Picture vs an independent download:** every camera cut in the 4K pulls lands **+28 to +31 ms** after the same cut in the
  Phase A proxies (18 cuts, two files, `work/cut/raw_vs_proxy_cuts.json`). One of the two YouTube formats carries a ~30 ms A/V
  offset; under 1 frame (41.7 ms) and inside the ±45 ms audibility bound. The 4K pull (the delivery source) is kept exactly as
  served; not nudged without mouth evidence (Phase A's lip-motion correlation was unreliable).
- **Beat 2:** the pull shows Jalin on camera at ep 7782.28-7784.29 (close; the host either side). There is no fight inset at beat 2
  in the episode. Built as the episode shows it (Jalin close, the same camera as beat 1, hard cut). No 3 s hold.

### B2. Cut (make_edl.py on the intermediates, splice.sh)
- 11 spans, **922 frames = 38.455 s** at 23.976 (video = audio duration). The edges re-snapped onto the true frame grid (they are
  NOT the Phase A numbers: e.g. 3b start −32.9 ms, 6 start −32.5 ms, 5 end +37 ms; `work/cut/make_edl_phaseB3.log`).
- **AMPLIFY_DB=2** = 2 dB under the measured +4 (LESSONS pilot-cut rule for Onyx sources; breadbasket precedent). Limiter pinned
  302 samples in 50 events (+4 dB had 585 in 74). yt_mix re-gains toward −12 LUFS (it lands at −12.4), so nothing is lost.
- **audio-qa "ambience holes"** at 6.30 s (2→3a) and 26.86 s (6→7): both sides of each joint are the episode's own near-silence
  (−65 to −75 dBFS for 30-50 ms between the words); measured envelopes, not a crossfade fault.
- **Joint 6 (3d→4):** 3d now ends at 7872.6142, in the valley between "time" (ends 7872.60) and "well" (7872.635): no "well" bleed.
- **3c start (7867.9429):** the frame grid gives 21 ms of the −40 dB tail of "like" or clips the onset of "that"; the word wins. The
  canonical transcript therefore carries a 10 ms "like" (155 words); the caption chunk THAT WAS MY absorbs it, pinned to the cut.
- **Runtime end:** "back" ends 38.354 s; the cut ends 38.455 s (0.10 s after the last word).

### B3. Build (YouTube kit, `yt/build_spec.py` -> `yt/spec.json` -> `yt_build.py`)
- **v1** (`outputs/...sample-yt.v1.mp4`, `yt/work/build_v1.log`): 922 frames, 7 shots (all A, head lock at the 5 same-camera joints,
  no size chaining), one whip at 26.86 s (the 2:11:53 -> 2:43:58 jump, a source change), one push-in on beat 8 (1.00 -> 1.06).
  Its gates found 4 defects, all fixed from the source in `yt/build_spec.py` (v1 kept as `work/qc/build_spec.v1.py`):
  1. **The whip cue masked a word.** `yt/cue_check.py` LOCAL: the reverse cymbal swelled 1.0 dB under Jalin's soft "Just love."
     (26.32-26.75 s, phone band −30.8 dB, 13-14 dB quieter than the words around it). The YouTube kit's own rule is silent whips
     (README § 11), so the cue is gone; v2 = 4 cues.
  2. **Captions touched the lip on 15 of 922 frames** (`work/qc/mouth_vs_caps.py`: lower lip + 3.5 % face height up to 1136 px vs
     the cap top 1122). The base now uses the MAX lip, not p95: caption y 1165 -> **1183** (cap top 1140; 0 frames touch).
     Watermark 1263 -> 1281, labels 1385 -> 1403.
  3. **The watermark was 47 px** (kit constant, `yt_overlay.py`); BUILD-COMMON says type >= 48 px. Job CSS sets 48 px (kit untouched).
  4. **A caption change 3 frames before the whip** (yt_captions warning, chunk f641 vs cut f644): EVEN WHEN I STEPPED is pinned to
     frame 644, JUST LOVE stays to the cut. (f362 vs chunk f364 stays: the episode's own camera cut falls inside "Silva".)
  - Mix target_tp −1.5 -> −1.2 (the kit's 3-pass re-trim stopped at −12.4 LUFS at both settings; nothing gained, nothing lost).
- **v2** (`outputs/...sample-yt.v2.mp4`, `yt/work/build_v2.log`): the gates below are measured on it.

### B4. Gates (v2)
| Gate | Measured | File |
|---|---|---|
| Frames | 922 = 38.455 s, h264 1080x1920 24000/1001; AAC 265 kbps | ffprobe |
| Picture frame-locked to the splice | the frame-diff spike at all 11 joints lands on the same frame as the base; global lag 0 | inline numpy (B4 command) |
| A/V | final audio vs base: xcorr lag 0 samples; picture lag 0 frames; base sync proven in B1 | same |
| Loudness | −12.4 LUFS integrated (MISS by 0.4 LU: BUILD-COMMON says −12, no tolerance; the kit's 3-pass re-trim stops there), true peak −1.4 dBTP | ebur128 on the mp4 |
| Cues | PASS: 4 cues, each crest within 1 frame of its event; peaks 11-13 dB under the voice peak (spec `under`); no LOUD, no WEAK; the only gap < 0.25 s is the hook pair (one event) | `yt/cue_check.py` |
| ASR read-back, final mix | 152 of 155 words; the 3 others: the silent 10 ms "like" sliver at 3c (B2, never captioned) and "at silver" heard as "Anderson Silva" (the caption says Anderson Silva). No clipped word | `work/cut/asr_v2_final.json`, `work/qc/asr_diff.py` |
| Captions | 52 chunks, only letters, digits, ' ! ?; one fixed y 1183 (`fixed_y`); 0 frames with the lip at the cap top | `yt/spec.json`, `work/qc/mouth_vs_caps.py` |
| Centring | face-centre x median per shot 499-566 px (frame centre 540); s07 (11.6 s, he moves) 23 % of frames > 100 px off | `work/qc/face_centre.py` (v1 picture = v2 picture) |
| Safe zone / edges | hook y 1357/1442, captions 1183, watermark 1281, labels 1403: all inside 200-1620; hook max_w 840 (120 px margins); labels >= 160 px from the edges (contact sheet) | `work/qc/v2_sheet.jpg` |
| Overlay edges | label 1 enters on cut 181, both labels leave 0.25 frame before cuts 242 / 773; label 2 enters on "stepped" 11 frames after the whip (not near a cut) | `yt/spec.json` stamps |
| On-screen text | ANDERSON SILVA TOLD HIM / ONE THING, ADESANYA VS SILVA, HE WALKED AWAY, GYPSY TALES: all from SEQUENCE.md MAIN | `yt/spec.json` |
| Runtime | 38.455 s; "back" ends 38.354 s (0.10 s before the end) | transcript |
| Censor | no drug or self-harm word in the 155 | transcript |
| Third-party footage | none in the sample (beat 2 has no inset in the episode, B1) | |

### B5. QC: ONE Opus cold read of v2 + the review (`work/qc/opus/OPUS-READ.md`), then ONE fix round from the source (v3)
Opus found 0 blockers, 2 FIX, 3 MINOR:
1. **FIX (contract): beat 2 has no fight inset and no ~3 s hold.** Not fixable from our files: the episode has no inset at beat 2
   (B1). It stays OPEN for Affan (their Short's fight footage needs his yes). Runtime 38.46 s, not ~40 s, for the same reason.
2. **FIX: the head jumped at same-camera cuts.** Opus measured the eye line moving 82 px at f113 (FIX) and 61 px at f296
   (MINOR). Our own track of the same picture (`work/qc/face_centre_v1.json`) read 99 / 72 / 32 px at f113 / f296 / f333. The cause was z0 1.0, a
   full-height crop of the 4K frame, which leaves the head lock no vertical room, so it matched x only. **Fixed:** s01 and s04 (the
   close camera's two jump-cut runs) at z0 **1.125**, exactly 1:1 source pixels (1920 of 2160 rows, no upscale), fy_out 0.41.
   - Measured, eye line across the cut (`work/qc/joint_eyes.py` on `work/qc/face_centre_v3.json`): f113 +14 px, f296 −26 px (he turns
     his head on that cut; the landmarks are noisy), f333 −17 px. In-shot movement is 20-45 px.
   - Tried and rejected: 1.08 (f296 still −64 px), 1.10 (f296 −47 px, clamp-limited), 1.14 (fine, but a 1.3 % upscale).
   - The wide camera (f501 +32 px) and s07 (f773 +7 px) stay as they were.
   - **Size across the cut** (face-box width, 4-frame means, same file):
     - f113: 639 to 658 px (+3 %);
     - f333: 632 to 611 px (−3 %);
     - f296: 641 to 524 px. This is yaw, not scale. He turns to profile on that cut: the width dips to 480 at f302 and is back to
       642 by f306, and the cap and glasses are the same size on both sides (`work/qc/joint296_strip.jpg`, f292-f306).
   - At z0 1.125 the cap crown reaches the frame top on s01/s04 (proof sheet f0, f246). The brim sits at about y 360 and the eye
     line at y 560-700, so the face stays inside y 200-1620.
   - The caption base is now MEASURED on the rendered picture (`work/qc/lip_measured.json`: lower lip max 1138 px), giving y 1187,
     watermark 1285, labels 1407.
3. **MINOR: three caption edges sat 2 frames off cuts.** Pinned onto the cuts: HE'S ONE OF MY at f296, BRO ANDERSON SILVA at f333
   (OF ALL TIME now runs to the end of "time"), TELLS YOU at f362. yt_captions now reports no chunk-vs-cut mismatch.
4. **MINOR (review): mixed rounding.** Both times now use the start of "the secret is love" rounded to the nearest second: ours 1.80 s
   gives 0:02, theirs 48.43 s gives 0:48. The on-screen text is unchanged; the facts in ba.json now state the rule.
5. **MINOR (review): the third clip started inside the onset of "I".** It now starts at their 78.41 s (the −38 dB dip). The review
   audio ramps up from the −88 dB join over ~35 ms; there is no step.
- **v3 gates:**
  - 922 frames; picture spikes on all 11 joints, lag 0;
  - −12.4 LUFS (a 0.4 LU miss, left as is: fixing it means a kit change or a second gain pass on top of the master) / −1.4 dBTP;
    AAC 265 kbps; cue_check PASS;
  - the decoded audio is bit-identical to v2 (md5 9fb2a30a…), so the v2 ASR read-back stands (152/155, no clipped word);
  - 0 frames with the lip at the caption top.

### B6. Delivered
- `outputs/gypsytales-jalin-secret-is-love.sample-yt.final.mp4` (= v3) and
  `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.yt.final.mp4`, md5 **7217e628e6cd687924237111e3c6b29e** (both).
  38.455 s, 922 frames, 1080x1920, 23.976, h264 + AAC 265 kbps.
- Proof sheet (16 frames, f0-f921): `outputs/gypsytales-jalin-secret-is-love.sample-yt.proof-sheet.jpg`.

### B7. BEFORE/AFTER review (`review-ba/ba.json`, kit `presets/youtube-shorts/onyx-samples/kit/before-after/`)
- **Their Short:** `analyze_short.py`, 88.07 s, 25 whole-frame cuts, avg shot 3.39 s, −18.9 LUFS. Played 0-20 s, 46.60-49.63
  (the secret line) and 78.41-82.45 (the ending).
- **Header:** "1,699 VIEWS ON 4 DEC" and "139K SUBSCRIBERS" (info.json, fetched 2026-12-04). No Shorts-page median is on file and
  there was no network, so the header carries subscribers instead of a median.
- **Callouts:**
  - 3 WORKS: Title (the loop), Opening (the tale of the tape from frame 0), Editing (fight split, green/white captions).
  - 3 GO FURTHER: Length (88 s, the story fits in 38 s), Hook (the secret at 0:48), Ending ("I met a gypsy").
- **AFTER:**
  - header: "38 S. THEIRS: 88 S", "THE SECRET AT 0:02", "THEIRS: AT 0:48";
  - tags: THE SECRET, FIRST · THE NAMES ON SCREEN · 32 MINUTES LATER IN THE EPISODE · THE PAYOFF: LOVE IS BACK.
  - Their Short has more designed graphics than ours, so no graphics count is claimed.
- **End card:** "From Gypsy Tales, Chapter 427 with Jalin Turner". The host's conditions are not on file.
- **Built on the final:** 69.82 s; `qc_ba.py` ALL PASS (13/13): sections −17.8 / −18.0 LUFS, offsets 0.0 / +0.3 ms, 14 cues at
  12-17 dB under the voice. `review-ba/frame-sheet.jpg` was looked at.
- **Delivered:** `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.review-ba.mp4`, md5
  **a01838d1d08b9d460925abd4ac37a856** (equal to `review-ba/`).
- **Cost:** $27.68 = 1.26 % of the week (session-cost.py, session 6ea63568, whole build session incl. Phase A).

### B8. v4: the graphics layer rebuilt (Affan 2026-12-07 "so watered down", via the Onyx hub; STYLE only, the cut untouched)
- **The ask:** Scott Clary-level overlays, MG and VFX through the whole Short (ENGINE + UPGRADES + the FX catalog pass), an SFX on
  every overlay, and an opening overlay that shows Jalin was on the card with Anderson Silva. A new version next to the old one.
- **Plan:** `work/v4/GRAPHICS-PLAN-v4.md` (catalog pass 137/137 stills; § AS BUILT at the end). Every frame of THEIR Short used, with
  its crop: `work/v4/SOURCES.md`. No network: the card is built from their Short's broadcast tale-of-the-tape, not a downloaded poster.
- **Build:** `yt/scenes.py` bakes G1-G13 into the kit picture (picture.mp4 -> picture.v4.mp4), then whip-slide, then
  `yt_build.py v4 --skip picture` (labels, pins, hook, cues from `yt/build_spec.py`; v3 = `work/qc/build_spec.v3.py`; SFX slices
  `yt/sound.py`, v3 = `work/qc/sound.v3.py`; `python yt/sound.py` must run before the build when a slice changes).
- **What v4 adds** (all frames of their Short, SOURCES.md):
  - G1 f0-112: the card on frame 1, under his face: a red UFC tab; ADESANYA VS SILVA = MAIN EVENT (both thumbs), JALIN TURNER =
    PRELIMS (his tale-of-the-tape photo); his row draws a gold rim on "told". Hook ANDERSON SILVA TOLD HIM / ONE THING above it.
  - G2 f113-150: his first UFC win (the celebration) as a 1.15x cutaway + label FIRST UFC WIN.
  - G4 f181-241: the real Adesanya vs Silva as a 1.15x cutaway + label ADESANYA VS SILVA.
  - G6 f296-332: an ANDERSON SILVA trading card (gold frame, sheen, tilt settle).
  - G8 f362-433: the quote card THE SECRET IS LOVE, word by word on the host's line, LOVE in red, credit ANDERSON SILVA.
  - G10 f501-643: a montage of HIS fighting life in a window under his face, cut on every "love", a 3-frame white flash per cut.
  - G12 f740-772: his own portrait (cold plate) on "the outcomes that are happening".
  - G13 f797-921: the quote echo plate on his chest; his walk-off at the cage on "step away"; him in the octagon, smiling, on "now the
    love is back", while the blurred plate warms and a light leak comes in (his skin is never graded).
  - 18 SFX cues (hook pair, rim draw, cut thuds, card thud, panel slides, 5 montage ticks, tag boom, cold air, love hit, warm rise).
- **Builder fixes before the read:** the first cut swish masked the soft "Th" of "This was" (ASR: "It wasn't"), so the cue on f113 is a
  0.09 s thud ON the cut; ASR now hears "This". No cue on the host's LOVE (it read LOUD at every level). The labels' boxes and faces
  are measured on the overlay alpha (`work/v4/qc_labels.py`).
- **ONE Opus cold read** (`work/qc/opus4/OPUS-READ-v4.md`, crops in `crop/`): 7 items, then ONE fix round from the source:
  1. **FIXED: split windows ran to y 1857 with faces below 1620** (G4 cut Silva at the jaw; the montage cut a chin and a cheek).
     Windows are now 608 x 384 at 1.0x (native, no upscale), y 1236-1620; every crop re-placed on the faces measured in their
     frames (`work/v4/split_faces.py`); the shadow-boxing shot FOLLOWS his face (their 1461-1475, it crosses the frame); G4 became
     a cutaway like G2 (both faces need 410 source rows). The watermark sat over montage faces, so it is off from cut 501 to cut 644.
     New gate `work/v4/qc_panels.py`: 0 fails (two YuNet false positives, a fist and a torso, looked at:
     `work/v4/fix/false_positives_1432_1459.jpg`).
  2. **FIXED: two captions started 6 / 5 frames before their joint:** BUT HE TOLD ME THAT on 501, LIKE ANDERSON SILVA on 773.
  3. **FIXED: the cold grade greyed his skin** (G12; G13a/b too). The windows keep their colour; the cold and the warm-up live in
     the blurred plate (and the light leak).
  4. **NOT CHANGED: "same-camera whip at f644".** f644 is the 6->7 joint, a 32-minute jump in the episode (2:11 -> 2:43:56): a real
     change of scene, where Affan's rule puts a transition. f242 is the episode's own camera change (wide 3/4 -> frontal close).
  5. **NOT A DEFECT: "type under 48 px".** The rule is the font size: every font is >= 48 px (scenes.py `font()` asserts it; the
     watermark is #wm 48 px, the hook 54.7 / 85.7 px). Opus measured cap heights (~0.7 em).
  6. **CHANGED: "UFC 234"** (true: their f12; but SEQUENCE.md says no event number): the tab now reads UFC. Open for Affan.
  7. **FIXED: frame 0 was half-built:** the card is complete on frame 1, with a 10-12 px settle. Its tab settles in from the RIGHT
     (from the left it sat at x 52 on f0-3, inside the 60 px edge: found on my own full-size look after the fix round; now keyed).
  - Also looked at full size after the fix round: the fight windows' top rows (no residue of their burned captions, which end at
    their y 517; the crop starts at 522), the face-following shot f616-630 (the face holds, the background moves with their own camera
    move), G4 at 1.15x (their broadcast is a little soft, acceptable, like G2).
- **v4 gates (the final file):**

| Gate | Measured | File |
|---|---|---|
| Frames | 922 = 38.455 s, h264 1080x1920 24000/1001; AAC 279 kbps; 0 black frames (blackdetect) | ffprobe, ffmpeg |
| Loudness | −12.1 LUFS integrated (0.1 LU off the −12 target, logged as in B4), true peak −1.4 dBTP | ebur128 on the mp4 |
| A/V sync | audio vs the base cut: xcorr lag 0 samples (corr 0.968); picture vs the v3 final on 6 plain spans: smallest diff at offset 0 in all (1.1-1.4 vs 2.3-12.7) | `work/v4/qc_sync.py` |
| Cues | PASS: 18 cues, each crest within 1 frame of its event, set 9-14 dB under the voice peak (spec `under`), no LOUD, no WEAK | `yt/cue_check.py` |
| ASR read-back | 152 of 155; the 3 others are the known silent "like" sliver and "at silver" heard as "Anderson Silva" (the caption). Run on build v4h; the delivered file's decoded audio is bit-identical to it (s16 md5 cfcb5035…) | `work/cut/asr_v4h.json`, `work/qc/asr_diff.py` |
| Captions | 52 chunks, one base y 1187; 0 frames with the lip at the cap top (lip max 1089 vs 1144); no chunk before its cut | `work/qc/mouth_vs_caps.py`, `yt/captions.json` |
| Graphics vs his face | 0 fails; smallest gap 44 px (split panels), 63 px (echo plate) | `work/v4/qc_faces.py` |
| Labels + hook | 0 fails: plates inside x 60-1020 / y 200-1620, >= 60 px off every face | `work/v4/qc_labels.py` |
| Window content | 0 fails: every window inside y 200-1620; 128 montage faces inside their window; watermark off f501-643 | `work/v4/qc_panels.py` |
| Safe zone, type | 1240 key boxes (the card's tab plate included) inside x 60-1020 / y 200-1620, every font >= 48 px (asserted while rendering) | `yt/scenes.py`, `work/v4/key_boxes.json` |
| Sequence | the approved cut, audio and words unchanged (same EDL, same voice); only the picture layer and the cues changed | `transcript/cuts.json` |

- **Delivered:** `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.yt.v4.mp4` = `outputs/gypsytales-jalin-secret-is-love.sample-yt.v4.mp4`,
  md5 **3cc0e6d8c1b4186829b5954903601a8e**. The v3 final is untouched (md5 7217e628e6cd687924237111e3c6b29e, both copies).
- **Cost:** the whole session now $51.92 = 2.36 % of the week, so v4 = about $24.24 (1.10 %) (session-cost.py, session 6ea63568, measured
  before the closing log edits and the advisor call).

### B9. v5: the sound layer rebuilt (Affan 2026-12-07 "sfx are still cheap sounding despite having epidemic sound", via the Onyx hub; SOUND ONLY)
- **Scope:** only the SFX changed. Picture, cut, captions and graphics are v4's: v5 carries v4's video stream byte for byte
  (`-c:v copy`, video md5 ff3a18e5… in both). The kit's own v5 render matched v4 on 921 of 922 decoded frames, so per the advisor the
  shipped file is v4's video + the v5 mix: `yt_mix.py`'s `yt/work/mix.wav` encoded the kit's way (AAC 320k, 48 kHz, -t 38.4551).
  Kept for the record: `work/v5/<job>.sample-yt.v5.kit-render.mp4` (the kit's render), `...v5a.asr-fail.mp4` (see ASR below) and
  `...v5b.pre-50ms.mp4` (before the 50 ms floor, see Level).
- **Source:** a FRESH Epidemic search for this job (epidemic-sound connector), 8 WAVs in `sfx/epidemic/<take>/` (`sfx/epidemic/SOURCES.md`:
  titles, ids). **Affan approved the downloads in chat on 2026-12-08 ("Yes, download them")**; the brief's no-network rule otherwise stands.
  Rejected by title before download: impact, hit, boom, thud, sub, swell, riser, reverse cymbal, stinger, trailer, cinematic, scifi,
  magic, and all foley. Four titles are the same takes as the Patrón set he approved, pulled fresh.
- **Slices** (`yt/sound.py` -> `yt/sfx-v5/`, v4's `yt/sfx/` untouched; backup `work/v5/sound.v4.py`): each starts <= 0.14 s before its
  crest (a short quarter-sine fade-in where the take rises slower), ends at crest + 0.20 s with a 0.13 s quarter-sine fade (the crisp recipe).
  Measured (`sfx3_measure.py` method, -20 dB onset): attack 0.07-0.14 s, gone 0.04-0.16 s after the crest, tonal p90 11.2-12.6 (gate <= 13).

| slice | take (Epidemic title) | attack | tail to -20 dB | tonal p90 |
|---|---|---|---|---|
| open-airy, scene-airy | Designed, Whoosh, Soft Airy | 0.09 / 0.14 | 0.14 / 0.14 | 11.7 / 11.4 |
| scene-light | Swooshes, Whoosh, Designed, Swoosh, Light | 0.13 | 0.16 | 11.3 |
| card-air | Swooshes, Whoosh, Designed, Generic, Air | 0.11 | 0.08 | 12.6 |
| crisp-classic | Swooshes, Swish, Short, Classic, Noise, Filter, Dry | 0.08 | 0.14 | 11.2 |
| cut-classic (cue 2) | the same Classic take, gone 60 ms after its crest | 0.08 | 0.04 | 11.1 |
| tag-cloth | Fight, Cloth, Arm Whoosh, Clean | 0.07 | 0.04 | 11.3 |

- **Cues: 10 (v4 had 18), one per graphic ENTRANCE, crest on the move's fastest frame** (`yt/build_spec.py`, backup `work/v5/build_spec.v4.py`;
  plan `work/v5/SFX-PLAN.md`). Variety: 5 takes for 10 cues, none more than 3 times, never twice in a row.

| # | crest | entrance | slice |
|---|---|---|---|
| 1 | 0.095 s (f2) | frame 1: the UFC card + the hook slide in (one event) | open-airy |
| 2 | f113 | cut to the first-win cutaway (FIRST UFC WIN lands with it) | cut-classic |
| 3 | f181 | the Adesanya vs Silva cutaway (its label lands with it) | scene-light |
| 4 | f296 | the Silva trading card rises (ease-out: fastest on its first frame) | card-air |
| 5 | f362 | the quote card opens | scene-airy |
| 6 | f501 | the frame splits for the love montage | scene-light |
| 7 | f659 | the HE WALKED AWAY label lands (the kit calls it a stamp; power4.in slam, fastest at its end) | tag-cloth |
| 8 | f740 | the cold portrait cutaway | scene-airy |
| 9 | f862 (on the cut; "So" starts 19 ms after it, hence the short tail) | the walk-off cutaway | cut-classic |
| 10 | f897 | the octagon cutaway | scene-light |

  Silent: the rim draw (f25, a fill), the quote's words and credit, the montage's inner cuts, the whip 6->7, the quote echo (f797),
  every cut back to the face. The kit warns "hook card has no whoosh and no hit": deliberate, the opening is ONE scene swish.
- **Level** (the `projects/shorts-cooked-not-your-fault/work/sfx3_build.py` method): each cue's peak 15 dB under the LOCAL voice peak
  (+-1 s, cue_check's window) and never closer than 19 LU to his short-term loudness (K-weighted, 3 s at the crest); spread <= 3 LU.
  **Plus (the advisor's final check): the cue's loudest 50 ms at least 19 dB under the voice's loudest 50 ms within +-1 s**, measured
  as `yt/cue_check.py` does (BUILD-COMMON's reference reels: "loudest cue 19.6 dB under the voice beside it"; 19.1 for margin). The first
  build met only the first two: five cues sat 17.1-18.9 dB under at 50 ms. Landed: 19.1-21.3 dB under at 50 ms (binding on cues 2, 5, 6,
  7, 9), 15.0-17.1 dB under the local peak, 23.6-28.4 LU under; cues 3 and 10 trimmed 0.3 dB by the 3 LU spread cap. yt_mix gets
  `gain_db` (-20.0 to -22.1 dB). On this limited voice the local peak is the global peak within 0.4 dB.
- **v5 gates (the final file):**

| Gate | Measured | File |
|---|---|---|
| Frames | 922 = 38.455 s, h264 24000/1001 (v4's stream); AAC 267 kbps (320k target) | ffprobe |
| Loudness | −12.0 LUFS integrated, true peak −1.4 dBTP | ebur128 on the mp4 |
| A/V sync | audio vs the base cut: xcorr lag 0 samples (corr 0.971); picture: 922/922 decoded frames identical to v4 | `work/v5/qc_sync_v5.py` |
| Cues | PASS: 10 cues, crests within 3 ms of their events (cue 1: 15 ms), no LOUD, no WEAK, no gap; full band 19.1-21.3 dB / phone 13.8-20.0 dB under the voice's loudest 50 ms within 1 s (cue 1 sits ON the WEAK line in the phone band, −20.0: passes, level left at its 15 dB) | `yt/cue_check.py` (this job's copy of the chris-do `ig/cue_check.py` criteria) |
| Shape, tone | attack <= 0.14 s, tail <= 0.16 s, tonal p90 <= 12.6 on every slice | `sfx3_measure.py` method |
| ASR read-back | 152 of 155, the known two ("like" sliver, "at silver" heard as the caption's "Anderson Silva"). First pass 150: "This was" heard as "it wasn't": "This" starts 30 ms after the f113 cut and crisp-classic's 0.2 s tail sat on it (v4's failure again). Fix: cue 2 = cut-classic, the same take gone 60 ms after its crest; cue 9 ("So" 19 ms after its cut) got the same slice ON the cut | `work/cut/asr_v5.json` (earlier passes `work/v5/asr_v5a.json`, `asr_v5b.json`), `work/qc/asr_diff.py` |
| Picture gates | carried over from v4 (same video stream): faces, labels, panels, safe zone, captions/lips | B8 |

- **Delivered:** `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.yt.v5.mp4` = `outputs/gypsytales-jalin-secret-is-love.sample-yt.v5.mp4`,
  md5 **0b2d6d6f9d4878b034cefd1be9494546**. v4 and the v3 final are untouched.
- **Cost:** the whole session now $66.38 = 3.02 % of the week, so v5 = about $14.46 (0.66 %) (session-cost.py, session 6ea63568, measured
  before the closing log edits and the advisor call).
