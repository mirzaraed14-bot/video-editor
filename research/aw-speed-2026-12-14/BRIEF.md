# AW × IShowSpeed told story: "Her Worst Student Got Famous 😭" (aw-speed14, 14 Dec 2026)

## ▶ STATUS: resume here
- **15 Dec ~02:05 PKT: Affan approved the sequence ("ok go ahead and build it").** The raw cut is being built by the session
  speed-teacher-build (`local_7d048f5d-f8c6-4874-a73b-e9ab1cd475aa`, Sonnet) from `projects/speed-teacher-worst-student/BUILD-BRIEF.md`.
  The choices are on their recommended side: "Super Bowl" cut, row 11 kept, Suni Lee's sound kept.
- Pick: Speed's high-school Spanish teacher, Ms. O'Connor, tells him she saw him in a DICK'S ad and told her family "I know
  that kid". Her son, whose idol is Speed, said "no way". The Short opens on the chapel line "I ain't had no friends, bro".
- **Bar, said plainly:** my locked number is 90K in 7 days, with a 12 % chance of 500K+. It's the best Speed story I found,
  not a likely winner.
- Before the build: Affan's OK (YouTube downloads were unblocked on 14 Dec, per the hub); download the two video windows (§ 7); probe them;
  contact-sheet every row (row 2 included); run the sharpness test against the Prince ABC footage; measure the ad's sound
  under row 8; Affan's ear settles row 11's name and row 8's words.
- Files: `CANDIDATES.md` (28 leads + why each was dropped), `api/` (YouTube API JSON), `asr/` (transcriptions, loudness),
  `README.md` (log). Resume from here, not from chat.

## 1. THE SEQUENCE (word for word)
**A** = `KCOIJjpLk1M` Live Speedy, "iShowSpeed Returns To His Hometown..", https://www.youtube.com/watch?v=KCOIJjpLk1M
(1:34:00, 1080p60, 2025-09-10). **B** = `a8XX_3cDfck` DICK'S, "Speed Shopping - Shoes for Every Athlete",
https://www.youtube.com/watch?v=a8XX_3cDfck (1:01, HD, 2025-03-20). Times are seconds into each YouTube video (A's match
the m4a on disk). A's word times come from WhisperX large-v3 run on short slices, checked against a loudness trace. Every
in/out on A sits in a measured gap between words, some only 15-60 ms wide, so the boundary script (`polish-boundaries.py`)
**must** run on them. B's times come from frames only; they get timed and measured at download.

