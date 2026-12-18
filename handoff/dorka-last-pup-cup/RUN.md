# RUN: dorka-last-pup-cup (AW Short, "Bomb Dog's Last Pup Cup 💔", out-of-niche TEST)

## ▶ STATUS (17 Dec): v6 in Exports = v4's picture with CLEAN SOUND (his typed ask: no background music, no echo, only the speaker + SFX). v4 is still what sits in Final Renders; v6 goes there only on his word.
- **Deliverable:** `X:\Claude Projects\Exports\Bomb Dogs Last Pup Cup - review v6.mov`, sha256 5662694ff23626c2c3a7e544a799a8ad08e167e8e018cfb3499b8aadde10947b. Video copied from v4 (2663/2663 frame hashes identical); audio -14.1 LUFS, -1.6 dBTP, lag 0 vs v4. The v5 file beside it is superseded (stray noise at 43.3 s, hollow "Oh"); never reported.
- **How:** `workflows/vocal-stem.py` (htdemucs) on `renders/dialogue.wav`, voice stem used for The Dodo pieces c6-c10 only (the one music bed) -> `proof/v5audio/composite.py` -> `workflows/speech-clean.py` (DeepFilterNet3) -> `proof/v5audio/relevel.py`
  (per-piece level back; "okay" +4.8 / "Oh" +4.4 dB; part of the pre-clean sound blended into "Oh" 60 % and "Dorka" 40 %; speech track silent after 42.23 s) -> `renders/dialogue_clean.wav` -> `python build/mix.py renders/mix_clean_v6.wav renders/dialogue_clean.wav`
  (new optional 2nd argument; original script in `proof/v5audio/mix.py.orig`; the default path still gives v4's audio md5 a1871605...; same SFX cue list) -> ffmpeg mux.
- **Checks (all saved in `proof/v5audio/checks_v6.txt`):** music stem in the Dodo pieces -23..-24 -> -49..-52 dBFS; echo tail 100-300 ms after a word (relative to the word) car pieces -11.9 -> -24.8 and -9.2 -> -27.7 dB (Dodo has too few pauses to measure); no sound between words lost (`nonword.py`);
  `get@26.27` reads -19 dB because no word is there (the stamp sits on noise, ASR hears "get" at 25.9 s in both). ASR (medium.en CPU): "Dorka" misheard in both ("norka"/"norca"), the soft "Oh" at 40.7 s is not picked up (weak in v4 too, p 0.29), "look at" now reads right.
- **What he will notice:** gaps between lines are fully dry, and 42.2 s to the end is silent (it was only car noise under the wordless close-up). Nobody has listened yet.

## (previous status) FINAL (v4 in Final Renders). No more renders; stand down.
- Affan approved v4 ("put pup cup v4 in final renders", relayed by the hub); the hub copied it to Final Renders. I did not see that folder from this session, so the copy was not checked here: the file to match is sha256 d73996b3c9b69e68733e1119c575155fba1a34b40b842d7e4da65e84dfe05d57.
- Superseded: the review v3 file in Exports (v3b content, still has the opening jitter) and v2. Nothing is queued on the GPU.

### (v4 build notes, 16 Dec 2026 03:30 machine clock) v4 DELIVERED as a review copy; it replaces v3 (v3 did NOT fix his opening jitter). v2 stays in Exports untouched
- **Deliverable:** `X:\Claude Projects\Exports\Bomb Dogs Last Pup Cup - review v4.mov` = `outputs/Bomb Dogs Last Pup Cup - review v4.mov`, sha256 d73996b3c9b69e68733e1119c575155fba1a34b40b842d7e4da65e84dfe05d57,
  1080x1920, 60 fps, 2663 frames, audio md5 a1871605d41265609caecd717bf39961 (= v2), `build/qa.py` PASS (`logs/qa4.log`). Before/after clip: `Exports/... - v2 vs v4 (left v2, right v4).mp4`. The v3 file in Exports is superseded (hub told to hold it).
- **Why v4 (found by measuring the finished v3 file, not the lock path):** (1) the opening face still stepped like v2: the source LA has every 3rd container frame duplicated and its unique frames cover 2,1,2,1 CONTENT frames, so linear blending in container time
  gives 2 fast + 4 slow output frames (period 6). Fix: `build/stage_a.py` `_content_pos()` interpolates in CONTENT time (prints "dedup content time: regular 1,2 gaps"; `dedup_container` in a shot restores the old behaviour). (2) a -72 px eye-height step at the S03>S04 joint (frame 348): `shift_ramp`
  (stage_a.py) moves S03's tail -37.5 px and S04's head +37.5 px (cosine, 45 frames); `make_timeline.py` sets it on S03/S04.
- **Build:** `build/redo4.sh` -> one gpuq hold (`build/redo4_hold.sh`: stage A S01/S03/S04, phase gate, Topaz S01/S03/S04, concat, finish chunks 0 and 500) -> export. Only frames 0-667 differ from v3b (S02/S05 only by encoder noise, PSNR min 43.0 dB). Old parts kept: `renders/stageA_parts/*.v3b.mov`, `renders/topaz_v3b/`, `renders/finish_v3b.mp4`.
- **Measured on the FINISHED v4 (v2 | v3b | v4):** S01 face jerk (2nd diff rms x,y) 1.91,1.35 | 1.77,0.87 | 0.71,0.79; rms shift/frame x 2.38 | 2.23 | 1.80; dx power below 5 Hz 57 % | 56 % | 89 %. S04 jerk (v3b | v4) 1.46,0.93 | 0.73,0.57.
  S03>S04 joint (v3b | v4): dy -74.9 px | +8.0 px, size +3.8 % | +3.8 % (PASS). S10>S11 PASS. Letterbox gate worst 1.7 % PASS. Audio md5 and every frame after 667 bit-identical to v3b.
- **Residual (honest):** the whole-frame pixel-difference cadence in S01/S04 still shows a milder period-6 pattern (phase max/min 1.40 on S01 vs 2.2+ before) while the head-shift series is smooth. The ghost scan flags frame 476 (7.93 s): looked at 1:1, a clean speech frame, false positive. The caption smear at 37.4 s is the caption animation (identical in v2).
- **Lessons (lab-notes candidates):** a face-motion fix is proven only by the face series measured on the FINISHED file (`proof/v3work/resid.py` + `jit/spec.py`), never by the lock-path numbers; a darkness gate needs grain on its test frames; `ffmpeg -ss f/60+0.004` returns frame f+1.

## (previous status, written before v4) v3 DELIVERED as a review copy (fixes to his review of v2); v2 stays in Exports untouched
- **Deliverable:** `X:\Claude Projects\Exports\Bomb Dogs Last Pup Cup - review v3.mov` = `outputs/Bomb Dogs Last Pup Cup - review v3b.mov`, sha256 5b31ceb5d9616e742b5700ca93945fc6c1fa650a1e684ed6695eddedab10c04f,
  1080x1920, 60 fps, 2663 frames, audio md5 a1871605d41265609caecd717bf39961 (= v2), -14.0 LUFS, -1.6 dBTP, `build/qa.py` PASS (`logs/qa3b.log`). Before/after clip in Exports: `... - v2 vs v3 (left v2, right v3).mp4`.
  `outputs/... review v3.mov` (sha 7199c133...) is the FIRST v3 build: superseded (its S10/S11 letterbox bottoms failed the gate), never copied to Exports.
- **How it was built (16 Dec, one gpuq hold at the hub's request):** `proof/v3work/lbtest.py` is a launcher (the real test = `lbtest_real.py`) that runs the letterbox test, then `build/redo3_merged_tail.sh`
  (`build/autopick_lb.py` -> `build/lb_pick.json` -> `make_timeline.py` -> Topaz S03/S04 -> concat -> all 6 finish chunks). Pick: vignette-free twin (`twin_novig`), opacity 0.80, lift 0 (test worst 8.1 %).
- **Finished-file letterbox gate failed on S10/S11 bottoms (21-42 % below 12/255; the test had no grain):** `make_timeline.py` now sets `twin_lift` 0.12 on S10/S11 only; `build/redo3b.sh` re-rendered chunks 1000:1500 and 1500:2000
  (`ONLY="1000 1500"`), re-exported -> v3b. Gate on v3b: worst 1.7 % PASS (`logs/lbgate_v3b.txt`, stills `proof/v3work/lbgate_v3b_S*.jpg`). 208 frames (1319-1526) differ from the first build by design; 69 frames before them (1250-1318) differ only by encoder lookahead (PSNR >= 48.6 dB).
- **Lesson (lab-notes candidate):** a darkness gate measured on rendered frames WITHOUT grain/encode passes too easily: measure on the finished file, or add the grain to the test frames.
- **Earlier claim retracted:** the first joint-table numbers ("S03>S04 0.4 px / 0.5 %") came from an off-by-one seek (`-ss f/60+0.004` returns frame f+1; use `-0.004`) and were wrong. Properly measured on v2: S03>S04 dy +10.6 px, size -17.7 %; S10>S11 dy +8.2 px, size -7.8 % (Dodo, tiny face, not corrected).
- **Rules still in force:** v2 and the Exports v2 copy are never overwritten; his Premiere untouched; reports go to the hub.

## (v3 build notes, written while it was in progress) (15 Dec 2026 23:30 machine clock)
- **His review of v2 (typed):** face jittery in the opening (the "today's last visit" part), artifacts at the end, one or two frames of another overlay when he turns to the dog (middle-to-end), grade "a little bit more rich", not sharper/whiter/noisier.
- **Causes found and fixes (all in `build/`, v2 copies in `proof/v3work/backup_v2/`):**
  1. Opening jitter: LA's first ~35 s is 20 fps with every 3rd frame a duplicate (33 %), so the head lock (every frame) moved the picture in pairs. Fix: `dedup=True` on S01/S03/S04 (rebuild the duplicates from the unique frames by flow) + `lock_calm`. Lock-path jerk rms 0.13-0.26 px/f² vs 1.0-1.1.
  2. Dog turn: S14 started with 3 frames of the previous camera (v2 frames 1736-1738), fix `floor_src`; a flow-blended ghost at 30.65 s (frame 1839) across LA's own cut, fix `cut_after` 1343 (+1293/1401/1473).
  3. End artifacts: Horn-Schunck flow failing on camera whips (v2 frames 2253-2255, 2376-2378) came from stage A. Fix: a flow guard in `stage_a.py interp_frame` (median |flow| > 20 or p90 > 60: nearest real frame instead of a blend). Stage A re-rendered for S01/S03/S04/S14/S16/S17, Topaz re-run on them.
  4. Grade: `build/rich_grade.py` (luma S-curve contrast 0.15, vibrance saturation 0.18, highlight fade 0.55-0.88, NO sharpening) inserted in `finish.py` after warmth, before grain. Sharpen chain unchanged.
  5. Hub gates added: letterbox twin per band (S07/S08 2.938, S09-S11 2.291, blur 26) and its measured darkness (`proof/v3work/lbtest.py`, per-shot `twin_opacity`); per-joint head-size ramp S03>S04 (`scale_ramp`, cosine 45 frames, half each side).
- **Chain:** `build/redo3_chain2.sh` (stage A S03/S04 with the ramp -> Topaz S03/S04 -> `build/redo3_finish.sh`: finish chunks through gpuq, RESUME markers `renders/chunks/v3_*.ok`). Then `build/export_cta.py renders/finish.mp4 renders/mix.wav "outputs/Bomb Dogs Last Pup Cup - review v3.mov"`, `build/qa.py`, `bash proof/v3work/verify_v3.sh`, `bash proof/v3work/ab_clip.sh`, `bash win/deliver.sh ...`.
- **Rules:** v2 and the Exports copy are never overwritten; v3 goes out as a new name; his Premiere untouched; report to the hub.

## (v2 status, still true for the delivered copy) (15 Dec 2026 16:23 machine clock, THE FULL EDIT IS BUILT, QA'd and DELIVERED as a review copy)
- **Deliverable:** `outputs/Bomb Dogs Last Pup Cup - review v2.mov` = `X:\Claude Projects\Exports\Bomb Dogs Last Pup Cup - review.mov` (sha256 2f30ac1f...d762,
  audio md5 a1871605d41265609caecd717bf39961). 1080x1920, 60 fps, 2663 frames = 44.383 s, H.264 ~71 Mb/s, PCM 24-bit 48 kHz, -14.0 LUFS, -1.6 dBTP.
  `build/qa.py` PASS (`logs/qa2.log`, sheets `proof/qa/`), `build/qa_extra.py` run (ramp: 0 repeated frames, 0 judder spikes; letterbox rows are never black).
  `outputs/... review v1.mov` is the first internal pass (captions across Dorka's face in C1 and the ending), superseded, never delivered.
- **His go (typed in the run session):** the Tella walkthrough + "start the build". Brief `BRIEF.md` (N1-N12), creative pass `CATALOG-PASS.md`, open calls `DELIVERY.md`.
- **His Premiere was never touched:** read-only read-backs 12:20, 12:38, 13:42, 16:21 (`premiere/readback_*.tsv`): our sequence's key columns identical every time.
  Code-built render only; nothing saved or exported in Premiere.
- **Not done / his call (see DELIVERY.md):** the picture lift in C1 (Y 882 -> 682) and the ending (DK2, Y 750) beyond his 78 px; both CTA pills on a grief Short;
  Dodo letterbox crop; ending audio unstretched; rule 1 margin thin (our render pw8AGnc1ulk 74.3 %, Dodo 25.7 %).
- **To rebuild a part:** edit `build/make_timeline.py`, then ONE lock hold with `bash win/gpu_lock_run.sh "<what>" bash build/redo_gpu.sh` (centers -> stage A -> Topaz
  `--only` the changed shots -> `ONLY="<chunk starts>" win/finish_chunks.sh`), then `build/export_cta.py renders/finish.mp4 renders/mix.wav outputs/<name>.mov` and `build/qa.py`.
- **Cost:** quoted 3-5 % of the weekly cap (about $65-110), mostly GPU time, no subagents; advisor called once.

## (superseded) STATUS 14 Dec 2026 19:47 PKT, RAW CUT DONE
- Sequence **"Dorka last Pup Cup - raw cut"** in ABW12, 53.50 s (3210 frames, 60 fps): V1+A1 16 clips (rows 1-9), V2 7 muted
  cutaways, V3 end text, 7 markers. Read-back = plan, no mismatches (`premiere/READBACK.md`). **Project NOT saved, nothing exported.**
- Brief = `research/aw-dog-2026-12-14/BUILD-BRIEF.md`. Not done in this pass: captions, grade, Topaz, head lock, SFX, music, CTA.
- Do not rebuild over it: he may be working in it now.

## Checks (on the read-back)
- Shares: pw8AGnc1ulk 64.3 % (45.4 + 18.9), The Dodo 22.6 %, xfP-gNw7i48 13.0 %.
- Audio: -17.07 LUFS, peak -1.80 dBFS; re-transcribed, every line present. One static gain per source (`proof/LOUDNESS.md`).
  Last-day audio = format 234-19, en-US original.
- Music: soft bed under The Dodo's narration (kept); none on his last-day audio.
- Picture: no subtitle fragments on Dodo crops; `analysis/flash_check.py` 2 flags: C3 at 59.333 (two identical frames) and 3b's
  first frame (hidden under C3b). Row 9 ends on her close-up, no end card.

## Differences from the brief
1. His title "Saying goodbye to my soul dog" is burned into the last-day picture until source 8.35 s: it shows over the hook.
2. Edges: 2a out 7.52 (7.45 clips "has"); 2d out 24.90 (24.40 cuts "or so"); 5 out 7.05, on his own picture cut (7.10 flashes).
3. Row 3 = two clips (3a/3b, shot change), each with a keyframed follow pan (the dog crosses the frame).
4. C3b added: 3b's picture is a blurred camera whip. It shows Dorka sniffing a hillside (same Dodo video).
5. C4 added over row 4: the selfie can't hold his face and Dorka in 9:16. C4 = him on the couch with his guitar, her head on him.
6. Dodo phone clips are about 1296 px wide, not 608. Rows 3a/3b are 2.23x, the two cutaways 1.78x: soft.
7. C3 starts at source 59.30 and C6 holds to 44.80 (on his picture cuts, no slivers).
8. Row 6: he is out of frame for the first 1.8 s before C6 (Dorka in the back), and the source itself cuts to her close-up at
   46.73 under "This is our last time together" (the same shot as C1), not to him.
9. ASR hears "Oh, I love you so much" (8c); the brief says "we love you". For his ear.
10. Row 2d keeps a 1.1 s pause ("for the ... last"): optional tighten.

## Cost
Quoted at the start: about 0.5-1 % of the weekly cap (about $10-22). No advisor calls, no subagents. Actual not measured.

## Sources
| Key | Video | Section pulled (source time) |
|---|---|---|
| lastday_a / lastday_b | pw8AGnc1ulk "A big piece of my heart went with her 💔" (Dorka and Monte), video 270 1080x1920, audio 234-19 | 00:00-01:20 / 01:40-02:58 |
| dodo | 6AxeLmhfDK0 The Dodo (2021), 1920x1080 29.97 | 00:15-01:10 |
| tumor | xfP-gNw7i48 "Dorka had a tumor 🥲" (Dorka and Monte), 1080x1920 60 | whole |

End-text date source (research session): his IG bio "Dorka 12/11/2026 💔"; no spoken source exists.

## Files and lessons
`analysis/cut.json` -> `analysis/plan_cut.py` -> `premiere/plan.json` -> `premiere/build_place.py` -> `premiere/run_window.py`.
WhisperX ran per file (`analysis/asr_read.py`, same large-v3 + wav2vec2 engine as transcribe.sh), under gpu.lock.
Both are in `lanes/premiere/lab-notes.md` (2026-12-14, appended, not committed):
- A 29.97 source in a 60 fps sequence: `setInPoint` floors to the source frame, then to the 1/60 grid, so the in can land one
  sequence frame before a shot cut. `plan_cut.py` `snap_src` models it.
- The "Import Files" box hung at 0 % on the first large PCM .mov of a window; importing that one file alone worked
  (`premiere/import_one.py`, which cancels the box with a posted WM_CLOSE if it stays).
