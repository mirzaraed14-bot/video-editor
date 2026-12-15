# BRIEF: the full edit of "Bomb Dog's Last Pup Cup 💔" (AW Short, out-of-niche TEST)

**His go (15 Dec 2026, typed in this session):** `https://www.tella.com/video/video-editing-walkthrough-760n80k9` + "start the build".

## Sources
- **His Tella walkthrough (4:42, recorded 15 Dec ~12:13-12:18 PKT):** `walkthrough/guide.mp4` (fetched with curl + ffmpeg, no browser, nothing played),
  transcript `walkthrough/guide.txt` + `guide.words.json`, frame sheets `walkthrough/sheet_*.jpg`, monitor crops `walkthrough/mon_*.jpg`.
  The screen audio was NOT muted: his cut plays under his voice (~2-31 s, 45-62 s, 94-140 s, 146-153 s, 170-239 s). His own words are
  the lines starting at 34.0, 37.2, 40.0, 64.7, 72.8, 141.9, 155.6, 159.7, 163.2, 177.98, 181.0, 191.7-196.2, 202.9-207.5, 219.5, 239.3-269.0, 271.5-278.1.
- **His live timeline, read-only 15 Dec 12:20 PKT** (`premiere/readback_1220.tsv`; my own raw cut is `premiere/readback.placed.tsv`).
  It is **45.183 s**, not my 53.500 s: he trimmed after recording (the recording's program monitor reads 53:30 from start to end).
  Clip-by-clip words and pauses: `analysis/his_cut_words.md`. **Re-read and diff his timeline right before the render.**

## His timeline = the picture lock (his edits are decisions)
- He **deleted the whole tumour block** (row 5 "Dorka just had a vet visit ... she's getting a pup cup", its cover C5 and the label).
- V1 clips 0-4 (rows 1a-2c) are **identical** to my raw cut. What he changed in that stretch is the **C1 cover** (Dorka on her seat): its out moved
  4.733 -> **4.800** (4 frames longer, hiding the first frames of 2a where the camera snaps: his words 177.98-183.25, "Extended just a little bit
  because the camera was snapping") and its Position y is now **0.4594** (about 78 px up: his "we'll have to move this little bit up" for the captions).
- He **trimmed 2d** (out 24.23) and **split row 4 and its cover** into two clips each (22.783-24.733 / 24.733-26.250); the guitar cover now sits at
  Scale 124.78 over his selfie, hillside cover at 177.78.
- He left a **letterbox demo** on V1 clip 7 (17.550-19.517, Scale 79.26: the whole Dodo picture, full height, in a 1080-wide window = his
  "It's gonna be like this"). It still carries my pan keys: they go (item N3).
- V1 holds a gapless picture (0-45.183); V2 = covers C1, C2, C3 (2.467-4.800, 8.467-11.100, 11.100-14.833), hillside (19.517-22.783),
  guitar x2 (22.783-26.250), pup-cup-on-grass C6 (28.050-29.733); V3 = the end text (42.683-45.183). Music: none on his timeline (the Dodo bed is the source's own).

## His notes, mapped (guide time -> his words -> what the build does)
| # | guide | his words (short) | where in his live cut | build |
|---|---|---|---|---|
| N1 | 34.0-37.9 | "Gonna cut this up. Little bit too [many] pauses." (monitor: the dog-with-bandage cover C3 over 2d) | 2d, "for the ..1.14.. last hour or" | tighten **only that gap** (1.14 -> ~0.20 s) and shorten cover C3 by the same amount. The other in-clip gaps (0.90, 0.68, 0.52, 0.48, 0.38, 0.32, 0.30) sit mostly in the goodbye rows he said "will stay the same": left, and offered in the hand-off. His 2d out (24.233) drops "or so": measure the edge for a sliver of "or", flag it, do not move it |
| N2 | 40.0-43.9, 64.7-74.9, 202.9-209.5 | "This footage will be in letterbox. It's gonna be like this. This as well." ... "same goes with this footage" ... "Letterbox. Letterbox as well. Letterbox." | all Dodo picture: 3a (14.833-19.517 incl. his demo), 3b + hillside cover (19.517-22.783), row 4 + guitar x2 (22.783-26.250) | AW letterbox: the Dodo picture only (its pillar bars and logo cropped away), blurred twin behind it (never black), white glow line on the picture's edge. His demo window is 1080 x 856 (Scale 79.26); mine is the picture's own aspect, bottom rows cut so the baked subtitle ("I got paired up with Dorka ...") is not printed under our captions |
| N3 | 66.8-67.2 | "remove the keyframes" (said over 3b, "...she has the best nose out of all the dogs") | V1 clips 6, 7, 8 (my pan keys) | no pan keys on any letterboxed Dodo shot: static band |
| N4 | 155.6-156.8 | "Make sure to just blur this out." (monitor: his own title "Saying goodbye to my soul dog") | 0-2.467 and 4.800-~6.0 (the title is burned in until source 8.35 s; C1 covers 2.467-4.800) | blur the title where it shows (a soft Gaussian patch over its box, feathered edges, following the shot's zoom); nothing else blurred |
| N5 | 159.7-166.2 | "Put the captions somewhere here [cursor at y ~1135, centre x, under his chin]. If the captions are here, we'll have to move this little bit up." (monitor at 164 s: the C1 cover) | hook / his face shots; C1 | captions = the AW base line just under the lips (centre ~y1135); **C1 keeps the idea of his move up** (his Position y 0.4594 = 78 px); QA found the caption line still across her muzzle, so the build lifts C1 to Y 682 (200 px) and the ending take (c15, c16) to Y 750; revert = `POSY` in `build/make_timeline.py`, so the caption line clears Dorka's face; the strip C1 exposes at the bottom is filled (never black) |
| N6 | 181.0-183.3 | "Extended just a little bit because the camera was snapping." | C1 out 4.733 -> 4.800 | already in his timeline: C1's exit becomes a mid-clip switch at his frame (288), as he left it |
| N7 | 191.7-196.2 | "And there's ... And if possible ... Okay, it's not possible. Nothing more they can do about it." | 2c | he tried to cut "and there's" and could not: **2c stays whole** |
| N8 | 219.5-222.2 | "This will stay the same. And then just fade to ..." | rows 6-8 (pup cup, car ride, goodbye) | picture and words unchanged except N1 gaps |
| N9 | 239.3-245.9 | "fade to zero saturation when the text appears: Dorka passed away on 11 December 2026" | the last clip, 42.683 (text) -> end | saturation keyed from 1.0 to **0.0** (eased, ~0.8 s) starting as the text fades in; the text stays white |
| N10 | 245.9-264.8 | "also slow the footage down, keyframe it so it goes from normal, starts to go slow, slow, slow and like 50 % slow ... make sure it's interpolated ... very smooth slow motion" | the last clip (Dorka close-up with his hand), file 75.0-77.4 (+ up to the video's own tail if needed) | speed ramp 100 % -> 50 % across the clip (linear in time), **frame-interpolated** (stage A optical-flow in-betweens, then Topaz Chronos), no stutter, no duplicate-frame jitter; the clip keeps its 2.4 s on the timeline (source 75.0 -> 76.8, the voice is NOT stretched); the end text appears in its last 1.5 s |
| N11 | 268.1-269.3 | "and then just fade to black" | the end | picture fade to black over the last ~0.7 s; sound fades with it |
| N12 | 271.5-278.1 | "start the build. Make sure to keep the base style and then on top of that you do creative effort." | whole Short | AW base kit (below) + the creative moves above (N2 letterbox, N9, N10, N11) |

## "Creative effort on top" (N12) = ONE approved move, restrained for a grief Short (HUB gate 5: a move he has already seen, removable)
See `CATALOG-PASS.md`. **E17b warm light leak** across the cut into the Dodo "how they met" footage (his cut 14.833, 14.033 after the pause trim),
faceless on both sides. E05 is NOT used (the ending is one continuous take). Plus his own ending (N9 grey, N10 slow, N11 black). E17b is removable by
emptying `picks` in `build/layers.json`.

## Not in this build (HUB DELIVERY GATE item 1: nothing his walkthrough did not ask for)
No photo stills, no music bed, no extra cards. The **base kit** brings: Topaz, head lock on same-camera jump cuts,
zoom per shot, the AE grade look, glow bars, captions (+ the CapCut caption pass), the two subscribe pills, SFX on every graphic (the pills, the label), the
voice-first mix. Labels: the three of the raw cut that still have a shot (`@dorka_bel`, `How they met · Afghanistan (credit: The Dodo)`, `Her last Pup Cup`).

## Open calls for him (non-blocking, in the hand-off)
1. His letterbox demo is 1080 x 856 with the Dodo subtitle printed; mine crops the subtitle away (so it never sits under our captions). One line to revert.
2. The pause trims beyond the one he named (N1).
3. The CTA pills (the base kit says every AW Short has two) on an 45 s grief Short: place them off the end and off the label; he may drop both.
4. The end text styling is the raw-cut one (white Montserrat, soft shadow, low band); it will fade with the picture to black.
5. Out of niche: SOP rule 1 passes on HIS cut with a thinner margin: pw8AGnc1ulk **74.7 %** (lastday_a 52.3 + lastday_b 22.4), The Dodo 25.3 % (`source_share.py` on `premiere/readback_1220.tsv`; my raw cut was 64.3 %); rule 3 passes, rule 6: the Short opens on his spoken hook and ends on a text + picture, not a spoken payoff.

## Better than the last one of its kind (Gambon x Felton, 8 Dec)
Every move lands on a measured word or on one of HIS V1 cuts (frame-checked); the slow-motion ending is proved on motion (no duplicate frames,
even step sizes, no ghosting on his hand), not on a still; his title is blurred, not covered; the strip C1 exposes is never black.

## Cost (quoted before the build, SESSION-START)
Fully in code, this is the AW "full edit" job type: about 3-5 % of the weekly cap (about $65-110; 1 % = $22), most of it context x turns, none of it GPU.
Stay inside 5 %. Batch steps, no subagents, image reads only as contact sheets.
