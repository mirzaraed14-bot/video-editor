---
name: feedback-reviews-in-the-hub
description: "Affan 16 Dec 2026 — every Short ready for his review is posted IN THE HUB as a playable file; he watches there, the hub forwards his notes to the build"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0ac70c57-b1cb-4865-b958-7d9d45bd812d
  modified: 2026-12-15T17:59:01.614Z
---

Affan, 16 Dec 2026 (AW Shorts hub, his own turn): "whatever short gets done in is ready to be reviewed by me just notifying me
and put it here so that I can play it here because there are too many sessions I don't want to go through all these sessions
and check on him ... I can give my feedback and so that you can forward it forward the feedback to it".

**Why:** a dozen build sessions run at once; he will not open each one to find what's ready.

**How to apply:**
- The moment a version passes the hub gate, the hub notifies him in the hub and sends the file with SendUserFile (display render).
- It sends a copy under 30 MiB so it plays on his phone over Remote Control (H.264 high, ~5.8 Mbit/s, AAC 192k, faststart,
  same frame count and LUFS as the master, written next to the master in the job's `outputs/` as `... - phone.mp4`). The master's
  path is given in one line. This is the standing "he asked" case of [[feedback-no-phone-copies]], for AW review deliveries only.
- Only gated versions are posted. Anything not yet through the gate is named as "still being checked", never sent.
- His notes are forwarded VERBATIM to the build session by the hub, and logged in the channel's LESSONS.md ([[feedback-long-term-self-improving]]).
- Builds keep reporting to the hub, never ask him directly to open their session.