| # | Short time | Who speaks | Source, in → out | Words (the captions) | On screen |
|---|---|---|---|---|---|
| 1 | 0:00.00-0:03.91 | **Speed** | A 1249.74 → 1253.65 | "I was writing a notebook because I ain't had no friends, bro. Ain't nobody was talking to me." | Speed alone in his old school's empty chapel, in the chair he sat in as a kid. Low label: "IShowSpeed, back at his old school". First frame starts on the line's first word. |
| 2 | 0:03.91-0:06.71 | **Ms. O'Connor**, then Speed | A 1058.60 → 1061.40 | O'Connor: "My worst student." Speed: "Oh, don't say that." | The classroom, mid-hug (her face is in the hug on "My worst student" and shows, laughing, by 1060.6). Low label: "Speed's high-school Spanish teacher". |
| 3 | 0:06.71-0:07.98 | O'Connor | A 1065.68 → 1066.95 | "I have to tell you the story." | Both standing in the classroom. |
| 4 | 0:07.98-0:10.88 | O'Connor | A 1070.95 → 1073.85 | "And they have this commercial, I believe it was Dick's." | Same shot. Her "So watching Super Bowl with my family. Yes." (1067.35-1070.13) is cut: choice C1. |
| 5 | 0:10.88-0:14.38 | O'Connor | A 1075.60 → 1079.10 | "And a famous football player is riding a goat." | Classroom. At 0:12.68-0:14.38, cut to **B 0:47.9-0:49.6**: Tom Brady riding the goat in the ad (picture only, her voice runs under). |
| 6 | 0:14.38-0:16.16 | Speed, then O'Connor | A 1080.22 → 1082.00 | Speed: "Tom Brady." O'Connor: "Yes, Tom Brady." | Classroom. |
| 7 | 0:16.16-0:19.48 | O'Connor | A 1082.38 → 1085.70 | "And then all of a sudden, you come out and you do a somersault." | Classroom. At 0:17.68-0:19.48, cut to **B 0:24.0-0:25.8**: Speed's backflip in the ad (take-off 24.2, upside down 24.8-25.1, landing 25.3-25.7; picture only). |
| 8 | 0:19.48-0:20.78 | **Suni Lee** (in the ad) | B 0:25.9 → 0:27.2, with the ad's own sound | "Hm, that's cute." | Suni Lee's close-up, smiling (frame at 0:26.0). Low label: "Suni Lee, in the ad". The words come from YouTube's transcript; the frames put them in her close-up. Ear check owed. |
| 9 | 0:20.78-0:23.88 | O'Connor | A 1088.40 → 1091.50 | "And I said to my family, I know that kid." | Classroom. |
| 10 | 0:23.88-0:29.68 | O'Connor | A 1091.70 → 1097.50 | "And my son says, 'No, you don't. There's no way.' You are his idol. And he said, 'There is no way.'" | Classroom. She's telling Speed he is her son's idol. |
| 11 | 0:29.68-0:34.38 | O'Connor | A 1097.80 → 1102.50 | "And I said, 'What's his name?' And my son said, 'You tell me.' I said, 'Darren Watkins.'" | Classroom. ⚠️ The name: two Whisper models hear "Aaron Watkins" and YouTube "Jerry Watkins". His legal name is Darren Watkins Jr, and 30 s later in the same room Speed answers her Spanish-class question "How do you call yourself?" with "Darren." (1126.60, clearly read). Affan's ear decides the caption: choice C2. |
| 12 | 0:34.38-0:39.05 | O'Connor, then Speed | A 1102.63 → 1107.30 | O'Connor: "And my son all of a sudden gets on his phone and is telling all his friends." Speed: "That's crazy." | Classroom. This echoes row 1, "no friends" → "telling all his friends", in their own words. Out sits before her soft "I'm so glad you're doing well" (1107.4-1108.9). |
| 13 | 0:39.05-0:52.55 | Speed and O'Connor, **one unbroken take** | A 1130.80 → 1144.30 | Speed: "You wrote me up. You was the only teacher who wrote me up." O'Connor: "Did it make you a better person?" Speed: "It did." O'Connor: "See? It's because of me that you're doing all this." Speed: "Thank you. Thank you so much, Ms. O'Connor." O'Connor: "Oh, my gosh. I'm very proud of you." | By the filing cabinets; they hug on "Oh, my gosh". **The last word is "you" (ends 1144.23). Out at 1144.30, before Speed's "That's great" (1144.37).** The uploaded VOD has its own jump cut in the silence at 1130.5-1130.8 (the stream clock jumps 287:14:57 → 287:16:14). The row starts after it, so the picture has no jump. |

**Length: 52.55 s.** Without row 11 (choice C2b): 47.85 s.

## 2. Max-effort statement
Done for this pitch:
- **Searches:** 9 YouTube API searches (the teacher beat in 3 phrasings, the chapel beat in 1, the ad in 1, the story hunt
  in 4), plus 3,562 cached Speed titles searched for the chapel beat's other phrasings ("lonely", "no friends").
- **Instagram:** 6 page loads (3 keyword searches, 3 posts read).
- **Frames:** the hometown VOD checked at 22 points across both windows, in Affan's Chrome, muted and paused; the ad at
  about 20 points.
- **Words:** every A line read 3-4 times (WhisperX medium, WhisperX large-v3 on short slices, YouTube's transcript panel,
  the 13 Nov scout).
- **Audio:** loudness measured on the stream audio.
- **Variants:** 3 compared (§ 8), runner-up named.
- **Other tellings and other voices:** every other upload of this moment re-cuts the same stream (Anecdotale, Speedyshorts,
  Clipflix, KURVEBALL, streamcreamtv). Local TV searched (WCPO, WLWT, FOX19, Local 12): no package found with her or the
  staff on camera. Speed's own other telling of school loneliness is the Aspire podcast (variant 1c).
- **Facts searched:** the ad's launch date, Speed's news this year, the school (Purcell Marian, Cincinnati).
- **Reviews:** the Fable advisor before committing and on the final; a cold read by a fresh Sonnet reader, all 16 notes
  applied or answered.

