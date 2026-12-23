# RUN — Tucker "The Internet's Dog Is Gone" (AW)

## ▶ STATUS (2026-12-20 ~08:10): FULL EDIT v1 BUILT. Waiting on Affan's review.
- Master: `X:\Claude Projects\Exports\tucker-internet-dog-gone-full-edit-v1.mp4` (1080x1920, 60 fps, 46.93 s, H.264 CRF 13, -16.8 LUFS, peak -1.6). Review copy (22 MiB): `...-v1-review.mp4`. Not in Final Renders (needs his OK).
- Built in code from HIS edited sequence (readback 2026-12-20 07:39, premiere/readback.tsv, read-only: nothing written to Premiere): `python -I full/build_full.py shots|lb|mix|final`, captions `full/captions.py`. Re-runnable.
- His cuts kept as-is: "Tucker's gone" hook first, "Going forward" line dropped, cut after "but it's not", shots re-ordered.
- Notes done: grayscale UPD cover (2.33-4.87) + PUP "we're coming for you" memory (8.88-13.53); two clean letterbox Tucker overlays with a cross-fade over "most popular dog" (CST 2.2 s + 6.4 s, 4.87-8.88); FM overlay ends at "saved my life" (16.9); better puppy (PUP 2:25, letterbox) replaces the old one (21.42-23.02); Todd slow-motion 0.5x (30.17-31.58); ONE letterbox of her + Tucker at "to celebrate" (44.55-end). Lips framed at ~y760-870 (S/U zoom 1.13/1.07), captions just under (cap top y985), glow stack. SFX on every graphic, no music. Two CTA mids (23.3, 35.6). Light vignette.
- Stand-ins (YouTube BLOCKED, 429 at 06:50): the "clean 4K Tucker" overlays are CST 1080p vertical shots, not 4K; PUP is 1080p. Replace when YouTube clears.
- Not done: head lock + Topaz (not in lean budget), AE zoom/transition pass (code-built push-ins instead), fresh-eyes review round (skipped for budget), the 1-frame cover nits of the raw cut are moot here.
- NYT's own burned-in captions are covered by a frosted strip (y1395-1609) at 38.0-44.5. A 1-frame late start of the Todd slow-mo cover (30.183 vs 30.167).
- Usage: 85 % weekly at the end (start not measured).


## ▶ v2 (2026-12-20 11:40): hub fixes, no YouTube needed
- `...-full-edit-v2.mp4` + `-v2-review.mp4` (v1 untouched). Loudness: -13.9 LUFS integrated, true peak -1.8 dBTP (static gain +3.1 dB into limiter 0.80, mix_v2.wav). Todd overlay: first frame now at frame 1810 = 30.1667 s (was 1811); cause = setpts offset 30.1667 > frame time 30.16667, fixed with exact 1810/60. Frames 0-1759 and 2078+ identical to v1 (PSNR inf); only the Todd span differs.
- Re-run: `OVERLAY_ONLY=1 python -I full/build_full.py shots` then `MIXNAME=mix_v2.wav GAIN_DB=3.1 LIMIT=0.80 python -I full/build_full.py mix` and `MIXNAME=mix_v2.wav MASTER=master_v2.mp4 python -I full/build_full.py final`.
- Still open: 4K overlay swap when the hub clears YouTube.

## ▶ STATUS (2026-12-20 ~01:10): RAW CUT PLACED IN PREMIERE, verified. Waiting on Affan's creative-direction video.
- Sequence **"Tucker Internet Dog Gone - raw cut"** (id b934a744-e68b-4c96-aab7-25b40326904a), bin of the same name, 1080x1920 @60, 54.60 s, V1 12 clips, V2 5 muted covers, A1 12 clips, 13 markers. Nothing saved/exported; his active sequence + playhead identical before/after (ticks 0 -> 0).
- verify.py: Mismatches none. Rebuilt audio re-transcribed: every line matches BRIEF; one "I thought" in row 2 (no stutter). -17.0 LUFS, true peak -1.8 dBFS.
- Source shares (A1): SORRY 42.9 %, NYT 16.2 %, CST 12.6 %, UPD 11.4 %, PUP 8.5 %, WRD 8.4 %. 6 sources, 2 people on camera (Courtney, WRD host).
- Framing only: static scale/position, no keys, no zooms/captions/graphics/SFX/music/grade.

