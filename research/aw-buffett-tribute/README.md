# AW 2 Dec 2026: Warren Buffett tribute Short (research)

Session `local_af53db57` (Opus, research only). Hub `local_3ae3a4cf`. API label `aw-buffett`.
Machine clock ~06:30-07:30 2 Dec 2026 (PKT = UTC+5, so 01:30-02:30 UTC), about 2.5-3.5 h after Berkshire's announcement
(the first news uploads are stamped 23:18-23:44 UTC 1 Dec). The US had not slept yet: morning-TV tributes (Squawk Box) come later.

## 1. The death: CONFIRMED

| Fact | Value | Source (file) |
|---|---|---|
| Official statement | "Berkshire Hathaway Inc. announced that Warren E. Buffett, its Chairman Emeritus, passed away peacefully today at the age of 96." | Berkshire news release, "FOR IMMEDIATE RELEASE December 1, 2026", dateline Omaha, NE: `sources/berkshire-release-dec0126.pdf` (from berkshirehathaway.com/dec0126.pdf, sha256 39e9f6d6...c4e32d0) |
| Date of death | Tuesday 1 December 2026 | release ("today", dated Dec 1); AP: "on the day their father died" (Tuesday); Reuters "Dec 1 (Reuters)" |
| Age | 96 (born Omaha, 1930, per Abel's tribute) | release; AP; Reuters |
| Place of death | NOT STATED. "Omaha, NE" is the release's dateline, not a place of death | release; AP and Reuters do not say |
| Cause | NOT STATED (no speculation anywhere in the Short) | release; AP; Reuters |
| Wire 1 | AP, via KSAT "The Latest: Berkshire Hathaway's Warren Buffett dies at age 96", 1 Dec 2026 6:07 PM, upd. 7:20 PM | ksat.com/news/2026/12/02/the-latest-berkshire-hathaways-warren-buffett-dies-at-age-96/ |
| Wire 2 | Reuters, Manya Saini, "Berkshire Hathaway says Warren Buffett has passed away", Dec 1 2026 06:05 PM, upd. 07:18 PM | investing.com/news/stock-market-news/berkshire-hathaway-says-warren-buffett-has-passed-away-5059969 |
| Memorial | "Berkshire and the Buffett family will honor Warren's life at the next Berkshire annual meeting." | release |

**Hoax check:** PASS. Company release on berkshirehathaway.com + AP + Reuters + ABC/NBC/CNBC/Fox/MS NOW video reports (YouTube API, `meta/yt_s1.json`).

## 2. Statements and tributes (all WRITTEN unless marked; none is a speaker on camera yet)

From the release (`sources/berkshire-release-dec0126.pdf`):
- **Howard Buffett** (son, Berkshire chairman): "Today, our family lost a father, grandfather, and great-grandfather whose guidance, humor, and steady presence shaped our lives in ways that extend far beyond his public accomplishments. Berkshire and the world lost a man who meant so much to so many." (time word "Today" = 1 Dec; never read aloud on a later post date)
- **Greg Abel**, "Warren Buffett, The Great American" (page 2-3 of the PDF):
  - "History will record Warren as the greatest investor of all time. Those who knew him, in person or through his letters, will remember something rarer: a man who never stopped learning and teaching."
  - "Asked once how he wished to be remembered, Warren chose the same word he used for his father: teacher."
  - "At the 2025 annual meeting, Warren called his father 'an incredible teacher'" and said: "Make the most of the people you meet that are going to make you a better person."
  - "In his last Thanksgiving message, Warren chose to emphasize just one thought: kindness ... Kindness, he wrote, 'compounds, and at a better rate than anything Charlie and I ever bought.'"
  - "We were talking business over another Dilly Bar just last week." (time words: unusable on screen)
  - "Warren had many friends, but only one business partner: Charlie Munger. Their friendship spanned more than six decades." (the ONLY partnership-length figure we use: "more than six decades")

From AP (KSAT) and Reuters (subagent read of both pages, 2 Dec ~06:20; quotes as printed there):
- **Bill Gates** (X post, 1 Dec): "Warren's definition of success was simple: Do the people you love, love you back?" / "I will miss him terribly." KETV embeds a news clip about the post; no Gates video found.
- **Tim Cook**: "Warren Buffett was one of a kind. He believed in Apple when others didn't" / "We will miss him greatly, and may he rest in peace."
- **Jamie Dimon**: "Warren represented the best of American capitalism — in many ways, the best of America," (Reuters); "I love the guy and couldn't say enough good things about him." (AP)
- **Melinda French Gates**: "Warren was my champion. He believed in me even when I didn't believe in myself."
- **Michael Burry**: "If Warren Buffett never lived, I would never have done what I did." (Reuters)
- Reuters quotes Buffett's September 2026 letter: "Father Time always wins. He has, however, been generous with me,"
- AP: his three children are to give away his remaining Berkshire stock to charity (paraphrase in AP; no figure used in the Short).

**Ending rule:** all of these are text. A text tribute can only ride as a card over HD picture, never as a beat with a voice. Re-check at build time (2 Dec US morning) for ON-CAMERA tributes: CNBC's Becky Quick (Squawk Box, close friend), Gates, Dimon, Abel interviews.

## 2b. Pulls and the YouTube block
- YouTube (pace.sh): `m24_slip.mkv` (j3qiDOL5V4M 38:05-40:05) and `cnbc_kindness.mkv` (nHL7Komquyo) landed. The 3rd pull
  (j3qiDOL5V4M 1:22:30) hit "Sign in to confirm you're not a bot" at 07:23:00; `youtube.BLOCKED` written 07:26:01; hub told.
  Lab note for the hub: at 06:53:39 two of my pulls ran at once (a pace.sh takeover race); I serialized after that.
- CNBC's own archive (buffett.cnbc.com pages → cnbc-hls.akamaized.net HLS, 1080p H.264), plain ffmpeg: the slip again, one more
  day, the lesson, the 2025 ovation. Stream URLs: `SEQ-A-charlie.md` § Source plan. All media in `projects/aw-buffett-tribute/src/` (git-ignored).

## 3. Local media
`find /e /x -maxdepth 7` for buffett / munger / berkshire (2 Dec 06:36, completed, 240 s cap not hit): nothing usable (two Premiere peak files of a Pabrai interview). Every source must be pulled.

## 4. Proof (YouTube Data API; counts read 2 Dec ~06:15-06:45 PKT; all files in `meta/`)
Re-read with a fresh `videos` call before the prediction is locked (`meta/videos_recheck.json`).

See `PROOF.md` for the table per beat (YouTube) and `PITCH.md` § Max-effort statement for Instagram.