What the final review changed:
- Row 13's in-point moved from 1126.58 to 1130.80. A short-slice read and the loudness trace showed that "You wrote me up"
  starts at 1130.87; the long-slice read had smeared it 4 s early. The Short lost 3.7 s, and row 13 is now one take with no
  jump cut.
- Row 2's out moved to 1061.40 so "that" isn't clipped.
- Row 12's out moved to 1107.30.
- Row 3's in moved to 1065.68 so it doesn't clip "you".

## 3. Title, premise, description
- **Title: "Her Worst Student Got Famous 😭"**, 5 words and 30 characters. It follows the AW style: role ("her worst
  student"), verb ("got famous"), the reversal, and an emoji. Alternative: "Teacher's Worst Student Got Famous 😭" (5 words,
  36 characters).
- **Premise (one line):** the kid nobody talked to at school is now the idol of his strict teacher's son, and she tells him
  she's proud.
- **Arc:**
  - setup: no friends, "my worst student";
  - turn: she saw him on TV, and her son, a fan of his, didn't believe her;
  - ending, warm: "It's because of me … I'm very proud of you."
  - "You wrote me up" first comes in row 13, as Speed's own comeback: the reveal of why she called him her worst student.
- **Description (SOP 4):** "IShowSpeed went back to his old high school and ran into the Spanish teacher who used to write
  him up. Then she told him how her son reacted when she said she knew him." #ishowspeed #speed #highschool #teacher #shorts

## 4. Choices for Affan
- **C1, "Super Bowl":** she says "watching Super Bowl with my family", but the ad launched on 20 Mar 2025 for March Madness.
  Sources: DICK'S release via PR Newswire, carried by nasdaq.com; MediaPost on the March Madness tie-in; the official upload
  `2J0VoWv4p40` is dated 2025-03-20.
  - **Recommended: cut it,** as the sequence does.
  - Keep it (+2.8 s), and the comments will correct her.
- **C2, the name (row 11):**
  - (a) keep it, captioned "Darren Watkins" if your ear agrees. **Recommended:** her son quizzing her is the funniest beat.
  - (b) cut row 11 (−4.70 s). The story still reads: "…There is no way." → "And my son all of a sudden…".
- **C3, the ad's sound (row 8):**
  - **Recommended: keep Suni Lee's "Hm, that's cute."** It's the second source's spoken line (SOP 1). The ad's own music
    likely runs under it (risk 2).
  - Or play the ad as picture only (−1.30 s). SOP 1 then rests on the ad's pictures alone.
- **C4, the opener (§ 8):** the chapel line (recommended), "My worst student.", or Speed's Aspire podcast line.

## 5. Gate statement (PITCH-CHECKLIST § 0)
**Two lines are weak, named first:**
1. **SOP 1: the 80 % share guideline fails.**
   - A carries 51.25 s of the 52.55 s of dialogue (97.5 %).
   - B carries 1.30 s of dialogue (row 8) and 3.50 s of pictures (rows 5 and 7).
   - Two source videos are stitched, so the must-pass part of SOP 1 passes on the hub's 9 Dec reading, but this is a
     one-stream Short. Variant 1c brings A to about 85 %.
   - Worth it anyway: the story is told in full in one place, and no second telling with her on camera exists (§ 2).
2. **Source quality is OPEN.** Nothing can be downloaded or probed while YouTube is blocked.
   - What's known: the API lists both A and B as HD; A offers 1080p60; B played 1920 wide.
   - Sharpness test and contact sheet come at download. A soft window kills the pick then (SOP 3).

