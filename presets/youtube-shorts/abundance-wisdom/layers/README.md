# AW picture layers

Reusable Abundance Wisdom Shorts layers, lifted from the 5 Dec 2026 style-upgrade demos
(`research/aw-style-upgrade-2026-12-05/`). Same pixels as the demos; every per-job value comes from a `spec` dict.

| File | What |
|---|---|
| `aw_layers.py` | the layers + the gold-caption helpers (`gold_fill`, `aw_text`, `glow_line`, `warp_mb`, `glass`, `tracked_text`, ...) |
| `matte.py` | person matte for `isolate` (`uv run`, writes a gray8 FFV1 `.mkv`) |
| `still_depth.py` | splits a still into people / backdrop planes for `depth` (`uv run`) |

**Adopted (5 Dec 2026):** `lens`, `isolate`, `depth` (Photo Depth), `reveal` (the "Hidden Answer"), plus the gold helpers.
**Not adopted:** `receipt` (Proof Card, waits on decision D2), `guess` (waits on D1). Kept for later.

## Call pattern
```python
import aw_layers as L
L.bind(F)                                    # F = the job's build/finish.py
img = L.lens(rr, img, t, spec['lens'], ctx)  # per frame; same for isolate / reveal / receipt / guess
L.depth_prepare(spec['depth'], ctx)          # once;  then L.depth_print(spec['depth'], ctx, t) per frame
```
`ctx['lens_src']` = lens footage frame [3,H,W]; `ctx['matte']` = person matte [1,H,W].

## Spec examples (Speed values)
```json
"reveal": {"y":1452,"pw":400,"ph":96,"cx":540,"t_head":27.47,"t_pill":27.58,"t_rev":28.78,
           "t_out0":29.0333,"t_out":29.3666667,"head":"MY FIRST BIG PURCHASE","answer":"A HOUSE"}
"lens":   {"cx":770.0,"cy":1432.0,"r":165.0,"s":1.9,"ox":540.0,"oy":920.0,"t_dot":10.02,"t_open":10.14,
           "t_exp":11.12,"t_end":11.433333333333334}
```
Full set: `research/aw-style-upgrade-2026-12-05/demos/speed_spec.json`. `depth` also needs `planes_dir` (absolute folder
with `fg_rgba.png` + `bg.png`).

## Engine requirements
`bind(F)` needs `R`, `R2`, `CG`, `XS`, `YS`, `W`, `H`, `FPS`, `DEV`, `LT_FONT` and `GOLD` in the job's `finish.py`. Every AW job
checked on 5 Dec has them (33 of 34; `katherine-day-michael-died` lacks `LT_FONT` / `GOLD`). `_ease` falls back to an
identical ease-out cubic. **`depth` also needs `card_assets()`, which only `speed-bought-mom-a-house` has so far:** build new
Shorts from that engine (or newer).

## Hook-up points in a job's `finish.py` `frame()`
- **isolate:** after the AE grade, BEFORE the graphics (untested there; the demo applied it to the finished frame).
- **depth:** write the moving print into the card's `lay` image before the card composites.
- **lens / reveal / receipt / guess:** after the existing graphics, BEFORE the captions.

Parity proof: see research/aw-style-upgrade-2026-12-05/demos/work/parity/PARITY.txt
