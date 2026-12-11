# VERDICT: "What Radcliffe Told New Harry", the new HBO Harry Potter cast (aw-hp-newcast, 9 Dec 2026)

**NOT max effort yet. Items left:**
1. **Source C is not heard.** C is Radcliffe's crew line in ScreenRant `Zm-uhRPFYF0`, the upgrade ending. The verdict stands without it.
2. ~~API checks~~ **DONE 10 Dec 14:51-15:00 PKT** (label `aw-hp-newcast`, 5 of 20 searches, files in `api/`): no collision. See G4 and Risks.
3. **The 2 s finish-recipe anchor test** (PITCH-CHECKLIST § 2). Not run: research only, no build tools.

**What was done:**
- Both sources were pulled through pace.sh, probed, framed and transcribed: AP `jo9Pcia-YuQ` and ET `F10Zl6Gp3gc`.
- One competitor re-cut was pulled and ruled out: Yahoo `uPG3VFH0JD0`.
- Searches:
  - the YouTube browser loads in `yt/LOADS.log` (3 dated rows: 21:37, 21:57, 22:49);
  - the Instagram loads in `ig/LOADS.log` (23 rows, a few of them notes);
  - WebSearch phrasings for the join, the letter and a clean copy of A (`web/C1-SOURCES.md`).
- Fable advisor at 22:33, before committing, and again on the final draft (log at the end).
- Sonnet cold read at 22:41 on the 4-cut draft: 9 defects, all fixed or answered (log at the end). A delta cold read of the
  post-advisor changes ran after (log at the end).

## Two choices for Affan, up front (decided before the build, not in the delivery note)
**1. Order, because of the dates.**
- **What is dated:**
  - the letter, by Nov 2025 (Radcliffe on GMA, Nov 2025: "I wrote to Dominic");
  - the "no advice" line, Nov 2026 (AP; PinkNews 10 Nov);
  - Dominic's interview, 8 Dec 2026 (ET).
- **What is NOT dated: the crew advice itself.** Dominic says "sent me a letter when I was first cast and then I've sort of been back and forth since then, but he just sort of said...". It could be the letter or the back and forth.
  - Only a Digg summary of a Radio Times interview, citing fan accounts, puts the crew line in the letter. The Radio Times page was not found.
- **The risk:** the Short plays the Nov 2026 refusal before the boy's answer. A viewer may read it as "he refused, then gave advice anyway". We cannot say whether that is false, because the advice is undated. So the cut must claim no date, and it doesn't.
  - The joke still holds whatever the date: Radcliffe's fear is "the next interview people have with him, they'll be like, oh, and Dan said you should do this", and the boy, in an interview, says "Daniel Radcliffe ... said to...".
- **Option 1 (the pick):** refusal first.
  - The title claims nothing about cause.
  - The boy's own "when I was first cast" stays in.
  - An optional low label, "His letter: by Nov 2025", over "sent me a letter" dates only the letter. It never sits over the crew line.
- **Option 2:** the boy first, Radcliffe's refusal after (VARIANTS O2). It makes no order claim, but:
  - the Short ends on a joke ("haunt this poor child through interviews") rather than the payoff;
  - it opens on ET's own clip, already seen 585K times on YouTube.

**Hub ruling (9 Dec, received about 22:56) and how this verdict answers it:**
- **"B as the set-up, A as the reveal."** That is Option 1, the pick.
- **"Source A must be clean, or say so; never crop around baked captions without stating it."**
  - No clean upload exists on YouTube this week (search 22:49, `yt/LOADS.log`). Only ET's burned-in Short.
  - The crop is stated in Choice 2: a y0-1000 window that removes ET's captions and photo card, plus a blur box on ET's logo.
  - No burned-in text sits over Dominic's face (face y240-520; ET's captions y1420+).
- **The hub's premise wording, "his letter already did, and the new Harry still follows its one line", is NOT used.** Three parts of it outrun the heard words:
  - "his letter" places the crew advice in the letter, which A does not say (Choice 1);
  - "one line": Dominic lists four things;
  - "still follows": nothing heard says that.
  - The premise below keeps the hub's shape (no advice → but he already had told him) in words A and B support.

