# VERIFY: Gemini's 5 cuts, word for word (aw-rickman-rowling, 9 Dec 2026)

Every source was pulled through `pace.sh` (HLS, sections of 2:00 or less) and read by ear with WhisperX **small.en**. These are research
reads, not build transcripts: the build re-reads with large-v3. Each source has a word file in `asr/` (`*.words.json`, `*.lines.txt`)
and a picture in `frames/`.

**Times.** A time inside a pulled section is the section start plus the offset in the file. Sections are cut on keyframes, so allow
±1 s until the build re-times them against the full video.

Gemini's text: `GEMINI-SEQUENCE.md`. It carries no links.

| # | Gemini says (speaker, words) | Verdict |
|---|---|---|
| 1 | Rowling: "He was the only person I told: 'You were in love with Harry's mother.'" | **NOT FOUND on camera.** Print only. |
| 2 | Rickman: "She gave me one tiny, little, left-of-field piece of information… straight down the line as everybody thought." | **NOT FOUND on camera.** Print / phone interview only. The nearest on-camera original: Rickman at BUILD 2015 (BeaEBW4Ekrc), with different words ("She gave me one small image … I'll never tell anybody that"). |
| 3 | Rowling: "I talked him through it: 'You are a double agent…' … way before it came in the movies." | **NOT FOUND on camera.** Print only. |
| 4 | Radcliffe (HSC 2024): "I was so intimidated by Alan Rickman. How can you not be by that voice? For the first three movies, I was terrified of him. I was like, 'This guy hates me.'" | **CLOSE.** Real, but compressed, and it is AW's own 12 Nov hook. |
| 5 | Radcliffe (Return to Hogwarts): "He had the inside line—he never told Chris Columbus, he never told anybody. He kept that secret for ten years, and the second he saw I really wanted to work, he became one of my biggest supporters." | **PARAPHRASED-STITCHED.** Two real sources, plus two phrases found in no source. |

---

## Cut 1: Rowling, "the only person I told"
- **Where the words come from:** The Times (London) **print** interview of 5 May 2024. CinemaBlend and The News quoted it the same day,
  calling it a preview of the interview in that day's Times. It was not filmed, and no video of Rowling saying these words was found.
  Under SOP rule 3 (no print quotes), it cannot be built.
- **The same fact said on camera (the fix):** "A Conversation with JK Rowling and Daniel Radcliffe" (2011, the DH2 Blu-ray extra).
  - Upload: **`7BdVHWz1DPU`**, HarryPotterAdmirer, uploaded 2013-09-22, 53:04 long, 12,513,781 views (`api/v03_originals.json`).
  - Picture: 1280x720, 23.976 fps, ~540 kb/s video. Clean: no logo or banner in the pulled section. Full-size frame:
    `frames/7Bd_rowling_lily_75s_full.png`, crisp by eye for 720p. Audio is a quiet room with no music, −21.7 LUFS over the section.
  - **17:31.9–17:45.6**, Rowling in close-up: "**I told him really early on that Snape had been in love with Lily. That's why he hated
    James. That's why he projected this amount of dislike onto Harry. So he knew that.**"
  - Lead-in at 17:27.4: "Alan really makes me laugh. Right, it's absolutely true."
- **Also there, at 17:45.6–17:59:** "you told me that he'd said, 'I just don't think Snape would do that, given what I know.' And I
  thought, Alan, are you really milking this now?"

## Cut 2: Rickman, "left of field"
- **Where the words come from:** a 2011 HitFix phone interview, quoted in print. No video exists. RTÉ (20 Jul 2011, a Q&A, also no
  video found) has different words: "she gave me one little piece of information, which I always said I would never share with
  anybody". Cannot be built (rule 3).
- **On camera instead:** the grey-jacket, wood-background Warner EPK.
  - Words as heard: "**And then she gave me one very small piece of information, which I always have vowed I would never, ever
    repeat.**" and "It was just a kind of clue that … it was possible for me to think he was other than…".
  - So far it has only been heard **inside other channels' Shorts**:
    - The Cinema Craft `0wMBtQXDl2M`, 0:20–0:27 (1080x1920);
    - Collider Behind the Scenes `KmGxrtclOXo`, 0:09–0:30, broken up by narration.
  - **No clean original found.** `WhudTzP3dRI` (the official Harry Potter channel's "The story of Alan Rickman's casting", 4,650,664
    views, `api/v04_epk.json`) was pulled and transcribed whole (`asr/WhudTzP3dRI_full.wav.lines.txt`). It is Columbus on the
    drawings, the trio giggling, and Rickman telling them to relax their faces; this line is not in it. Two more API searches
    (`api/s09_*.json`, `api/s10_*.json`) found no original either. So the line exists only inside other channels' Shorts, which rule 3 and
    PITCH-CHECKLIST § 2 rule out.
