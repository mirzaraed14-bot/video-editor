# VERDICT: "Michael Jackson's Rooftop Nights" (working name), #1 of the Prince/Bigi lane, Phase 2, built WITHOUT the child-era video

**NOT max effort yet** (open items below). **Read first: Affan's own 28 Nov "not that good" note on Prince's lines.**
- **The note, in full** (`research/aw-mj-2026-11-27/FINAL-SEQUENCES.md` line 83): "Speech (v3, 28 Nov, after 'not that good' on the Prince ABC / Sunrise lines) … dropping … Prince's beat (8) … The kids' block is now **Paris at 14 in her own words**, because she is the only one who gushes."
- That reads as a note on **Prince's delivery in general** (ABC and Sunrise), not on one sentence.
- The dropped beat was Sunrise 154.93-166.03 (`SEQUENCES.md` line 111): "his life as a child … what he wants for me as I grow up. Those are the moments that I miss and that I cherish." It ran WITHOUT the roof story.
- **So the first question for Affan is "a Prince-only Short at all?", not "which ending?".**
  - Against the note: the cell's one Prince HIT, "Michael Jackson's Son Saw His Dad AGAIN 🥹" (572,938, 10 Nov), is Prince's voice on Michael after one ABC host question, cut from ABC and this same KIIS sitting (§ Coding).
- **If yes, he gets a choice of ending:**
  - **A1 (recommended)** ends on "Those are the moments that I miss and that I cherish", now set up by the roof story told right before it.
  - **D2 (alternative)** never uses that line. It ends on Prince's KIIS line, "he bled, he cried just like the rest of us". But 8.2 s of Sunrise Prince remain, so it does not escape a note on his delivery.
- **Ask him before any build.**

**Still open:**
1. **Nothing heard by ear.** Every line and every cut is machine-read: ASR word times plus a 20 ms level map (broadband and 3-8 kHz) at each cut. I work in silence, so the build or Affan hears them.
2. **The Sunrise music bed (Source quality: OPEN, and it can kill).**
   - Demucs was not run: the htdemucs weights are not on disk, and the ~80 MB download needs Affan's OK (`lanes/premiere/lab-notes.md` line 1263).
   - PITCH-CHECKLIST § 2 names "music under the voice" as a fail of his first-party HQ rule.
3. **The anchor test.**
   - It used plain Lanczos, not the build's Topaz recipe.
   - It left out clip S3's opening wide shot (146.42-147.60).
4. **Instagram:** the view count of the Sunrise reel `DXu0umJEWlP` (on its reels tab) was not read.
5. **The 1:01:47 fan compilation was not read** (§ Proof). It may hold other tellings of the roof nights.
6. **Not a gap any more, listed for the record:** the first cold read saw the draft before the advisor's final changes (A1 back on top, the Step Outside = "Son Saw His Dad AGAIN" match, the length note). A delta read then covered those sections and its 3 minor defects are fixed (§ Cold read log).

**What WAS done (Phase 2, 9 Dec, about 18:00-19:15 PKT):**
- **Source B found on disk:** KIIS FM `6mbkmGadUsk`. Prince is an adult, it is HD, and it is a different sitting.
  - It is claimed in `../PARIS-CLAIMS.md`; the hub assigned it to this lane.
  - The child-era video `jrYypD1r8o8` is not used and was not pulled.
- **Both spans transcribed:** CPU faster-whisper medium.en under `.asr-lock`, with word times. Files: `prince-bigi/asr/`.
- **Frames:**
  - KIIS 919-941 s at 2 fps;
  - Sunrise 139-167 s at 1 and 4 fps;
  - all 15 Sunrise frames from 154.20 to 154.76 s (25 fps);
  - a pixel-difference measure of where the dissolve to the children's photo starts (`proof/dissolve_diff.txt`);
  - delivery crops at 1080x1920, compared 1:1 with the Prince ABC anchor.
- **Audio:**
  - a level map at every cut, re-measured after the cold read;
  - loudness (EBU R128) on the exact A1 clip windows, from the source files;
  - the music-bed level on both spans.
- **Instagram:** 10 paced page loads (8 searches, 2 posts), every one logged in `research/deep-research-2026-11-14/IG-SEARCH-LOG.md`.
- **YouTube API:**
  - 3 searches (`s_pb3`, `s_pb4`, `s_pb5`);
  - 1 videos call (8 ids, `v_pb4.json`);
  - 3 comment reads (`ctq_6mbkmGadUsk_human`, `ctq_SRhnYR71Pf8_human`, `ct_FfAjup9chVg`).
- **YouTube in the browser** (Claude in Chrome, read-only, each after a `pace.sh youtube` slot; the second ran with the page video muted and paused, and the first row does not record it): 2 searches, one per beat, logged in `IG-SEARCH-LOG.md`. With the API searches, the roof beat has 3 phrasings and the KIIS beat 3.
- **Variants:** 9 compared, across 3 orders, 3 endings, and hook and length variants. A recommendation and an alternative are named.
- **Advisor:** called before the Phase 2 shapes were committed, and on the final. Its changes are in § Advisor log.
- **Cold read:** a fresh reader judged the files only and found 8 defects; all are fixed (§ Cold read log).