**2. Source A's burn-ins (PITCH-CHECKLIST § 2).**
- Dominic's answer exists on YouTube only in ET's own 9:16 Short, `F10Zl6Gp3gc`. No clean long-form turned up: YouTube search 22:49 this week, `yt/LOADS.log`; the other hits are 34- and 46-view re-uploads.
- ET filmed it, so it is first-party, but it carries three burn-ins:
  - ET's word captions at y about 1420-1495;
  - the ET logo at top right;
  - a Radcliffe photo card over Dominic's lap from 7.2 s to about 10-12 s, at y1016-1420 (measured frame by frame, `proof/sheet_F10_insert_6.2-10.2.jpg`).
- **The build plan:** use ET's frame window y0-1000 only, full width, for the whole of cut 3.
  - That is a chest-up medium close-up of Dominic (face at about y240-520), on blurred fill (README § 13; letterbox = blur).
  - It removes the photo card (top edge y1016) and ET's captions (y1420+).
  - Blur-box the ET logo (top right, about y190-240).
  - The boy is on camera for every word EXCEPT ET's own reaction cutaways (see Hub rulings 2 below): 1.67 s of his co-stars
    listening silently, under "he just sort of said to have fun and".
- **Ruling asked:** is ET's first-party Short, rebuilt this way, acceptable under rule 3? If no, C1 waits for a clean telling, and #2 moves up.

## Hub rulings (9 Dec, about 23:00) and the build conditions
1. **Order: Option 1.** Radcliffe's refusal first, then Dominic. The title claims no cause. The label "His letter: by Nov 2025" is optional; Affan sees it in the raw cut.
2. **Source A: the ET crop is OK under rule 3, on these conditions** (copy them into the build brief). Each is followed by what the research measured:
   - **The window y0-1000 at 1:1** (1080 wide, no upscale) on the AW blurred-fill letterbox.
   - **The ET logo is blur-boxed.** Measured, static on every frame: x896-987, y170-263 (`proof/et_logo_x780-1080_y120-320.png`). Blur-box x880-1000, y155-280.
   - **No caption or photo-card pixels in the window, frame by frame over 7.20-21.08.**
     - PROVED on all 417 frames by `tools/window_proof.py`: the card's top edge never rises above y1012, so it stays 12 px below the window, with no overshoot as it enters. There are 0 pixels above 235 and no straight horizontal edge in y900-1000 on any frame.
     - The card is on screen at ET 7.20-10.17. Close-up at 7.20, 8.50, 10.10, 10.17 and 10.24 with the window edge drawn: `proof/window_edge_y930-1070.png`.
     - The captions sit at y1420 and below.
   - **"Dominic stays on camera for every word": NOT met as written.** My earlier claim was wrong.
     - ET's own edit holds three shots inside cut 3. The shot changes (frame difference, window only) are at 10.17 (Dominic, new angle), 12.69, 13.42, 14.36 and 21.06.
     - At ET 12.71-14.37 (Short 17.31-18.97) the picture is the two co-stars listening, not Dominic: Arabella Stanton 12.71-13.42, then Alastair Stout 13.42-14.37. Their mouths are closed (`proof/sheet_F10_12.6-14.5_10fps.jpg`).
     - The words under them: "he just sort of said to have fun and".
     - **Hub ruling (about 23:10): KEEP ET's reaction shots.** They are the source's own silent cutaway, in sync, and rule 3 allows a cutaway over a line. The condition now reads: **"on camera for every word except the source's own silent cutaway of his co-stars"** (1.66 s).
       - Dominic footage from elsewhere would put the wrong lip movements under his words (the A/V sync gate), so it is out.
       - Cutting those words breaks his line (the natural-speech rule).
   - **ET is the first-party outlet:** not a third-party re-upload.
3. **The out-point moves to the frame boundary.** ET cuts to Arabella at 21.08 (the first Arabella frame starts 21.081). "with." ends 21.085 (ASR).
   - Picture out = 21.08, so there is no 1-frame flash of Arabella (the no-stray-frames rule).
   - The audio edge is set by polish-boundaries, before "I" at 21.145. If the audio runs past 21.081, hold Dominic's last frame for at most 2 frames.
4. **Still open:** see the list at the top.

---

## The sequence (SOP rule 7)

