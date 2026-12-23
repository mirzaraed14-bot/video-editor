# No torn frames: the picture recipe for AW Shorts (hub, 22 Dec 2026)

**Why.** Affan, 22 Dec: "you can see literally Paris's nose warping like for two to three frames". Stage A turned 24-30 fps footage into 60 fps by
inventing about half the frames with optical flow, and those frames tear. Topaz Iris, run on a quarter-size picture, then sharpened the tears, repainted
teeth and lips, and turned skin darker and pinker. Tested on Paris S09, S10 and S11, and on Tom Cruise S04 and S16, through the full finish: this recipe removes all of it.

**The rule (corrected twice on 22 Dec, final 04:52).** No optical-flow in-betweens, ever, and no held frames on a moving shot either.
- **Every video shot whose real rate is under about 50 fps** gets Topaz in-betweens made from the real held frames (`--smooth`), then the gentle Iris if it is a face shot. That includes 30 fps footage: under the head lock it came out about 10 times rougher than before (Tom Cruise S13-S18: about 20 against 2).
- **Footage that is really 50-60 fps, and stills:** left alone.
- **30 fps footage with lost frames** (a regular hold of 4 ticks, about every 12): plain smoothing leaves a stall at each gap (Dumbledore S06: 4.63 against 1.50). `topaz_real.py` spots it (two or more long holds, every change on the same parity) and runs the shot on its own 30 fps grid, so one Topaz pass fills the gap and doubles to 60 (1.56). No flag needed. Tested on Dumbledore S06, S07, S12 and Tom Cruise S14.
- Affan on Paris v3, which held its frames: "paris call her daddy footage is now jittery af".

## Steps (set $E to this folder, $B to the job's build_v2; Windows paths for python)
1. Stage A: `bash gpuq.sh <job>-stagea <venv python> -I $E/stage_a_real.py $B/build/stage_a.py render $B/renders/stageA_real.mov`
2. Check: `python $E/hold_check.py $B/build/timeline.json $B/renders/stageA_real.mov` (needs numpy). Frame count must match. Holds of 2 and 3 are right. Look at every shot marked LOOK.
3. Topaz: `python -I $E/topaz_real.py $B $B/renders/stageA_real.mov $B/renders/topaz_real $B/renders/stageT_real.mov`. Do not wrap it in gpuq: it queues each face shot itself.
   Every video shot that hold_check puts under 50 real fps goes in `--smooth S05,S06,...`, slowed shots included. Then look at the made frames at full size.
   To redo some shots only: add `--only <those shots>`; the finished parts of the others are kept.