**p, locked at the cell: 50 %, for both A1 and D2.**
- The cell is "MJ FIRST telling + one of his children on camera", n = 7. **Prince is 1/2 in it.**
- If the hub reads this as a follow-up of BEST Dad: **20 %** (follow-ups with a child on camera went 1/5).
- The "human / misunderstood" pull of the KIIS lines is the follow-up / injustice risk (MJ follow-up cell 15 %; the injustice row 0/13). **D2 is more exposed to it than A1:** D2 both opens and ends on that theme.
- See § Coding. Unmeasured notes are listed apart and never stacked on the p.

Written 9 Dec 2026, about 18:50 PKT; revised after the cold read and the final advisor call, about 19:15 PKT. Every number below is copied from a named file in `teardown/prince-bigi/` unless another path is given.

## Flags: Affan's own notes on this material
1. **28 Nov "not that good"** (above). It reads as a note on Prince's delivery in general. A1 keeps the line; D2 avoids that line but still uses 8.2 s of Sunrise Prince. His call.
2. **15 Nov, the "rooftop ending" was dropped.**
   - Source: `projects/mj-son-red-armband/PITCH.md` line 129. V-C added Sunrise ~2:24-2:46 to the armband pitch and was dropped as "A second topic (his 'just 2 topics' rule); long".
   - Here the roof nights are the one topic, not an ending bolted onto another.

## ▶ STATUS
- **First, Affan's 28 Nov question** (top of this file): a Prince-only Short at all?
- **Recommended: A1, 21.00 s.**
  - **Open (KIIS):** "A lot of people see him as a, almost a non-human type of figure. They idolize him so much." Then "At the end of (the) day, he was a human being, and he bled, he cried just like the rest of us."
  - **Story (Sunrise):** "I remember we'd go up at night … he'd wake me up at night, we'd go onto the roof and we'd look at the stars and we'd enjoy a Snickers bar."
  - **Payoff (Sunrise):** "Those are the moments that I miss and that I cherish."
  - **Why it leads:**
    - It is the stronger emotional ending: family love plus loss, the shape of the cell's hits.
    - Its payoff has never aired on AW.
    - It is less exposed to the media-injustice reading.
- **Alternative: D2, 18.12 s, offered because the hub asked for an ending that is not the 28 Nov line.**
  - KIIS hook → the roof story → it ends on "…he bled, he cried just like the rest of us." The last line answers the first.
  - **Against it, from this file's own evidence:**
    - its payoff has aired (117,733 as a Short);
    - that line draws media-injustice and paternity comments;
    - it opens and ends on the 0/13 theme.
- **Rule 1 is met without the child-era video:** two adult HD sittings of Prince, uploaded two days apart (30 Apr and 2 May 2026). The interview dates are not in the files. Both are on disk.
- **Weakest rows, named first:**
  - **Proof:** no telling of the roof memory found anywhere, at any size. The KIIS line's best Short has 117,733 views. By Affan's first filter (Instagram proof), **this is a weak contender.**
  - **Rule 2:** one person in two clips. On KIIS he was answering about the film; the cut removes that context.
  - **Source quality:** the Sunrise music bed (OPEN).
  - **G2:** talking heads only.

## The pitch (SOP rule 7)
**Title.** Five words at most, 21-40 characters; the emoji is not counted.

| # | Title | Characters | Words | Fits | Note |
|---|---|---|---|---|---|
| T1 (for A1, recommended) | Michael Jackson's Son MISSES This 🥹 | 33 | 5 | A1 | Role + verb + a gap; mirrors A1's payoff |
| T2 (for D2) | Michael Jackson's Rooftop Nights 🥹 | 32 | 4 | D2, A1 | Names the new act, the first-telling part |
| T4 | Michael Jackson Was Just HUMAN 🥹 | 30 | 5 | D2 | Mirrors D2's payoff, but puts the "misunderstood" theme in the title too |
| T3 | Michael Jackson Woke His Son 🥹 | 28 | 5 | both | "Woke" can be misread as the political word |

**Single premise (one line):**
- **A1:** The world saw Michael Jackson as almost not human, but to his son Prince he was the dad who woke him at night to sit on the roof, look at the stars and share a Snickers bar: the moments Prince says he misses most.
- **D2:** the same, ending on "a human being who bled and cried like the rest of us".

**Sources (both official HD channels, both on disk):**

| # | Link | Channel | Uploaded | Length | Views (9 Dec, `v_pb4.json`) | On disk |
|---|---|---|---|---|---|---|
| K | https://www.youtube.com/watch?v=6mbkmGadUsk | 102.7KIISFM (JoJo Wright) | 2 May 2026 | 27:50 | 732,680 | `E:\Bullshit Folder\Henry\Prince Jackson Opens Up_ Michael Jackson’s Legacy, the Michael Movie _ Moments Fans Never Knew.mp4` (curly apostrophe), 1920x1080 H.264 23.976 fps, 1.63 Mb/s video, AAC 128k |
| S | https://www.youtube.com/watch?v=uNF0GMRPO1w | Sunrise (Channel 7) | 30 Apr 2026 | 4:59 | 161,661 | `projects/mj-son-red-armband/sources/uNF0GMRPO1w/uNF0GMRPO1w.mp4`, 1920x1080 H.264 25 fps, 1.67 Mb/s video, AAC 128k |

Both are listed "hd" with no region restriction (`v_pb4.json`).

**The four clips** (both variants use the same clips; only the order differs):

