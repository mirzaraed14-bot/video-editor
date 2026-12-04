# SEQ-A (THE PICK, his ending 2 Dec): "Buffett Still Called For Charlie 💔"

**Arc (one line):** he lost Charlie Munger, his only business partner, in Nov 2023 → at the first meeting without him (May 2024)
he still turned and called "Charlie?" → asked what he'd do with one more day, he says in effect they already had it, and they'd
just do what they always did → his advice: start meeting the people you'd spend your last day with, tomorrow → the news breaks: CNBC, 1 Dec 2026,
"passed away peacefully today at the age of 96".
**Two people:** Warren Buffett and Charlie Munger. Wound (the slip) → warmth (one more day) → lesson (don't wait).
**The viewer gets:** "don't wait for the last day to spend time with the people you love", in the voice of the greatest investor,
the week he died.
**One topic:** Warren and Charlie. Kindness / Becky Quick is kept OUT (that is SEQ-B; adding it here makes two topics).
**Voices:** Buffett only, from CNBC's broadcasts of two Berkshire meetings (first-party, on camera). No third party, no narrator.

## Source plan: CNBC's own archive, NOT YouTube
Every beat exists in 1080p H.264 (4.5 Mbps, AAC) on CNBC's Warren Buffett Archive, streamed from cnbc-hls.akamaized.net. It needs no
YouTube pull (YouTube is BLOCKED on this PC since 07:23 today). Our research pulls are in
`projects/aw-buffett-tribute/src/` (git-ignored media), with their transcripts beside them (`*.16k.wav.txt` / `.words.json`).
- **2024 morning session** (page `buffett.cnbc.com/video/2024/05/06/morning-session---2024-meeting.html`, 2:55:11):
  `https://cnbc-hls.akamaized.net/7000339334/MBR/a5d00e10-0a4d-11ef-a6b9-9bab6f62c7b3/1714850605203-BUFFETT-Archive-050424-Morning-2` + `_MBR_4500.m3u8` (1080p video) and `_audio.m3u8`.
- **2025 afternoon session** (page `buffett.cnbc.com/video/2025/05/05/afternoon-session---2025-meeting.html`, 2:03:31):
  `https://cnbc-hls.akamaized.net/7000374903/MBR/6d30d9e0-293c-11f0-abba-bdcaa762f870/1746399872333-1ED4-BAM-050425-AfternoonSession-2` + `_MBR_4500.m3u8` / `_audio.m3u8`.
- Pull = `ffmpeg -ss <s> -i <video m3u8> -ss <s> -i <audio m3u8> -t <dur> -map 0:v:0 -map 1:a:0 -c copy out.mp4` (no cookies, one call).
  The same moments on CNBC Television's YouTube uploads sit ~5-6 s LATER (`j3qiDOL5V4M`: "Charlie?" at 39:03.1 vs 38:57.8 here).
- Bug: the archive burns a small "Buffett Archive / CNBC" tag bottom-right; every Buffett crop below excludes it (check at the crop).
- **Hub ruling (2 Dec, logged in HUB.md): this route is APPROVED for the research and the build.** CNBC's own public archive counts
  as first-party HQ. Rules: one stream at a time, ≥ 60 s apart, sections ≤ 5 min; plain curl / ffmpeg, never cookies or tokens;
  stop at the first 403 / 429 / geo block and tell the hub.
- **A/V sync caveat (hub):** the research pulls input-seek two separate HLS playlists (video + audio) with `-c copy`, so they can
  snap to different segments. Our pulls show it: stream start times differ (`cnbcsite_slip` video 0.000 / audio 0.368 s;
  `cnbcsite_onemoreday` video 1.947 / audio 0.016 s). The timecodes in this file come from the AUDIO (ASR), so they hold; the
  picture timecodes (shots, close-ups) are ±2 s. **The build must:** re-pull each beat with `-copyts` and a ≥ 5 s margin on both
  sides, build the mezzanine aligned by PTS, and prove every CNBC beat's A/V sync (mouth vs voice energy) in its sync table.

## Beats (timecodes = seconds into the CNBC archive session; all words HEARD by faster-whisper on our pulls)

| # | t (approx) | Beat | Exact words (HEARD) | Archive timecode | Picture | Quality / flags |
|---|---|---|---|---|---|---|
| 1 | 0.0-3.0 | HOOK card (claim only, key word coloured), captions from frame 1 | card: **WARREN BUFFETT DIED AT 96** | card over beat 2 | beat 2 | |
| 2 | 0.0-~12 | THE SLIP. Label low: MAY 2024, FIRST MEETING WITHOUT CHARLIE | "Charlie?" (p0.92) / "Oh, Charlie. I'm so used to it." / (laughter + applause, trim to ~2 s) / "I had actually checked myself a couple times already, but I'll slip again." | 2024 morning 2337.8 ("Charlie?") → 2338.7-2340.7 ("Oh, Charlie ... used to it") → applause → 2349.3-2356.4 ("I had ... slip again") | **Wide two-shot only** (sampled every 0.5 s on both the YouTube and archive copies: no Buffett single during the line). Build: the house stacked split (`presets/youtube-shorts/abundance-wisdom/README.md` § 13), a Buffett crop on top, Abel's laughing / clapping close-up (~2343-2347) below | 1080p; -24.4 LUFS, floor -55.7 dB. **Two words disputed:** "Oh, Charlie. I'm so used to it." = CNBC's web transcript + faster-whisper medium; medium.en heard "[Oh,] Charlie, I'm so used to that." twice. Captions by ear on the final mix. Buffett's face ~110 px tall at source: **anchor test OPEN** |
| 3 | ~12-15 | THE QUESTION, as a card | card: IF YOU HAD ONE MORE DAY WITH CHARLIE? (the asker said: "if you had one more day with Charlie, what would you do with him?", 2024 morning 4964.9-4972.9) | — | Buffett listening (close-up, ~4975-4983) or a Warren + Charlie two-shot from the 2023 meeting (NOT pulled: the build sources it from CNBC's 2023 archive if wanted) so the AW audience sees who Charlie was | **The asker is a CHILD, on screen** (a boy at the audience mic the moderator calls "Station five", archive 4966-4973): never on screen. His voice over Buffett's picture = Affan's call; the card is the default |
| 4 | ~15-19 | ONE MORE DAY | "Well, it's kind of interesting because, in effect, I did have one more day." | 2024 morning 4984.2-4988.2 | **Buffett single, medium close-up** (HD, face ~300 px) | -23.9 LUFS, floor -58.1 dB, clean |
| 5 | ~19-24 | (optional, cut first for length) | "But we never had any doubts about the other person, period." | 5121.3-5128.2 | Buffett single | same |
| 6 | ~24-33 | THE SAME DAY | "And so, if I'd have had another day with him, we'd probably have done the same thing we were doing in the earlier days. And we wouldn't have wanted to know that we only had one day." | 5131.0-5140.0 | Buffett single | same |
| 7 | ~33-50 | THE LESSON | "What you should probably ask yourself is that, who do you feel that you'd want to start spending the last day of your life with, and then figure out a way to start meeting them tomorrow, and meet them as often as you can." ("start meeting them tomorrow": medium.en and CNBC's transcript; the second model heard "start meeting them, or tomorrow", p0.61 on "or": by ear at build) + tail **disputed**: "[That's / 'cause] why [I] wait until the last day" (medium.en: "That's why I waited till the last day"; medium: "That's why I wait until the last day"; CNBC transcript: "because why wait until the last day."). Ear check at build; if it stays unclear, end on "...as often as you can." | 2024 morning 5382.6-5404.3 ("...can"), tail 5404.8-5407.4; then "and don't bother with the others" 5408.7-5411.0 + applause (a laugh button: keep or cut by ear) | Buffett single | -26.5 LUFS, floor -56.4 dB. Long pauses inside the line (raw 22 s): tighten to ~15-17 s without cutting mid-phrase |
| 8 | ~48-54 | **END: THE NEWS, HARD (Affan, 2 Dec: "at the end we break the news with a news clip ... to end it hard")** | HEARD (CNBC live break-in, 1 Dec 2026, preempting Mad Money, Becky Quick): "Warren Buffett, the chairman emeritus of Berkshire Hathaway, passed away peacefully today at the age of 96." Optional lead-in (+4 s): "...we do have some sad news to bring to our viewers tonight." | cnbc.com/video/2026/12/01/warren-buffett-dead-at-96.html (6:28; YouTube copy `_mlVrhYQcjs`, 298,742 views); line at 8.26-14.22 s, lead-in 4.94-7.96 s. HLS: `https://cnbc-hls.akamaized.net/7000432899/MBR/303bf5e0-eddc-11f1-b7c9-153cda6d0605/1796166525-49980614951-hd` + `_MBR_4500.m3u8` / `_audio.m3u8` | Becky Quick on set: red BREAKING NEWS banner ~3-9 s, then the chyron WARREN BUFFETT DEAD AT 96 from ~12 s. Keep the banner/chyron in frame (16:9 letterboxed on the AW blur, or a crop that holds them) | 1920x1080 H.264; -26.0 LUFS, floor -50.4 dB, clean studio read. **Time words "today" / "tonight":** they are the broadcast's own words on 1 Dec. Default: keep them, with a low label 1 DEC 2026 so they read as the news of that day. Pull `news_cnbc_open.mp4` (0-75 s, `-copyts`) |

| 9 | +3-4 s | **APPROVED (Affan 2 Dec: "add it and build the raw now in premier"; no comment card): THE TWO OF THEM, TOGETHER.** No speaker has said "reunited" on camera yet, so the picture says it: cut from the news line to Warren and Charlie side by side, smiling, held 3-4 s. Label low: MAY 2023, THEIR LAST MEETING TOGETHER. (The comment-card option was offered and NOT chosen.) | no words (room tone / applause from the same reel) | CNBC Buffett Archive 2023 highlight reel `https://cnbc-hls.akamaized.net/7000298053/MBR/dbe8cf70-ed14-11ed-bb64-9b5faec8e2dd/BAM-2023-HighlightReel` + `_MBR_4500.m3u8` (the two-shot runs through most of it; frame checked at 30 s: `src/sheets/hl2023_30.jpg`); our pull `src/cnbc_tributes/hl2023.ts` (0-240 s) | two-shot, 1080p, both faces ~90 px tall at source: a 9:16 crop holds both only as a letterbox (AW blur) or a slow push from Warren to Charlie | "last meeting together" = the 6 May 2023 Berkshire meeting; Munger died 28 Nov 2023 |

**Order (Affan, 2 Dec, his paste):** beats 1-6 exactly as he listed them (hook + slip, the question card, one more day, "never had any doubts" [first cut if long], the same day, the lesson), then the CNBC news break as the hard ending. The May 2025 ovation is OUT (his ending replaces it). Length ~50-54 s; the build tightens pauses.
**Note (not changed, his call):** the hook card WARREN BUFFETT DIED AT 96 already says what the ending news says. Kept as he wrote it.

## Hooks (2 compared)
- **H1 (pick): card WARREN BUFFETT DIED AT 96 over the cold open "Charlie?".** The news is why anyone stops this week; the cold
  open is a question the viewer can't answer yet (who is Charlie, why is he calling him?), answered by the label and "I'll slip again".
- **H2: card HE STILL CALLED FOR CHARLIE over the same cold open.** Stronger curiosity for people who already know the news, but
  it drops the news words the feed is searching for, and "Charlie" means nothing to the AW audience (52 % female, 25-44) before
  the label lands. Runner-up.

## Orders (2 compared)
- **O1 (pick, his order 2 Dec): slip → question → one more day → (no doubts) → same day → lesson → the CNBC news break.** Wound, warmth, the usable line, then the news lands hard. (Before his note the ending was the May 2025 ovation.)
- **O2: lesson first (his question as the hook) → slip → one more day → ovation.** Spends the payoff in the first 3 s and leaves
  the ending on a reaction instead of a line. Rejected.

## Checks
- **Minors:** the one-more-day asker is a boy, on screen at the mic: card by default, never on screen. The 2025 crowd shots are
  adults in the front rows (wide shots, faces small); recheck any close crowd frame at the build.
- **Censor:** no drug or self-harm words. "die" / "last day of your life" are not on the censor list.
- **Time words:** none in Buffett's lines ("tomorrow" is advice, not a date). Card "DIED AT 96" (no "today"). The news ending says "today" (and "tonight" in the optional lead-in): the broadcast's own words of 1 Dec, kept by default with a low label 1 DEC 2026. Label MAY 2024 on the slip.
- **Facts on screen:** Munger died 28 Nov 2023 (Berkshire's 2023 release, businesswire.com/news/home/20231128291373/en, seen in a 2 Dec web search; not saved here); Buffett died 1 Dec 2026 at 96 (`sources/berkshire-release-dec0126.pdf`).
  "His last meeting as CEO" = 3 May 2025 (he retired as CEO on 1 Jan 2026: NPR, npr.org/2026/01/01/nx-s1-5661491; at the 2 May 2026 meeting he sat with
  the board on the floor while Abel ran it: AP via ny1.com/nyc/all-boroughs/ap-top-news/2026/05/02/...; both seen in 2 Dec web searches,
  not saved here). The label only needs "MAY 2025", which is on the footage page itself.
  If any partnership length appears, only "more than six decades" (Abel's tribute).
- **Speculation:** none about the cause. No "reunited" card (a belief, not a fact): the comments say it for us.
