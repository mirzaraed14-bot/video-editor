# BRIEF: Bread Basket sample, "Dessert draft" (Onyx, YouTube look by default)

## ▶ STATUS 2026-12-02 ~09:30 PST (Sonnet session onyx-breadbasket): DONE, NOT SENT (the Onyx email session sends). Affan OK'd SEQUENCE v2 on 2026-12-02 ("ok build it").
- **Sample:** `outputs/breadbasket-dessert-draft.sample-yt.final.mp4` (= v6), copy `X:\Claude Projects\Exports\breadbasket-dessert-draft.yt.final.mp4` (md5 481e4623477b22508c49749a41c6c1c5). 1080x1920, 30 fps native, 53.17 s, -12.1 LUFS, true peak -1.7 dBFS, no bed, no Topaz. Proof sheet beside it. YouTube look, one camera: hard cuts, 13 designed graphics (hook, 2 name tags, 8 price pops, BROKE stamp, receipt bar chart), 78 captions.
- **Review:** `review-ba/breadbasket-dessert-draft.review-ba.mp4` (88.9 s), copy `X:\Claude Projects\Exports\breadbasket-dessert-draft.review-ba.mp4` (md5 622d41c10681972c51c1e0b2ea147111). `qc_ba.py` ALL PASS. Credit line across the top, their Short from frame 0 (segments 0-20 s and 145-156.45 s), no host conditions on file, end card @thebreadbasketofficial.
- **QC:** builder gates measured on the export (frames, A/V 0.0 ms, 15 joints read whole by large-v3, no clicks, no profanity); one Opus cold read: 7 items, all applied (the BLOCKER: the review cut their last words "who wins", fixed to 156.45 s; "YOU FEEL LIKE A PIE?"; the cookie line recoloured to Zach; AT BJ'S; Zach's pops moved left; "A CUT EVERY 3.1 S"). NOT fixed on purpose: the "70 TO 80 CALORIES" caption covers the hovering jello sticker for ~1.5 s (one caption base rule; the sticker reappears whole and the $1 pop follows). No second Opus pass after the fixes (checked by me on frames, the QA scripts and a re-run of qc_ba.py).
- **What to tell the host / flag for the email:** (1) the yes came from "Sarah" on the show's Gmail, not a host, and no thank-you was ever sent; (2) UTA and a PR agency are in the Instagram bio; (3) there is NO full episode behind this Short, so the sample is a re-cut of the Short itself; (4) the show-notes median (9K, 2.9 %) was stale: 19,033 = 6.0 % of subs; (5) their longer Shorts do better, so the review makes no length claim; (6) Instagram is the bigger feed (3.1M, median 124K): an Instagram-look version was NOT built (YouTube look chosen, Affan "ok build it"); (7) names on screen: DANNY and ZACH only; the woman who reads the clues is never named; (8) speaker colours in the last third are low-confidence (everyone laughing: lips + pitch, not heard); (9) the baked title and budget labels are theirs and stay.
- **Advisor (Fable) x2:** at the lock, and before done. The second caught a FALSE claim in the review ("IN 53 S. THEIRS: 0" graphics: their Short has ten animated dessert stickers and live budget labels). Fixed: the review now says "13 GRAPHICS ADDED / THEIRS: 1 SHOT, 157 S / OURS: A CUT EVERY 3.1 S", `their.facts` corrected, review rebuilt, qc_ba.py ALL PASS again.
- **Cost:** 2.25 % of the week ($49.57, `session-cost.py` incl. subagents; the closing advisor call and wrap-up are not in it). Row in `presets/youtube-shorts/onyx-samples/JOBS.md`; kit bugs appended to `onyx-samples-youtube/LESSONS.md`.
- **Open / not done:** the Instagram version (not built); the music version (only if the host asks); the August "Desserts edition" (299K) was never watched; speaker colours in the last third (the pizookie run, 43.6-48.9 s in the sample) are lips + pitch only and were not settled by a mouth strip (everyone is laughing).
- Runtime 53.17 s vs the 50.7 s planned: honest word edges (+1.1 s) and measured pads (+0.9 s) in a build where cuts must not clip words.
- Builder log, speaker table and kit bugs: `RUN.md` (BUILD LOG). Kit bugs (not fixed in the kit): `whip-slide.py` exits on an empty cuts list (an all-hard-cut spec cannot run end to end), the `stamps` slam overshoots the safe margin, the bar chart cannot hold 10 long labels, `tags` cannot keep the 80 px edge for the right-hand person.

