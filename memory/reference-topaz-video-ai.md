---
name: reference-topaz-video-ai
description: "Affan's Topaz Video AI 5.0.4 is installed and scriptable (its own ffmpeg with tvai_* filters); his Iris recipe is wrapped in workflows/topaz-iris.py — interpolation on every sample, Iris only for ≤1080p sources"
metadata:
  node_type: memory
  type: reference
  originSessionId: 4f6ff510-e01c-4ae4-a5c4-8388b194173e
  modified: 2026-12-05T09:50:20.658Z
---

**Topaz Video AI 5.0.4** (Affan says "Video AI 5"; a newer "Topaz Video" app also exists on the machine but he asked for
Video AI 5) is installed at `C:\Program Files\Topaz Labs LLC\Topaz Video AI\`, signed in, on an RTX 3060 Ti (8 GB).
Its own `ffmpeg.exe` carries the AI filters (`tvai_up`, `tvai_fi`, `tvai_stb`, `tvai_cpe`) and needs
`TVAI_MODEL_DATA_DIR` = `TVAI_MODEL_DIR` = `C:\ProgramData\Topaz Labs LLC\Topaz Video AI\models`. It has no libx264
(ProRes, FFV1 and NVENC only). Iris, Proteus, Artemis, Gaia, Nyx, Theia and Chronos models are downloaded.

**His recipe** (shown in the app on 2026-10-05, and identical to the commands in his own export logs under
`%APPDATA%\Topaz Labs LLC\Topaz Video AI\logs\*.tzlog`, which are the ground truth for the slider→CLI mapping):
Iris (iris-3), manual, fix compression 84, improve detail 73, sharpen 42, reduce noise 14, dehalo 20, anti-alias/deblur 14,
focus fix Strong (scale to ¼, Iris ×4), Chronos replacing duplicate frames (sensitivity 10 → rdt=0.01), full-frame
stabilization strength 50 (tvai_cpe pass, then tvai_stb ref-2 smoothness=6 full=1). His saved "Iris Preset" is in
`C:\ProgramData\Topaz Labs LLC\Topaz Video AI\presets\`.

**How to apply:** `python workflows/topaz-iris.py IN OUT [--out-scale 2] [--segments f1,f2,...]`. `--out-scale 2` keeps
his Iris values but outputs 2× (focus fix ½), which won clearly on the MFM vertical crops (2026-10-05 face test). Always
`--segments` at every cut and camera change of a spliced base, so the stabiliser and the interpolation never cross a cut.
Topaz appends a duplicate last frame; the script trims it. Speed: ~23 s of processing per second of 1080p→4K.
Related: [[project-onyx-sample-shorts]], [[feedback-sourced-stills-must-be-hq]].

2026-10-06: the frame-interpolation stage can DROP frames on near-static talking-head takes (8 of 26 lost on a webcam two-up), which desyncs the base. The script now redoes any take whose frame count changed WITHOUT interpolation, so the timeline never shifts; still check the ✓ line.

2026-10-06, Affan's rule: "still do topaz because it makes the footage very smooth; if the quality difference isn't there don't enhance but apply interpolation". So interpolation (replace duplicate frames) on EVERY sample, per take; Iris only where it visibly helps (≤1080p sources). Native 4K → `--no-enhance --no-stab` (~2.7 fps at 4K; Iris softened a 4K beard at phone size, the stabiliser shifted a tripod frame). Interpolation leaves frames without a repeat untouched (46.6 dB to the source).

2026-10-10: **replaying his Topaz app export's own commands from the .tzlog is BIT-EXACT.** For his AW shorts (whole
clip, no segments: cpe → `tvai_stb ref-2 … ,tvai_fi chr-2 …,scale=270:-1,tvai_up iris-3 x4 …` → h264_nvenc constqp 25,
then a second pass `tvai_up prob-4 w=1080:h=1920 compression=0.61 details=0.61` → nvenc qp 25) the headless replay
gave video frames with the same MD5 as his own Topaz files (`projects/aw-code-trial-parents/stageB/topaz_his.py`). So
"run Topaz like he does" needs no app and no click: copy the commands from his latest log. ~40 min for 44 s at 1080x1920.

Order matters: interpolation BEFORE Iris, in one pass (`--out-scale 2` without `--no-fi`). Iris output makes repeated frames non-identical, so Chronos run on an Iris file misses them (Rollo 2026-10-06: held webcam frames 30 % -> 15 % only).

**Login token can lapse mid-run (2026-10-24):** headless tvai keeps going but stamps a "Topaz Labs" WATERMARK (stderr: "Critical error refreshing token Could not establish connection"); only he can sign back in (open Topaz Video AI). Check a frame of every Topaz output for the watermark; afterwards re-run only the dirty step. Never work around the licence.

**Iris on SMALL faces reads "pasty AI-ish" (Affan, 2026-11-14, Speed Short review 2).** On a two-shot wide at fit, inside a letterbox band, Iris gave the faces a waxy look. Iris only where a face is LARGE in frame; a wide or a downscaled shot gets Chronos (interpolation) only. His preferred fix was to re-cut the wide on one person, zoomed in, with no enhancement. A head lock on a 30p-doubled-to-60p broadcast judders: rebuild the duplicate frames first (the job's `stage_a.py` `dedup`); smoothing the lock alone made it worse. Chronos-only can also drop a part's tail frame (75 of 76), so gate every part's frame count before a concat. Details: AW `LESSONS.md`, 2026-11-14 Speed section.

**Chronos-only on a magnified SD frame reads "still pixelated" (Affan, 2026-11-16, Dad review 1: "I don't know how it's still pixelated when you used Topaz").** Chronos on a Stage A frame that already blew 960x720 up 2.7x (or 480x360 up 3.4x) is no enhancement. What v3 shipped (PENDING his reaction, so not yet a rule and not a narrowing of the 11-14 "pasty" ban): Iris x4 (his values) on the source window at native size, read back by Stage A with anchor x k / scale ÷ k (`projects/mj-the-dad-he-never-had/build/hd_sources.py`), on two LARGE faces (Walters MJ, child Paris). Proteus at his values only blurred the blocks. Crop to the shown region before a 4K Iris pass when RAM is tight. Update this line once he reacts to v3.

2026-12-05 (GTA 49 thumbnail, Affan: the 360x240 clip in it was "very like pixelated and blurry"): `tvai_up=model=prob-4:scale=4`
on ~30 frames of SD **game** footage cleaned it far better than Lanczos (Iris looked flatter; ahq-12 milder). `download=0` stops
tvai fetching models. Pending his reaction. Script: `X:/Claude Projects/GTA 6/thumbnails/gta49-lore-eggs/topaz_frame.sh`.

## Moved from the MEMORY.md index (2026-11-06)
Affan's Video AI 5.0.4 is scriptable (workflows/topaz-iris.py); interpolation on EVERY sample, Iris only for ≤1080p (his rule 2026-10-06); --segments at every cut; replaying his .tzlog export commands headless is BIT-EXACT (2026-10-10); a lapsed login token = silent WATERMARK, check every output (2026-10-24)
