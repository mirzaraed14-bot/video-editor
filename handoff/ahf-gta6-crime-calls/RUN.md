# Short A · "Robbery's 50% Was 3 Calls" (job ahf-gta6-crime-calls)

## ▶ STATUS: resume here (10 Dec 2026, ~17:10 PKT)
- **DELIVERED, waiting on Affan's review.** Final = `outputs/ahf-gta6-crime-calls.final.mp4` (= v5), master copy
  `X:\Claude Projects\Exports\ahf-gta6-crime-calls.final.mp4`. sha256 starts 67275d1bd6772938, 45.67 s, 2740 frames.
- v1-v4 in `outputs/` are STALE drafts (kept; nothing deleted).
- His open calls: the "+50%" card wording · "drop in calls" vs "dropping calls" (one listen) · Kennedy back in or not.
- Before posting: check whether the city has published a newer weekly crime report (the card is dated, so it stays true).
- Title and description: `TITLE-AND-TAGS.md`. Claim sheet: `CLAIM-SHEET.md`. Not posted (out of scope).

## Job
- Channel: Affan Afterhours, faceless Shorts (presets/youtube-shorts/afterhours-faceless/). Code-built, no Premiere.
- Approved: § A rev 3.5, Order A-1 (SEQUENCES-2026-12-09.md). Affan's go: "A first (crime)". Short B is a separate job.
- Lane: chat finish (compositor `build/render.py` on the AW code primitives). 1080x1920, 60 fps, 45.67 s.

## Rebuild (whisperx-venv python, in this folder)
`build/plan.py` -> `build/audio.py` -> `build/render.py render <out> --audio audio/mix_music.wav`
(`build/plan.py --kennedy` puts Kennedy's sentence back.)
Checks: `build/qa.py <mp4>` · `build/edges.py <mp4> <jpg>` · `build/sheet.py <mp4> <jpg> 1.0 8` · `build/sfx_audible.py`

## What the build settled (differs from, or fills in, the sequence)
- **Kennedy is out** (the sequence's own fallback): their clause has no pause after it ("and" starts at once). 3 voices.
- Hook = the LONG one: starts at "Greensboro" (Fox 0:08.96) on Gutfeld + the New York Post graphic; Fox's own "CRIME STATS"
  list (picture only, Fox 0:21.25) on "Robberies". Trailer panel cropped above its news banners (nothing below source y765).
- Beat 2 lower half: police card, then the chart's own figure as each thing is named; the aired chart lights that column.
- Thompson's two beats are one unbroken stretch (one push-in, one name tag).
- On-screen text added or changed beyond the sequence: "numbers read off the police chart's bars" · "WEEK BEFORE / AFTER
  RELEASE" · "robbery, 28 days vs prior 28" (sequence: "over 28 days") · "(week ending Nov 22 -> week ending Nov 29)" ·
  end card finishes the sentence "BUT IT'S AWFULLY SUSPICIOUS" · caption "DROP IN CALLS" (sequence: "dropping calls").
- 6 -> 3 chart holds to "says" in beat 5, then the small-numbers card (about 4.6 s).
- Beat 6: WCNC's upload stops inside the final "s" of "suspicious"; the hiss is extended 0.115 s (`build/audio.py`).
- Word times: large-v3 for beats 2 3 5 6; wav2vec2 forced alignment for 1.

## Defaults used on open calls
Order A-1 · hook card ROBBERY'S 50% = 3 CALLS · title T1 · no narrator ("6 -> 3" on cards) · no grade, no CTA, no emoji ·
music = Epidemic "Radar Focus" (Blue Saga), flat, 13 LU under the voice; `audio/mix_nomusic.wav` kept · no Topaz.

## Gates (final, v5)
- Source share (rule 1): NBC 44.9 %, WCNC 34.9 %, Fox 20.2 % -> PASS. Voices: Gutfeld, WCNC anchor, Thompson.
- Streams 1080x1920, 60 fps, 2740 frames. Audio lag vs voice bus 0.00 ms on all five beats (lips: same-source-time cuts plus
  stream start offsets; the talking-shot frame mapping is offset 0).
- Captions: 59 of 60 within 0.12 s of the words re-aligned on the final audio; the one at 0.27 s ("THE POLICE") is a
  hesitation sound the forced aligner swallowed.
- Mix -14.1 LUFS, true peak -1.4 dBTP; longest voice pause 0.18 s; every SFX cue sits above voice + bed in a high band.
- Cut edges read frame by frame (`proof/edges_v5.jpg`), contact sheet at 1 fps (`proof/sheet_v5.jpg`).
- HD: full-size frames read for all sources (Fox 720p, NBC 1080p, WCNC 1080p).
- Cold reads: two fresh Sonnet readers (v2, v3). Fixed: trailer banners, tiny disclosure, week labels, quote cut short,
  "28 days" line. Left as his call: "+50%" straight after "-50%". Their changes after v3 were checked by machine and sheet only.
- Advisor (Fable): before the build, on v2 and on v5.
- MAX-EFFORT-GATE: NOT all done. Per-beat Instagram/YouTube proof was sampled only (from the research run); the police weekly
  report was not re-read on 10 Dec (HTTP 403, not retried; last checked 9 Dec ~19:47 PKT); no re-read of v5 by a fresh reader.
- Locked prediction (SEQUENCES § A, from research/api/ah_uploads_all_2026-12-09.tsv): centre 2,400; range 1,200-7,700;
  P95 11,500; p(500K+) about 3 %.
