# Rebuild order: a finished AW Short on real frames (hub, 22 Dec 2026)

Why: Affan, 22 Dec, on Paris and Tom Cruise: "there's just so many blobs of these like weird artifacts". Then on the first fix: "paris call her daddy
footage is now jittery af". So the picture is rebuilt with no warps and no stutter. Nothing else about the Short changes.

Read first: `README.md` in this folder, all of it. It has the commands. This page is the order of work and the traps that cost us a version each.

## Keep exactly as it is
Cut, sound, captions, labels, effects, zooms, grade, subscribe prompts, length. New version number; the old files stay. Never edit the shipped timeline: copy it.

## Order
1. **List the repairs made on the old plate** (RUN.md, `build/*.sh`, extra `stageA_*.mov` / `stageT_*.mov` files): painted-out banners and logos, blurred captions,
   a re-framed shot, a part made by hand. Each one is run again on the new plate. Dumbledore v4 lost its banner repair this way.
2. **Timeline copy.** Add the video setups missing from `pre_sharp`: 0.25 for harsh low-quality clips, 0.6 for clean footage (README rule 4).
3. **Stage A** with `stage_a_real.py`, one gpuq ticket. Then `hold_check.py`, then the repairs from step 1. Look at the repaired spots at full size. Then `hold_check.py` once more: a repair that paints every
   frame on its own breaks the hold pattern and Topaz goes rough (README, Dumbledore v5).
4. **Count the smoothing list.** Every video shot under about 50 real fps, slowed shots included. Write the list and the real fps of every shot into RUN.md.
   Stills and real 50-60 fps footage stay out. Paris v4 and Tom Cruise v4 were exported with 3 and 13 shots missing from this list.
5. **STOP. Send the hub the list and wait for its go**, so four jobs do not share the graphics card at once.
6. **Topaz** with `topaz_real.py --smooth ...`.
7. **Check the plate before the finish:** `jitter_all.py <timeline> <last version> <stageT>`, then `smear_check.py`, then every hand-over-face moment by eye.
   A shot over about double the old jerk, and over 1.5, goes back first. A real fast head turn is allowed: say so and show the frames.
8. **Finish**, then export exactly as the last version was exported.

## Check the finished file, then report once
- `jitter_all.py`, and `lost_fix_check.py <last version> <new version>`: look at every span it lists, side by side.
- Eight frames in a row at full size at the fastest head or hand move of every face shot, and across every cut.
- The lowest lip above the letters on every face shot, measured on finished frames.
- The bottom 300 px of every face shot: stretched filler 40 px at most.
- Frame count the same, sound md5 the same as the last version.
- `proof/NOTES_CHECK.md`: every instruction Affan gave on this Short, with the time where the file shows it, or "not done" and why. For every name label, and every
  shot a line says is a certain person or animal: the source, its date, and how we know who it is. A face that looks like them is not a source. Tucker v6 carried
  the wrong dog under his name since v1.
- Exports: the master and a review copy under 30 MiB in `X:\Claude Projects\Exports\`. Nothing to Final Renders.
