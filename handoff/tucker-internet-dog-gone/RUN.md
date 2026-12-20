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
