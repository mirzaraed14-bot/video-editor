# Effect builders: shared rules (smj-v2-menu, 7 Dec 2026)

You build ONE OR TWO effect-demo clips on the finished AW Short "Speed and Michael can't go shopping" (1080x1920, 60 fps,
32.1 s). Affan (the channel owner) called the last style pass "cheap AF": these clips must look EXPENSIVE: clean, crisp,
physically believable motion (ease, overshoot, motion blur on fast moves, soft shadows), never a template or meme look.

## Tooling (already built and verified; read these first)
- `tools/fxh.py`: `render_clip(t0, t1, out, hooks=..., sfx=[...])` renders frames through the job's OWN `finish.py`
  (grade, zooms, transitions, captions, CTA pill, mix audio) with the old Memory Lens OFF. Hooks: `post_graphics(rr,x,t,n,layers)`
  (after all graphics, BEFORE captions: the normal slot for a new layer), `pre_grade(rr,x,t,n,sh)`, `transitions(x,t,orig)`,
  `src(n,x)`, `post_captions(rr,x,t,n)`. `strip(clip, f0, f1, out, w, cols, step, label_off)` = a frame strip for checking.
- `fx/fxlib.py`: helpers: easing (`ease_in/ease_out/ease_io/back_out/lerp`), `engine_frame(n, transitions, captions)` (one
  finished frame, e.g. to freeze or to measure), `stage_frame(n)`, `place(layer4, cx, cy, s, rot)` / `place_mb(...)` (an RGBA
  premultiplied layer of any size posed on screen, with motion blur), `shadow`, `over`, `rgba_from_pil` (PIL -> layer),
  `sfx_on(name, hp=)` (a library SFX trimmed to its attack so it lands exactly on its cue time), `tonal_prominence(path)`.
- `fx/e07_photo_alive.py`: a finished example effect (study its structure: build() assets once, pose(t), a hook, main()).
- Torch tensors are [3,H,W] float 0..1 on cuda; `F` = the job's finish module (F.XS / F.YS pixel grids, F.LT_FONT = his
  caption font Gretaros, F.GOLD = his gold gradient), `R` = the render lib (R.sample, R.blur, R.fast_blur).
- Fonts: `assets/fonts/` (Inter-Bold.otf etc.), `C:/Windows/Fonts/segoeui*.ttf`. Draw text/shapes with PIL at 2x and
  downsample (see aw_layers.box_layer in `presets/youtube-shorts/abundance-wisdom/layers/aw_layers.py`).

## Running
From the repo root `X:/Claude Projects/video-editor-client/video-editor`:
`bash projects/_onyx-batch2-2026-10/lock.sh gpu "$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" research/aw-style-upgrade-2026-12-05/jobs/smj-v2-menu/fx/<your_script>.py`
The GPU lock is shared with other builders: it waits. Renders run ~6 fps. Never run two GPU jobs at once yourself.

## Hard rules
- Write ONLY inside `research/aw-style-upgrade-2026-12-05/jobs/smj-v2-menu/` (scripts in `fx/`, clips in `clips/`, scratch in
  `work/`). The job folder `projects/speed-mj-cant-go-shopping/` is READ-ONLY. Never touch Premiere. Commit nothing.
- Work in SILENCE: never play audio or video. Check pictures with strip sheets / single frames (Read the jpg), audio with numbers.
- No downloads, no YouTube, no Instagram.
- Channel rules for every clip:
  - never cover the speaker's face (eyes/mouth) with a graphic; the caption band (about y 1040-1140 on these shots; check
    your frames) stays clear; short-form safe zone: no key visual above y 200 or below y 1620;
  - labels sit LOW (top of a label about y 1260-1280), never in the top band;
  - no white flash or exposure lift over a FACE (his rule: no effect washes a face or whitens dark skin); small local flashes
    in a crowd are fine;
  - overlay edges land on V1 cuts or inside a shot, never a 1-frame stray frame at an edge;
  - EVERY graphic entrance gets a crisp, premium SFX (library `assets/sfx/`, or `projects/speed-bought-mom-a-house/build/sfx/`
    cm_*.wav soft Epidemic whooshes): refined, never goofy/cartoon/meme/"magic"; run `tonal_prominence` on each cue and
    REJECT anything over 20 dB (e.g. `UI Notification.wav` measures 58 dB: rejected); levels 8-14 dB under the voice peak
    (`peak_db_under_voice` in the sfx dicts), whooshes at the quiet end; high-pass hits at 100-200 Hz (`hp`).
- Check your own clip before reporting: a strip of the fastest-moving span at every frame or every 2nd frame, and full-size
  frames of the key moments; fix what looks cheap (jaggies, pops, wrong timing, a stray frame, an effect drawn over the
  caption). Iterate until it looks premium. Report what you could not fix.

## Report (under 250 words)
Clip path(s), what the effect does with exact times, the SFX used with levels and tonal numbers, rule checks done, and any
open problem. Don't send me prose about how good it looks: numbers and facts.
