# AW IShowSpeed × Aspire (Emma Grede), research + sequence only, 4 Dec 2026

## ▶ STATUS: resume here (rewritten at every milestone)
- **4 Dec ~15:10 PKT:** audio fetched (below), ASR queued under `.asr-lock` + `gpu.lock` (`tools/asr_run.sh`, WhisperX
  medium.en on GPU, log `asr/asr_run.log`). It was waiting behind the @affanwizu seq34 large-v3 CPU job (`projects/abw11-seq34-short/work/redecode.py`,
  started 14:53, last window). Next: read the transcript by chapter, outside proof (API + Instagram), sequence.
- No build, no Premiere, no YouTube download (flag `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED` is up, 3 Dec).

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