## Rows as laid (VOD/source seconds)
1 UPD 228.72-231.78 | 2 SORRY 5.82-12.86 (+6 dB) | 3 WRD 361.77-366.35 | 4 PUP 8.28-12.93 | 5a SORRY 88.04-92.00 | 5b SORRY 97.70-101.52 | 6 UPD 103.635-106.80 | 7a SORRY 155.92-159.10 | 7b SORRY 180.82-183.78 | 8 SORRY 219.01-221.44 | 9 CST 111.08-117.96 | 10 NYT 1.45-10.30
Covers (V2, muted): c1 PUP 127.6 (1 s), c4 PUP 124.7 (2.3 s), c5 FM 52.0 (2 s), c6 PUP 130.6 (1.6 s), c8 TODD 8.5 (1.4 s).

## Differences from the BRIEF
- Row 7: Courtney is OFF camera on both lines in SORRY (dogs wrestling / leash-walk POV) = voice-over (SOP rule 3). HEKK cutaway skipped: redundant, same leash walk, burned-in "HEKK CANCER" text.
- Row 6: she is visibly tearful in UPD at 99.7-109.5, not calm.
- Row 9: "Tucker's book" cutaway has no clean source (only small burned-in covers in CST ~68-73 s, NYT 2-4 s). Not laid.
- Covers c1/c4/c6 use clean PUP puppy footage, not FM 0:20 (captions/UI there). c8 TODD door is at 8.5 s, not 0:20. FM 46-50 s ("wondering if I was going to die") avoided; FM 52-54 used.
- Length 54.6 s with word-edge trims (BRIEF ~67 s). Lane trims (drop row 4; cut row 7) are Affan's call at review.
- Care: self-harm-adjacent SORRY/FM lines kept out; ashes box never zoomed/labelled (it sits at the bottom edge of SORRY frames).
- Notes: NYT has burned-in captions mid-frame + a book graphic 2-4 s; PUP shows a man in the car after 13 s (past our out point).

## Known 1-frame nits (NOT fixed: re-place guard blocks while his active sequence is a "raw cut")
- c8 ends 38.850, row 8 ends 38.867: one frame of SORRY shows after the cover. Fix: c8 in 8.683, dur 1.2333, at_rel 1.1833.
- c5 (22.42-24.42) contains an FM cut at ~24.317: shorten to dur ~1.85.
- Rows 7a/7b first frames flagged by the checker are NOT real cuts (verified by frame view).
To apply: edit analysis/covers.json, rerun make_cutjson.py, plan_cut.py, set ID in premiere/empty_ours.js, `run_window.py --replace` once he is not in a raw-cut sequence.

## Hub decisions (2026-12-20)
- Row 7 stays as laid: her voice over her own HD footage of Tucker (she is on camera ~176-178 s) = cutaway under rule 3. No HEKK cutaway.
- Row 6 kept; note is "tearful" (marker already says so).
- Row 9: book cutaway skipped; for the full edit a cover graphic can be built there.

## 2026-12-21 ~23:00: v3 gates, one fix, last chunk re-rendering
- First full v3 export after the restart: QA PASS. Gates and half-second sheets run on it (build_v2/proof/final, proof/motion, logs/gate_tables.log, logs/motion_qa.log).
- Found: S22 opened on 2 output frames (1 source frame) of the angle before the source's own cut at 44.6 s. Fixed: STRAY hold in build_v2/build/finish.py. No other hidden cut in any shot (scan of stageT).
- Running: chunk 2400 + export (task bcphsi59p). NEXT: check frames 2676-2680, re-run proofs.sh, copy the .mov to Exports as tucker-internet-dog-gone-full-edit-v3.mov, make -v3-review.mp4 (<30 MiB), report to the hub.

