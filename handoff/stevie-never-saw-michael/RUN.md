# RUN: stevie-never-saw-michael ("Stevie Wonder Never Saw Michael"), Abundance Wisdom Short, STOP 1 raw cut

## ▶ STATUS: resume here
- **9 Dec 2026 (AW hub): ON HOLD under SOP rule 1, on the hub's reading** (`presets/youtube-shorts/abundance-wisdom/SOP.md`). Every spoken second (A1 29.950 s) is Stevie at the 2009 memorial: 68 % of the 43.95 s cut, under the 80 % line, but only one person speaks, and the hub reads "2 to 3 distinct spoken perspectives" as 2+ people. Build nothing more until Affan rules; his "build Stevie" lifts the hold.
- **2 Dec 2026 06:31 PKT: BEAT 5 MEDIA PULLED, NOT PLACED** (`youtube.BLOCKED` was cleared on 1 Dec by Onyx session R (local_8632416b) on Affan's yes, "Yes, clear and build": `.locks/youtube.BLOCKED.cleared-2026-12-01`; the placement waits for his go / STOP 2). ONE `pace.sh youtube yt-dlp` section, no cookies, no captions, no bot page: `sources/JyPCD13-LPo/JyPCD13-LPo_1m20-2m10.mp4` (RH 1:20-2:10, 50.03 s, AV1 1440x1080 at 29.97 fps, 16:9 picture inside black bars at y ~135-945, Opus 48k stereo). Mezzanine `seq_src/rh_jypcd13lpo_s80.000.mov` (H.264 crf 12 + PCM 48k, 60 fps CFR, clip second 0 = RH 1:20, 50.0 s + 0.5 s pad): full decode OK (video + audio, no errors), first frame vs the source PSNR 56.9 dB, later frames 29-34 dB (29.97 -> 60 fps frame duplication), loudness -10.6 LUFS (loud: needs about -6.4 dB for -17).
  - **What the pull actually shows (clip s -> RH time):** Stevie close-up singing 0-3 s and 6-13 s (RH 1:26-1:33); a trumpeter 3-6 s; wide two-shot with John Legend 14-23 s (RH 1:34-1:43), **one hand to his face at 19 s (RH 1:39)**; close-ups 24-27 s (RH 1:44-1:47); **head down and turned away 28-29 s (RH 1:48-1:49)**; wide again 30 s; **both hands on his face 33-34 s (RH 1:53-1:54)**; head back, singing again from 35 s (RH 1:55) and clearly recovered by 44-49 s (RH 2:04-2:09). So the comments' "hands to face 1:46-1:50" is only half right and the brief's 1:26-1:52 window would stop BEFORE the both-hands-on-face moment and the recovery: at STOP 2 consider about 1:36-2:00 (clip 16-40 s). The crowd clapping him through is not checked (audio not played).
  - Placement is left for STOP 2 / his go: crop the 16:9 picture out of the black bars first; clip second s = RH 1:20 + s.
- **30 Nov 2026 16:53 PKT: STOP 1 PLACED in Affan's open ABW11, NOT saved, NOT exported. Readback = PASS** (`premiere/READBACK.md`). New sequence **"Stevie Never Saw Michael - raw cut"** (clone of his "Sequence 02", 1080x1920, 60 fps, bin "Stevie Never Saw Michael", 4 mezzanines imported), **43.95 s** = 29.95 s of picture + the 2.0 s beat 4 card slot + the 12.0 s beat 5 Rock Hall gap. One Premiere window (create + import + place + readback + restore) = **11 s**, lock taken and released, dialog-watch started and stopped by pid; his active sequence ("Sequence 30") and playhead ticks identical before/after (5046451200000), his "Sequence 02" still 26 clips, sequences 81 -> 82.
- Timeline: **B2 0.00-9.90** (Stevie tight, "as much as we may feel... far more") | **B3 9.90-22.70** (sung: 9.90-17.80 "I never dreamed you'd leave in summer", 17.80-22.70 "Michael, why didn't you stay?") | **B4 card slot 22.70-24.70, EMPTY** (marker "CARD: MONTHS LATER · HE SANG MICHAEL'S SONG") | **B5 gap 24.70-36.70, EMPTY** (marker "RH 1:26-1:52, PULL WHEN UNBLOCKED") | **B6 36.70-43.95** ("Michael, I love you ... at peace with that"). Markers B2, B3, B4, B5, B6 + END at 43.95.
- **Beat 1 NOT found clean** (not in any of 4 small.en reads): the cut opens on beat 2. See "Heard".
- **Beat 5 is still an EMPTY marked gap.** The hub was asked once (30 Nov) and answered NO afterwards: the flag stays set and `JyPCD13-LPo` must not be pulled; its spaced probe was refused by the permission check on 24 and 28 Nov, so Affan is to run the probe himself, and if it prints a title the hub renames the flag and sends one line. Until then nothing is downloaded and `youtube.BLOCKED` is untouched. When cleared: pull ONE section 1:20-2:10 of `JyPCD13-LPo` (command in BUILD-BRIEF.md), then a second window places it in the gap (the real clip is ~26 s, the gap is 12 s, so the sequence ripples).
- **Affan must: Ctrl+S in ABW11** (nothing of mine was saved; his project path is nested inside Auto-Save folders, so make sure he saves a real copy).
- Not done / not verified: nothing played (silent QA only); no frame was grabbed from Premiere itself (proof frames are ffmpeg renders of the mezzanines with the exact planned crop); the sung beat is a jump inside the song, not matched to a bar line.
- NEXT (STOP 2 after his OK): captions, hook text (beat 1 is out, so the hook comes from beat 2 or a card), the card, grade, zoom, transitions (the broadcast's own dissolves play in B3a / B3b / B6 as they are), SFX, CTA, the beat 5 clip; trim to 34-38 s.

- **STOP 2 caution:** the static y 0-800 crop is the only thing keeping the audience out of B6's first second and out of the M2 / M6 handles (a full-frame face scan at MEM 3978.0 finds faces at y 875-1090, i.e. the crowd/front rows under the stage). Any zoom-out or reframe at STOP 2 can expose them: re-check for Michael's children (front rows) first.
- Marker comments were corrected once after the first window (second short by-name window, 16:56, playhead ticks identical, readback in `premiere/fix_marks.out`); the sequence itself was not touched.

## Decided without Affan
- **Beat 1 left out** (not found clean); opened on beat 2. If he hears it by ear in 3936.5-3952.4 it can be added by a new mezzanine.
- **Edges re-measured, NOT the brief's ASR segment times:**
  - Beat 2 = MEM 3961.45-3971.35, starting at "As much". The brief's 3952.3 was a segment start: it would add "...I do know that God is good, and I do know that", and the picture is the arena wide until ~3961.4. The new start sits in the 3961.44-3961.47 gap between "that" and "as"; the mezzanine keeps a 1.95 s head back to 3959.50, so "And I do know that" is recoverable by trim.
  - Beat 3 = 4059.40-4067.30 + 4145.40-4150.30 (started 0.4 s before the ASR's word starts, because the band masks the voice there).
  - Beat 6 = 3977.45-3984.70 ("Michael," onset 3977.70 by the envelope, 0.25 s pre-roll).
- **Picture = the broadcast's own contiguous picture** (no decoupled pictures: his lips must match the words). So where the broadcast is WIDE over the words, the wide plays:
  - beat 3 first piece, first ~1.5 s (near-black arena, Stevie tiny at the piano, then the dissolve to the close-up);
  - beat 3 second piece, from 2.5 s on (the big screen with Michael on it, Stevie small at the bottom);
  - beat 6, first ~1.0 s (stage wide dissolving to the close-up).
  ONE static framing per piece, so the broadcast's dissolves play without a framing pop.
- **Framing:** every row shows source y 0-800 only (the CBS bar's top glow is ~y 810-820; its LIVE tab at ~776 only sits at x > 1380), scaled 240 % to fill 1920, x centred on Stevie's face (cx 900 / 810 / 830 / 800). Verified: no bar, no CBS logo, no LIVE bug, no child in any first/last frame or in the every-0.5 s strips (`proof/contact.jpg`, `proof/strips.jpg`).
- **Review gains** (Volume > Level, per beat, to -17.0 LUFS; beat 3 measured on its own, both pieces): beat 2 -2.6 dB, beat 3 -3.5 dB, beat 6 -3.7 dB; sample peaks after gain -4.1 / -6.1 / -4.4 dBFS (`proof/LOUDNESS.md`). Source loudness -14.4 / -13.5 / -13.3 LUFS.
- **Runtime 43.95 s vs the text's 34-38 s:** beat 5 is a 12 s placeholder, beat 2 keeps its two natural pauses (0.9 s and 1.5 s before "God must have needed him far more"), beat 6 keeps "so I'm at... peace, peace with that", and with beat 1 out the cold open is gone. Trim at STOP 2 (candidates: the first 1.5 s of dark wide in B3a, the 0.9 s pause in B2).
- **Beat 3 is a jump inside the song:** "...summer" (piano still sounding at 4067.30) straight to "Michael" (4145.40), not a bar-line match. Hard cut, no crossfade (STOP 1).
- **No A1 crossfades, no audio fades** (STOP 1): a butt join between clips of continuous audio is inaudible; the cuts to and from silence (card slot, gap) are hard.

## Heard (small.en, CPU, .asr-lock, nothing played): the words are the ASR's own, and singing is mis-read
- **Beat 1 search, 3926-3946, four small.en reads** (plain, normalised, wide window, loose thresholds): the anchor ("They were very close, weren't they Randy? Oh yes, very close"), a "Thank you." at ~3935.6, then Stevie's first heard words from ~3942.3: "But as much as I can say that you mean it, I do know that God is good, and I do know that as much as we may feel...". **"This is a moment that I wished I didn't live to see" is in none of the reads: NOT FOUND CLEAN, left out, the cut opens on beat 2.**
  - It may be unreadable rather than absent: the picture is Stevie tight at the mic from 3936.5 and his lips move around 3937-3942, but a voicing test (`analysis/voiced.py`) finds NO voiced speech in 3933.6-3942.2 (a flat -15 dB bed, applause/crowd), and finds voiced speech at 3942.4-3943.6, 3945.0-3947.7 and 3950.8-3952.4.
  - So either he spoke it very quietly under the applause, or the ASR's "But as much as I can say that you mean it" (3942.3-3947.7, about 12 syllables) is itself a mishearing of his first sentence. Only an ear on 3936.5-3952.4 settles it.
- **Beat 2:** "...I do know that as much as we may feel, and we do, that we need Michael here with us, God must have needed him far more."
- **Beat 3:** window read "I ain't never dreaming late in summer" (sung; the CBS lower third on screen reads "I NEVER DREAMED YOU'D LEAVE IN SUMMER"); on the audio as assembled, "I never dreamed you'd leave in summer" then "Michael, why didn't you stay?" (`raw/asm_b3.small.en.txt`).
- **Beat 6:** "Michael, I love you and I've told you that many times, so I'm at peace, peace with that." (the ASR reads "peace, peace"; whether he repeated the word is the ASR's call).

## Silent re-read of the cut as placed (final edges)
- Each piece alone between 1 s of digital silence (`raw/gapped.16k.small.en.txt`):
  - B2 "As much as we may feel, and we do, that we need Michael here with us, God must have needed him far more." First word clean, last word present.
  - B6 "Michael, I love you, and I've told you that many times, so I'm at peace, I'm at peace with that." Last word present.
  - The two sung pieces are skipped by whisper when isolated between silences (twice, also with loose thresholds), so they were read on the assembled audio instead.
- Assembled (`raw/assembled_cut.16k.small.en.txt`, `raw/asm_b3.small.en.txt`):
  - B2 "But as much as we may feel... far more." (the assembled read prefixes a "But" the isolated read does not hear: ASR carry-over, same effect as in the Dad's cut).
  - B3 "I never dreamed you'd leave in summer" | "Michael, why didn't you stay?"
  - B6 "Michael, I love you, and I've told you that many times, so I'm at peace. Peace with that."
- Loudness table: `proof/LOUDNESS.md`. First/last frame of every span: `proof/<id>_first.jpg` / `_last.jpg` (+ `proof/contact.jpg`). Every 0.5 s: `proof/strips.jpg`.

## Disclosures
- **Weekly meter** (all models): 12 % at the start, 13 % at the end (Fable 0 %).
- **Memory:** available RAM 3.7-4.3 GB throughout; every ASR ran under `.asr-lock` with the guard (>= 2.5 GB available, >= 5 GB commit headroom).
- **Downloads: none.** No YouTube, no Instagram. `youtube.BLOCKED` untouched. No paid credits, no GPU, no audio played.
- Old, never-imported mezzanines (earlier edges) were deleted before the window; the 4 files in `seq_src/` are exactly what ABW11 imported.

## How it was built (re-run recipe)
`analysis/plan.py` (edges, frames) -> `analysis/make_mezz.py` -> `analysis/levels.py` -> `premiere/build_place.py` -> `analysis/proof_frames.py` / `strips.py` -> `premiere/wait_and_run.sh` (`run_window.py --run`: lock, idle gate >= 150 s, clone Sequence 02, 4 imports, place, readback, restore his sequence by id) -> `premiere/verify_readback.py`. Edge tools: `analysis/env.py` (speech-band envelope), `analysis/voiced.py` (voicing), `analysis/sheet.py` (frame contact sheet), `analysis/asr_wav.py` + `run_asr.sh` (small.en CPU), `analysis/gapped.py` / `assemble.py` (the re-reads).
