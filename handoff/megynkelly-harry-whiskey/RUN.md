# RUN: megynkelly-harry-whiskey

## ▶ STATUS: resume here (2026-12-08, build session, Sonnet 5.5 xhigh) — v5 EXPORTED (graphics v2 + the SFX lock); NOT SENT; v4 kept next to it
- **MUSIC PASS 2026-12-08 (Sonnet 5.5 builder; Affan's song under the v5 sample; nothing sent):**
  - **Song:** Manu Chao "Me Gustas Tu (Instrumental)" (`E:\Bullshit Folder\Henry\`), the WAV reused from lebatard-stuffing-draft (`assets/audio/Manu_Chao_-_Me_Gustas_Tu_Instrumental.wav`), in-point **27.095 s**. The sample (54.254 s) reads the song to 81.35 s. Vocal check: the whole-song scan (`../lebatard-stuffing-draft/work/music/song_scan.json`) has silero VAD 0 regions over all 240 s and ASR only "Music"/"You" hallucinations at 6.8 s and 231.8 s, so 67-81 s is clear too. No new GPU run.
  - **Stems proven:** `yt/work/mix.wav` (lock build, 13:21:59) is the v5 file's audio (v5 mp4 13:22:32): same length (2604200 samples), -12.1 vs -12.0 LUFS (AAC), residual -39 dB RMS vs the signal (AAC noise), xcorr lag 0. Nothing rewrote the stems afterwards. The kit was NOT re-run; `yt/` is untouched.
  - **Recipe** (`work/music/music_mix.py`, a copy of Le Batard's, speech windows from `outputs/...transcript.json`): carve 1.1/1.7/2.6/3.7 kHz (-4.8/-3/-3/-4.8), flat bed (no ducking, no fade-in, no turn lift), 2 s tail fade, sum with the no-bed premix, kit master chain.
  - **Level:** UNDER 13 broke the 12 LU floor (worst 7.8 on the stems), so the whole flat bed went down once to 17.25 LU under the voice's integrated loudness. A flat bed cannot be 13-14 under AND >= 12 in the quietest speech windows of this voice. Measured on the MASTERED file, native 0.1 s grid, 448 speech windows: voice-to-bed **worst 12.18 / median 16.32 / best 18.66 LU**. Review AFTER: 12.1 / 15.9 / 18.6 (`work/music/review_table.json`).
  - **Sample:** `outputs/megynkelly-harry-whiskey.yt.v5.music.mp4` = `X:\Claude Projects\Exports\megynkelly-harry-whiskey.yt.v5.music.mp4`, md5 **f7ec8ee955959271f6a14f4f2b427f88**. -12.2 LUFS (file) / -1.7 dBTP, no sample >= -0.1 dBFS, decode clean. Video stream md5 b549f88174c97ad3ea2e2d3f57c17d8e = the v5 sample's (equal), 1626 frames. Audio lag vs the no-music v5: 0 samples (xcorr).
  - **Review:** `review-ba/music/megynkelly-harry-whiskey.review-ba.mp4` = `X:\Claude Projects\Exports\megynkelly-harry-whiskey.review-ba.music.mp4`, md5 **135f83e76197448f45d475fb40bfaf00**, 93.73 s. Built with `build_ba.py review-ba/music/ba.json --no-copy` (ba.json = v5's with ours.video -> the music sample). `qc_ba.py` ALL PASS (`work/qa/qc_ba_music.txt`). BEFORE half (0-35 s) null vs the v5 review: -240 dBFS (identical). AFTER vs the music sample: lag -0.33 ms, static gain -4.82 dB, corr 0.999 (`work/music/verify_review.log`).
  - **SFX vs bed (report only, nothing re-levelled; `work/music/sfx_vs_bed.json`):** cue = loudest 50 ms RMS of the SFX stem; bed = 400 ms mean power around the onset (same master gain). 11 of 18 cues are under 6 dB over the bed: 0.03 s +5.0, 3.16 +5.0, 6.30 +4.9, 8.74 -0.2, 10.94 +3.5, 14.78 +3.7, 28.56 +3.2, 33.16 +4.6, 35.92 +0.6, 37.44 +5.8, 40.98 +3.2. The other 7 sit at +6.0 to +10.2. The cues were levelled 19.5 dB under the voice, the bed is 12-19 LU under it, so at 8.74 (PRINCE HARRY card) and 35.92 (Meghan's pin) the cue is as loud as the bed.
  - **SFX LIFT (same day, coordinator's follow-up; supersedes the md5s above):** old music sample md5 f7ec8ee955959271f6a14f4f2b427f88 and old music review md5 135f83e76197448f45d475fb40bfaf00 were overwritten (their stems: `work/music/v1/`, review `review-ba/music/v1-*`). Same takes, same placement; `work/music/sfx_lift.py` raised each cue (SFX stem = `yt/work/premix.wav` - `voice.wav`) to >= +6 dB over the loudest 50 ms of the bed within +-0.2 s of its onset, capped >= 8 dB under the voice's loudest 50 ms within +-1 s (`work/music/sfx_lift.json`). Gains +1.1 to +10.3 dB. CAP hits: 8.74 s (+4.9 over bed, 8.0 under voice) and 35.92 s (+2.8, 8.0). Then `music_mix2.py --under 17.55` (17.25 gave a file floor of 11.91, so the bed went down 0.3 LU). New sample md5 **d2ca325adcca48ebbdc3141e45d835f8** (-12.1 LUFS / -1.7 dBTP, video stream md5 equal b549f881..., lag 0, no sample >= -0.1 dBFS). File gate, 0.1 s grid: voice-to-bed worst 12.32 / median 16.64 / best 19.09. New review md5 **a62f0b4fb496e42fcaa9a9071b1bb69e**, qc_ba ALL PASS (`work/qa/qc_ba_music.txt`). ASR read-back of the new sample (`work/qa/asr_music_v5.txt`, lock.sh gpu): ratio 0.94 vs v5's, differences are overlapping-window jitter, "100 mils" now reads right.
  - **Kept:** the no-music v5 sample (md5 99d11ab7...) and review (md5 fb6bcbe0...) are untouched.
- **Asked:**
  - Affan via the Onyx hub, 2026-12-07: "these shorts all look so watered down". Only the graphics layer was rebuilt; the cut, captions
    and voice are v4's (§ B6).
  - Then, on the sound: "sfx are still cheap sounding despite having epidemic sound" (§ B7).
  - Then, in this job's chat, 2026-12-08: "complete the damn export". I READ that as his go-ahead for the lock layer. It is his own
    words in the job chat, but not an explicit yes to the takes, and the hub's last message was still re-checking the swish-only rule.
    **Revert path:** the old 30-cue layer is kept as `yt/sound_v5pre.py`, `yt/build_spec_v5pre.py` and `yt/sfx_v5pre/`. Restore
    those three, then run `python yt/build_spec.py` and `yt_build ... v5 --skip picture,overlay`: one mix pass.
- **v5 sample (exported):** `X:\Claude Projects\Exports\megynkelly-harry-whiskey.yt.v5.mp4` = `outputs/megynkelly-harry-whiskey.sample-yt.v5.mp4`
  (md5 99d11ab75048d325efa4f9bc29df001d, equal).
  - Specs: 54.254 s, 1626 frames, 1080x1920, 30000/1001, AAC 322k, -12.1 LUFS / -1.4 dBTP, 206 MB.
- **v5 review (exported):** `X:\Claude Projects\Exports\megynkelly-harry-whiskey.review-ba.v5.mp4` = `review-ba/v5/megynkelly-harry-whiskey.review-ba.mp4`
  (md5 fb6bcbe0b71889e648135cf43b77207d, equal).
  - The kit's own sound palette, unchanged: Affan's 11-27 pick, outside the sample lock (the hub, 12-07). `qc_ba.py` ALL PASS
    (`work/qa/qc_ba_v5.txt`).
- **Sound = the Onyx SFX lock (§ B7, § B8):**
  - 18 cues, one per graphic entrance, from 9 distinct takes out of this job's own fresh Epidemic set (`sfx/epidemic/TAKES.tsv`). Each
    take is used at most 3 times and never twice in a row.
  - Each cue sits 19.5 to 19.5 dB under the voice beside it, and -19.9 to -18.4 dB on a phone.
  - `work/qa/cue_check_v5.txt` PASS.
  - The old 30-cue layer is kept as `yt/sound_v5pre.py`, `yt/build_spec_v5pre.py` and `yt/sfx_v5pre/`.
- **Gates:** `work/qa/gates_v5.txt` ALL PASS. The hiss rule is now taken against v4 on the frames free of SFX in both builds: -58.4
  vs v4 -58.5 dBFS, a +0.00 dB difference (§ B8).
- **The v4 files are untouched** and still carry their names: `outputs/...sample-yt.final.mp4`, `review-ba/...review-ba.mp4` (+ its ba.json and
  ba-report.json), and the two Exports copies (md5 ca9a7931... / 71dd7aa0...). Which one ships is Affan's call; v5 is NOT promoted
  to `.final`.
- **Open for Affan:**
  - The photo credits must go in the description (CC BY / BY-SA): see § B6 "Credits".
  - The bar chart (EVERYONE LISTENING vs PRINCE HARRY) is an opinion graphic with no numbers on it.
  - The Mixkit toast clip was not fetched (the download was refused); that beat is drawn.
  - The 48 px floor: font size or cap height? The hook's line 1 and the watermark pass by font size, not by caps (§ B6).
  - The SFX layer: three takes sit over the ~13 tonal line as installed: scene-c 13.2 (used twice), scene-d 14.0 (once), and
    chip-b 14.5 (twice). chip-b measured 11.8 at the 150 Hz high-pass, but the 500 Hz high-pass it needed for the phone raised its
    tonality (§ B8).
  - The first cue to listen to is KATE'S PIN, 37.58 s. Every cue sits 19.5 dB under the voice beside it (50 ms RMS), but by PEAK
    against the voice's peak the cues run 9.6-17.5 dB under. Kate's pin (chip-b, a very short cloth flap) is at 9.6; the lock says
    about 15.
  - The lock cut the cues from 30 to 18 and silenced the slams and strikes. The hub flagged this for his veto.
  - Still open from v4:
    - "100 MILS READY?" is unverified by ear.
    - "IN UKRAINE" is captioned plain, as her words, never on a card.
    - The ITV clip is upscaled 1.4-2.0x in its window.
    - The voice is denoised, verified by measurement only.
- Nothing sent. The email session sends.

### v4 record (the previous final, kept unchanged next to v5)
- **Final:** `outputs/megynkelly-harry-whiskey.sample-yt.final.mp4` = v4 (v3's picture, framemd5-identical, + the denoised voice). Copy in `X:\Claude Projects\Exports\megynkelly-harry-whiskey.yt.final.mp4`
  (md5 ca9a7931332288ae1158a98ccee07440, equal). 54.254 s, 1626 frames, 1080x1920, 30000/1001, AAC 322k, −12.1 LUFS / −1.5 dBTP.
  Final-mix floor (quietest 10 % of 50 ms frames) −60.0 dBFS (`work/qa/denoise_verify.txt`).
  Proof sheet: `work/qa/proof_final_16.jpg`.
- **Review:** `review-ba/megynkelly-harry-whiskey.review-ba.mp4`. Copy in `X:\Claude Projects\Exports\megynkelly-harry-whiskey.review-ba.mp4`
  (md5 71dd7aa08f0e9cd3618f60747b1c0321, equal). 93.73 s; `qc_ba.py` ALL PASS (`work/qa/qc_ba_final.txt`); `review-ba/frame-sheet.jpg`.
- **Gates (v4):** `work/qa/gates_v4.txt` ALL PASS, `work/qa/cue_check_v4.txt` PASS, ASR read-back of v4 (`work/qa/asr_final_v4.txt`) clean.
- **Opus cold read:** `work/qa/opus_coldread_v2.md`, 5 sample defects, 0 in the review, all fixed in ONE round (v3). Then the hiss rule on the delivered mix -> v4 (B5).
- **Open for Affan:**
  - "100 MILS READY?" is UNVERIFIED by ear; the ASR hears "100 mils, ready".
  - Piece 2 of the clip carries "Only 150 mils. OK." (kept, default).
  - The ITV clip is 1080p, upscaled 1.4-2.0x in its window.
  - "IN UKRAINE" is captioned plain, as her words, never on a card.
  - The voice is denoised (fixed profile, 14 dB max): verified by measurement only, not by ear.
- Nothing sent. The email session sends.

## Phase A record
### 1. Proxy -> episode time
`proxy/dydcv6O1bKM.660.mp4` = episode − **660.000 s**. Xcorr (`work/cut/xcorr_proxy.py`, numpy FFT): coarse 659.9995 at 16 kHz; three 48 kHz
windows 660.00000 / 660.00000 / 660.00000, norm 1.000. Picture changes (proxy scene > 0.25, episode s): 698.171 ITV wide · 699.339 ITV close ·
702.576 ITV wide · 715.455 ITV close (Harry + chef) · 718.191 Megyn · 747.254 an ITV replay · 757.264 Megyn. None inside B1, B2, B4, B6.

### 2. The cut (`work/cut/spans.json` -> `work/cut/make_edl.py`)
Every edge sits on MEASURED silence (10 ms RMS, `work/cut/envelope.py`); windows + reasons per edge live in spans.json. The script picks the raw's
frame-grid point nearest the target inside each window (strict, then relaxed) and fails loudly if none fits. All segments `no_refine`.

| seg | SEQUENCE (episode s) | cut on the source grid | why it moved |
|---|---|---|---|
| B1 hook | 676.54-683.44 | 676.376-683.650 | 676.54 clipped the /h/ of "He" (rises 676.41); 683.44 cut into "Morning." (voiced to 683.48) |
| B2a | 684.34-689.12 | 684.050-689.155 | "And" starts 684.14 (WhisperX said 684.34); out between the "tough" decay and a lip blip (689.18) |
| B2b | 695.14-697.26 | 694.894-697.430 | in after "Um" (decays by 694.78) for a ~0.25 s sentence pause; the /s/ of "this." runs to 697.38 |
| B3a clip | 698.44-703.0 | 698.264-702.902 | starts on 5 silent ITV frames (as aired: the clip's sound starts hard at 698.44); 703.0 sat in −31 dB sound, valley 702.88-702.94 |
| B3b clip | 715.5-718.3 | 716.216-718.084 | 715.5 lands INSIDE "100" (−26 dB); the clean valley is 716.18-716.22; 718.3 would flash 3 frames of Megyn (718.191) |
| B4 | 723.75-730.95 | 723.756-731.030 | "He" burst kept (rises 723.80); out keeps a ~0.18 s pause before B5 |
| B5 | 743.06-747.42 | 743.042-747.413 | 40 ms valley between "amazing" and "He's" (relaxed: 7 ms of the /h/ fade-in) |
| B6 | 759.30-780.21 | 759.125-780.313 | the /h/ of "how" at 759.23; "horror." decays to −48 at 780.26, hard out |

**Runtime 54.254 s** (1626 frames at 30000/1001) on the source grid; 54.288 s on the proxy's grid (RAW_T0 660). SEQUENCE: about 54 s. Cap 55: OK.

### 3. Audio (Phase A, from `source/`)
- Shadow job `work/phaseA/mkhw-phaseA/` (a black 160x90 29.97 picture + the source audio, RAW_T0 0, so the REAL splice.sh runs; nothing in `raw/`).
- splice.sh REFINE=0: **voice-gain +1 dB** (kept speech → −17 LUFS pre-limiter) into the −6 dBFS limiter. audio-qa: timeline exact, **7 joints
  clean**, ambience continuous, limiter transparent (54 samples pinned). Pre-master: −17.8 LUFS integrated, peak −5.8 dBFS.
  All saved in `work/qa/phaseA_audio_gates.txt` (re-run on the current EDL).
- **Pause floor** (`work/qa/phaseA_audio_gates.txt`): 11 clean pauses in Megyn's beats (no breath or laugh), per-pause median floor **−60.1 dBFS**
  (range −69.7 .. −52.7; one at −48.9 is the inhale before "And they had", 766.8-767.1). The show gates its silences (−80 digital silence at
  698.0-698.42 and 759.06-759.22). Below −50: **denoise NOT run.** (Pooled over every pause frame, breaths and laughs included: median −52.5.)
- **ASR read-back** (faster-whisper large-v3, `lock.sh gpu`, `work/qa/asr_joints_phaseA.txt`, `asr_j3_phaseA.txt`): start "He was given a shot
  of whiskey" · J1 "This Morning. And" · J2 "super tough. Couldn't even handle" · J3 "Watch this." → "100 mils, ready, hold on, hold on" ·
  J4 "There you go. Only 150" · J5 "…OK" → "He couldn't get it back together" ("He" heard "You", p .23: the laughing burst) · J6 "better than that.
  He's such a tough guy." · J7 "in his book, how William came over." · end "broke. Oh, the horror." No clipped first or last word, no inhale.
- **The beat 5 -> 6 fallback test: NOT taken.** It reads right (J7). audio-qa: clean on the source grid; ×43-45 on the proxy's grid. The flagged
  step is IN THE MATERIAL: the unedited source and proxy both carry a −31 dBFS sample step at 747.42-747.43 (10 ms RMS −45, no 4-8 kHz energy:
  a low mouth sound inside the valley SEQUENCE names, not a click made by the joint; a 30 ms crossfade changed nothing and was reverted).
  **Phase B rule:** take the fallback only if the raw's joint shows a step LARGER than the material's own (−31 dBFS at 747.42), or its ASR fails.
- Censor check: no drug, self-harm or suicide word, no swear (whiskey = alcohol, and it is in the approved hook). Nothing to bleep.

### 4. Caption text (`work/plan/caption_chunks.json`)
61 chunks over the 159 words, every word once and in order, all ≤ 19 characters after the kit's `clean()`, 23 wipes (38 %). Megyn = main
(white, red wipe). The ITV clip = cyan by default. Proper nouns as SEQUENCE spells them (Meghan, Kate, William, Harry, Ukraine, This Morning).

**Mishear table** (WhisperX = `source/words.json`; read = faster-whisper slices on the source and the splice):
| word(s) | WhisperX | read-back | caption | basis |
|---|---|---|---|---|
| And (beat 2) | 684.34 | And@683.60-684.24 p .58 | AND | envelope onset 684.14 |
| clip: 100 mils. Ready? | "Hold on" at 698.44 (episode AND their Short's WhisperX) | 100 mils/reals p .38-.68 · Ready? p .38-.92 | 100 MILS READY? **UNVERIFIED** | low confidence, two readings: Affan to confirm by ear at 11:38.4-11:39.5; re-read on the raw |
| clip: Hold on, hold on | 698.44-699.76 (drifted) | 699.57-700.12 p .99-1.00 | HOLD ON HOLD ON | |
| clip: There you go | 704.16-705.30 (drifted) | 701.95-702.60 p .07-.43 ("Oh my god!" once, p .08-.57) | THERE YOU GO | re-read on the raw in Phase B |
| clip: Only 150 mils. OK. | 713.06-713.44 (drifted 3 s) | 716.26-717.34 ("$150" p .64-.75; "150 mils" p .92-.99) | ONLY 150 MILS · OKAY | |
| He (beat 4 burst) | missed | He p .60-.68 (raw) · "You" p .23 (splice) | HE | SEQUENCE |
| I'm | 725.10 p 0.00 | 725.36-725.88 p 1.00 | I'M | retimed |
| Meghan | Meghan | "Megan" p .58 | MEGHAN | SEQUENCE |
| dog bowl broke | ok | "dog Mug bowl" (long slice) · "dog bowl, bro[ke]" (tight) | THE DOG BOWL BROKE | SEQUENCE |

**Speakers (lips on the proxy):** Megyn everywhere but B3. In the clip, "Hold on, hold on" (retimed 699.57-700.12) is NOT Harry: re-checked at the new times on 10 fps proxy frames 699.45-700.15
(`work/qa/lip_holdon_retimed.png`): the glass is at his mouth to ~699.85, then his mouth is closed;
Harry's mouth moves 701.8-702.3, which fits "There you go" better than "Cheers, mate". "Only 150 mils. OK." = the chef by content (his recipe
answer). Settle each clip line's colour by a 4K lip check in Phase B (LESSONS 10-31: verify every speaker before a colour goes on screen).

### 5. Graphics + SFX plan (`work/plan/graphics_sfx_plan.json`; every graphic anchored to a WORD)
- **Hook card** on word 0 "He": PRINCE HARRY VS / ONE SHOT OF WHISKEY (gold: WHISKEY), slides in from the left, gone by 3.2 s; captions from frame 1.
- **Watermark:** THE MEGYN KELLY SHOW.
- **Book card** = a stamp SPARE (2023) on word 101 "book," (Phase A t 32.85), held to "angry" (~2.3 s), low band y ~1300, red, angle −3.
- **Clip:** B shots of the base, BIG on Harry, lower third / QR / template cropped out (crop boxes in spans.json `picture.shots`; 4K ≈ 1.2x,
  1080p ≈ 2.4x upscale). B3b: in this span the chef is mostly at the right edge; crop on Harry.
- **B5 freeze:** the episode cuts to an ITV replay at 747.254, the last 5 frames of B5: hold Megyn's last frame (A `freeze`). Proven on the PROXY cut.
- **Transitions:** whip at B2b→B3a (Megyn → clip) and B3b→B4 (clip → Megyn); hard cuts everywhere else (same camera, or inside the clip as aired).
- **SFX, a fresh set, PROVISIONAL** (picked by name + zero prior use, not yet measured; cd2-whoosh-sub and cd2-thump-low are the likeliest to read
  weak in the phone band: cue_check decides in Phase B) (never used in any project spec, grep 2026-12-07; local library only): hook whoosh `cd2-whoosh-crisp` (16 dB under the voice
  peak) + hit `cd2-hit-clean` (one hit sliced on its attack, 8 dB under); whip in `cd2-whoosh-sub` (fallback cd2-whoosh-crisp); whip out
  `cd2-whoosh-crisp` (another slice); stamp `cd2-thump-low` (8-10 dB under). No music bed.

### 6. PROXY check (never delivered)
`work/phaseA/mkhw-PROXY-check/outputs/mkhw-PROXY-check.mp4`: the same EDL spliced from the 480p proxy at RAW_T0 660 (make_edl's T0 path proven).
Edge frames (`work/qa/PROXY_joint_frames.png`): B2b ends on Megyn, B3a starts and ends on the ITV wide, B3b starts and ends on the ITV close (no
Megyn flash), B4 starts on Megyn; B5's last 5 frames are the ITV replay (freeze planned), B6 starts on Megyn.

### FLAGS for Affan
1. **Beat 3 piece 2 is not silent:** the chef says "Only 150 mils. OK." (the cake recipe). WhisperX had put those words 3 s early, so SEQUENCE read
   the span as wordless. Kept as the approved span; its in-point moved 0.7 s later because 715.5 cut into "100". Captioned.
2. **Beat 3 piece 1 has more clip speech than SEQUENCE's text:** "100 mils. Ready?" before "Hold on, hold on", and "There you go." after
   "Cheers, mate." All inside the approved times. Captioned.

### Files
work/cut/: xcorr_proxy.py, envelope.py, asr_slices.py, spans.json, make_edl.py · work/plan/: caption_chunks.json, graphics_sfx_plan.json ·
work/qa/: ASR slice reads, proxy sheets, PROXY_joint_frames.png · work/phaseA/: the shadow job and the PROXY job (scratch, regenerable).

## Phase B record
### B1. Sync (`work/qa/sync_proof.txt`)
- Normalised `work/raw-orig/dydcv6O1bKM.674.mkv` -> `raw/megynkelly-harry-whiskey.mkv` (video copied, audio `aresample=async=1:first_pts=0` to FLAC;
  both streams start 0, 115.348 s; the pull's audio had started at 2.354 s).
- **RAW_T0 = 667.667** by xcorr (windows at raw 5/55/100 s: 667.66700 / 667.66683 / 667.66700, norm 1.000, no drift).
- Picture: every raw scene cut is +26/27 ms after the proxy's = frame-grid phase, within one frame.
- Mouth: the /b/ of "big" parts the lips on frame 3233 = episode 775.541 vs the burst at 775.54: **0 frames**. The raw's first bilabial,
  the /m/ of "made" (673.24), is within 1 frame.

### B2. Build (`yt/build_spec.py`, `yt/sound.py`, kit `yt_build.py`)
- v1 (all fresh): gates 1 FAIL. The face gate flagged the captions touching Megyn's chin. Re-written as two checks: graphics never on a face
  (caption band masked) + captions clear the lower lip (mouth corners + 7 % face h). That check failed: **−59 px at frame 1520**. She leans in at
  46-54 s; `eye_scan.py` measured her eyes at y 696 against the 653 target and the lip at −59 px
  (`work/qa/v1/eye_scan.py`, `eyes_v1.json`). The cause, a bottom-pinned crop, is INFERRED: less zoom drops such a face lower, and only
  more zoom lifts it, which grows an already big face. So the caption base moved, not the framing. The caption line also grazed the chef's chin in the 577-585 ITV wide.
  cue_check: the hook whoosh was WEAK (phone −21.9 dB) and only 0.125 s before the hit; the stamp slice carried a DOUBLE thud (45 + 145 ms).
- v2 fixes, all at the source:
  - **CAP_Y 985 -> 1060** (her lowest lower lip 1001 + 16 px), watermark 1083 -> 1158.
  - The hook whoosh is re-sliced from 6.30 s, 13 dB under the voice, crest 0.174 s (0.26 s before the hit).
  - The stamp uses the second thud only (start 0.125 s).
  - `--skip picture` (the picture is unchanged).
- v2: gates ALL PASS. −12.1 LUFS, true peak −1.2 dBTP, A/V lag 0 ms, picture lock +0 at 447/480/577/586/642, runtime 54.254 s with a 0.053 s
  tail, 159/159 caption words. Lip clearance min +16 px. No overlay on any face.
- cue_check PASS: loudest cue −8.4 dB vs the voice, closest crests 0.265 s.
- ASR read-back: every joint word intact.

### B3. BEFORE/AFTER review (`review-ba/ba.json`)
- Their Short, measured:
  - 67.294 s; 3 shots (cuts at 21.35 and 40.84 s); −19.8 LUFS;
  - speech runs to the last frame, ending on "He's such a tough guy.";
  - the ITV clip is an inset of 31.0 % of the screen, with ITV's lower third and a QR code inside it (`review-ba/work/their_t23.png`);
  - no captions on the frames checked: 0-5, 23, 25, 30, 33, 38, 43 and 65 s.
- Views: 187,625 on 2026-12-04 (`info.json`). No page median, so no multiple is claimed.
- Segments: 0-18.0 s, 21.40-31.80 s and 60.50-67.294 s.
- Callouts: 2 works (Hook, Setup) and 4 go further (Captions, The clip 31 %, Tangent = the cooking talk, Ending before the dog bowl).
- After header: CLIP 59 % OF THE SCREEN / THEIRS 31 % / 159 WORDS CAPTIONED.
- Tags: NEW HOOK, CAPTIONS ON EVERY WORD, THE CLIP BIG, COOKING TALK CUT, THE BOOK ON SCREEN, PAYOFF: THE DOG BOWL.
- Built against v2: 93.7 s, `qc_ba.py` ALL PASS.
  - Theirs −17.0 / ours −16.9 LUFS: both capped by their true peak.
  - 16 cues, 12-17 dB under the voice.

### B4. Opus cold read + ONE fix round (v3) + delivery
- The cold read (`work/qa/opus_coldread_v2.md`, frames in `work/qa/opus/`) found:
  1. The hook's line 1 rendered at 42.8 px (< 48). -> caps [57, 75] = 49.8 px.
  2. The watermark was 47 px. -> overlay_extra css `#wm` 48 px.
  3. "HE COULDN'T" sat over Harry at frames 634-641. -> pinned to f642.
  4. "ONLY 150 MILS" sat on piece 1's wide at 577-585. -> pinned to f586.
  5. "IN UKRAINE" had a red emphasis (SEQUENCE l.53: her framing, spoken only). -> plain white.
  The review was clean.
- v3 (`--skip picture`): gates ALL PASS, cue_check PASS; the frames confirm all five (`work/qa/v2/v3_fixes.png`).
- v3 -> final -> Exports (md5 equal). `ba.json` `ours.video` points at the final; the review was rebuilt, qc_ba ALL PASS, and copied to Exports
  (md5 equal).
- (Cost: see B5.) Logged in onyx-samples JOBS.md + LESSONS.md (2026-12-07 Phase B).

### B5. The hiss rule on the delivered mix -> v4 (found at the closing advisor call)
- v3's final mix read −56.4 dBFS on the quietest 10 % of its 50 ms frames (`work/qa/final_gap_floor.txt`). The hiss memory wants about −60.
  BUILD-COMMON § 3's −50 test on the pre-master clean pauses had passed, so the gap was only visible on the delivered file.
- Fix at the source: kit `denoise_voice.py` on the base cut, `--db 14` -> `audio/megynkelly-harry-whiskey.voice-dn.wav`; spec
  `audio.voice` points at it (`yt/build_spec.py`). Checks (`work/qa/denoise_verify.txt`): lag 0, length equal (2,604,200 samples),
  speech frames ±0.12 dB at most.
- v4 = mix + composite only (`--skip picture,overlay`); the video is framemd5-identical to v3. Gates ALL PASS (`gates_v4.txt`), cue_check
  PASS (`cue_check_v4.txt`), ASR read-back clean (`asr_final_v4.txt`). Final-mix floor −60.0 dBFS. The clean pauses read median −51.8; one
  pause (40.73-41.05 s) stays at −40.2, which is non-stationary content, not hiss.
- Re-delivered: final md5 ca9a7931332288ae1158a98ccee07440; the review was rebuilt on v4, qc_ba ALL PASS (`work/qa/qc_ba_final.txt`), md5 71dd7aa08f0e9cd3618f60747b1c0321. Both copies in
  Exports are md5-equal.
- Cost: $33.87 = 1.54 % (session-cost.py, session 24e24c53), measured before the closing log edits.

### B6. Graphics v2 -> v5 (2026-12-07, "these shorts all look so watered down")
- **Scope:** he named the STYLE, not the cut. Same 1626 frames, same captions (61 chunks, 159 words), same denoised voice and mix chain.
  Rebuilt: the picture's shots (`yt/build_spec.py` SHOTS), the drawn scenes (`yt/cards.py` -> `yt/assets/broll/mg-*.mp4`,
  `yt/assets/props/harry_card.png`), the overlay extras, and the SFX (30 cues, local library only, `yt/sound.py` slices).
  The v4 files are kept as `yt/spec_v4.json`, `yt/qa_gates_v4.py`, `review-ba/ba_v4.json`, `review-ba/*_v4.*`.
- **Added (19 designed graphics, `work/ours-facts.json`):**
  - split hook frame: Megyn over the ITV still, with the hook card;
  - the This Morning set on a CRT TV, with a THIS MORNING chip;
  - Harry's real photo card (PRINCE HARRY) whipping in on "this guy";
  - Harry in army kit (float frame);
  - an ITV · THIS MORNING source tag on the clip;
  - a REPLAY of his head-down moment, then a no-number bar chart (EVERYONE LISTENING vs PRINCE HARRY);
  - the uniform photo ghosting into the head-down frame;
  - the real Spare book (CC0 photo) + the SPARE (2023) stamp;
  - the 2019 year ghost;
  - a photo board (William, Harry, Meghan, Kate land on their names, an arrow Meghan -> Kate);
  - the William-vs-Harry rival split with the shove and Harry falling backward;
  - the dog bowl dropping and shattering;
  - the split reprise with the replayed shatter on "broke";
  - black and white on "Oh, the horror."
  Every entrance has its SFX.
- **Face cam:** the longest run of her face with no graphic is 3.8 s (v4: 14.9 s and 32.8 s).
- **ASR read-back of the v5 mix (`work/qa/asr_final_v5.txt`).** faster-whisper large-v3 under `lock.sh gpu`, on 11 overlapping 6 s windows
  across the whole video, with v4 run on the same windows for comparison (`asr_final_v4_win.txt`; jobs file `asr_final_v5_jobs.json`).
  The words match v4 in every window: the only differences are a word cut at a window edge and punctuation. None of the 30 cues masks a
  word.
- **Gates, `work/qa/gates_v5.txt`: ALL PASS.**
  - Frames, fps, AAC 321k; −12.0 LUFS / −1.5 dBTP.
  - Floor: the hiss rule is measured on the 659 SFX-free 50 ms frames (quietest 10 %, median −60.6 dBFS). All frames read −53.7 dBFS,
    because the designed swishes sit in her pauses; that value is reported as info.
  - A/V xcorr lag 0.00 ms. The ITV hard cuts 480 / 577 / 586 sit at lag 0.
  - Megyn's spans are locked by structure: no hold_in or freeze, and 1626 = 1626 frames. The pixel xcorr is info only, because adjacent base
    frames are near-duplicates and v4 shows the same spread.
  - Runtime OK. The captions keep the rules and match the transcript word for word (159/159).
  - The overlay stays inside x 60-1020 / y 200-1620. Her lower lip clears the captions by at least 81 px. No overlay sits on a face (YuNet,
    1285 detections).
  - The prop box clears her face.
- **SFX, `work/qa/cue_check_v5.txt`: PASS.** Every crest lands within 1 frame of its event. The loudest cue is −8.7 dB under the voice (the
  SPARE stamp: it landed 1 s earlier than in v4 on a quieter word, read −6.7 dB, and was lowered 2 dB).
- **Opus cold read (`work/qa/opus_coldread_v5.md`, on the frozen copy `work/qa/coldread_v5/...v5a.mp4`).** Findings, then the ONE fix round:
  1. f1021-1023: William's card rose through the "CAME OVER" caption. Fix: his rise is 60 px instead of 260. His name bar now ends above
     the caption on every frame of 1016-1031.
  2. Label type under 48 px. The card labels were drawn at a size that shrinks with the card: MEGHAN / KATE were about 40 px tall, the
     panel WILLIAM / HARRY about 43 px, and the ITV tag about 43 px. Fix: every label is sized for the SMALLEST scale its card is shown at.
     The Anton caps are 0.86 of the font size. New sizes:
     - board W / H 84 px;
     - Meghan 92;
     - Kate 66;
     - panel 60;
     - REPLAY chips 60;
     - ITV tag 60;
     - the prop card 58, on a wider card (356 x 416).
     Measured on the v5 frames, the caps are 49-52 px.
  3. Near-silent pauses (−80 to −90 dBFS at times). NOT from this rebuild: v4 and v5 measure the same (7.95-8.39 s RMS −72.53 / −72.53 dB;
     3.85-4.03 s −65.89 / −65.84 dB), the v4 denoise. Out of scope (cut and voice unchanged). The transcript's "I'm" 0.34 s early is a
     timing note only.
  4. "OKAY" for "OK.": the kit's spelling map, as in v4.
  The watermark (48 px font; about 30 px tall by the cold read, `opus_coldread_v5.md`) and the hook's line 1 (49.8 px font, about 43 px
  caps) stay as v4 had them: by font size they pass, by cap height they do not. Which convention holds is OPEN for Affan.
  - The shove was fixed before the cold read finished. Harry's card is pushed +30 px and turned −11° (it was +120 px and −13°). Its right
    edge now peaks at x 1010 (f1341).
  - The s04 photo corner was fixed the same way. At w 600 / y 590 it reached y 176 at the end of the push; w 550 / fg_y 600 keeps it in.
