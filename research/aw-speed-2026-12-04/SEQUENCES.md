# IShowSpeed × Aspire (Emma Grede, 3 Dec 2026): the sequence, 4 Dec 2026 (aw-speed-dec4, research only, NOTHING built)

**NO PICK at the 500K bar.** The bar is 500K (`feedback-winner-500k.md`), and no sequence reaches it: the best chance is
P(≥500K) ≈ 11 %. The best candidate is the LEAD, "Speed Bought Mom A HOUSE 🥹" (centre 130K, range 25K-1.5M). It is named as the best
candidate, not a pick (`feedback-no-below-bar-pitches.md`). The hub's gate passed it as a text sequence (4 Dec).

**Affan, 4 Dec (this chat), v2 of the LEAD:** "this is good after #2 we add the fireworks bit where you can hear his mom screaming at him
build the raw in premiere". Beat **2b** (the 4 Jul 2022 fireworks stream) is added below, and the raw build runs in a NEW Sonnet session
(`projects/speed-bought-mom-a-house/BUILD-BRIEF.md`).

**NOT max effort yet. Still open:**
- **Nothing has been heard by ear.** This session works in silence, so tone and every cut edge are for Affan or the build session to
  hear. The words rest on three ASR passes that agree:
  - WhisperX medium.en on the whole podcast audio;
  - the multilingual medium on every used slice;
  - the multilingual medium again on each pulled file's own audio.
  The differences are bracketed in the tables. large-v3 was not run (Premiere open, 6.1 GB free).
- **The LEAD has no Instagram proof.** No Instagram clip of its beats was found: keyword search returns nothing for Speed today, and the
  hashtag grids carry no counts. Under the Instagram-first filter (PITCH-CHECKLIST top), that is its weak point. BACKUP 2 has
  exact-beat Instagram proof, for its beat 2 only.
- **BACKUP 1 beats 6-8 (P3) and BACKUP 2's alt end (P5) are not pulled.** They are not needed by any default.

**Done:**
- **Pictures:** the LEAD's sections (P1, P2) and BACKUP 2's (P4) were pulled through `pace.sh` with no block:
  - format: `625+234-4`, 3840×2160 VP9 at 23.976 fps, original en-US AAC;
  - loudness: -16.4 / -16.7 / -17.1 LUFS;
  - silent frame sheets (`yt/*_sheet.jpg`): only Speed and Emma on frame, **no minors**;
  - every beat re-timed in FILE time from each file's own audio.
- **The episode:** the publisher's audio (RSS, one fetch, sha256 in README), transcribed under the locks, with a second ASR pass on every
  slice used.
- **Beats:** every candidate beat timed from `words.json`. A Sonnet cold read checked every in and out time: 11 defects found, all
  fixed in this version.