## 2026-12-22 ~00:45: v3 delivered; hub asked for v4 (in progress)
- v3 in Exports: tucker-internet-dog-gone-full-edit-v3.mov + -v3-review.mp4 (keep; hub is not sending it to Affan).
- Hub v4 fixes: Todd kin tag now starts 30.183 with bigger small lines; S09/S21 burned captions painted out of the SOURCE (build/inpaint.py -> build/inpaint_{FM,N}.npz, read by stage_a); no blur bar. S22 K5 crop 1.38x, anchor (485,660), so Courtney's cut face is out.
- Running: build/v4_shots.sh (stage A parts + Topaz S09,S21,S22 + stills in proof/v4). NEXT: send the hub stills 29.7,30.5,16.5,39.5,41.2,46.4, WAIT for their OK, then run_chunks.sh 600 1200 1800 2400, export_cta to "outputs/...full v4.mov", copy to Exports as -v4, review mp4, report.
- 2026-12-22: stills ready (build_v2/proof/v4) and reported to the hub. NYT fill also gets build/inpaint_soft.py (run by inpaint.py); FM fill uses the fur-direction pass. WAITING on the hub's OK, then: bash ../../../lanes/chat-only/gpuq.sh tucker-finish bash build/run_chunks.sh 600 1200 1800 2400 (from build_v2/).
- 2026-12-22 ~02:30: v4 DELIVERED (hub GO after stills). Exports\tucker-internet-dog-gone-full-edit-v4.mov (448.8 MB, 1080x1920 60 fps, 2816 frames, 46.933 s, -14.1 LUFS, -1.6 dBTP) + -v4-review.mp4 (27.8 MB). v3 kept. export_cta QA PASS; build/qa.py PASS (audio lag 0 samples, dialogue pieces lag 0, 62 captions median gap 0.017 s max 0.095 s, no black frames). Fixes: Todd label t0=30.183 s (first label frame is on Todd's clip; Courtney frames 1806-1809 clean), role/relation lines 46/40 px with stronger shadow; S09 + S21 old-caption blur removed, captions inpainted out of the source (build/inpaint.py, inpaint_soft.py on NYT); S22 crop 1.38x so Courtney's cut face is out. Motion check 10 fps 15.5-17.5 and 38.5-42.5: no edge/crawl/flicker (proof/motion_v4/). Only large jump in the patch box = 41.53 s, the NYT book-cover pop-up ending (her own graphic). Scripts: build/run_v4.sh, deliver_v4.sh. Proofs: proof/final_v4, proof/qa_v4.
- 2026-12-22 ~03:15: v5 prep (hub): S09 re-crop approved: scale 1.5, X 809.75, Y 1439.75 (source top-left on frame top-left), FM inpaint dropped (stage_a.py loop now only 'N'). Edited make_timeline.py + timeline.json (backups in the session scratchpad pre_v5). NOT rendered: hub holds the GPU until its in-between recipe for S06, S09, S13, S17 is ready. renders/parts/S09.mov is the OLD inpainted part: v4_shots.sh S09 regenerates it (do not reuse). v5 checks to add: Courtney lips vs captions, one strip per face shot; her skin measured against stageA. Mock stills: build_v2/proof/v5_s09/.
- 2026-12-22 ~05:00: v5 DELIVERED (hub GO, real-frames recipe lanes/chat-only/aw-real-frames). Exports\tucker-internet-dog-gone-full-edit-v5.mov (383.2 MB, 1080x1920 60 fps, 2816 frames, 46.933 s, -14.1 LUFS, -1.6 dBTP) + -v5-review.mp4 (27.8 MB). v3, v4 kept. Pipeline: stage_a_real.py (3 places patched) -> renders/stageA_real.mov (2816) -> hold_check (S06/S09/S13/S17 ~30 real fps, rest ~60; S13/S17 NOT smoothed) -> topaz_real (no IRIS setups in Tucker, all shots untouched, no Chronos) -> renders/stageT_real.mov -> finish with FINISH_TL=build/timeline_v5.json (pre_sharp 0.25 for FM,K1-K5,TD) in renders/chunks_v5 -> renders/finish_v5.mp4 -> export_cta QA PASS, qa.py PASS. S09 = 1.5x crop A, no inpaint. Proofs: build_v2/proof/v5/ (picture_strips, lips, sharp_compare), proof/final_v5, proof/qa_v5; logs/hold_check_v5.txt, logs/skin_v5.txt. Scripts: build/run_v5_stage.sh, run_v5_finish.sh, deliver_v5.sh.

## 2026-12-22 ~06:20: v6 DELIVERED (hub: "v5 doesn't pass yet", two fixes)
- Fix 1 motion: S06, S09, S13, S17 got Topaz in-betweens from the real held frames (`topaz_real.py --only/--smooth` into `renders/topaz_real_s`), plate `renders/stageT_real_v6.mov`.
- Fix 2 Courtney bottom: per-shot scale S01 1.19, S02 1.19, S03 1.18, S08 1.20, S10 1.21, S11 1.21, S12 1.16, S16 1.21 (X/Y kept) via V6SCALE in build/make_timeline.py; expose_bottom 320 -> 40 for SA/UA/SB/SC/UB/SD; stage A real again -> `renders/stageA_real2.mov`.
- Finish with `build/timeline_v6.json` (= v5 copy + new scales), `build/run_v6_finish.sh`, `build/deliver_v6.sh`. Master `outputs/tucker-internet-dog-gone.full v6.mov` (2816 frames, -14.1 LUFS, TP -1.6), Exports `...-full-edit-v6.mov` + `-v6-review.mp4` (27.8 MB). v3, v4, v5 untouched. Nothing in Final Renders.
- Checks: `logs/jitter_v4_v6.txt`; made-frame strips `proof/v6/made_frames/`; bottom 300 px `proof/v6/bottom/`; qa.py PASS (`proof/qa_v6`), audio lag 0.

- 2026-12-22 ~07:40: v7 DELIVERED (hub: replace the three Todd shots with real Tucker, change nothing else). S04 = FM 3.60 s forest (scale 1.15, band top src row 390), S05 = FM 6.40 s snow (1.2, 300), S22 = FM 29.90 s Courtney + Tucker (1.0, T224; first try T276 cut her forehead at the end of the push, so 52 px lower), old CST 'yup' patch removed. build/timeline_v7.json = timeline_v6.json with only those three shots + anchors K1/K2/K5 changed. FM source: 30 fps, so Topaz Chronos on all three (renders/topaz_real_v7/, v6 parts copied from topaz_real_s, other parts untouched). Plate renders/stageT_real_v7.mov; finished only chunks 0:600 and 2400:2816 (chunks_v7, the other three are v6 copies); outputs/...full v7.mov + Exports ...-v7.mov / -v7-review.mp4 (27.8 MB). outputs/...full v7_try1.mov = first S22 framing, kept, not delivered. Scripts: build/run_v7_stage.sh, run_v7_chunk.sh, run_v7_all.sh, run_v7_redo22.sh, deliver_v7.sh. NOTES_CHECK.md updated (notes 4, 9, dog-by-shot table). v6 files untouched.

2026-12-22 ~12:00: v8 DELIVERED (hub note: uneven steps in S04, S05, S06). Even-time repair of the three shots (build_v2/build/shot_even_v8.py, run_v8_*.sh, assemble_v8.sh, deliver_v8.sh); S06 real frames snapped to an even 2-tick grid in the first 54 ticks, S04/S05 = FM film (25 / 22 fps) with copy frames dropped. Chunks 0 and 600 re-finished. Audio stream md5 = v7. Exports: tucker-internet-dog-gone-full-edit-v8.mov + -v8-review.mp4 (27.8 MB). Checks and numbers in proof/NOTES_CHECK.md section "v8". v7 untouched. Not called finished (hub decides).

2026-12-23 ~09:30: v9 DELIVERED (hub: Affan wants the ghost dissolves and morphs gone). Five transitions (2.333, 11.233, 17.417, 23.017, 26.2 s) are now a real fade to black (`black_fade()` in build_v2/build/finish.py, build/timeline_v9.json). Chunks 0, 600, 1200 re-finished via gpuq (build/run_v9_all.sh), 1800 and 2400 = v8 files. Audio md5 = v8. Exports: tucker-internet-dog-gone-full-edit-v9.mov + -v9-review.mp4. v8 untouched. Checks in proof/NOTES_CHECK.md section "v9". Not called finished (hub decides).