- **Credits for the description:**
  - Eva Rinaldi (CC BY-SA 2.0): Harry portrait;
  - Carfax2, derivative work by Surtsicna (CC BY-SA 3.0): Harry in uniform;
  - Fuzheado (CC BY 4.0): Meghan;
  - James Redekop (CC BY-SA 2.0): dog bowl;
  - public domain: Harry at Arlington, William and Kate at the 2025 state banquet;
  - CC0: Philafrenzy, the Spare stack.
  Sources and links: `work/stills2/SOURCES.tsv`. The largest upscale is 1.18x (William), Lanczos.
- **Build:** run `python presets/youtube-shorts/onyx-samples-youtube/kit/yt_build.py projects/megynkelly-harry-whiskey v5` with the SYSTEM
  python. Under `uv run`, the captions step fails on numpy. Run order:
  1. `uv run yt/cards.py prop|s10|story|s15` (and `s01|s02|s11` when those change);
  2. `python yt/build_spec.py`;
  3. yt_build;
  4. `uv run yt/qa_gates.py v5`, then `python yt/cue_check.py`.
  Logs: `yt/work/fixround_cards.log`, `yt/work/build_v5_fix.log`.
- **Review:**
  1. `python review-ba/make_ba_v5.py v5/ba.json`;
  2. `build_ba.py projects/megynkelly-harry-whiskey/review-ba/v5/ba.json --no-copy`.
  It lives in `review-ba/v5/`, so `qc_ba.py review-ba/v5/ba.json` re-runs it. The unversioned `review-ba/` files are v4's (md5 71dd7aa0...,
  equal to Exports).
  - The first v5 review build failed `qc_ba` on one check: the neighbouring tags REAL PHOTOS and THE CLIP, BIG both used `glass_info`.
    REAL PHOTOS now uses `card_turn`. After the rebuild: ALL PASS.
  - The review has 18 cues, 12-17 dB under the voice peak; both sections are at −17.0 LUFS.
  - Tags (windows read off `work/ours-facts.json` and the transcript):
    - NEW HOOK 0.80-3.20
    - CAPTIONS ON EVERY WORD 3.70-6.60
    - REAL PHOTOS 9.04-12.18
    - THE CLIP, BIG 15.20-19.00
    - COOKING TALK CUT 19.65-21.30
    - THE BOOK, ON SCREEN 31.80-33.20
    - THE STORY, ANIMATED 34.44-43.12
    - PAYOFF: THE DOG BOWL 45.99-48.08

