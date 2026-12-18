# RUN: downey-copied-hotel-worker (AW Short, "Downey Copied A HOTEL Worker 😂")

Brief: `BUILD-BRIEF.md` (8 locked rows; Affan: "Yes, build it", 16 Dec ~19:20 PKT). Shared rules:
`research/aw-mj-2026-12-14/BUILD-COMMON.md` (the brief wins). **Report to the hub only** (`local_3ae3a4cf`).

## ▶ STATUS 18 Dec 06:30 — v2 done and checked, sent to him; waiting for his review
- outputs/Downey Copied A HOTEL Worker v2.mov = X:/Claude Projects/Exports/ copy (sha256 5396c4a8…), 44.883 s / 2693 f, -14.1 LUFS / -1.6 dBTP.
- View copy (25 MiB, also the hub's phone copy): preview/Downey - v2.mp4. Real-speed busiest span: Exports/Downey v2 - busiest 4s real speed.mp4.
- QA: only flag = 'TO RECORD' (false: the energy measure picks up the previous word 'want'; onset ~21.05, caption 21.117).
- v2b added four caption-onset fixes (words_dch.py). Rebuild: build/render_v2.sh (full) / render_v2b.sh (captions only).
- Nothing written in Premiere. Still for his ear: 'guy' vs 'ghost' ~0:08; B&W edges mapped from his paused playhead.

## ▶ STATUS 18 Dec 05:20 — v2 rendering (his three notes on the preview)
- build/render_v2.sh (captions -> stageA -> topaz changed shots -> finish -> export -> qa), log renders/log_render_v2.txt.
- Output: outputs/Downey Copied A HOTEL Worker v2.mov, 44.883 s / 2693 f. v1 (48.63 s) stays for comparison; v1 build files: build/*.v1.json.
- Then: check flash, stray frames (cuts into S18, S20), wides framing, the 8 pause joins, caption table; motion_qa; phone copy; send him; report to hub.

## ▶ STATUS: resume here (18 Dec 2026, ~04:15): FULL EDIT, upscale running
Brief = `BRIEF.md`. Route: code-built .mov from his cut, no Premiere writes (his cut re-read 03:22 = identical).
Done: timeline (48.633 s, 2918 f), stage clip (tracked, soft follow; audio cut 35 ms later for m4a priming, verified -0.2 ms),
`renders/stageA.mov` (checked), `renders/mix.wav` (-14.1 LUFS), captions `renders/caps_capcut.mov`, Doom overlay.
Next: `build/topaz.py` (running) -> `build/run_finish.sh` -> `build/export_cta.py renders/finish.mp4 renders/mix.wav <out>` ->
`build/qa.py` + `build/motion_qa.py` (fix its frame list first) -> phone copy < 30 MiB, review copy to X:\Claude Projects\Exports\ -> report to hub.
Flags for the report: ear check "guy/ghost" (captioned "guy"); B&W edges mapped from his paused playhead (his second mark ends
19.817 = a picture cut; used 19.07, the end of his words); stage line starts at "perhaps"; flags replace a map.

### Earlier (raw cut, superseded)
## ▶ STATUS: resume here (17 Dec 2026, ~18:40 PKT)
**PLACED 18:23 in ABW12: sequence + bin "Downey Copied A HOTEL Worker - raw cut", 53.567 s, V1/A1 17, V2 3, 18
markers, UNSAVED, no export. His active sequence ("Dorka last Pup Cup - raw cut") and playhead restored, proven.
`verify.py` 0 mismatches; `premiere/READBACK.md`; `proof/cut_preview.mp4` (rebuilt from the read-back, never played),
`proof/cut_sheet.jpg`, `proof/row6_tail_sheet.jpg` (the fast changes there are the trailer's lightning flicker, not
flashes). Share A1: Kimmel 87.9 % (31.95 + 15.15 s), trailer 12.1 %. Re-read of the placed audio: `asr/readback.txt`.
**
**18:34: FIX PENDING.** Row 2's in point at mezz 61.0 cut off the "I" of "It's" (trace: onset 60.90-60.98; the full
re-read of the placed audio wrote "So crazy"). Plan is now 53.683 s (row 2 in 60.883, cutaway 2.2 s).
`premiere/run_window.py --replace` is running in the background and waits for 150 s idle: it proves the sequence still
equals `premiere/readback.tsv`, empties ONLY our sequence, places again (`readback.v1.tsv` = the first version).
After it: `verify.py`, `composite.py`, `asr_read.py` on `asr/readback_16k.wav`, `source_share.py`, then report
(`REPORT.md` is drafted) to the hub.

**~18:50: final report + corrected row-2 note SENT to the hub. Waiting on Affan: review, and his go if he wants the
scripted re-place (`run_window.py --replace`; with his explicit go the delivered-sequence guard must be lifted for
that one run). Nothing else is pending.**

**18:42: REPLACE BLOCKED (he was in "Dorka last Pup Cup - raw cut"): nothing written, the wait is over.** The sequence
equals the 18:23 read-back (re-read 18:42). Final = the 18:23 placement, 53.567 s; `REPORT.md` describes it and carries
the row-2 note; it goes to the hub. Do NOT re-place. `analysis/cut.json` + `premiere/plan.json` hold the FIXED version
(53.683 s), so `verify.py` against the placed read-back now shows mismatches by design; `proof/LOUDNESS.md` also shows
the fixed plan's trims (rows 5/7 +0.6/0.0; placed +0.7/+0.1). Row-2 hand note: use `REPORT.md`'s (it has the audio
Level keys: row 2's fade-in is keyed at media 61.000, so revealed frames are silent until those two keys move).

**18:40: hub guard added** (task restarted, log `premiere/replace.out` + `run_window.log`): right before the write, an
active "raw cut"/"full edit" sequence (or a moved playhead on ours) = `REPLACE BLOCKED`, nothing written. 18:37 he was
in "Dorka last Pup Cup - raw cut". **If blocked:** the sequence stays as the 18:23 placement (verified, `readback.v1.tsv`);
report that and give the note: row 2's head clips the "I" of "It's" -> ripple row 2's in 7 frames earlier (kA_v1
61.00 -> 60.88), then SLIP the V2 cutaway 7 frames earlier (source in 2.17 -> 2.05) and drag its tail out 7 frames
(stretching the tail alone shows the next shot: it ends on a camera cut); rows 5 and 7 peak -1.77 dBFS (0.03 over -1.8).
- Hub cleared YouTube ~17:50. Pulls landed, no bot page: `src/dl_a` (`ckBP` 8:58-10:40), `src/dl_b` (11:28-11:58),
  `src/dl_c/short.mp4`. **`heV0nTYJCKw` is Hemsworth + Evans at 720x1280: none of the rows, not used.**
- Times are in `analysis/make_cutjson.py` (WhisperX + faster-whisper + loudness; every edge re-read on its own with
  `analysis/slices_asr.py`). **Rows 2/3 joined** (middle reads the same on three passes; marker `MIDDLE KEPT` to drop
  it). Row 4 split at 3 camera cuts, row 7 at 2; `cont` = no fades at those joins. "this ghost speaking" heard for "guy".
- Levels: `proof/LOUDNESS.md` (rows 5 and 7 sit near -19 LUFS, held by the peak ceiling). Anchor:
  `proof/anchor_kimmel.jpg` (720p softer than the approved reference; a note). Order now: `make_cutjson.py` ->
  `level.py` -> `plan_cut.py` -> `premiere/run_window.py --check`, `--run` -> `verify.py`, re-transcribe,
  `flash_check.py`, report to the hub. Scripts in `premiere/` syntax-checked (place.jsx 20103 of 30000 chars).

**Earlier today (history):**
- Affan typed in this session, 17 Dec ~17:27 PKT, verbatim: **"place the gaddamn bits already"**. Sent to the hub
  with a request to probe YouTube now (queued: the hub was mid-turn). No copy of `ckBP_Wx-R-4` or `heV0nTYJCKw` was
  found on X: or in `E:\Bullshit Folder`. Asked Affan whether to place the Doom row alone meanwhile (not placed
  without a yes; `run_window.py` needs a row-6-only mode first).
- Hub's answer (17 Dec, after ~17:30): its own one-call `-F` probe was **refused by the auto-mode safety check**; it
  is not retrying or working around it and has put one permission question to Affan in the hub. **Keep holding: no
  YouTube call or probe from here** (that would be the refused action by another route). After the clear the order is
  mj celebs (r1 alone) first, then this job, one pull at a time. X / Instagram copies of the Kimmel segment: **no**
  (needs Affan's own yes; the hub raises it only if YouTube stays shut).
- Flag `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED`: cleared 17 Dec 00:18, re-set 00:23:24 (the
  mj-nobody-compares build got the bot page). **The hub owns the flag; only its "cleared" message restarts YouTube work.**
  No probe, and don't ask Affan to probe.
- Done: row 6 prepared (words, edges, two vertical clips, sheet, preview), `SEQUENCE-PLAN.md`, `captions/DRAFT.md`, and
  the **cut and placement scripts are ported into `analysis/` and `premiere/`** and dry-run offline (row 6 only:
  level, plan, place.jsx built, syntax OK; **no Premiere bridge call**). `analysis/cut.json` and `premiere/plan.json` are
  DRY versions; `run_window.py` refuses to place a DRY plan.
- Sent to the hub: the pull list and the row 6 question. Row 6 is decided: **"Keep both"** (below).

**When the hub says the flag is cleared** (every call through `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...`;
`-F` first, best HD, one stream, no subtitles; stop at the first bot page, 429 or 403; media in `src/`):
1. **First pull: ONE section only:** `ckBP_Wx-R-4` `*8:58-10:40` (rows 1-5 + the row 1 Comic-Con cutaway ~9:02).
2. **Only if it lands:** `ckBP_Wx-R-4` `*11:28-11:58` (rows 7-8; the hub OK'd the longer end), then
   `heV0nTYJCKw` whole (check only: does it carry rows 1-5, 7, 8 above 720p?).
3. 60 fps mezzanines `src/kA_m.mov`, `src/kB_m.mov` (720p kept, PCM 48 kHz) and a video-only copy `src/kA_v.mov`.
4. Word pass (gpu.lock, one ASR, RAM ≥ 2.5 GB, commit ≥ 5 GB): `analysis/asr_read.py`; edges with `analysis/env.py`,
   `analysis/tail.py`. Settle the row 2/3 conditional and "copped".
5. `analysis/anchor.py` (anchor test), contact sheets, child check, `analysis/faces.py` (kA, kB).
6. Fill `TIMES` + `FRAME` in `analysis/make_cutjson.py`, then: `make_cutjson.py` (no --dry) → `level.py` → `plan_cut.py`.
   Row 6 sound is already baked (`src/r6a_doom_v1.mov`, 0.0 dB); if Affan picks "second sentence only", set
   `ROW6 = 'second'`.
7. Premiere (lock): `premiere/run_window.py --check`, then `--run` (or `--run-new` if the project has no "Sequence 02").
   New sequence "Downey Copied A HOTEL Worker - raw cut" in a new bin; no save, no export.
8. `analysis/verify.py`, `source_share.py`, re-transcribe, `analysis/flash_check.py`, LUFS; report to the hub.

## Row 6, the trailer line (measured)
Source on disk: `projects/rdj-explains-doom-to-gwyneth/src_film/Wb8Tq_HD4E8/Wb8Tq_HD4E8.mkv` (3840x1608, 23.98 fps).
- **The line is not at 1:36-1:40.** It runs 1:24.4 to 1:39.9: "All of you" 84.5 · "have lived" 87.7 · "stolen lives"
  90.2 · "But now you must" 95.8 · "give them back" 98.8 (acoustic onsets from wav2vec2 alignment + spectrogram
  `proof/r6_spectro.jpg`; faster-whisper's starts are early and were not used).
- **Prepared, approved ("Keep both"), not placed:** five pieces, 6.467 s in all, plus two muted covers; Doom is in every frame,
  small and faint in the lightning bursts (`proof/r6_6d_strip.jpg`). Preview: `proof/r6_row_preview.mp4`. Table: `SEQUENCE-PLAN.md`;
  numbers: `analysis/r6_plan.json`; sheet: `proof/r6_row_sheet.jpg`; clips: `src/r6a_doom_m.mov`, `src/r6b_cover_m.mov`
  (script `analysis/make_r6_mezz.sh`, plan `analysis/r6_plan.py`).
- Joined audio re-transcribes: "All of you have lived stolen lives. But now you must give them back." −17.0 LUFS,
  peak −3.7 dBFS. Score: louder between phrases (about −16 dBFS) than on the words (about −19 dBFS); centre about 9 dB
  over side during the words (estimate). Not processed.

## Differences from the brief (so far)
1. **Row 6 is 6.47 s, not 4.0 s.** Both sentences are spread over about 16 s of trailer; the long score pauses are cut,
   which leaves **four joins inside the score**. Planned total about 49.7 s; trailer about 13 %.
2. **Row 6 picture is not only the mask close-up** (it lasts 1.04 s). Every frame is Doom: green hall (the trailer's own
   picture under "All of you"), from behind + chest-up as a cover, from behind at the lightning, mask profile, mask
   close-up.
3. **The mask close-up does not fit 9:16:** one static window on the nose; the far eye is cut off for part of the second.
4. The trailer's child shots (87.9-91.6, under pieces 6b/6c) sit on V1 **hidden under cover c6-1**; none shows.

## Row 6: decided
Affan (typed in the hub, relayed 17 Dec), verbatim: **"Keep both"**. Both sentences stay as prepared (5 pieces, 6.47 s,
four joins); `ROW6 = 'both'` in `analysis/make_cutjson.py`.

## Child check
Trailer shots near the line: a child at about 87.9-89.4 and a girl at 90.3-91.6 (film cast, official trailer), both
hidden. Kimmel footage: not pulled yet.

## Cost
Quote: about 2 % of the week for the whole raw cut (the brief aimed at 1.5 %; the long trailer line added work). Used
so far: orientation, row 6 and the three text files.
