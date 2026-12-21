# AW full-edit REVISION brief (20 Dec 2026, ~17:15 PKT) — all eight Shorts

## Why v1 failed (Affan, 20 Dec, after watching all eight)
His words, verbatim: "This is literally not my style", "this is not even the base editing forget about the creative
direction", "these are not even drafts and you're portraying them as final renders", "how can you make eight 8 abundance
wisdom shorts with creative visualization eight of them with 3% usage", "go in revise all of these shorts for God's sake
see the base style abundance wisdom style that we do on top of that I want creative visualization creative effects unique
effects in each of these shorts".

Measured cause: none of the eight ran the house engine. No `build/chain.sh`, no Topaz, no head lock, no grade; several
built a "lean engine, one PIL+ffmpeg compositor" instead (Damon RUN.md), Tucker skipped "head lock + Topaz (not in lean
budget)", Paris skipped the grade. The hub's build message pushed "about 1.5 %", "lean" and "at most ONE review round",
and the hub passed the results on without comparing them to an approved Short. That is on the hub, and it ends here.

## The reference (what "AW base style" means, measured)
- **The look to match:** `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\Hermione Final YT.mov` (shipped, 18 Dec).
  It is frame-for-frame `projects/hp-literally-the-trio/outputs/hp-literally-the-trio.v2.mov` (2164 frames, 60 fps,
  1080x1920).
- **The engine that made it:** `projects/hp-literally-the-trio/build/` (`chain.sh`: stage A -> caption pass -> Topaz ->
  match-cut eyes -> stills; `make_timeline.py`, `fx_hp.py`, `covers.py`, `mix.py`, `finish.py`, every `gate_*.py`,
  `qa.py`, `motion_qa.py`, `mouth_sync.py`, `picture_sync.py`). Read its RUN.md for how it was run and what broke.
- House style rules: `presets/youtube-shorts/abundance-wisdom/SESSION-START.md` § House style, `README.md` (§ 12 CTA,
  § 13 stacked splits), `SOP.md`. Memory: `feedback-aw-shorts-base-plus-creative`, `feedback-captions-just-below-lips`,
  `feedback-aw-transition-zoom`, `feedback-aw-overlays-recognisable-crisp`, `feedback-head-steady-across-cuts`,
  `feedback-no-stray-frames-at-overlays`, `feedback-sfx-on-every-graphic`, `feedback-premium-sfx`, `feedback-labels-at-bottom`.

## Built in code only (Affan, 20 Dec ~17:30, verbatim)
"and all of these will be built natively in claude i dont wanna see some BS where you're making it in premiere or some shi"
So: the whole edit is built in code (the kit's python + ffmpeg, and the kit's own scripted Topaz pass). No Premiere and no
After Effects at any stage: no sequences, no placing, no readback writes. The deliverable is the file in Exports.

## How to rebuild
1. **Rebuild, don't patch.** Fork the reference kit into a NEW folder in your job (`build_v2/`), with a FORKED_FROM.txt.
   Never grade, Topaz or re-composite your v1 renders. Reuse only: your raw-cut readback / cuts, `DIRECTION-TELLA-1220.md`
   (his notes win), the caption words, and the overlays already sourced.
2. **Base style = everything the reference has**, at the reference's numbers:
   - Topaz pass and head lock (head steady across same-camera cuts), as the kit runs them (gpu.lock, never parallel
     large-v3).
   - Zoom table: one push-in per shot change that speeds into the cut; no sine ease, no flip-flops, no same-camera punches.
   - Transitions as the kit does them; letterbox inserts with the white edge lines; saturation / black-and-white keys on
     emphasis beats.
   - The house grade as in the reference. AW is a faceless channel, so the grade APPLIES here (the "faceless-only" memory
     means never on Affan's own face or a client's face brand).
   - Captions: house style (max 3 words, about 1 in 3 coloured, glow as in the reference), base just under the lips: faces
     at about y720-780, captions about y960 (his Tella note for all videos).
   - Name labels LOW (top y1260-1280) with the role line, like "DOMINIC McLAUGHLIN / HBO'S NEW HARRY".
   - Subscribe CTA: 2 subtle mid prompts with the cursor, end screen OFF.
   - SFX on every graphic (crisp, premium, never goofy); no music bed; master −14 LUFS, true peak ≤ −1 dBTP.
3. **Creative layer, unique to THIS Short.** At least 3 named moves from `research/effects-catalog/CATALOG.md` (FX codes),
   built to his Tella notes. BEFORE you render the creative layer, send the hub the list: move, FX code, timestamp, why
   it fits this line. The hub checks the eight lists against each other so no two Shorts lean on the same tricks. Keep
   building the base style while the hub reads it; the hub answers only if something must change.
