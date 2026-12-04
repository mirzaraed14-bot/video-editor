# SEQ-A: "He Saw Her On TV 💔" (the pick)

**Arc (one line):**
1. He saw a girl in a 1971 coffee commercial and fell in love.
2. He was ready to fly to Brazil, but she lived in London.
3. She said no for 10 days, then yes, "and we've never left each other since".
4. A news broadcast says it: Sir Michael Caine has died, aged 93 (Affan's addition, 2 Dec; the clip is planned, not yet heard).
5. He died at home, "surrounded by his family – his beloved wife, Shakira…" (family statement).

**Two people:** Michael and Shakira. The plan puts her on screen in the advert he describes (the advert is not yet seen: see Source plan). The family's statement gives her the last line.
**The viewer gets:** a love story they can feel in 40 seconds, and the news that it lasted to the end. The death turns a famous anecdote into a goodbye.
**Length:** ~48 s (pick, with the news line) / ~36 s (tight variant A1-tight).
**Sources:** ONE interview for the story (WIRED 2017), plus ONE news sentence before the card (planned: BBC News, row 4b). The 1971 advert is the picture and the family's words are the closing card. This is not "bits from all over YouTube": the other tellings and voices exist only as text or as competitor re-cuts (README § 2-3).

## Beats (every spoken word below was HEARD by ASR: WhisperX large-v3 + wav2vec2, `src/wired_b.wav.words.json` / `src/wired_c.wav.words.json`; in/out points are word start/end times)
**Source W** = WIRED, "Morgan Freeman, Michael Caine, and Alan Arkin Answer the Web's Most Searched Questions" (`l9obGdzeSD4`):
- the official WIRED channel's upload, 6 Apr 2017, 8,542,618 views (`meta/s_wired1.json`, read 2 Dec);
- Caine on camera, telling his own story;
- the YouTube source is 1920x1080, 23.976 fps, studio audio −23.1 LUFS, no music.

**Times** are the YouTube video's own timeline. **Shots** come from scene detection plus a look at each shot: CU = Caine single; 2S = Freeman + Caine; WIDE = all three; AF = Arkin + Freeman (no Caine).

| # | Time in source (shot) | Exact words (heard) | Picture | Notes |
|---|---|---|---|---|
| 1 HOOK | W 3:34.92-3:37.28 (2S) + W 3:41.16-3:45.46 (AF, then CU from 3:42.54) | "There was a commercial for Maxwell House came on." … "there was this beautiful girl telling you she'd got a lot of coffee in Brazil and all that." | Planned: **the 1971 Maxwell House advert** from frame 1, with a low label **SHAKIRA · 1971** when she appears (only if the pull confirms she is in it; see Source plan). Otherwise Caine | Hook card (claim only, no credit lines): **HE FELL IN LOVE / WITH A COFFEE ADVERT**, with ADVERT coloured, so the claim is on screen at 0 s. The second piece starts at a clause boundary ("there was this beautiful girl"), dropping "And there was this, from Brazil, like coffee beans, and" (3:38.00-3:41.00). It gives "She" an antecedent and gives Brazil its reason |
| 1b | W 3:46.16-3:48.14 (CU to 3:46.42, then WIDE; Arkin stands up at frame left, outside the 9:16 crop on Caine) | "She was extraordinary and I fell in love." | the advert's Shakira on "She was extraordinary", then Caine on "I fell in love" | "Fell in love" lands at ~8.6 s in audio; the hook card carries the claim from 0 s. For comparison, the 32.8M Short lands "fell in love instantly" by 5.39 s (`src/rosstelling.wav.lines.txt`, line 1). The out at 3:48.14 is 0.12 s before Arkin's "Wait" (3:48.26): cut tight |
| 2-4 | **W 3:50.42-4:22.0, one continuous take** (shots: WIDE 3:50.22 / 2S 3:53.01 / WIDE 3:55.80 / CU 3:59.47 / WIDE 4:01.73 / 2S 4:04.15 / WIDE 4:06.44 / 2S 4:08.53 / WIDE 4:10.57 / 2S 4:12.70 / **AF 4:15.66-4:17.70** / WIDE 4:17.70 / 2S 4:19.87) | "I said to my friend, we'll go to Brazil in the morning and find her. And I went down the discotheque that we hadn't gone to that night. The man came in, he said, what are you doing? The three of you, no girls. I said, I fell in love with a girl on the television tonight in a commercial. I said, Maxwell House [ASR heard "Maxwell Howes": his accent]. He said, we make that commercial. He said, she's not in Brazil. She lives in the Fulham Road in London. So I phoned her the next day. And she wouldn't go out with me. And I phoned her for 10 days and she wouldn't go out with me. But on the last day, she did. And we've never left each other since. And that's how I met my wife." | Caine crop throughout. The AF cutaway at 4:15.66-4:17.70 ("But on the last day, she did") has **no Caine**: cover it with the advert's Shakira or a photo of the young couple (≥1080 px, sourced at build) | Every sentence is kept whole and nothing in the span is reordered, so "the man" who says "we make that commercial" is introduced in his own words. "Wait a minute" (3:48.26-3:50.14, Arkin's walk-off gag) sits before the in-point. **Out-point 4:22.00:** "wife" starts at 4:21.67. The voice energy (10 ms RMS, `src/wired_c.wav`) falls to the room floor (−47 dB) by 4:21.95. A non-speech bump at 4:22.35-4:22.50 (−33 dB) stays out, and so does Freeman's "Look, he's asleep already" (4:22.95). "Never left each other since" ends at 4:19.92, just after the shot change at 4:19.87 |
| 4b NEWS (Affan, 2 Dec) | **Planned, in this order (the build takes the first that passes the test in Notes):** 1. BBC News `USnpKzC9tN0` "Acting legend Sir Michael Caine dies aged 93" (BBC News channel, 1 Dec 18:06 UTC, 5:38, 780,818 views: the biggest death-day news upload found, `meta/s_bbc1.json`). 2. Sky News `UrB4xWB2XZw` (12:14, 76,670, `meta/s_new2.json`). 3. ITV News `2_4vIePteMs` (5:00, 144,527, `meta/s_new3.json`) | **NOT heard** (YouTube blocked since 07:26; nothing pulled). The build keeps ONE sentence, ~3-4 s, in which a presenter or reporter says Sir Michael Caine has died and gives his age. For orientation only, NOT the broadcast's words: the BBC and Sky descriptions both open "Legendary actor Sir Michael Caine has died at the age of 93." | The broadcast picture, kept 16:9 full width over a blur fill (house letterbox = blur) so the strap stays readable. **NOT seen at the line:** the auto frames at 25/50/75 % (`proof_news_thumbs.jpg`) show only package footage under BBC's red strap "Actor Sir Michael Caine dies aged 93" and Sky's "BREAKING NEWS" strap, so whether a presenter is on camera at the kept sentence is open | **Selection test**, the first candidate that passes all three wins: (1) one sentence carrying name + died + age; (2) no time word inside the kept span ("today", "this morning", "tonight", "Tuesday"; CBC's "died Tuesday" is why CBC is not listed); (3) a clean word-edge in and out with no sting or music under the kept words. Hard cut in after "…that's how I met my wife.", hard cut out to row 5. Loudness matched to Caine's span by meter. **Content ID:** BBC / Sky / ITV footage is claim-prone, so keep it to the one sentence |
| 5 END | back to the 2S shot from 4:19.87, held or slowed ~3-4 s | (no new words: room tone) | Caine's WIRED frame, slowly darkening, under the card, quoted and attributed: **His family: "He died peacefully … at home, surrounded by his family – his beloved wife, Shakira …"**. Second line: **Sir Michael Caine 1933 – 2026** | These are the statement's exact words with two cuts marked by "…". The first cut removes "this morning as he would have wished;" so no time word shows. Where the statement says "Sir Michael Caine died peacefully", the card's "He" stands for "Sir Michael Caine". The words are from the ITV News and Page Six descriptions, `meta/v_batch1.json` and `meta/s_new2.json`. Born 14 Mar 1933 (Britannica biography in the 2 Dec search listing; Wikipedia) |