**Title:** What Radcliffe Told New Harry 🥹 (5 words, 29 characters before the emoji)
- "Daniel Radcliffe Predicted This 😅" (4 words, 31 characters) belongs only to the "O1 + ET question" variant, where the interviewer's question is in the cut.

**One-line premise:**
- Daniel Radcliffe wrote to the new Harry when he was cast.
- In November he told reporters he had no advice for him, because "the next interview people have with him, they'll be like, oh, and Dan said you should do this."
- On 8 Dec, in an interview, the boy shared what Radcliffe had told him: have fun, enjoy it, make friends, and be nice to the crew, "because they're people that you'll spend so much of your life with."

**Arc:**
- **Setup:** Radcliffe tells reporters he has no advice for the boy, and says why.
- **Turn:** the boy, in an interview chair, says "Daniel Radcliffe ... said to ..."
- **Ending:** the advice, ending on the crew line.

One topic: Radcliffe's words reaching the new Harry.

**Ages, once:** the three new leads are children. Dominic McLaughlin is reported as 12; Alastair Stout was born in 2014; Arabella Stanton's age is unconfirmed. Only their official press footage is used, in a warm, non-sensitive story (Affan, 9 Dec: the new cast is a go). That go also covers Arabella and Alastair, who appear in ET's 1.66 s listening cutaway.

**Timed cut-by-cut** (Short time → source, source in-out, words as heard):
- Word times come from WhisperX medium.en: `asr/jo9Pcia-YuQ.wav.words.json` and `asr/F10Zl6Gp3gc.wav.words.json`.
- "As heard" means ASR with word alignment. Nothing was played aloud (the work-in-silence rule).

| # | Short | Speaker, on screen | Source (exact HD link) | In-out | Words, as heard |
|---|---|---|---|---|---|
| 1 | 0:00.00-0:02.75 | Daniel Radcliffe, *Steps* premiere carpet | AP, Nov 2026, https://www.youtube.com/watch?v=jo9Pcia-YuQ | 0:00.10-0:02.85 | "I'm really, truly in the business of not giving Dominic advice." |
| 2 | 0:02.75-0:11.80 | Daniel Radcliffe, same shot | same, https://www.youtube.com/watch?v=jo9Pcia-YuQ | 0:10.10-0:19.15 | "Because then if I say something to you, then the next interview people have with him, they'll be like, oh, and Dan said you should do this. And I'm like, I don't want to haunt this poor child through interviews." |
| 3 | 0:11.80-0:25.68 | Dominic McLaughlin (ET window y0-1000, Choice 2). ET's own edit cuts to his co-stars listening at Short 0:17.31-0:18.97 (ET 12.71-14.37): Arabella Stanton 12.71-13.42, Alastair Stout 13.42-14.37, mouths closed (`proof/sheet_F10_12.6-14.5_10fps.jpg`). Optional label "His letter: by Nov 2025" over "sent me a letter" only (Choice 1) | ET, 8 Dec 2026, https://www.youtube.com/shorts/F10Zl6Gp3gc | 0:07.20-0:21.08 (picture) | "Daniel Radcliffe sent me a letter when I was first cast and then I've sort of been back and forth since then, but he just sort of said to have fun and enjoy it and make friends and be nice to the crew because they're people that you'll spend so much of your life with." |

**Runtime:** 25.68 s.
- The first frame is inside the hook line, and the last word is "with", Dominic's payoff (SOP rule 6).
- **Seconds per source (rule 1):** AP 11.80 s (46 %), ET 13.88 s (54 %). No source is 80 % or more.

**Edit notes:**
- **Cut 1 → 2** is a jump inside one AP shot (2.85 → 10.10 s). Lock the head steady across the cut (head_lock), with no punch-in.
- **Cut 2 boundary.** Its in-point, 10.10, sits 40 ms after "know," (ends 10.098) and before "because" (10.138). Let polish-boundaries set the exact edge.
- **AP burn-ins.** The AP bug (0-2 s, top left) and the "DANIEL RADCLIFFE / ACTOR" lower third (about 3-8 s, at x about 180-600) both fall outside a 9:16 crop centred on his face (x about 720-1250 of 1920).
- **Cut 3 starts at "Daniel"** (7.336). It drops Dominic's "Yeah," (6.455-7.096), which only answered ET's question.
- **Cut 3 words.** ET's own burned-in captions read "had a sort of bit of back and forth" (ASR: "I've sort of been back and forth") and "because, like, they're people" (ASR: "because they're people"). Our captions must follow the build's final-mix transcript, not either text (the A/V sync gate). The meaning is the same either way.
  - ET's question itself is not in the cut: it is an off-camera voice over ET's own film-clip inserts (rule 3).