| Gate | Result | Evidence |
|---|---|---|
| SOP 1 two sources | PASS (must-pass part) / FAIL (80 % guideline) | A + B stitched; A 97.5 % of the dialogue; voices on camera: Speed, Ms. O'Connor, Suni Lee |
| SOP 2 one premise | PASS | § 3 premise; every row builds it or pays it off |
| SOP 3 HD on camera | PASS on the listing, probe at download | API `definition: hd` for A and B; A's formats 299/312 = 1080p60 (`aw-speed-pick-2026-11-13/src/KCOIJjpLk1M.info.json`); every speaker on camera while speaking (A frames 1057, 1059.1, 1060.6, 1068, 1085, 1100, 1107.6, 1108, 1130.8, 1131.3, 1132.1, 1132.6, 1134.6, 1136, 1143, 1238, 1250; B 0:26.0) |
| SOP 5 niche 5 of 7 | PASS | last 6 uploads (HUB, 14 Dec): Paris moonwalk 14 Dec (MJ), Thriller 13 Dec (MJ), Radcliffe new Harry 11 Dec (HP), Swore 11 Dec (MJ), RDJ Doom 11 Dec (test), Draco 8 Dec (HP). With this Speed Short: 6 pillars of 7 |
| SOP 6 cold open, spoken end | PASS | 0.0 s is the first word of "I was writing a notebook…"; the last word is "…proud of you." |
| SOP 7 pitch format | PASS | title, premise, both links, every row timed |
| G1 quotable image | PASS | "I was writing a notebook because I ain't had no friends, bro"; "a famous football player is riding a goat"; "gets on his phone and is telling all his friends" |
| G2 what's on screen | PASS | the real chapel chair; the classroom; the hug; the ad itself (Brady on the goat at B 0:48.5, the flip at B 0:24.2-25.7) |
| G3 tone | PASS | unscripted, warm, teasing ("My worst student"), not a talk-show laugh |
| G4 freshness | PASS, with one already-seen risk | Our join (no friends → her son's idol → "proud of you") wasn't found as a Short in `s07` "ishowspeed spanish teacher", `s08` "ishowspeed no friends high school chapel", `s09` "ishowspeed teacher son commercial idol", `s04` or `s06`. The chapel line alone is `BQQ9QVo-xAM` (7,254,280 views, 2025-09-09). That counts as proof since 11 Nov, but some viewers will have seen our first 4 s. Ours differs by its second half: the teacher's story isn't in that Short. The teacher beat as a Short peaks at 84,619 (`oXxGUEkRrZI`), and none of those cut to her son. |
| G5 facts | PASS (one slip cut) | Every claim is in their own words. The "Super Bowl" slip is cut (C1). The ad, Brady on the goat and the flip are on DICK'S own upload. The school is Purcell Marian. News search: the year's Speed stories are AP's "breakthrough entertainer" profile (Dec 2026), a botted-stream report (May) and claims of Chinese-government pay, which his team answered; none touches this story. **By ear: Affan's, at the raw cut.** I can't listen. The machine reads agree on every A word except the name; "the only teacher" was read "person" once, by the long-slice pass that also mistimed the line, and "teacher" by the other three. |
| Judgment (real comments) | PASS | "The worst student come out to be the only one who is successful 😂" (133 likes, `oXxGUEkRrZI`); "Speed is the definition of making the right guy famous bruh" (3,610, `OCxPlryLsOo`); "The way he said ' i had no friends ' that so much sad" (628, `BQQ9QVo-xAM`); IG: "Ishowspeed had no freinds now everyone wants to be his freinds til this day" (`DIdj6q8sfYX`). She reverses it in her own voice: "You are his idol … I'm very proud of you." |
| Shape | PASS | Closest to F1 in FRAMEWORKS.md ("the wrong belief, corrected"), with a warm ending instead of a wound: belief said aloud ("my worst student", "no friends") → proof (her son, the ad) → her own voice ("proud of you"). One topic, one arc. |
| Source quality | OPEN (see above) | Audio measured on the m4a: teacher window −20.7 LUFS, noise floor −53.9 dB, peak −9.6 dBFS; chapel −23.3 LUFS, floor −50.8 dB. No music under the stream voices; the ad (row 8) is unmeasured. No minors on frame: the classroom has only her and Speed, the hallway adults, the chapel Speed alone; her son is only mentioned. |
| Proof | PASS | § 6 |
| His rules | PASS | no music bed; two subtle subscribe prompts, no end screen; labels low, captions just under the lips; no drug or self-harm words; no face-cam outro |
| **Why it's interesting** | — | The teacher who called him her worst student is the one bragging now: her own son didn't believe she taught him. |

## 6. Viral chance (outside proof, copied from `api/` and the pages)
- **The hook beat:**
  - `BQQ9QVo-xAM` Goofy Recaps, the chapel line, 22 s: **7,254,280 views, 91,110 likes** (2025-09-09).
  - Same window, other cuts: `x-c4GHmptdo` 24,470; `4biv3gHWOg4` "Was Lonely in High School" 125,393.
  - IG: ishowspeed_fangang `DIdj6q8sfYX` "Speed in high school": **84.3K likes, 470 comments** (15 Apr 2025).
- **The teacher beat:**
  - `OCxPlryLsOo` Anecdotale 4:52: **1,760,724 views, 33,824 likes** (2025-09-10). Top comment "'My worst student'😅",
    2,040 likes.
  - As Shorts: `oXxGUEkRrZI` 84,619; `YHXOMOL_z4I` 58,471; `u-aMgZPG34M` 30,402.
  - IG streamcreamtv `DOY1fqvAJc8`: 1,844 likes.
- **The source and the ad:** `KCOIJjpLk1M` 1,854,622; the ad `2J0VoWv4p40` 22,377,768.
- **The tone's lane (Speed wholesome edits):** `NYjLwZT-ylM` 195,715,296; `4PMPoZNDSn8` 109,816,367 (his dad
  "supporting him").
