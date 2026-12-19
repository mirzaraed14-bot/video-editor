---
name: feedback-thumbnail-native-pixels-tight-zoom
description: "Podcast thumbnails - native-looking 4K faces (no pasty AI upscale), zoomed in so shoulders drop off naturally, never faded; hooks he'd \"beg to click\""
metadata:
  node_type: memory
  type: feedback
  originSessionId: bbab9b11-e865-49c1-b37c-cc374554528c
  modified: 2026-12-18T23:23:48.788Z
---

Affan's notes on the Dharmesh Shah thumbnails (round 1, 19 Dec 2026):

- **Faces:** the Higgsfield 4K upscale looked "very pasty and AI upscale like there's no detail to the beard". Each face must look as if the podcast "was recorded in 4K and we literally got a native snapshot".
- **Zoom:** "if you zoom them enough you won't have to fade them out because the shoulder will drop naturally". Never fade the shoulders.
- **Text:** "I want some text when I read it I will beg to click".

**Why:** a soft upscale and a loose zoom read as cheap next to the DOAC and Modern Wisdom thumbnails he is benchmarking against.

**How to apply:**
- Grab real 4K frames (see [[reference-4k-frame-grab-browser]]) and downscale them with LANCZOS. No AI upscale.
- Remove props by matting them out of the cut-out.
- Check the beard detail at 100 % before delivery.

Related: [[feedback-thumbnails-proven-formats]]