- **Dominic's line stays whole**, including "and then I've sort of been back and forth since then, but". Two reasons:
  - it is his phrasing (the natural-speech rule);
  - without it, the cut would put the crew line inside the letter, and A does not say that.
- **Audio:**
  - **AP:** −29.1 LUFS integrated, so it needs about +12 dB. Carpet ambience between words is −42 to −50 dBFS, against speech p90 −28.5 dBFS.
  - **ET:** −18.3 LUFS on Dominic's line, floor −42 dB.
  - Run the static chain per source, never loudnorm.
- **His standing rules:** no music bed, two subtle subscribe prompts, captions just under the lips, labels low. No drug or self-harm words are in the lines.

**Upgrade ending (C, not heard):** Radcliffe to ScreenRant (Feb 2026), print-quoted (CinemaBlend, 18 Feb 2026, `web/C1-SOURCES.md`): "the people we were really, really close to were the crew ... the crew were the people that became my best friends".
- It sits in `Zm-uhRPFYF0` ("AI Tries To Explain Daniel Radcliffe's Career"), timestamp unknown.
- If heard and on camera in HD, it becomes cut 4 (about 4 s), and the Short ends on "best friends".
- Without it, the Short ends on Dominic's "so much of your life with", which is already a spoken reason.

**Description (SOP rule 4):** Daniel Radcliffe wrote to the new Harry Potter when he was cast, then told reporters he had no advice for him, because "the next interview" would just be "Dan said you should do this." A month later, in an interview, the new Harry shared what Radcliffe told him: be nice to the crew. #harrypotter #danielradcliffe #dominicmclaughlin #hbomax

**Time words check (post date):** "A month later" (Nov → 8 Dec) is true whatever the post date. The Short itself says no time words. The optional label "His letter: by Nov 2025" is a fixed date.

---

## Variants (`VARIANTS.md`)
| Variant | What changes | Why it is not the pick |
|---|---|---|
| **O1, the pick** | Radcliffe refuses and says why → Dominic quotes him | Radcliffe's "Dan said you should do this" comes before the boy doing exactly that. The date label and "when I was first cast" guards the letter's date (Choice 1) |
| O1 + ET question | Insert ET's "Have you heard at all from the people who played the parts in the films?" (ET 0.05-3.94) before Dominic | It makes the interview explicit, but it is an off-camera voice over ET's film-clip inserts, a rule 3 risk. It adds 3.9 s |
| O1b | Drop "And I'm like, I don't want to haunt this poor child through interviews" (cut 2 ends at 15.40) | 3.75 s shorter (21.95 s), but it loses the most quotable line (G1) |
| O2 | Dominic first, then Radcliffe's refusal and reason | True to the dates with no label (Choice 1, Option 2). But it ends on a joke, and its first second is ET's own clip (585K YouTube, 4.4m Instagram) |
| H-haunt | Open cold on "I don't want to haunt this poor child through interviews" | Without the refusal first, "this poor child" has no context |
| H-Dominic | Open on "Daniel Radcliffe sent me a letter when I was first cast" | This is O2's opening; it is ET's clip (seen it) |
| E-C | End on Radcliffe's "the crew were the people that became my best friends" | The upgrade, pending the hearing of C |

---