- **Our own Speed record** (`research/aw-winner-hunt-2026-12-09/CALIBRATION.md`):
  - 0 of 4 in 2026 (368,171; 73,715; 44,124; 27,230);
  - the one winner ever, 950,157 (Dec 2024);
  - our Speed hit rate: 10 %.

**Locked prediction: 90K in 7 days** (80 % range 25K-450K); **12 % chance of 500K+**.
- Why 12 %: a little over our 10 % Speed rate for a hook proven at 7.25M and a warm ending, held down by our 0-for-4 Speed
  year.
- **Biggest named failure:** AW's mostly MJ/HP audience doesn't stop for a sad Speed line, and the payoff is 40 s away.
- **If it flops (5K):** the first 4 s look like a re-upload of the 7.25M Goofy Recaps Short (same chair, same line) and get
  swiped as "seen it"; the stream clock in the frame makes it read as a clip channel.
- **If it explodes (5M):** the reversal lands in the Speed wholesome lane (90M-225M edits), and the comments fight over
  "the write-up made him".

## 7. Risks
1. SOP 1's 80 % guideline fails (97.5 % from one stream). Named first above.
2. Row 8 is the only line from the second source. Its words and timing aren't measured yet, and the ad's own music likely
   runs under Suni Lee's voice. If it's loud, take C3's picture-only version.
3. The name in row 11 is the one word the reads don't agree on. Cut it if your ear can't settle it.
4. The chapel line is already a 7.25M Short, so some viewers will have seen it (G4).
5. **The stream overlay:**
   - the face-centred 9:16 reframe drops the chat;
   - the stream clock (top centre) may stay in some shots;
   - per the 11 Dec logos rule, no blur or off-centre crop is aimed at it.
6. Row 2's hook word lands while her face is in the hug. She's on camera, but her face shows only from about 1060.3.
7. Speed's AW record in 2026 is 0 for 4.

## 8. On disk vs to download
- **On disk:** A's audio only, `research/aw-speed-pick-2026-11-13/src/KCOIJjpLk1M.m4a`. Every transcription and loudness
  reading here comes from it.
- **To download** (YouTube unblocked 14 Dec; still waits on Affan's OK):
  - A's video at 1080p60, two windows: 1056-1146 s (90 s) and 1247-1255 s (8 s);
  - B, `a8XX_3cDfck`, whole (61 s);
  - optional C (variant 1c): Aspire `_Or7gHGYb9Q`, the window around podcast audio 0:07:16-0:07:40. Its video offset must
    be measured there, because it drifts.
- Build cost: one standard AW Short (2 sources, 13 rows, 2 cutaways). No Topaz expected at 1080p60.

## 9. Variants compared (3)
| Variant | Hook (first 3 s) | Order | Verdict |
|---|---|---|---|
| **1a** | chapel: "I ain't had no friends, bro" | chapel → teacher → "proud of you" | **recommended**: the hook is proven at 7.25M, and it sets up the "no friends → all his friends" echo |
| 1b | "My worst student." | teacher only, same ending | **runner-up**: a funnier open, but the teacher beat tops out at 84,619 as a Short and the echo is lost (−3.91 s) |
| 1c | Aspire, Speed on Emma Grede's podcast: "I didn't live a normal teenage life. I tried to go back to school when I was 16 … Nobody would talk to me." | Aspire → chapel → teacher | option: a third source and a lower A share (about 85 %), but that clip as a Short did 27,417 (`t6LeDcCKWW4`), and it adds about 8 s before the teacher |

Story runner-up (a different Speed story): his roommate Bobby Brown on the family stream (`CmnDmFYeRow`). No outside proof
yet (CANDIDATES #2).
