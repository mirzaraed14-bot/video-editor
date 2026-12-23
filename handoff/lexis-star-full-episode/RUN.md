# The Lexis Star Show: full-episode camera-switched edit (paid client job)

## 2026-12-23 afternoon: V4, CLIENT FEEDBACK ROUND. CURRENT. Two files in `X:\Claude Projects\Exports\`:
`Lexis Star - Full Episode Jenelle Evans v4 (Uncensored).mov` and `... v4 (Clean).mov` (64,936 frames, 45:08, 4K, 23.976).
Built from v3 in nine sections with one encoder setting and joined without another encode: `build/enc.sh`, `bulk.sh`, `rest.sh`, `intro.sh`, `join.sh`, check `build/qa.py`.
Sections 03 and 07 come out of the encoder one frame late: use `03z`/`07z` (timestamps moved by one frame), else each join holds a frame.
- Intro recoloured to the brand sheet (black #111111, white, pink #F2BACF as accent only) with new cut-outs: `intro3/work/` hair4.py (hair), fixg.py (Jenelle clean-up), comp.py + shots.py (picture), frames `intro3/f4k`, clean version of shot H `intro3/f4kclean` ("A**").
- Theo split at 7:53 (v3 frames 11334 to 11471): `split/`. Name graphics and end screen: `gfx/` (host at frame 1240, guest at 1874, end screen from 64456, last 20 s).
- Clean sound: `clean/clean.py`, 25 beeps listed in `clean/windows.json`. Affan 23 Dec: "needs to be subtle not a loud ass sfx": 800 Hz, 15 dB under the voice, soft edges, room tone under it.
- **v5 (Clean), 23 Dec, Affan: censor platform names too, only a letter or two.** `Exports/Lexis Star - Full Episode Jenelle Evans v5 (Clean).mov` replaces v4 (Clean); Uncensored stays v4. Intro text ONLYF*NS (3 shots, `intro3/f4kclean`, comp.py CLEAN=1) + A**. Sound `clean/clean5.py` + `clean/plat.json` + `clean/early.json` (beeps on "sh" words start at the hiss, not the letter time) -> `cln5.npy`, 64 beeps: OnlyFans loses "fan", OF loses the F, The Hub loses "ub", plus porn / buttheads / sucks / freaking whole. Left in: "freak out" 19:24, sexy, topless, lingerie, weed. Build: `build/intro_d.sh`, `build/join5.sh d`.
- **v6 (both versions), 24 Dec, IN PROGRESS. Affan: "color correct it also to make it look more cinematic but a subtle CC not something crazy".** Look `cc/look.py` variant F: walls about 218 -> 190, skin brightness and hue kept, cooler blacks, soft vignette 14 %, the warm wide camera matched to the others (18 shots, `cc/wide.json`). Intro, name graphics and end screen untouched. Render `cc/render.sh` (one at a time: two fill the GPU memory and stall) -> `cc/seg`; join `cc/join6.sh u|d "<name>"`; then check, upload to the private folder, swap into the client's folder only on Affan's yes. Before/after: `cc/before-after.png`.
- Drive: client folder `Jenelle Evans` holds v4 (Uncensored), v5 (Clean) + the revised thumbnail (= `jenelle-evans-thumb-brand-mw v2.png`), checked signed out 23 Dec 23:27. v3 and the superseded v4 (Clean) are in `Jenelle Evans v4 - Affan review (private)`.
- Section headers must be identical (`01uh/01ch/04h/09h` = tags fixed without re-encoding), see `build/join.sh`.
- Left in on purpose, his call: buttheads 3:22, porn 11:15, sucks 19:06, freak 19:24, freaking 39:40.
- NOT in the Premiere sequence. Still open: plug talk move, episode audio about -26 LUFS.

## 2026-12-23: OFF-SHOW PART CUT FROM THE EXPORT (v3).
Affan exported the full episode himself (E:, Final Renders, `Lexis Star - Full Episode Jenelle Evans.mov`, 47:05) and asked for the off-show part to go.
Cut losslessly from that export with `work/ship/cut_export.py`: export 37:10.06 to 39:25.86 removed (3256 frames), join "...is two hours away." / "Okay, so tell me
a little bit about the plug." Result `X:\Claude Projects\Exports\Lexis Star - Full Episode Jenelle Evans v3.mov`, 44:49.5 (v2 clipped the word "away" at the join; v3 = v2 with 0.6 s of sound patched, `seam.py`, `patch.py`). Checks: `work/ship/check.py`, `lip.py`, `elst.py`.
Drive: `G:\My Drive\Jenelle Evans` (folder id 17iVNBHEUyTjW-zB3xz3FVBlUaWxrvNU6, already open to anyone with the link). NOT in the Premiere sequence: v2 there still has the part.
Still open: plug talk NOT moved to 30:11; episode audio still about -26 LUFS.

## 2026-12-22 afternoon: INTRO V2 DELIVERED (Affan's note: premium sound, no pauses, upbeat music).
`Lexis Star - Intro v2` in the Lexis Star bin, saved; copy before it in `backup/`. Details and how to change it: `intro/BRIEF.md`.
Master: `X:\Claude Projects\Exports\Lexis Star - Intro v2.1.mp4 (v2.1 = v2 + a flicker in Jenelle's hair fixed)`. Still open for Affan: plug-talk move as a separate sequence, episode audio +6 dB.

## 2026-12-22, later: REVIEW PASS on the intro and v2 (asked for by the Main Brain session).
**Nothing written to Premiere in this pass.** v2 is Affan's active sequence and he has edited it since delivery, so
house rules ask for his go before any write. Times below are v2 as it is now (old v2 time minus 33.8 s).
- Affan's own edits, keep them: v2 is now 577 clips, 46:21. New opening (first ~34 s trimmed), audio replaced with his
  enhanced MP3 (`Downloads/Music/Lexis Star - Full Episode v2-esv2-...mp3`, in-point 811 frames).
- Intro: passed. v2: first and last frame of all 577 clips viewed (`work/cuts_sheet/`), 31 splits and lines intact, no shot over 10 s, no
  same-camera jump cuts, no gaps. Sync: audio +5 ms constant, picture within 21 ms on 607 of 608 clips. The other one is his own
  guest cutaway at 0:01.4 (her mouth moves for about 0.7 s while Lexi talks).
- Loudness: episode -26.4 LUFS, peak -8.6 dBFS; intro -20.3. Recommended: +6 dB on the episode audio clip.
- OPEN, needs his yes: cut the off-show part (36:28 to 38:40, crew in shot 37:09 to 37:58) and move the plug talk (38:40 to 40:27)
  to 30:11. On camera the hosts ask the editor for this move. Result 44:07. Ready clip list: `work/cmp_ready.json` (V1/V2/V3 rows, audio pieces in
  `seg`); preview of the three joins: `outputs/plug-talk-joins-preview.mp4` (made by `work/preview.py`). On his yes: back up the project,
  clone v2, build in the clone, read back both.

## 2026-12-22 07:35: cold-open intro DELIVERED
`Lexis Star - Intro` in the Lexis Star bin (saved). State and how to change it: `intro/BRIEF.md`. Full Episode and v2 not touched by it.

## 2026-12-22 04:00: Premiere crashed, round two re-applied and SAVED
After the crash the project held the 19-split v2 (read back identical to that delivery). Re-applied with
`premiere/apply4.py`: 31 splits, man 130. Read back clean, 45 frames exported from Premiere looked right,
project saved (`premiere/save.js`). Project copies: `backup/ABW13.before-reapply.prproj`, `backup/ABW13.after-reapply.prproj`.
**Save after every write round from now on.** "NOT saved" below is out of date.

## v2 update (2026-12-22, second note): man at 130, 12 more split screens
**CURRENT.** `Lexis Star - Full Episode v2`: V1 581 pieces (580 cuts), 31 split screens, man framed at scale 130,
position 0.61,0.65 (chosen by Claude, he gave none; bottom laptop sticker clips). Wide stays 100 %.
Read back clean; NOT saved, not exported. The v2 section below is the state before this note.
Added splits: 03:01 11:11 13:45 16:02 18:27 20:39 25:14 27:52 35:41 36:53 42:21 45:31. Scripts: `work/more_splits.py`, `premiere/apply4.py`.

## v2 (2026-12-22): reaction cuts, split screens, 130 % framing
**STATUS: built in `Lexis Star - Full Episode v2` (Lexis Star bin), read back, waiting for Affan's review. Project NOT
saved, not exported, nothing committed.** The first sequence is unchanged.
- V1 587 pieces (586 cuts), 46:54.9. No shot longer than 9.9 s (42 of 503 host/guest close-ups run 8-10 s).
  Added: 133 listener close-ups in host/guest turns, 7 wide breaks, 7 listener close-ups in the man's shots.
- 19 split screens, host left / guest right: V1 host, V2 guest (Motion Crop Left 50.46), V3 `assets/split-line.png`.
  Starts: 01:35 04:18 05:52 07:55 09:51 12:31 14:50 17:26 19:39 22:24 24:22 26:46 29:00 30:55 32:54 34:23 39:24 41:19 43:58.
- Framing (Affan's own values from the 03:44 host and 03:54 guest clips): scale 130; host position
  0.506897,0.571078; guest 0.402069,0.514706. Splits: host 0.432,0.5954; guest 0.494,0.528. Wide and man stay 100 %.
- Checks: read-back 0 mismatches / 0 gaps, Motion values correct on every clip, A1 one clip, lip sync within +-20 ms,
  inserts checked as stills (not by playback), 8 frames exported from Premiere,
  split faces clear of the line (0 of 1577 face samples), no in/out marks on v2.
- Rebuild: `work/plan2.py` -> `work/add3.py` -> `work/build2.py` -> `premiere/batch2.py` (+`frames.js`), check `work/verify2.py`.
  `add3.py` appends to `v2_plan.json`: run it once per fresh `plan2.py`.

## ▶ STATUS: resume here (21 Dec 2026)

**BUILT and read back. Waiting for Affan's review. Nothing exported, nothing committed, project NOT saved by Claude.**

- Project `ABW13.prproj` → sequence **`Lexis Star - Full Episode`** (id `0c172d4e-0a45-4f4e-ad25-667f2d138fab`),
  3840x2160, 23.976. `Sequence 04` was not used (it is 60 fps).
- 46:54 (67491 frames), 265 shots (264 cuts) on V1, `Stereo Mix.wav` as one clip on A1, no other audio.
- Shots: wide 23 (1.8 min), host 103 (18.7 min), guest 106 (23.6 min), third man 33 (2.9 min). Shortest 1.96 s,
  median 7.5 s, longest 36.8 s.
- The `Lexis Star` bin now holds a sub-bin `Full Episode video only` with four video-only subclips that the
  timeline uses. Do not delete it.

## Ask (Affan, via the starting session)
One full-length sequence in the open ABW13 project. Stereo Mix is the only audio; four cameras cut to whoever speaks.
No captions, graphics, music, SFX, grade, zooms, transitions or content cuts. No export. Never play audio.
The CLAUDE.md graphics / SFX / style-catalog / max-effort steps do not apply.

## Sources (read in place, never modified)
`X:\Lexis Star Show\` C0830.mp4 = wide · C0830 2.mp4 = host close · C0626 2.mp4 = guest close · C0626.mp4 = man at laptop.
`C:\Users\affan\Downloads\Music\Stereo Mix.wav` (2900.23 s, 48k/24). All 3840x2160 23.976.

## Sync (camera_time = (mix_time + icpt) / (1 - slope))
| cam | icpt s | slope ppm |
|---|---|---|
| wide | -2.765 | -38.2 |
| host | -9.401 | -41.3 |
| guest | +2.850 | -40.6 |
| third | -5.545 | -43.0 |

Lip sync measured from Premiere's read-back, start/middle/end for every camera: all within ±18 ms (half a frame is 21 ms).

## Trim
Sequence frame 0 = mix frame 1361 (mix 56.77 s). Sequence time = mix time − 56.77 s.
Start: 56.8 s of set-up chatter removed. End: 28.5 s after the sign-off removed.

## Speaker check
Method: 1 s silent face strips of all three people against the transcript (small.en model), judged by eye, no sound.
- Pass 1, first cut: 96 random moments, about 4 wrong plus 1 crosstalk; 53 places where voice and mouth signals
  disagreed, about 5 wrong. 29 labels that changed on retraining were looked at, 5 applied. All fixes are in
  `work/overrides.json`.
- Pass 2, rebuilt cut, 56 fresh random moments from parts not already checked: **53 right, 1 wrong, 2 cannot tell**
  (`work/speaker_check.json`). The wrong one is fixed. Expect roughly 2 % wrong (up to about 5 % counting the
  two unclear ones) in the parts nobody looked at, mostly where people talk over each other.
- All 265 shots viewed on contact sheets. One stretch where a crew member blocked the wide, guest and man cameras
  (seq 38:18) was moved to the host camera.

## For Affan to decide (sequence time): nothing below was cut
| time | what |
|---|---|
| 29:56 | first mention of "the plug" |
| 37:04–38:43 | off-show: phone handed over, app being set up, crew walks in |
| 37:32–37:37 | "Musa cut this … I'm talking to my editor" |
| 37:57–38:05 | "Should we tell Musa to put this part …" |
| 38:44–39:17 | host asks the editor to move the plug talk earlier |
| 39:17–~41:00 | the plug talk to be placed where the plug is first mentioned (29:56) |

## Audio
Stereo Mix left as delivered: -22.6 LUFS integrated, LRA 6.9, true peak 0.0 dBFS (88 full-scale samples).

## Rebuild
`work/sync.py` → `transcript/words.json` → `work/faces.py`, `speakers.py`, `turns.py` → `work/cutlist.py`
(`work/overrides.json` = hand corrections, in mix times) → `premiere/create.js`, `pilot.js`, `batch.py FROM TO`,
`mix.js` → `work/verify.py` (read-back + lip sync). Every Premiere call goes through `premiere/run.py`
(idle gate + ACTIVE-WINDOW.lock). `audio/*.wav` are 16 kHz STEREO: average the channels before use.

## Intro (DOAC cold open): text stage, 22 Dec
- `INTRO-SEQUENCE.md` = the proposed lines. Nothing built in Premiere. Build only after Affan's OK; he offered a DOAC reference link.
- Exact transcript: `transcript/words_large.json` (large-v3). Picks: `work/intro_seq2.py` -> `work/intro_picks_v2.json`.
