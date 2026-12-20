# RUN: mj-kids-stayed-humble (AW Short, "Michael Jackson's Kids Stayed Humble 🥹", fallback C, no Naomi)
Brief: research/aw-ten-2026-12-19/aw-humble19/BRIEF.md ▶ STATUS (6 rows). Rules: research/aw-ten-2026-12-19/BUILD-GO.md. Report to hub only (local_3ae3a4cf). Sonnet raw build.

## ▶ STATUS 20 Dec 2026 (morning PKT): FULL EDIT BUILT IN CODE. Resume = re-run build/audio.py then build/full.py, mux (see "Rebuild").
His Tella notes (research/aw-ten-2026-12-19/direction-5kkt6wa3, DIRECTION-TELLA-1220.md) read first. His edited ABW12 timeline was read back (premiere/readback.tsv = HIS state, 29.867 s) and is the cut; his sequence was never written to. The full edit is a NEW render, not a Premiere write.
Master: X:\Claude Projects\Exports\mj-kids-stayed-humble.full.mp4 (1080x1920 60 fps H.264 crf 14 + AAC 256k). Review copy (< 30 MiB): same folder, `.review.mp4`. NOT in Final Renders (needs his OK).
Layout (all in build/full.py): talking shot = sharp window y 0-940, lips ~y 780, AW glow line at y 940, everything under the line = the same picture blurred + darkened (that is where the Hotboxin TYSONPRO band + HOTBOXIN' bug live: his "letterbox, glowing line, blur the promo band"), captions under the line (house caption engine, glow stack, captions/captions.txt), CTA pills y1392.
Overlays (his V2 slots): 4.52-7.08 still Michael + Prince + Paris (2367 px, nypost); 12.73-14.20 and 14.20-15.35 Michael clips in the letterbox format (glow lines + blurred fill): Super Bowl 1993 hand to face, Bad Tour arms open to the crowd; 22.20-24.13 stacked split: Michael with Paris + Prince in the mansion (736 px source, locally upscaled) over the Neverland aerial.
Creative layer: one push-in (1.00 -> 1.07, last 0.30 s, ease-in) per shot change; white flash + line flare + soft whoosh on the two source changes (10.22 hbb->pfi, 17.42 pfi->hba); overlays rise in/out; 2 mid subscribe pills (10.4 s, 20.9 s; end screen OFF); SFX on every graphic (build/sfx_events.json, peaks -11..-17 dBFS, voice peak -1.8); NO music bed.
Lip-sync (his note 8:33): the Hotboxin picture is LATE vs its audio. Measured on b/p/m release frames ("my" 16.31, "blessed" 16.04, "privileged" 16.68, "back" 20.28 in mezz time): lips open 2-3 frames after the aligned audio onset. Applied: Hotboxin picture taken 0.050 s later (LIPSHIFT in full.py), audio untouched; re-checked on the output ("back" and "because": release now on frame 0/+1). Paris footage not touched. Accuracy ~ +/-1 frame (23.976 source, profile head turns).

## Higgsfield log (cap 4 credits after the hub's follow-up, 10 originally)
Balance before: 967.5. First attempt failed because the upscale_image schema was not loaded (ToolSearch select first, then pass real JSON objects). Second pass (hub follow-up, 20 Dec): media_upload -> curl PUT with `If-None-Match: *` -> media_confirm -> upscale_image bytedance 4K (preflight 2 credits) -> jobs_wait. The 736 px mansion photo (k1.jpg) became stills/web/k1_hf4k.png (4096 x 4096, job 1bed7fc4-3a09-40d0-abeb-ea6740582687); faces unchanged, JPEG noise gone, used in the 22.2-24.13 split. Balance after: 965.5 (2 credits). Press photo k5 (2367 px) NOT upscaled: it is shown at 1080 px wide, so a 4K pass gains nothing visible.
Stale: an unused earlier upload a8577d5a-... and import efce4e60-... (0 credits).

## Stand-ins / things he may want to swap
- Prince "together" still = Michael with BOTH children (Prince + Paris, red shirt portrait): no Prince-and-Michael-only photo was found on disk or in the first web pass.
- "Michael being humble" clips = Super Bowl 1993 (hand to face, E:\Bullshit Folder) and Bad Tour (arms open to the crowd): both on disk because YouTube is blocked; neither is "thanking fans" word-for-word. Both are 1.5 s / 1.15 s.
- Web stills fetched with curl from the open web (stills/web/): nypost k5, pinterest k1; both used as press photos. Aerial = E:\Bullshit Folder\105770395-makeit_03012019_neverlandranch_mezz.jpg.
- Row 1 is still the wide shot (hub: keep, noted).

## Rebuild
UV_CACHE_DIR=<fresh dir> uv run --no-project --with numpy --with scipy python -I build/audio.py  -> work/mix.wav
UV_CACHE_DIR=<fresh dir> uv run --no-project --with numpy --with opencv-python-headless --with pillow --with scipy --with fonttools python -I build/full.py work/full_v.mp4  (9 min) -> work/full_v.mp4.v.mp4
ffmpeg -i work/full_v.mp4.v.mp4 -i work/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart <master>
Captions: captions/captions.txt + captions/transcript/words.json (build/tlwords.py maps ASR to his timeline; "have" hand-added at 17.20, "um" skipped), python -I captions/make_plan.py.

## EARLIER ▶ STATUS 20 Dec 00:13 PKT: RAW CUT PLACED AND READ BACK. Waiting for Affan's creative direction. Do not re-run run_window.py --run (the sequence exists).
Sequence "Michael Jackson's Kids Stayed Humble - raw cut" (ABW12, own bin, clone of Sequence 02, 1080x1920 60 fps), 35.517 s, V1 17 / A1 17 clips (6 rows, split at camera cuts and pauses), 18 markers, UNSAVED, never exported. His active sequence ("Cruise Gets Another Safety Guy - raw cut") and playhead restored, ticks identical; Sequence 02 untouched (0 clips).
- premiere/READBACK.md: MISMATCHES none. Source share (source_share.py): Hotboxin (Prince) 25.05 s = 70.5 %, PFI (Paris 2012 + interviewer) 10.47 s = 29.5 %.
- Hub answered row 1 (19 Dec ~00:00 PKT): keep it as approved on the wide shot and note it. Row 1 face is small and soft; Affan can deal with it in the full edit.
- place.jsx hit the bridge's 45 s timeout but Premiere finished it (34 clips, every motion/level key matches the plan); the markers script then ran separately (marks_00.jsx, 18 markers).
- Rebuild chain: build/make_mezz.sh -> analysis/make_cutjson.py -> level.py (UV_CACHE_DIR=<fresh dir>, uv cache broken) -> plan_cut.py -> premiere/build_place.py; driver premiere/run_window.py (--readback is read-only).

## Sources (on disk, no pull)
- HB = E:\Bullshit Folder\Henry\Prince Jackson, Philanthropist and Producer - Hotboxin' with Mike Tyson.mp4 (1080p 23.976, 6gYAosbGAgs). Mezz hba = 1789-1816 (row 6), hbb = 1888-1913 (rows 1-3). TYSONPRO band + HOTBOXIN' bug are in frame (a 9:16 window that holds his 650 px head cannot clear them), not touched, as on the Bubbles build.
- PFI = projects/mj-the-dad-he-never-had/sources/9Cnw4Hn6KL0/9Cnw4Hn6KL0.mp4 (1080p 23.976, ~952 kb/s; Paris frames 593-609 clean). Mezz pfi = 591-612.

## Differences from the BRIEF (all logged as markers on the sequence too)
1. Edges moved to measured sound edges: row 1 in 1889.40 / out 1890.283 (BRIEF 1889.46-1890.29); row 2 in 1894.967 / out 1898.383; row 3 in 1902.50 / out 1910.417; row 4 audio 592.267-594.433, picture 598.000-600.167; row 5 in 600.167 / out 610.617 ("have" is soft and ends ~610.58, the BRIEF's 610.55 clips it); row 6: 1794.967-1798.633, 1803.433-1807.033 (BRIEF 1806.89 clips the tail of "had"), 1807.567-1810.333, 1810.667-1813.85.
2. Row 3 real words are "But all that, throughout that, my father..." (a restart). "that," (1903.20-1903.58) is cut so it reads "But all throughout that" as in the BRIEF.
3. Row 5 real words keep the "um" ("He said, um, always be humble"): the BRIEF tightens pauses but does not name the "um". Pauses cut to ~0.44 s each (four cuts); "Don't ... get" and "Don't ... be" are hesitations inside the lines.
4. Row 2 "So" plays over the OTHER GUEST (reaction cutaway until 1895.435); row 6 "that with other people. So ever" plays over the same guest (cutaway 1809.40-1810.90). Both are the source's own picture.
5. Row 4 (question): the interviewer is very quiet in the source (peak -34 dBFS vs Paris -23): clip trim +11.6 dB.
6. Length 35.517 s (BRIEF 34.7-37.0).

## Shares / speakers
HB (Prince) 25.05 s = 70.5 %, PFI (Paris + interviewer) 10.47 s = 29.5 %. 2 videos, 2 speakers on camera (the interviewer is a voice over Paris).
