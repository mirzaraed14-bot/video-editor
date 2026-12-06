# AW IShowSpeed × Aspire (Emma Grede), research + sequence only, 4 Dec 2026

## ▶ STATUS: resume here (rewritten at every milestone)
- **4 Dec ~16:45 PKT (machine clock): DONE (research + sequence), hub gate PASS as text. STOP, no build.** The deliverable is `SEQUENCES.md`.
- **NO PICK at the 500K bar.** The LEAD is the best candidate (P(≥500K) ≈ 10 %).
- **The picks:**
  - LEAD "Speed Bought Mom A HOUSE 🥹" (~27.1 s; $20 paycheck → her house → "she made my career" → "I bought my mom a house"),
    centre 120K, P(≥500K) ≈ 10 %;
  - BACKUP 1 "Six Figures At 15 🤯", 100K;
  - BACKUP 2 "Speed Can't Buy Gum 💔", 90K.
- **Pulled 15:52-16:06 via pace.sh, no block:**
  - files: `yt/P1_1505-1635.mkv`, `yt/P2_4320-4510.mkv`, `yt/P4_2030-2225.mkv`;
  - format: 2160p VP9 + original en-US AAC (`625+234-4`);
  - no minors on frame;
  - beats re-timed in FILE time (the podcast and video edits differ; the offset drifts inside P1 and P2);
  - every edge was then moved into a pause measured on the file's own loudness (ASR word edges clipped onsets and tails by 20-130 ms).
- **Hub gate (4 Dec):** PASS as a text sequence. Its fixes are applied: NO PICK at 500K, the beat-4 re-order stated, the music bed measured.
- **Swap test** (advisor #2): BACKUP 2 fails it on both counts (not subdued on frame; no held judgment in the comments). The LEAD stays.
- **Still open** (the NOT-max list at the top of SEQUENCES.md): nothing has been heard by ear (no music bed: measured silently, pauses 55-85 dB under the voice); the LEAD
  has no Instagram proof; P3 and P5 are not pulled (no default needs them).
- **API (label aw-speed-dec4, from `yt_api_log.jsonl`):** 6 searches + 7 videos (incl. the hub's 1) + 4 commentThreads = 17 of 25 calls
  (~611 units).
- **Other reads:** 3 WebSearches. YouTube: 1 `-J` + 3 section pulls.
- **Instagram:** `IG-LOG.md`, 15 loads, no block.
- **ASR:** 5 runs, all under both locks, all released.
- **Advisor:** #1 and #2 done, both applied. A Sonnet cold read found 11 defects, all fixed.

## The episode
- YouTube `_Or7gHGYb9Q`, "What's Next for the World's Biggest Streamer? (IShowSpeed on Building a Media Empire at 21)",
  Emma Grede (Aspire), published 2026-12-03T13:58:10Z, PT1H7M11S (4,031 s). At the hub's read (log 2026-12-04 14:57:40,
  cache `research/deep-research-2026-11-14/yt_api_cache/97d0b008095601a05e9df179.json`): 224,332 views, 7,179 likes, 552 comments.
- Chapters (from the description): 0:00 Introduction · 2:19 What people twice his age don't get · 3:56 Why 200 million people
  feel connected to him · 5:44 Growing up on camera: fame, family, and discipline · 8:42 Realizing streaming was a business ·
  10:05 Building a team (and the one who isn't a yes man) · 14:22 His mom, and leaving home at 15 to stream · 16:31 Ad Break ·
  19:14 What he keeps private, and what fame costs · 22:50 His content formula, and what TV doesn't understand · 26:54 Protecting
  the core as it becomes a business · 29:43 The FIFA, Fox and YouTube deal · 31:34 Ad Break · 33:54 His rules, and what
  discipline really looks like · 40:45 The three-box test for every deal · 43:21 What he does with his money · 47:45 Ad Break ·
  50:28 Why he built Balun, and did it alone · 56:34 What Emma would tell him · 59:11 The launch, growing up, and what's next ·
  1:04:28 Rapid fire.

## Source audio (publisher's RSS enclosure, ONE fetch)
- Feed: `https://rss.amperwave.net/v2/feed/audacynetwork/emma-grede` (from the iTunes Search API, collection 1811878340,
  "Aspire with Emma Grede", Audacy). Saved as `feed.xml`; `itunes_search.json`.
- Item: "IShowSpeed: How a 21-Year-Old Internet Streamer Is Changing the Business of Entertainment", pubDate Thu, 03 Dec 2026
  08:01:00 +0000, itunes:duration 3510.
- Enclosure: `https://pdst.fm/e/pscrb.fm/rss/p/tracking.swap.fm/track/v9Uiw3bGr54f6BVZKSyc/serve.castfire.com/audio/8619826/8619826_2026-08-26-151026.192.mp3?rssID=6257`
  (length attr 84,254,929). Redirected to host `d2ffk1w24woq0d.cloudfront.net` (castfire CDN, with dynamic ad insertion: `crTotal=96680224`).
- File: `src/aspire_speed_2026-12-03.mp3`, 96,704,029 bytes, sha256 `05d64483246f153f3fe9a6c6fbcc39ceec58773e799bbece81f39e30e3d07505`,
  MP3 192 kb/s 44.1 kHz stereo, 4,028.42 s. The served file is 518 s longer than the feed's 3,510 s, so inserted ads are
  likely; the audio→video offset is NOT constant until checked per section.
- `asr/aspire_speed.wav` = 16 kHz mono decode (silent ffmpeg, `-vn`).