## Gate statement (PITCH-CHECKLIST § 0)
| Gate | Result | Evidence |
|---|---|---|
| G1 Quotable image | ✅ | "I don't want to haunt this poor child through interviews" (AP 15.74-19.10); "be nice to the crew because they're people that you'll spend so much of your life with" (ET 17.74-21.09) |
| G2 What's on screen | ⚠️ | Both speakers are on camera for their words, except ET's 1.67 s reaction cutaways of the co-stars listening (AP carpet 1080p; ET set 1080x1920, window y0-1000). It is talk, not an event. The new trio on set is the picture people want this week (official trailer 36m Instagram views in about a day, `ig/LOADS.log`) |
| G3 Tone | ✅ | Radcliffe is dry and joking; Dominic is shy and sincere. That fits a warm passing-on story. No bright chat-show laugh (`proof/sheet_jo9_1fps.jpg`, `proof/sheet_F10_dominic_9-21.jpg`) |
| G4 Freshness | ⚠️ | **The join is fresh; each half is not.** No upload joins Radcliffe's refusal with Dominic's answer: 4 WebSearch phrasings (`web/C1-SOURCES.md` § Freshness), a YouTube search (`yt/LOADS.log` 22:49), and 5 API searches on 10 Dec (`api/join_freshness.txt`, `api/join_freshness2.txt`). Each half is widely seen on its own: Yahoo's re-cut of B `uPG3VFH0JD0` 1,671,969 and ET's A `F10Zl6Gp3gc` 965,109 (API, 10 Dec ~15:00 PKT). Fabian's same pair, "Daniel Radcliffe Had One Wish For The New Harry" 720,778 (19 Nov), is a different beat. Fabian since 15:59 on 9 Dec: clean (Risks 1) |
| G5 Facts | ✅ | Primary uploads: AP (confirmed by its bug and watermark) and ET. Dates: letter by Nov 2025 (GMA, `web/C1-SOURCES.md`) → AP "no advice" Nov 2026 (PinkNews 10 Nov) → ET 8 Dec 2026. The crew advice itself is UNDATED (letter or later back and forth), and the cut claims no date: Choice 1 above. "He told him", not "his letter said". Words are ASR-aligned, not played aloud |
| Judgment | ⚠️ | The viewer's reaction is in real comments: ET reel's top comment, "I love how Daniel gave the best advice about being nice to the crew", 3,051 likes (`ig/LOADS.log`). It is warmth, not a belief reversed. This is not the birthday shape |
| Shape | ⚠️ | None of F1-F7 (`research/instagram-beat-mining/FRAMEWORKS.md`). It is a fear that comes true, with a warm ending. One topic, one arc (above). Unproven as a shape on AW; nearest AW lane: original actor → new actor (Draco 8 Dec, 25,958 at 1 day, CALIBRATION.md) |
| Source quality | ⚠️ ruling | B: AP 1920x1080, 29.97 fps, 2.0 Mb/s; quiet but clean; its bug and lower third crop out. A: ET 1080x1920, 29.97 fps, 2.57 Mb/s, clean audio; its burn-ins are Choice 2. A 9:16 crop of 1080p is a 1.78x upscale; the anchor test was not run |
| Proof | ✅ (A and B) | A: ET Instagram reel `Dgs-TFyJbVR` 4.4m views, 190k likes, 15.3k shares, 2,430 reposts at 18 h; ET YouTube Short 501K at 18 h, 585K at 20 h (`yt/LOADS.log`), 965,109 on 10 Dec (`api/join_freshness.txt`). B: Yahoo's 20 s re-cut 1,671,969; GREEN SCREEN ANIMATION `OKJTQsuBxCU` 96,975; AP Entertainment `xBFRESK4BGg` 52,137; AP's own `jo9Pcia-YuQ` 45,253 (same file) |
| His rules | ✅ | Minors: the new cast's official press footage, warm use (his 9 Dec go), ages stated once. No censor words. No music bed. Rule 1: two sources, AP 46 % / ET 54 %. Rule 5: see the list below. Title: 5 words, 29 characters |
| **Why it's interesting enough** | ✅ | Radcliffe said he had no advice for the kid, because "the next interview" would just be "Dan said you should do this". A month later the kid was in an interview saying "Daniel Radcliffe ... said to...", and what he passed on was "be nice to the crew" |

**Rule 5 (5/2 niche).** AW's last 6 uploads, from `research/aw-heath-caine-2026-12-09/meta/v_aw_latest.json` (read 9 Dec 04:00; anything uploaded after that is not in it), plus this Short:

