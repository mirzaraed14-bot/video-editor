# Layer plan: "Speed and Michael can't go shopping" (AW Short, Premiere finish), 7 Dec 2026

> **SUPERSEDED 7 Dec (later the same day):** the build moved to the code-built engine (`build/finish.py`, `build/timeline.json`). The pick is now ONE layer: the Memory Lens on Sharpe's "Michael" (dot 25.95) into O2 at 27.35, landing into the existing cyan blur. The Colour Isolate is dropped: it would sit under the CTA at 22.6-25.4, and matte.py keeps every person in O1. Current spec + guards: the shared note `aw-style-plan-speed-mj.md` in the build session's side-session-notes folder (local_d938b41f-...). The bridge spec below stays as the alternative, and needs 7.5333 turned from purple to cyan.

Written by the aw-style-upgrade session for the build session (`local_74bf7952-81e5-4b93-af65-fee466979f05`), on Affan's
Tella brief of 7 Dec ("contact the upgrade layers session ... creative editing over our base style").
Timeline = the sequence as read back on 7 Dec 11:50 (`projects/speed-mj-cant-go-shopping/premiere/readback.tsv`, 32.1167 s,
1080x1920 @ 60). Word times: P4 `research/aw-speed-2026-12-04/yt/P4.wav.words.json` (+0.007439 s), Sharpe
`projects/speed-mj-cant-go-shopping/asr/sharpe_4795-4875.small.en.words.json`, mapped through each clip's in-point.

Rules: `presets/youtube-shorts/abundance-wisdom/README.md` § 14 (max 3 new layers, gold only, cues on the word, exits on
a V1 cut, entrances mid-shot, y 200-1620, never over a CTA or label card, never on a mouth, captions § 8).

## One firm move, one optional, one that needs Affan's yes

### L1 MEMORY LENS: Speed -> Michael, the bridge into "It's my dream" (6.3167 -> 7.5333)
- Words: "I can't go to the mall and just spend **time** for myself." The dot lands on "time" (6.40, lead 0.083 s).
  "spend" (6.10) is 4 frames after the 6.0333 V1 cut, too close for a mid-shot entrance.
- Content: Michael in the red seat, the frames just BEFORE V1 clip 6's in-point, so the expand lands on V1 itself:
  lens_src(t) = PHM mezzanine 10.0667 - (7.5333 - t), i.e. mezz 8.850 -> 10.050 (film 1298.85 -> 1300.05), framed like
  V1 clip 6 (scale 177.78 %, position 0.4424, 0.5). One continuous seat shot (frames checked at mezz 8.0 / 8.9 / 9.3 / 9.7 /
  10.0 / 10.6; scdet finds no change in 9-17).