- **Research reads:** YouTube Data API 17 of 25 calls (6 searches, 7 videos incl. the hub's 1, 4 comment reads); Instagram 15 loads
  (`IG-LOG.md`); 3 web searches.
- **Other tellings checked:**
  - Club Shay Shay, Nov 2024 (the house line);
  - the 11.3M and 6.6M house-arc Shorts;
  - the 28.7M "respects his mom" comments;
  - 90+ day-1 clips of this episode.
- **Repeat check:** the words were checked against our 950K and our 14 Nov 73K.
- **Variants:** three sequences, each with hook, order and ending variants.
- **Advisor #1** was called before committing. **Advisor #2** reviewed the final; its fixes are applied, and the pulls ran its swap test.
- **"Music under the voice": no bed detected (measured, silently).** `ffmpeg astats -f null` on each pulled file's original AAC:
  - **speech:** RMS −19.6 dB (LEAD beat 1), −20.5 (beat 4), −20.7 (beat 6), −21.8 (BACKUP 2 beat 2);
  - **P1 pauses:** inside LEAD beat 1, RMS −75.6 dB (peak −54.9); inside beat 2, −81.1; inside beat 4, −84.5; before beat 1, −84.6; before beat 2, −80.6;
  - **P2 pauses:** before BACKUP 1 beat 1, −106.6; at the LEAD's end hold, −104.7;
  - **P4 pauses:** inside BACKUP 2 beat 2, −104.6; before its beat 4, −93.7.
  The floor sits 55-85 dB under the voice, near digital silence in P2 and P4: there is no bed for the ear to find.
  One 130 ms window, at P1 71.15, read a −29.5 dB peak; it touches the onset of "I left" and is left out of the list.
- **Every cut point in all three sequences was checked on the pulled files' own loudness.** ASR word edges clipped onsets and tails by 20-130 ms. The points were moved into the measured pauses, and the few that cannot be are marked tight.

**The pick line:** the bar is 500K (`feedback-winner-500k.md`), and no sequence reaches it. The best is the LEAD at P(≥500K) ≈ 10 %
(v2 with the fireworks: centre 130K, P ≈ 11 %). So the result is **NO PICK at the bar**, and the LEAD is named as the best candidate. Nothing is dropped for missing the
bar (`feedback-criteria-have-holes.md`); the ranking is by outside proof.

Times: **A** = audio seconds in `src/aspire_speed_2026-12-03.mp3`. **V** = the estimated time in `_Or7gHGYb9Q`:
- V ≈ A − 65…69 s up to the first ad break (chapters 10:05 and 14:22 against the audio);
- V ≈ A − 6 s from 19:14;
- V ≈ A + 10…16 s from 43:21.

**Measure the offset on every pull.** Joints are crossfades and add no length. The stated lengths are speech plus the end hold.

---

## LEAD v2: "Speed Bought Mom A HOUSE 🥹": the $20 paycheck she didn't get → the house he bought her (~33.4 s with the fireworks)

**Why it's interesting enough:** his mom didn't want streaming in her house. His first big purchase was a house for her. And he says
she made his career.

**BUILD FROM THE PULLED FILES (file time, from WhisperX on each file's own audio).** The podcast audio and the video are NOT
the same edit: the offset drifts 0.8 s inside P1 and 1.4 s inside P2 (`tools/xcorr_offset.py`, two probes each). A times are
reference only.

| # | **File in-out (s)** | A in-out (s) | Words (ASR ×3; differences in brackets) |
|---|---|---|---|
| 1 | **P1 30.34-37.36** | 999.21-1006.23 | "Like, look, mom, this is my $20 Google AdSense paycheck. Like, look, look, look, this is my paycheck. But it just wasn't really clicking with her." [pass 2: "look, Mom, like, this is my $20…"] |
| 2 | **P1 71.32-75.08** (out in the 50 ms gap before "And") | 1039.67-1043.43 | "I left, you know, because she didn't want that going on around her house." [the video-audio pass hears no "you know"] |
| 3 | **P1 79.29-83.77** (out in running speech: "career, and I…" runs on) | 1047.66-1052.12 | "So at the age of around 15, I moved in with my dad to continue my streaming career." [pass 2: "…with my dad, continued my streaming career"] |
| 4 | **P1 50.55-57.26** | 1019.44-1026.15 | "And I love my mom, you know? And I don't want to put her out there as like, she ruined my career, because she made my career." [passes 2 and 3: "I don't want to make her put her out there": a stumble, check by ear. A natural 0.8 s pause before "make her" is kept] |
| 5 | **P2 75.03-76.73** (out in the shallow gap before her next "Have": tight) | 2669.02-2670.72 | EMMA: "Have you bought like a house?" |
| 6 | **P2 85.77-88.74** (speech), hold to 89.21 ("Then" at 89.41) | 2679.76-2682.73 | "My first big purchase was I bought my mom a house." **END**: hold about 0.5 s on his face (in silence), then a hard cut. |

**Beat 2b, Affan's addition (4 Dec): the fireworks stream, placed between beats 2 and 3.**

| # | Source file, time (s) | Words (medium.en, file time) |
|---|---|---|
| 2b | `projects/speed-kicked-out-three-peat/mom/local/E_fireworks_room.mp4` (copy of `E:\Bullshit Folder\Lonely\iShowSpeed Sets Off Fireworks in His Room.. -GONE WRONG-.mp4`, 1080p60 H.264), **136.14-142.62** | his mom, off camera: "What the f*ck is you doing?" (136.24-137.48) / Speed: "I didn't know, I didn't know, I didn't know." (137.48-139.52) / "Oh my God! Stop, stop. Turn that stream off [or "out"]!" (139.68-142.58) |

- **His own cut of this exact span** is in the 14 Nov Short ("His Mom Kicked Him Out", 73K): `projects/speed-kicked-out-three-peat/premiere/rb2_v2.tsv`
  rows 9-10, two clips with one ~0.1 s inner trim near 139.5. The picture is the LIVE stream at Scale 70.13, Position 0.6234,0.5000, which
  reframes to source x 0-1540 so the burned-in chat column (which carries a slur) stays off. The build copies that and re-measures the edges.
- **Who says which line is inferred from content** (his mom is off camera), as on 14 Nov.
- **Speed is 17 and shirtless** in this span. Affan chose the live picture himself on 14 Nov, and it is a public figure's own teen footage.
- **Chronology:** this happened on 4 Jul 2022, two years after the move-out at 15, when he was back at his mom's. Here it sits just before
  "at the age of around 15, I moved in with my dad". The 14 Nov Short carried a true "JULY 4, 2022 · SPEED WAS 17" label, but "17" right
  before "at 15" would clash on screen. **The raw cut leaves an empty marked label slot**, and Affan decides at STOP 2.
- **Swearing:** the f-word is left as in the source in the raw cut. The caption will be F*CK; a bleep is his call.

**Speech is about 32.9 s with beat 2b (26.6 + ~6.3), so the default runs about 33.4 s**, inside the 23-40 s of the proof arcs and our 950K.

**Re-order (stated):** beat 4, "she made my career" (P1 50.55), was said BEFORE the move-out beats 2 and 3 (P1 71.32, 79.29). The sequence
moves it after them. The meaning holds: it is his framing of the whole story. He had already said "And I went to Detroit with my dad to
continue with my career" (P1 38), so in the source it already looks back on the move-out. Every other beat keeps source order:
- beats 1-3 are in P1;
- beats 5 and 6 are in P2: Emma's question, then his answer.

**Every edge was checked against the file's own loudness** (25 ms RMS, 4 Dec 16:25). The ASR word edges clipped onsets and tails by 20-130 ms,
so the in- and out-points of beats 2, 3, 4, 5 and 6 were moved into the measured pauses.

**Three edges stay tight, for polish-boundaries at the build:**
- **beat 1's in-point:** "and like, look" is continuous, so the in sits right after "and" (P1 30.26-30.32);
- **beat 3's out-point:** it sits in running speech, because the video edit runs "career, and I" and then cuts at 84.07;
- **beat 5's out-point:** it sits in a shallow dip (−34 dB) before Emma's next "Have".

**Hooks** (claim only, the key word coloured, captions from frame 1). Neither is the 73K's kick-out claim, which opened on narration under
"Mom KICKED Him Out":
- **H1 (default):** the card reads "HE SHOWED MOM A **$20** PAYCHECK" over beat 1, so "$20" is spoken at 1.96 s. It seeds the
  $20-to-house contrast.
  - The $20 line has no press or web coverage. The only Short is one day-1 YouTube clip, `mg_qotuPD2g` "Showed His Mom His $20
    Paycheck", at 8,415.
- **H2 (a different first 3 s):** cold-open on beat 5, Emma asking "Have you bought like a house?" (1.7 s, a question, which is how
  TEARDOWN H2's winners open). Then play 1-2-3-4 and answer it with 6 at the end.
  - The card reads "SHE DIDN'T WANT IT IN HER **HOUSE**". That is his own softer framing (beat 2), not the 73K's "KICKED", but it is
    the nearest of the hooks to that claim.
  - H1's open is narration (Speed telling it), the shape TEARDOWN H2 flagged on the 73K. H2 fixes that at the cost of a 1.7 s question
    before any Speed line.

**Orders and endings:**
- **Default:** beats 1-2-3-4-5-6, ending on "house".
- **Option 3b, not default:** after beat 3, add **P2 5.35-7.42** (A 2600.77-2602.81), "About 15, I was making around six figures." (+2.1 s).
  The video audio has a 1.4 s pause before "about" ("I think around … about 15"), so a clean restart is likely. Still check it by ear.
  - **For:** it adds the money stake (VIRAL-BAR B, the 950K's hook).
  - **Against:**
    - it repeats "15" straight after beat 3;
    - it comes from a money-lessons answer, which is a different context;
    - its clean start is unproven;
    - it sits oddly with a $20 card.
- **End B:** extend beat 6 to out **P2 90.58** (A 2684.57): "…I bought my mom a house. Then I bought my dad a car." (+1.4 s over the default, no extra joint).
  - It answers the top objection on the 11.3M: "Dad deserves the house not the mom" 1,217; "Bro what about the dad" 249; "Speed also
    supported his dad by giving him a car" 1,519.
  - It softens the last word.
  - Both passes also hear "Then I bought my dad a house again." (to P2 95.07), which can be added if he wants the dad side whole.
- **Rejected:** ending on beat 4, "she made my career". That is the same soft shape as the 73K's "she just didn't understand it"
  (TEARDOWN H3), and the advisor ruled it out.

**Titles (5 words or fewer):** "Speed Bought Mom A HOUSE 🥹" (default, 24 chars) · "From $20 To Her HOUSE 🥹".

**Defaults for the smaller choices** (the build session applies the AW style-spec):
- **Picture:** Aspire's own two-camera studio cut. One push-in per shot change. No face cam longer than about 4 s without an overlay.
- **Overlays:** a "$20" AdSense-style paycheck card on beat 1 (typed, never captured); "15" with a Detroit pin on beat 3; a single-word
  HOUSE card on beat 6.
- **His mother appears only through Speed's own words.** No footage of her.
- **Mix:** no music bed. Two subtle SUBSCRIBE prompts (README § 12), after beat 2 and after beat 4. Captions just below the lips.
- **Words:** no censor words, and no time words that the 5-6 Dec post date could break.

### Gate table (PITCH-CHECKLIST § 0)
| Gate | Result | Evidence |
|---|---|---|
| Instagram first (top of PITCH-CHECKLIST) | **NOT FOUND** | No Instagram clip of these beats was found. Keyword search returns nothing for Speed today, and the hashtag grids carry no counts. The episode's own reel, `DgfS2_eOT5f`, has 7.1M views, 592K likes and 43.3K shares |
| G1 Quotable image | PASS | "look, mom, this is my $20 Google AdSense paycheck" · "I bought my mom a house" (A 1001.17, 2682.32) |
| G2 What's on screen | **PARTIAL** | A studio sit-down only. Nothing shows the paycheck or the house; the cutaways are graphics |
| G3 Tone | SEEN, not heard | Frames P1: calm and conversational, half-smiling while telling the "regular parent" story, serious on "she made my career". Sincere, not tearful. It fits a reversal; it is not raw grief |
| G4 Freshness | PASS for the join; parts WARN, worse in v2 (beat 2b repeats the 73K's footage) | No Short joins $20 → her house → a house for her. Day-1 single-beat clips: `mg_qotuPD2g` 8,415; `5TH2FgGmAXc` "first big purchase" 7,682. The house line itself is 2 years old: Club Shay Shay `hv_1Ej5G5fk` 94,908 (Nov 2024) and the 11.3M `jILEEOB0nBU` (Aug 2026). **Our own 950K (Dec 2024) and 73K (14 Nov) both told the mom / move-out setup, so this would be AW's third telling, three weeks after the 73K.** Neither used the house line. **v2 (beat 2b): the fireworks span is the 73K's own footage and words (its 14.35-20.25 s), so ~6 s of this Short repeats our 14 Nov Short exactly** (Affan's call, 4 Dec) |
| G5 Facts | PASS on the source, not heard | Primary source: Speed on Aspire, 3 Dec 2026. The same purchase is in his own words on Club Shay Shay, Nov 2024. **The counter-claims are comment-only:** "Last part is fake and his mother begged for money" 5,060 and "Then she had the nerve to demand an extra 10k" 289 (on the 11.3M). A web search (4 Dec) found no report of either. The nearest story is a different one: in Oct 2025 he promised a house to the MOTHER OF A FAN, Acey of the "My Mom is Kinda Homeless" meme (realitytea.com 2025-10-28, distractify). Nothing in the last 12 months undercuts his own account |
| Judgment | PASS | The held judgment shows in real comments: "Hated by mom, loved by everyone" 55,380 (`research/aw-speed-2026-11-17/pass2/api/comments_Qq1Z14c_RyQ.json`); "Dad deserves the house not the mom😢" 1,217 (`api/c_jILEEOB0nBU.json`). The demand for its reversal: "that fact that his mom wasn't supportive during his rise to fame and he still respects her and shouts her out is probably the most incredible thing" 46,436 (`api/c_e-DYcpaCaTA.json`). Reversed in his own voice: "she made my career", then the house |
| Shape | Reversal with a receipt, one topic | The setup is "she didn't want it in her house". The turn is "she made my career". The ending is "I bought my mom a house". This is the Birthdays mechanic, and it answers TEARDOWN H3 (the 73K had no reversal and a soft ending) |
| Source quality | PASS (no music bed detected, measured) | P1 and P2: 3840×2160 VP9 at 23.976 fps, with a tight close-up camera on Speed that suits 9:16. Original en-US AAC at -16.4 and -16.7 LUFS. Frame sheets show only Speed and Emma, no minors. P1 ends on Emma's own ad read at about 84 s (after beat 3, unused) |
| Proof (YouTube) | STRONG | The house arc: `jILEEOB0nBU` 11,329,511 / 106,340 likes (24 s); `xsrBYfWxdFE` 6,656,181 (a game animation); `Hi43ftkonaw` 737,664. The respects-his-mom demand: `e-DYcpaCaTA` 28,758,543 (its top comments). The family lane: `4PMPoZNDSn8` 109,701,394 |
| His rules | PASS on paper | No music, 2 subscribe prompts, no censor words, his mother only through Speed's own words, no minors expected, captions below the lips, labels low |
| Why it's interesting enough | The mom who didn't want streaming in her house got a house from it, and he says she made his career | |

### Locked prediction (LEAD)
- **v2, re-locked 4 Dec with beat 2b: centre 130K, range 25K-1.5M, P(≥500K) ≈ 11 %.** (v1 without it: 120K, 10 %.)
- **What moved:**
  - **Up:** the live scream is the raw-emotion lever of our 368K (TEARDOWN: winners open on a question, an accusation or raw emotion).
    It turns "she didn't want that in her house" into a scene, so the house at the end pays off a fight the viewer has heard.
  - **Down:** those ~6 s are the exact clip of our 14 Nov 73K, three weeks earlier; the Short is 6 s longer.
  - **Net:** a small rise. Still NO PICK at 500K.
- **The anchor is AW's own Speed results:** 950K money re-telling, 368K news + raw emotion, 73K family backstory, 44K montage
  (`research/aw30-mjspeed/COMPARE.md` lines 41-44). The 11.3M is arc proof, not a base rate.
- **Above the 73K because:**
  - a judgment viewers hold is reversed, with a receipt;
  - the hook is new ($20);
  - there is a news peg: the episode is 2-3 days old at posting, and its Instagram reel did 7.1M in about 20 h.
- **Below the 500K bar because:**
  - it is AW's third mom telling, three weeks after the 73K;
  - the house line has been public since Nov 2024 and already ran as an 11.3M Short;
  - there is no Instagram proof for these beats.
- **5K pre-mortem:**
  - The feed shows it to the 73K's viewers, who read "mom story again" and swipe in the first 2 s, and the house is old news to Speed
    fans.
  - The comments run on the unsupported "she begged for money / demanded 10k" line, or mix it up with the Oct 2025 house-for-a-fan's-mom
    story.
- **5M pre-mortem:** the $20 → house contrast travels to non-fans, the "what about the dad" fight fills the comments, and the
  fresh-episode peg rides the 7.1M reel's audience.

---

## BACKUP 1: "Six Figures At 15 🤯": the money lane, our 950K's shape with new words (~29.3 s, in source order)
Edges were checked against P2's loudness the same way. Beats 1, 2, 3 and 5 were moved off the onsets and tails.
| # | A in-out | File in-out | Words |
|---|---|---|---|
| 1 | 2600.75-2602.95 | P2 5.33-7.56 | "About 15, I was making around six figures." (a 1.4 s pause before it in the video, see 3b above; the whole-phrase fallback is P2 1.31, "I've been dealing with money since I was 15…") |
| 2 | 2610.00-2614.62 | P2 14.60-19.22 (Aspire cuts its own B-roll of his old PC and controller setup here, at about P2 14-18 s; the out is in running speech, as "…investing. I was doing it unconsciously" runs on; the fallback out is 20.45) | "I put my money to buy in a better PC so I could stream better. I was just investing." [pass 2: "to buy a better PC"] |
| 3 | 2634.54-2636.47 | P2 39.13-41.08 | "I've only bought two cars in my whole career." |
| 4 | 2669.02-2670.72 | P2 75.03-76.73 | EMMA: "Have you bought like a house?" |
| 5 | 2679.76-2684.57 | P2 85.77-90.58 | "My first big purchase was I bought my mom a house. Then I bought my dad a car." |
| 6 | 2711.63-2716.98 | P3 (not pulled) | "It just doesn't turn me on. You know, and I'm glad it doesn't, but money does not turn me on." |
| 7 | 2736.96-2738.00 | P3 (not pulled) | "You got to watch your money." |
| 8 | 2740.96-2747.99 | P3 (not pulled) | EMMA: "Is there somebody in your life that taught that to you?" · "My mom. My mom. That's probably where I get it from." **END** [pass 2 hears a single "My mom."] |

- **Hook:** the card reads "**SIX FIGURES** AT 15", over beat 1 spoken at frame 1. That is a money claim plus an age, the 950K's open.
- **End B:** drop 6-8 and end on 5, "…my dad a car" (about 17 s).
- **Gate table (compact):**
  - Instagram first: NOT FOUND.
  - G1: PASS ("six figures" at 15; "only bought two cars").
  - G2: PARTIAL (a talking head, plus Aspire's own B-roll of his old PC setup on beat 2).
  - G3: UNKNOWN.
  - G4: PASS for the words (new on Aspire); the lane is our 950K's.
  - G5: PASS on the source.
  - Judgment: WEAK ("rich kids blow it" is implied; only the mom line reverses a shown judgment).
  - Shape: money riff, then a family receipt.
  - Why: a 15-year-old with six figures bought a PC, two cars and a house for his mom.
- **Prediction:** centre 100K, range 20K-1.2M, P(≥500K) ≈ 8 %.
  - **For:** the 950K re-telling precedent (money + age, a new hook).
  - **Against:**
    - the day-1 money clips are small: `frNopS5vqoU` "only bought TWO cars" 2,970; `fl29MOSeXcc` "Money Does Not Turn Me On" 1,261;
    - the money riff has no scene (VIRAL-BAR D);
    - no Instagram proof;
    - G2 is a talking head.

## BACKUP 2: "Speed Can't Buy Gum 💔": what fame cost him (~30.0 s to beat 5; ~35.9 s with the alt end)
File time = A − 1236.59 s, measured (two probes, both agree: no drift in P4). **Every edge was re-set from P4's own words and loudness (4 Dec 16:20).**
Each in or out now sits in a measured pause, except the two noted in the table. The re-set:
- moved beat 1's out, beat 2's in and beat 4's in off the first sound of a word;
- moved beat 2's and beat 4's outs off the tail of the last word;
- made beat 5 a whole line. "sometimes" runs straight into "At the end of the day" with no pause, so beat 5 now ends at "…just like
  everybody else."

| # | A in-out | File in-out | Words |
|---|---|---|---|
| 1 | 1242.91-1245.14 | P4 6.32-8.55 | EMMA: "Do you think that the fame cost you anything?" (opens on a question, TEARDOWN H2) [pass 2: "has cost"] |
| 2 | 1249.13-1262.33 | P4 12.54-25.74 | "You just can't do regular stuff. Like I can't even go to the deli and buy a pack of gum. I can't go to the mall and just spend time for myself. I can't go to a restaurant with my family and just relax." There are two silent pauses inside, 19.20-19.85 and 20.85-21.65; the default keeps them (they carry the weight, and a trim would be a same-camera jump cut). |
| 3 | 1326.35-1330.00 | P4 89.76-93.41 | "I could do a stream in like Indonesia and have all these people follow me." Both edges are tight. The in-edge: "I" is glued to "people," with no pause, so polish-boundaries sets it; the fallback in is 87.09, his first try, "I could do a stream, have all these people, I could…". The out-edge sits in a 40 ms dip before "speed out of our room" (words unclear); if it clicks, run to 94.64. (+ his own Indonesia crowd footage for G2, but only after a minors frame check) |
| 4 | 1331.87-1336.55 | P4 95.28-99.96 | "You go back to your hotel room and it's just me. I'm just looking at myself in the mirror like, whoa." |
| 5 | 1337.79-1344.01 | P4 101.20-107.42 | "I mean, yeah, I mean, I'm a human. It's only natural for me to feel lonely sometimes. At the end of the day, I'm just like everybody else." |
| 6 | 1370.08-1375.96 | P5 (not pulled) | "As long as I keep my family with me, that's what keeps my energy the same. That's what just keeps me sane, my family." **END** |

- **Hook:** the card reads "HE CAN'T EVEN BUY **GUM**".
- **Alt title:** "Millions Of Fans, Still Lonely 💔".
- **Default end is beat 5, "…I'm just like everybody else"** (about 30 s). Beat 6, "keeps me sane, my family", is the
  73K's soft shape and is kept as an alt only.
- **Instagram proof:** this exact beat ran on @caramelmagazineusa, `DggoVCkNdjG`: **754k views / 47.3K likes / 2.5K shares in about 9 h**.
  That puts it in the upper half of the page's recent tiles (41k-1.4m).
- **YouTube proof:**
  - day-1 clips: `DANTvdVdSgI` 6,867 (604 likes, 8.8 %); `t6LeDcCKWW4` 5,505 (6.8 %);
  - the lonely lane runs at about 0.9M: `nVq2DON5YKw` 920,727; `-MM3TgHqjzU` 925,272;
  - `CuT5-vT1bVg` "Saddest DM" 11.6M has not been checked;
  - **the 28.7M `e-DYcpaCaTA` is NOT a loneliness video.** It is his brother's "I hate you" moment, so it is proof for the LEAD.
- **Our own channel:** no earlier AW lonely Short (COMPARE.md lists 950K / 368K / 73K / 44K).
- **It is an old telling.** Emma's own question, "you have spoken about being lonely" (A 1317.27), says he has told it before. Title search
  did not find which telling.
- **The Instagram proof covers beat 2 only.** The 754k reel's caption covers the mall and the dinner with family, not the hotel room or
  the loneliness.

**Gate table (compact):**
| Gate | Result | Evidence |
|---|---|---|
| Instagram first | PASS for beat 2 only | `DggoVCkNdjG` 754k / 47.3K likes / 2.5K shares in ~9 h (the mall and dinner lines) |
| G1 Quotable image | PASS | "I can't even go to the deli and buy a pack of gum" · "back to your hotel room and it's just me … looking at myself in the mirror" |
| G2 What's on screen | PARTIAL | Studio, plus his own Indonesia crowd footage on beat 3, which needs a minors check |
| G3 Tone | UNKNOWN | Not seen or heard. P4's frames decide it |
| G4 Freshness | WARN | An old telling (Emma says so); day-1 clips 5-7K; the lonely lane runs at about 0.9M |
| G5 Facts | PASS, with his own counter-evidence | About 20 s before beat 3 he answers "is that hard?" with "It's really not hard. Cause again, it's the only thing I know" (A 1301.26), and he also says "this is what I asked for" (A 1273.74). A commenter can quote both |
| Judgment | **FAIL** | "A star with millions of fans has it all" is implied, but no real comment holding it was found. By the checklist's definition, that is a fail |
| Shape | WARN | Setup: the fame-cost question. Turn: the crowd, then the hotel room. Ending: "I'm a human … lonely". One topic, no receipt |
| His rules | PASS on paper | No minors on frame once the crowd check is done; no censor words |
| Why it's interesting enough | The most famous streamer alive can't buy a pack of gum, and goes back to an empty hotel room | |
- **Swap test** (fixed now, before the pull). BACKUP 2 takes the lead only if BOTH of these hold:
  - P4's frames show him subdued on beats 4-5, not smiling through the bit;
  - one comment read (`nVq2DON5YKw` or `-MM3TgHqjzU`) shows viewers holding the judgment it reverses.
  If either fails, the LEAD stays.
  **Result: the LEAD stays. Both conditions fail.**
  - **Frames** (`yt/P4_beats3-5_sheet.jpg`, 1 per second): he is animated and smiling on beat 3, the Indonesia crowd, with his arm flung
    wide. On beats 4-5 he talks calmly in close-up. He is not subdued.
  - **Comments** (`api/c_-MM3TgHqjzU.json`): viewers already side with him ("he's such a kind person and they treat him like shit… he's a
    person just like all of us" 6,484). No one holds the "fame = happiness" judgment that this would reverse.
- **Prediction:** centre 90K, range 20K-1M, P(≥500K) ≈ 7 %.
  - **For:** news plus raw emotion (the 368K pattern), exact-beat Instagram proof, and G2 can pass with real crowd footage.
  - **Risks:**
    - the Indonesia crowds likely include children, so the minors check may kill the crowd cutaway;
    - "can't buy gum" is a pity-the-rich beat that draws hostile comments ("damn commoners give celebrities to much power");
    - no viewer judgment was found in comments.

---

## The YouTube sections (`_Or7gHGYb9Q`, each 2 min or less): pulled 4 Dec 15:52-16:06 (machine clock)
| Pull | V window | For | Covers (A) |
|---|---|---|---|
| P1 ✅ `yt/P1_1505-1635.mkv` (80 MB) | 15:05-16:35 (90 s) | LEAD beats 1-4 | 995-1053; V − A drifts −64.6 → −63.4 inside the file |
| P2 ✅ `yt/P2_4320-4510.mkv` | 43:20-45:10 (110 s) | LEAD 5-6 (+ 3b, End B) + BACKUP 1 beats 1-5 | 2600-2688; V − A drifts +4.6 → +6.0 |
| P3 | 45:10-46:15 (65 s) | BACKUP 1 beats 6-8 | 2711-2748 |
| P4 ✅ `yt/P4_2030-2225.mkv` | 20:30-22:25 (115 s) | BACKUP 2 beats 1-5 | 1243-1342; V − A = −6.59, constant |
| (P5) | 22:35-23:00 (25 s) | BACKUP 2 alt end (beat 6) only | 1370-1376 |

**The LEAD needs P1 + P2 only, and both are on disk.** All pulls use format `625+234-4` and passed the same checks:
- ffprobe the height and audio, with start_time 0/0 after the re-encode (lab-notes 2026-11-26);
- make a silent frame sheet (`ffmpeg -an … tile`) for minors and the camera cuts;
- measure the offset with `tools/xcorr_offset.py`.

Files: `README.md` (status, provenance) · `CANDIDATES.md` (all moments, proof) · `IG-LOG.md` · `api/` · `asr/`, `asr2/` · `tools/` · `yt/` (pulls).