- **The nearest buildable fix for cut 2: Rickman at BUILD Series, 2015** (BeaEBW4Ekrc, the original upload, 1080p, 1:33,
  `api/v06_build.json`, `asr/BeaEBW4Ekrc_full.wav.words.json`). It was found because The Cinema Craft's f3pRVmGE--w cuts BUILD into its
  Short.
  - Words as heard, 0:54.7–1:07.6 (wide stage shot): "**She gave me one small image, and I said to her, and it remains true now, I said,
    okay, I'll never tell anybody that. It doesn't matter that all the books are out and everybody knows, I still don't and won't.**"
  - 1:09.3–1:16.6 (close-up): "**One small image, and I thought, oh, okay, well, that at least means I have to play sort of two things at
    once.**"
  - Also there: "She did not tell me what was going to happen … I certainly did not know what the ending was."
  - Not Gemini's "left of field" words; Gemini's wording has no video.
- **Rejected:** `AHxPuNpLz4g`, the 4funoccasions copy of the DH2 "Official Alan Rickman - Severus Snape Interview" (720p, 2011-07-17).
  It has a magenta "Get FREE Tickets… bit.ly" banner burned into every frame (`frames/AHxPuNpLz4g_s0-119_sheet.jpg`). Its first
  2 minutes do not contain the line either.

## Cut 3: Rowling, "double agent… visceral dislike… way before the movies"
- **Where the words come from:** the same 5 May 2024 Times **print** interview. No video. Cannot be built (rule 3).
- **On camera, the nearest:** 7BdVHWz1DPU 17:36.6–17:42.7, "That's why he hated James. That's why he projected this amount of dislike
  onto Harry." It makes the same point, the dislike of Harry. The words "double agent", "visceral" and "way before it came in the
  movies" are in no video found.

## Cut 4: Radcliffe, "this guy hates me"
- **Source:** Happy Sad Confused, Josh Horowitz live at 92NY (April 2024), with Jonathan Groff and Lindsay Mendez. AW's copy:
  `projects/harry-potter-prank/` (1920x1080, 59.94 fps, 55:48). On YouTube this is https://www.youtube.com/watch?v=OYJ7W0mJZUA (Josh
  Horowitz, 2024-04-11, 55:48, `api/v05_hsc.json`). The words are at **36:24–36:32**: word times on the local 30:00–40:00 audio put
  "intimidated by him for the first three movies" at 36:24.5 and "hates me" at 36:28.1 (`asr/hsc_wav_380-480.wav.words.json`). HSC's own Short of the moment: `-1pCzmPHp5A`, 1,174,410 views.
- **Words as heard:** "I will say, Alan was somebody, I was so intimidated by Alan Rickman because how could you not be by that
  voice? … I was so intimidated by him for the first three movies. I was just terrified of him. I was like, this guy hates me."
- **Verdict: CLOSE.** Gemini joins the two halves and drops "I will say, Alan was somebody" and "just".
- **Repeat risk: it is AW's own hook.** "Radcliffe Thought Snape HATED Him 💔😅" (`h7ze3Ckj830`, posted 2026-11-12) opened on this
  exact line. Its counts:
  - 37,101 on 27 Nov (`X:\Claude Projects\Abundance Wisdom\RESULTS.md`);
  - 37,248 on 2 Dec (`research/aw-mj-viral-2026-12-02/api/uploads.json`);
  - 37,353 on 9 Dec (`api/v01_leads.json`).
  
  It also ended on the follow-on lines (Equus, "so lucky").
- **A 2011 telling of the same story also exists:** 7BdVHWz1DPU at about 16:35–17:17. Dan says "since the fifth film has changed
  totally … on the fifth film, I found him very, very intimidating … And then I went and did Equus … he cut short his holiday, I think
  in Canada, to come back early and see the show". It is the same story as the 12 Nov Short, so it is left out of our sequence too.

## Cut 5: Radcliffe, Return to Hogwarts
- **Source:** "Harry Potter 20th Anniversary: Return to Hogwarts" (HBO, 1 Jan 2022), Radcliffe and Gary Oldman.
  - Upload: **`MU_w8a7Oj_o`**, Cinemabang, 2022-01-05, 1920x1080, 30 fps, ~1 Mb/s video, 60.6 s, 218,755 views. A clean clip ending on
    the RtH logo.
  - Full-size frame: `frames/MU_dan_50s_full.png`, crisp. Dan is in close-up from about 0:49.3; 0:48.0–0:49.3 is a film cutaway
    (`frames/MU_never_told_chris_48-54.jpg`).