| # | Upload | Pillar |
|---|---|---|
| 1 | "Draco Malfoy Kept MESSING Up This Scene" (8 Dec) | HP |
| 2 | "Why Michael Jackson ACTUALLY Built Neverland" (8 Dec) | MJ |
| 3 | "IShowSpeed & Michael Jackson Are The Same" (7 Dec) | Speed / MJ |
| 4 | "Why Speed Left His Mom's House" (5 Dec) | Speed |
| 5 | "The Tour Michael Jackson Never Played" (4 Dec) | MJ |
| 6 | "Nick Eh 30's Final Day In GTA VI" (4 Dec) | off-pillar, a test slot |
| 7 | This Short | HP |

That is 6 of 7 in the pillars: pass.

---

## Risks and notes (never in p; the nearest collision first, per the hub's ruling)
1. **Fabian, same pair:** "Daniel Radcliffe Had One Wish For The New Harry", 720,778 (19 Nov, `web/FABIAN-14D.md`).
   - It is outside the 14 days, but it is the nearest collision: Radcliffe → the new Harry on a rival channel.
   - **Since 15:59 on 9 Dec (API, 10 Dec; `api/fabian_since_7dec.txt`): 7 uploads, none on the new Harry, the letter, the advice or the crew.**
     - But he is posting Radcliffe almost daily: "Daniel Radcliffe Calls His Parents Old On Broadway" 31,375 (7 Dec); "Daniel Radcliffe Got Turned Down By His Son" 36,820 (9 Dec); "Daniel Radcliffe Picked a Critic as His Love Interest" 28,255 (10 Dec).
     - "Tom Felton Reached Out To The New Draco" is at 110,633 (8 Dec). A Radcliffe → Dominic follow-up from him is plausible any day: post soon.
2. **ET holds the boy's half:**
   - its YouTube Short, 501K at 18 h, 585K at 20 h (`yt/LOADS.log`) and 965,109 on 10 Dec (`api/join_freshness.txt`);
   - its Instagram reel, 4.4m views (`ig/LOADS.log`).
3. **Radcliffe's half is the MOST seen half: Yahoo's 20 s re-cut of B, `uPG3VFH0JD0`, has 1,671,969 views** (API, 10 Dec). Others:
   - GREEN SCREEN ANIMATION `OKJTQsuBxCU` 96,975;
   - AP Entertainment `xBFRESK4BGg` 52,137;
   - AP's own `jo9Pcia-YuQ` 45,253.
   - Our first 2.75 s is the line Yahoo's Short opens on, so the seen-it risk starts at the hook, not only at 0:12 (see the note under Biggest failure).
4. **AW on a same-story real-footage race gets a fraction:** Draco, AW 25,958 vs dns 1,390,761 (CALIBRATION.md).
5. **For (notes only):**
   - the official trailer did 36m Instagram views in about a day (`ig/LOADS.log`);
   - the premiere is 25 Dec.

## Locked view prediction (before any build)
- **p(500K+) = 15 %:** the HP cell, 1/3 (CALIBRATION.md: Oldman 1,333,263 hit; "Radcliffe HATED His Acting" 150,280 and Snape 37,368 missed). Hype, the 25 Dec premiere and outside proof are notes and are not added.
- **Centre: 50K at day 7. 80 % range: 15K-650K.**
- **Anchors:**
  - AW's recent HP: Bonnie 39,981; Draco 25,958 at 1 day (CALIBRATION.md).
  - AW's last 9 uploads were 2,113-48,203 at 1-8 days (`v_aw_latest.json`).
  - Outside: Fabian's same pair 720,778; ET's own clip 585K at 20 h.
- **Biggest failure: seen-it in the second half.** The boy's answer is ET's clip, already seen 585K times on YouTube and 4.4m on Instagram. A viewer who recognises him at 0:12 swipes before the payoff.
  - Defence: the first 11.8 s are Radcliffe, which ET's clip does not have.
  - **Note, 10 Dec API (after the lock; p not changed):** this defence is weaker than written. Radcliffe's half is itself Yahoo's 1,671,969-view Short, so both halves are seen; only the join is new. The hook's first second must sell the join, which is the editor's call in the raw cut.
  - His "Dan said you should do this" turns the boy's answer into the thing he feared, not a re-run.
- **Pre-mortem at 5K:**
  - In November the feed filled with "Radcliffe won't give advice" Shorts (`uPG3VFH0JD0`, `OKJTQsuBxCU`, `8Am1UtUZis4`, all located). Viewers swiped at 1 s on a carpet clip they had seen.
  - The quiet carpet audio, pushed up 12 dB, sounded thin next to the ET set.
  - Same-story real-footage peers had the beat first, and AW's reach capped it (Draco: AW 25,958 vs dns 1,390,761, CALIBRATION.md).