| Clip | Src | In (s) | Out (s) | Dur | Spoken (machine-read) | Picture |
|---|---|---|---|---|---|---|
| K1 | K | 921.10 | 926.82 | 5.72 | "A lot of people see him as a, almost a non-human type of figure. They idolize him so much." | Prince single, KIIS studio (headphones, mic). Crop 608x1080 → 1080x1920. The KIIS / dtla corner logos stay out of the window |
| K2 | K | 934.52 | 938.70 | 4.18 | "At the end of (the) day, he was a human being, and he bled, he cried just like the rest of us." The ASR has "end of day" with no "the"; check by ear | Prince single, same camera as K1. The cut to the host at 938.77 stays outside |
| S3 | S | 146.42 | 154.64. The picture stops on the 154.40 frame, held for 6 frames (154.44-154.64) | 8.22 | "I remember we'd go up at night, that's when he would do a lot of his creative thinking, and he'd wake me up at night, we'd go onto the roof and we'd look at the stars and we'd enjoy a Snickers bar." | 146.42-147.60: the wide shot, cropped so Prince is alone, in profile (soft; 470x835 source area, 2.3x). 147.60-154.40: Prince single. His hand covers his mouth for a moment around 150 s (`d_sun150.png`) |
| S4 | S | 163.34 | 166.22 | 2.88 | "Those are the moments that I miss and that I cherish." (A1 only) | Prince single, same camera as S3's single. The wide shot returns at 166.44, outside |

**D2 (alternative): K1 → S3 → K2.**
- **Total 18.12 s.** KIIS 9.90 s (54.6 %), Sunrise 8.22 s (45.4 %).
- **Timeline:** K1 0-5.72, S3 5.72-13.94, K2 13.94-18.12. The word "roof" lands at about 10.2 s.
- The first frame is inside "A lot of people…"; the last word is "us" (SOP rule 6).
- No same-camera jump, so no head_lock is needed: K1 and K2 are 8 s apart, with Sunrise between them.
- **The Sunrise bed comes in at 5.72 s and goes out at 13.94 s** (two bed jumps; see § Source quality).

**A1 (recommended): K1 → K2 → S3 → S4.**
- **Total 21.00 s.** KIIS 9.90 s (47.1 %), Sunrise 11.10 s (52.9 %).
- **Timeline:** K1 0-5.72, K2 5.72-9.90, S3 9.90-18.12, S4 18.12-21.00. The word "roof" lands at about 14.4 s.
- The first frame is inside "A lot of people…"; the last word is "cherish".
- **head_lock across both same-camera jumps:** 926.82 → 934.52 and 154.40 → 163.34 (`proof/jumpcut_pairs.jpg`: similar head size and place).
- The bed comes in at 9.90 s and stays to the end.

**Why each cut sits where it does** (20 ms windows from `asr/*.16k.wav`, broadband / 3-8 kHz dB, re-measured after the cold read):

| Point | Level | Reason |
|---|---|---|
| 921.10 (K1 in) | dip −25 / −26 | Between "you know what I mean" and "a lot". No silence here, so check by ear that "a" is whole |
| 926.82 (K1 out) | 3-8 kHz −44 | The end of the /ch/ burst of "much". The voiced "and" (926.82-926.96) is cut |
| 934.52 (K2 in) | silence −43 / −47 at 934.50-934.52 | Before "at the end". The aligner puts "at" at 934.46; the level says it starts ~934.56. Check by ear that "at" is whole |
| 938.70 (K2 out) | −76 (−52 at 938.66, −84 at 938.72) | The /s/ of "us" has gone. The host cut at 938.77 is after it |
| 146.42 (S3 in) | dip −20 / −21 | Between "reason" and "I"; a cut inside continuous speech, so check by ear. 146.28 would sit on the /z/ INSIDE "reason" (3-8 kHz −40 at 146.26-146.32) |
| 154.64 (S3 out, sound) | −35 (−25 at 154.60, −34 at 154.62; the bed settles near −38 to −41) | The end of "bar". The picture stops at the 154.40 frame (§ Minors) |
| 163.34 (S4 in) | −39 | In the quiet after the drawn "and", before the /ð/ of "those" (3-8 kHz rises at 163.36-163.40). "And" is dropped |
| 166.22 (S4 out) | 3-8 kHz −57 (−38 at 166.16, −49 at 166.20) | The /sh/ of "cherish" has gone. The host's next phrase ("I would see you on the news") starts ~166.38 (broadband −21) |

**Other notes:**
- **Captions:** the AW house kit (`projects/mj-son-step-outside/`), from frame 1, just under the lips. No word needs censoring.
- **Label (low band):** "PRINCE · HIS SON". Once is enough: both clips are the same man, in the same year.
- **Description (SOP rule 4), draft:** "Prince Jackson remembers the nights his dad woke him up to sit on the roof, look at the stars and share a Snickers bar. From his 2026 interviews with KIIS FM and Sunrise." Hashtags: #michaeljackson #princejackson #mj #fatherandson

## Variants compared (9)
"K close" below means both KIIS clips: K1 + K2, 9.90 s.