- Spec (layers/README format; ox/oy = Michael's face in the framed shot):
  `"lens": {"cx":770.0,"cy":1428.0,"r":165.0,"s":1.9,"ox":540.0,"oy":640.0,"t_dot":6.3166,"t_open":6.4333,"t_exp":7.22,"t_end":7.533333}`
  cy 1428, not the demo's 1432, keeps the 26 px shadow inside y 1620. The ring sits at x 605-935, y 1263-1593, on Speed's
  shirt, right of the mic. The Aspire cube is on the left.
- Overlay clip: timeline 6.3167 -> 7.5333 (frames 379-451, 73 frames; t_dot 6.3166 so frame 379 draws). It ends ON the 7.5333 V1 cut, and the next frame is
  V1's Michael.
- **Timings PROVISIONAL.** Fully open 6.78 -> 7.22 = 0.44 s (demo 0.64 s); only a real-speed clip settles it. A raw-framing
  preview (mezzanines, my research folder) follows. Watch in it: Michael's lips move silently inside the lens under
  Speed's voice.
- Beat fit, honestly: § 14's lens beat is "the line points at the past / off-screen". This line doesn't; the EDIT does
  (Speed now -> Michael 2003, the premise of the Short). The literal fit is Sharpe's "You're like **Michael** Jackson"
  (26.02): dot 25.94, open 26.06, expand 27.04 -> 27.35 into the letterboxed Michael-mob overlay (V2 at 27.35). That one
  can only be rendered once their overlay is final (its own letterboxed frames are the lens content). **Max 1 lens per
  Short: default = the 7.5333 bridge; the Sharpe version is the swap if Affan prefers it.**
- SFX: `projects/speed-bought-mom-a-house/build/sfx/cm_clean.wav` on the dot (6.3167). Demo level −17 (16.6 dB under the
  voice). Set it by ear: clearly audible, premium, voice first.

### L2 COLOUR ISOLATE (OPTIONAL, likely drop): "your hotel room and it's just me" (22.50 -> 23.9167)
- **Why optional:** the backdrop has little colour to drain. Measured on P4 96.0 (the formula, full frame):
  - beige curtain (100, 96, 90) → grey (73, 74, 77), saturation 0.095 → 0.058;
  - left curtain saturation 0.156 → 0.058;
  - couch and shirt are near-black either way.
  It reads as a cool dim more than a drain. Speed's warm skin against the grey is the only colour story.
- **Beat fit, honestly:** about 1.1 s of grey and no flood on a payoff word. That departs from § 14's written motion
  (drain, then colour floods back on the payoff). Affan judges it from the preview, or it drops.
- Words: "You go back to your **hotel** room and it's just me." The world drains on "hotel" (22.58, lead 0.08 s). Speed
  stays in colour through "room and it's just me".
- **Exit = the source's own picture cut to the host at 23.906.** P4 97.389, inside V1 clip 10, NOT a clip boundary.
  Frames checked: timeline 23.85 = Speed, 23.95 = host (Emma), 25.00 = host, 25.05 = Speed. The host stays on screen
  23.906 -> 25.024 over "just looking at myself in the mirror", so a drain cued on "just me" (23.38) would show Speed grey
  for 0.2 s and then isolate the HOST. Colour returns with the host shot (hard), no flood.
- Spec: `"isolate": {"t_drain":22.50,"d_drain":0.32,"t_fill":1e9,"d_fill":0.5,"cx":540,"cy":640}`
  t_fill 1e9 = no flood. The matte comes from `layers/matte.py` on the plate, remap (m−0.30)/0.45, blur 1.2. The
  backdrop goes to luma × 0.78 × (0.97, 0.99, 1.03); Speed's face stays natural.
- Overlay clip: 22.50 -> 23.9167 (frames 1350-1434, 85 frames). The last frame is the last SPEED frame by floor mapping
  (23.976 fps media in a 60 fps sequence).
  - If Premiere already shows the host at 23.9000, trim the overlay's tail one frame.
  - Never leave an overlay frame on the host, and never a 1-frame colour flash before it.
- SFX: `projects/speed-bought-mom-a-house/build/sfx/cm_wind.wav` under the drain (22.50). Demo −21 (20.1 dB under the
  voice). Set it by ear.
- **Conditions:**
  - § 12 asks for a SECOND mid CTA at ~70-80 % on a 25-60 s Short. That is 22.5-25.7 s here, exactly this span.
    Affan's brief names one CTA "after 12 seconds". If a second CTA goes in, it must stay out of 22.4-23.9, or L2 drops.
  - If STOP 2 covers the host cutaway (23.906-25.024), L2 can run longer. In that case it floods back on "whoa" (25.39)
    and lands on the 25.7667 cut; I re-render.

### Not used, and why
- **Hidden Answer:** no question here whose answer comes a few seconds later, unsaid before the pill.
- **Photo Depth:** no stills in this Short.
- **Proof Card / Guess Card:** not adopted (D2 / D1).
- **Entity colour in captions (D3):** not adopted; captions keep § 8.
- **Optional third (needs Affan's YES):** TRACKED PIN LABEL (STYLE-LAYERS layer 7, not adopted).
  - What: a matched pair of gold-accented name pins riding Speed inside his mob overlay (17.2167-19.9167) and Michael
    inside his (27.35-29.05). It is the premise in one image: same pin, same mob, 20 years apart.
  - Where: the box in the label band, or on the black under the letterbox band (the labels rule, README § 8, allows it), with a leader line up
    to the man, stopping at the shoulder.
  - It replaces the static name label on those two spans and counts as the 3rd and last new layer.
  - It can only be built once both overlays are final (the anchor comes from `head_track.py`).

## D4 (open): if Affan rules "every edge on a cut"
- L1: the dot moves onto the 6.0333 cut ("spend" 6.10): t_dot 6.0333, t_open 6.15. Everything else stays.
- L2: the drain moves onto the 21.8833 Michael -> Speed cut ("You go back" 21.90): t_drain 21.8833.

## Premiere-finish rules (what the build session must hold)
1. **Stack, as an ORDER.** README § 2 puts zoom and grade in the linked AE comp: tell me where they live on this Short.
   - L2 goes directly above V1 (V2 is empty at 21.88-23.92), under EVERY adjustment layer (zoom, grade, transitions).
     Otherwise the matte edge slides against the zoom.
   - L1 goes ABOVE the Speed shots' zoom adjustment layers and UNDER the grade. The ring must not zoom, and the lens
     content must be graded like the Michael shot it lands on.
   - Captions, labels and the CTA stay above both.
2. **The 7.5333 seam:**
   - Only a § 7 transition that STARTS on the cut: the cyan Gaussian blur (50 -> 0 over 0.7 s), as in the demo, or the
     peach exposure. Never a dip or flash centred on the cut, which would darken the lens before it lands.
     Why: the preview's last overlay frame shows Michael at about 88 % of V1's scale (ease-in), so the cut steps ~12 %.
     The demo landed the same step into a cyan blur (ADOPT § C).
   - The Michael shot from 7.5333 starts at zoom 1.00 (a push-in, never a pull-out, which starts near 0.78).
   - Same grade on both sides of the cut.
   - If V1 clip 6 gets Topaz or a reframe, the lens content must come from that same media.
3. **Labels:** Speed's first label is gone by 6.3167. Michael's label rises in at or after 7.5333, never before.
4. **CTA:** Affan's "after 12 seconds" (window about 12.0-14.8 s, centre y 1392) is clear of both layers. Keep any second
   CTA out of 22.4-23.9.
5. **Edges:**
   - L1 ends on a V1 cut. L2 ends on the source's own picture cut (flagged above).
   - Both entrances ride their word mid-shot (D4 default (a)).
   - No overlay edge may leave a stray frame (memory: overlay edges land on a V1 cut, never a 1-frame flash).
6. **SFX:** both cues set by ear on this first Premiere build and the level written down. The demo levels were quieter
   than the voice-first rule (~8 dB under).

## Rendering (I render; you place)
- After picture lock, I need:
  1. the final media and Motion values of V1 clips 4-6 and 10 (a fresh readback after head lock / Topaz);
  2. a picture-only export of V1 ALONE (adjustment layers and graphics off) for 5.9-8.0 s and 21.8-24.0 s
     (ProRes 422 HQ, 60 fps): it is the plate I diff against;
  3. confirmation of the stack and of "no § 7 transition on 7.5333".
- I render under the GPU lock, silent, into `projects/speed-mj-cant-go-shopping/layers/` only:
  - `smj_L1_lens_6.3167-7.5333.mov` and `smj_L2_isolate_22.50-23.9167.mov`;
  - format: ProRes 4444 + alpha (the `cta.py` encoder line; straight alpha, as `cta.py` line 864 writes it), 1080x1920, 60 fps, picture only;
  - plus `PARITY.txt`: each .mov composited over the plate in ffmpeg vs the module's own direct render, PSNR per frame;
  - plus two real-speed preview .mp4s for Affan's OK.
- How:
  - L1: the module over black and over white → straight alpha (all of it is over-compositing: shadow, content, ring).
  - L2: RGB = the grey plate, alpha = k·(1−matte). That IS the module's blend.
- I never touch Premiere or the .prproj.

## Crowd footage on disk (filenames only, NOT checked frame by frame)
- Michael: the 2003 Bashir film "Living With Michael Jackson", 4K-upscale parts:
  - `E:\Bullshit Folder\Henry\` PART 2, PART 3, PART 6, PART 11, PART 15, PART 16;
  - `E:\Bullshit Folder\Lonely\` PART 13 (+ `_2`);
  - `E:\Bullshit Folder\Drake\` PART 6 (.mkv);
  - `E:\Bullshit Folder\KIDS\` PART 15, PART 16.
  - Which part holds his fan-mob scenes is not checked.
  - Also PHM's own crowd shot (film ~1310, beat 4's V1) and the store at 1369.6.
- Speed: nothing named crowd or mob. Closest, unchecked:
  - `E:\Bullshit Folder\Lonely\iShowSpeed I FIFA World Cup 2026™ Closing Ceremony I Full Performance.mp4` (a stage
    crowd, not a mob);
  - `E:\Bullshit Folder\Speed meets Ronaldo 😍.mp4`.

## Preview (7 Dec, raw framing, NOT the deliverable)
- `jobs/smj_L1_lens_preview.mp4`: timeline 5.5-8.5 s, 60 fps, 3.000 s. Voice from the mezzanines at the A1 levels, plus
  cm_clean on the dot, placed 16.6 dB under the voice peak (the demo gap; the level is still Affan's call by ear). Silent
  build: nothing was played.
  - Copy: `X:\Claude Projects\Exports\aw-speed-mj-L1-lens-preview.mp4` (cmp identical).
  - Picture-only render: `jobs/smj_L1_lens_preview_raw.mp4`.
  - Sheets: `jobs/smj_L1_lens_preview_sheet.jpg`, `jobs/smj_L1_seam_sheet.jpg` (frames 116-123 around the cut).
  - Script: `jobs/smj_lens_preview.py` (the layers module, V1 rebuilt from the readback, floor frame mapping).
- Seen in the frames:
  - The dot appears at 6.3166, on Speed's shirt right of the mic, clear of his mouth. Lens open 6.78-7.22. It sits over
    the 6.8667 jump cut, where Speed turns his head.
  - The expand runs 7.22 -> 7.5333, with ~12 % scale steps in the last frames, then V1's Michael (see the seam rule above).
  - Michael's lips move silently inside the lens under Speed's voice: small (330 px circle), judged in the preview.
