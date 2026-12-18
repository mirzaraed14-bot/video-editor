---
name: feedback-thumbnail-fresh-image-big-text
description: For a new expression on a game character, AI-edit the official screenshot (never hand-warp it, never swap in a stand-in); text huge like the video 48 build (17 Dec)
metadata:
  node_type: memory
  type: feedback
  originSessionId: 5e65d3a7-9e76-4dc7-91f2-874bfdcece44
  modified: 2026-12-16T21:56:00.175Z
---

17 Dec 2026 (GTA 54 thumbnail), after I edited an official screenshot instead of generating: "I told you to artificially
generate a clear brand new image ... you just manipulated 1 image I don't want you to do that", and "the text looks so AI
ish ... look at how you made the text for my previous video ... it's so big it's so nice".

**Why:** an edited picture reads to him as not doing the job; small or glowy text reads as AI and unlike Internet Anarchist.

**How to apply:** for a known game character with a new expression, FIRST send Rockstar's own screenshot (head crop) to
the image model and change only the emotion (it regenerates the face and stays that character; made 17 Dec, 2 credits
each, his verdict pending; keep the source head angle or the face drifts). An original stand-in character was rejected at once ("no one will click this random girl"), and so was a
hand-made warp with painted tears. Thumbnail text (that he meant video 48 is my assumption, pending his pick): reuse
`gta48-pc/compose.py` (`text_layer`), split into short lines so the block fills about 70 % of the height.
**Likeness (17 Dec, round 3 rejected "looks nothing like Lucia"):** pick her signature-look shot (warm light, tan skin,
hair back, hoops = Rockstar screenshot 13), not an odd-lit or restyled one; keep its angle and light; compare with the
original side by side before sending. The text layout he dictates (two lines) is kept exactly, never offered as an extra.

**Big text, never stretched (17 Dec, rounds 4-5):** he wants little bare navy above and below, but squeezing the font
narrow to get there drew "You just stretched the text ... it looks bad". Keep natural shapes (0.80, long line 0.74);
if a long first line makes two lines too small, show a three-line version too and let him pick. On a character face:
clean straight hair, no grime.

Related: [[feedback-thumbnails-proven-formats]], [[feedback-thumbnail-watch-first]].