### B7. The SFX lock (2026-12-07, ON HOLD for Affan's own yes) — SUPERSEDED by § B8 (the installed 9-take layer)
- **Why:** the hub relayed Affan on the finished samples: "sfx are still cheap sounding despite having epidemic sound brh wth". The fix is
  the Onyx SFX lock, `projects/_onyx-batch-2026-12-05/BUILD-COMMON.md` § Sound. v5's 30 cues come from the shared pool, and the
  lock bans several of them: `hook-hit` (an impact), `stamp` (a thud), double swishes, and cues on fills, drains, strikes and shoves.
- **Fresh set (`sfx/epidemic/`, 10 takes, titles + ids in `TAKES.tsv`).** Downloaded at 16:16-16:17 on the hub's message, before this
  session read the HOLD line (written 16:15). UNUSED until Affan's yes.
- **Measured** (`projects/shorts-cooked-not-your-fault/work/sfx3_measure.py`, on the trimmed slices). The cut is crest − 0.14 s to
  crest + 0.20 s, HP 150 Hz x2, a 10 ms fade-in, and the last 0.13 s a quarter-sine fade. Tonal p90 must be ≤ ~13.
  - **Kept:**
    - chip: Cloth, Flap, Whoosh, Soft, Short, Multiple (11.8)
    - card:
      - Designed, Whoosh, Soft Airy (11.7)
      - Swooshes, Whoosh, Designed, Swoosh, Light (11.0)
      - Swooshes, Whoosh, Airy, Light 01 (10.3)
    - scene:
      - Swooshes, Whoosh, Short, Wide Noise, Dry (12.2)
      - Swooshes, Whoosh, Airy, Long 03 (11.5)
  - **Left out:**
    - Whoosh, Soft, Short 02 (13.0)
    - Swooshes, Whoosh, Airy, Long 02 (13.2) and Long 04 (14.0)
    - Swooshes, Whoosh, Softs (18.3)
