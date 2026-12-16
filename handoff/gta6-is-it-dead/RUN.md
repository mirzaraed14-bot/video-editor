# RUN: video 54, "Is GTA 6 dead?" (C1561, Affan Afterhours long-form)

## ▶ STATUS: resume here (16 Dec ~23:10 PKT)
- Steps 1, gate, premise, 2 (rough cut, 239 pieces, 498.5 s), 3 echo DONE. **Step 5 graphics BUILT and step 6 sound BUILT**, not yet placed.
  Engine forked from 51 in `work/scenes/`: plan54.py -> scenes54.json (79 scenes: 35 graphic, 44 face) -> render54.sh -> out/<id>.mov;
  sound54.py -> work/audio/full_sfx.wav (165 cues) + full_bleep.wav (2 bleeps, bleeps.json) + full_bed.wav (7 of his Epidemic tracks, out under all 49 zooms).
- Checks green (after review rounds 1-3): cover mask 49/49 spans under graphics (uncovered 0); zooms 49 (12.1/face-min), none on a span;
  shotcheck54.py 0/49 stray fragments (MINP 0.7 s); facesync54.py 167/167 frames on offset 0 (44 face scenes); own sheet pass (sheets/nf2_*, fc_*) fixed: nude NPC (TR1 53 -> TR2 15),
  bed shot (TR2 122 -> TR2 30), EXT 482 used twice (RUM bg -> EXT 705.8 store walk), his Short's "and 67%" under the name pill (name moved above),
  empty openings (WAL/SPL first card on frame 1; BUY starts at "launched"; GOT preceded by GOV gameplay; CMP preceded by EXL gameplay), LNR's 12 s
  static still split with building footage, five in-points moved off shot cuts. Old renders kept in out_r1..r3 (no deletes).
- edit-review ROUND 1 (2 Sonnet: picture 8, words/timing 8) -> FIXED: RJB beach thong shot (TR1 19.85) -> xB1 70; MAP had TR1's burned-in
  "ROCKSTAR GAMES PRESENTS" (TR1 14.3-18.4) -> xB2 40 + TR1 11.0 aerial on "giant of a map"; STY tail fragment + overlap with GOV + a bikini
  close-up (TR2 80.0-81.4) + TR2's fade to black (69.2-71.7) -> TR2 81.45 / 60.7 / 66.3; MTG reused BLD's kB2 basketball shot -> xB1 85,
  and its TR1 tail fragment -> TR1 5.05 + xB2 from "coming"; BUY list (with A GARAGE, which DID come) ended under "that didn't" -> card ends on
  "But", new face F023; RUM "POST-CREDITS SCENE" head 4 s early -> rises on "post"; VLT head 1 s early -> VLT starts on "I'm" (ROB extended);
  TAPE title 4 s early -> rises on "live"; stacked TAPE cues (+1.3 dB) removed. Bleeps re-timed to MEASURED word edges (10 ms RMS: aligner ~50 ms
  late) and baked as mutes into raw/C1561_clean.mov (work/cut/bake_bleeps.py) + 1 kHz tone track. shotcheck MINP 0.5 -> 0.7 s (0.5 missed a 0.57 s
  fragment). REJECTED with reasons: BLD tag (correct: runs to 'fuentes'+0.3), RUM store = official pre-release gameplay (not the post-credits
  scene), GUN/CRP/END tooltips near the handle (handle placement locked), SPD dark pill (a blur pad baked into the source clip), SPL stamp over
  the wall (the design), names both up on the tape (versus frame), SFX on graphics entering during a zoom (SFX on every graphic), boom 5-frame
  lead (design), "hell" (mild, not a swear), LNR row 0 on "I made a video" (names the Short; 67 % = its own caption). Renders replaced kept in out_r4/.
- Audio for placement: raw/C1561_clean.mov = picture stream-copied + the echo-cleaned voice WITH the two bleep mutes; gain measured on it:
  kept speech -26.16 LUFS -> Amplify +9 dB (work/cut/gain.json, Premiere v 0.729167).
- PLACEMENT READY, NOT RUN (forked from 51, offline builds pass): premiere/drive54.py check | windowa | cut | audio | items | readback, OURS
  "GTA 54 - Is GTA 6 Dead", PROJ ABW12.prproj (sed to ABW11.prproj in drive54.py + the .jsx/.js templates if he picks ABW11). Layout: V1/A1 his
  cut (239 pieces of raw/C1561_clean.mov, A1 chain DeReverb 0.40 -> Amplify +9 -> Hard Limiter -6), V6 the 79 scene renders, A3 SFX bus, A4 bleep
  tone, A5 bed. build_place54 = 239 rows / 29,881 frames (= plan); build_items54 = 82 items, every frame count matches. Order: windowa -> cut ->
  readback (239/239) -> audio -> items -> readback, then the sync audit. 22:18 read-only check: ABW12 open (from an Auto-Save path:
  E:/Premiere Pro Exports/Adobe Premiere Pro Auto-Save/.../ABW12.prproj), his active "Sequence 03", idle 2 h 14 m, no GTA 54 sequence yet.