4. **Done = the kit's own gates, all PASS,** plus these proofs in `proof/`:
   - full-size (1080x1920) side-by-side stills, yours vs `Hermione Final YT.mov`, of: a face close-up (grade + Topaz
     detail), a caption + label frame, a letterbox insert, a CTA frame;
   - a real-speed 60 fps clip (silent) of your busiest 4 s span;
   - ebur128 integrated + true peak of the master.
   If a gate cannot pass, say which and why. Never call it finished: the hub decides that after its own check.

## Budget (real numbers, not the lean ones)
A Short built fully in code measured 4-6 % of the week (`memory/reference-usage-costs.md`); Topaz runs ~30 min per Short
and is serial through gpu.lock. Check `get_usage` at each stage boundary. **At 97 % stop at a clean checkpoint**, write
the RUN.md "▶ STATUS: resume here" block, and report; the hub restarts you after the Monday 07:00 PKT reset. Do not cut
a stage to save usage: stop and resume instead.

## Delivery
- Master as `<name> v2` in `X:\Claude Projects\Exports\` (v1 untouched), plus a review copy under 30 MiB.
- Nothing to Final Renders (his OK per Short, after the hub's check). No Premiere writes until the hub says so.
- Work silently (ffprobe/ffmpeg only). One message to the hub at the end: paths, gate outputs, the proof files, the
  creative list as built, anything not done and why, usage at start and end.

## What the first three taught (Thor, Damon, Humble, 21 Dec): every rebuild follows these
Affan's notes and the hub's full-size checks on the first three. Each one cost a re-render, so build them in from the start.
1. **No dark empty area, ever.** A speaker is EITHER full screen (picture runs to every edge) OR in a CENTRED letterbox
   band with one glowing line on top and one at the bottom, the lit blurred twin around it. Never a top window over a
   dark blurred half, never a fade to black at the bottom to hide a banner. (Affan on Humble: "the below-half ... is dark
   and empty"; "don't you actually watch the video you make".) A source too small to fill the frame at the lip lock goes
   in the band (Thor: Mackie).
2. **Burned-in banners, logos, date chips, podcast bugs:** a feathered blur box over just that element, wherever it
   appears (band AND twin). No readable promo letters anywhere. (Affan: "blur this out because like this is promotional
   stuff".)
3. **Captions sit at ONE y for the whole Short**, through every insert, photo, split and transition. (Affan: "Caption
   should constantly be just one place only.")
4. **A black-and-white key holds through everything inside its span**: light leaks and transitions inside it are made
   neutral too, so no colour shows until the span ends.
5. **Head top at or below y210 on every frame**, and match Hermione's measured placement (hair top median ~y464), with
   faces NOT smaller than Hermione's (measure eye-to-chin on both files).
6. **No FX-15 Red Ink Bleed** (Affan on Damon: "Remove the red blob"). Any effect that renders as a flat shape reads cheap:
   test one frame at full size before the render.
7. **Watch your own render**: before the finish render AND on the delivered file, look at a contact sheet of EVERY
   half-second at a size where the top band, the bottom edge and the caption line are visible. Fix what you see first.
8. **One heavy step at a time on this PC.** Every heavy step (Topaz, finish.py render/stills, chunk renders, big encodes)
   goes through `lanes/chat-only/gpuq.sh <label> ...` (never `gpuq-first.sh` unless the hub names your job). Never run two
   heavy steps of your own at once: three builds rendering in parallel froze Affan's PC on 20 Dec.
9. A Topaz re-run can silently reuse cached parts: clear `renders/topaz` when the plate changed (Humble).

## Order (Affan 20 Dec ~18:15: "Give me 3 fully built shorts so that I can upload for the day, and then the rest we can do when the reset hits")
TODAY: Thor (pilot, running), Damon and Humble (started ~18:15, in parallel; Topaz is serial through gpuq). Stop cleanly
at **98 %** for these three. Worked example of the fork: `projects/doomsday-cast-thor/build_v2/RUN.md` (its Gotchas line).
AFTER the Mon 21 Dec 07:00 PKT reset: Tucker, Kai, Dumbledore, Paris, Mackie (stand-in slots swap in once YouTube clears).
**21 Dec ~08:25, Affan:** "I want to start the other shorts as well, because in total there were 8 shorts that needed to be
revised. So start the other shorts to be like properly rendered and made as well." -> Tucker, Kai, Dumbledore, Paris,
Mackie start now. GPU order: Humble v3 first, then Thor v3 and Damon v3, then these five, first come first served.