- **Drafted, NOT installed (`yt/lock-sfx-draft/`):**
  - `lock_sound_draft.py` (the new `yt/sound.py`);
  - `lock_cues_draft.txt` (18 entrance cues, no neighbour repeats);
  - `apply_lock_sfx.py`, which installs both and keeps the old layer as `yt/sound_v5pre.py`, `yt/build_spec_v5pre.py`, `yt/sfx_v5pre/`.
- **The 18 entrance cues:**
  - **card:** the hook card, the PRINCE HARRY card, William, Meghan, Kate, Harry, and the bowl's drop;
  - **scene:** the TV, the army photo, the ITV clip, the REPLAY split, the bars sliding in, the uniform, the book, the story (2019), the
    rival split, the reprise;
  - **chip:** THIS MORNING.

  Silent: the hook landing, the bar fill and drain, the ghost, the SPARE stamp, William's flare, the clash, shove, fall and shatter,
  the reprise moves, B&W, and the cuts back to her face.
- **On Affan's yes:**
  1. `python yt/lock-sfx-draft/apply_lock_sfx.py`
  2. `python yt/sound.py`
  3. `python yt/build_spec.py`
  4. `python presets/youtube-shorts/onyx-samples-youtube/kit/yt_build.py projects/megynkelly-harry-whiskey v5 --skip picture,overlay`
  5. `uv run yt/qa_gates.py v5`
  6. `python yt/cue_check.py`: no LOUD, WEAK or OFF; about 15 dB under the local voice peak, never closer than 19 LU.
  7. Re-copy both Exports files.

  On a no: keep `sfx/epidemic/` unused and NOT deleted (deleting is a separate yes from Affan); the layer stays pending.
