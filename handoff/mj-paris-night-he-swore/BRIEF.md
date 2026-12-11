# BRIEF: the full edit, "The Night Michael Jackson SWORE" (AW Short)

**His go:** the Tella walkthrough `https://www.tella.com/video/affans-video-9hvg7yqf` ("Michael Jackson Video Editing Guide",
recorded 10 Dec): "so yeah start the build i'm going to the gym make sure that you do creative effort on this ... on top of
the base style you need to do more". Transcript `review1/work/guide.txt` (+ `guide.words.json`), video `review1/dl/video/guide.mp4`.

## His timeline = the picture lock (his edits are decisions)
Read 10 Dec from his live sequence (`review1/his_cut.json`; words of his cut `review1/work/hiscut.txt`). **47.633 s**,
20 V1 + 6 V2 clips (V2 = overlay slots), A1 identical. He **deleted the Call Her Daddy beat** (all Zane Lowe now) and laid
`Modjo - Lady (Hear Me Tonight)` on A2 (tl 0-45.6, from media 3.65). **The render ships with NO music** (memory
feedback-music-is-his-job); his track only times the edit. Premiere stays READ-ONLY.

## His notes, mapped
| # | his words (short) | timeline | build |
|---|---|---|---|
| N1 | "a lot more upbeat and fun" + zooms "just subtly more strong than usual" | whole | the house push-in table, travel x ~1.2 |
| N2 | "old footage of Paris ... not so little ... where she can actually talk, 12 13 14" | V2 1.650-3.083 | `Paris Jackson First Interview about Michael Part 01.mp4` (1920x1080, about 2012), talking and smiling |
| N3 | "Michael Jackson and Paris together ... a video overlay that's amazing" (picture + Higgsfield only as fallback) | V2 3.083-5.850 | real home video: Private Home Movies 4495-4501 (Michael walking hand in hand with little Paris; the broadcaster blurred the children's faces), or a cleaner home-video pull |
| N4 | "artificial image of little Paris and Michael ... from behind ... porch ... thunderstorms in the distance ... letterbox, don't zoom it too out" | V2 12.883-15.617 | Higgsfield image, letterbox |
| N5 | "no early here [overlay], Paris as is" | 15.617-19.183 | face only |
| N6 | "artificial image of Michael ... camera inside the room ... the door ... dimly lit ... holding this lantern ... spooky but funny ... black satin night suit ... old Michael ... classic Michael Jackson sound effect ... at the end ... full screen" | V2 19.183-22.683 | Higgsfield image, FULL screen 9:16; "hee-hee" near the end of the overlay |
| N7 | "little Paris and Michael again from behind ... by a main road ... private property ... cinematic" ("so that we can see their face" = most likely "can't") | V2 27.533-30.950 | Higgsfield image, letterbox, faces not shown |
| N8 | "this camera is snapping ... cut this out" | ~37.6 | already trimmed by him (V1-16 ends 37.617); V1-17's first 0.75 s (the source's Zane cutaway) is held on ONE static framing |
| N9 | "when she says shit I fucked myself up, impersonating Michael, gray it all out, zero saturation" | ~44.0-46.73 | saturation 0, captions stay in colour |
| N10 | "then exposure flash and into this guy laughing and then just end" | cut at ~46.73, end 47.633 | exposure flash on that cut, back to colour on Zane; no fade, no end screen |

## Standing rules that apply
Captions: Gretaros caps, 1-3 words, ~1 in 3 coloured, no commas/full stops, beat 1 IN QUOTES (she reads a comment), one base
just under the lips. Swears kept whole but **beeped**, captioned SH*T / F*CKED. Subscribe pills x2 (README 12), END SCREEN
off. SFX on every graphic, refined (no cheap ones: his 7-8 Dec notes), voice first. No minors beyond what he asked for
(Paris herself); the ZL wide shot after source 2321.57 is never used.

## Catalog pass (CATALOG.md read; all 79 stills and 58 motion strips viewed, `review1/catalog/strips_0..3.jpg`)
- **Fit this video AND already approved from real-speed clips (his 7 Dec picks):**
  - **E05 eye-line match cut** at 1.650: adult Paris's eyes into teenage Paris's eyes, 8 frames, same eye line.
  - **E17b light-leak bridge** (no lavender bands) at 30.950 into "And a car drives by": it reads as the headlights.
  - **E10a flashes** on "Dad gets spooked", two soft pops, "caught!".
  - **E07 photo comes alive** on "you see the lantern fly": a print pops, develops, and shows the lantern in the night sky.
- **Not used (never seen moving by him, so not in this copy):** FX-23 pointer tags, FX-37 ghost dissolve, FX-41 year ghost,
  FX-43 tape morph, FX-80 black beat before "shit".
- **Last AW builds leaned on:** E03b + E05 (Gambon), E03b/E05/E09/E10a/E17b/E07 (Speed + MJ). E03b and E09 have no beat here.

## Better than the last one (Gambon x Felton review v2)
Every overlay shows the exact thing she says (porch and storm, lantern at the door, creeping by the road, the lantern in the
air); the transition at 30.95 is motivated by the car; the 13 s face-only run 30.95-44.0 (broke the 4 s rule) gets three
story-timed moves; zoom pick-ups and the flash land on his track's beat.

## Where his direction beats a standing rule (flag on hand-off)
- SOP rule 1 fails: one source (Zane Lowe) now that he cut Call Her Daddy.
- SOP rule 3 fails: AI stills and blurred home video as overlays.
- AI images of real people: children only from behind; no child in the lantern shot. YouTube's "altered or synthetic content"
  box should be ticked on upload.

## Build
Engine = fork of `projects/gambon-felton-ferrari/build` (newest AW engine). 1080x1920 60 fps, head lock, AE grade, glow bars,
captions + caption pass, CTA x2, SFX, voice-first mix, Topaz per the house recipe, QA. Deliver `outputs/` +
`X:\Claude Projects\Exports\` under a new name; `Final Renders` only on his word.
