# NickEh30 Part 3: "Family Friendly Nick's Final Day" (AW Short): TEXT SEQUENCE (v0.1, 3 Dec, NOT built)

> Status: research + text only. Nothing built, nothing in Premiere, nothing listened to (silence rule).
> **All quoted words and times are the CPU small.en pass** (`asr/vodtail_30300.wav.small.en.json`, word starts in
> `asr/key_words_small.txt`). **large-v3 is still owed** (commit free 6.7 GB < 10 GB; `gpu.lock` held by another session),
> so every in/out below is PROVISIONAL, ±0.3 s. The build session re-times every edge with large-v3 + the envelope.
> Times = **VOD seconds** of `v2946220229` ("FAMILY FRIENDLY GTA 6! (Final Day)", 1 Dec 2026). The video sections on disk
> start at their nominal second (xcorr against the audio tail: offset −0.015 s on all four, `tools/align_sections.py`),
> so file time = VOD second − the section's start (`clips/nickvod_2946220229_v<START>-<END>.mp4`).

## 0. What Affan asked for, and the one thing I could not find

"nick eh 30 ends gta 6 marathon short, emotional but funny, the fact he got so much attention while doing all the things no
one expected from him, include other streamer reactions on him ending it, include his actual massacre bits, keep it
sentimental."

- **No streamer reaction to the farewell itself was found.** Checked:
  - the 7-day Twitch clip lists of 13 reactor channels, by title keyword (`tw/clips7d_*.txt`). None after 1 Dec 05:58 UTC is about Nick. xQc and CaseOh returned 0 clips (listing failed), so they are unchecked;
  - YouTube search s10 (after 1 Dec 22:00 UTC): 1 hit, a 1,471-view news Short;
  - Instagram/X/TikTok (helper, `IG-LOG.md`). It found farewell posts by NEWS pages (X @scubaryan_ 6,333,219 views; IG brgaming 74.3K likes; IG livestreamtv_ 69K likes), not by streamers.

  "Not found" is not "none exist": the check is re-run before hand-off.
- **What does exist:** streamers reacting to him *finishing the game* (Joe Bart on his breakup ending; xQc on his review
  "after beating the game") and to *him* during the run (Kai Cenat's stream playing a black-and-white "terror" meme edit
  of Nick; Jason; Clix; Lacy). Those beats are captioned as what they are, never as reactions to the farewell.
- **"Ends" = ends the MARATHON, not GTA 6.** His own words at 33040-33063: "I'm still gonna play GTA... I'll probably play it
  in December again... GTA Online". The Reaper line itself says "over, for now". No card or title says he quit GTA.

## 1. The arc (all three variants)

He planned one casual day. He streamed 10-hour days for 14 days. The family-friendly Fortnite guy became the internet's
"Vice City Reaper". On the Final Day his last to-do item was a body avalanche off a mountain, and the whole truck rolled
off the mountain instead. Then he took off his game face and thanked everyone: "What a run. I didn't even expect GTA to
blow up that much." **Funny first, sentimental last.** One subject in every beat: Nick.

## 2. VARIANT A — "The final to-do list" (RECOMMENDED; ~45 s; chronological; his catchphrase twice)

Layout default (as Part 2): TOP = the game (1080x960 crop of the stream frame), BOTTOM = Nick's cam over a blurred twin,
label `NICKEH30`. On the green-screen farewell: full-height face crop. **Voice over another picture = cam cropped out**
(no lip-sync break). The "Code NickEh30" lower third and EH badge on his cam are promo frames: plate or crop in every beat.