| Variant | Order | Length | Last line | Verdict |
|---|---|---|---|---|
| **A1** | K1 → K2 → S3 → S4 | 21.00 s | "…the moments that I miss and that I cherish." | **Recommended** (the 28 Nov line, now set up by the roof story) |
| **D2** | K1 → S3 → K2 | 18.12 s | "…he cried just like the rest of us." | **Alternative** (no 28 Nov line; the hub's request) |
| D1 | K1 → K2 → S3, ending on the roof itself | 18.12 s | "…we'd enjoy a Snickers bar." | It ends on a smile, not a payoff, and all 9.9 s of general talk sit up front. No |
| A2 | A1, with S3 in at 142.40: "We used to spend a lot of time on the roof, for some reason. I remember…" | 25.02 s | as A1 | Names the roof up front, but adds 4 s. The 0.7 s pause after "time" (143.74-144.42) holds an unknown voiced sound at ~143.94-144.20: check by ear. Sunrise share 60.4 %. The same longer in-point also works for D2 (22.14 s) |
| A3 / D3 | A1 or D2 without the hesitation "a" (922.44-922.92): "see him as almost a non-human type of figure" | 20.52 / 17.64 s | as A1 / D2 | Optional polish. The points come from the aligner only, so judge by ear; head_lock inside K1 |
| B1 | S image (149.44) → S4 → K close | 17.98 s | "…just like the rest of us." | Runner-up order: a vivid first 3 s, but two endings (the peak at 8.08 s, then 9.9 s of general talk). In at 149.44 is a dip (−25) inside "and he'd" |
| B2 | S3 → K close (the hub's literal "Sunrise cold open → KIIS close") | 18.12 s | "…just like the rest of us." | D2 with the hook moved to the middle, so the open is a slow setup ("I remember we'd go up at night"). No |
| C | S image (149.44) → K close → S4 (a sandwich) | 17.98 s | as A1 | "Those" is 9.9 s away from the roof lines and loses its meaning (the 23 Nov cold read warned about exactly this). No |
| Long | A1, but Sunrise runs straight through 146.42-166.22, keeping "…and it was just moments [with] him … he'd tell me stuff about his life as a child or growing up or what he wants for me as I grow up" | 29.70 s | as A1 | **Not recommended.** That span's picture is the children's photo (from 154.44 to ~161.0), so it needs a Michael-alone HD cutaway. On disk there is only BEST Dad's home-video insert, and Michael is visibly talking in it (`projects/mj-the-dad-he-never-had/RUN.md` line 68). No other was searched for. It also pulls toward the childhood lane that lost on AW (69-81K) and reads more like BEST Dad |

**D2 against A1:**
- **For D2:**
  - It removes the one line Affan has already called "not that good".
  - It is the tightest premise: belief (non-human) → proof (the roof nights) → the belief corrected in his own words. Every beat pays off the first line (SOP rule 2).
  - It still ends on a spoken payoff. It is the F1 shape in part ("the wrong belief, corrected by the wound", `research/instagram-beat-mining/FRAMEWORKS.md` line 31): belief named aloud → a memory as proof → his own voice. A told memory is not physical proof, and there is no wound line.
- **Against D2:**
  - Its payoff has already aired: the King Of Pop Edits Short, 117,733, and BigBoyTV's same words in another sitting, 180,604.
  - It opens AND ends on the "misunderstood / human" theme, the injustice-reading risk (§ Coding).
  - The grief ("I miss") is lost.
  - The Sunrise bed jumps in and out (two joins).
- **For A1:**
  - It is the cell's hit shape (family love plus loss).
  - Its payoff never aired on AW.
  - "Those are the moments" comes right after the roof lines, so it keeps its meaning.
- **Against A1:**
  - The 28 Nov note.
  - The first 9.9 s are general talk, with the word "roof" at ~14.4 s.

## SOP rules (kills first; scored for both, the two named where they differ)
| Rule | Result | Evidence |
|---|---|---|
| 1 At least 2 source videos (kill) | **PASS** | KIIS and Sunrise, two sittings uploaded two days apart. D2: KIIS 54.6 %. A1: Sunrise 52.9 %. Neither source reaches 80 % |
| 1 note: 2+ voices | **FAIL (note)** | One voice, Prince's. The hub reads the 2-voice part as a note, not a kill |
| 2 One premise | **WEAK** | The premise fits in one line, and in D2 every beat pays off the first line. But it is two clips of one person, and on KIIS he was answering about the film ("I think it's important for audiences of all ages … to know that" is cut) |
| 3 HD on camera (kill) | **PASS by frame, except S3's opening (untested)** | Both 1920x1080, with adult Prince on camera for every line. KIIS 919-938.77 is all Prince single (`kiis_919_941_2fps.jpg`). Sunrise 146.42-147.60 is the wide shot cropped to Prince alone (`d_sun144_wide.png`); 147.60-154.40 and 163.34-166.22 are Prince single (`sunrise_139_167_1fps.jpg`, `sunrise_163_167_4fps.jpg`). No stills, no audio-only lines. The wide shot is the softest and was not in the anchor test (§ Source quality) |
| 5 Niche 5/2 (kill) | **PASS, 6 of 7** | `aw_uploads_2026-12-09.json`, newest first: Draco (HP, 8 Dec), Neverland (MJ, 8 Dec), IShowSpeed & MJ (pillar, 7 Dec), Speed Left His Mom's House (Speed, 5 Dec), The Tour MJ Never Played (MJ, 4 Dec), Nick Eh 30 GTA VI (not a pillar, 4 Dec), plus this one (MJ) |
| 6 Cold open, spoken end | **PASS** | D2: the first frame is inside "A lot of people…" and the last word is "us". A1: the last word is "cherish". No face-cam outro, no text gimmick |
| 7 Pitch format | **PASS** | § The pitch: titles, premise, both links, the clip table with in/out times, both orders. No placeholder |

## Gate statement (PITCH-CHECKLIST § 0)
| Gate | Result | Evidence |
|---|---|---|
| G1 Quotable image | **PASS** | "he'd wake me up at night, we'd go onto the roof and we'd look at the stars and we'd enjoy a Snickers bar" (Sunrise 149.50-154.52, ASR) |
| G2 What's on screen | **FAIL** | Talking heads only. No footage of the roof nights was found; none was searched for beyond the tellings. (The 50 % cell is defined by a child speaking on camera; whether its members also had footage of the event was not checked) |
| G3 Tone | **PASS** | Sunrise: quiet and warm; he smiles, hand to his mouth at ~150 s. KIIS: an earnest studio radio sit-down. No laugh track. The Sunrise TV bed is a source-quality issue, not tone |
| G4 Freshness | **PASS (the join is new)** | See the rows below |
| G5 Facts | **OPEN** | Both are Prince's own first-hand words, and neither variant names a place or year. But PITCH-CHECKLIST § 0 asks for facts "by ear", and nothing is heard yet. ChatGPT's 2010 Oprah claim is UNCHECKED and NOT used |
| Judgment | **WEAK** | The judgment ("he wasn't really human, just an icon") is said by Prince himself. Real comments on the "He Bled & Cried" Short show the media-injustice reading instead: the top comment says the world should know "how wonderful this human being is" and that it "was so wrong for the people and media to hurt him" (323 likes). The second is a paternity defence (283 likes) (`ct_FfAjup9chVg.json`) |
| Shape | **PARTIAL F1** | D2's arc in one line: people think he wasn't human → he woke his son to watch the stars with a Snickers bar → "he was a human being … just like the rest of us". One topic. It ends on a lesson; A1 ends on a feeling |
| Source quality | **OPEN** | Anchor PASS on 4 tiles, with S3's wide opening untested. The Sunrise music bed has not been cleaned or heard. Minors: PASS (§ Source quality, § Minors) |
| Proof | **WEAK** | § Proof: nothing for the roof beat; the best number for the KIIS beat is 117,733 views (a Short) |
| His rules | **PASS, with flags** | § His rules. The 28 Nov flag comes first |
| **Why it's interesting enough** | — | **The most famous man on earth, sneaking up to a roof at night with his little boy to eat a Snickers bar and look at the stars, and the son, now grown, saying that's who his dad really was.** |

**G4 evidence:**
- **The roof memory: 0 Shorts and 0 posts found.**
  - YouTube: `s_pb1` ("roof"), `s_pb3` ("woke his son at night stars roof"), and a browser search, "prince jackson snickers roof" (23 results, logged).
  - Instagram (all logged): "prince jackson roof" (no results), "michael jackson snickers" (24 tiles, all sneaker posts), "prince jackson stars dad" (no results), "prince jackson sunrise" (top: the Sunrise hug reel), "prince jackson emotional" (15 tiles, no roof post); plus the 23 Nov pass (`research/aw-mj-2026-11-23/IG.md` line 8).
  - 18 roof / stars / Snickers comment probes on 6 videos found 0 (`ctq_*`).
- **The KIIS line has aired** (§ Proof).
- **On AW, the roof memory was banked 4 times and never aired** (`SHORTLIST-prince-bigi.md` #1).

## Coding: first telling, or a follow-up?
**BEST Dad, by its files:**
- The job is `projects/mj-the-dad-he-never-had`, approved 15 Nov. Its title in `RUN.md` line 47 is "Michael Became The Dad He NEVER Had 🥹".
- On AW it is "Michael Jackson Became The BEST Dad 🥹", `b0y6iNlO9tg`: 647,041 views, 16 Nov (`aw_uploads_2026-12-09.json`). It is matched by title and date; no video id in the job's files confirms it.
- Its arc (`captions/captions.txt`): Michael's fear of Joseph ("Joe, you're gonna kill him") → "Do you like being a father?" "I love it" → Prince (Sunrise 77.58-82.80): "What was he like as a dad?" "Awesome" → Paris: "really funny guy … my best friend … I love my daddy so much".

**What is shared:**
- **With BEST Dad:**
  - the same sitting (Sunrise);
  - the same son;
  - the same broad theme, "Michael was a good father".
  - A BEST Dad viewer saw Prince in that chair for about 5 s.
- **The KIIS sitting is not new to AW either:**
  - The Step Outside job used KIIS 122.93-130.37: "I never got to see my dad perform live…" (`projects/mj-son-step-outside/BRIEF.md` lines 11 and 25). Its other voices were one ABC host question and Prince on ABC.
  - **That job is the cell's Prince HIT, "Michael Jackson's Son Saw His Dad AGAIN 🥹"** (`06cXi5cJXMQ`, 572,938, 10 Nov). The match:
    - the job was approved 9 Nov and its export is dated 9 Nov 17:06 (`outputs/`);
    - its script includes Prince's "…I had not seen my father in a long time" and ends on the step outside ("…take a little step outside and get some air");
    - `HUB.md` line 1558 calls the published Short the MJ son "Step Outside" Short.
    - No video id in the job's files confirms it.
  - AW's own Instagram post `Dc_fVN4Mnct`, "Prince Jackson SURPRISING Cousin Jaafar" (7 Sep 2026, 39 likes per `../mj-kids/work/IG-LOG.md` row 2), showed Prince in a radio studio (headphones, mic) in this lane's Instagram grid (a half-scale browser view). The search log labels it "KIIS studio" from that tile only; the sitting was not verified, and what the cell's Prince MISS (`iT4Jcaml6eg`, 284,273, 7 Sep) used was not checked.
  - Neither KIIS line in A1 or D2 is in the Step Outside script.

**What is different:**
- **The act.** BEST Dad has no act at all, only verdicts ("Awesome", "best friend"). This Short is ONE act: the roof nights.
- **The arc.** BEST Dad is a contrast (abused child → loving father). This is a belief corrected by a memory.
- **The words.** Not one line of D2 or A1 appears in BEST Dad, and no line from the Step Outside brief is used.

**My reading: a first telling, so p = 50 % (the cell, n = 7, Prince 1/2).** The act and every spoken line are new to AW; only the two chairs are shared.

**How 20 % follows if the hub reads it the other way:**
- If the hub weighs the shared sittings and the "good father" theme over the new act, this is a follow-up with a child on camera. That cell's record is **1/5, so 20 %.**
- CALIBRATION also notes that "family grief or love" earns no bonus (all such Shorts since August were follow-ups, 3/9).

**The second pull, from the KIIS lines:**
- "People saw him as non-human; he was human" is AW's "misunderstanding" territory: "Michael Jackson's Biggest Misunderstanding 😭💔", `CtVdFw5ky_o`, 10,376,646 (about the skin).
- The comment reads show viewers take this line as media injustice. The injustice / conflict row is **0/13**, and the MJ follow-up cell is **15 %**.
- D2 opens and ends on it. A1 opens on it, then ends on the family line.

**Unmeasured notes (listed apart, never added to the p):**
- PEERS.md "MJ + ONE ACT, a scene from his life" ran 7/8 on chrisstory. That cell has no family member, so this Short is not a member: at most a test of it.
- AW has used both sittings before, so the "+3 first-party HD never used by AW" note does not apply.
- Outside proof is thin (§ Proof), so the "+5" note does not apply.
- **Length:** the cell's 7 Shorts run 32-48 s (`aw_uploads_2026-12-09.json`: 32, 37, 33, 37, 48, 37, 35 s). A1 (21.00 s) and D2 (18.12 s) are shorter than every one of them. CALIBRATION line 69 found length flat inside Aug-Nov, but that range had no ~20 s Short, so the cell did not measure this length. A2 (25.02 s, the roof named up front) is the nearest variant.

## Locked prediction
- **p(500K+) = 50 %**, locked at the cell, for A1 and for D2. The other readings are 20 % (follow-up) and 15 % (injustice / follow-up). The hub picks the reading; I read it as a first telling.
- **Biggest failure, named:** viewers swipe in the first 5.7 s. Both variants open on a general statement with no picture-in-words; the roof arrives at ~14.4 s in A1 (~10.2 s in D2).
- **5K pre-mortem (how it dies):**
  - the "not human / human" frame reads as another "misunderstood MJ" Short, and AW's audience has seen it (D2 most);
  - the Sunrise bed jumps at the joins and sounds cheap;
  - comments turn into the paternity fight seen under the "He Bled & Cried" Short;
  - for A1, Affan's 28 Nov note was right.
- **5M pre-mortem (how it explodes):**
  - a never-told, tender, specific image of the most famous man alive being an ordinary dad (Snickers, stars, a roof at night);
  - his grown son on camera;
  - the "he was human" frame that carried AW's 10.4M Short;
  - shared as a father-and-son moment.
- **Cost to build:**
  - Both sources are on disk; no download is needed.
  - The build: 18-21 s on the AW house kit (`projects/mj-son-step-outside/`), two crops, head_lock on A1's 2 jumps (none needed in D2), and captions.
  - The static voice chain needs a per-source gain match. On the exact clip windows, KIIS K1 + K2 is −19.8 LUFS integrated and Sunrise S3 + S4 is −14.6 LUFS (ffmpeg ebur128 on the source files), a 5.2 dB gap.
  - Only the Demucs weights (~80 MB) need his OK.
- **One recommendation:** **ask Affan the 28 Nov question first ("a Prince-only Short at all?"). If yes, put the sequence text of A1 and D2 to him and recommend A1. Build only after his OK, and clean and hear the Sunrise bed with Demucs before anything else.**
  - If he wants nothing of the 28 Nov line, D2 is the offered ending, with its risks named (§ D2 against A1).
  - If he says Prince's delivery itself is "not that good", drop the pick: no other adult second sitting tells the roof nights.

## Source quality
- **Anchor test: PASS on 4 tiles.**
  - `prince-bigi/proof/fullsize/faces_1to1.png` puts the ABC anchor beside Sunrise 150 and 164 and KIIS 925 and 936, all at 1080x1920 delivery scale, at 500x500. Every tile is at or above the anchor.
  - **S3's opening wide shot (146.42-147.60) was NOT in the 1:1 test.** It is a dim profile, upscaled 2.3x from a 470x835 area like every Sunrise crop, and it is the softest shot in either variant by eye (`d_sun144_wide.png`). If it fails, start S3 at 147.62 ("that's when he would…"). That drops "I remember we'd go up at night", 1.20 s (146.42-147.62): D2 would be 16.92 s and A1 19.80 s.
  - Plain Lanczos was used, not the build's Iris recipe; say so to the build.
- **Burned-in graphics:**
  - Sunrise: the orange "PRINCE JACKSON ON SUNRISE" lower third and the 7 logo sit below source y 835. The crop takes y 0-835, the clearance BEST Dad measured at its y 871 (`projects/mj-the-dad-he-never-had/RUN.md` line 113). The "Michael" wall sign is set dressing.
  - KIIS: the corner logos are outside a 608-wide window. The window moves with his head (x 820 at 925 s, x 700 at 936 s).
- **Loudness on the exact clip windows** (source files, ffmpeg ebur128):
  - K1 −19.5, K2 −20.1, S3 −14.4, S4 −15.8 LUFS;
  - KIIS together −19.8, Sunrise together −14.6.
  - The static per-source gain matches the 5.2 dB gap.
- **The music bed under Sunrise:**
  - about 17.6 dB under the speech median over 146.46-154.52, and about 25 dB under it over 163.10-166.04;
  - its floor sits near −36 to −41 dBFS on Sunrise. KIIS pauses sit at −43 to −51, and the track is −84 after "us" (16 kHz analysis files). So the bed appears and disappears at every KIIS ↔ Sunrise join.
  - **Fix:** a Demucs vocal stem on the Sunrise clips, then hear it. Until then this row is OPEN.
- **First-party:** Prince speaks for himself in both. Neither source is a competitor's re-cut; both are the broadcasters' own uploads.
- **Geo:** no region restriction on either (`v_pb4.json`).

## Minors
- **The children's photo is never on screen.**
  - `proof/dissolve_diff.txt` measures the mean difference against the 154.12 frame on a static background patch: 0.05 at 154.40, 1.74 at 154.44, 5.89 at 154.48, 9.71 at 154.52. `proof/sunrise_1542_1547_25fps.jpg` shows the 15 frames, 154.20-154.76.
  - So **154.40 is the last clean frame**, and S3's picture stops there.
  - The photo (three children) is held to ~161.0. S4's in-point, 163.34, is Prince single.
- **KIIS 919-938.77:** adult Prince only.
- **Not used:** the Celebrity Classified child-era video `jrYypD1r8o8`, and Paris's child-era roof line (`research/deep-research-2026-11-14/ig-mj/FATHERHOOD-BITS.md` B4.18).

## Proof (Instagram first, then YouTube)
- **The roof memory:** nothing found, at any size (§ G4 evidence).
  - A 1:01:47 fan compilation, "Michael Jackson, the father, according to his son, Prince Jackson" (Fresh eyes on Michael Jackson, 47K, about 6 months old, seen in the browser search), may hold other tellings. It was not read.
- **The same Sunrise sitting on Instagram, a different beat:** @sunriseon7 `DXu0umJEWlP`, the "I hadn't seen my dad in a long time" line about the hug: 90.3k likes / 527 comments / 2,303 reposts / 5,765 shares, 29 Apr 2026, 27.3 s. This sitting works on Instagram; the roof beat itself was not posted.
- **The KIIS line ("he bled, he cried just like the rest of us"):**
  - King Of Pop Edits `FfAjup9chVg`, "He Bled & Cried Just Like Us": a Short, 117,733 views, 59 s, 6 May 2026. Which sitting it cut from was not checked.
  - BigBoyTV `SRhnYR71Pf8`: the same words in a different sitting (Big Boy). 180,604 views, 8:49, 30 Apr 2026.
  - Instagram @kingpopedits `DXgIexRCAQH`: Prince on ABC, "most misunderstood people". 13.2K likes / 429 comments / 445 reposts / 1.6K shares (`research/aw-mj-2026-11-23/IG.md` line 7).
  - Instagram "prince jackson human being", "prince jackson kiis" and "michael jackson was human": no results.
  - YouTube browser search "prince jackson he was a human being bled cried" (logged): the King Of Pop Edits Short is still the top Short; no other telling found. KIIS's own caption snippet there (15:31) reads "at the end of the day he was a human being and he bled he cried", which supports the "(the)" in K2 (check by ear still).
- **Nearby, NOT this beat:**
  - MJ Classified `JxOz3OnKfu8`, "Prince Jackson Reveals When He Realized His Dad Was Michael Jackson": 203,997.
  - BoltMotivation `BdjHlU2c8lg`, "Nobody Believed Michael Jackson…🥺💔" (the skin): 3,357,896, 15 Nov 2026.
  - A Legend Called MJ `AGLt8lrHJMY`, "The Beautiful Side Of Michael Jackson As A Father": 3,701, 6 Dec 2026. A fresh compilation in the same lane; its 7:05 content was not read.
  - Fan "evolution" Shorts of MJ and Prince, seen in the same browser search: "Father and Son Evolution – From Childhood to Today (2026)" 252K in 22 h, "Evolution (1997–2026)" 70K in 1 d (read off the results page; the first browser search saw one at 246K, 21 h). Photo montages, not this beat: they show the pair is being watched this week.
- **Reading:** a weak contender by the Instagram filter. The pick rests on the cell (a first telling with his son on camera), not on outside proof.

## His rules (PITCH-CHECKLIST § 5 and memory)
- **Censor:** no drug or self-harm words.
- **No music bed is added;** the source bed is § Source quality.
- **Two subtle subscribe prompts;** no end screen.
- **Labels low; captions just under the lips, from frame 1.**
- **Head steady across same-camera cuts:** head_lock on A1's two jumps (D2 has none).
- **Natural speech, whole lines:**
  - every kept phrase is whole ("so much", "the rest of us", "a Snickers bar", "and that I cherish");
  - only linking words and the film context are cut ("and", "and I think it's important for audiences of all ages … to know that").
- **Title:** five words at most (§ The pitch).
- **Repeated line across takes:** none.

## Files
- **This lane:** `teardown/prince-bigi/`
  - `asr/`: both spans, `.medium.txt` and `.medium.words.json`, plus the 16 kHz WAVs;
  - `proof/`: frame sheets, `sunrise_1542_1547_25fps.jpg`, `dissolve_diff.txt`, `jumpcut_pairs.jpg`, and `fullsize/` (the delivery crops, `faces_1to1.png`, `delivery_overview.jpg`);
  - `api/`: `v_pb4.json`, `s_pb3_roof2.json`, `s_pb4_bled.json`, `s_pb5_human.json`, `ct_FfAjup9chVg.json`, `ctq_*_human.json`, `log.txt`.
- **Claims:** `../PARIS-CLAIMS.md` (the KIIS line; the hub assigned it to this lane).
- **The Phase 1 shortlist:** `teardown/SHORTLIST-prince-bigi.md`.

## Advisor log
- **Before Phase 2 was committed** (shapes and sources): order A preferred over order B; the photo span kept out; adult KIIS as source B instead of the child-era video. Applied.
- **On this final (9 Dec ~19:00 PKT), 3 blocking points, all applied:**
  1. **"The cell's Prince MISS used KIIS" rested on a nickname and a half-scale tile.** Checked: Step Outside's script, dates and `HUB.md` line 1558 match the Prince HIT "Son Saw His Dad AGAIN" (`06cXi5cJXMQ`). So the KIIS sitting fed the HIT; the MISS's sources were not checked, and the claim is gone.
  2. **The flip to D2 was not carried by the evidence.** The full 28 Nov line ends "Paris … because she is the only one who gushes", a note on Prince's delivery in general, so D2 does not escape it (8.2 s of Sunrise Prince remain). And this file's own evidence counts against D2 (aired payoff, injustice comments, the 0/13 theme at both ends). **A1 leads again; D2 is the offered alternative.** The first question for Affan is now "a Prince-only Short at all?".
  3. **The cold read never saw the final.** A delta read was run on the changed sections (§ Cold read log).
  - Non-blocking, applied: the length note (§ Coding), this log, the pointer lines, the closed browser tab, and the queued YouTube slot used for the KIIS search.

## Cold read log (a fresh Sonnet reader, files only, 9 Dec ~18:53-18:57 PKT): 8 defects, all fixed
1. **The logs had placeholders while the header said they were done.** The header now says what is pending.
2. **Three level numbers did not reproduce.** Re-measured, and the out-points moved: "bar" 154.60 → 154.64, "us" 938.68 → 938.70, "cherish" 166.16 → 166.22. Every total was recomputed.
3. **Rule 3 said "PASS" while the wide shot was untested.** Now "PASS by frame, except S3's opening (untested)".
4. **The variant count was wrong.** Now 9, listed.
5. **The Instagram count was wrong.** Now 10 loads (8 searches + 2 posts). "prince jackson sunrise" and "emotional" were added to G4, and AW's own KIIS post `Dc_fVN4Mnct` was added to § Coding.
6. **"At the end of the day" is not in the ASR** ("end of day"). It is now quoted as "(the)", with a by-ear note covering "at".
7. **Guesses had been stated as facts:**
   - "two days apart" is now "uploaded two days apart";
   - "no footage exists" is now "none found";
   - G5 is now OPEN (not heard by ear).
8. **Clarity:**
   - "K close" is defined;
   - the "roof at 10 s" line is corrected (14.4 s in A1, 10.2 s in D2);
   - the header names the working title;
   - the dissolve numbers are saved to `proof/dissolve_diff.txt`;
   - the frame sheet is 15 frames, 154.20-154.76;
   - the loudness windows are named;
   - the 147.62 fallback shows its arithmetic.

The hub's request (9 Dec): name the 28 Nov note first, and test an ending that is not that line. Done as D2 (plus D1).

**Delta read (a fresh Sonnet reader, 9 Dec ~19:20 PKT), on the sections changed after the first read: 3 minor defects, all fixed.**
1. Step Outside's script was said to END on "I had not seen my father"; that is beat 3. It ends on the step outside. Fixed.
2. "Page video muted" was claimed for both browser searches; only the second row records it. Fixed.
3. AW's own post `Dc_fVN4Mnct`: the search log labels it "KIIS studio" from a tile; now said so, as unverified.
- It passed: the 28 Nov quote, the Step Outside match (dates, `HUB.md` line 1558, 572,938), the 7 cell lengths (32-48 s) and CALIBRATION line 69, A1 recommended on every line, the browser-search numbers, the log counts (10 IG loads + 2 YouTube rows), and no placeholders.
