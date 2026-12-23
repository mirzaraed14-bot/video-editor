---
name: feedback-no-invented-frames
description: "Affan 2026-12-22 — 2-3 frame blobs and warps on faces (Paris's nose, Letterman's collar) block shipping; no optical-flow frames in AW Shorts, but 24-30 fps footage held in 60 fps stutters ("jittery af"), so it gets Topaz in-betweens; gates check frames AND motion"
metadata:
  type: feedback
---

Affan, 22 Dec 2026, on the Paris and Tom Cruise Shorts that the hub had already passed: "you can see literally Paris's nose warping like for two to
three frames ... just misses the whole video like misses the vibe ... it's definitely something that needs to be fixed before we ship these shorts".

**Why:** the engine's stage A invented about half the frames (optical flow, 30 -> 60 fps) and those frames tore; Topaz Iris on a quarter-size picture
sharpened the tears and pushed skin pink. The hub's sheets sampled every half second, so they could not show a 2-3 frame fault.

**Same night, the other side:** Paris v3 held real frames only, and Affan: "paris call her daddy footage is now jittery af". That footage is 24 fps
(jerk 7.18 against 0.93 before). The hub had passed it on stills without measuring motion.

**How to apply:** build AW Shorts with `lanes/chat-only/aw-real-frames/README.md`: every video shot under about 50 real fps gets Topaz in-betweens (held 30 fps under the head lock was 5-10 times rougher too), gentler Iris.
Measure motion with its `jitter_all.py` against the last version before anything is sent. A gate always includes 8 consecutive
60 fps frames at full size at the fastest move of each face shot. Never call a Short finished from half-second sheets alone.
A rebuild from the raw frames also drops every repair made on the old picture (Dumbledore v4: the painted-out TV banner came back), so list and
re-run those repairs first, and compare the new file with the last version using `lost_fix_check.py`. The order of work is in that folder's `REBUILD-ORDER.md`.
Related: [[feedback-aw-full-edit-house-engine]], [[feedback-motion-effects-need-clips]], [[feedback-verify-before-done-no-late-writes]].
