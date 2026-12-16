# RUN: mj-shut-down-toy-stores (AW Short, "Michael Shut Down Toy Stores")

## ▶ STATUS: resume here (16 Dec 2026 ~02:30 PKT, THE FULL EDIT: v5 DELIVERED to outputs + Exports, reported to the hub for its gate; Affan reviews IN THE HUB only; he needs these Shorts scheduled TODAY)
v5 = `outputs/Michael Shut Down Toy Stores v5.mov` = `X:\Claude Projects\Exports\Michael Shut Down Toy Stores v5.mov`, sha256 39f43658d7dc16957568751acfa180c63e532fd1c0243f89132b564409ca91ae (both paths equal), 243550950 bytes, 1982 frames, 1080x1920 60 fps, h264 + pcm_s24le; -14.0 LUFS, LRA 2.2, TP -1.6; audio stream md5 (-c copy) cb2cb2356ea928924f8c776d96c72bf2 = mix_v4/v4 (swishes on the same 6 transitions), video md5 84fe5f9cf9ee6c67ff192a8e50ea994a
v5 vs v4 (hub rulings): p0 pivot on its own lip line (995) at depth .81 (caption gap -5 -> +13); NO transition at 504 (same camera), green flash kept at 752 (11 transitions); twin_floor before grade (ovD .22, ovB .16); ovD twin dimmed POST-grade (affine k*x+c on the twin rows, picked variant B = [0.20, 0.18] by full/pick_dim.py: top 76-79 / bottom 56-61 on the 4 test frames, finished file no-dip strips ovD 77.7 / 59.4, 0 % < 12; ovB 46.4 / 30.7, 0 %).
v5 GATE RESULTS: full/MOTION-CHECK.md (v5 section) + full/logs/{gate4_v5,joints_v5,shotmin_v5,facecap_v5,pick_dim,stills_dim,finish_v5,gpu_steps_v5}.log; stills full/prev/v5/final/ (v5_880 ovB, v5_1790 ovD, v5_380 p0, v5_753 after the 752 flash, sheet_final_v5.jpg). OPEN: ovD reads as a flat neutral slate grey (no blurred twin detail); ovD source is 2003 SD-origin 1440x1080 (Affan's call by name via the hub). Final Renders holds NO Toy Stores file (0, re-checked 16 Dec 02:2x): copy v5 there only on Affan's OK via the hub, then re-check sha256. Do NOT run deliver.sh.
RE-RENDER PATH if a note comes: picture change -> `full/build.py` (timeline.json; ovD dim lives in the shot dict as twin_dim) -> `bash lanes/chat-only/gpuq.sh <label> bash full/stills_dim.sh` pattern (ONE hold, SKIP_CAPCUT=1, gpu_steps.sh 5) -> `bash full/mux_v5.sh` (CPU, mix_v4.wav, CTA at 17.0/25.0 s).

## (previous) STATUS at v4, kept for the record (16 Dec 2026 ~00:00 PKT)
v4 = `outputs/Michael Shut Down Toy Stores v4.mov` = `X:\Claude Projects\Exports\Michael Shut Down Toy Stores v4.mov`, sha256 b8ad2ab07350e56ae54c85697703b328de44f64b29ebf6973c13982943b3d730, 1982 frames, 1080x1920 60 fps, h264 + pcm_s24le; -14.0 LUFS, LRA 2.2 LU, TP -1.6 dBTP; AUDIO md5 cb2cb2356ea928924f8c776d96c72bf2 (differs from v2/v3 ON PURPOSE: 6 new swishes, Affan 15 Dec 22:15 'Yes, add swishes'); VIDEO md5 84d8b3fe254e454dd78425062f0e7353 = the render's own stream (audio re-muxed with -c:v copy; the render's own file with the old audio is kept as full/v4_render_mix3.mov, sha256 9fb10ff2...938f). Final Renders holds NO Toy Stores file.
v4 GATE RESULTS: full/MOTION-CHECK.md (v4 sections) + full/logs/{gear_v4,joints_v4,endpush_v4,facecap_v4,blackrows_v4,swishcheck_v4,steps_overlays}.log; strips full/prev/v4/. OPEN for the hub: (1) ovD bottom edge still dark in its first ~10 frames (y>=1632) and thin slivers later; (2) p0 caption gap +4 -> -5 px; (3) ovD is SD-origin (his call, by name); (4) joint 504 box-height -5.7 % (eye-to-mouth +3.6 %).

