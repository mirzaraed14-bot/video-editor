# SEQUENCES (4 Dec 2026): the HP angle after Oldman passed 1M. TEXT ONLY, for Affan's OK. No build.

> **NO PICK at the 500K bar.** Nothing here clears it. The best candidate, C1 below, is locked at P(≥500K) = 0.07. C1 is named as the best candidate, not as a pick that clears the bar.

**Terms used below:**
- **Routes:** (a) the same arc with a new face; (b) the same topic with new bits; (c) a new two-person arc. These are the replicate-winners routes.
- **"Part 2":** the Oldman follow-up Affan rejected on 26 Nov.

**What the teardown found (TEARDOWN.md §§ 2-4):**
- A mega face's harsh verdict plus a warm second voice, with no death, is worth about Radcliffe's 141K (TEARDOWN § 3). It is not the 1M.
- The most-liked theme in Oldman's top 15 comments is the character's fate and lost screen time: 5 comments, 6,174 likes. One of them, about the BOOKS, holds 5,379 likes, 38 % of the top-100 likes. The two most-liked disputes of "mediocre" are also about his death.
- So the working angle is **a beloved character's DEATH, with the actor's own feeling about it, plus a second person from inside that story.** That is a hypothesis (n = 1), not a rule.

**Sources:** every figure names its file. `api/` holds YouTube Data API reads from 4 Dec. `asr/` holds WhisperX medium.en word timings of the pulled sections. The research read is medium.en; the build re-transcribes with large-v3.

## BEST CANDIDATE (below the bar): C1, the Phelps twins on Fred's death (route a)

**Arc:**
1. James Phelps (Fred) reads Fred's death on a bullet train: "it was literally like reading [that] a friend of mine had died."
2. The ticket man says "ticket, ticket", and James says "dead, dead, dead."
3. Oliver Phelps (George): fans share a post saying the twins wept and "hugged each other and said, I love you."
4. Oliver: "No, we didn't really do that. In fact, James went to sleep and I left him on the floor because I went to lunch."
5. James: "I fell asleep and woke up on my own on the stage."

**Against the angle:**
- It carries the death and the actor's own feeling (James, beat 1, on camera).
- It does NOT carry a grudge: none was found from either twin.
  - One unclear line: Dallas 103.83-~130, Oliver on the BOOK's Fred-with-Percy moment. Read around it ("because it just shows that they're all with us… more thankful that it happened in the last book"), it sounds like approval, not a complaint.
  - The medium.en transcript is garbled there; large-v3 can settle it.
- The comic turn is new against the teardown: untested on this channel.
- **Why C1 leads over C3, the runner-up with more YouTube proof:**
  - C3's story is already on YouTube at least 5 times: three Shorts plus two long clips, `YT.md` C3 including Dg6da4zVz68. The newest is an English Short from 3 Dec, at 84,453 when read on 4 Dec, about 1.3 days old (`api/v4.json`).
  - C1 has an entry tax too: its train beat alone is a Short at 84,561 (plus 24,465 in Spanish).
  - But C1's join is untold, and it carries the death plus the actor's own feeling. C3 carries a death scene but no feeling about the death.
  - Neither has a grudge. C1 leads on the angle, not on raw proof.