## (older) STATUS 2026-12-01 ~11:40 PST (Sonnet session onyx-breadbasket): SEQUENCE v2 (after the cold read) written, WAITING for Affan's OK. Nothing built.
- Next, after his OK: the builder pass (one Sonnet builder with `BUILD.md`), the one fix round, the BEFORE/AFTER review (`kit/before-after`), one Opus QC read, the cost row in JOBS.md, the Fable advisor before "done", then message Onyx Editor with the two Exports paths.
- The sequence, its max-effort statement and the three facts that change the brief: `SEQUENCE.md`. The run log: `RUN.md`.
- If he answers "Instagram": the neon-window look (`presets/instagram/neon-window/`) replaces the YouTube look; the cut and the transcript do not change.

## The prospect
- The Bread Basket Podcast (Zach and Danny Guarino), @thebreadbasketofficial, 318,000 subs (YouTube Data API, 2026-12-01). Permitted Short: "Bread Basket Bidding Dessert draft" = `Wy-9UamYc3A`, posted 2026-11-11, 156.6 s, 49,243 views, 2,894 likes, 79 comments on 2026-12-01.
- The yes: 2026-11-12 17:44Z from "Sarah" on the show's Gmail (thebreadbasketofficial1@gmail.com), role unknown, not one of the hosts: "Yes, go ahead! Thanks for running it by us. Would love to see the video when it's up!". No conditions. No thank-you was ever sent (R1 draft `r-843138685029465026`, unsent).
- Money: MAYBE-YES (ads and brand deals, per `onyx-show-notes.md`). Also found 2026-12-01: UTA (`breadbasket@unitedtalent.com`) and a PR agency (`TeamBreadBasket@align-pr.com`) in the Instagram bio, so someone may need to be copied before posting.

## Platform pick (PLAYBOOK § 0), with the evidence
- The permission email named a YouTube Short: points to YouTube.
- YouTube feed (API, 2026-12-01): 538 Shorts-length uploads in 5 months, about 3-4 a day; Shorts published 1-28 Nov n=82, median 19,033 views = 6.0 % of 318K.
- Instagram feed (@breadbasket303, read 2026-12-01): 3.1M followers; last 12 reels 147K, 83.2K, 126K, 503K, 364K, 112K, 80.7K, 24.3K, 122K, 217K, 118K, 170K, median 124K = 4.0 % of 3.1M. Cadence not read.
- Result: reach says Instagram, share of followers says YouTube, and the email says YouTube. Default = YouTube look; Affan asked in the sequence message. The show-notes line "Shorts median ~9K (2.9 %)" is stale (it came from 6 Shorts in the sweep file).

## The source: no full episode exists
- The Short is a Shorts-native game, not cut from an episode (57 "Bidding" Shorts in the feed; the 2026-11-11 episode `kDkURrKSR4E` is a business-ideas draft with no dessert segment). So the Short is the only source and the enhancement is a re-cut and re-package of it.
- Same topic earlier: `PEnB8dPZJt0` "Muted Bidding Draft Desserts edition", 2026-08-03, 122 s, 299,477 views (API only, not downloaded).

## Sources (download log)
| File | From | Size | Use |
|---|---|---|---|
| `reference/Wy-9UamYc3A.mkv` | the permitted Short (yt-dlp through `pace.sh youtube`, H.264 + AAC, 1080x1920, 29.97 fps, 156.642 s) | 40.5 MB | reference AND the build source (copy at `raw/breadbasket-dessert-draft.mkv`) |
| `research/uploads.json`, `research/comments.json` | YouTube Data API v3, Onyx key, metadata only | small | numbers in the sequence |
(No B-roll, no stock footage and no music pulled: none is planned.)

## Audio
Not measured yet (builder step: ebur128 of the spliced cut, voice-gain, noise floor in the pauses; the room has a hum risk, check before the first preview).

## Their Short vs ours: the teardown table is in `SEQUENCE.md`.

## What this sample does better than the last one
In `SEQUENCE.md` (last section but one).
