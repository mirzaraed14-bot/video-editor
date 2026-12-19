---
name: reference-4k-frame-grab-browser
description: "Native 4K freeze frames from a YouTube episode when yt-dlp is bot-blocked: built-in browser canvas + lossless zoom PNG tiles"
metadata:
  node_type: memory
  type: reference
  originSessionId: bbab9b11-e865-49c1-b37c-cc374554528c
  modified: 2026-12-18T22:34:54.709Z
---

**When yt-dlp is bot-blocked** (write `.locks/youtube.BLOCKED`, never retry), real 4K frames still come out of the built-in browser pane. Proven on 19 Dec 2026 on the Dharmesh Shah thumbnails (`projects/_client-scott-clary/thumbs-dharmesh-shah/BRIEF.md`).

**Steps:**
1. **Open the watch page.** Mute and pause every media element. Let ads play out muted: a pre-roll, plus mid-rolls that block seeking. Check `#movie_player.ad-showing` and click skip.
2. **Force 4K.** Call `movie_player.setPlaybackQualityRange('hd2160','hd2160')`; the `<video>` is then 3840x2160.
3. **Draw the frame.** Overlay a fixed full-viewport `<canvas>` (1024x768 at dpr 1) and hide the page scrollbar. Seek and pause, then `drawImage(video, sx, sy, 1024, 768, 0, 0, 1024, 768)` with smoothing off, so pixels are 1:1.
4. **Save the tile.** `computer` action `zoom` at scale 1 on [0,0,1024,768] saves a lossless native PNG under the session's `tool-results/mcp-Claude_Browser-blob-*.png`. Copy it into the job folder and stitch the tiles with PIL. A plain screenshot is JPG, so don't use it.
5. **Pick faces from tiles.** Use 0.1 s bursts of about 200x255 face tiles, 10 per call. 24 frames per call timed out at 45 s.

**What does NOT work:**
- a localhost receiver (the pane blocks it from YouTube);
- `window.open` popups;
- anchor downloads, which put a Save dialog on Affan's screen.

Related: [[feedback-flattering-face-stills]], [[feedback-thumbnails-proven-formats]].