### Sources pulled 4 Dec (YouTube cleared by the hub ~15:20; `dl/pull.log`, ffprobe start 0/0 on every file)
| File | What | Picture (`frames/`) | Loudness of the beat range |
|---|---|---|---|
| `dl/D-PwFbgoH58_s0-120.mp4`, `_s120-240`, `_s240-281` | Dallas Comic Con Fan Days, 19 Oct 2014, fan upload (73,789 views, `api/v3.json`) | 1080p phone shot from the floor. Both twins at the table, faces SMALL (a head is about 200 px wide at full frame); from ~120 s a moderator sits in the left foreground. No children in frame (`frames/dallas_0-120_sheet.jpg`, `dallas_s120-240_sheet.jpg`, `dallas_s240-281_sheet.jpg`, `dallas_60s.jpg`) | Beat 0 (the fan's question, 0.2-2.95): -30.2 LUFS. James 18.7-64.3: -22.5 LUFS, peak -3.2. Oliver 246-254: -32.4 LUFS. The quiet parts need gain; check the noise floor |
| `dl/w0cG0C8d-uY_s0-39.mp4` | Official DH2 Blu-ray featurette "Filming Fred's Death" (1,377,741 views, `api/v1.json`) | 960x720 menu frame. The video sits in a box of about 600x350: the twins in studio, plus ON-SET footage of George over Fred on the stretcher (`frames/featurette_26s.jpg`). Soft once blown up | 4.8-36.6: -35.3 LUFS, clean, needs gain |
| `dl/eHtAVM4cvJg_s0-80.mp4` | Sydney Supanova, 23 Jun 2013, fan upload (143,186) | **Picture FAILS:** dark, the twins tiny, a purple-haired head over a third of every frame (`frames/supanova_sheet.jpg`). **Audio only.** | 61.7-65.8: -21.6 LUFS |

### Picture: the anchor test (4 Dec, the hub's HOLD 2)
All of this is in `anchor/`. Every test is a plain lanczos 1080x1920 crop, with no Topaz. The reference is the approved Prince ABC panels from the delivered `projects/mj-son-step-outside/outputs/…Step Outside.mov`, frames at 25 s and 32 s.

1. **The clip in the tables, D-PwFbgoH58 (1918Lynne): FAILS.**
   - Its 9:16 face crop is clearly below Prince (`anchor/sheet_full.jpg`).
   - The heads are about 150-200 px wide at source, so a Prince-like framing needs roughly a 4x blow-up; the image is soft and noisy.
2. **A better copy of the SAME panel was found: nsK7MIWafSk** (SciFiChick7, "Panel - Complete - Dallas Fan Days 2014", 35:56, hd, 58,956 views; `api/v5.json`, search `api/s16.json`).
   - It is a close, steady shot of both twins; the heads are about 300 px wide at source.
   - A sample was pulled (`dl/nsK7MIWafSk_s600-615.mp4`).
   - Its 9:16 crop (1.78x) is **just below Prince before Topaz** (`anchor/sheet_sci.jpg`). With the build recipe (Iris 1.0, then Proteus 1x) it should reach Prince. A real 2 s Iris test confirms it at the build.
   - **NOT yet located:** where the Fred question sits in the 36-minute panel. No comment timestamp gives it (`api/ct_nsK7MIWafSk.json`).
   - A third copy, PDf0mJv6FC0 (35:50, hd), is wide, with the twins tiny, and is no better (`anchor/sheet_alt.jpg`).
3. **Framing that does not blow up the face (fallback, `anchor/sheet_band.jpg`):**
   - Dallas both-twins band: 1080 wide, about 1.2x, over a blurred fill.
   - The featurette box as a band: about 1.8x, clean DVD picture.
   - Both read as clean, not pixelated, but the faces are small.

**Default for the build:**
- **(a)** Take beats 0-3 from nsK7MIWafSk, face crops plus Iris and Proteus.
  - Locate the question first: paced ≤2-min sections, ASR'd with a fast model, stopping at "found out Fred was dying". That is up to ~18 sections, and only after Affan's OK.
  - The same words are expected, since it is the same panel, but the in/out times will move.
- **(b)** If it cannot be located, or it fails the Iris test: D-PwFbgoH58 in the band framing, with more of the on-set footage, and no face crops.

**Price by picture:**
- (a): the lock stands, centre 70K, P 0.07.
- (b): centre 55K, range 15K-450K, P(≥500K) 0.05. The faces stay small, so this is closer to the Snape 480p result.

### Outside proof (`api/v1.json`, `api/v2.json`, `api/v3.json`, `YT.md`, `IG.md`)
| What | id | Views | Posted |
|---|---|---|---|
| The fan wound, "She always knew Fred Weasley was going to die" (211,308 likes) | zmqrP_K8uhE | 4,882,074 | 2023-02-21 |
| The official featurette (in our sequence) | w0cG0C8d-uY | 1,377,741 | 2011-11-15 |
| The film's death scene | wFLQoSMqRSM | 1,195,032 | 2011-12-06 |
| Supanova 2013 (our beat 4 audio) | eHtAVM4cvJg | 143,186 | 2013-06-25 |
| Dallas 2014 (our beats 1-3) | D-PwFbgoH58 | 73,789 | 2014-10-20 |
| Entry tax: the train beat alone, a second-hand 22 s Short | QyKMDHOVmmM | 84,561 | 2025-09-18 |
| Entry tax: the same in Spanish | hnFvTW9SJC0 | 24,465 | |
| Entry tax: the sleep beat alone, 11 s | s8u45lyljL0 | 1,961 | 2025-05-04 |

**Comments viewers write about these exact lines (`api/ct_*.json`):**
- Dallas: "Ticket man: Ticket! Ticket! Him: Dead! Dead!" (693); the same line quoted again (358).
- Supanova: "James went to sleep and I left him on the floor" (725); "He left him on the floor to get lunch" (554).
- Supanova, the belief our beat 3 states: "I thought they actually hugged and said I love you" (350); "I can't believe that never happened! … Pinterest!" (176).
- Featurette, a related myth ("5 takes… emotionally exhausting", 1,952), not the same one.

**Instagram (`IG.md`): WEAK.** Neither twin is found telling this on IG. "fred weasley death" and "james phelps fred" returned no results. The biggest twins reel (cainnfilms `/p/DfUA7UQgCUy/`, 241.5K likes) is a different story.

**Freshness:** no Short joins the train, the post and the lunch reversal (`YT.md` C1; `api/s14.json`). The train beat alone is NOT fresh (84,561; 24,465).

### Variant A (RECOMMENDED): the death first, about 33.6 s
Source times are seconds on the source clock (Dallas section files add 0, 120 or 240; `asr/*.words.json`). Each out point is the END of the last word. Out times are the sum of the ranges plus ~0.1 s tails.

| # | Out time | Source in-out | Words (medium.en) | Picture |
|---|---|---|---|---|
| 0 COLD OPEN | 0.0-2.8 | Dallas 0.24-2.89 (the fan's question; heard, not seen; the asker's age is unknown, a large-v3 and listen check at the build. If it is a child's voice, the hook card carries the question as text instead) | "What was both of your reactions when you found out Fred was dying?" | Both twins at the table. Hook card: FRED'S ACTOR READ / FRED'S **DEATH** ON A TRAIN. Labels on both twins from 0.0 |
| 1 | 2.8-10.2 | Dallas 18.75-23.34 + 29.90-31.00 + 32.72-34.12 | "I was on the bullet train and I just got to that particular chapter… it was literally like reading… a friend of mine had died." | James (Dallas), a 9:16 crop. Label JAMES PHELPS · FRED WEASLEY |
| 2 | 10.2-18.4 | Dallas 45.26-46.96 + 56.43-~62.8 | "this Japanese ticket man came around… And he was like, no, ticket, ticket. I was like, dead, dead, dead." | James; widen to both twins on "dead, dead, dead" |
| 3 | 18.4-25.0 | Dallas 246.22-250.86 + 252.68-254.48 | "And it's this whole paragraph about how James and I were in floods of tears… and we hugged each other and said, I love you." | Oliver (Dallas, black shirt). Label OLIVER PHELPS · GEORGE WEASLEY |
| 4 TURN | 25.0-29.3 | Supanova 61.78-65.96 (audio only) | "No, we didn't really do that. In fact, James went to sleep and I left him on the floor because I went to lunch." | Official on-set footage (featurette ~0:24-0:28): George over Fred, James lying on the stretcher |
| 5 END | 29.3-33.6 | Featurette 29.35-33.50 | "I was so in character, in fact, I fell asleep and woke up on my own on the stage." | James (featurette studio box). Hard cut after "stage." |

- **The last "dead":** its aligned end (64.03) runs into laughter. Cut at ~62.8, set at the build from the waveform.
- **"The big sleep"** (featurette 35.16-36.79, said twice): left out, because the speaker is not confirmed.
- **Why the cold open:** without it, "Fred" is never said and "died" lands at ~7 s (the 5K pre-mortem). The question puts FRED and DYING in the first 2.8 s.
- **Without the cold open:** drop beat 0, and A runs ~30.8 s.
- **The splice, stated:** beat 3 (Dallas 2014) and beat 4 (Supanova 2013) are two tellings by Oliver of the same debunk.
  - Dallas has its own debunk at 267.70-277.17 ("…a lot more romantic than what [—] he fell asleep"), but it is garbled.
  - The meaning is the same in both. We cut from one panel to the other; we do not invent a reply.
  - **Same-event option:** play the setup from Supanova as well (43.08-45.10 + 53.39-56.89, "People have sent me photos online, on Twitter… they cried and they hugged each other at the end and said, I love you."), all of it over the on-set footage.
- **Beat 4 fallback:** if the Supanova audio fails the build check (room noise or the hall's echo), use the official featurette instead:
  - 23.57-25.08, Oliver: "But on a lighter note, James is actually asleep";
  - then 27.38-28.79 + 29.35-34.14, James: "I pretty much just had to lay there… I fell asleep and woke up on my own on the stage while everyone went to lunch";
  - beat 5 is then already said (drop it).
- **Title:** "Fred's Actor Read Fred's DEATH 💔" (5 words). It is James's own story (beat 1): he read his character's death in the book.
- **Pills:** two subscribe pills, at ~12 s and ~20 s. Never on beat 4 (25.0-29.3) or the last line.
- **Censor:** none. "Died" and "dead" are not self-harm words.
- **Time words:** none.

### Variant B: the official footage first, about 32.9 s
| # | Out time | Source in-out | Words | Picture |
|---|---|---|---|---|
| 1 HOOK | 0.0-6.3 | Featurette 4.82-10.95 | "This is when we witness a character who many thought would never die in the movies, who is my character, Fred." | James (featurette). Hook card: MANY THOUGHT FRED / WOULD NEVER **DIE**. Label from 0.0 |
| 2 | 6.3-12.9 | Dallas 246.22-250.86 + 252.68-254.48 | "…James and I were in floods of tears… and we hugged each other and said, I love you." | Oliver (Dallas), labelled |
| 3 TURN | 12.9-14.9 | Featurette 23.57-25.40 | "But on a lighter note, James is actually asleep." | Official on-set footage, James on the stretcher |
| 4 | 14.9-21.7 | Featurette 27.38-29.03 + 29.35-34.38 | "I pretty much just had to lay there. I was so in character, in fact, I fell asleep and woke up on my own on the stage while everyone went to lunch." | James (featurette) |
| 5 END | 21.7-~32.9 | Dallas 18.75-23.34 + 56.43-~62.8 | "I was on the bullet train and I just got to that particular chapter… he was like, no, ticket, ticket. I was like, dead, dead, dead." | James (Dallas). Hard cut on the last "dead." |

- **The splice, stated:** beats 2 to 3 cut from Dallas 2014 to the 2011 featurette, Oliver's debunk in another sitting.

- **Title:** "Fred Fell ASLEEP Playing Dead 😅". James says it himself: "I pretty much just had to lay there… I fell asleep". No claim of ours.
- **Why B is second:** it ends on the most-quoted line, and its hook is official footage. But it opens on studio talk in a small, soft box, and it drops James's own feeling ("a friend of mine had died"), the factor the teardown keeps. A opens on that feeling.

### Defaults, so the build never stops to ask
- **Picture:**
  - Dallas: a 9:16 crop on the speaking twin.
  - Featurette: crop the inner box only, never the menu frame.
  - Both are soft: run the AW still/upscale check (`feedback-sourced-stills-must-be-hq` rules) before any Topaz.
  - The Supanova picture is never used.
- **Audio:**
  - Each piece is gained to the voice-first mix (memory: voice loudest).
  - Dallas beat 3 (-32.4 LUFS) and the featurette (-35.3) need gain; measure the gap noise floor before denoising.
  - No music bed.
- **Captions:** just under the lips, from frame 1, from the final-mix words. Words in [brackets] in this file are never captioned.
- **Hook card:** the claim only, with no credit lines under it. The name label sits low, from 0.0 (the Bonnie lesson: name the face in second 1).
- **Minors:** none seen in the Dallas or featurette frames. Re-check the full frame sheet on the final cut.
- **Facts:** "never really happened" is Oliver's own claim. No caption of ours says the post was fake.
- **Length cap:** 35 s.

### Gate statement (PITCH-CHECKLIST § 0; failed or weak first)
| Gate | Result | Evidence |
|---|---|---|
| Proof (the first filter) | **WEAK on Instagram**, medium on YouTube | IG: no twin telling found (`IG.md`). YT: the fan uploads 143,186 / 73,789; the train beat alone as a Short, 84,561 |
| Source quality | **OPEN: the tabled clip FAILS the anchor test; a better copy, nsK7MIWafSk, is just below Prince pre-Topaz (see the anchor test)** | Downloaded and probed: Dallas 1080p phone shot; featurette box ~600 px; Supanova picture FAILS (audio only). Frames looked at for every beat (`frames/*_sheet.jpg`, all three Dallas sections). LUFS per beat measured. **Not done:** the anchor test against the softest approved footage (the Prince ABC panels, Bieber's Oslo phone shot), and the gap noise floor. Supanova audio NOT heard (we work silent; LUFS only) |
| G2 What's on screen | WEAK, then PASS | Beats 0-3: talking heads at a con. Beat 4: the real on-set footage of the death scene, with James lying there |
| G5 Facts | PASS, with one splice stated | Their own words on camera. The only claim, that the post was untrue, is Oliver's own, said at Dallas and at Supanova. A's beats 3 and 4 cross panels (stated under Variant A). The hook card is factual (he read Fred's death on a train). Medium.en wording is confirmed on large-v3 at the build |
| G1 Quotable image | PASS | "I was like, dead, dead, dead"; "I left him on the floor because I went to lunch" |
| G3 Tone | PASS | A real feeling ("a friend of mine had died"), then laughs that are the twins' own |
| G4 Freshness | PASS for the join; the train beat alone is not fresh | The join is not found as a Short (`api/s14.json`, `YT.md`). Single beats are already Shorts (84,561; 24,465; 1,961), which counts as proof since 11 Nov |
| Judgment | PASS | The belief is in real comments: "I thought they actually hugged and said I love you" (350); "I can't believe that never happened!" (176). Oliver reverses it in his own voice |
| Shape | PASS | One story, two people: feeling → laugh → myth → turn → payoff |
| His rules | PASS | No music bed; 2 pills; captions from frame 1; no censor words; no time words; ≤ 35 s; no minors seen; the hook is the claim only |
| **Why it's interesting enough** | The actor who played Fred read his own death on a train and shouted "dead!" at the ticket man. The tearful scene fans share was him asleep on the floor while his twin went to lunch |
| Face | WEAK | Mid-famous twins: labels from 0.0 |
| Grudge (teardown factor) | NOT in the cut | Above |

### Locked prediction (C1, Variant A)
- **Centre 70K. Range 15K-600K. P(≥500K) = 0.07.**
- **History:** 140K / 0.15 before the first advisor. The pull lifted confidence in the picture and words, and the weak Instagram result pulled it down, so it stays at 70K / 0.07.
- **The anchors are final counts at day 7 or later:**
  - Snape 37,267: soft 480p source, no death (`api/v_hp4.json`, day 22).
  - Radcliffe 141,006: mega face, no death (day 9).
  - Oldman 1,069,159: death + Oscar face.
  - Bonnie (36,801) is TOO EARLY: posted 2026-12-01 05:42Z, about 3.2 days at the read. It is not used.
- **Why between Snape and Radcliffe:**
  - Up: the death plus the actor's own feeling, and proven lines (viewers quote them unprompted).
  - Down: a weak face, a soft picture, weak Instagram, and the only Short of the train beat made 84,561.
- **P(≥500K):** at the non-MJ base rate, 3 of 41 since 1 Aug (`research/aw-mj-viral-2026-12-02/WINNERS.md:34`). The death lifts it and the weak Instagram pulls it down.
- **5K pre-mortem:** the soft con picture looks cheap, and viewers swipe before "Fred" lands.
- **1M pre-mortem:** the Fred wound is a 4.88M Short, and "I left him on the floor because I went to lunch" makes everyone tag the friend who cried.

## RUNNER-UP: C3, Felton × Gambon, "the Ferrari take" (route c)

**Arc:**
1. Draco has to "kill" Dumbledore.
2. Felton fluffs his line three times.
3. Gambon takes him outside: "tomorrow I'll have a new Ferrari".
4. The next take is the one in the film. "What a legend" (Gambon died in 2023).

**Source:** HSC, 26 Mar 2026, the RSS audio only. Times are segment-level from `research/deep-research-2026-11-14/hp-films/src/hsc/felton_2026-03-26.scout.json`. The video is not pulled: 4Jbm-PimVL0 (Horowitz's own 269 s clip) or `pSWIM3Tc9y0` (Gambon chapter 00:50:15-00:54:46).

| # | RSS in-out (s) | Words |
|---|---|---|
| 1 HOOK | 4922.0-~4926 | "It's Draco killing Dumbledore. It's a big one." |
| 2 | ~4951-4957 | "And the first three I sort of messed up… back to front." |
| 3 | ~4980-~4985 | "he invited me out for a breath of fresh air… I went out and just apologized profusely." |
| 4 PUNCH | ~5019.5-5031.25 (starts AFTER the cut "apologetic 17-year-old" line; word-level after the pull) | "Dear boy, do you have any idea how much they pay me per day to be here? If you keep effing it up at this rate, tomorrow I'll have a new Ferrari." |
| 5 END | 5032.75-~5039 | "…next take, that's the one they used… What a legend." Then the film's HBP Astronomy Tower take. |

- **Length:** about 33 s. The raw beats ran ~57 s; the "tea break" beat is dropped and beats 3 and 5 are trimmed.
- **Cut from the source:** the cigarette line, the garbled "F… it up" line, and "an apologetic 17-year-old" (HBP was shot 2007-08, when Felton was about 20).
- **Proof and its tax (`YT.md` C3):** the same story is already on YouTube at least 5 times, as three Shorts plus two long clips (Dg6da4zVz68, 183 s, is the fifth):
  - German Short uVrus-E4JEU: 165,723 (2026-05-11).
  - German Short KHD28FSh_eo: 48,701 (2026-10-26).
  - **English Short KVqLtG2FRJU: 84,453 (`api/v4.json`, read 4 Dec), posted 2026-12-03.**
  - Horowitz's own long clip 4Jbm-PimVL0: 120,792 (269 s).
- **Instagram (`IG.md`):** Felton's own reel `/p/Cj5wXJmA4JG/` has 323.7K likes and says "the best advice Sir Michael John Gambon gave me on set", over the Dumbledore-death scene (19 Oct 2022). Its caption and comments do not name the Ferrari story, so it is unconfirmed as our beat.
- **History:** killed on 14 Nov because of the German Short (`hp-films.md:165`). It stays the runner-up under the 11 Nov rule (prior virality is proof).
- **Locked:** centre 60K, range 15K-400K, P(≥500K) = 0.05. That is below the English telling from 3 Dec (84,453 at ~1.3 days, `api/v4.json`), because ours would be the fifth telling within days of it.
- **Not checked for C3:** the video is not pulled, and its times are RSS segment estimates.
- **Title:** "Gambon's Ferrari Saved Draco 😅"

## Route (b), same topic with new bits: a CARD, nothing buildable
**C2, "Sirius's death broke Harry":** Radcliffe called it "definitely the hardest" (BuzzFeed 2018, print report), then Oldman's "killed me off too early".
- **Search:** three YouTube phrasings, the third in `api/s15.json`. None located the BuzzFeed upload; they returned scream-unmuted Shorts and a Collider list, 7KhafM3hiZM (138,155).
- **Instagram:** "sirius black death" and "radcliffe sirius" returned no results; the closest reel is a Sirius-bond reel, not the death (`IG.md`).
- **Tax:** the Radcliffe half is already a Japanese Short (xp3BCa9DMqg, 71,530, 29 Nov). The Oldman half is our own words from 17 Nov. It is the same face and film as Part 2.
- **Card prediction:** ~50K.

## Still to pull for the build (pace.sh, sections of 2 min or less, 180 s apart)
1. The film's DH2 Great Hall shot of George by Fred (official upload; id to find), for a silent 2 s cover. Optional: the featurette's on-set footage already covers beat 4.
2. Runner-up only: 4Jbm-PimVL0 0-120, 120-240, 240-269.
