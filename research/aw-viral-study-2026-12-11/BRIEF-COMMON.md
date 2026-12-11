# VIRAL STUDY, 11 Dec 2026: common brief for the three lanes

## What Affan asked for (his words, 11 Dec)
"the more retest things out the more we get close to this viral engineered format ... if we upload three times per day all three shorts get me 500,000 views ... definitely break it down see what we can replicate again and again ... same goes for all the winners. And also don't look at just my theories and studies, look at other shorts channels, how [they] take their systems ... what do they replicate again and again, what niche do they stay [in] and how do they execute their videos every single time ... Watch all the tutorial videos ... so that we have a complete set of eyes ... before we make our decisions."
Earlier the same day: "we can't make rules right now ... we need to understand what goes viral and then set those things as rules".

**So: evidence only. No lane writes a rule, a gate or a checklist line.** The hub puts the three reports together and Affan decides.

## Already on file: read it, do not redo it
- `research/aw-theory-book-2026-12-05/THEORY-BOOK.md`: page one, Part 2 (who passes 1M again and again), Part 7 (what it could not check). **Its biggest hole: it never WATCHED the other channels; it read titles and lengths.**
- `research/aw-winner-hunt-2026-12-09/`: `CALIBRATION.md`, `teardown/TEARDOWN.md`, `teardown/PEERS.md`, `real-footage-peers/PEERS-REAL.md`, `mj-one-act/FORMAT.md` (the MJ "one act" channels are 3D animation, so their rate does not transfer to our real-footage Shorts).
- `research/aw-mj-viral-2026-12-02/WINNERS.md`; `research/aw-theory-book-2026-12-05/notes/OWNER-INTERVIEWS.md` (AI summaries of interviews, not first-hand).
- `X:/Claude Projects/Abundance Wisdom/RESULTS.md`: predictions, day-by-day growth, Studio tables.
- `research/aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json`: all 301 uploads with views read 9 Dec.

## Method (all lanes)
- **"Watched" means:** frames at 2 fps or denser for the first 5 s and at 1 fps after, looked at as images, PLUS the spoken words from a local transcript. A title or a thumbnail is not watching. Say how many you watched.
- **Every winner needs a loser beside it** (same channel, same topic or month). A trait that losers share is not a reason for winning. Give both counts.
- Hit = 500K+ views. Copy every number from a file, a page or the API, with the date read. Say n every time. Mark each finding: measured / seen in a few / a guess.
- Where you tag by eye, have a Sonnet agent tag blind (views hidden) and report the agreement.
- Views under 7 days old are not results (RESULTS.md). BANNED His Own Birthdays broke out on day 5; Son Saw His Dad AGAIN was at 5,309 a few hours in and is now past 570K.

## Limits (all lanes)
- **Silence:** never play audio or video out loud. Inspect files with ffprobe / ffmpeg / local ASR. In a browser, pause and mute every video as the page loads.
- **YouTube files:** only `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...` (one shared queue, 180 s apart), one video at a time, HLS. No cookies, proxies, `--extractor-args`, captions or timedtext, comments, channel or playlist listings, or ytsearch through yt-dlp. Never kill a pace.sh or change the yt-dlp or deno versions. At the first bot page, 429 or 403: stop all pulls, write the BLOCKED flag and tell the hub. Only the hub clears a flag.
- **Pull budget, hard caps:** `aw-study-channels` 36 pulls, `aw-study-tutorials` 6, `aw-study-winners` 16 (disk first; a name scan by the hub found few of our May-Sep winners on disk, but masters often carry a working name, so check the job folders before pulling). Every section is 2 minutes or less; never pull a long video whole. The Downey and Harry Potter lanes share this queue and go first. Pick what to pull with the free auto-frames (`https://i.ytimg.com/vi/<id>/hq1.jpg`, `hq2.jpg`, `hq3.jpg`) and the API data, not by pulling to find out.
- **Long tutorial videos:** read, don't pull. Order: (1) the show's own page, podcast feed or published transcript; (2) the transcript panel on the YouTube page in his signed-in Chrome, video paused and muted, at most one YouTube page per 3 minutes, own tab, closed after; (3) a pulled section only for a moment whose picture matters. This is Affan's own rule for video pages ("Read the page text or transcript instead of playing the video"). Stop at the first bot page.
- **The API tool answers a repeated request from its cache for 12 hours.** To re-read a Short's views sooner, change the id list, and write the read time beside the number.
- **Channel lists, stats and searches:** `python -I research/deep-research-2026-11-14/yt_api.py <your label> ...` only. Never print the key. Never use the GTA watcher's key.
- **Instagram:** only his signed-in Chrome through `pace.sh instagram`, read-only, own tab, closed after. Not needed for this study unless your brief says so.
- GPU and ASR work waits for `projects/_onyx-batch2-2026-10/.locks/gpu.lock`; never two large-v3 runs at once. medium.en is enough here.
- Never touch Premiere or Media Encoder. Never write videos to C:. Third-party Shorts go in your lane's `pulls/` folder, for study only.
- Only the hub writes HUB.md, LESSONS.md, RESULTS.md, memory and the preset files. You write inside your own lane folder.
- No claim to be at max effort with a known gap open.

## Cost
The week is at 84 % and resets Monday 14 Dec, 07:00 PKT. **Each lane stops at about 2 % of the week (~$45).** Keep your context small: put tagging and frame reading in Sonnet agents that write to files, and read their tables. One advisor call before you commit to your method and one on the final.

## Report
Write your lane's report file, plain words, answer first, then send the hub a message: the 5-10 findings with n, what surprised you, what you could not check. Save progress to the lane README at every milestone (the power has been cutting out).