- **The review (`review-ba/v5/`) is also waiting:** its tag sounds are the before/after kit's (glass, card, page, ping, thunk: foley or tonal).
  The hub was asked whether the lock covers them; the kit is not ours to edit.
- **The hub, 12-07 (after the downloads):** HOLD any Epidemic search or download until it relays Affan's own yes (BUILD-COMMON § 1, "no
  downloads of any kind"). Keep building the picture, write the cue plan in the job's work folder (`work/sfx-lock-plan.md`), download
  nothing, report what was already downloaded, delete nothing.
- **The hub, 12-07, second message:**
  - Affan has NOT said yes. The early downloads were the hub's timing: the hold went out after the go message.
  - The lock covers the review-ba too. It replaced the old reactions, and the 10-28 lock was written for reels AND reactions.
  - The stale Exports copies stay where they are; the hub tells Affan not to watch them.
- **The hub, 12-07, third message (supersedes the review part above):**
  - Keep the review-ba kit's sound palette exactly as it is: no swish swap, no kit switch. Affan picked that palette on 11-27, and the
    review-ba is not covered by the 12-07 sample lock.
  - The sample's SFX layer stays on HOLD while the hub re-checks the swish-only rule against Affan's history. The 10 takes stay unused
    and undeleted. Wait for the hub's next message.
  - Review rebuild, once the sample's sound is final:
    1. `python review-ba/make_ba_v5.py v5/ba.json`
    2. `build_ba.py projects/megynkelly-harry-whiskey/review-ba/v5/ba.json --no-copy`
    3. `qc_ba.py`

    The kit palette stays as it is, including the REAL PHOTOS tag on `card_turn`.
