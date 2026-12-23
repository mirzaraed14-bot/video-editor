---
name: feedback-check-live-before-rebuild
description: AW Shorts - list the channel's latest uploads and look for a new "* Final YT.mov" before any rebuild or "use this version instead" message
metadata:
  type: feedback
---

On 22 Dec 2026 the hub rebuilt Paris (v6) and Humble (v4) and told Affan to wait for them, but both were already public: Humble at 03:00 and Paris at 09:00 PKT, the latter from his own copy `Earn Final YT.mov` in Final Renders.

**Why:** Affan finishes Shorts himself (music, small re-cuts) and schedules them without telling the hub. YouTube cannot swap the file of a public video, so a later version is wasted work.

**How to apply:** before a rebuild, and before telling him to use a newer version, run `yt_api.py hub playlistItems part=snippet,contentDetails playlistId=UUbLhNRQjyvNTqluyjKiJ8jw maxResults=20` (1 unit) and list the newest `* Final YT.mov` files. Scheduled uploads are not visible this way, so ask him about those. Related: [[feedback-creators-hand-is-not-a-bug]], [[feedback-music-is-his-job]].
