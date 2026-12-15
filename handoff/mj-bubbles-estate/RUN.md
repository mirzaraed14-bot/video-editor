# RUN: mj-bubbles-estate (AW Short, "Michael's Estate Still Feeds Bubbles")

## ▶ STATUS: v3 IN PROGRESS, 15 Dec 2026 ~21:35 PKT (stage A v3 DONE 20:30: renders/stageA.mov 1778 frames; Iris A/B on 3 face windows done 20:41; FINISH+MIX+EXPORT+QA queued in gpu.queue since 20:30 via `win/chain_bub.sh finish` (logs/chain9.out), waiting behind other sessions' holds). v2 stays delivered (Exports + outputs), untouched. RAT SLOT STILL PENDING (no clip exists on disk or public).
**Affan's own v3 notes (typed to me after he watched v2, verbatim in the hub report):** (1) the footage is far too jittery to upload, make it smooth; (2) Bubbles = a really simple Google-Images photo of Bubbles, not the NY Post footage (he showed one in his Tella video; SOP "no still photo overlays" is overridden by his word); (3) the Michael-movie row (8.37-10.73) is poor quality: another copy + upscale; (4) purple streaks: the grade does not sit right; (5) use the Michael-movie scene of little Michael talking to his rat over "two rats" (16.95-18.63).
- **(1) Jitter, ROOT CAUSE + FIX.** The face mezzanines held each 23.976/29.97 fps picture 2-3x at 60 fps (3-2-3-2 judder) while the head lock and zoom moved at 60 fps; the tracker also saw duplicate frames. Fix: `build/native_chronos.py` rebuilt `seq_src/{kiis,hot_a,hot_b,lis1,lis2}_m.mov` with Topaz Chronos 23.976->60 from the NATIVE files, **rdt=0** (the house rdt=0.01 "replace duplicates" drifts the picture up to 1.4 frames LATE on talking heads: measured, `build/native_check.py`: with rdt=0 the picture-timing error is 0.00 +-0.2 frames on all 5 windows and repeats 0 %, old mezzanines 54-60 %). Old mezzanines kept in `seq_src/v2/`. Head tracking redone on the new mezzanines (`build/track.json`, backup `track.before-v3.json`; `calm_track` made robust for shots with no tracking points, S12). Stage A re-render queued (`logs/chain7.out`). v2 jitter numbers saved (`proof/jitter_v2.txt`) to compare with v3 (`build/jitter_measure.py`).
- **(2) Bubbles** = `stills/cga_bubbles_2025.jpg` (1536x1536, the Center for Great Apes' own photo; NOT the exact grass-background image he clicked in the Tella video, I could not recover that file: swap = one file). Timeline S04 is `kind: still` in the AW letterbox band (`ovdef.json` BUB `still`, scale 0.78, centre 800,790; v2 defs in `ovdef.before-v3.json`).
- **(3) Film row:** film copy A/B queued (`build/film_ab.py`: Chronos only vs Chronos+Iris vs Chronos+Proteus x2, 1920x1080 out); `src/film_L82hbSXEaKQ.mp4` is still the best copy found (1.6 Mbit/s, "Spidey's film vault" bug stays in frame: not blurred/cropped, logo rule). Two other film copies on disk (`film_UGJSfi5OQqE`, `film_5D_yVFtrY5U`) are lower quality.
- **(4) Purple streaks** = the KIIS studio's mottled purple fabric wall, made vivid + streaky by the house grade + sharpen. `finish.purple_tame` (hue-selective on blue >= red > green, wall only; face, lips, beard, rim light, shirt untouched: checked on 3 v2 frames, `proof/pur/tame_*`), `build/overrides.json` `purple_tame` 0.85 on the KIIS setup. Purple share of the frame 22 % -> 0.05 % on the preview.
- **(5) Rat scene:** NOT FOUND anywhere I can reach. Checked: Movieclips "Ben (5/11)" (stage + bus, no rat), `Jackson 5 Childhood Scene` 4K clip second by second (no rat), the E: teaser, `Michael Fires His Father`, three web searches (only a review line: young Michael explains to his family that rats are not just pizza thieves; Juliano Valdi). No public clip. **Needs Affan or the hub to supply the clip (or the film file).** Until then the slot keeps Prince's face (named on the first line of every hand-off).
- **v3 decisions (15 Dec evening):** (a) Chronos on native files (rdt=0) is done ONCE, in `build/native_chronos.py` on the mezzanines: `build/topaz.py` is NOT run for v3 (faces passthrough, the film row got Chronos+Iris in `build/film_ab.py` and `seq_src/film_m.mov` was rebuilt from variant B_iris, 492 frames, v2 copy in `seq_src/v2/film_m.mov`). (b) Film A/B at full size: Iris clearly sharper than Chronos-only and Proteus (clean over 6 frames, no artifacts). (c) Iris on faces A/B (`proof/ab/S10_face.png, S07_face.png, S15_face.png`): S10 (HP profile in a cap, Laplacian 7.1 -> 15.7: teeth/stubble clearly crisper) and S07 (HH, 5.6 -> 6.9: eyes crisper, skin a little smoother) gain; S15 (KP Prince, 8.6 -> 7.9) loses (waxier skin, the 'pasty' case). NOT applied in v3: a second GPU step (Iris on stage A) would sit behind a 30+ min queue and make S10 look different from its neighbours; offered to the hub/Affan as an optional v3.1 for S10 (and S07) only. (d) gpu.lock is first-come-first-served via `lanes/chat-only/gpuq.sh`; `win/gpu_lock_run.sh` delegates to it.
- **Next (old line, superseded by the queue above):** stage A (GPU hold) -> topaz (overlays only) -> finish (4 chunks) -> mix -> export -> QA -> v3 to `outputs/` + Exports only. Report PSNR vs v2, nb_frames, sha256, jitter v2 vs v3, full-size A/B stills.
- Rollback: `seq_src/v2/*_m.mov`, `renders/stageA_v2.mov`, `renders/stageT_v2chronos.mov`, `build/*.before-v3.*`, `build/overlays/ovdef.before-v3.json`.

## (older) STATUS at v2 delivery (15 Dec ~17:30 PKT: v2 DELIVERED FOR REVIEW; waiting on Affan's watch; RAT slot still on the speaker picture)
- **His go (typed in this chat, ~13:36):** "https://www.tella.com/video/video-editing-review-and-notes-btj176bs start the edit base stylle + creative". Resolved item by item in **`BRIEF.md`** and in **`REPORT.md`** (the full HUB DELIVERY GATE report).
- **Review copy: `X:\Claude Projects\Exports\Michaels Estate Still Feeds Bubbles v2.mov`** (+ `... - title and tags.md`). Job copy `outputs/Michaels Estate Still Feeds Bubbles v2.mov` (1080x1920, 60 fps, 1778 frames = timeline, 29.633 s, -14.1 LUFS, -1.6 dBTP). `build/qa.py`: PASS. v1 stays in `outputs/` (superseded: one host frame at 2.50 s, a blur pulse at 16.95).
- **His live cut is the base: 29.633 s** (`premiere/readback.tsv`). ABW12 stays READ-ONLY; no save, no export. Engine = no-clobber fork of the RDJ v2 engine (`build/FORKED_FROM.txt`); mine: `win/chain_bub.sh` (RDJ's own wrappers are NOT to be run, `win/DO_NOT_RUN_RDJ_SCRIPTS.txt`). Since 15 Dec 17:10 the scripts carry `set -o pipefail`, an 8 GB free-commit wait and a final frame-count check (hub rules).
- **v2 = v1 + 3 source fixes in `build/make_timeline.py` (backup `build/make_timeline.before-fix1.py`):** (1) the host flash at 2.50 s (listen.json lis2 `join_frames: 1`); (2) no transition and (3) no new zoom layer at 16.95 for the empty RAT slot (one layer 14.83-18.63). Rebuilt with `OUT=... ORDER="stageA finish mix export qa" ONLY="0 500 1000" STAGE=renders/stageA.mov bash win/chain_bub.sh stageA` (`logs/chain4.out`).
- **BUB 4.40-5.77 = FOOTAGE (1080p)**: Bubbles painting, New York Post `Z-NZ3Tv15qA` source 8.3-9.67 s (`seq_src/bub_m.mov`), AW letterbox band. No burned-in text/logo. Named Bubbles by the NY Post headline over the same clip, not by his face. The NY Post opening still (Getty credit + NYP bug) is a still photo overlay (SOP rule 3): not used, E07 unused.
- **RAT 16.95-18.63 = STILL ON PRINCE (HP, hot_a)**: no rat scene found anywhere public (Movieclips "Ben (5/11)", the E: teaser, 61 film frames, the Jaafar Jackson featurette, 3 searches).
- **Source share** (`source_share.py premiere/readback.tsv`): KIIS 48.4 %, Hotboxin 43.6 % (ONE interview), film 8.0 %.
- **Not done (optional):** Chronos / Iris (lock contested; Iris skipped for lack of a full-size A/B); a better film copy (none found).
- **Next:** his review of v2. Then: his notes into `presets/youtube-shorts/abundance-wisdom/` LESSONS (the HUB writes that file, not me).

## (older) STATUS at the raw-cut hand-off, 15 Dec 2026 ~08:00, RAW CUT PLACED AND CHECKED; waiting for Affan's creative direction
- **Sequence** `Michael's Estate Still Feeds Bubbles - raw cut` (same-named bin), ABW12, 1080x1920 @60, **33.967 s**,
  V1/A1 11 pieces, V2 2 muted covers, 18 markers. **Not saved, not exported.** His active sequence ("Sequence 03") and
  playhead restored, ticks identical; "Sequence 02" untouched.
- **After this hand-off: no write to the sequence without his go.** Never re-run `run_window.py --run`.
- **Affan's go for placing (typed here, verbatim):** "Wait hold on why are you making the actual edit You're supposed to
  give me the raw build". This lifted the film-gate stop.
- **One open question to him:** tighter crop on the film row to take the watermark out (window 524x930 from the top,
  centre x ~930 for the Michael shot), or a cleaner copy. Not applied: it is a crop aimed at a mark (logo rule).

## Sequence as placed (word for word)
| Row | Timeline s | Source | Words |
|---|---|---|---|
| 1 HOOK | 0.00-8.37 | KIIS 653.98-662.35 | HOST: "Is Bubbles still alive in a retreat somewhere?" PRINCE: "Yes. He's at the Great Ape sanctuary, I believe in Florida. My father's estate still pays for his food." |
| F FILM | 8.37-13.20 | copy 1, 81.07-85.90 | MICHAEL: "I want you to meet my new friend, Bubbles." (at 10.72-12.94) |
| 2 | 13.20-21.10 | HOT 127.37-135.27 | HOST: "I mean, your dad really loved monkeys, huh? What was the monkey thing? What was that about?" PRINCE: "He loved animals as a kid. You know, I think his first pets were two rats." |
| 3 | 21.10-28.00 | HOT 162.25-169.15 | PRINCE: "Yeah, but then I guess as, you know, he was making more money, making more music, he was able to buy more animals, you know." |
| 4 END | 28.00-33.97 | KIIS 662.95-668.92 | PRINCE: "I am told he likes it in a backpack. I'm not sure why, but I've been told he likes to have his food given to him in a backpack." |

## Checks (15 Dec)
- `verify.py`: 0 mismatches (premiere/READBACK.md). Flash/hole: none. Sound sync film/KIIS/HOT: 0.0 ms.
- Mix from readback: -17.06 LUFS, peak -1.80 dBFS. Per source after the bake: KIIS -17.00 (+2.2 dB), HOT -17.02
  (+10.0 dB), film speech -17.00 (+20.3 dB). Rows: 2a plays hot (-12.8, the co-host's own delivery); Fa is ambience only (-28.5).
- Source share (`source_share.py`): Hotboxin 43.6 % (23.3 + 20.3), KIIS 42.2 %, film 14.2 %.
- Re-transcribed timeline sound (`asr/readback.txt`): the brief's words. The whole-mix pass heard row 2's opening as
  "You really love monkeys"; the isolated pass (`asr/row2_open.txt`) heard "I mean, your dad really loved monkeys, huh?".
  Row 2 starts 13 ms before the first sound.
- Framing sheet `proof/framing_full.jpg`: faces in every row; no child in the film shots (family = adult actors).

## Film lip sync inside the upload: NOT settled (copies match their sources at 0.0 ms; this is about the upload itself)
- Cuts against sound: copy 1's picture cuts sit ~0.15 s later than the cinema recording's (14 cuts, 81-125 s, -130 to
  -186 ms). `lipsync.py`: -200 ms on the naming line (corr 0.53), +80 ms on "...testing on animals" (corr 0.17, weak).
- By eye (`proof/film_mouth_bubbles.jpg`): the lip closures on "Bubbles" fit no offset. A cinema recording can carry
  its own offset, so neither copy is ground truth. Told Affan to watch that word once; no change made.
- 83.87 and 84.37 flagged by the low-threshold scene pass are movement, not cuts (`proof/film_mid_checks.jpg`,
  `proof/film_cut_261_262.jpg`).

## Differences from the brief
- **Film copy fails the gate** (all three did): "Spidey's film vault" watermark, partly in frame on the family and Michael
  shots, inside the bottom 300 px band; face softer than the interviews. No clean copy exists among the three.
- Row F opens on Michael hugging Bubbles (81.07), so the line starts 2.4 s into the row; marker TRIM OPTION at 9.63 s
  (start on the family shot instead). Film row split in three on the film's own cuts (position only).
- No music under the film line (measured on copy 1 only). Film sound raised 20.3 dB.
- Row 1 out 662.35, not ~661.8 (which cuts "food."). Row 2 keeps the source's "I mean,". Row 3 source cuts covered on V2.
- Film is 14 % of source share (brief ~12 %); length 34.0 s (brief 34-37).
- In frame on Hotboxin: TYSONPRO bar and "HOTBOXIN' PODCAST" watermark. On KIIS: mic-arm text and shirt logos, partly.

## EAR CHECK spots (all marked on the timeline)
Row 1 start and end · row 2 start ("I mean,") and end ("rats.") · row 3 start and end · row 4 start and end.

## Film line (copy 1), lines after it (not built; marker at 13.05 s)
"I rescued him from this awful place, you know, where they do testing on animals." 88.30-92.18; "Welcome to the family."
93.30-94.16; "they either hide or they attack" 117.3-118.8.

## Files
`analysis/film_row.json` (film row) -> `make_cutjson.py` -> `level.py` -> `plan_cut.py` -> `premiere/run_window.py --run`.
`premiere/plan.json` = what was placed; `premiere/plan.noF.json` = the plan without the film row. Film copies in `src/`.

## Log
- 15 Dec: read the rules, brief, SESSION-START, SOP, lab-notes (12-11 on) and the kit `projects/speed-teacher-worst-student/`. Cost quote ~1.5 % of the week.
- 05:46 I wrote `youtube.BLOCKED` BY MISTAKE (my grep matched yt-dlp's "Confirm you are on the latest version" warning). Told the hub; it was cleared. Regex fixed in `dl/`.
- ~06:15 stopped at the film gate (A crop / B interviews only / C another copy); format 270 = 137 frame for frame.
- HOT offset: my own word pass lands on the brief's times, so offset 0.
- A/V check: KIIS and Hotboxin carry a stray first audio pts (0.0227, dts 0), but mezzanines and level-baked files are
  0.0 ms against a sample-counted decode. No rebuild needed.
- 07:52 placed (window 10 s of bridge work; commit 8.1 GB, free RAM 8.3 GB). Dialog watch started and stopped by the script.
: v2 DELIVERED FOR REVIEW; waiting on Affan's watch; RAT slot still on the speaker picture)
- **His go (typed in this chat, ~13:36):** "https://www.tella.com/video/video-editing-review-and-notes-btj176bs start the edit base stylle + creative". Resolved item by item in **`BRIEF.md`** and in **`REPORT.md`** (the full HUB DELIVERY GATE report).
- **Review copy: `X:\Claude Projects\Exports\Michaels Estate Still Feeds Bubbles v2.mov`** (+ `... - title and tags.md`). Job copy `outputs/Michaels Estate Still Feeds Bubbles v2.mov` (1080x1920, 60 fps, 1778 frames = timeline, 29.633 s, -14.1 LUFS, -1.6 dBTP). `build/qa.py`: PASS. v1 stays in `outputs/` (superseded: one host frame at 2.50 s, a blur pulse at 16.95).
- **His live cut is the base: 29.633 s** (`premiere/readback.tsv`). ABW12 stays READ-ONLY; no save, no export. Engine = no-clobber fork of the RDJ v2 engine (`build/FORKED_FROM.txt`); mine: `win/chain_bub.sh` (RDJ's own wrappers are NOT to be run, `win/DO_NOT_RUN_RDJ_SCRIPTS.txt`). Since 15 Dec 17:10 the scripts carry `set -o pipefail`, an 8 GB free-commit wait and a final frame-count check (hub rules).
- **v2 = v1 + 3 source fixes in `build/make_timeline.py` (backup `build/make_timeline.before-fix1.py`):** (1) the host flash at 2.50 s (listen.json lis2 `join_frames: 1`); (2) no transition and (3) no new zoom layer at 16.95 for the empty RAT slot (one layer 14.83-18.63). Rebuilt with `OUT=... ORDER="stageA finish mix export qa" ONLY="0 500 1000" STAGE=renders/stageA.mov bash win/chain_bub.sh stageA` (`logs/chain4.out`).
- **BUB 4.40-5.77 = FOOTAGE (1080p)**: Bubbles painting, New York Post `Z-NZ3Tv15qA` source 8.3-9.67 s (`seq_src/bub_m.mov`), AW letterbox band. No burned-in text/logo. Named Bubbles by the NY Post headline over the same clip, not by his face. The NY Post opening still (Getty credit + NYP bug) is a still photo overlay (SOP rule 3): not used, E07 unused.
- **RAT 16.95-18.63 = STILL ON PRINCE (HP, hot_a)**: no rat scene found anywhere public (Movieclips "Ben (5/11)", the E: teaser, 61 film frames, the Jaafar Jackson featurette, 3 searches).
- **Source share** (`source_share.py premiere/readback.tsv`): KIIS 48.4 %, Hotboxin 43.6 % (ONE interview), film 8.0 %.
- **Not done (optional):** Chronos / Iris (lock contested; Iris skipped for lack of a full-size A/B); a better film copy (none found).
- **Next:** his review of v2. Then: his notes into `presets/youtube-shorts/abundance-wisdom/` LESSONS (the HUB writes that file, not me).

## (older) STATUS at the raw-cut hand-off, 15 Dec 2026 ~08:00, RAW CUT PLACED AND CHECKED; waiting for Affan's creative direction
- **Sequence** `Michael's Estate Still Feeds Bubbles - raw cut` (same-named bin), ABW12, 1080x1920 @60, **33.967 s**,
  V1/A1 11 pieces, V2 2 muted covers, 18 markers. **Not saved, not exported.** His active sequence ("Sequence 03") and
  playhead restored, ticks identical; "Sequence 02" untouched.
- **After this hand-off: no write to the sequence without his go.** Never re-run `run_window.py --run`.
- **Affan's go for placing (typed here, verbatim):** "Wait hold on why are you making the actual edit You're supposed to
  give me the raw build". This lifted the film-gate stop.
- **One open question to him:** tighter crop on the film row to take the watermark out (window 524x930 from the top,
  centre x ~930 for the Michael shot), or a cleaner copy. Not applied: it is a crop aimed at a mark (logo rule).

## Sequence as placed (word for word)
| Row | Timeline s | Source | Words |
|---|---|---|---|
| 1 HOOK | 0.00-8.37 | KIIS 653.98-662.35 | HOST: "Is Bubbles still alive in a retreat somewhere?" PRINCE: "Yes. He's at the Great Ape sanctuary, I believe in Florida. My father's estate still pays for his food." |
| F FILM | 8.37-13.20 | copy 1, 81.07-85.90 | MICHAEL: "I want you to meet my new friend, Bubbles." (at 10.72-12.94) |
| 2 | 13.20-21.10 | HOT 127.37-135.27 | HOST: "I mean, your dad really loved monkeys, huh? What was the monkey thing? What was that about?" PRINCE: "He loved animals as a kid. You know, I think his first pets were two rats." |
| 3 | 21.10-28.00 | HOT 162.25-169.15 | PRINCE: "Yeah, but then I guess as, you know, he was making more money, making more music, he was able to buy more animals, you know." |
| 4 END | 28.00-33.97 | KIIS 662.95-668.92 | PRINCE: "I am told he likes it in a backpack. I'm not sure why, but I've been told he likes to have his food given to him in a backpack." |

## Checks (15 Dec)
- `verify.py`: 0 mismatches (premiere/READBACK.md). Flash/hole: none. Sound sync film/KIIS/HOT: 0.0 ms.
- Mix from readback: -17.06 LUFS, peak -1.80 dBFS. Per source after the bake: KIIS -17.00 (+2.2 dB), HOT -17.02
  (+10.0 dB), film speech -17.00 (+20.3 dB). Rows: 2a plays hot (-12.8, the co-host's own delivery); Fa is ambience only (-28.5).
- Source share (`source_share.py`): Hotboxin 43.6 % (23.3 + 20.3), KIIS 42.2 %, film 14.2 %.
- Re-transcribed timeline sound (`asr/readback.txt`): the brief's words. The whole-mix pass heard row 2's opening as
  "You really love monkeys"; the isolated pass (`asr/row2_open.txt`) heard "I mean, your dad really loved monkeys, huh?".
  Row 2 starts 13 ms before the first sound.
- Framing sheet `proof/framing_full.jpg`: faces in every row; no child in the film shots (family = adult actors).

## Film lip sync inside the upload: NOT settled (copies match their sources at 0.0 ms; this is about the upload itself)
- Cuts against sound: copy 1's picture cuts sit ~0.15 s later than the cinema recording's (14 cuts, 81-125 s, -130 to
  -186 ms). `lipsync.py`: -200 ms on the naming line (corr 0.53), +80 ms on "...testing on animals" (corr 0.17, weak).
- By eye (`proof/film_mouth_bubbles.jpg`): the lip closures on "Bubbles" fit no offset. A cinema recording can carry
  its own offset, so neither copy is ground truth. Told Affan to watch that word once; no change made.
- 83.87 and 84.37 flagged by the low-threshold scene pass are movement, not cuts (`proof/film_mid_checks.jpg`,
  `proof/film_cut_261_262.jpg`).

## Differences from the brief
- **Film copy fails the gate** (all three did): "Spidey's film vault" watermark, partly in frame on the family and Michael
  shots, inside the bottom 300 px band; face softer than the interviews. No clean copy exists among the three.
- Row F opens on Michael hugging Bubbles (81.07), so the line starts 2.4 s into the row; marker TRIM OPTION at 9.63 s
  (start on the family shot instead). Film row split in three on the film's own cuts (position only).
- No music under the film line (measured on copy 1 only). Film sound raised 20.3 dB.
- Row 1 out 662.35, not ~661.8 (which cuts "food."). Row 2 keeps the source's "I mean,". Row 3 source cuts covered on V2.
- Film is 14 % of source share (brief ~12 %); length 34.0 s (brief 34-37).
- In frame on Hotboxin: TYSONPRO bar and "HOTBOXIN' PODCAST" watermark. On KIIS: mic-arm text and shirt logos, partly.

## EAR CHECK spots (all marked on the timeline)
Row 1 start and end · row 2 start ("I mean,") and end ("rats.") · row 3 start and end · row 4 start and end.

## Film line (copy 1), lines after it (not built; marker at 13.05 s)
"I rescued him from this awful place, you know, where they do testing on animals." 88.30-92.18; "Welcome to the family."
93.30-94.16; "they either hide or they attack" 117.3-118.8.

## Files
`analysis/film_row.json` (film row) -> `make_cutjson.py` -> `level.py` -> `plan_cut.py` -> `premiere/run_window.py --run`.
`premiere/plan.json` = what was placed; `premiere/plan.noF.json` = the plan without the film row. Film copies in `src/`.

## Log
- 15 Dec: read the rules, brief, SESSION-START, SOP, lab-notes (12-11 on) and the kit `projects/speed-teacher-worst-student/`. Cost quote ~1.5 % of the week.
- 05:46 I wrote `youtube.BLOCKED` BY MISTAKE (my grep matched yt-dlp's "Confirm you are on the latest version" warning). Told the hub; it was cleared. Regex fixed in `dl/`.
- ~06:15 stopped at the film gate (A crop / B interviews only / C another copy); format 270 = 137 frame for frame.
- HOT offset: my own word pass lands on the brief's times, so offset 0.
- A/V check: KIIS and Hotboxin carry a stray first audio pts (0.0227, dts 0), but mezzanines and level-baked files are
  0.0 ms against a sample-counted decode. No rebuild needed.
- 07:52 placed (window 10 s of bridge work; commit 8.1 GB, free RAM 8.3 GB). Dialog watch started and stopped by the script.