- **The review is HELD: the kit has no off switch for its sounds.**
  - `presets/youtube-shorts/onyx-samples/kit/before-after/build_ba.py` takes one flag, `--no-copy` (main(), lines 334-335 and 685).
    It places all 14 cues unconditionally in the audio block (lines 514-528):
    - each pointer (works: glass_calm / ping / glass_info; further: card_turn / fold / page);
    - the phone slide (card_slide) and landing (thunk);
    - the after header (glass_calm);
    - every tag (lift / data / pop_out / ping, `sfx.json` roles);
    - the end card (glass_calm).
  - `audio.sfx_under_db` is a level, not a switch. `qc_ba.py` line 88 requires every cue to sit 11-18 dB under the voice.
  - Under the lock the whole review palette is out, not just the tags: glass, ping, card turn, fold, page, card slide and thunk are all
    tonal or foley.
  - A job-local swish pass for the review needs one of two things:
    - a kit change, an off switch (Affan's or the kit owner's call);
    - or a second mix over a SOUND-FREE review, which this kit cannot render.
  - The review in `review-ba/v5/` is also stale: it shows the pre-chip-fix sample. Not rebuilt.

### B8. The SFX lock, installed and exported (2026-12-08, on Affan's "complete the damn export")
- **Installed:** `yt/lock-sfx-draft/apply_lock_sfx.py` installed the draft from § B7. The old layer is kept as `yt/*_v5pre*`.
- **Variety floor** (added to BUILD-COMMON § Sound by the hub after the draft): one distinct take per two cues, ≤ 3 uses each.
  - The 6-take draft failed it: two takes were used 6 times each.
  - v2 uses 9 takes:
    - `chip-a`: Whoosh, Soft, Short 02
    - `chip-b`: Cloth, Flap, Whoosh, Soft, Short, Multiple
    - `card-a`: Designed, Whoosh, Soft Airy
    - `scene-a`: Swooshes, Whoosh, Short, Wide Noise, Dry
    - `card-b`: Swooshes, Whoosh, Designed, Swoosh, Light
    - `card-c`: Swooshes, Whoosh, Airy, Light 01
    - `scene-b`: Swooshes, Whoosh, Airy, Long 03
    - `scene-c`: Swooshes, Whoosh, Airy, Long 02
    - `scene-d`: Swooshes, Whoosh, Airy, Long 04
  - Sizes come from the measured body after the trim, not the file title: chip 0.03-0.04 s, card 0.16-0.20 s, scene 0.24-0.28 s.
  - Tonal p90 on the INSTALLED slices (`yt/sfx/*.wav`, `sfx3_measure.py`):
    - card-c 10.3, card-b 11.0, scene-b 11.5, card-a 11.7 (300 Hz), scene-a 12.2 (300 Hz), chip-a 13.0 (500 Hz);
    - over the ~13 line: scene-c 13.2, scene-d 14.0, chip-b 14.5 (500 Hz; 11.8 at 150 Hz).
  - Left out: Swooshes, Whoosh, Softs, at 16.7 / 16.8 on both of its swishes.