Runtime of the pick: 2.36 + 4.30 + 1.98 + 31.58 + ~3.5 (news) + ~4 (card) = **~48 s**, about 3 s over the 45 s story ceiling since the news line went in. Caine's take is NOT trimmed to buy it back (Affan named one change). The only option offered: hold the card ~2.5 s instead of ~4, since the news line now says the fact (~46.5 s). The cut points inside the story are unchanged: 3:37.28→3:41.16, 3:45.46→3:46.16 and 3:48.14→3:50.42.

## Variants compared (MAX-EFFORT-GATE item 3)
- **A1, the pick (above):** a tight hook, then the story as one unbroken take. Nothing is ambiguous, every line is whole, and his laugh line "The three of you, no girls" stays in.
- **A1-tight (~30 s), runner-up order:**
  - The cut: the hook pieces (1 + 1b, 8.6 s), then 3:50.42-3:53.02 ("I said to my friend, we'll go to Brazil in the morning and find her.", 2.6 s), then **4:03.47-4:22.00** (18.5 s: from "I said, Maxwell House. He said, we make that commercial…" to "…that's how I met my wife."), plus the news sentence (~3.5 s) and ~3 s of card = ~36 s.
  - **Defect it carries:** "He said, we make that commercial" follows "my friend", so a stranger hears the friend as the ad man (cold read). It needs a low label **A MAN AT THE DISCO** at 4:03.47 and still reads a little choppy.
  - Faster, but less clear.