- edit-review ROUND 2: words/timing 0; picture 1 (ROB: I1b's baked dissolve from 2.63 s, and I1a's from 4.05) -> ROB on I1a 0-3.92 / I1b 0-2.54 /
  I1b 3.50-4.60; own check found the SPOILERS tag sitting on BLD's handle for 0.35 s -> tag ends on BLD's cut (267.417). ROUND 3 (ROB + BLD/F024): CLEAN, 0 defects -> step 5 converged (16 Dec ~23:15).
- 16 Dec ~23:20 PKT HIS ANSWER: "ABW12, the open one" (= the open Auto-Save copy). NOW: placement running (premiere/place54.sh: windowa -> cut ->
  audio -> items -> readback, each write gated on his idle time; log premiere/drive54.log). His 4 side items still needed before delivery.
- WAITING ON AFFAN (asked ~20:15; needed BEFORE delivery, not before building): (1) the 70 % clause, (2) garages, (3) Online "couple of months" card,
  (4) "GTA 5 Online" wording; and BLOCKING placement only: "GTA 54 - ..." in ABW11 (he opens it) or as a new sequence in ABW12 (open now).
  Defaults carry meanwhile (research/CLAIMS-HEARD.md): audio kept, his July Short's 67 % shown as HIS claim, garages kept, no Online card.
