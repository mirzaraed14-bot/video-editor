---
name: feedback-tight-cuts-retakes-zooms-music
description: Affan 2026-12-01 (video 48 review): remove his failed retakes (last take wins), cuts leave NO 5-10 frame silences (tail 20 ms / lead 15 ms), ~10 hard-cut emphasis zooms per minute on every point, music OUT under every zoom
metadata:
  type: feedback
---

His review of the first full cut of video 48: "it's good but nowhere near upload material": (1) not enough cut zooms on the points he makes; (2) the music was not cut out at those moments; (3) failed retakes were kept (English is his second language: he restarts and rephrases a bit, the last take is the one to keep); (4) "silences of five to ten frames between the cuts, so the cuts don't feel natural"; (5) copy his channel's pacing, not a polite pace.

**Why:** my cut used the stock pads (decay + 70 ms tail, onset - 40 ms lead = about 7 frames of room tone at EVERY join) and my zoom rule (only inside eye-contact spans, 1.30/1.50) produced about 3 zooms a minute. His shipped timelines (CREATOR-HAND.md, FUNNY-MOMENTS-STYLE.md) have 8-10 cut zooms per minute (razor + static scale, hold median 1.2 s, whole payoff phrase), 24-33 edit points per minute, music OUT under every cut zoom.

**How to apply:** `POLISH_TAIL_MS=20 POLISH_LEAD_MS=15` for polish-boundaries on every cut of his; dead-air splits keep 25/20 ms; read the cut as TEXT before building graphics and cut every abandoned start / repeated phrase (keep the last take; list them in the delivery note); zooms live on reactions, jokes, bets and every point (also while he looks at a screen), as hard cuts, never within 0.8 s of each other; the music bed is out under every zoom. Mechanical ASR on the spliced cut after tightening (clipped onsets are the risk).

Related: [[feedback-reaction-keep-his-lines-deliver-full]], [[feedback-natural-speech-whole-lines]], [[feedback-music-arc]].