| # | tl (s) | picture (source, VOD s) | words (Nick unless named) | in → out (VOD s, provisional) | notes |
|---|---|---|---|---|---|
| 1 | 0.00-2.05 | `v31040-31100`: the dump truck on the highway, his cam | "This is the final thing on my to-do list." | 31065.90 → 31067.95 | **Hook card on frame 1:** `FAMILY FRIENDLY GTA 6: FINAL DAY` (his own stream title, `tw/nick_vods.txt`), "FINAL DAY" coloured. Captions from frame 1 |
| 2 | 2.05-5.05 | `v31225-31290` (pull queued): the truck, his cam | "...I'm gonna collect bodies and dump them off the mountain." | 31257.90 → 31260.90 | "Because" (31257.96) may be trimmed to start on "I'm" |
| 3 | 5.05-6.40 | same | "Like a body avalanche." | 31281.10 → 31282.45 | |
| 4 | 6.40-10.50 | `v31820-31930`: Jason carries a woman over his shoulder to the truck at dusk (~31832-31840) | "Sorry ma'am, it's part of the mission. The family friendly mission." | 31833.35 → 31837.45 | the comic thesis of the whole run, in his words |
| 5 | 10.50-13.90 | same: hikers arrive; Jason sits in front of the truck while they walk past (~31912-31919) | "Just act normal." + "Don't mind me, just... inspecting." | 31897.75 → 31898.55 + 31915.65 → 31918.25 | hikers are adults at 1 fps (`frames/hikers_31885-31930_1s.jpg`); full-size check owed. The fight that follows (31920+) is NOT used |
| 6 | 13.90-17.10 | `v32210-32320`: loading bodies into the truck bed at night, Nick laughing | "I never backed down, I never gave up. I told you guys." | 32307.25 → 32310.45 | **bookend 1:** his life motto, said over the body pile |
| 7 | 17.10-22.95 | `v32860-33321`: the truck full of bodies on the summit at night, his cam grinning | "The Vice City Reaper ends his spree..." + "...now." | 32896.45 → 32901.35 + 32904.25 → 32905.20 | a 3 s pause cut out. "Vice City Reaper" is HIS word here; who coined it is unverified |
| 8 | 22.95-30.95 | same | "Let's wiggle it. Oh no no no no no!" → the truck tips and rolls down the slope → "My god..." → "It ended just like that." | 32929.65 → 32933.30 + 32938.30 → 32942.70 + 32957.35 → 32959.10 | **the payoff**: the plan fails in the funniest way. Roll on frames ~32930-32945 (`frames/vod_32885-32985_2.5s.jpg`) |
| 9 | 30.95-35.00 | green screen, full face | "Every night... I'll go through TikTok and I'll just look at all the funny memes..." | 33118.05 → 33118.95 + 33121.80 → 33124.45 | the turn to the sentimental |
| 10 | 35.00-36.55 | Kai Cenat's stream (`../aw30-gta6/nick/clips/kaicenat_318016835.mp4`): the black-and-white meme edit of Nick | Nick (voice over): "...the black and white with the terror music." | 33128.55 → 33130.10 | cam cropped; label `KAI CENAT'S STREAM`; TikTok watermark covered |
| 11 | 36.55-37.60 | same, Kai's reaction | **KAI CENAT:** "Nick, what the hell?" | kai clip 24.52 → 25.56 | **whose mic: unverified** (Kai's burned captions show it; Kai's cam is ~70 px). The 24 Nov clip, NOT a reaction to the farewell |
| 12 | 37.60-41.75 | green screen, full face | "What a run. I didn't even expect GTA to blow up that much, I'm not even gonna lie." | 33142.05 → 33146.20 | the tweet's line, verified in the VOD |
| 13 | 41.75-43.70 | same | "I was gonna stream it for a day and kind of see how it goes." | 33180.90 → 33182.85 | |
| 14 | 43.70-46.85 | same, end on his face | "Hope you guys never back down, never give up, and keep on being amazing." | 33284.95 → 33288.10 | **bookend 2.** Cut before "All right, here we go" (33288.14): the outro promo ("Never Give Up" car, Please & Thank You, CODE NICKEH30) starts ~33290 (`frames/vod_33260-33321_2fps.jpg`). His last line "see you all in the next one" (33294+) plays over that promo: NOT usable on his face |

**Defaults (A):**
- Subscribe prompts at ~13.9 s and ~30.9 s, on cuts (README § 12).
- No music bed.
- Captions: whole line, subtle rise.
- The hook card holds 0-2 s.
- If it runs long, drop beat 3 first (−1.35 s), then beat 5 (−3.4 s).
- **Proven swap for A5 (offered, not default):** the Final Day **penthouse jump**. Proof: X @419twizzz, 2 Dec, "throwing an elderly woman into spinning helicopter blades", 3.2M views (`IG-LOG.md`).
  - Sources: `clips/nick_tw_nickCrazy_1730676914.mp4` (VOD ~19177-19207, 1440p60, his own audio and cam) and `nick_tw_ggGranny_3454637627.mp4`.
  - On the frames (`frames/nickCrazy_1s.jpg`, `frames/ggGranny_1s.jpg`): Jason carries a woman in a sun hat to the balcony rail ("I gotta see... it's not throwing... screw it, I'm doing it"), goes over the rail himself, and falls past the tower to a pool where a helicopter sits; then "wasted", with Nick crying with laughter: "We did it. I don't care."
  - **What the frames do NOT show:** the woman going into the blades. Say only what is seen; no caption claims the blades.
  - "Wasted" shows a red-tinted body in the pool (mild; frame-by-frame check owed).
  - It happened at ~5:20 into the stream, before the to-do list. Used in A, it breaks the timeline, so it sits before A1 as a "that morning" beat, or not at all.

## 3. VARIANT B — "The Reaper cold open" (~44 s; attention-led; the most reactor beats)

1. **0-5.85** — Beat A7 as a cold open: "The Vice City Reaper ends his spree... now." Card: `FAMILY FRIENDLY GTA 6: FINAL DAY`.
2. **5.85-7.80** — Green screen: "I was gonna stream it for a day and kind of see how it goes." (33180.90-33182.85)
3. **7.80-12.30** — Voice over a Final Day massacre montage, cam cropped: "We've been streaming 10 hour streams every single day for, what, 14 days in a row now." (33099.65-33104.10). Montage, ~1.5 s each:
   - the penthouse jump into the helicopter pool, "wasted" (`clips/nick_tw_nickCrazy_1730676914.mp4` ~18-24 + `nick_tw_ggGranny` 0-6, 1440p60; X 3.2M);
   - the buggy ramming a man off a lookout (`clips/nick_tw_execMethod_2607255472.mp4` ~3-6);
   - the dump truck on the highway (A1).
4. **12.30-21.80** — The attention, every voice captioned as what it is.
   - (a) Kai Cenat's stream (A10-A11): "...the black and white with the terror music" → KAI: "Nick, what the hell?"
   - (b) **JOE BART on his ENDING** (`clips/yt/dGlkFgwdCCk.mp4` = a JOE CLIPPER Short, 769,093; the LOCATOR only): "I watched Nick Eh 30's relationship ending... he never cared about the relationship in the game... and I'm like, damn, that's sad." (small.en 0.00-13.44, trimmed to ~4.5 s).
     - Joe's line carries an f-word at ~4.06-7.40 ("such a f*cking bad relationship"): cut it out, or bleep it with `F*CK` in the caption.
     - The cut must come from Joe's own VOD/clip (`joe_bartolozzi`, around 30 Nov-1 Dec; not yet located), never the clipper's Short (its burned captions and zoom).
   - (c) Nick's answer from that same Short's B&W insert = his own stream: "You know what? I got family friendly... I don't got time for this. Let's continue." (small.en 26.80-33.32). Locate it in Nick's Day-12/13 VOD, not in the clipper's copy.
   - (d) Optional, the only voice found that reacts to the ENDING of the marathon: **DENNY** (YouTube commentator, not a streamer; `clips/yt/wSpcgCERXqA.mp4`, 27,228 views): "Nick Eh 30 made his entire career off playing Fortnite, but his biggest moments now in his career and the most viral ones are him playing GTA 6." (small.en 12.64-20.82; ~5 s once trimmed). Default: OUT. It is narration over Nick, the role Part 2 rejected for WestJett. In only if Affan wants a voice that literally reacts to the end.
   - Pending for B: xQc on his review (`YoHV-7HrcfY`, 57,601) and Jason (`Qi_Bn9NitAY`, 573,871). Both are in pull queue 2: frames, words and whose-mic are not yet checked.
5. **20.50-25.00** — Receipt: his own stats screen, Final Day (`clips/nick_tw_stats_2240643153.mp4`, 2560x1440): "Civilians killed: 523" (14.17-~16.0) → "People on Twitter saying I got 500,000 kills." (20.71-~23.4). "That's not a lot" is NOT used: its referent is unconfirmed.
6. **25.00-33.00** — Beat A8 (wiggle → the roll → "It ended just like that.")
7. **33.00-44.00** — Beats A12 + A14 (with A6 "I never backed down, I never gave up" before A12 as the bookend, if time allows).

## 4. VARIANT C — "His own top pick" (~42 s; NO reactor beat; pure Nick)

1. **0-4.30** — Final Day, his cam, reading chat: "What family friendly rampage has been most memorable?" (31072.05-31074.00) → "When we were throwing bodies off the top of the hotel." (31074.75-31076.40).
   - Picture: the Final Day penthouse moment (`nick_tw_nickCrazy_1730676914.mp4`: Jason carries a woman to the rail, goes over himself, falls to the helicopter pool, "wasted"; X proof 3.2M). The same building is in "I can't believe we just did that... that took so long" (`nick_tw_ggGranny`).
   - Card: `FAMILY FRIENDLY GTA 6: FINAL DAY`.
   - **Open:** whether his "hotel" means this building, or the 24 Nov rooftop throw Part 1 used (Jynxzi's stream), is unverified. The picture must stay a different shot from Part 1's.
2. **4.30-7.20** — "...the animation and the screaming was great." (31078.30-31081.20)
3. **7.20-31.0** — Beats A1-A8, minus A5 if long.
4. **31.0-42.0** — Beats A12 → A13 → A14.

## 5. Variants compared

| | A (recommended) | B | C |
|---|---|---|---|
| Hook | his own line + his title "FINAL DAY": clear premise, a question ("will he?") | the strongest single line, but "Vice City Reaper" needs context to land | a chat question + his answer: intimate, but slower |
| Funny | 6 beats, one story with a payoff (the truck rolls) | montage + receipt: more bits, less story | same story as A |
| Sentimental | the farewell + catchphrase bookend (said over a body pile, then to his fans) | "one day → 14 days" is the clearest "attention" frame | ends like A |
| Streamer reactions | 1 (Kai, the meme he talks about) | 2-3 (Kai + Joe/xQc on his ending): closest to the ask | 0 |
| Fresh vs Parts 1-2 | all Final Day + Kai (unused in Parts 1-2) | same, plus the stats (fresh) | the "hotel" callback is the only overlap risk |
| Risk | Kai's mic unverified; payoff picture is dark (night) | the reaction pulls are still pending; the most cuts | no reactor beat = misses part of the ask |

## 6. Gate statements (PITCH-CHECKLIST § 0), for Variant A

| Gate | Result | Evidence |
|---|---|---|
| G1 Quotable image | PASS | "I'm gonna collect bodies and dump them off the mountain... like a body avalanche" (31258-31282); "Sorry ma'am, it's part of the mission, the family friendly mission" (31833) |
| G2 What's on screen | PASS | the act itself, on his stream: bodies carried to the truck (`frames/vod_31820_4s.jpg`), the truck rolling off the summit (`frames/vod_32885-32985_2.5s.jpg`), his face for the farewell (`frames/vod_33260-33321_2fps.jpg`) |
| G3 Tone | PASS | he is crying with laughter through the finale, then plain and warm on the green screen; no chat-show laugh |
| G4 Freshness | PASS for the finale, ENTRY TAX for the farewell | dump-truck lane: Shorts under 2K (`api/s06_dumptruck.json`). The farewell is already a 333,998 narrator Short (`uslwUkEiJdk`, Ben Esherick) plus Denny 27,228, GTA Chaos Daily 35,198 and IG brgaming 74.3K likes. **Our join** (the to-do list → the truck rolls → "what a run" → his motto twice) was not found as a Short |
| G5 Facts | PASS, words provisional | the farewell is on his own VOD (`v2946220229`, Final Day, 1 Dec); "14 days" is his own words; "ends" = ends the marathon (he will play GTA again, 33040-33063). Words are small.en until large-v3 |
| Judgment | PASS | the viewer's judgment, in real comments: "Stopping before all his PG Sponsors leave him😂" (IG brgaming, 1,687 likes); "They call him the vice city butcher" (IG, 61,178 likes); "how's his stream title still, FAMILY FRIENDLY GTA" (IG, 841). Reversed in his own voice: the "Reaper" thanks everyone and signs off with "never back down, never give up" |
| Shape | F-frame not checked | one subject, one day, a setup (his to-do list) and a payoff (it fails, then he thanks everyone). Flagged like Part 1: not matched against F1-F7 |
| Source quality | PASS with notes | VOD 1080p60 (the Twitch max for this VOD); clips 1440p60. LUFS by window: A1 −18.4, A4 −19.4, A5 −21.6, A6 −22.2, A7 −15.7, A8 −18.0, A9-10 −21.5, A12-13 −19.6, A14 −19.7, Kai −16.7 (TikTok audio under him), Joe −23.7. No music under his voice in the VOD windows, by measurement only (nothing heard). Minors: none seen at 1 fps in the A5 hikers (adults); full-size check owed. The anchor test was NOT run |
| Proof | PASS for the topic, thin per beat | X @scubaryan_ farewell 6,333,219 views / 101,287 likes; X @ayeejuju "will go down in history" 524,806; YouTube farewell narrator 333,998; IG farewell 74.3K + 69K likes. The finale beat itself: unproven (no Short over 2K found) |
| His rules | PASS | no music bed; two subtle subscribe prompts; streamer face cams labelled, never blurred; no chat on Nick's own layout; no censor words in A (Joe's f-word only in B); time words match a 3-4 Dec post ("Final Day" = 1 Dec, his title) |
| **Why it's interesting** | — | The family-friendly Fortnite guy spent his last GTA day trying to dump a truck of bodies off a mountain, the whole truck rolled off instead, and then he thanked his fans like a proud dad |

## 7. Prediction (locked) + title

- **Anchors (file numbers only):**
  - Part 1, 82,785 (the hub's 30 Nov count);
  - Part 2's own lock, centre 75K;
  - the farewell lane's best Short, 333,998 (`api/v04_1.json`);
  - AW's own sentimental precedent, "Saying Goodbye To GTA 5", 368,639.
- **Lock (Variant A):** centre 70K, range 20K-300K, **P(≥ 500K) ≈ 5 %**.
  - Why not higher: the farewell is 2 days old and already covered (333,998).
  - Why not lower: our finale is fresh, and the farewell topic proved itself at 6.3M on X.
- **5K pre-mortem:** posted after the news cycle (4 Dec+), the hook reads as another "Nick is evil" clip, and the dark night picture loses the swipe.
- **5M pre-mortem:** the truck roll lands as the funniest fail of the run, and the motto bookend gets shared as "end of an era".
- **Title (≤ 5 words, default):** **Family Friendly Nick's Final Day** (5 words, 32 characters). Runner-up: "The Vice City Reaper Retires", rejected because he is not retiring from GTA ("over, for now").

## 8. Open before the build (provisional)

- large-v3 on every quoted line, plus a whose-mic check on Kai's line. Joe's line is his own stream (one voice) but is still to be checked.
- Full-size frame checks: hikers (A5); the roll (A8); the GG Granny pool (gore: a red body in the water under "wasted").
- Pulls: `v31225-31290` (A2-A3), the reactor locators (queue 2), the two big since-2-Dec Shorts (queue 3), the VOD-list refresh (no GTA stream after the Final Day).
