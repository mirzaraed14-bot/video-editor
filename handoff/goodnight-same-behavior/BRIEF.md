# BRIEF: Good Night with Ben Gleib sample, "Same behavior, different reactions?" (Onyx, YouTube look)

## ▶ STATUS 2026-12-02 (Sonnet session, started by the Onyx research session R): DONE. Sample + review in Exports, Onyx Editor told. Cost row in JOBS.md: 1.21 % of the week. Owner of the detail: `RUN.md`.
- **2026-12-07, MUSIC PASS (Affan via session R: his song as a bed, "not too loud", never over the speaker, also inside the review):** outputs/goodnight-same-behavior.yt.music.final.mp4 -> `X:\Claude Projects\Exports\goodnight-same-behavior.yt.music.final.mp4` (Family Affair (Instrumental) from 2.244 s, 1-4 kHz carved -5 dB, no fade-in, 2 s tail fade; bed 12.4-15.6 LU under the voice in every speech window, median 13.7, table in `work/music_table.json`; -12.0 LUFS, -1.8 dBTP; video stream md5-equal to the no-music final, audio lag 0 ms; `work/music_bed.py`). Review rebuilt with it (bed only under OUR half; AFTER audio = the music sample x -10.0 dB, corr 0.9994): `X:\Claude Projects\Exports\goodnight-same-behavior.review-ba.mp4` (same path), qc_ba ALL PASS; the no-music review kept as `outputs/goodnight-same-behavior.review-ba.v1-nomusic.mp4`. The no-music final is unchanged. Nothing played, nothing sent.
- Sample `outputs/goodnight-same-behavior.sample-yt.final.mp4` (v4, 45.7 s, 6 designed graphics) -> `X:\Claude Projects\Exports\goodnight-same-behavior.yt.final.mp4`; review `review-ba/goodnight-same-behavior.review-ba.mp4` (79.3 s) -> `X:\Claude Projects\Exports\goodnight-same-behavior.review-ba.mp4`; post text `outputs/POST-DESCRIPTION.txt`.
- Not done: Instagram proof (Chrome not connected); a cold read of the sequence text. The build note at the top of SEQUENCE.md lists what changed after Affan's OK ("It's a mild statement" is out: it is not hers; an ANGRY stamp was built and dropped).
- Not sent, no email, no commit.
## Ben's two conditions (BINDING, from the yes of 2026-11-25 21:50 UTC, Ben Gleib himself)
1. Call it **"the Internet's first late night talk show"**, NEVER a podcast. In the captions, every on-screen word, the review, its end card, the title and the description. QC greps every text file, caption list, ba.json and the ASR of both finals for "podcast".
2. Credit the channel and link the full episode **https://youtu.be/FOc21hXWxpw** in the description (written to `outputs/POST-DESCRIPTION.txt`; the video itself carries no link on screen, per the kit).

## The prospect
- Good Night with Ben Gleib, @goodnight (UCi_V-NWe_nqsj5AlT3SIN_g), 2,920,000 subs, 728 videos, 16.86M total views (API, 2026-12-01).
- Yes: Ben Gleib himself, 2026-11-25 21:50 UTC, to the E1 of 2026-11-24 (28.1 h). Source: `X:\Claude Projects\Hormozi Business\my-businesses\onyx-show-notes.md` row + `onyx-email-log.csv`.
- Studio talk show with a team, produced (credits in the episode description: showrunner, band, camera crew, editors, a social team at Shift Media). Money: YES by scale (my read, not researched).

## The permitted Short (their Short)
- `Efc2h5Kohmo`, "Same behavior, different reactions?", @goodnight, posted 2026-11-24 02:30 UTC, **69 s** (API `PT1M9S`), 1080x1920, 30 fps, 1,263 views, 34 likes, 1 comment on 2026-12-01.
- From episode 26, **"1st Black Bachelorette was told to tone it down || Rachel Lindsay #IMomSoHard & Anwar White || Ep.26"**, `FOc21hXWxpw`, 1:19:31, posted 2026-11-20, 23,522 views. Chapter "Rachel Lindsay" 10:28-31:09. Ben named this episode.
- Their Short, as it stands (transcript `work/short-tx/transcript/words.json`): Ben's question, "Did anybody say it overtly? Say like, we would love if you would maybe not say this, or maybe talk this way?"; Rachel: producers said no to her going out to make an announcement while the guys argued, "because of how it looks"; "a few years after me, another girl is praised, a white woman is praised for doing that exact same thing"; then a second story (an argument as a Bachelor contestant, "no yelling, no cursing, nothing", they were going to pull it out because she "was gonna win ... the stereotype of the angry black woman"). Ends on the last word.

## Check 5 and the page's numbers (YouTube Data API, Onyx key, 2026-12-01, ~25 units; files `research/uploads.json`, `research/videos.json`)
- the latest 400 uploads read (8 pages of 50; my stop, not an API cap): 296 are 3 min or less. Of those, 277 are at least 7 days old.
- **Median views of those 277 Shorts: 1,261 = 0.043 % of 2.92M subs.** None above 15 % of subs; the best is 406,877 (Sept). 118 Shorts in the last 30 days (about 4 a day), last-30-days median 726.
- The brief said "about 300 on 2.92M"; the API reads 1,261 (the larger set). Either way, check 5 passes strongly (weak Shorts on a big channel).
- This Short: 1,263 views, 1.0x the page median.
- Long-forms on the same story: the 25 min interview cut (`NLMy06VsDJk`, 16,816 views, 11-21), the 12 min Comedians React (`b5rsIsS-m3E`, 61,135) and the full episode (23,522).

## Platform pick (PLAYBOOK § 0): YouTube look
1. Rule 1: the permission email named a YouTube Short ("Same behavior, different reactions?"), Ben's yes points at the video and the full episode on YouTube.
2. Rule 2 (compare the two Shorts feeds): the YouTube side is measured above; the **Instagram side is NOT DONE**. Claude in Chrome was not connected this session, so no Instagram load was made (IG handle on file: @GoodNightwithBenGleib). Not guessed.
3. So: the YouTube look (`presets/youtube-shorts/onyx-samples-youtube/`), 30 fps native, no Topaz, no music bed (Onyx rule since 10-31).

## Sources (download log; every pull through `pace.sh youtube`)
| File | From | Size | Use |
|---|---|---|---|
| `reference/Efc2h5Kohmo.mkv` | @goodnight Short `Efc2h5Kohmo` (1080x1920 avc1 + aac, 30 fps) | 17.9 MB | their Short: the BEFORE half and the reference |
| `research/episode/FOc21hXWxpw.rachel-1015-3115.m4a` | episode 26 audio, 10:15-31:15 (1260.0 s) | 20.4 MB | transcript, to find the Short's span and read around it |
| `research/episode/FOc21hXWxpw.story-1450-1725.mkv` | episode 26 video, 14:50-17:25 (3840x2160 VP9 30 fps + aac, HLS 625), 158.5 s | 220 MB | the build source; audio clock = section time + 271.467 s (xcorr 0.996 on a 6 s query) |
