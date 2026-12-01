# RUN: "Fortnite Was His Prison" (NickEh30 Part 2), STOP 1 raw cut

## ▶ STATUS (30 Nov 2026, ~17:00 PKT): STOP 1 PLACED AND VERIFIED, waiting for Affan's Tella review
**In ABW11:** sequence `Fortnite Was His Prison - raw cut`, id `e87dc935-3644-4761-9ebd-8072cc5210aa` (a first placement `b7512aa2-...` was deleted by its exact id and rebuilt after the last checks; the bin's 10 imports were reused, only the corrected clip 5p v2 was imported new), bin `Fortnite Was His Prison`.
- 33.87 s (2032 frames at 60 fps), 10 clips on V1 with their linked A1, 16 markers, 1080x1920. Nothing slowed, no music, no captions (not part of STOP 1).
- **Not saved, nothing exported, nothing played.** He presses Ctrl+S. His active sequence (`Sequence 30`, `b1526c83-...`) and his playhead ticks (5046451200000) read identical before, after and in a second read-back; `Sequence 02` still has 26 clips; sequences 82 -> 83.
- ABW11 reports its path as the six-deep `...\Adobe Premiere Pro Auto-Save\ABW11.prproj` (identical to Part 1's STOP 1 `state.out`); his Ctrl+S lands there as it did for Part 1.
- Read-back (by the pinned id): `premiere/READBACK.md` = PASS (every start, end and in-point within 1 frame; V1 == A1).
- Sequence = v1.5 with the TANKER ending (his OK: "Build raw cut"). Gates still open (said again): nothing heard by ear, no cold read on v1.5, the tanker beat unproven on YouTube/IG; lock 75K, P(>=500K) ~5 %.

| tl | clip | source | words (large-v3) |
|---|---|---|---|
| 0.00-6.60 | 1a | jynxzi_2402300969 3.30-9.90 | "Nick, my baby cousin watches your Fortnite videos, man, he's like seven, bro" |
| 6.60-9.68 | 1b | jynxzi_2402300969 12.67-15.75 | "you're setting up a lane to burn people to death" (the swear is cut whole) |
| 9.68-14.30 | 2 | jynxzi_2705823094 47.00-51.62 | "A Thanksgiving beach massacre. Yo, this dude's a psychopath." |
| 14.30-18.75 | 3a | jynxzi_4244798413 10.63-15.08 | "Wait, what if we got someone who's actually alive and not dead in their car? Oh my god" |
| 18.75-20.70 | 3b | jynxzi_4244798413 27.83-29.78 | "Is this not just hanging someone?" |
| 20.70-24.20 | 4 | yourragegaming_1416926120 0.00-3.50 | Nick: "see where this trail is... [laugh] ...you guys see the fire?" |
| 24.20-25.50 | 5p | same 9.67-10.97 | Nick: "Look at this, look at this." |
| 25.50-26.85 | 5a | same 13.50-14.85 | the tanker comes into view (game radio "Let's make it quick") |
| 26.85-30.98 | 5b | same 18.07-22.20 | the tanker, the blast, the smoke (one continuous run) |
| 30.98-33.87 | 5c | same 27.12-30.00 | the heap, Jason walks across it; "My oh my ... oh my god, bro"; ends on the clip's last frame |

Layout: TOP = the game (1080x960; YourRage's clip at 0.75x), BOTTOM = both cams in one column over a blurred twin (Nick above, the other streamer below; clip 2 has Jynxzi's cam alone at 1.86x because the cams sit in different corners). Chat, viewer counters, the donation bar and the stream banner are outside the crops or plated (blurred); the "Code NickEh30" lower third is plated; the burned-in captions are cropped out (proved: no caption-purple pixel in the TOP panels). Labels (JYNXZI / NICKEH30 / YOURRAGE), the "FAMILY FRIENDLY GTA 6" card (frame 1 and over the heap) and the two subscribe CTAs are markers for the later stops (the CTAs are marker placeholders at 12.0 s and 24.2 s, like Part 1; no V3 clips).

## Deviations from the brief (all measured)
1. **"Is that even gonna work, though?" is NOT Nick's and is not in the cut.** It is in the YourRage clip only (3.56-4.7 s), 17-27 dB above Nick's own clip (`premiere/who.py`): YourRage's own mic. The burned captions show it; large-v3 did not transcribe it in either clip (a loose re-ASR only echoed its prompt, so it proves nothing). Beat 4 ends on "...see the fire?" at 3.50.
2. **Beat 4 starts mid-"let's see"**: the file's first frame is the "s" of "let's"; "Let's" exists only in Nick's own clip (2.05 s ahead).
3. **Added "Look at this, look at this." (5p, 1.30 s)**, which v1.5's beat 5 has and the first build had dropped. Total 33.87 s (target 31-38). Its out-point first sat at 10.80 and cut the final "s" of "this" (a 4-9 kHz hiss at 10.84-10.94 that the aligner's word end, 10.74, missed); found by the HF check and fixed (v2, out 10.9667).
4. **Beat 2's last 0.27 s**: the source clip cuts at 51.35 to Nick's Twitch page in a browser (stream banner, "Code NickEh30", tab bar = promo frames) while "psychopath" is still being said. The mezzanine (v2) holds the last game frame on the TOP panel; Jynxzi's cam keeps playing, so the lips stay in sync.
5. Layout choice not in the brief: both cams as one column (so both faces and both labels are visible); clip 2 differs (see above).
6. whisperx's VAD dropped Jynxzi's quiet speech on the first large-v3 pass (kept in `asr/v1_vad/`); the used times are from faster-whisper large-v3 without VAD + CTC alignment. The 3a in-point differs from the small model by 0.2 s (large-v3 FW time 10.32 was wrong; CTC + the envelope say 10.72).

## Proofs (all silent, `premiere/`)
- **Pre-import:** `verify_mezz.py`: the mezzanine frame at every in-point equals source frame f0 (offset 0 on all 10), audio cross-correlation lag 0 samples on all 10, no burned-caption purple in any TOP panel and none >30 px in any BOTTOM panel except clip 2's last 16 frames (a tiny purple fragment of the browser page at the edge of Jynxzi's cam panel plus a white sliver, no readable text; logged, not rebuilt). Kept frames only. `drift.py`: the best offset along each clip is 0 except isolated +-1 on the YourRage clip, whose source repeats frames (30 fps content in a 60 fps container: consecutive-frame MAE alternates 0.02 / 1.6). `cutscan.py`: the only scene change that is a promo was beat 2 (fixed); 3a frame 820 is a game camera cut.
- **Words:** `joined_audio.py` + large-v3 on the joined A1 of the FINAL cut (`proof/joined_asr.json`): every planned line is heard whole; no "what the actual..." and no "bro" leak at the head of 1b.
- **Edges:** every edge sits in a measured valley (`beats.py` `why` per clip); the 4-9 kHz band was checked at every out (the Jynxzi outs earlier, the YourRage outs 3.50 / 10.97 / 14.85 / 22.20 only after the advisor asked: it found the 5p cut, the other three are clean; 30.00 is the file's last frame).
- **Frames:** `proof/FRAMES-1.png`, `FRAMES-2.png` (mid-clip), `EDGES-1.png`, `EDGES-2.png` (first and last frame of every clip, at 432 px, not full size), `FIX-2.png`.

## Gore / nudity check, YourRage clip 18-30 s (done)
- All 720 frames decoded: blood-red pixel fraction <= 0.21 % everywhere (the tanker's red placards), no frame with a red mass. 15 fps contact sheets for 18-30 s and 30 fps sheets for 26-30 s (`proof/gore/`), full-size crops at 28.45 and 28.9.
- **Result: no gore and no nudity (swimwear).** Detail to know: a faint red smear on one body and on the sand at about 28.4-29.2; Jason's feet land ON the bodies about 28.3-29.2, so it can read as stepping on them, not only over. Blast and heap are two separate moments; the frames do not show how anyone went down. Never caption the blast as hitting the heap; no body count; say "steps over". Your call whether to trim the last 1.2 s.
- **The blast itself (5b, full-size frames 19.2-21.0) DOES show people hurt by it:** the beach-goers right of the tanker are knocked off their feet and thrown (figures airborne about 19.6-20.5, one lying on the sand at 20.0), no gore. It does NOT show the heap or how the people at the heap went down. Before the blast (the first 19 s) the people at the beach chairs are standing/sitting; no violence.

## By-ear list (nobody listened: silence rule)
1. **Who says "My oh my"**: **likely Nick, not proven.** Only the first ~0.15 s (the onset, 27.70-27.85) can be checked: it is also in Nick's own clip at the same level (+2.4 dB stream offset, `who.py`); the stretches where YourRage's own mic is in the clip show +17..+27 dB over Nick's clip, and there is none at 25-27.85. The remaining 1.5 s of "My oh my... oh my god, bro" exists only in YourRage's clip (Nick's clip ends at 27.95 on this clock). Pitch (200 Hz) sits with Nick's excited register (190) but YourRage's range (142-243 Hz) covers it, so pitch proves nothing. YourRage has his hand over his face (his cam). Large-v3 hears "Oh my god, bro" and misses the first "My".
2. The burst at beat 4 (2.2-2.4 s of the clip, +9..+19 dB over Nick's clip): YourRage's mic or Nick's laugh; the joined re-ASR heard it as "Nick?".
3. Who says beat 3's "what if we got someone who's actually alive": Jynxzi likely; both mouths move.
4. The first / last phoneme of every cut, above all beat 4's start on the "s" and 5a's in-point.
5. The 5b-5c level: the YourRage clip is -12.8 LUFS integrated with 3 samples over full scale in the source; the static gain is -1.2 dB plus the AW limiter.
6. 5a's "Let's make it quick": probably the game's dispatch (it follows "5-3-1, I'm en route to location"), but untested: it is in both clips at -22..-27 dB and Nick's mouth is open in that frame.
7. Beat 2's first frame: Jynxzi's mouth is wide open at 47.10: speech ("A Thanksgiving") or a yawn.
8. Beat 3's "hanging someone" is Jynxzi's hypothetical word (the picture is a car on a winch): his censor call.

## Cost
Account weekly meter (all models): **13 %** at 17:01 PKT 30 Nov (Fable weekly 0 %). Read from the meter, not estimated; it is account-wide and I have no start-of-session baseline, so this session's own share is not separable. This session's context: ~500K tokens.

## Housekeeping / incidents
- A first ASR run fell back to CPU large-v3 (the cublas dll was not found because torch was imported after faster_whisper) and froze, holding `gpu.lock` and `.asr-lock`. With Affan's go I stopped only my own 6 processes and removed only the two lock dirs my run had created; the script no longer has a CPU fallback and imports torch first. The two traps are logged in `lanes/premiere/lab-notes.md` (30 Nov entry).
- Raw copies in `raw/` (4 used clips + `nickeh30_1465967462.mp4`, the audio reference for `who.py`); nothing downloaded; nothing moved. Our bin holds 10 imports; clip 2's v1 mezzanine is on disk and was never imported. Temp wavs on C: removed.
- Nothing committed. No git push.
