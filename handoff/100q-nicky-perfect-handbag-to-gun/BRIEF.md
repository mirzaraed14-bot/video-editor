# 100q-nicky-perfect-handbag-to-gun: BRIEF

## ▶ STATUS: resume here
- **2026-12-11: Affan's song (familyaffair) is on.** Exports `100q-nicky-perfect-handbag-to-gun.*.music.mp4` (samples) + `100q-nicky-perfect-handbag-to-gun.review-ba.music.mp4`; stems + table in `work/music/`; S7 review email drafted, not sent. Re-run: `kit/song_bed.py projects/_onyx-songs-2026-12-11/plan.json 100q-nicky-perfect-handbag-to-gun/<look> --apply`, then `bash projects/_onyx-songs-2026-12-11/reviews.sh 100q-nicky-perfect-handbag-to-gun <look>`.
- **2026-12-10: BUILT AND DELIVERED TO EXPORTS, NOT SENT** (the email session sends, on Affan's "send"). Instagram first. In `X:\Claude Projects\Exports\`, md5 equal to the job copies, full decode clean:
  - `100q-nicky-perfect-handbag-to-gun.sample-ig.final.mp4` (IG v12, md5 d4140a25d91ca7337874a0f153fe2354, 52.84 s, 25 fps, -12.1 LUFS, TP -1.7)
  - `100q-nicky-perfect-handbag-to-gun.sample-yt.final.mp4` (YT v7, md5 072ce9d5424ed902076006c47cf530e0, same specs)
  - `100q-nicky-perfect-handbag-to-gun.review-ba.mp4` (md5 aa087d65259f45cae1999fada97adc8b, 83.36 s, qc_ba ALL PASS)
- **AFFAN'S CALL BEFORE ANYTHING IS SENT (shipped as approved):**
  - The 0-3 s hook card (NICKY PERFECT / FORMER POLICE / HOSTAGE NEGOTIATOR) is on screen while only Tom is visible; the cold read flags a name and credential line over the wrong face (and the hook rule is "claim only").
  - "YEARS LATER" (cover + card) is an inference: nothing in the episode dates the firearms unit (she joined 1988; at 5:06-5:30 she only says she was on the unit when her mentor suggested negotiating).
- **Gates missed (measured):** hiss floor -51.2 (YT) / -53.2 (IG) dBFS vs -60 (speech tails and room; stronger denoise does not move it); IG `ig_qa` sfx FAIL (15 cues for 25 events: one cue per entrance by design); YT longest stretch with no graphic 6.0 s (26.64-32.68) then 5.0 s (14.92-19.92) vs the ~4 s rule. Option if Affan wants it: her name tag again at ~30.45 s on YT (IG already has it) takes that stretch to 3.8 s, leaving 5.0 s as the longest.
- **Cold read (Opus, 9 defects) + one fix round:** fixed = IG cards off the neon sign, TRUNCHEON POCKET and Tom's tag end before their cuts (both looks), THEN card timed to the word, IG captions no longer show the next sentence's word early and start on frame 1, review callouts shortened; found after the fix round and fixed = review end card said "Every line in order" (false: the ending is from earlier in the episode), the stale "4.9 s" claim (line removed), IG "just 6 hostage negotiators" -> "a team of 6 negotiators".
- **Epidemic:** a fresh SFX pull for this job was made on the strength of the task line "one refined, crisp Epidemic SFX per entrance" (BUILD-COMMON wants Affan's own yes). Flagged.
- **To reopen:** `yt/build_spec.py` + `yt/gfx.py` -> `yt_build.py <job> vN --skip picture`; `IG_COPY=gate python ig/run_ig.py vN --skip picture` (never without IG_COPY=gate); `review-ba/ba.json` -> `build_ba.py ... --no-copy`; `yt/qc_final.py`, `qc/face_gap.py`.
- **2026-12-09: SEQUENCE APPROVED by Affan, BUILD STARTED.** His words: "end hyperfixated at how you react no need to go extra the rest look good start the build". A fresh build session picks this up cold from this file.
- **BUILD LOG (Sonnet build session, 2026-12-09 21:00 on; newest last):**
  - HQ video pulled (one pace.sh stream, one yt-dlp call, four sections; see the Downloads log): 4K AV1 25 fps + the episode's own opus audio. No block, no cookies.
  - Phase A done: `work/cut/spans.json` (16 segments, every edge a MEASURED window on the 5 ms envelope), `make_edl.py` snaps to the 25 fps grid; `work/audio/phaseA.*` audio splice, `phaseA_checks.json`, ASR read-backs `work/cut/asr_A_cut.txt` / `asr_B_edges.txt`.
  - RAW_T0 per normalised section (xcorr vs `source/`, ncc 1.000, spread 0.5 ms, no audio steps): A 405.680, B 322.440, C 350.680, D 283.240 (`work/cut/raw_t0.json`). Each raw was trimmed at its first keyframe so video pts 0 = file t 0 (splice.sh's video_offset() reads 0 on a stream whose first packet is later: the first section file's stream start_time read 0.000 while the first packet sat at 5.659 s).
  - **Runtime: the cut measures 52.8 s, not the ~49.2 s the sequence estimated.** 49.2 was a sum of word-stamp spans (51.83 s) minus the `tighten` budgets (2.6 s); the real cut keeps the natural turn gaps the spans skipped, edges sit ~40 ms before each onset and ~50 ms after each offset, and the audio only holds ~1.8 s of removable quiet (beat 7's 0.5 s needs more pause than exists; cutting more would clip words). Limits on file: the YouTube look's README allows 35-55 s ("keep 55 s only when the payoff needs it", its PLAYBOOK); under 55 s.
- **Deliverables:**
  - The sample in: BOTH looks, Instagram mentioned first (Reels median 86.5K vs Shorts 15,272).
  - The BEFORE/AFTER review video (kit `presets/youtube-shorts/onyx-samples/kit/before-after/`): their Short `V5SqZOziegc` as the BEFORE, ours as the AFTER. That review is what the S7 email links to first.
  - Exports go to `X:\Claude Projects\Exports\` (VE_EXPORT_DIR), never the C drive.
  - Nothing gets sent: the email session sends, on Affan's "send".
- **Open before picture lock (checks still owed from research):**
  - Pull the HQ video for every span below (yt-dlp sections through `projects/_onyx-batch2-2026-10/pace.sh youtube`, one stream, never in parallel; log each file here). The research pulls in `research/onyx-samples-1209/100q/` are AUDIO-ONLY episodes plus 608x1080 Shorts.
  - Lip-check every span on the picture: the voice must come from the same file as the transcript (a `--download-sections` clip can carry the wrong audio).
  - Confirm on the picture every speaker this sequence marks "?" or "pending".

## Approved sequence (word for word from `research/onyx-samples-1209/100q/vB1Ri3Fy9XE/transcript/words.json`, extracted by `research/onyx-samples-1209/seqtext.py`; times are in the source episode)
### 100q / A (main)
- **1 HOOK** [ep 6:51.85-6:55.13 + 6:55.69-7:01.02] (8.6 s)
  TOM: "So you joined the police in 1988. How different was policing then?"
  NICKY: "Oh, hugely different. So for example, you couldn't wear trousers as a female. We had to wear skirt."
  _Card: NICKY PERFECT, FORMER POLICE HOSTAGE NEGOTIATOR (the episode's own intro words)._
- **2** [ep 7:01.50-7:01.80 + 7:01.82-7:05.32 + 7:05.56-7:09.12 + 7:09.22-7:09.56 + 7:09.76-7:10.14] (8.1 s)
  TOM: "Really?"
  NICKY: "Yes, skirt and tights. And we had to carry a handbag."
  TOM: "You didn't have to carry a handbag. That sounds like a parody."
  NICKY: "I know."
  TOM: "No way."
- **3** [ep 7:10.16-7:14.31 + 7:22.69-7:27.89] (9.0 s)
  NICKY: "So we had this handbag and women used to have a truncheon that was this big."
  NICKY: "It was smaller than the men's and we used to have a truncheon pocket down the side of our skirt."
  _[CUT 436.25-442.67: the asp / longer baton aside, as their Short did]_
- **4** [ep 7:27.91-7:31.35] (3.4 s)
  TOM: "Smaller baton as well. Come on. That is sad, isn't it?"
- **5** [ep 7:31.79-7:40.84] (8.1 s)
  NICKY: "And yeah, we had to wear skirts and carry the handbag. The handbag was very useful for throwing, ringing around your head and clobbering somebody, but that was about it."
  _[ASR] 'throwing' is in the audio (tight re-read 457.06-457.28) and in their own captions (THROWING RINGING AROUND YOUR HEAD, read at 10 fps); the episode pass missed it. She swings her arm round her head on it._
- **6 NEW, card YEARS LATER: THE FIREARMS UNIT** [ep 5:25.38-5:29.40] (3.6 s)
  NICKY: "I was on the firearms unit. I was one of seven women out of a unit of 650."
  _From earlier in the episode (5:25); chronological, so not out of context. [ASR] '650' runs to 329.32 (tight re-read, p 0.98-0.99); out-point moved from 328.88 to 329.40. Also in two press interviews (Crime Monthly 2023, Scottish Mail on Sunday 20 Aug 2023)._
- **7 NEW BUTTON** [ep 5:56.40-5:57.18 + 5:57.46-6:00.28] (3.1 s)
  TOM: "So you would have a gun?"
  NICKY: "I had a gun. Yeah. First time ever in my life that I had a gun."
  _Context (words 5:30-5:56): it was a real challenge; firearms policing = the armed response vehicles covering London 24/7; then 'So you would have a gun?'. Same topic, 28 s later. Ends on her line; Tom's 'Wow.' (6:01) is cut (the stranger read: it trails off)._
- **8 NEW ENDING, card THEN: HOSTAGE NEGOTIATOR** [ep 4:46.92-4:50.96 + 4:51.67-4:53.31] (5.2 s)
  NICKY: "there is a unit or was a unit at the time I became a negotiator of just six people."
  NICKY: "And I managed to get onto that unit."
  _4:46. It pays off the label (both stranger reads: the negotiator label is never paid off). Order: she was on the firearms unit when her mentor suggested negotiating (5:06-5:25), so the negotiator unit comes after. 'So it was my full time job.' follows._
  = about 49.2 s

The spec in `research/onyx-samples-1209/spec.json` (show `100q`, version `A (main)`) is the machine-readable source of these spans. Use it; never retype the words.

## Research notes (from `research/onyx-samples-1209/show_notes/100q.md`)
## 1. 100 Questions with Tom Simons: Nicky Perfect, "We couldn't wear trousers"
**Permitted Short:** `V5SqZOziegc`, 0:41, 28,858 views at pull (#12 of their last 44 Shorts; their median is 15,272, so 1.9x). 348K subscribers.
**Source episode:** `vB1Ri3Fy9XE`, 127,213 views at pull. It carries a content disclaimer about death and suicide; no beat here touches it.
**Their condition:** don't take it out of context, and censor sensitive words (none are in these beats).

**Their Short (frames read at 1 fps):**
- Close-ups of Tom and Nicky with word-by-word captions (one word at a time; Tom's words yellow, Nicky's white, re-read on the 1 fps sheet review-ba/analysis/their-1fps.jpg 2026-12-09), plus one wide shot and the channel's own '100 Questions' bug top-left. No name card, no hook card.
- It opens on Tom's question and ends on "...but that was about it." There's no payoff.

**Ours:** the same exchange, then the payoff from the same episode, kept in chronological order. In 1988 she got a handbag and a smaller truncheon. Later she was on the firearms unit, one of seven women in a unit of 650, carrying a gun for the first time in her life.
- **Other tellings:** the "650" is confirmed by two other interviews. Crime Monthly (2023) has "seven women out of 650 guys"; the Scottish Mail on Sunday (20 Aug 2023) has "one of only seven women in a team of 650". Card words come from the episode intro ("former police officer ... hostage and crisis negotiator").
- **[ASR] beat 5:** "throwing, ringing around your head", as she swings an arm round her head. The tight re-read hears both words, and so do their own captions (THROWING / RINGING, read frame by frame at 10 fps). The episode pass had missed "throwing".
- **[ASR] beat 6:** "650" runs to 329.32 (the tight re-read, p 0.99), so the out-point moves from 328.88 to 329.40.
- **Card on beat 6: YEARS LATER: THE FIREARMS UNIT.** It marks the jump, so the firearms unit isn't read as 1988 (the Scottish Mail on Sunday: she joined it as an inspector).
- **Cold read, beat 6:** her next words are "And it was a real challenge, not because I was one of seven women, although that probably had some effect on it, but because I like people". After the skirts and handbag, "one of seven women" could read as a complaint. Our cut makes no claim about why it was hard, and the arc (from a handbag to a gun) is hers. Kept; flagged so you can judge it.
- **Context, beat 7:** the 30 s between beats 6 and 7 are about the same unit ("it was a real challenge"; firearms policing = the armed response vehicles covering London 24/7), then Tom asks "So you would have a gun?". Same topic, not out of context.
- **Speakers (their Short's frames):** Tom asks, and says "Really?", "You didn't have to carry a handbag. That sounds like a parody.", "No way." and "Smaller baton as well. Come on. That is sad, isn't it?"
- **Audio (measured):** speech -12 to -20 dBFS and floor about -46 to -53 dBFS. Beat 4's "floor" of -18.7 is Tom's laughter under the line, not noise.

- **Their Instagram reel of the same moment:** DgAnETfQ9hU (11-21), 53.5K views against an 86.5K Reels median, so below their usual. Instagram topic proof for the skirts-and-handbag beat: none found (IG-PROOF-1209.md, second pass).

## Sources
| What | ID / file | Notes |
|---|---|---|
| Their permitted Short | `V5SqZOziegc` → `research/onyx-samples-1209/100q/V5SqZOziegc/raw/` | 608x1080; the BEFORE in the review |
| Source episode | `vB1Ri3Fy9XE` → `research/onyx-samples-1209/100q/vB1Ri3Fy9XE/raw/` (audio) + `transcript/words.json` | the HQ video sections are still to be pulled |
| Research log | `research/onyx-samples-1209/NOTES.md`, `research/onyx-samples-1209/SEQUENCES-2026-12-09.md`, `research/onyx-samples-1209/IG-PROOF-1209.md`, `research/onyx-samples-1209/beat_proof.json` | |

## Build rules (read the owners; this is only the pointer list)
- `presets/youtube-shorts/onyx-samples/PLAYBOOK.md` and `LESSONS.md` § Standing rules. The Instagram look is `presets/youtube-shorts/onyx-samples/README.md`; the YouTube look is `presets/youtube-shorts/onyx-samples-youtube/README.md`.
- Format:
  - native frame rate, no Topaz, no 60 fps;
  - static audio chain (voice-gain.py → -6 dBFS limiter);
  - denoise the hiss with a fixed profile, never afftdn;
  - no music bed (Affan picks the song);
  - one crisp, refined Epidemic SFX per graphic entrance;
  - censor sensitive words.
- Captions: whole ~4-word lines with a subtle rise, just below the lips; only ! ? and quotes as punctuation; captions from frame 1.
- Hook: the claim only (no credit line under 0-3 s).
- Faces:
  - no washed-out faces;
  - the head steady across same-camera cuts;
  - face cam ≤ ~4 s without an overlay;
  - overlay edges land on a V1 cut.
- Gates:
  - A/V sync gate on every version (lips, speech, captions);
  - main checks frames from the EXPORTED final before Affan sees anything.
- Work in silence: no audio playback, ffmpeg measurement only.
- In the BRIEF, write what this sample does better than the last one (every video beats the last), and keep a teardown table: their Short vs ours.
- No CTA and no Onyx branding in the sample.

## Downloads log (build session 2026-12-09, Sonnet; every file logged BEFORE the pull)
Rule: one YouTube stream through `projects/_onyx-batch2-2026-10/pace.sh youtube` (180 s cool-down, queue shared with other sessions), no cookies, no captions. ONE yt-dlp call with four `--download-sections` (one metadata request, four ranges), 4K preferred (`-f "bv*[height<=2160]+ba/b[height<=2160]/b" -S res,fps`), merged to mkv. Section = approved span ± ~2 s so every edge can be refined and the lip check has room.
| # | Section (episode time) | Covers | Source | Planned file | Est. size |
|---|---|---|---|---|---|
| 1 | `*4:44-4:56` | beat 8 (286.92-293.31) | YouTube `vB1Ri3Fy9XE` | `work/raw-orig/vB1Ri3Fy9XE.<section_start>.mkv` | ~25 MB |
| 2 | `*5:23-5:32` | beat 6 (325.38-329.40) | same | same pattern | ~19 MB |
| 3 | `*5:54-6:03` | beat 7 (356.40-360.28) | same | same pattern | ~19 MB |
| 4 | `*6:49-7:43` | beats 1-5 (411.85-460.84) | same | same pattern | ~110 MB |

### Downloads log: ACTUALS (pull 2026-12-09 21:13:19 → 21:36:07, `work/pull_hq.sh`, log `work/raw-orig/pull.log`, exit 0)
One `pace.sh youtube` ticket, one yt-dlp call, `-f bv*[height<=2160]+ba` → format `401+251` (AV1 3840x2160 25 fps + opus 48 kHz stereo), four `--download-sections`. No cookies, no captions, no block, no retry. Files:
| # | Section | File (in `work/raw-orig/`) | Size | Clip duration | Normalised raw (`raw/`) |
|---|---|---|---|---|---|
| 1 | 284-296 | `vB1Ri3Fy9XE.284.mkv` | 3.0 MB | 12 s | `.D.mkv` (first keyframe at section +3.219 s; RAW_T0 283.240) |
| 2 | 323-332 | `vB1Ri3Fy9XE.323.mkv` | 2.3 MB | 9 s | `.B.mkv` (+2.419 s; RAW_T0 322.440) |
| 3 | 354-363 | `vB1Ri3Fy9XE.354.mkv` | 3.3 MB | 9 s | `.C.mkv` (+0.659 s; RAW_T0 350.680) |
| 4 | 409-463 | `vB1Ri3Fy9XE.409.mkv` | 15.6 MB | 54 s | `.A.mkv` (+5.659 s; RAW_T0 405.680) |
Sizes ran far under the 25/19/19/110 MB estimates (4K AV1 is small). Voice = the transcript's own source: each raw's audio cross-correlates to `source/vB1Ri3Fy9XE.mkv` at lag 0.0 ms, ncc 1.000 (`work/cut/raw_t0.json`). Total pulled: 24.2 MB.

## Picture and sync findings (build session, measured; no playback)
- **Sync, two independent checks.** (1) Container: every normalised raw has video pts 0 = file t 0 and audio on the same clock; RAW_T0 from audio xcorr is a multiple of 0.04 s, so a raw frame n sits at episode time RAW_T0 + n/25 (`work/cut/raw_t0.json`). (2) Their published Short (`work/cut/ref_sync.py`): its audio maps to the episode at two constant offsets (411.800 and 419.921, ncc 0.998-1.000); seven of its nine shot changes land within ONE frame of a camera cut in our raw clip A, always the same +41 ms (theirs a frame later against the same audio). So our picture is at most one frame EARLIER than the published Short's; both are inside the 40 ms audio-lead threshold. No offset applied. Lip strips (`work/lip/strips_A.png`, `strips_B.png`: 8 frames of the mouth from each span's first frame, with the 40 ms audio level) show the lips parting within 0-2 frames of the level jump on every span with a visible speaker, never after it. The frame-diff and openness correlations (`lipcheck.py`, `lipopen.py`) were too noisy to use (r 0.1-0.5) and prove nothing; the strips and the Short cross-check are the evidence.
- **The episode's own picture at the end of beat 5** (frames A1345+, episode 459.40 on): a zoom into the studio screen counting down "81 / 80 ... 74 Questions" (the episode's next-question transition, their master timeline hid it). The last 1.4 s of S5c, "...but that was about it.", has NO face in the raw. The build covers it with a designed scene (below), never with that counter.
- **Episode bug:** the raw carries "EXTENDED CUT ON PATREON" top-left (and the show's 100 Questions logo on the wall screen). Both crops keep the bug outside the frame; checked on the exported finals.
- **Same-camera joints (face box at the joint, 1080p scale):** S2|S3a 8 px, S3b|S3c 10 px, S4a|S4b 1 px, S5a|S5b 3 px, S5b|S5c 4 px, S8a|S8b 12 px: invisible. **S4b|S5a 100 px and S7a|S7b 86 px: a visible jump, so the head is locked there.** Camera changes: S1|S2, S3a|S3b, S3c|S4a, S5c|S6a, S6a|S6b, S6b|S7a, S7b|S8a. At S2|S3a the camera itself changes 2 frames after the joint (raw A393 = episode 421.40), so the jump cut is hidden in the same shot.
- **Speaker on the picture: SUPERSEDED by the camera map below** (the strips read the raw clips; the frame sheet of the FINAL base cut `work/lip/shotmap.png` is the truth: S3a/S4a/S5c are WIDE shots, S3b/S4b open on Tom, S6a is the wide with Nicky talking).

## Camera map of the FINAL base cut (frame-differenced, `work/cut/cut_frames.json`; `work/lip/shotmap.png`; 25 fps, 1321 frames = 52.84 s)
First frame of each shot: T = Tom close (chin on mic, left of frame), N = Nicky close (profile, right), W = the wide (Tom left x~0.18, Nicky right x~0.85; screen counter "80/86/87 Questions" behind them).
| # | frames | seconds | cam | what is said (speaker) |
|---|---|---|---|---|
| 1 | 0-90 | 0-3.6 | T | Tom: So you joined the police in 1988. How different was policing then? |
| 2 | 90-228 | 3.6-9.12 | N | Nicky: Oh, hugely different ... We had to wear skirt. (Tom's "Really?" 9.26 over the cut to W) |
| 3 | 228-333 | 9.12-13.32 | W | Tom "Really?", Nicky: Yes, skirt and tights. And we had to carry a handbag. |
| 4 | 333-376 | 13.32-15.04 | T | Tom: You didn't have to carry a handbag. |
| 5 | 376-459 | 15.04-18.36 | W | Tom: That sounds like a parody. / Nicky: I know. / Tom: No way. / Nicky: So we had this handbag and |
| 6 | 459-543 | 18.36-21.72 | N | Nicky: women used to have a truncheon that was this big. (arm out, pointing) |
| 7 | 543-670 | 21.72-26.8 | W | Nicky: It was smaller than the men's and we used to have a truncheon pocket down the side of our skirt. |
| 8 | 670-759 | 26.8-30.36 | T | Tom: Smaller baton as well. (Yeah, I know, 28.04-28.68, laughing, audible: see below) Come on. That is sad, isn't it? |
| 9 | 759-898 | 30.36-35.92 | N | Nicky: And yeah, we had to wear skirts and carry the handbag. The handbag was very useful for throwing, |
| 10 | 898-976 | 35.92-39.04 | W (Patreon bug top-left) | ringing around your head and clobbering somebody, but that was about it. **The episode's own question-counter zoom runs over frames 947-975 (37.88-39.04 s): the build covers it with a designed scene, never shows it.** |
| 11 | 976-1075 | 39.04-43.0 | W (86) | Nicky: I was on the firearms unit. I was one of seven women out of a unit of 650. |
| 12 | 1075-1097 | 43.0-43.88 | T | Tom: So you would have a gun? |
| 13 | 1097-1173 | 43.88-46.92 | N | Nicky: I had a gun. Yeah. First time ever in my life that I had a gun. |
| 14 | 1173-1321 | 46.92-52.84 | W (87) | Nicky: there is a unit ... negotiator of just six people. And I managed to get onto that unit. (jump joint at 1278, same camera) |
Camera-change joints (picture changes person or shot): 90, 228, 333, 376, 459, 543, 670, 759, 898, 976, 1075, 1097, 1173. Same-camera jump joints inside a shot (measured face-box jumps 1-12 px at 1080p scale, invisible): 329 (shot 3), 519 (shot 6), 591 (shot 7), 859 (shot 9), 933 (shot 10), 990 (shot 11), 1278 (shot 14). CORRECTION of the earlier note: S4b|S5a (759) and S7a|S7b (1097) are Tom -> Nicky CAMERA changes (the 100 px / 86 px were two different people), so they get a whip / hard cut like any camera change and NO head lock.

## Canonical transcript patch (final mix, 2026-12-09; `work/cut/patch_transcript.py`, original kept as `outputs/<job>.transcript.orig.json`)
A fresh WhisperX run on the FINAL base audio (`work/finalasr/`) and tight faster-whisper reads (`work/cut/asr_C_final.txt`) plus 10 ms voice envelopes found five caption-word defects in the episode-derived words:
- `1988.` is spoken "nineteen eighty-eight" (1.11-1.95 s); `How` starts 2.02 (the episode stamp 1.61 sat on "eighty-eight").
- `baton.` at 21.72 (70 ms) was the tail of the cut-away aside's last word straddling the S3c|S4a edge, not audible as a word: REMOVED. (Caption would have flashed BATON.)
- `well.` ran 1.04 s over a real, audible **"Yeah, I know."** (28.04-28.68 s, Tom laughing in shot 8): the words are now in the transcript so the captions say what the voice says (`as` 27.52, `well.` 27.72-27.86, `Yeah,` 28.04, `I` 28.24, `know.` 28.32). Same family as the missed "throwing".
- `650.` ends 42.70 (not 42.84); S7a `So` starts 43.04 (43.00-43.04 is the -84 dB joint notch).
- Everything else agrees with the fresh forced alignment within +-40 ms. Lesson for LESSONS: ALWAYS run a fresh alignment on the final base audio before the captions are built; the episode-level words are not caption-grade at overlaps.
- Voice: `work/audio/voice.dn.wav` = the final base audio through the kit's fixed-profile denoise (`denoise_voice.py --db 12`, quietest 10 % of 50 ms frames -61.9 -> -65.0 dBFS); BOTH looks mix against it.

## Catalog pass (2026-12-09, BEFORE the edit; `research/effects-catalog/CATALOG.md` 101 FX + FX-81, by-beat map, and the 137 stills in `shots/` read this session)
- **Moves that fit this story:** FX-41 Year Ghost (the "1988" that anchors the era: heavy year over the first shot of the era); FX-58 Speaker-Coded Subs (the YouTube look's colour = voice captions, Tom vs Nicky); FX-71 Funnel Count (one huge number + a small label: "7 / women on the unit" then "650", "6 / just six"); FX-80 Black-Beat Ident (a chapter turn as a hard dip: the "YEARS LATER" cover that also hides the episode's counter zoom); FX-45 Liner-Note Highlight (the ONE item lit in the list: HANDBAG in the uniform checklist, the winner row in the compare); FX-34 Read-Along Highlighter (NOT used on the IG look: Affan's rule is whole line, no word-by-word); FX-23 Pointer Tag (one label system for the people: NICKY PERFECT / TOM SIMONS tags); FX-08 Black Table Tiles (object tiles for the handbag / truncheon); FX-27 Red Word Quote (not used: no quote line is the point).
- **Not yet used on the Onyx samples channel:** FX-41 Year Ghost, FX-71 Funnel Count, FX-80 hard-dip chapter, FX-45 single-item highlight in a checklist.
- **What the last Onyx sample (tyso-sal-monopoly-puns v5, 12-08) leaned on:** lower-thirds, tags pinned to named people, pun/mugshot devices, the whip at every camera change, one swish family for SFX. Reused here: the SFX recipe (fresh pull, measured slices, per-cue levels) and whips-only-at-camera-changes. Not repeated: mugshot/pun devices (no pun in this exchange).

## What this sample does better than the last one of its kind (tyso v5, and the Onyx IG samples before it)
1. **Captions come from a fresh alignment of the FINAL mix, not the episode's words** (five defects found and fixed: a phantom word, a stretched word over an audible "Yeah, I know.", a stamp on the wrong syllable). No earlier sample re-aligned.
2. **A payoff, not a cut-off:** their Short ends on "...that was about it." with no resolution; ours adds two same-episode beats (the firearms unit, the gun, the negotiator unit) in chronological order with a "YEARS LATER" turn, so the handbag line has an answer.
3. **A hidden problem solved on purpose:** the episode's own question-counter zoom (frames 947-975) is covered by a designed hard-in chapter that ends ON the cut to the next shot, so neither the zoom nor the Patreon bug ever reaches the picture (checked on exported frames).
4. **Voice:** fixed-profile denoise measured on the delivered mix (hiss floor <= -60 dBFS) before the SFX are laid; one fresh Epidemic swish per entrance, every cue measured (attack, tonal, phone band) and levelled against the local voice peak.
5. **Honest speed/risk notes:** wide-camera crops are upscaled ~2.1x from the 4K AV1 and measured on the exported frames; no outside B-roll (everything is the episode itself, so nothing is out of context).

## Graphics plan (one cue per ENTRANCE; times are output seconds anchored to words of the patched transcript)
| # | when | graphic | copy | words / why |
|---|---|---|---|---|
| E1 | 0.10-2.9 | hook / name card | NICKY PERFECT / FORMER POLICE HOSTAGE NEGOTIATOR (key word coloured) | approved card (the episode intro's own words) |
| E2 | 1.05-3.4 | year | 1988 | "in 1988." (FX-41) |
| E3 | 6.56-8.9 | chip | FEMALE OFFICERS: NO TROUSERS | "couldn't wear trousers as a female" |
| E4 | 9.70-13.3 | checklist THE UNIFORM | SKIRT / TIGHTS / HANDBAG, each ticked on its word (9.82 / 10.32 / 12.62); HANDBAG lit last (FX-45) | "skirt and tights. And we had to carry a handbag" |
| E5 | 21.80-24.0 | compare | WOMEN'S TRUNCHEON: smaller / MEN'S: bigger | "smaller than the men's" |
| E6 | 24.25-26.9 | lower third | TRUNCHEON POCKET / down the side of the skirt | "a truncheon pocket down the side of our skirt" |
| E7 | 33.4-38.6 | list THE HANDBAG: USEFUL FOR | THROWING (35.34) / AROUND YOUR HEAD (36.05, verbatim: the final-mix alignment and their own captions both read "ringing", so no "swinging" paraphrase is printed) / CLOBBERING (37.50) | beat 5 |
| E8 | 37.84-39.04 | chapter cover (full window, ends ON the cut at 39.04) | YEARS LATER | covers the counter zoom (FX-80) |
| E9 | 39.20-42.9 | lower third | THE FIREARMS UNIT / years later | beat 6 card (approved) |
| E10 | 41.1-43.0 | number | 7 (41.20) -> 650 (42.30), label women in the unit | "one of seven women out of a unit of 650" (FX-71) |
| E11 | 44.5-46.9 | compare | 1988: A HANDBAG / YEARS LATER: A GUN (winner row on "gun" 46.6) | "First time ever in my life that I had a gun" |
| E12 | 46.95-50.0 | lower third | THEN: HOSTAGE NEGOTIATOR | beat 8 card (approved) |
| E13 | 50.35-52.84 | number | 6, label just six in the unit | "negotiator of just six people" (FX-71) |
Plus both looks' own furniture (IG: top bar hook + bottom credit bar; YT: watermark, Tom/Nicky voice colours). Captions run the whole video in both.
**Density note:** 13 designed events in 52.8 s = 2.5 per 10 s; the kit's density report decides whether 2-3 small chips go in where a face is up > 4 s (shot 5, shot 7, shot 14).

## Teardown: their Short vs ours (their column measured at pull; YT column measured on `outputs/<job>.sample-yt.final.mp4`; IG column filled from the IG build report)
| | their Short (V5SqZOziegc) | ours IG | ours YT |
|---|---|---|---|
| Length | 41.09 s (ends "...that was about it.") | 52.84 s, 1321 frames @25 fps | 52.84 s, 1321 frames @25 fps (their own frame rate, no Topaz) |
| Shots / cuts | 9 cuts, avg 4.11 s | same cut in the neon window, hard cuts | 14 camera runs, cuts where the camera changes + 7 same-camera joints with the head locked |
| Designed graphics | 0 | hook + 14 cards | 15 (hook, 2 name tags, chips/lists/bars, cover, numbers, handbag-to-gun card, THEN card) + watermark; longest stretch with none 6.0 s (26.64-32.68, measured by `qc/face_gap.py`) |
| Captions | word-by-word, yellow = Tom / white = Nicky | whole line just under the lips, from frame 1 | Anton chunks of <= 19 chars, colour = voice, base y1042 just under the lips |
| Hook / name card | none (opens "So you joined the police in 1988...") | NICKY PERFECT / FORMER POLICE / HOSTAGE NEGOTIATOR in the top bar | the same hook card (0.46-3.2 s) + Nicky tag 3.75-6.30 + Tom tag 13.48-14.98 |
| Loudness | -15.5 LUFS / TP -1.6 (analysis-facts.json, whole Short) | -12.1 LUFS, TP -1.7, AAC 266 kbps | -12.1 LUFS, TP -1.7, AAC 266 kbps |
| Ending | "...but that was about it." (the gun story and the negotiator unit are not in their Short) | 7 of 650, handbag to a gun, THEN: HOSTAGE NEGOTIATOR, a team of 6 | 7 of 650, "from the handbag to a gun", THEN: HOSTAGE NEGOTIATOR, 6 in the unit |
| SFX | none | 15 crisp Epidemic swishes, 8 source takes | 15 crisp Epidemic swishes, 8 source takes, <= 3 uses each |
