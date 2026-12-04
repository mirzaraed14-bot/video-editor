# RUN: aw-buffett-tribute ("Buffett Still Called For Charlie 💔"), Abundance Wisdom Short, Warren Buffett tribute, STOP 1 raw cut

## ▶ STATUS: resume here
- **2 Dec 2026, 15:35 PKT. STOP 1 IS DONE AND DELIVERED; THE LIVE SEQUENCE IS NOW HIS RE-CUT, NOT MY BUILD.** What I built (window 14:11:42-14:11:52, 10 s, one `premiere.lock` window): sequence **"Buffett Still Called For Charlie - raw cut"** (id `1e180a42-ca01-450c-8d15-d1f362f72889`, bin "Buffett Charlie", 1080x1920 @ 60 fps), 17 V1/A1 pieces, 9 markers, 64.03 s (57.77 s without row 5), read back **PASS against the plan as built** (`premiere/READBACK-ran-1411.md`). His active sequence and playhead were restored with ticks identical; Sequence 02 untouched; sequences 88 -> 89.
- **Then HE re-cut it** (his decisions, never overwrite): live read-back 15:32:53 (`premiere/READBACK.md`, `premiere/readback-live-1532.tsv`) = **41.90 s**, **rows 3 and 4 DELETED** (question card beat + "one more day"), rows 2/5/6/7 trimmed, rows 8/9 re-framed (scale 153.25 / 69.25), **two V2 face clips = his overlay slots** (12.9333-15.0667 and 29.4833-31.1167, V1 empty under them). `ABW11.prproj` was last written at **15:19:08** (not known by whom; it is not a script of mine) and, gunzipped, it **contains the sequence** as it stood then. He keeps editing: re-read before relying on it.
- **15:33 (hub ruling, recorded): the shared-x fix is moot (rows 3-4 are deleted in the 15:19:08 save, which the hub reads as Affan's own edit); it ran once, touched no clip, marker or Motion value, and is disarmed. His 41.9 s cut is the base for STOP 2 (`stop2/STOP2-NOTES.md`). No more Premiere windows from this session.**
- **The planned rows 3/4 shared-x fix is CANCELLED** (my own defect: they were one continuous take with two different Motion x values, a 15.8 px step at the cut; moot now). Its window ran 15:32:46-15:32:59 and changed no clip, marker or Motion value (the clips it targets are gone; `fix_x.jsx` and `markcomments.js` failed to compile: a quoting defect in my generated files, nothing executed). The two small scripts that DID run switched his active sequence to the Buffett sequence for ~3 s and back; restored, playhead ticks identical (9817718400000). **`premiere/place_rows.json` and `place.jsx` now hold the UNAPPLIED shared x (0.5412)**; the as-built copies are in `premiere/ran-1411/`.
- **The one thing Affan does: Ctrl+S in ABW11** (he keeps editing; the file last written 15:19:08 already contains the sequence, anything after that is unsaved).
- **STOP 2 is running in its own session** [aw-buffett-stop2](#local_c4bd1b1c-0ffd-4251-8384-2b52330ca907) (started on his Tella `affans-video-5cmmbw0n`, Sonnet xhigh, Fable advisor): it reads his live timeline first and builds a code-built STOP 2 .mov under `stop2/`; ABW11 stays read-only for it.
- Weekly meter (account-wide): **34 % at the start, 37 % at the end** (resets in 4d 15h; Fable 0 %).
- Not done by design at STOP 1: captions, cards, labels, split, grade, zoom, transitions, SFX, music, title, export.

## The cut (STOP 1), PTS = archive seconds of the CNBC source
| piece | beat | source | in PTS | out PTS | s | framing |
|---|---|---|---|---|---|---|
| 2a | B1-2 | 2024 morning, wide two-shot | 2337.850 | 2342.367 | 4.52 | fill-height, Buffett (left) |
| 2b | B1-2 | same | 2350.783 | 2357.600 | 6.82 | fill-height, Buffett |
| 3 | B3 | 2024 morning | 4981.500 | 4984.533 | 3.03 | fill-height, Buffett single |
| 4 | B4 | same (continuous with 3: a through-edge) | 4984.533 | 4988.233 | 3.70 | same |
| 5a-5c | B5 (OPTIONAL) | | 5120.600-5124.033, 5125.017-5125.983, 5126.533-5128.400 | | 6.27 | same |
| 6a-6b | B6 | | 5130.500-5136.383, 5136.833-5139.900 | | 8.95 | same |
| 7a-7f | B7 | | 5382.500 → 5407.450, five pauses removed | | 21.15 | same |
| 8 | B8 | cnbc.com report | 8.050 | 14.133 | 6.08 | full width 1080x608, centred |
| 9 | B9 | 2023 reel | 35.900 | 39.400 | 3.50 | full width, centred |

## Decided without Affan
1. **Pause rule:** inside a row, a pause ≥ 0.60 s between active-sound runs is cut to 0.30 s (0.15 s of floor kept each side). 8 pauses, **5.77 s removed in total** (row 5: 1.53 s, row 6: 0.44 s, row 7: 3.80 s). Pauses < 0.60 s stay. Every removed region is floor-level (speech band ≤ −39 dB vs speech peaks −12 to −20 dB; `premiere/plan.json` `removed_pause_checks`): a breath at most, never a word.
2. **Row 3 runs straight into row 4 (one continuous take, split by a through-edge only).** Picture: Buffett alone, mouth closed and smiling 4981.2-4982.95; at 4983.0-4983.6 his mouth is open on a **non-word "uh/mm"** (voiced, speech level, ASR hears no word) that I LEFT IN; at 4984.55 "Well". The boy never appears in the pull (it starts at 4973.97, his voice ended 4972.9; no shot change anywhere in 4974-4990).
3. **Row 7 tail INCLUDED** ("Because why wait until the last day."): large-v3 and medium.en on my pull and CNBC's transcript all hear "because"; forced alignment puts "because" in the 0.42 s run 5405.10-5405.52 (score 0.46), then a 0.46 s pause, then "why wait until the last day" 5406.01-5407.13. The research's "That's why I wait/waited" came from a different pull's medium model. Out edge 5407.45 (floor); "and don't bother with the others" is OUT.
4. **Row 2 ends after the laughter, at 2357.60** (the room's quiet gap), not at 2356.95 right after "again": the cut falls in true silence, costs 0.65 s.
5. **Row 9 span = reel 35.90-39.40**, both men in the two-shot, no speech (applause + laughter −25 dB); full width (their faces are ~880 px apart, wider than the 607 px fill-height window). Crossfade to Becky Quick is at ~41.4: well clear.
6. **Levels:** one review gain per source context, measured on speech only (see `proof/LOUDNESS.md`); **loudness wins over the −1.8 dBFS peak guard**, overs counted and reported (Caine's rule). Row 8 and row 9 matched to Buffett by meter (row 9 = the gain that brings the reel's own Buffett speech to −17 LUFS, so the applause keeps its original proportion).
7. **Framing:** one static Motion per row (median face centre of that row), 9:16 window = full source height (Scale 177.78 %) for rows 2-7; rows 8-9 Scale 56.25 % centred. **Exception PLANNED BUT NEVER APPLIED: rows 3 and 4 were to share ONE x (face cx 935, Position x 0.5412; the live build kept 0.5333 / 0.5479)** because the cut between them is a through-edge (same source frame on both sides): with per-row centring (939.8 / 930.9) the whole picture would have stepped 15.8 px in one frame. Jump cuts (2a/2b: 31 px, 5/6: 3.8 px, and every pause-tightened piece boundary inside a row, which shares its row's x) keep per-row centring so the head stays steady across them.

## Findings worth keeping (lab-notes candidates; the hub is the only writer of lab-notes/LESSONS)
- **`ffmpeg -ss` input seeking on these `.ts` pulls DRIFTS** (frames up to ~2.7 s late by +20 s into a 40 s pull). Picture checks, proof frames and face detection must decode BY INDEX (`select=eq(n,K)` with K from the ffprobe pts list): `analysis/lib.frames_at`. Everything in this run uses that.
- The research's picture timings for row 2 were off for the same reason: the wide two-shot is **2346.911-2360.291**, Abel's close-up is **2343.708-2346.911** (3.2 s, for the STOP 2 split), and the wide shot before it runs **2335.066-2343.708**.
- PTS = archive seconds and video + audio of one pull share ONE clock (the aligned speech lands where the brief's timecodes imply).

## Words heard per row (my own pulls; ASR large-v3 + medium.en + wav2vec2 forced alignment)
- Row 2: "Charlie?" / "Oh, Charlie. I'm so used to **that**." (large-v3 and medium.en on my pull; CNBC transcript + research medium say "it") / laughter / "I had actually checked myself a couple times already, but I'll slip again." (medium.en also invents a repeated "Charlie, I'm so used to that." inside the claps at 2349.2-2350.8: it is NOT in the audio, excluded.)
- Row 3: no speech (a non-word "uh/mm" at 4983.2-4983.5). Row 4: "Well, it's kind of interesting because, in effect, I did have one more day." (then, uncut, "I mean, it wasn't a full day…": out edge 4988.233 is in the 0.13 s dip before "I mean".)
- Row 5: "But we never had any doubts about the other person, period."
- Row 6: "And so, if I'd have had another day with him, we'd probably have done the same thing we were doing (in) the earlier days. And we wouldn't have wanted to know that we only had one day." **Disputed (1):** "(in)" before "the earlier days" at 5134.95: an indistinct 40 ms sound, large-v3 hears none, medium.en hears "in" (p 0.56); **disputed (2):** large-v3 hears "wanted another. We only had one day"; medium.en and CNBC's reading give "wanted to know that we only had one day". Used: "to know that".
- Row 7: "What you should probably ask yourself is that, who do you feel that you'd want to start spending the last day of your life with, and then figure out a way to start meeting them tomorrow, and meet them as often as you can. Because why wait until the last day." **Disputed:** medium.en hears "meeting him … or tomorrow … meet him" against large-v3 + CNBC "meeting them tomorrow … meet them".
- Row 8: "Warren Buffett, the chairman emeritus of Berkshire Hathaway, passed away peacefully today at the age of 96." (Becky Quick, the broadcast's own "today" kept.)
- Row 9: no speech.

## A/V sync table per CNBC beat (full evidence: `proof/AVSYNC.md`)
Every CNBC pull keeps its own timestamps (`-copyts`); video and audio of one pull sit on ONE archive clock, each mezzanine is built by PTS on both streams, its audio lag against the pull is **0 samples** (`proof/MEZZ-VERIFY.md`), and all pulls and mezzanines decode with **0 errors**. What I could NOT do is prove it from the mouth to within one frame, so no beat below says PASS.

| beat | pull | evidence | verdict |
|---|---|---|---|
| 2 slip (rows 2a, 2b) | a_slip | one PTS clock; wide shot, Buffett's face is ~90 px: the mouth cannot be resolved | PTS-aligned, **not proven by mouth** |
| 3 listening | b_oneday | one PTS clock; no speech; a non-word uh/mm at 4983.2-4983.5, his mouth is open 4983.00-4983.60 (by eye, `raw/mouth_4983.jpg`) | PTS-aligned, **not frame-resolved** (mouth-opening leads the sound by up to ~0.2 s) |
| 4 | b_oneday | one PTS clock; only 1 onset event, 0 usable | PTS-aligned, **not proven by mouth** |
| 5-6 | c_nodoubts | 5 usable mouth/voice onset events, median lag +54 ms, 95 % interval -61 to +204 ms | PTS-aligned, **not proven by mouth** (interval wider than +-1 frame) |
| 7 | d_lesson | 8 usable events, median -13 ms, 95 % interval -222 to +109 ms | PTS-aligned, **not proven by mouth** |
| 8 Becky Quick | e_news | 3 onset events, 0 usable | PTS-aligned, **not proven by mouth** |
| 9 together | f_reel | nobody speaks (applause) | PTS-aligned; nothing to lip-sync |

Global mouth-vs-voice cross-correlations (information only, syllable-rate periodicity makes them ambiguous): beat 4 +50 ms, beat 5-6 -90 ms, beat 7 -100 ms, beat 8 -30 ms, r 0.33-0.48. The picture is the CNBC archive's own, the cut is by PTS: a lip-sync check by eye on the first Premiere playback is still worth ten seconds.

## Silent re-read of the assembled cut (`proof/REREAD.md`)
The 17 mezzanine pieces joined exactly as planned (butt-joined, no gain) + a gapped copy, read by medium.en (large-v3 skipped: he was working in Premiere). **Every expected word is there** except two that medium.en drops: row 6 "And" (the in-edge is 0.23 s before the word, not clipped) and row 6 "in" ("doing in the earlier days": indistinct 40 ms; large-v3 hears no "in", medium.en hears it at p 0.56: **disputed whether it is there**, audio untouched). Excluded and listed: row 2 "Oh" spoken under laughter; row 9 (no speech): no words returned. Row 8 reads "Warren Buffett, the chairman emeritus of Berkshire Hathaway, passed away peacefully today at the age of 96."

## Proof files
`proof/SPANS.jpg` (first + last frame of every span, 34 frames, exact decode by index), `proof/frames/` (the same, full size), `proof/BOY-CHECK.md` (rows 3+4: 203 frames, exactly 1 face each, x 896-1004, no shot change: the boy never appears), `proof/MEZZ-VERIFY.md`, `proof/LOUDNESS.md`, `proof/AVSYNC.md`, `proof/REREAD.md`.

## Re-running the checker (WARNING)
Plain `python -I premiere/verify_readback.py` checks the LIVE read-back against the plan and will overwrite `premiere/READBACK.md` with a FAIL (he re-cut the sequence). To reproduce the PASS of the build: `VR_SNAPSHOT=ran-1411 python -I premiere/verify_readback.py` (writes `premiere/READBACK-ran-1411.md`). `analysis/assemble.py` + `analysis/reread.py` rebuild the silent re-read.

## Premiere windows (all under `premiere.lock`, his sequence + playhead restored and proved each time)
1. **14:11:35-14:11:52, create + place** (`run_window.log`): idle gate 186 s, commit headroom 6.8 GB, dialog-watch via pid file; cloned his Sequence 02 (no setSettings needed), emptied its 26 clips, bin "Buffett Charlie", imported the six mezzanines, `overwriteClip` onto V1/A1, Motion + A1 Level per piece, 9 markers. Read back **PASS vs the plan as built** (`premiere/READBACK-ran-1411.md`): V1 17 / A1 17, V2-V3 and A2-A4 empty, every piece within 2 ms (start, duration, mezzanine in-point), butt-joined, A1 spans/files = V1, END marker 64.0333 s, last clip ends 64.0334 s. ("mz out" in that file = in-point + (end - start): the DOM outPoint reads STALE after an `.end` pin, lab-notes 2026-10-20.) Marker COMMENTS were written by the script and are **not read back** (the 15:32 read-back script never compiled). Defect I found in review: rows 3/4 got different Motion x (15.8 px step); moot after his re-cut.
2. **15:32:46-15:32:59, fix window** (`FIX` lines in `run_window.log`): nothing changed (see status). It also took the live read-back used for `READBACK.md`.
- Everything is released: `premiere.lock` is not mine now, no dialog-watch process (pid files gone), `projects/.asr-lock` removed. Nothing was saved, exported, closed or restarted; no `mcp__premiere-pro__*` tool was used.
- Lab-note candidates (hub writes them): (a) heredoc/tool layers can strip backslashes from generated ExtendScript: check generated `.jsx` with `node --check` BEFORE a Premiere window (a compile failure inside a lock window wastes the idle gate wait: this one waited 45 min for a 160 s idle gap); (b) after a raw-cut hand-off he re-cuts the sequence at once, so any follow-up Premiere write must first read the live timeline by name.