- Resume commands (from work/scenes): plan `PYTHONIOENCODING=utf-8 PYTHONUTF8=1 uv run -q --no-project --python 3.11 --with numpy --with pillow
  --with opencv-python-headless --with "mediapipe==0.10.21" python plan54.py` (asserts the cover mask); render `bash render54.sh 12 all` (renders
  scenes with no out/<id>.mov: move a changed scene's old .mov to out_rN/ first; face ids renumber when scenes are added); sound
  `PYTHONUTF8=1 uv run -q --offline --with numpy python sound54.py`; checks `python shotcheck54.py`, `uv run -q --with numpy --with pillow
  --with opencv-python-headless python facesync54.py`; sheets `sheet_out54.py nonface|face sheets/x`, `sheet_ids54.py out.jpg 1.0 IDS...`.
  Cut-side: after any re-cut, the cover mask `uv run --offline -q --with numpy python review/tools/eyes_down.py`; re-tighten
  `uv run --offline -q --with numpy python work/cut/tighten54.py`; the locked cut is re-made by `bash work/cut/recut.sh`.

## Facts
| | | |
|---|---|---|
| format | long-form 16:9 (probed 1920x1080, 60000/1001, 729.729 s, pcm_s16be stereo 48 kHz = DJI mic voice) | |
| lane | Premiere (`.setup-complete` lane=premiere); GTA home = ABW11; his open project now = ABW12 ("Sequence 03" active) | new sequence "GTA 54 - <title>"; never save/export |
| preset | presets/youtube/affan-afterhours/ (+ -facecam); baseline = his last upload "How Manni L Perez Got Picked To Play Lucia In GTA 6" (12 Dec, 9:30); no Manni/43 sequence exists in ABW11 or ABW12, so the timeline models are GTA 49-51 in ABW11 | |
| lane gaps | step 4 grade SKIPPED (channel: no grade, the LED room is the look); step 8 export SKIPPED (he exports himself, no AME) | |
| constraints | Sonnet + advisor, no Fable agents; silent (ffmpeg -f null only); nothing on C: (except the rough-cut scripts' small temp EDL json, as on 51); no commits; no deletes; one ASR (.asr-lock + gpu.lock); never move his playhead; message before any save; no writes once he is in the delivered sequence | |

## Steps
| # | step | state | produced / why |
|---|---|---|---|
| 1 | intake | done | raw/C1561.MP4 (cp, size + first 100 MB byte-identical, read-only); original untouched |
| gate | Twitch + YouTube API | done | research/gate/GATE.md: live 16 Dec 14:53 UTC GTA V 204,631 vs GTA VI 36,047 (holds on LIVE, never "on average"); API 2/12 searches, no new video takes his angle |
| premise | his claims vs CLAIM-SHEET | done, HOLDS | research/CLAIMS-HEARD.md (+ research/70-PERCENT.md); 4 side items sent to him with defaults |
| 2 | rough cut | cut locked + tightened; replay onto the timeline pending his ABW11/ABW12 answer | transcript/words.json (WhisperX, 1,880 words); work/cut/bursts.json (140 bursts); build_cuts.py -> 64 runs, 236 words out (cutsheet.v1.md § dropped, each with its reason); splice RENDER=0 -> polish 20/15 -> finish_cuts.py (4 review rounds: per-piece large-v3, CTC joints, fresh-eyes Sonnet reviewer, every fix CTC-checked; work/cut/RETAKES.md) -> LOCKED 101 pieces 532.2 s (work/cut/cuts.locked.json; words_final.v1.json aligned, 0 missing) -> tighten54.py to 49 v2 pacing (inner pauses >= 0.17 s -> 45 ms tail + 35 ms lead on the cleaned voice at -48 dB; beat pieces 100/120 ms): **239 pieces 498.5 s**. Checks on the tightened cut: dead-air gate 0 flagged; CTC joints 238, 14 flagged, all said on purpose or CTC near-misses (ctc_joints.tight.log); whole-cut large-v3 locked vs tight: 35 word differences, all ASR variance (whole_diff.py), and the 7 within 0.35-2 s of a joint CTC-compared to the raw: nothing eaten (ctc_compare.sh). outputs/gta6-is-it-dead.transcript.json and work/cut/words_final.json are BOTH on the tightened clock (old locked-clock canonical: work/cut/canonical.locked-clock.json) |
| 3 | audio polish | echo done; A1 chain at placement | audio/echo/voice_clean.wav (WPE 13 blocks + DFN, finish gain +1.40 dB, peak -3.36 dBFS); check: lag 0 in 22 windows, loud speech -0.73 dB median (p5 -1.02, p95 -0.44), room floor -64.5 -> -77.0 dB, kept speech -25.9 -> -26.2 LUFS; then A1 chain DeReverb 0.40 -> Amplify (measured by voice-gain.py) -> Hard Limiter -6 in Premiere |
| 4 | grade | SKIPPED | channel rule: no grade |
| 5 | graphics | built + reviewed (3 rounds, converged) | 78 scenes in work/scenes/out (plan54.py/scenes54.json): tale of the tape (GTA V vs VI live + peak viewers, dated, sourced), $200,000 per vault, weapons/cars/clothes chips, side-mission walls (blurred spoiler thumbnails), SUPPRESSED PISTOL / ENDGAME DOESN'T EXIST YET / SPOILER ALERT slams, BUY list, his July Short panel (67 % as HIS claim), Hooker "sideways" quote + NO EXPANSION HAS BEEN ANNOUNCED YET claim line, DYING thumbnail panel, GOTY card, 70 % completion; FX-39 handles on every borrowed clip; SPOILERS tag over the post-credits passage; 48 zooms; checks above |
| 6 | SFX | built | work/audio/full_sfx.wav (165 cues on 39 graphic entrances + shot changes, whooshes low; bus peak -13.8 dBFS) + full_bleep.wav (1 kHz -17.5 dBFS over the MEASURED word edges: "shit" 161.700-161.925, "f***ing" 250.178-250.678); the same spans are muted inside raw/C1561_clean.mov (bake_bleeps.py), so no A1 keying is needed |
| - | music | built | work/audio/full_bed.wav: 7 sections, one of his Epidemic tracks each (full_bed.json), 51's levels (= 3 dB under 48), out under all 49 zooms, 2 s tail |
| 7 | review | - | his |
| 8 | export | SKIPPED | he exports himself |

## Request coverage
- His words (16 Dec): "X:\Recordings\Afterhours\C1561.MP4 start an editing session in premiere of this video" -> a full build on a new
  Premiere sequence, better than his last upload; premise check first (HUB-BRIEF.md). Every line kept in his order (talk raw).

## Flags to report
- COVER MASK = work/cut/down_tl.json (49 spans, 89.8 s), NOT read_tl.json. Checked on frames 16 Dec (review/frames/gaze-check-1..4,
  recall_1-2): eye-line's head-yaw "reading" spans (346 s) are him talking TO THE LENS with a slight head turn. Off-lens = eyes or head
  DOWN (lid 'open' < 0.25 in gaze-raw.json, mediapipe 0.10.21; head pitch r_nose >= 0.80 in pitch-raw.json, lens 0.56-0.73, head-down
  0.85-0.91) or iris ASIDE (gx >= 0.55 or <= 0.33), runs >= 0.8 s, padded 0.15 s (review/tools/eyes_down.py). Recall: of 100 frames
  outside the down-only mask, 27 were off-lens but 24 of them were blinks / glances under 0.6 s; the 3 sustained ones mixed down + aside,
  so asides joined the mask (+23 spans, 32.7 s, 12 checked on frames: off-lens). Looks go both ways (no one fixed spot). Every span sits
  under full-frame gameplay or a card; zooms never touch one. Re-run eyes_down.py after ANY re-cut (recut chain + resume commands).
- work/tmp holds 1.9 GB left by eye-line (eyeline_*): regenerable, left for prune.sh (no deletes without his word).
- Bleep "shit" (~244 s raw, "maybe I'm gonna shoot shit up") and "f***ing" in his quote of Cal's "no f***ing way" (368.37-369.09 raw), audio + any on-screen text.
- He says "So that's the video" at 637 s raw and goes on 80 s more: kept (every line); optional trim for his call.
- Dropped as an aside: "but yeah / Booyah ... no we are ... I don't think people can say comfortably" (684.7-690.3 raw); restorable.
- WhisperX hears "garage, garage as we have, like penthouses" (328-330 raw): the garage line reads as a list of things he expected.

## Skipped, and why
- Grade (channel rule), export (he exports himself), watcher topic check (watcher stopped since early Dec; API check run instead).