4. Timeline copy (never edit the shipped version's file): add every archive or third-party VIDEO setup that is missing from `pre_sharp`, at 0.25. Missing means 1.0, which is what made the hotel clip harsh. **0.25 is only for harsh, low-quality clips.** Clean footage (a 4K stream, a studio interview) gets 0.6, and a clip from the same source as the face shots gets their value. Kai v3 (22 Dec) had 0.25 on 17 s of a clean 4K stream and came out flat next to v2. Compare one full-size frame per setup with the last version before the finish: same crispness, no white edges.
5. Finish with FINISH_TL=<that copy>, then audio, subscribe prompts and export exactly as before. New version number; the old files stay.

## Before you report it as done
- `torch.set_grad_enabled(False)` is the first line under `if __name__ == '__main__':` in finish.py. Without it the finish crawls at 0.4 fps.
- Look at CONSECUTIVE 60 fps frames of the finished file, at full size: 8 in a row at the fastest head or hand move of every face shot, and across every cut. A half-second sheet cannot show this fault.
- Motion: `jitter_all.py <timeline> <last version> <new version>` on the finished file. Every shot close to the last version passes (up to about double, or under 1.5). `jitter_check.py` shows one span frame by frame.
- Mouth against caption on every face shot, and total frames and audio length unchanged.
- Skin will look a little lighter and less pink than the last version. That is the real footage colour. Don't correct it back.
- The bottom 300 px of every face shot, at full size. When a face is lifted higher than the source allows, the engine fills the gap with stretched picture (vertical streaks, mirrored sleeves). Raise that shot's scale until real picture reaches the bottom: filler of 40 px at most on the worst frame. Found on Tucker, eight shots with 170-200 px (22 Dec); `expose_bottom` in the timeline shows which setups can have it.
- Hands crossing a face: Topaz can wipe the fingers off a mouth, or dissolve a fast hand, for 2-3 frames (Speed's teacher S19). `smear_check.py <timeline> <stageA_real> <stageT>` lists where the picture strays most from the footage. It points, it does not judge: most hits are plain motion blur. It can MISS a finger over a mouth (skin on skin, only 3-5 grey levels apart), so also look at every hand-over-face moment by eye.
  The repair is `repair_spot.py <held shot> <topaz shot> <out> a-b:x0,y0,x1,y1`: real footage back in one box for those frames, soft edges. Keep the box off the eyes.

## Before the finish: motion on the Topaz plate (22 Dec, after two misses)

Paris v4 and Tom Cruise v4 were finished and exported with 3 and 13 shots never smoothed. Run `jitter_all.py <timeline> <last approved master> <stageT>` on the plate BEFORE the finish starts, and name every shot in the report. A shot over about double the old jerk goes back to `topaz_real.py --only S.. --smooth S..`; the finish does not start until every shot passes.

## Captions against the mouth (22 Dec)

Measure on FINISHED frames only. `caps_capcut.mov` has the letters about 110 px lower than they land: `finish.py` lifts them by the timeline's `caption_shift`. Any tighter zoom on a face needs a look at 6+ finished stills: lowest lip above the top of the letters, hair inside the frame.

## Repairs made on the old plate do not come along (22 Dec, Dumbledore v4)
A rebuild from `stageA_real` starts from the raw footage, so every repair that was run on the old `stageA.mov` or `stageT.mov` (a painted-out TV banner,
a removed logo, a patched tail) is missing until it is run again on the new plate, BEFORE Topaz.
- Before Topaz: list the scripts that wrote to the old plate (RUN.md, `build/*.sh`, `renders/stageA.*.mov`) and run each on the new one.
- After the export: `lost_fix_check.py <last version> <new version>` lists the spans where a whole area differs. Look at every span side by side.
- A repaint breaks the pattern Topaz needs (Dumbledore v5). Painting every frame on its own makes two frames of one held source frame slightly different,
  `topaz_real.py` no longer sees the 30 fps grid, and the shot comes out rougher (S06 jerk 1.4 -> 3.7). Paint one frame per hold and re-use it for the repeats:
  `projects/dumbledore-hardly-knew-lines/build_v2/build/db_hold.py`. Then run `hold_check.py` again: the pattern must match the plate before the repair.
- **Measure how the repaint itself moves (Dumbledore v5, 22 Dec).** The repainted strip jumped 50-79 px between held frames, and v3 had nearly the same fault, so comparing against the last version showed nothing. Line a repaint up on something that stands still in the real scene (the table, the wall), never on the whole picture or the moving person, and measure its steps against that: over 2 px goes back. Script: `projects/dumbledore-hardly-knew-lines/build_v2/build/strip_steps.py`.
- **Tag the colours on every save.** `db_hold.py` and `ghost_patch.py` saved untagged video and the skin went pinker each time. Compare one frame's colour with the last good version after every repair step.
- **Iris off is not always the safe choice (Speed teacher v6, 22 Dec).** On low-quality phone footage (the first and last hug) the plate without Iris is blocky at full size. Render both, compare them side by side at full size, and take gentle Iris when the expression stays the same.
- **Letterboxed jobs: run `jitter_all.py` twice, on the Topaz plate and again on the finished file (Speed teacher v6, 22 Dec).** The measuring boxes sit on different picture content once the shot is letterboxed: S02 read fine on the plate (2.8 against 3.1) and 3.3 against 0.8 on the finish. Look at the flagged frames before sending a shot back: S02's jump was the real camera swing.

## Hidden stutter: `step_even.py` (22 Dec 2026)
- `jitter_all.py` can pass a shot whose made frames sit a third of the way along instead of halfway, or that stands still on some frames. Run `step_even.py <timeline> <last approved> <new>` on every new master too (CPU only, about 20 s). A FLAG means: look at the steps one by one, then decide.
- Found with it: Kai S09 (fixed by its session: the shot on its own 30 fps grid) and Paris v5 S09 (archive clip whose real frames come 4, 4, 2, 2 ticks apart = 25 fps film with one frame in five lost; Topaz took the padded times as real, 9 standing frames in 1.5 s). Put real frames back on even time BEFORE Topaz.
- A 3-2 rhythm that is the same in the last version is the camera's own 24 fps (Mackie S09, S16), not a fault.

## Standing frames after Topaz (Humble v4, 22 Dec 2026)
- **`--smooth` on footage held 2-3 ticks can leave a frame that stands still**, and it spaces the made frames unevenly (about 64 % of the way instead of 50 %). Humble S14: the background moved 11, 11, 0, 3, 11 px where v3 moved 9 every frame; S10 (Super Bowl 1993) had 7 standing frames. `step_even` flagged none of them, and `jitter_all` only hinted at S14 (1.5, right at the limit). Count standing frames too: a frame change under 30 % of its neighbours' median.
- **The repair:** give Topaz only the real frames, evenly spaced, let it make 6 steps between each pair, then take for every tick the step at its true time (1/2, 1/3, 2/3). Real frames stay on their own ticks. Scripts: `projects/mj-kids-stayed-humble/build_v2/build/shot_even.py prep|topaz|build <shot>` (topaz through gpuq; shots without Iris only). S14's background jerk went from 1.5 back to v3's 0.5.
- **Tag raw pipes.** Rawvideo into ffmpeg without `-colorspace bt709 -color_range tv` shifted the colours by 1.5 levels.

## Overlays that follow the picture (Humble v4, 22 Dec 2026)
- **A track made for the held plate is wrong after Topaz.** A blur patch or label that follows the footage must follow the SMOOTHED picture. Humble's held-frame track lagged by up to 40 px in fast head moves; the old interpolated track sat within 20 px (median 0.5). Measure the track against `stageT_real`, never `stageA_real`.
- **Do not compare plates with `-ss` into an h264 `stageA_real.mov`.** The seek lands one frame off and looks like a Topaz delay. Decode from the start and pick frames by number.
- **Look at the blurred background too.** A small strong colour (Prince's red cap lining) becomes a big flat patch when the letterbox background enlarges it. `twin_dered` in Humble's `build/finish.py` presses only strong reds down to brown and leaves skin alone; turning them fully grey came out green under the AW grade.

## Iris draws patterns on curly hair and small hands (22 Dec 2026, Kai v4)
- Iris turned Kai's curly hair into a regular star or dot pattern, and a soft background hand into a scaly, knitted texture. Neither is in the raw plate. More `pre_sharp` makes it plainer.
- jitter_all, step_even, half-second sheets and mouth strips all miss it. **Look at hair, hands and knitted clothes full size, beside the raw plate, on one frame per setup.**
- Fix: that shot from the real plate without Iris (or a light mix), then `pre_sharp` by eye. Footage that is already 60 fps needs no in-betweens at all.

## Three more checks before a pass (hub, 22 Dec 2026, after Cruise v5, Tucker v7 and Speed v8)
Run these on the finished master, beside the last version. Every hit is a place to LOOK at full size, never a verdict: cuts, flashes and light leaks also hit.
- `standing_frames.py <file>`: single frames that freeze while the picture moves. Held frames can be in the SOURCE itself (the Conan clip holds up to 24 frames in a row). Real frames only is then wrong for that gap: fill the hold, and only the hold, with in-betweens at their true time, and look at the mouth in each.
- `alternating_steps.py <file>`: every second step about twice as big (made frames at 64 % instead of 50 %). Confirm in pixels on a crop WITHOUT the caption, since a still caption makes the measurement read zero. Repair: `shot_even.py` from the Humble job.
- `block_burst.py <old> <new>`: the picture breaks into square blocks for a few frames in a fast move. Weak source blocks that Topaz leaves faint get pulled up by `pre_sharp`, sharpening and the grade (Speed v8, 28.3-28.6 s). Repair in the finish: no sharpening over that span, eased in and out. It can miss mild cases, so fast hand and head moves are still looked at by eye.
- Taking a shot back to the real plate brings the source's colour noise with it: orange and blue specks in dark hair and on dark clothes after `pre_sharp` and the grade (Kai v5, S07/S14/S15). Clean the colour channels only, before the grade, and compare full size with the last version.

Note on `alternating_steps.py` (22 Dec): a 12-frame window that contains a hard cut can be flagged even though the motion is even (Speed teacher v8, 880-891, cut at 891). Check whether the stretch touches a cut before ordering a repair.
