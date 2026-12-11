# BRIEF: capitalism-saturated-markets (Onyx sample, a YES)

## ▶ STATUS: resume here (2026-12-09, build session: DONE, waiting on Affan's review)
- **2026-12-11: Affan's song (lemonde) is on.** Exports `capitalism-saturated-markets.*.music.mp4` (samples) + `capitalism-saturated-markets.review-ba.music.mp4`; stems + table in `work/music/`; review already sent to the host 12-09 (no music); the music sample goes after their yes. Re-run: `kit/song_bed.py projects/_onyx-songs-2026-12-11/plan.json capitalism-saturated-markets/<look> --apply`, then `bash projects/_onyx-songs-2026-12-11/reviews.sh capitalism-saturated-markets <look>`.
- **DELIVERED (both md5-checked against `outputs/`):**
  - `X:\Claude Projects\Exports\capitalism-saturated-markets.yt.final.mp4` = `outputs/capitalism-saturated-markets.sample-yt.final.mp4`
    (= sample-yt.v2.mp4: 45.17 s, 1355 frames at 30 fps, -12.2 LUFS / -1.7 dBTP, AAC 314k, no music, no Topaz, no CTA).
  - `X:\Claude Projects\Exports\capitalism-saturated-markets.review-ba.mp4` = `review-ba/capitalism-saturated-markets.review-ba.mp4`
    (74.6 s; `review-ba/ba.json`, `qc_ba.txt` ALL PASS, `frame-sheet.jpg`; the PROOF callout was narrowed after the advisor's check to "no exit gets a number"). Ryan's yes has no conditions; the end card carries the credit only.
- **Approved by Affan, 2026-12-08: "OK, build it"** = SEQUENCE.md MAIN order A word for word + the YouTube look, the case-study inserts,
  ~15 Epidemic SFX downloads. Plan: `work/plan/BUILD-PLAN.md`.
- **QC:** every gate measured (frames = spec, audio xcorr 0 ms vs the cut, loudness, SFX cue gate 20/20 with 10 takes, no burned caption
  in any split top). One Opus cold read on v1 (`work/qa/coldread-v1/REPORT.md`): 1 real defect = 2 frames (149-150) of THEIR paper-tear wipe across his face; fixed in v2
  through a patched base (`yt/work/base_patched.mp4` via the spec's `base_hq`). Of 4 nits, the 2 edge labels were fixed (`yt/mg/build_mg.py`
  #yo / #mk). Kept: the 500 counter's in-between numbers (a count-up; it lands on 500 on his "500") and the TARA card's 0.1 s rise. v2 audio is
  byte-identical to v1.
- **Rebuild:** `python yt/mg/build_mg.py [scene]` -> `python yt/build_spec.py` -> `yt_build.py projects/capitalism-saturated-markets vN
  [--skip overlay,mix]` (under lock.sh gpu); the review = `build_ba.py review-ba/ba.json --no-copy` -> `qc_ba.py` -> `sheet_ba.py`.
- **Flags for Affan:** their captions are burned in, so every Short shot is a split (Ryan on top, our graphics below); Ryan's name card sits in the
  bottom panel; Tara's photo is a still from the episode; the case-study voice has a static room-match EQ; the two "+" pills in the stack scene
  are silent (no SFX take passed the level gate there); 20 SFX cues.
- **Cost:** 1.40 % of the week ($30.78, JOBS.md cost log, before the final advisor call).

## Who and what
- **Show:** Capitalism.com, @RyanDanielMoran (195,000 subs per the Data API, 12-08).
- **The yes:** Ryan Moran himself, 2026-11-28 20:47 UTC: "Yes, you're welcome to use the Short in your review video. Thanks for asking first." No conditions.
- **Their Short:** `yA-C8ZyGDek` "Saturated Markets Are Where the Money Is" (2026-09-13, 64.3 s, 3,259 views).
  - It is a native vertical take to camera, not cut from an episode.
  - Its long-form parent is the SmartSweets case study `XJCMeSgqL84` (2026-09-09, 216,174 views).
- **Ours:** their moment and point, restructured as claim → the SmartSweets story (no ads, 500 raving fans) → the lesson → the payoff in his own words ("a 21-year-old first-time founder from zero to a nine-figure exit in just four years").

## Platform evidence (PLAYBOOK § 0)
- **YouTube Shorts:** latest 6 median 1,670.5 views (0.86 % of subs). No Short in the last 86 days.
- **Instagram @ryandanielmoran:** 51.4K followers, 14-reel median 5,363 views (10.4 %). Last 30 days: 3 reels, median 2,549.
- **Default: the YouTube look**, by rule 1: the permission names a YouTube Short, and the review is of that Short. Instagram is the stronger feed by ratio, so the choice goes to Affan in one line. Files: `work/research/NOTES.md`, `ig-reels-tab.txt`.

## Proof (the max-effort gate; files in `work/research/NOTES.md`, `work/api/yt-proof-searches*.json`)
- **The claim ("saturated market"):**
  - IG: forward.usa "How to WIN in a saturated market", 21.6K likes / 18.8K shares.
  - YT: Hormozi "How to Win In A Saturated Market" 36,957; Owala "Entering a Saturated Market" 224,965.
  - The bare advice ("avoid saturated markets") tops out near 3.6K, and their Short is #2 on that search.
- **The SmartSweets story with the number:**
  - IG: Entrepreneur 21K likes / 397 comments; theventureclips 159 likes.
  - YT: the Portuguese founder-story Short 63,619; Forbes 27K.
- **The small passionate crowd:**
  - "1000 true fans" tellings: 36,530 / 24,397 / 17,605 / 16,504 / 16,209.
  - The abstract "community before product" framing tops at 1,539.
- **Tellings read:**
  - the Short;
  - the case study: the cold open, 59 s, 116 s, 355-372 s, Tara herself at 372-400, 505-558 s, and the close at 1245 s;
  - the 2025 Short "Copy Magic Spoon's Launch Strategy";
  - not pulled: the Huel case study's Magic Spoon aside, because Magic Spoon is not in the sequence.

## Catalog pass (2026-12-08, before the build)
Read `research/effects-catalog/CATALOG.md` in full and looked at all 137 stills as three labelled sheets (`work/qa/catalog_sheet_1..3.jpg`).

**Moves that fit this video:**
- FX-71 Funnel Count: 500, 21 and 4 YEARS as huge numbers with a small label, each on its word.
- FX-69 Lone Yellow Bar: the one SmartSweets bag in colour on a grey candy shelf, and the fan circle in accent among grey competitor blocks.
- FX-29 Float Frame / FX-52 Corner Exhibit Box: the 16:9 case-study shots as a floating panel, never a 1.8x blow-up.
- FX-55 Red Pen Underline: one strike, on ADS.
- FX-70 Ring and Benchmark: the ring drawn around the small group.
- FX-23 Pointer Tag: Ryan's name tag.

**Not yet used on an Onyx sample:** FX-69, FX-70, FX-71 (the tyso v4 pass named FX-71 as unused).

**The 12-05 batch leaned on:** FX-55, FX-63, FX-65, FX-11, FX-24, FX-33, FX-76.

**Not used, and why:**
- FX-13 Depth-Sandwich Type: killed on close talking heads.
- FX-81 stepped fps: an AW long-form lock.
- Maps and archive treatments: no places and no archive in this story.

## What this sample does better than the last one (learning-loop rule 5)
The 12-05 batch drew "watered down" (graphics) and "cheap" (SFX). This one is better in two ways:
- **Graphics:** it carries a graphic on every beat, with three full-frame scenes, and numbers that land as Funnel Counts on his words.
- **Sound:** it builds the crisp SFX lock from the first pass, instead of fixing it in a v5.

It is also the first Onyx sample to add receipts from the host's own long-form to a solo-to-camera Short.