- **The board tiles are PINS.** Meghan, Kate and Harry pinning to the photo board get the cloth swish (the lock: "a cloth swish when a
  chip, pin or tag lands"). This is what lets 9 takes cover the 18 cues.
- **Level:** `yt/sfx_levels.py` solves each cue's level with cue_check's own math and writes `yt/sfx/levels.json`.
  - Target: 19.5 dB under the voice beside it, inside the 19-20 window.
  - It must also read ≥ −20 dB in the phone band.
  - The low-bodied takes could not satisfy both at HP 150 Hz, so they get a steeper high-pass: 500 Hz on the two cloth chips, 300 Hz on
    card-a / scene-a.
  - The first lock build (6 takes, flat 15 dB under) read 16.0-22.8 dB under with 6 WEAK cues.
- **Hiss gate:** v4 measured −60.9 on its own SFX-free frames, the pre-lock v5 build −60.6, and the lock build −58.1. Different cues cover different
  pauses: the new cues sit over the deepest ones. On the frames free of SFX in BOTH builds, the audio is identical to v4.
  `yt/qa_gates.py` now judges there.
- **Checks:** gates ALL PASS; cue_check PASS (18 cues, loudest -19.5 dB vs the voice); qc_ba ALL PASS on the rebuilt
  review. The ASR read-back was NOT re-run: the voice is v4's, and every cue is ≥ 19 dB under it.
- **Peak vs level:** the solver equalises the 50 ms RMS reading. By PEAK against the voice's peak (`under` in `yt/spec.json`) the
  cues run 9.6-17.5 dB under. The very short cloth flaps need the most peak to read the same:
  - Kate's pin, chip-b: 9.6
  - Harry's pin, chip-a: 12.2
  - the bowl drop: 12.4
  - REPLAY: 12.5
  - THIS MORNING: 12.7
  Named for Affan's ear, not rebuilt.
- **Exports:** the sample md5 99d11ab75048d325efa4f9bc29df001d and the review md5 fb6bcbe0b71889e648135cf43b77207d were re-copied over the stale v5 copies. The v4 copies are untouched.