- **A1-long (~49 s):** keeps the dropped "from Brazil, like coffee beans" sentence too. "Fell in love" moves to ~13 s, too slow.
- **A2 (cold open on the ending):** "And we've never left each other since." → the story → the card. Rejected: it spends the payoff in second 1.
- **A3 (The Jonathan Ross Show, ITV, 16 Jan 2016):** the most-viewed telling, at the core of the 32.8M Short. Heard: "I saw this lady on the television in a commercial and fell in love instantly… Michael, she's not Brazilian. She's Indian… she lives in the Fulham Road." (`src/rosstelling.wav.lines.txt`; the reference copy is a competitor re-cut).
  - **Source problem:** no official upload of this segment exists (searched the official JRS channel; that episode's official clips `c5uEafTSYsg` and `W9altlli6Ac` are other stories).
  - Every copy found is a competitor Short with burned captions, a watermark and a digital zoom.
  - Only usable if Affan has the ITV episode.

## Source plan
| Need | Source | Status |
|---|---|---|
| Caine's telling | WIRED `l9obGdzeSD4` 3:34-4:23 | **Heard**, from research copies (`src/l9obGdzeSD4_wired_b.mp4` 2:20-4:20, `_wired_c.mp4` 4:20-6:20). `--force-keyframes-at-cuts` re-encoded them (~1.5 Mbps video), so **the build re-pulls a clean copy** of 3:30-4:25 (1080p H.264, no forced keyframes) |
| The advert he saw | Maxwell House 1971 advert with Shakira Baksh, `b44PDdtW0xY` (32 s fan upload) | **NOT pulled, NOT seen:** YouTube was blocked at 07:26 before its turn. **Open:** that this upload is the "Brazil" advert he describes, that Shakira is in it, and its resolution (1971 film archive, expect SD). If it fails, the hook runs on Caine alone |
| Cover for 4:15.66-4:17.70 | the advert's Shakira, or a press photo of the young couple (≥1080 px) | build |
| News sentence (row 4b) | BBC News `USnpKzC9tN0`, then Sky `UrB4xWB2XZw`, then ITV `2_4vIePteMs`: pull the first ~90 s of each in that order, one at a time through pace.sh, and stop at the first that passes the selection test | **NOT pulled, NOT heard, NOT seen** (YouTube blocked 07:26). No non-YouTube route (bbc.com, Sky's site) without the hub's ruling |
| Family statement | text, issued to Deadline 1 Dec 2026 (quoted in the ITV News, Page Six and LiveNOW from FOX YouTube descriptions) | verified |
| Local drives | `E:\Bullshit Folder` and `X:\Claude Projects`: no Caine media | checked |

**Reference only (not build sources):** `src/Kepzl6xLIeY_rosstelling.mp4` (a competitor re-cut) and `src/_HxxSuzWVWM_smooth2023.mp4` (a photo slideshow).

## Checks
- **Minors:** none in the plan. No children or grandchildren are pictured. The card names only Shakira: the ellipsis cuts "his children and grandchildren, all of whom he loved so very much". Avoid the 1973-74 baby photos of daughter Natasha and any grandchild shots. **The news sentence is checked frame by frame at build:** death-day packages can carry family photos (BBC's 25 % frame shows Caine with Shakira, adults only).
- **Censor:** nothing to censor in the kept words.
- **Facts:**
  - 1971 Maxwell House advert. Married 8 Jan 1973 (Wikipedia + Smooth Radio/Yahoo pieces in the 2 Dec search; the cineatomy reel says "tied the knot in Las Vegas on 8 January 1973"). Never name the chapel: sources conflict.
  - Died 1 Dec 2026 "at home" (family statement). "In London… at the age of 93" is from the Yahoo live blog's verbatim text (read 2 Dec); "at his London home" is from AP/Euronews. The statement itself gives no age. No cause is given or implied.
  - "10 days" is his own word. CBS 2015 printed "10 times", so no number goes on a card.
- **Time words:** none in Caine's span. **The news sentence is UNCHECKED** (unheard): selection test (2) keeps "today", "this morning", "tonight" and "Tuesday" out. **Open:** the broadcast's on-screen strap (BBC "Actor Sir Michael Caine dies aged 93", Sky "BREAKING NEWS") read on a post date of 2 Dec or later. It is the real 1 Dec broadcast, so it reads as archive, but it is named here, not passed. The card carries no date, only 1933 – 2026.
- **Audio:**
  - WIRED studio audio, −23.1 LUFS over the telling, no music.
  - Inside 3:50.42-4:22.0, ASR found no voice but Caine's.
  - Build check by meter, never aloud: a non-word "hrm" from Freeman would not be transcribed. Check the energy against Caine's mouth.
- **Picture:**
  - 9:16 crops at 1.78x. The crop test of the WIDE shot (4:18.8) and the 2S (4:08.0), `proof_crop_test.jpg`, both give a clean seated medium shot of Caine. The 4 disco-span shots all contain Caine.
  - The anchor test against the Prince ABC panel (PITCH-CHECKLIST § 2) runs at build on the clean re-pull.