- **Pre-mortem at 5M:**
  - Posted in the run-up to the 25 Dec premiere, it rode the new cast's peak search week.
  - "Dan said you should do this" followed by the boy saying it made people rewatch: the loop from "with" back to "advice".
  - The comments argued whether Radcliffe "gave advice anyway", which drove replies.
  - The boy's sincere "so much of your life with" landed with parents (AW's audience is 52 % female, 25-44, PITCH-CHECKLIST § 4).

---

## Cost to build, and what is on disk
- **On disk:**
  - `src/jo9Pcia-YuQ_s0-120.mkv` (AP, whole 44 s);
  - `src/F10Zl6Gp3gc_s0-120.mkv` (ET, whole 48 s);
  - transcripts and word times in `asr/`; frame sheets in `proof/`.
- **The build:** three cuts, about 26 s, from two files, plus the two choices above. If C is heard, one more file and one more cut.

## Logs
- **Advisor before committing (22:33 PKT).** Its points, all applied:
  1. The burn-ins in source A block, so they are a choice up front.
  2. The queued `uPG3VFH0JD0` pull was beat B again. Confirmed: it is Yahoo's re-cut.
  3. Don't gate on C.
  4. Drop "the one thing" and "his letter said". Keep B's 10.10-15.38 in every order.
  5. The ET question had to be in the cut, or the title had to claim less. **The title now claims less** ("What Radcliffe Told New Harry"), so the question went out on rule 3.
- **Sonnet cold read (22:41, files only): 9 defects, 4 blocking. All fixed or answered:**
  1. Timings: none wrong.
  2. A false reversal through the order and the title (blocking). Now Choice 1 up front, with the date label, a title with no causal claim, and the dates in the premise and description.
  3. Rule 3: the off-camera ET question, film-clip inserts and photo insert (blocking). The question is cut; the photo card and ET's captions are cropped out by the y0-1000 window (the boy stays on camera); the burn-ins are Choice 2.
  4. Open items at hand-off (blocking). Now 3 open items, stated at the top, plus the final advisor.
  5. The rule 5 list was missing (blocking). Added.
  6. Seconds per source: added.
  7. The G1 range: now 17.74-21.09.
  8. Contradictions between files. Fixed: VARIANTS (the chosen hook, two sources), SHORTLIST (the premise), and C1-SOURCES (AP confirmed).
  9. O1b arithmetic: now 3.75 s / 21.95 s.
- **Final advisor (on the post-cold-read draft): "don't send yet", 3 blocking points, all fixed:**
  1. **The cutaway hid the boy at the turn.** Measured: the photo card's top edge sits at y1016 from 7.2 s on, so cut 3 now uses ET's window y0-1000 throughout. Our cutaway is gone. (ET's own reaction cutaways at ET 12.71-14.37 were found later; see Hub rulings.)
  2. **The date defence rested on unverified facts.**
     - The letter is only "by Nov 2025".
     - The crew advice is undated: only Digg's summary of Radio Times, citing fan accounts, puts it in the letter, and the page was not found.
     - Choice 1 now says so. The optional label dates only the letter.
  3. **Wording that outran the heard words.** "In public" and "every interview" are replaced by his words ("the next interview").
  - Also fixed:
    - the counts now come from the logs;
    - ET's caption wording vs ASR is noted in cut 3;
    - "Predicted This" is tied to the ET-question variant only.
- **Delta cold read (Sonnet, files only, done about 22:58) of the post-advisor changes: 0 blocking, 4 minor, all fixed.**
  - Cuts, runtime (25.70 s), seconds per source (45.9 % / 54.1 %) and the title all checked clean against the word times. (That was before the out-point moved to 21.08: the runtime is now 25.68 s.)
  - Fixed:
    1. G1's AP range is now 15.74-19.10.
    2. "The date label settled it" is removed, and "guards the letter's date" replaces "guard the dates".
    3. The YouTube row count is now 3.
    4. This log line is written.
  - The label now reads "by Nov 2025": no file confirms the casting year.