## (previous) STATUS at v3, kept for the record (15 Dec 2026 ~19:05 PKT)
v3 = v2 with a calmer camera: `outputs/Michael Shut Down Toy Stores v3.mov` (1982 frames, -14.0 LUFS, TP -1.6, AUDIO md5 9a826728... = v2, sha256 66ef940f...35a5); copies in `outputs/` and `X:\Claude Projects\Exports\` ONLY (Final Renders stays empty until his OK). v2 is kept (sha b40c0377...0bd7). Build: `VE_CAM=glide python full/build.py` (h2 stays on the nose pin, VE_PIN=h2), then `SKIP_CAPCUT=1 bash full/render.sh 3`. Numbers: full/MOTION-CHECK.md § v3.
His go: 12:48 PKT, "go full edit base style + creative" + his Tella (hub verified). Final: `outputs/Michael Shut Down Toy Stores v2.mov` (1080x1920, 60 fps, 1982 frames = 33.033 s, -14.0 LUFS, TP -1.6 dBTP, no music).
Copies (sha256 b40c0377...0bd7, equal): `outputs/` and `X:\Claude Projects\Exports\`. The `E:\...\Final Renders\` copy was REMOVED 15 Dec on the hub's call (two fallback slots are open calls): re-copy it there only when Affan OKs the cut, then check the sha256 again. Changes on his review = v3, re-render only the changed part, PSNR vs v2; no writes to ABW12. v1 in outputs/ is the superseded first render (THEY WOULD caption 0.19 s early + a 1-frame zoom reset at 4 camera switches): never post it.
His Premiere is NOT touched (code render under `full/`; his sequence and the unswapped 22.7 ms KIIS mezzanine stay as he left them).
GATES (v2): sound vs the ORIGINAL E: source, 19 A1 clips, worst 0.1 ms (limit 16.7); lips: picture vs source frames median +16.6 ms (one frame at 60 fps from the frame-grid shift), PASS;
captions 55, wav2vec2 gap median 0.009 s, no caption over 0.1 s on both measures (3 flagged where the measures disagree, energy rise supports the caption); frame count 1982 = the cut; YAVG stray-frame scan none;
every shot change is one clean step (diff 31-42 at the cut, 1-5 either side); mirrored-edge px 0 on every take.
SLOTS (60 fps frames): 0-83 Prince listening (l0) | 504-661 Prince's own footage (no private toy-store clip: fallback) | 775-968 AI cardboard clip (Higgsfield Kling 3.0, 2 x 8.75 = 17.5 credits, 1074.5 -> 1057) | 1225-1323 Prince's own footage
(no clean child-Prince VIDEO; sourcing/prince-kid/SHORTLIST.md) | 1725-1847 crowd (Take Two 1721.75 s, 0.8x, letterboxed, 3 soft flashes). Label PRINCE JACKSON / MICHAEL'S SON 3.62 s. Subscribe prompts 17.0 + 25.0 s. Fade to black 32.30 s.
NEXT: his review. When he calls changes: re-run only what changed (captions.txt -> make_plan -> render_caps -> `bash full/render.sh <v>`; picture changes -> `full/build.py` first; every GPU stage is ONE `glock.sh` hold, render.sh does it).
MOTION CHECK (15 Dec, hub's request): done, nothing bad, no v3: see full/MOTION-CHECK.md (head-lock d2 RMS 0.70 px/frame^2, zoom d2 <= 2.3, no repeated frames inside a shot, all 11 cuts clean, sound ~17 ms behind the picture). Silent clip of the fastest span in X:\Claude Projects\Exports\.
GLIDE CAMERA = v3 (rendered 15 Dec 19:00 on the hub's call). Prince shots calmer (background rms px/s, path numbers v2 -> v3: p5 459 -> 230, p2 203 -> 78, p4 205 -> 96, p3 172 -> 41, p0 84 -> 37), host shots h0/h1/h3 follow, h2 KEPT on the v2 pin, a decision that rested on a wall measurement which turned out to be an artefact (flat panels): measured on the textured gear (full/MOTION-CHECK.md § gear) the host plates are STEADY in the source and the plate, so the glide is better on h2 too (bg 358 -> 204 px/s, d2 0.93 -> 0.51); v4 = `VE_PIN= VE_CAM=glide` (not rendered, waiting for the hub).

v4 = glide on EVERY shot (VE_PIN= empty) + Affan's 15 Dec 21:00 notes ("zooms so weak", "black spaces on the letterbox formats", "transitions are fewer"), one GPU hold, QUEUED via lanes/chat-only/gpuq.sh (render_q.sh 4, try 2). Changes vs v3, all in full/build.py -> timeline.json / zoom_layers.json (stage A is the glide-on-all build, differs from v3 only on h2; backups: stageA_v3.mp4, timeline_v3.json, zoom_layers_v3.json, build_v4.py.bak):
- ZOOM DEPTH: v2/v3 were "eased" to z .88-.97 (a 3-14 % push). Now README s3 depth by shot length (the Bolt template's depth_for): face shots 16-30 % (z .86 / .78 / .77 / .86 / .795 / .78 / .86 / .77), overlays .75 / .78. Limit: the face top must stay >= y210 at every moment of the REAL zoom curve with the pivot on the lips (full/prev/zoomdepth.py, measured on stage A, YuNet), so the two long Prince shots stay at .935 (p_long, 9.8 s, 7 %) and .915 (p_end, 2.25 s, 9 %): his head is ~760 px tall and its top already at y 240-290 there. Going deeper = crop above the y200 safe line, or lips off the caption line.
- TRANSITIONS: v3 had 4 (overlay edges only). Now 10: one on every camera / overlay change as in the Bolt template (11 in 35 s): 83 purple, 210 cyan, 412 purple, 457 cyan, 662 green, 775 purple, 968 cyan, 1137 purple, 1725 cyan, 1847 purple. None at 504 (same camera, one zoom layer) nor 752 (a 0.38 s shot, would overlap the 775 one). The new ones now carry a swish each (Affan 15 Dec 22:15: "Yes, add swishes"): full/mix_v4.py -> full/mix_v4.wav (swish-scene 2/3/5/6/2/5 at 17 dB under the voice, 2 dB softer than the overlay entrances; -14.00 LUFS, -1.60 dBTP; mix_v3.wav untouched). render_q.sh still muxes mix_v3.wav: AFTER the render, re-mux with `-c:v copy` and mix_v4.wav (audio md5 therefore differs from v2/v3 on purpose).
- LETTERBOX: the 198 % twin only covered +-(band h/2 x 1.98) about the band centre = y 360-1564 on ovB (608 px band): black above and below. Per-shot twin_scale now COVERS the frame: ovB 3.30, ovD 2.50, blurred (twin_blur 26), house opacity 0.43.
LESSONS (sent to the hub): (1) a transcript word can be stretched over a pause: the gate's energy rise decides; fix lives in `words.py` FIX list. (2) camera switches land 1 frame after his cut frame (lag + frame shift): the zoom shots must start at the PLATE switch frames or the last frame before the cut pops back to zoom 1.0. (3) Topaz: queue all jobs (`VE_TOPAZ_DEFER=1`), ONE glock hold (`topaz_batch.py`). (4) YouTube pull hit the bot page: `youtube.BLOCKED` written, NO more YouTube from this job.

## (old) STATUS at the raw cut, kept for the record (15 Dec 2026 ~05:50 PKT, THE RAW CUT IS DONE: waiting for his creative direction)
- `Michael Shut Down Toy Stores - raw cut` in ABW12.prproj (bin of the same name), 47.05 s, 1080x1920 60 fps, V1/A1 10 clips, 11 markers.
  Read-back = plan, no mismatches (`premiere/READBACK.md`). His active sequence ("Her Worst Student Got Famous - raw cut") and
  playhead restored identical. NEVER saved, nothing exported: the sequence is in the open project only until he saves.
- Sync test (hub, ~06:00): picture 0 ms against the source; sound 22.7 ms LATE (stray first audio stamp). Not swapped: asked him; corrected copy `seq_src/kiis_v2.mov` is ready.
- **Stop here.** Nothing past the raw cut, and no write to the sequence, without his go.

## The plan (`analysis/make_cutjson.py` -> `cut.json` -> `analysis/plan_cut.py` -> `premiere/plan.json`)
One continuous take; clips split at the source's own camera cuts and at row boundaries (sound unbroken, no jump cuts).
Source times are file seconds (mezz time = file time - 1424).

| Row | Timeline s | Source in -> out | Clips | Picture |
|---|---|---|---|---|
| 1 HOOK | 0.00-4.12 | 1431.983-1436.100 | 1 | host |
| 2 | 4.12-18.53 | 1436.100-1450.517 | 2a-2f | Prince, host 7.58-8.33 and 12.88-14.38, host from 18.22 |
| 3 | 18.53-21.52 | 1450.517-1453.500 | 3 | host |
| 4 | 21.52-32.47 | 1453.500-1464.450 | 4 | Prince |
| 5 END | 32.47-47.05 | 1464.450-1479.033 | 5 | Prince |

## Differences from the brief
- 47.05 s (brief 47.7): cut right after "things"; the take goes on with "you know" (starts ~15 ms later).
- LOW label slot at 4.13 s, not on row 1: row 1's picture is the host, Prince first appears at 4.12 s.
- 10 clips for 5 rows (source camera cuts + row boundaries).
- 1920x1080 mezzanine with Motion Scale/Position (not a 1080x1920 file): keyed Position does not work on the latter (lab-notes 2026-12-14).
- Host rows carry clip trims +1.0 (row 1) and +1.3 dB (row 3) on top of the one +2.2 dB source gain.
- OPTIONAL TRIM is a marker span (8.17-10.27 s), not a clip split. Removing it gives 44.95 s; picture goes host -> Prince.
- Words as heard: row 2 "It's crazy" (brief "That's crazy"), "window" (brief "windows"); row 5 "a toy store, you know," (brief "the toy store,").

## Checks
- Source share 100 % (one video), as he approved.
- Voice -16.85 LUFS whole cut, peak -1.80 dBFS (`proof/LOUDNESS.md`).
- Placed audio re-transcribed row by row (`asr/rb*.words.json`): starts on "Give", ends on "MJ things". "Heal" is not heard by the
  machine (there is voiced sound where it goes) -> EAR CHECK marker. The row-3 pass dropped "you really", the first pass heard it.
- Flash check 0 (`analysis/flash_check.py`). Framing on 3 frames per clip: `proof/framing.jpg`. Sharpness gate PASS against
  the approved ABC panel: `proof/anchor_compare.jpg`.
- Lip sync: lips open with the sound on "privacy" and "benefit" (`proof/mouth.jpg`); the proxy script's +60 ms (corr 0.27) is
  mouth lead, not an offset.
- Marks that stay in frame (not steered round, logos rule): Prince's vest patches (Heal Los Angeles Foundation, Patagonia).
  KIIS and dtla studio logos fall outside the crop. No children on camera.
- Full-edit note: the word pass over 64 s skipped ~3 s of row 5; per-row passes recovered it.

## Sync test against the source (15 Dec, `analysis/sync_test.py`, no Premiere write)
- Picture: 0 ms (median -0.3, 285 frame changes, all within +-9 ms; the 7 camera cuts -1.3..+6.6 ms). The Marlon one-frame fault is not here.
- Sound: kiis_m and kiis_v1 sit 1090 samples (22.7 ms) late against the source's sample count. Cause: first audio packet pts 0.0227 /
  dts 0 (packet 2 is at 0.0232), padded by `first_pts=0`. Same quirk as lab-notes 2026-12-14 (Call Her Daddy). Under what is noticeable.
- Corrected copy READY, not used: `seq_src/kiis_v2.mov` = kiis_v1 with the sound advanced 1090 samples (video stream identical).
  Verified 0 samples against the source; the lip proxy reads +40 ms on it (+60 on v1; corr 0.27, so indicative only).
- **Swap, ONLY on his go** (premiere.lock, 150 s idle, our sequence not open, his sequence + playhead recorded and restored):
  1. `changeMediaPath` kiis_v1.mov -> kiis_v2.mov.
  2. Clip 1 on V1 + A1: slip 2 frames earlier (in 7.9833 -> 7.95, same timeline place and length); redo its Level keys.
  3. Clip 5 on V1 + A1: end 1 frame earlier (out 55.0167, sequence 47.0333 s); redo its end fade keys.
  A bare media swap is WRONG: it clips the start of "Give" and lets in the start of "you know".
- Full edit, if not swapped before: take the audio from kiis_v2 (or the source by sample count) with in 7.95 / out 55.0167.

## Spots to check by ear
Start ("Give" 20 ms after "...that question"); "Heal" (38.6 s); end ("things" whole, no "you know").

## Log
- Kit copied from `projects/speed-teacher-worst-student/`. Source on disk (E:, 1920x1080 23.976, AAC 44.1k), no download.
- Premiere window 05:40:43-05:41:03, lock released; dialog-watch started and stopped by the driver (`premiere/run_window.log`).
- No advisor, no helpers, no commit.