- **Words as heard:**
  - 0:30.8 Dan: "Just Rickman. Rickman, that was it."
  - Oldman: "Rickman?"
  - 0:32.95–0:33.89 Dan: "He had the inside line."
  - 0:35.5–0:46.0 Dan: "[unclear] very, very early said to Jo, he was like, I think I need to know what happens …"
  - 0:46.4 Oldman: "Rickman would have been in, wouldn't he?"
  - **0:48.96–0:54.34** Dan: "**And never told Chris, never told anyone. Chris would literally say to him, why are you doing that like
    that? He said, I'll tell you later.**"
- **Who says "He had the inside line":** the picture is a wide two-shot (`frames/MU_inside_full_329.jpg`). The evidence:
  - the line answers Oldman's "Rickman?";
  - Oldman's mouth is still during it and starts moving only after it (`frames/MU_who_says_inside_line.jpg`);
  - b69Bxu02vLo's burned-in caption reads "He had the inside line. How did he work that one?".
  
  The line is **Radcliffe's, by that evidence**. ASR word order alone does not attribute speakers. Our sequence starts at "never told
  Chris", which is Dan in close-up, so nothing hangs on it.
- **What is NOT in any source found:**
  - "He kept that secret for ten years" (no telling found; Rickman's own words are "always have vowed I would never, ever repeat");
  - "one of my biggest supporters" (no telling found);
  - "Chris Columbus" by full name (Dan says "Chris").
- **"The second he saw I really wanted to work"** paraphrases HSC 2024, just after the cut-4 passage: "somewhere along the line, I
  think he saw that I really wanted to do this and I really wanted to work at it". That is a third source, folded into a line credited
  to Return to Hogwarts.
- **Verdict: PARAPHRASED-STITCHED.** It joins RtH 2022 and HSC 2024, adds two invented phrases, and credits all of it to one source.

---

## Other voices found (for the sequence)
- **Chris Columbus, GQ "Iconic Characters"** (2025): full episode `xtWjPRzwClU` (GQ, 2025-08-27, 31:15, 551,837 views); the HP chapter
  is 0:25–4:27. The GQ Short `Sf0wKofu7II` (2025-08-31, 1080x1920, GQ's captions burned in) has, word for word:
  > "Alan had had the opportunity to sit, maybe have dinner with J.K. Rowling, so he knew exactly where his character was going from
  > day one. He was not allowed to tell any of us what he knew, so it was frustrating for me as a director because there were some
  > choices that he would be making as an actor, and I didn't understand why he was going there … I would say, Alan, why did you do
  > that on that last take? And he goes, I can't tell you."

  In/out on the clean full episode: VERDICT.md.
- **Chris Columbus, Half-Blood Prince-era featurette** (`r7YrHgaffPU`, ExTrAReel, 2017-12-15 upload, 1280x720, 60 fps), at 1:00–1:17:
  > "he had a separate conversation during the first movie with Jo Rowling. So Alan knew something that none of us knew. He may have
  > known the secret that exists in book seven. I don't know. He never told us. He said he knew something. And his performance was
  > based on that conversation."
- **Gary Oldman, HSC (Dec 2023)**, inside `0wMBtQXDl2M` 0:00–0:09: "He did. He had a very special relationship going on with that."
- **Rowling and Radcliffe, 2011** (7BdVHWz1DPU 17:22.3–17:27.3), Dan: "But how much did he know originally? Because there has always
  been this thing of Alan knew something." Shown on the wide two-shot.

## Rowling audience risk (real comments only)
- Read with the YouTube Data API commentThreads endpoint (`api/ct_*.json`), never with yt-dlp.
- **LpLOgK1TgEs** (Half-Blood University, this 2011 clip as a Short, 204,570 views). By likes, the top comments are about the reveal:
  - "Snaps loving Lily was an amazing reveal" (720);
  - "The secret love that Snape had for Lilly AND for Harry…" (598).
- Politics follows, on both sides:
  - "I agree with JK about everything… the trans movement is hurting" (178);
  - "Hate JK, but I love the absolutely brilliant cast…" (123);
  - "Alan Rickman would have 100% backed JK." (99);
  - "I hate Hollywood gang for attacking this brilliant women" (71);
  - "Back in the hood old days when Radcliffe had a brain abd showed respect for JKR." (23);
  - "Crazy how much they get along until politics come into play" (15).
- **7BdVHWz1DPU:** "Then that ungrateful boy turned on her!" (6). The grief comments lead by far: "Hearing them talk about Alan Rickman
  broke my heart" (2,285).
- **Read:** Rowling on screen next to Radcliffe draws a political comment war under the Short. It is real, but it sits below the
  reveal and grief comments. The Instagram comments read did not show it (IG.md).
