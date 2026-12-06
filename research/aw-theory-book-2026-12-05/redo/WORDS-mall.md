# WORDS-mall: two-reading check of the "mall / everybody else" spans (Speed on Aspire, Michael in Private Home Movies)

Written 5 Dec 2026. Read-only work. This is the only file written in the repo; scratch files (scripts, a silent ffmpeg audio extract of the Short, notes) are in the session temp folder. No web, no playback, no ASR run. All times below are copied or computed from the files named. Where I computed something myself (a shift, a gap, a waveform match) it says so.

## Summary (12 lines)
1. **Speed, P4: both readings have "everybody else" at the end of span 5.** A (WhisperX medium.en) 106.68-107.36, B (WhisperX multilingual medium) 106.66-107.36; the phrase comes again at A 109.59-110.27 / B 109.58-110.26 ("I feel regular emotions just like everybody else"). Both have "mall" (A 18.36-18.68, B 18.35-18.69), "deli" (A 15.84-16.06, B 15.85-16.13) and "gum" (A 16.86-17.10, B 16.87-17.09). A third reading C (the P4 file's own audio) agrees on all of them.
2. **Speed, A vs B differ in only three places across the five spans:** span 1 A "the famous cost you" vs B "the fame has cost you" (C agrees with A); span 3 last word "room." starts 94.19 (A) vs 94.31 (B); punctuation only elsewhere. C drops "Like" in span 2 and "You know what" at the start of span 5. Silences over 0.35 s match between A and B within 0.02 s; the longest in span 2 are 20.70-21.74 (1.04 s) and 19.08-20.00 (0.92 s).
3. **PHM readings: no second WORD-level reading exists.** R1 = `asr_PHM.json` (faster-whisper large-v3, word level). R2 = a quick faster-whisper small.en segment scan (`projects/mj-showed-his-mother/win/scan_one.py:7`, "keyword hunting only, NOT edge timing"; `notes/asr_extract.txt` is a text copy, 55 lines compared, 0 mismatches). R4 = the same speech in another upload ("Reveals the REAL Price Of Fame", same small.en scan, text only, its own time base). R3 = a large-v3 re-run that starts at 1490.0.
4. **PHM answers.** "be like everybody else": yes in R1 (1303.34-1304.70), R2 and R4. "supermarket": yes in all three (R1 1301.44-1301.90 plus a stray "market" 1301.90-1302.14). "mall": yes in all three (R1 1336.62, 1340.70). **"30 years": ONE reading only** (R1 1489.42-1490.12). R2 reads that stretch as a different sentence, R3 starts at 1490.0, and R4 does not contain the passage.
5. **PHM differences:** "go **in** a supermarket" (R1, large-v3) vs "go **on** a supermarket" (R2 and R4, both small.en; a model split, not a hearing); "**I had** my cousins" (R1 and R4) vs "**And** my cousins" (R2); R1 "one of the, one of my interviews" vs "one of my interviews"; R1 "real world **or** what it's really like" vs R2 "real world, what it's really like"; R1 1485.4-1490.1 "Why me? This is my first shopping experience in 30 years." vs R2 1482.7-1490.3 "We're just like being a Disneyland live team because I got to do something that I usually" (no match).
6. **PHM context 1270-1505 (what the text shows; speaker is not marked in the files):** no year, no name for the friend ("a good friend of mine who owns this mall"), no narrator-style line; the only place named is Disneyland (R1 1495.24-1495.60) besides "this mall". A Florida mall and a Publix are only in two web pages quoted at `notes/PITCH-FACTS.md:39`, not in any transcript.
7. **Own-channel repeat: our Short "Michael Jackson's Daughter Had NO Idea How Famous He Was" (N8t8ur5m88k, 15 Aug 2026, 32 s, 566,356 views, `tables/aw.tsv:75`) ALREADY used the supermarket line.** No job folder, cut sheet or EDL on disk (`research/aw-mj-2026-11-27/work/controls.md:51`). File-backed: controls.md:52-56 and its contact sheet (burned captions "IT'S MY DREAM ... AND JUST SHOP / AND PUT THINGS / IN A BASKET / BECAUSE I CAN'T DO IT", no "be like everybody else"). **My own waveform measurement (not copied from a file):** Short 22.8-28.5 s = PHM about 1299.8-1303.4, 1304.7-1305.9, 1306.3-1307.1; nothing else in the Short matches PHM 1270-1510.
8. **No posted Short is on record using the mall, cousins, "30 years" or Disneyland spans** (searched `projects/`, `presets/`, `handoff/` and `research/` to completion). Limit: a Short with no job folder shows only what notes say, so "not used" means "not on record".
9. **Speed Short "Why Speed Left His Mom's House" (jXnd11_ZB_8, 5 Dec 2026, 33 s, `tables/aw.tsv:3`):** no file ties the id to a build (`redo/BANK-speed.md:14`, `redo/VERDICTS.md:172`: "unclear"). The matching build `projects/speed-bought-mom-a-house/` (32.82 s) used Aspire P1 and P2 plus a 2022 fireworks stream (`build/make_timeline.py:32-40`, spans in Part 3c). **None of the five P4 spans (episode 1242.59-1345.09) are in it**, and no file in that project reads from the Aspire P4 file. The "P4" key in `build/make_timeline2.py:29` is a different video (`auSbPov16vA_win24.mp4`).
10. **Instagram, reel `DggoVCkNdjG` (@caramelmagazineusa):** `IG-LOG.md:20` "47.3K / 837 / 1.3K / 2.5K in ~8 h" (likes / comments / reposts / shares, format at `IG-LOG.md:3`), row stamped 16:33; `IG-LOG.md:21` "754k in ~9 h" views, row stamped 16:52. Stamps are PKT estimates (`IG-LOG.md:2`).
11. **Episode time to P4 file time:** `SEQUENCES.md:233` "File time = A − 1236.59 s, measured (two probes, both agree: no drift in P4)"; also `SEQUENCES.md:303`. I re-checked on the word files: 110 matching words give 1236.6 s, the next best offset has 3.
12. **Needs an ear before any line is locked:** "30 years" (one reading), "in" vs "on", "I had" vs "And my cousins", span 1 "famous" vs "fame has". Word edges from different models and audio can differ by 0.1 s or more.

---

# Part 1. Speed (IShowSpeed) on Aspire, file `research/aw-speed-2026-12-04/yt/P4_2030-2225.mkv`

## The readings
All three are WhisperX word-level files in `research/aw-speed-2026-12-04/`. Times below are P4 FILE time. The A and B files are in EPISODE time, so I subtracted 1236.59 (SEQUENCES.md:233; my arithmetic, shown to 0.01 s).

| Label | File | Model | Audio it read | Source of the model name |
|---|---|---|---|---|
| **A** | `asr/aspire_speed.wav.words.json` (12,644 words, offset 0.0) | WhisperX **medium.en**, GPU | the whole podcast audio | `tools/asr_run.sh:2` and `tools/asr_words.py:6`; `SEQUENCES.md:14` |
| **B** | `asr2/lonely_1235.wav.words.json` (499 words, offset 1235.0) | WhisperX **multilingual medium**, GPU | a 1235-1385 s slice of the podcast audio | `tools/asr_run2.sh:2` and `tools/asr_words_x.py:6`; `SEQUENCES.md:15` |
| **C** (bonus) | `yt/P4.wav.words.json` (387 words, offset 0.0) | multilingual medium per `SEQUENCES.md:16` (the file itself does not say) | the P4 video file's own audio | `SEQUENCES.md:16`, `yt/P4_asr.log` shows only the run |

A and B are the two independent readings you asked for (different model, different audio slice). C is a third check on the video's own audio. The span rule: a word is in a span if its start is from 0.05 s before the span start to the span end. "time differs" means start or end differs by more than 0.10 s; "punct/case only" means the same word with different punctuation or capital.

## Key words, with source lines
- "deli": A `aspire_speed.wav.words.json:20111` (episode 1252.43, P4 15.84-16.06); B `lonely_1235.wav.words.json:291` (1252.436, P4 15.85-16.13).
- "gum.": A `...:20141` (P4 16.86-17.10); B `...:321` (P4 16.87-17.09).
- "mall": A `...:20171` (P4 18.36-18.68); B `...:351` (P4 18.35-18.69).
- "everybody else" ending span 5: A `...:21731` / `21736` (episode 1343.27 / 1343.77, P4 106.68-107.36); B `...:1906` / `1911` (P4 106.66-107.36).
- Do BOTH readings have "everybody else" at the end of the last span? **Yes.** Span 5 is 100.5-108.5; the words end at 107.36, then a 0.54 s silence (107.36-107.90) before "I feel regular", which the span edge cuts through at 108.5.
- Both have "mall"? **Yes.** Both have "deli" and "gum"? **Yes**, same words in A, B and C.

## Differences between A and B (every flagged line, five spans)
| Span | Difference |
|---|---|
| 1 (6.0-9.0) | A (and C): "do you think that **the famous cost** you anything". B: "do you think that **the fame has cost** you anything" (B has an extra word "has" 7.44-7.58). Hear this one. SEQUENCES.md:242 already notes "[pass 2: has cost]". |
| 2 (12.0-26.5) | Punctuation only ("Like" vs "Like,"). No word differs. C has no "Like" at all, and puts the 0.58 s pause between "go" and "to" (15.04-15.62) where A and B put it between "to" and "the" (A 15.08-15.62, B 15.09-15.63); same pause, different word boundary. |
| 3 (86.5-94.9) | "me." vs "me," and "Speed" vs "speed" (punctuation, case). "room." starts 94.19 in A and 94.31 in B (0.12 s). C "our" 94.10-94.28. |
| 4 (95.0-100.5) | "whoa." vs "whoa," only. |
| 5 (100.5-108.5) | "Yeah." vs "Yeah," only. C starts "I mean, yeah" and has NO "You know what" before it (A and B have it at 101.27-101.53). |

Silences longer than 0.35 s inside each span are listed under each span table below (A, B and C each), taken from the word times (gap between one word's end and the next word's start).

## Tables, word by word
Each span: the text of A, B and C, then A against B and A against C word by word.

#### S1 Emma question: P4 6.0-9.0

A text: creator. Do you think that the famous cost you anything? Because obviously you've

B text: creator. Do you think that the fame has cost you anything? Because obviously you've

C text: creator. Do you think that the famous cost you anything? Because obviously you've


A (medium.en) vs B: word | A start-end | B start-end | flag

| A word | A start-end | B word | B start-end | flag |
|---|---|---|---|---|
| creator. | 6.13-6.39 | creator. | 6.13-6.37 |  |
| Do | 6.41-6.45 | Do | 6.39-6.45 |  |
| you | 6.47-6.57 | you | 6.47-6.57 |  |
| think | 6.61-6.79 | think | 6.61-6.77 |  |
| that | 6.81-6.95 | that | 6.81-6.93 |  |
| the | 6.99-7.09 | the | 6.97-7.07 |  |
| famous | 7.17-7.57 | fame | 7.15-7.42 | WORD DIFFERS |
|  |  | has | 7.44-7.58 | ONLY IN B |
| cost | 7.65-7.95 | cost | 7.65-7.96 |  |
| you | 8.01-8.13 | you | 8.02-8.14 |  |
| anything? | 8.17-8.53 | anything? | 8.18-8.50 |  |
| Because | 8.55-8.69 | Because | 8.52-8.70 |  |
| obviously | 8.71-8.97 | obviously | 8.72-8.98 |  |
| you've | 8.99-9.13 | you've | 9.00-9.14 |  |

A (medium.en) vs C: word | A start-end | C start-end | flag

| A word | A start-end | C word | C start-end | flag |
|---|---|---|---|---|
| creator. | 6.13-6.39 | creator. | 6.12-6.38 |  |
| Do | 6.41-6.45 | Do | 6.40-6.44 |  |
| you | 6.47-6.57 | you | 6.48-6.56 |  |
| think | 6.61-6.79 | think | 6.60-6.78 |  |
| that | 6.81-6.95 | that | 6.80-6.94 |  |
| the | 6.99-7.09 | the | 6.98-7.08 |  |
| famous | 7.17-7.57 | famous | 7.16-7.56 |  |
| cost | 7.65-7.95 | cost | 7.64-7.96 |  |
| you | 8.01-8.13 | you | 8.00-8.12 |  |
| anything? | 8.17-8.53 | anything? | 8.18-8.50 |  |
| Because | 8.55-8.69 | Because | 8.52-8.68 |  |
| obviously | 8.71-8.97 | obviously | 8.70-8.98 |  |
| you've | 8.99-9.13 | you've | 9.00-9.12 |  |

Silences > 0.35 s in A: none

Silences > 0.35 s in B: none

Silences > 0.35 s in C: none

#### S2 regular stuff: P4 12.0-26.5

A text: You just can't do regular stuff. Like I can't even go to the deli and buy a pack of gum. I can't go to the mall and just spend time for myself. I can't go to a restaurant with my family and just relax. You know,

B text: You just can't do regular stuff. Like, I can't even go to the deli and buy a pack of gum. I can't go to the mall and just spend time for myself. I can't go to a restaurant with my family and just relax. You know,

C text: You just can't do regular stuff. I can't even go to the deli and buy a pack of gum. I can't go to the mall and just spend time for myself. I can't go to a restaurant with my family and just relax.


A (medium.en) vs B: word | A start-end | B start-end | flag

| A word | A start-end | B word | B start-end | flag |
|---|---|---|---|---|
| You | 12.60-12.70 | You | 12.62-12.71 |  |
| just | 12.72-12.80 | just | 12.73-12.81 |  |
| can't | 12.82-12.98 | can't | 12.83-12.99 |  |
| do | 13.02-13.10 | do | 13.01-13.11 |  |
| regular | 13.16-13.44 | regular | 13.17-13.45 |  |
| stuff. | 13.48-13.80 | stuff. | 13.49-13.81 |  |
| Like | 13.86-14.06 | Like, | 13.87-14.07 | punct/case only |
| I | 14.22-14.28 | I | 14.23-14.29 |  |
| can't | 14.32-14.50 | can't | 14.31-14.51 |  |
| even | 14.54-14.70 | even | 14.55-14.71 |  |
| go | 14.76-15.02 | go | 14.75-15.03 |  |
| to | 15.04-15.08 | to | 15.05-15.09 |  |
| the | 15.62-15.80 | the | 15.63-15.81 |  |
| deli | 15.84-16.06 | deli | 15.85-16.13 |  |
| and | 16.12-16.24 | and | 16.15-16.25 |  |
| buy | 16.28-16.46 | buy | 16.29-16.47 |  |
| a | 16.50-16.54 | a | 16.51-16.55 |  |
| pack | 16.58-16.76 | pack | 16.57-16.77 |  |
| of | 16.80-16.84 | of | 16.79-16.85 |  |
| gum. | 16.86-17.10 | gum. | 16.87-17.09 |  |
| I | 17.68-17.74 | I | 17.69-17.73 |  |
| can't | 17.76-17.94 | can't | 17.77-17.95 |  |
| go | 17.98-18.10 | go | 17.99-18.11 |  |
| to | 18.14-18.24 | to | 18.15-18.23 |  |
| the | 18.26-18.32 | the | 18.25-18.33 |  |
| mall | 18.36-18.68 | mall | 18.35-18.69 |  |
| and | 18.74-18.82 | and | 18.75-18.81 |  |
| just | 18.84-19.08 | just | 18.85-19.09 |  |
| spend | 20.00-20.28 | spend | 20.01-20.27 |  |
| time | 20.32-20.70 | time | 20.31-20.71 |  |
| for | 21.74-21.84 | for | 21.75-21.83 |  |
| myself. | 21.86-22.32 | myself. | 21.87-22.31 |  |
| I | 22.46-22.50 | I | 22.47-22.51 |  |
| can't | 22.54-22.78 | can't | 22.55-22.77 |  |
| go | 22.82-22.94 | go | 22.83-22.95 |  |
| to | 22.98-23.08 | to | 22.99-23.09 |  |
| a | 23.10-23.12 | a | 23.11-23.13 |  |
| restaurant | 23.18-23.54 | restaurant | 23.19-23.55 |  |
| with | 23.58-23.68 | with | 23.57-23.69 |  |
| my | 23.74-23.90 | my | 23.75-23.89 |  |
| family | 23.96-24.32 | family | 23.97-24.31 |  |
| and | 24.34-24.40 | and | 24.35-24.41 |  |
| just | 24.42-24.62 | just | 24.43-24.63 |  |
| relax. | 25.14-25.58 | relax. | 25.15-25.57 |  |
| You | 26.31-26.38 | You | 26.31-26.39 |  |
| know, | 26.40-26.53 | know, | 26.41-26.53 |  |

A (medium.en) vs C: word | A start-end | C start-end | flag

| A word | A start-end | C word | C start-end | flag |
|---|---|---|---|---|
| You | 12.60-12.70 | You | 12.58-12.66 |  |
| just | 12.72-12.80 | just | 12.68-12.80 |  |
| can't | 12.82-12.98 | can't | 12.82-13.00 |  |
| do | 13.02-13.10 | do | 13.02-13.12 |  |
| regular | 13.16-13.44 | regular | 13.18-13.46 |  |
| stuff. | 13.48-13.80 | stuff. | 13.48-14.08 | time differs >0.10 s |
| Like | 13.86-14.06 |  |  | ONLY IN A |
| I | 14.22-14.28 | I | 14.24-14.28 |  |
| can't | 14.32-14.50 | can't | 14.32-14.52 |  |
| even | 14.54-14.70 | even | 14.54-14.70 |  |
| go | 14.76-15.02 | go | 14.76-15.04 |  |
| to | 15.04-15.08 | to | 15.62-15.74 | time differs >0.10 s |
| the | 15.62-15.80 | the | 15.76-15.82 | time differs >0.10 s |
| deli | 15.84-16.06 | deli | 15.86-16.06 |  |
| and | 16.12-16.24 | and | 16.14-16.24 |  |
| buy | 16.28-16.46 | buy | 16.28-16.46 |  |
| a | 16.50-16.54 | a | 16.50-16.54 |  |
| pack | 16.58-16.76 | pack | 16.58-16.76 |  |
| of | 16.80-16.84 | of | 16.80-16.86 |  |
| gum. | 16.86-17.10 | gum. | 16.88-17.10 |  |
| I | 17.68-17.74 | I | 17.68-17.74 |  |
| can't | 17.76-17.94 | can't | 17.78-17.96 |  |
| go | 17.98-18.10 | go | 17.98-18.10 |  |
| to | 18.14-18.24 | to | 18.16-18.24 |  |
| the | 18.26-18.32 | the | 18.26-18.34 |  |
| mall | 18.36-18.68 | mall | 18.36-18.68 |  |
| and | 18.74-18.82 | and | 18.75-18.82 |  |
| just | 18.84-19.08 | just | 18.84-19.09 |  |
| spend | 20.00-20.28 | spend | 20.03-20.29 |  |
| time | 20.32-20.70 | time | 20.33-20.69 |  |
| for | 21.74-21.84 | for | 21.75-21.85 |  |
| myself. | 21.86-22.32 | myself. | 21.89-22.33 |  |
| I | 22.46-22.50 | I | 22.47-22.51 |  |
| can't | 22.54-22.78 | can't | 22.55-22.79 |  |
| go | 22.82-22.94 | go | 22.83-22.97 |  |
| to | 22.98-23.08 | to | 23.01-23.11 |  |
| a | 23.10-23.12 | a | 23.13-23.15 |  |
| restaurant | 23.18-23.54 | restaurant | 23.21-23.57 |  |
| with | 23.58-23.68 | with | 23.59-23.71 |  |
| my | 23.74-23.90 | my | 23.75-23.91 |  |
| family | 23.96-24.32 | family | 23.97-24.33 |  |
| and | 24.34-24.40 | and | 24.37-24.43 |  |
| just | 24.42-24.62 | just | 24.45-24.63 |  |
| relax. | 25.14-25.58 | relax. | 25.17-26.53 | time differs >0.10 s |
| You | 26.31-26.38 |  |  | ONLY IN A |
| know, | 26.40-26.53 |  |  | ONLY IN A |

Silences > 0.35 s in A: 15.08-15.62 (0.54 s, between "to" and "the"); 17.10-17.68 (0.58 s, between "gum." and "I"); 19.08-20.00 (0.92 s, between "just" and "spend"); 20.70-21.74 (1.04 s, between "time" and "for"); 24.62-25.14 (0.52 s, between "just" and "relax."); 25.58-26.31 (0.73 s, between "relax." and "You")

Silences > 0.35 s in B: 15.09-15.63 (0.54 s, between "to" and "the"); 17.09-17.69 (0.60 s, between "gum." and "I"); 19.09-20.01 (0.92 s, between "just" and "spend"); 20.71-21.75 (1.04 s, between "time" and "for"); 24.63-25.15 (0.52 s, between "just" and "relax."); 25.57-26.31 (0.74 s, between "relax." and "You")

Silences > 0.35 s in C: 15.04-15.62 (0.58 s, between "go" and "to"); 17.10-17.68 (0.58 s, between "gum." and "I"); 19.09-20.03 (0.94 s, between "just" and "spend"); 20.69-21.75 (1.06 s, between "time" and "for"); 24.63-25.17 (0.54 s, between "just" and "relax.")

#### S3 Indonesia: P4 86.5-94.9

A text: Like, yeah, I could do a stream, have all these people, I could do a stream in like Indonesia and have all these people follow me. Speed out of our room.

B text: Like, yeah, I could do a stream, have all these people, I could do a stream in like Indonesia and have all these people follow me, speed out of our room.

C text: Like, yeah, I could do a stream, have all these people, I could do a stream in, like, Indonesia and have all these people follow me, speed out of our room.


A (medium.en) vs B: word | A start-end | B start-end | flag

| A word | A start-end | B word | B start-end | flag |
|---|---|---|---|---|
| Like, | 86.73-86.89 | Like, | 86.73-86.89 |  |
| yeah, | 86.91-87.09 | yeah, | 86.91-87.09 |  |
| I | 87.13-87.19 | I | 87.13-87.19 |  |
| could | 87.21-87.35 | could | 87.21-87.35 |  |
| do | 87.39-87.51 | do | 87.37-87.51 |  |
| a | 87.55-87.61 | a | 87.55-87.61 |  |
| stream, | 87.65-88.19 | stream, | 87.65-88.19 |  |
| have | 88.75-88.87 | have | 88.73-88.87 |  |
| all | 88.99-89.15 | all | 88.99-89.15 |  |
| these | 89.19-89.35 | these | 89.19-89.35 |  |
| people, | 89.41-89.77 | people, | 89.41-89.77 |  |
| I | 89.79-89.81 | I | 89.79-89.81 |  |
| could | 90.41-90.53 | could | 90.41-90.51 |  |
| do | 90.55-90.63 | do | 90.53-90.63 |  |
| a | 90.65-90.69 | a | 90.65-90.69 |  |
| stream | 90.71-90.93 | stream | 90.71-90.93 |  |
| in | 90.97-91.05 | in | 90.95-91.05 |  |
| like | 91.07-91.21 | like | 91.07-91.21 |  |
| Indonesia | 91.27-91.75 | Indonesia | 91.27-91.75 |  |
| and | 91.79-91.85 | and | 91.79-91.85 |  |
| have | 91.89-91.99 | have | 91.89-91.99 |  |
| all | 92.07-92.23 | all | 92.07-92.23 |  |
| these | 92.27-92.43 | these | 92.27-92.43 |  |
| people | 92.47-92.73 | people | 92.47-92.73 |  |
| follow | 92.81-93.19 | follow | 92.79-93.17 |  |
| me. | 93.21-93.37 | me, | 93.21-93.35 | punct/case only |
| Speed | 93.39-93.73 | speed | 93.39-93.73 | punct/case only |
| out | 93.83-93.95 | out | 93.83-93.93 |  |
| of | 93.97-94.03 | of | 93.97-94.03 |  |
| our | 94.09-94.17 | our | 94.09-94.17 |  |
| room. | 94.19-94.61 | room. | 94.31-94.61 | time differs >0.10 s |

A (medium.en) vs C: word | A start-end | C start-end | flag

| A word | A start-end | C word | C start-end | flag |
|---|---|---|---|---|
| Like, | 86.73-86.89 | Like, | 86.71-86.89 |  |
| yeah, | 86.91-87.09 | yeah, | 86.91-87.07 |  |
| I | 87.13-87.19 | I | 87.11-87.17 |  |
| could | 87.21-87.35 | could | 87.21-87.35 |  |
| do | 87.39-87.51 | do | 87.37-87.51 |  |
| a | 87.55-87.61 | a | 87.55-87.59 |  |
| stream, | 87.65-88.19 | stream, | 87.65-88.19 |  |
| have | 88.75-88.87 | have | 88.73-88.87 |  |
| all | 88.99-89.15 | all | 88.99-89.13 |  |
| these | 89.19-89.35 | these | 89.17-89.35 |  |
| people, | 89.41-89.77 | people, | 89.41-89.75 |  |
| I | 89.79-89.81 | I | 89.77-89.79 |  |
| could | 90.41-90.53 | could | 90.41-90.51 |  |
| do | 90.55-90.63 | do | 90.53-90.61 |  |
| a | 90.65-90.69 | a | 90.65-90.67 |  |
| stream | 90.71-90.93 | stream | 90.71-90.93 |  |
| in | 90.97-91.05 | in, | 90.95-91.05 | punct/case only |
| like | 91.07-91.21 | like, | 91.07-91.19 | punct/case only |
| Indonesia | 91.27-91.75 | Indonesia | 91.27-91.73 |  |
| and | 91.79-91.85 | and | 91.80-91.86 |  |
| have | 91.89-91.99 | have | 91.89-92.00 |  |
| all | 92.07-92.23 | all | 92.08-92.22 |  |
| these | 92.27-92.43 | these | 92.25-92.44 |  |
| people | 92.47-92.73 | people | 92.47-92.73 |  |
| follow | 92.81-93.19 | follow | 92.80-93.18 |  |
| me. | 93.21-93.37 | me, | 93.20-93.38 | punct/case only |
| Speed | 93.39-93.73 | speed | 93.40-93.74 | punct/case only |
| out | 93.83-93.95 | out | 93.84-93.94 |  |
| of | 93.97-94.03 | of | 93.98-94.02 |  |
| our | 94.09-94.17 | our | 94.10-94.28 | time differs >0.10 s |
| room. | 94.19-94.61 | room. | 94.32-94.62 | time differs >0.10 s |

Silences > 0.35 s in A: 88.19-88.75 (0.56 s, between "stream," and "have"); 89.81-90.41 (0.60 s, between "I" and "could")

Silences > 0.35 s in B: 88.19-88.73 (0.54 s, between "stream," and "have"); 89.81-90.41 (0.60 s, between "I" and "could")

Silences > 0.35 s in C: 88.19-88.73 (0.54 s, between "stream," and "have"); 89.79-90.41 (0.62 s, between "I" and "could")

#### S4 hotel mirror: P4 95.0-100.5

A text: You go back to your hotel room and it's just me. I'm just looking at myself in the mirror like, whoa.

B text: You go back to your hotel room and it's just me. I'm just looking at myself in the mirror like, whoa,

C text: You go back to your hotel room and it's just me. I'm just looking at myself in the mirror, like, whoa.


A (medium.en) vs B: word | A start-end | B start-end | flag

| A word | A start-end | B word | B start-end | flag |
|---|---|---|---|---|
| You | 95.39-95.49 | You | 95.37-95.49 |  |
| go | 95.51-95.61 | go | 95.51-95.59 |  |
| back | 95.63-95.75 | back | 95.63-95.75 |  |
| to | 95.79-95.87 | to | 95.79-95.85 |  |
| your | 95.89-95.99 | your | 95.89-95.99 |  |
| hotel | 96.05-96.41 | hotel | 96.05-96.41 |  |
| room | 96.53-96.71 | room | 96.53-96.71 |  |
| and | 96.75-96.83 | and | 96.75-96.81 |  |
| it's | 96.87-96.95 | it's | 96.87-96.95 |  |
| just | 96.97-97.09 | just | 96.97-97.09 |  |
| me. | 97.19-97.49 | me. | 97.19-97.48 |  |
| I'm | 98.21-98.27 | I'm | 98.20-98.28 |  |
| just | 98.29-98.39 | just | 98.30-98.39 |  |
| looking | 98.41-98.59 | looking | 98.42-98.60 |  |
| at | 98.61-98.65 | at | 98.62-98.65 |  |
| myself | 98.67-98.97 | myself | 98.68-98.96 |  |
| in | 99.01-99.05 | in | 99.02-99.06 |  |
| the | 99.07-99.13 | the | 99.08-99.13 |  |
| mirror | 99.17-99.35 | mirror | 99.16-99.36 |  |
| like, | 99.39-99.53 | like, | 99.38-99.54 |  |
| whoa. | 99.57-99.79 | whoa, | 99.58-99.82 | punct/case only |

A (medium.en) vs C: word | A start-end | C start-end | flag

| A word | A start-end | C word | C start-end | flag |
|---|---|---|---|---|
| You | 95.39-95.49 | You | 95.38-95.48 |  |
| go | 95.51-95.61 | go | 95.52-95.60 |  |
| back | 95.63-95.75 | back | 95.62-95.74 |  |
| to | 95.79-95.87 | to | 95.78-95.86 |  |
| your | 95.89-95.99 | your | 95.90-96.00 |  |
| hotel | 96.05-96.41 | hotel | 96.06-96.42 |  |
| room | 96.53-96.71 | room | 96.52-96.70 |  |
| and | 96.75-96.83 | and | 96.74-96.82 |  |
| it's | 96.87-96.95 | it's | 96.86-96.94 |  |
| just | 96.97-97.09 | just | 96.96-97.10 |  |
| me. | 97.19-97.49 | me. | 97.18-97.48 |  |
| I'm | 98.21-98.27 | I'm | 98.20-98.28 |  |
| just | 98.29-98.39 | just | 98.30-98.40 |  |
| looking | 98.41-98.59 | looking | 98.42-98.60 |  |
| at | 98.61-98.65 | at | 98.62-98.66 |  |
| myself | 98.67-98.97 | myself | 98.68-98.96 |  |
| in | 99.01-99.05 | in | 99.00-99.06 |  |
| the | 99.07-99.13 | the | 99.08-99.14 |  |
| mirror | 99.17-99.35 | mirror, | 99.16-99.36 | punct/case only |
| like, | 99.39-99.53 | like, | 99.38-99.54 |  |
| whoa. | 99.57-99.79 | whoa. | 99.58-99.80 |  |

Silences > 0.35 s in A: 97.49-98.21 (0.72 s, between "me." and "I'm")

Silences > 0.35 s in B: 97.48-98.20 (0.72 s, between "me." and "I'm")

Silences > 0.35 s in C: 97.48-98.20 (0.72 s, between "me." and "I'm")

#### S5 human lonely: P4 100.5-108.5

A text: You know what I mean? Yeah. I mean, I'm a human. It's only natural for me to feel lonely sometimes. At the end of the day, I'm just like everybody else. I feel regular

B text: You know what I mean? Yeah, I mean, I'm a human. It's only natural for me to feel lonely sometimes. At the end of the day, I'm just like everybody else. I feel regular

C text: I mean, yeah, I mean, I'm a human. It's only natural for me to feel lonely sometimes. At the end of the day, I'm just like everybody else. I feel regular


A (medium.en) vs B: word | A start-end | B start-end | flag

| A word | A start-end | B word | B start-end | flag |
|---|---|---|---|---|
| You | 101.27-101.33 | You | 101.28-101.34 |  |
| know | 101.35-101.43 | know | 101.36-101.44 |  |
| what | 101.45-101.53 | what | 101.46-101.54 |  |
| I | 101.55-101.57 | I | 101.56-101.58 |  |
| mean? | 101.59-101.74 | mean? | 101.60-101.74 |  |
| Yeah. | 101.76-101.94 | Yeah, | 101.76-101.92 | punct/case only |
| I | 101.98-102.04 | I | 101.98-102.02 |  |
| mean, | 102.08-102.26 | mean, | 102.06-102.26 |  |
| I'm | 102.32-102.44 | I'm | 102.32-102.44 |  |
| a | 102.48-102.50 | a | 102.48-102.50 |  |
| human. | 102.58-103.00 | human. | 102.58-103.00 |  |
| It's | 103.24-103.36 | It's | 103.24-103.36 |  |
| only | 103.42-103.60 | only | 103.42-103.60 |  |
| natural | 103.68-104.06 | natural | 103.68-104.06 |  |
| for | 104.10-104.18 | for | 104.10-104.18 |  |
| me | 104.22-104.28 | me | 104.20-104.28 |  |
| to | 104.32-104.38 | to | 104.32-104.38 |  |
| feel | 104.42-104.64 | feel | 104.42-104.64 |  |
| lonely | 104.66-104.98 | lonely | 104.66-104.96 |  |
| sometimes. | 105.02-105.42 | sometimes. | 105.02-105.42 |  |
| At | 105.48-105.54 | At | 105.48-105.54 |  |
| the | 105.56-105.64 | the | 105.56-105.64 |  |
| end | 105.66-105.74 | end | 105.66-105.74 |  |
| of | 105.76-105.80 | of | 105.76-105.80 |  |
| the | 105.82-105.88 | the | 105.82-105.88 |  |
| day, | 105.90-106.02 | day, | 105.90-106.02 |  |
| I'm | 106.04-106.18 | I'm | 106.04-106.18 |  |
| just | 106.26-106.42 | just | 106.24-106.42 |  |
| like | 106.46-106.62 | like | 106.46-106.60 |  |
| everybody | 106.68-107.06 | everybody | 106.66-107.06 |  |
| else. | 107.18-107.36 | else. | 107.16-107.36 |  |
| I | 107.90-108.00 | I | 107.90-108.00 |  |
| feel | 108.04-108.24 | feel | 108.04-108.24 |  |
| regular | 108.32-108.60 | regular | 108.32-108.60 |  |

A (medium.en) vs C: word | A start-end | C start-end | flag

| A word | A start-end | C word | C start-end | flag |
|---|---|---|---|---|
| You | 101.27-101.33 |  |  | ONLY IN A |
| know | 101.35-101.43 |  |  | ONLY IN A |
| what | 101.45-101.53 |  |  | ONLY IN A |
| I | 101.55-101.57 | I | 101.44-101.53 | time differs >0.10 s |
| mean? | 101.59-101.74 | mean, | 101.58-101.75 | punct/case only |
| Yeah. | 101.76-101.94 | yeah, | 101.77-101.93 | punct/case only |
| I | 101.98-102.04 | I | 101.97-102.03 |  |
| mean, | 102.08-102.26 | mean, | 102.07-102.27 |  |
| I'm | 102.32-102.44 | I'm | 102.33-102.45 |  |
| a | 102.48-102.50 | a | 102.47-102.51 |  |
| human. | 102.58-103.00 | human. | 102.57-102.99 |  |
| It's | 103.24-103.36 | It's | 103.23-103.37 |  |
| only | 103.42-103.60 | only | 103.41-103.61 |  |
| natural | 103.68-104.06 | natural | 103.69-104.07 |  |
| for | 104.10-104.18 | for | 104.09-104.19 |  |
| me | 104.22-104.28 | me | 104.21-104.29 |  |
| to | 104.32-104.38 | to | 104.31-104.37 |  |
| feel | 104.42-104.64 | feel | 104.41-104.63 |  |
| lonely | 104.66-104.98 | lonely | 104.65-104.97 |  |
| sometimes. | 105.02-105.42 | sometimes. | 105.01-105.41 |  |
| At | 105.48-105.54 | At | 105.47-105.53 |  |
| the | 105.56-105.64 | the | 105.57-105.63 |  |
| end | 105.66-105.74 | end | 105.67-105.73 |  |
| of | 105.76-105.80 | of | 105.75-105.80 |  |
| the | 105.82-105.88 | the | 105.81-105.88 |  |
| day, | 105.90-106.02 | day, | 105.92-106.02 |  |
| I'm | 106.04-106.18 | I'm | 106.06-106.18 |  |
| just | 106.26-106.42 | just | 106.26-106.44 |  |
| like | 106.46-106.62 | like | 106.48-106.62 |  |
| everybody | 106.68-107.06 | everybody | 106.68-107.08 |  |
| else. | 107.18-107.36 | else. | 107.18-107.36 |  |
| I | 107.90-108.00 | I | 107.92-108.02 |  |
| feel | 108.04-108.24 | feel | 108.06-108.24 |  |
| regular | 108.32-108.60 | regular | 108.32-108.62 |  |

Silences > 0.35 s in A: 107.36-107.90 (0.54 s, between "else." and "I")

Silences > 0.35 s in B: 107.36-107.90 (0.54 s, between "else." and "I")

Silences > 0.35 s in C: 107.36-107.92 (0.56 s, between "else." and "I")
## Running text around the lines (a time stamp at the start of each sentence or break over 0.6 s)
P4 runs 115 s (`SEQUENCES.md:303`: 20:30-22:25, 115 s), so "to the end" is 80 to 115.3. Reading C ends at "you?" 114.82-115.02 (`yt/P4.wav.words.json`).

##### Running text, reading A (WhisperX medium.en, whole podcast), P4 0-30

[0.1] to just be eyeing you.
[2.2] That's what comes as a part of being as a social media content creator.
[6.4] Do you think that the famous cost you anything?
[8.6] Because obviously you've been famous for so long now.
[11.1] What's the trade-off?
[12.6] You just can't do regular stuff.
[13.9] Like I can't even go to the deli and buy a pack of gum.
[17.7] I can't go to the mall and just
[20.0] spend time
[21.7] for myself.
[22.5] I can't go to a restaurant with my family and just relax.
[26.3] You know, everywhere I go is just, all it takes is one person.
[29.9] It was

##### Running text, reading A (WhisperX medium.en, whole podcast), P4 80-115.3

[80.2] to it.
[80.7] But you have spoken about being lonely.
[82.3] Like, and despite having like millions and millions of people following you.
[86.0] Yeah, a hundred percent.
[86.7] Like, yeah, I could do a stream, have all these people, I could do a stream in like Indonesia and have all these people follow me.
[93.4] Speed out of our room.
[95.4] You go back to your hotel room and it's just me.
[98.2] I'm just looking at myself in the mirror like, whoa.
[101.3] You know what I mean?
[101.8] Yeah.
[102.0] I mean, I'm a human.
[103.2] It's only natural for me to feel lonely sometimes.
[105.5] At the end of the day, I'm just like everybody else.
[107.9] I feel regular emotions just like everybody else.
[110.7] You think the success has changed how the people closest to you act around you?

##### Running text, reading B (WhisperX multilingual medium, 1235 s slice), P4 0-30

[0.1] to just be eyeing you.
[2.2] That's what comes
[4.6] as a social media content creator.
[6.4] Do you think that the fame has cost you anything?
[8.5] Because obviously you've been famous for so long now.
[11.1] What's the trade off?
[12.6] You just can't do regular stuff.
[13.9] Like, I can't even go to the deli and buy a pack of gum.
[17.7] I can't go to the mall and just
[20.0] spend time
[21.8] for myself.
[22.5] I can't go to a restaurant with my family and just relax.
[26.3] You know, everywhere I go is just,
[28.8] all it takes is one person.
[29.9] Yo,

##### Running text, reading B (WhisperX multilingual medium, 1235 s slice), P4 80-115.3

[80.2] to it.
[80.7] But you have spoken about being lonely, like, and despite having like millions and millions of people following you.
[85.9] Yeah, a hundred percent.
[86.7] Like, yeah, I could do a stream, have all these people, I could do a stream in like Indonesia and have all these people follow me, speed out of our room.
[95.4] You go back to your hotel room and it's just me.
[98.2] I'm just looking at myself in the mirror like, whoa,
[101.3] You know what I mean?
[101.8] Yeah, I mean, I'm a human.
[103.2] It's only natural for me to feel lonely sometimes.
[105.5] At the end of the day, I'm just like everybody else.
[107.9] I feel regular emotions just like everybody else.
[110.7] You think the success has changed how the people closest to you act around you?

---

# Part 2. Michael Jackson, Private Home Movies (2003)

## The readings found
| Label | File | What it is |
|---|---|---|
| **R1** | `projects/katherine-never-got-over-him/win/asr_PHM.json` | word-level, times in seconds of the full film, with a probability `p` per word. faster-whisper **large-v3**, GPU (`projects/katherine-never-got-over-him/premiere/make_beats.py:130`; the same family of scripts `win/id_asr.py:1`). The file itself has no model field. |
| **R2** | `projects/mj-showed-his-mother/guide/scan/Michael_Jackson_Private_Home_Movies_Full_Version_mp4.json` (one line, 1,176 segments) | SEGMENT-level only (start, end, text rounded to 0.1 s), no word times. Model: faster-whisper **small.en**, beam 1, vad on, "quick small.en pass ... keyword hunting only, NOT edge timing" (written by `projects/mj-showed-his-mother/win/scan_one.py:1, 7-9`, run by `win/scan_all.py:19-22`, which lists 'Private Home Movies (Full' in its file patterns at line 7). `research/aw-theory-book-2026-12-05/notes/asr_extract.txt` is a text copy of the same reading (55 lines from 1289.4 to 1500.3 compared by script: same text and same segment times in every line, 0 mismatches). The theory-book cold reads call it "the second machine reading" / "the older segment ASR" (`COLD-READ-2-PITCH.md:3`, `:20`, `:31`). |
| **R4** | `projects/mj-showed-his-mother/guide/scan/Michael_Jackson_Reveals_the_REAL_Price_Of_Fame_Rare_Intervie.json` (224 segments) | A DIFFERENT video (a compilation upload, "Michael Jackson Reveals the REAL Price Of Fame") that carries the same Michael speech at its own 423.7-482.1 s. Same small.en scan as R2, segment level, text only. Its times are that video's own, not PHM film time, so only the words compare. It was found because the phrase search hit it. |
| **R3** | `projects/katherine-never-got-over-him/win/id_asr.json` (key `PHM`, window 1490-1570) | word-level, the SAME large-v3 model re-run on a short window. It starts at 1490.0, so it covers only the last part of span 4. Not independent in model, only in run. |

Searched for other readings of 1280-1500 s: `projects/mj-last-tour/asr/phm*.json` (windows 296-315 s only), `research/aw-mj-2026-11-17/pass2/asr/phm_3025.words.json` (3025-3103 s), `research/aw-mj-viral-2026-12-02/work2/asr/phm_296_336.*` (296-336 s), `projects/mj-siblings-found-out/build/overlays/scan/phm.log` and `projects/jermaine-mocked-skin/sourcing_v5/scan/phm.log` (picture scans, not speech). A repo-wide search (`projects/`, `presets/`, `handoff/`, and `research/` without the big API cache folders, file types md, txt, json, tsv, csv, py, srt) for "dream to go in/on a supermarket", "bag boys", "whole shopping mall", "first shopping experience/trip" found:
- the two transcripts above (`asr_PHM.json:50724, 50732, 50736, 50765` is the `lines` copy of R1) and **R4** (a different upload with the same speech; read in full: it has "go on a supermarket", "be like everybody else", "close a whole shopping mall", "I had my cousins dressed like they were bag boys", and no "30 years", no "Disneyland live team", no "first shopping");
- files that only COPY R1 or R2 words (not independent): `research/aw-mj-2026-11-17/disk-pass.md:363, 389` (search hits of R1 and R2), `research/aw-theory-book-2026-12-05/PITCH-2026-12-05.md:167-170`, `redo/WORKING.md:25-28`, `notes/SOURCE-QUALITY.md:163-175`, `notes/asr_extract.txt` (copy of R2), `COLD-READ-2-PITCH.md:31`;
- ideas files with the phrase typed by a person: `research/aw-mj-2026-11-17/pass2/BEATS.md:41` (A16 title "first shopping trip in 30 years"), `research/aw-mj-2026-12-04/work/POOL.md:32` ("My first shopping experience in 30 years... just like being at Disneyland", source "MJ-IDEAS #5", no file says it was heard by ear);
- two web pages quoted at `research/aw-theory-book-2026-12-05/notes/PITCH-FACTS.md:42` (Smooth Radio "go into a supermarket", "It was like being at Disneyland, in my opinion"; Laughing Squid "go on a supermarket ... be like everybody else"). Written web copy, "not verified against the broadcast" by that file. They do not carry "30 years" in the quoted text.
- an unrelated Scott Clary transcript (`projects/_client-scott-clary/research/viral2/alltx/jonathan-campau-...txt:164`, someone else's store).

**So there is no second independent WORD-level reading of 1280-1500 s. R2 and R4 are independent audio and run, but one small model, segment level and coarse; R3 is the same model as R1.** Where R2 and R4 are blank or garbled, R1 stands alone.

## Key words in R1, with source lines in `asr_PHM.json`
supermarket 1301.44-1301.90 (line 13795); everybody 1303.90-1304.24 (line 13843); else 1304.24-1304.70 (line 13849); mall 1336.62-1336.98 (line 14485); "mall," 1340.70-1341.04 (line 14533); cousins 1357.92 (line 14701); bag 1359.22 / boys 1359.50 (lines 14731, 14737); "30" 1489.42-1489.68 (line 15775); "years." 1489.68-1490.12 (line 15781); "Disneyland," 1495.24-1495.60 (line 15859).

## Differences R1 vs R2, answers
- "be like everybody else": **R1 yes (1303.34-1304.70), R2 yes** (segment 1299.9-1305.9, "...and just shop and be like everybody else and put things in a basket").
- "supermarket": **R1 yes ("go in a supermarket market", with a stray extra "market" 1301.90-1302.14, p 0.12), R2 yes ("go on a supermarket")**. "in" vs "on" is a real disagreement.
- "30 years": **R1 only** ("first shopping experience in 30 years", 1487.42-1490.12 including "This is my"). R2 does not have it. R3 has no words before 1490.0, so it does not cover "in 30 years" (R1 1489.24-1490.12). **The "30 years" wording rests on one reading.**
- "mall": **R1 yes ("owns this mall," 1336.62 and "close the whole shopping mall," 1340.70), R2 yes** (segments 1333.6-1337.8 and 1337.8-1342.0).
- "I had my cousins" (R1 and R4, R4 text "I had my cousins dressed like they were bag boys and I went shopping") vs "And my cousins" (R2). "if I when I try" (R1) vs "when I try" (R2). R4 also has "close a whole shopping mall" (R1/R2 "the whole") and "Now people know who you are or you just put the glove on".
- R1 "I said on one of the, one of my interviews" vs R2/R4 "I said on one of my interviews" (R1 repeats "one of the"). R1 "real world **or** what it's really like" ("or" 1330.52-1330.56, p 0.551) vs R2 "the real world, what it's really like" and R4 has no such line.
- "go **in** a supermarket" (R1, and the shared R1 `lines` copy at `asr_PHM.json:50724`) vs "go **on** a supermarket" (R2 and R4, both small.en; Smooth Radio "into", Laughing Squid "on" per PITCH-FACTS.md:42). Looks like a model difference.
- Span 4: R1 reads 1485.44-1490.12 "Why me? This is my first shopping experience in 30 years." and 1490.52-1493.80 "Just remember Michael Jackson ice cream." R2 reads the same stretch as "Michael Jackson ice cream. / We're just like being a Disneyland live team because I got to do something that I usually / don't get to do." The tail "It was just like being at Disneyland, in my opinion, because I got to do something that I usually don't get to do." is in R1 (1494.10-1499.76) and R3 (1494.00-1499.76), the same wording both times.
- R3 vs R1 (1490.0-1499.8, same model): the words are identical (script compare; only punctuation differs, "opinion." vs "opinion,"). Word starts and ends differ by at most 0.20 s, not counting the first word "Just" (R3 1490.00 vs R1 1490.52, a window-edge effect).
- Where R2 times are coarse (segments of 4-14 s with silence inside), only R1 word times are usable.

## Tables
Each span: R1 word table (word, start, end, probability), R1 silences over 0.35 s, then the R2 segments that overlap with a word difference check against R1 in each segment's time range (so "R1 'it's' vs R2 ''" at a segment edge is a boundary shift, not a real word difference).

#### P2-1 supermarket: PHM 1296-1307

R1 (faster-whisper large-v3, word-level, asr_PHM.json) text: said on one of the, one of my interviews, it's my dream to go in a supermarket market and just shop and be like everybody else and put things in a basket because I can't do

| word | start | end | p |
|---|---|---|---|
| said | 1296.18 | 1296.70 | 0.967 |
| on | 1296.70 | 1296.84 | 0.888 |
| one | 1296.84 | 1297.02 | 0.997 |
| of | 1297.02 | 1297.14 | 0.997 |
| the, | 1297.14 | 1297.26 | 0.4 |
| one | 1297.32 | 1298.22 | 0.738 |
| of | 1298.22 | 1298.48 | 0.999 |
| my | 1298.48 | 1298.62 | 0.997 |
| interviews, | 1298.62 | 1299.08 | 0.999 |
| it's | 1299.70 | 1300.22 | 0.874 |
| my | 1300.22 | 1300.38 | 0.999 |
| dream | 1300.38 | 1300.80 | 1.0 |
| to | 1300.80 | 1301.06 | 0.995 |
| go | 1301.06 | 1301.24 | 1.0 |
| in | 1301.24 | 1301.36 | 0.946 |
| a | 1301.36 | 1301.44 | 0.938 |
| supermarket | 1301.44 | 1301.90 | 0.983 |
| market | 1301.90 | 1302.14 | 0.12 |
| and | 1302.14 | 1302.42 | 0.84 |
| just | 1302.42 | 1302.68 | 0.972 |
| shop | 1302.68 | 1303.08 | 0.961 |
| and | 1303.08 | 1303.34 | 0.956 |
| be | 1303.34 | 1303.68 | 0.995 |
| like | 1303.68 | 1303.90 | 0.999 |
| everybody | 1303.90 | 1304.24 | 0.991 |
| else | 1304.24 | 1304.70 | 0.998 |
| and | 1304.70 | 1304.84 | 0.918 |
| put | 1304.84 | 1304.96 | 0.996 |
| things | 1304.96 | 1305.20 | 0.996 |
| in | 1305.20 | 1305.40 | 0.996 |
| a | 1305.40 | 1305.48 | 0.923 |
| basket | 1305.48 | 1305.94 | 1.0 |
| because | 1305.94 | 1306.48 | 0.422 |
| I | 1306.48 | 1306.60 | 0.908 |
| can't | 1306.60 | 1306.86 | 0.996 |
| do | 1306.86 | 1307.04 | 1.0 |

R1 silences > 0.35 s: 1299.08-1299.70 (0.62 s, "interviews," to "it's")

R2 (older scan, segment-level only, no word times) segments overlapping the span:

- R2 [1289.4-1296.3] "Michael."  | word differences vs R1 in the same time range: R1 "I said" vs R2 ""
- R2 [1296.3-1299.9] "I said on one of my interviews,"  | word differences vs R1 in the same time range: R1 "" vs R2 "I said"; R1 "one of the," vs R2 ""; R1 "it's" vs R2 ""
- R2 [1299.9-1305.9] "It's my dream to go on a supermarket and just shop and be like everybody else and put things in a basket."  | word differences vs R1 in the same time range: R1 "" vs R2 "It's"; R1 "in" vs R2 "on"; R1 "market" vs R2 ""
- R2 [1305.9-1310.9] "Because I can't do it. Because when I try to do it, people crowd around you."  | word differences vs R1 in the same time range: R1 "if I" vs R2 ""; R1 "" vs R2 "you."

#### P2-2 mall: PHM 1330-1352

R1 (faster-whisper large-v3, word-level, asr_PHM.json) text: real world or what it's really like, and it's very difficult. So a good friend of mine who owns this mall, he had them close the whole shopping mall, and he had people in there that I knew pretending as if they were shopping, so it felt like it was a real environment.

| word | start | end | p |
|---|---|---|---|
| real | 1330.04 | 1330.22 | 1.0 |
| world | 1330.22 | 1330.52 | 0.999 |
| or | 1330.52 | 1330.56 | 0.551 |
| what | 1330.56 | 1330.68 | 0.987 |
| it's | 1330.68 | 1330.84 | 0.964 |
| really | 1330.84 | 1330.96 | 0.95 |
| like, | 1330.96 | 1331.40 | 0.999 |
| and | 1331.44 | 1331.78 | 0.989 |
| it's | 1331.78 | 1331.98 | 0.982 |
| very | 1331.98 | 1332.14 | 0.999 |
| difficult. | 1332.14 | 1332.58 | 0.999 |
| So | 1333.38 | 1333.72 | 0.95 |
| a | 1333.72 | 1333.84 | 0.801 |
| good | 1333.84 | 1334.22 | 0.999 |
| friend | 1334.22 | 1334.54 | 1.0 |
| of | 1334.54 | 1334.66 | 1.0 |
| mine | 1334.66 | 1335.00 | 0.999 |
| who | 1335.00 | 1335.72 | 0.81 |
| owns | 1335.72 | 1336.26 | 0.979 |
| this | 1336.26 | 1336.62 | 0.999 |
| mall, | 1336.62 | 1336.98 | 0.998 |
| he | 1337.38 | 1337.88 | 0.997 |
| had | 1337.88 | 1338.16 | 0.992 |
| them | 1338.16 | 1338.38 | 0.995 |
| close | 1338.38 | 1338.90 | 0.988 |
| the | 1338.90 | 1339.56 | 0.583 |
| whole | 1339.56 | 1339.94 | 1.0 |
| shopping | 1339.94 | 1340.70 | 0.997 |
| mall, | 1340.70 | 1341.04 | 1.0 |
| and | 1341.84 | 1342.18 | 0.998 |
| he | 1342.18 | 1343.60 | 0.958 |
| had | 1343.60 | 1343.98 | 0.99 |
| people | 1343.98 | 1345.18 | 0.998 |
| in | 1345.18 | 1345.44 | 0.999 |
| there | 1345.44 | 1345.62 | 0.999 |
| that | 1345.62 | 1345.80 | 0.997 |
| I | 1345.80 | 1345.94 | 0.999 |
| knew | 1345.94 | 1346.22 | 0.999 |
| pretending | 1347.12 | 1347.80 | 0.785 |
| as | 1347.80 | 1348.10 | 0.99 |
| if | 1348.10 | 1348.18 | 0.999 |
| they | 1348.18 | 1348.34 | 0.999 |
| were | 1348.34 | 1348.46 | 0.999 |
| shopping, | 1348.46 | 1348.88 | 1.0 |
| so | 1348.94 | 1349.06 | 0.998 |
| it | 1349.06 | 1349.18 | 0.95 |
| felt | 1349.18 | 1349.40 | 0.997 |
| like | 1349.40 | 1349.76 | 0.998 |
| it | 1349.76 | 1350.12 | 0.553 |
| was | 1350.12 | 1350.48 | 0.99 |
| a | 1350.48 | 1350.58 | 0.979 |
| real | 1350.58 | 1350.78 | 1.0 |
| environment. | 1350.78 | 1351.22 | 0.997 |

R1 silences > 0.35 s: 1332.58-1333.38 (0.80 s, "difficult." to "So"); 1336.98-1337.38 (0.40 s, "mall," to "he"); 1341.04-1341.84 (0.80 s, "mall," to "and"); 1346.22-1347.12 (0.90 s, "knew" to "pretending")

R2 (older scan, segment-level only, no word times) segments overlapping the span:

- R2 [1327.9-1331.4] "So I want to see the real world, what it's really like."  | word differences vs R1 in the same time range: R1 "it's" vs R2 ""; R1 "or" vs R2 ""
- R2 [1331.4-1333.6] "And it's very difficult."  | word differences vs R1 in the same time range: R1 "So" vs R2 ""
- R2 [1333.6-1337.8] "So a good friend of mine who owns this mall,"  | word differences vs R1 in the same time range: R1 "" vs R2 "So"; R1 "he" vs R2 ""
- R2 [1337.8-1342.0] "he had them close the whole shopping mall."  | word differences vs R1 in the same time range: R1 "" vs R2 "he"; R1 "and" vs R2 ""
- R2 [1342.0-1348.0] "And he had people in there that I knew pretending"  | word differences vs R1 in the same time range: R1 "" vs R2 "And"; R1 "as" vs R2 ""
- R2 [1348.0-1349.0] "as if they were shopping."  | word differences vs R1 in the same time range: R1 "" vs R2 "as"; R1 "so" vs R2 ""
- R2 [1349.0-1351.3] "So it felt like it was a real environment."  | word differences vs R1 in the same time range: R1 "" vs R2 "So"
- R2 [1351.3-1362.9] "And my cousins dressed like they were bag boys and I went shopping."  | word differences vs R1 in the same time range: R1 "I had" vs R2 "And"; R1 "it was" vs R2 ""

#### P2-3 cousins bag boys: PHM 1354-1365

R1 (faster-whisper large-v3, word-level, asr_PHM.json) text: I had my cousins dressed like they were bag boys and I went shopping, it was great.

| word | start | end | p |
|---|---|---|---|
| I | 1356.78 | 1357.48 | 0.124 |
| had | 1357.48 | 1357.84 | 0.916 |
| my | 1357.84 | 1357.92 | 0.998 |
| cousins | 1357.92 | 1358.38 | 0.981 |
| dressed | 1358.38 | 1358.66 | 0.746 |
| like | 1358.66 | 1358.90 | 0.994 |
| they | 1358.90 | 1359.06 | 0.994 |
| were | 1359.06 | 1359.22 | 0.996 |
| bag | 1359.22 | 1359.50 | 0.779 |
| boys | 1359.50 | 1359.80 | 0.926 |
| and | 1359.80 | 1360.40 | 0.41 |
| I | 1360.40 | 1360.94 | 0.979 |
| went | 1360.94 | 1361.68 | 0.969 |
| shopping, | 1361.68 | 1362.40 | 0.917 |
| it | 1362.72 | 1362.82 | 0.986 |
| was | 1362.82 | 1362.96 | 0.997 |
| great. | 1362.96 | 1363.24 | 0.998 |

R1 silences > 0.35 s: none

R2 (older scan, segment-level only, no word times) segments overlapping the span:

- R2 [1351.3-1362.9] "And my cousins dressed like they were bag boys and I went shopping."  | word differences vs R1 in the same time range: R1 "I had" vs R2 "And"; R1 "it was" vs R2 ""
- R2 [1362.9-1366.9] "It was great."  | word differences vs R1 in the same time range: R1 "" vs R2 "It was"; R1 "They planned" vs R2 ""

#### P2-4 first shopping experience / Disneyland: PHM 1484-1501

R1 (faster-whisper large-v3, word-level, asr_PHM.json) text: Why me? This is my first shopping experience in 30 years. Just remember Michael Jackson ice cream. It was just like being at Disneyland, in my opinion. Because I got to do something that I usually don't get to do.

| word | start | end | p |
|---|---|---|---|
| Why | 1485.44 | 1485.74 | 0.022 |
| me? | 1485.74 | 1486.34 | 0.967 |
| This | 1487.42 | 1487.72 | 0.382 |
| is | 1487.72 | 1487.84 | 0.934 |
| my | 1487.84 | 1487.84 | 0.863 |
| first | 1487.84 | 1488.34 | 0.996 |
| shopping | 1488.34 | 1488.78 | 0.998 |
| experience | 1488.78 | 1489.24 | 0.999 |
| in | 1489.24 | 1489.42 | 0.984 |
| 30 | 1489.42 | 1489.68 | 0.954 |
| years. | 1489.68 | 1490.12 | 0.999 |
| Just | 1490.52 | 1491.06 | 0.668 |
| remember | 1491.06 | 1491.28 | 0.922 |
| Michael | 1491.28 | 1492.02 | 0.642 |
| Jackson | 1492.02 | 1493.06 | 0.76 |
| ice | 1493.06 | 1493.54 | 0.938 |
| cream. | 1493.54 | 1493.80 | 0.982 |
| It | 1494.10 | 1494.30 | 0.887 |
| was | 1494.30 | 1494.50 | 0.732 |
| just | 1494.50 | 1494.60 | 0.98 |
| like | 1494.60 | 1494.80 | 0.969 |
| being | 1494.80 | 1495.12 | 0.966 |
| at | 1495.12 | 1495.24 | 0.928 |
| Disneyland, | 1495.24 | 1495.60 | 0.979 |
| in | 1495.78 | 1495.88 | 0.993 |
| my | 1495.88 | 1495.96 | 1.0 |
| opinion. | 1495.96 | 1496.26 | 0.999 |
| Because | 1496.52 | 1496.88 | 0.582 |
| I | 1496.88 | 1497.00 | 0.997 |
| got | 1497.00 | 1497.18 | 0.992 |
| to | 1497.18 | 1497.32 | 0.999 |
| do | 1497.32 | 1497.48 | 0.999 |
| something | 1497.48 | 1497.72 | 0.999 |
| that | 1497.72 | 1497.98 | 0.983 |
| I | 1497.98 | 1498.44 | 0.995 |
| usually | 1498.44 | 1498.74 | 0.986 |
| don't | 1498.74 | 1499.26 | 1.0 |
| get | 1499.26 | 1499.40 | 1.0 |
| to | 1499.40 | 1499.58 | 1.0 |
| do. | 1499.58 | 1499.76 | 1.0 |

R1 silences > 0.35 s: 1486.34-1487.42 (1.08 s, "me?" to "This"); 1490.12-1490.52 (0.40 s, "years." to "Just")

R2 (older scan, segment-level only, no word times) segments overlapping the span:

- R2 [1482.7-1490.3] "We're just like being a Disneyland live team because I got to do something that I usually"  | word differences vs R1 in the same time range: R1 "Oh! Why me? This is my first shopping experience in 30 years." vs R2 "We're just like being a Disneyland live team because I got to do something that I usually"
- R2 [1490.3-1492.3] "don't get to do."  | word differences vs R1 in the same time range: R1 "Just remember Michael Jackson" vs R2 "don't get to do."
- R2 [1492.3-1496.3] "That's Shannon and my mother backstage at one of my concerts."  | word differences vs R1 in the same time range: R1 "ice cream. It was just like being" vs R2 "That's Shannon and my mother backstage"; R1 "Disneyland, in" vs R2 "one of"; R1 "opinion." vs R2 "concerts."
- R2 [1496.3-1498.3] "I'm going to be there."  | word differences vs R1 in the same time range: R1 "Because I got" vs R2 "I'm going"; R1 "do something that I" vs R2 "be there."
- R2 [1498.3-1500.3] "I usually don't get to do."  | word differences vs R1 in the same time range: R1 "" vs R2 "I"
- R2 [1500.3-1514.0] "That's the shadow that my mother backstage at one of my concerts."  | word differences vs R1 in the same time range: R1 "Shannon and" vs R2 "the shadow that"

R3 (win/id_asr.json, same large-v3 model re-run on window 1490-1570 only) words: Just[1490.00-1490.86] remember[1490.86-1491.28] Michael[1491.28-1492.08] Jackson[1492.08-1493.06] ice[1493.06-1493.54] cream.[1493.54-1493.80] It[1494.00-1494.30] was[1494.30-1494.50] just[1494.50-1494.60] like[1494.60-1494.80] being[1494.80-1495.10] at[1495.10-1495.24] Disneyland[1495.24-1495.60] in[1495.60-1495.86] my[1495.86-1495.98] opinion,[1495.98-1496.22] because[1496.50-1496.84] I[1496.84-1497.02] got[1497.02-1497.20] to[1497.20-1497.32] do[1497.32-1497.48] something[1497.48-1497.72] that[1497.72-1497.98] I[1497.98-1498.44] usually[1498.44-1498.72] don't[1498.72-1499.26] get[1499.26-1499.40] to[1499.40-1499.58] do.[1499.58-1499.76]

#### Running text PHM 1270-1505 (R1 word-level, new line at sentence end or gap > 0.6 s)

[1270.1] the largest selling album worldwide.
[1272.6] So I can't even catch catch up with it, with my own albums now.
[1276.5] It's 60 -something million now.
[1278.6] Michael!
[1279.1] Michael!
[1279.9] I was very happy, and I thank God, because it was my dream, and it had come true.
[1284.9] Michael!
[1285.3] Michael!
[1286.3] Michael!
[1287.1] Michael!
[1288.2] Michael!
[1289.4] Michael!
[1295.7] I said on one of the, one of my interviews,
[1299.7] it's my dream to go in a supermarket market and just shop and be like everybody else and put things in a basket because I can't do it because if I when I try to do it people crowd around you they want autographs and they want to sign things and take pictures that's why I love disguises so much I could sit on a bench at Disneyland and see what people really do and talk about but when when they see it's Michael Jackson they change I don't see the real thing you know it's so I want to see the real world or what it's really like, and it's very difficult.
[1333.4] So a good friend of mine who owns this mall, he had them close the whole shopping mall,
[1341.8] and he had people in there that I knew
[1347.1] pretending as if they were shopping, so it felt like it was a real environment.
[1356.8] I had my cousins dressed like they were bag boys and I went shopping, it was great.
[1366.1] They planned everything right down to the music.
[1378.3] Now people know who you are when you start to put the glove on.
[1396.8] It was a lot of fun.
[1398.1] but it gave me a chance to see in my way
[1401.9] kind of what the real world is like, even though it wasn't the real thing.
[1415.0] Eventually, I started recognizing people like the woman in the blonde wig is my nanny.
[1422.5] Even Elizabeth Taylor was there.
[1424.7] She was on the cover of this magazine.
[1426.6] Gotcha.
[1427.2] What are you looking at?
[1433.1] Where's your cart?
[1434.3] It is.
[1436.1] Oh, that one right there.
[1438.8] Everybody was messing with me, trying to steal my cart.
[1443.0] Is there a problem here?
[1446.8] Where's my cart?
[1448.4] I don't trade carts with you.
[1450.3] Where did my cart go?
[1454.1] Right there, just take that one.
[1457.2] If you can't keep track of your card, you shouldn't shop.
[1475.5] He's like, y 'all gotta buy that.
[1479.3] Michael Bay.
[1481.3] No!
[1481.7] Oh!
[1483.2] Oh!
[1485.4] Why me?
[1487.4] This is my first shopping experience in 30 years.
[1490.5] Just remember Michael Jackson ice cream.
[1494.1] It was just like being at Disneyland, in my opinion.
[1496.5] Because I got to do something that I usually don't get to do.

#### Running text PHM 1270-1505, R2 (older scan segments)

[1267.8-1273.0] And Thriller still to this day stays the largest selling album worldwide.
[1273.0-1276.8] So I can't even catch up with it, with my own albums.
[1276.8-1278.5] It's 60-something million now.
[1278.5-1280.3] Michael, Michael, Michael.
[1280.3-1284.8] I was very happy and I thank God because it was my dream and it had come true.
[1284.8-1285.5] Michael.
[1285.5-1286.0] Michael.
[1286.0-1289.4] Michael.
[1289.4-1296.3] Michael.
[1296.3-1299.9] I said on one of my interviews,
[1299.9-1305.9] It's my dream to go on a supermarket and just shop and be like everybody else and put things in a basket.
[1305.9-1310.9] Because I can't do it. Because when I try to do it, people crowd around you.
[1310.9-1314.9] They want autographs and they want to sign things and take pictures.
[1314.9-1322.9] That's why I love disguises so much. I can sit on a bench at Disneyland and see what people really do and talk about.
[1322.9-1327.9] But when they see it's Michael Jackson, they change. I don't see the real thing.
[1327.9-1331.4] So I want to see the real world, what it's really like.
[1331.4-1333.6] And it's very difficult.
[1333.6-1337.8] So a good friend of mine who owns this mall,
[1337.8-1342.0] he had them close the whole shopping mall.
[1342.0-1348.0] And he had people in there that I knew pretending
[1348.0-1349.0] as if they were shopping.
[1349.0-1351.3] So it felt like it was a real environment.
[1351.3-1362.9] And my cousins dressed like they were bag boys and I went shopping.
[1362.9-1366.9] It was great.
[1366.9-1371.1] They planned everything right down to the music.
[1371.1-1383.1] Now people will know who you are when you put the glove on.
[1383.1-1387.1] What's he doing?
[1387.1-1393.8] Big red.
[1393.8-1395.8] That just red.
[1395.8-1396.8] Big red.
[1396.8-1397.8] It was a lot of fun.
[1397.8-1403.8] It gave me a chance to see in my way kind of what the real world is like, even though
[1403.8-1405.6] even though it wasn't the real thing.
[1405.6-1415.6] Yeah.
[1415.6-1418.9] Eventually, I started recognizing people like the woman
[1418.9-1423.1] and the blonde wig is my nanny.
[1423.1-1424.9] Even Elizabeth Taylor was there.
[1424.9-1426.9] She was on a cover of this magazine.
[1426.9-1427.4] Gotcha.
[1427.4-1428.4] What are you looking at?
[1428.4-1428.9] I don't know.
[1433.4-1435.6] Where's your card?
[1435.6-1436.6] It is.
[1436.6-1439.3] Oh, that one right there.
[1439.3-1442.1] Everybody was messing with me, trying to steal my cart.
[1443.1-1445.7] We'll definitely have to take this.
[1445.7-1447.0] Is there a problem here?
[1447.0-1448.0] There's my cart.
[1449.5-1451.2] Trade carts would mess up here.
[1452.9-1454.6] Where did my cart go?
[1454.6-1455.7] Right there, just take that one.
[1455.7-1457.4] Was he trying to steal your cart?
[1457.4-1458.4] 100%.
[1458.4-1461.7] If you can't keep track of your cart, you shouldn't shop.
[1465.2-1470.0] Oh, it's good, I'll put it.
[1471.7-1478.7] I'm going to buy that.
[1478.7-1480.7] Michael Jackson.
[1480.7-1482.7] Michael Jackson ice cream.
[1482.7-1490.3] We're just like being a Disneyland live team because I got to do something that I usually
[1490.3-1492.3] don't get to do.
[1492.3-1496.3] That's Shannon and my mother backstage at one of my concerts.
[1496.3-1498.3] I'm going to be there.
[1498.3-1500.3] I usually don't get to do.
[1500.3-1514.0] That's the shadow that my mother backstage at one of my concerts.

#### Running text, id_asr.json PHM window (R3, 1490-1570) lines up to 1505

[1490.00-1493.80] Just remember Michael Jackson ice cream.
[1494.00-1496.22] It was just like being at Disneyland in my opinion,
[1496.50-1499.76] because I got to do something that I usually don't get to do.

#### Keyword checks

R1 ['everybody']: ['everybody@1303.90', 'Everybody@1438.76']
R1 ['else']: ['else@1304.24']
R1 ['supermarket']: ['supermarket@1301.44']
R1 ['30']: ['30@1489.42']
R1 ['thirty']: []
R1 ['mall']: ['mall,@1336.62', 'mall,@1340.70']
R1 ['market']: ['supermarket@1301.44', 'market@1301.90']
R1 'years' near 30: ['years.@1489.68']
R2 text contains "everybody else": True
R2 text contains "supermarket": True
R2 text contains "30 years": False
R2 text contains "mall": True
R2 text contains "shopping experience": False
R2 text contains "bag boys": True
R2 text contains "disneyland": True
R2 text contains "dream to go": True

---

# Part 3. Own-channel repeat check

## 3a. "Michael Jackson's Daughter Had NO Idea How Famous He Was" (N8t8ur5m88k)
**Records on disk:**
- `research/aw-theory-book-2026-12-05/tables/aw.tsv:75`: published 2026-08-15T10:37:41Z, 32 s, 566,356 views, 13,322 likes, 76 comments. (`research/aw-mj-2026-12-04/work/posted-mj-2026.txt:46` shows 566,346 an earlier pull; `controls.md:50` 566,302.)
- **No project folder, cut sheet, cuts.json, brief or sequence text exists.** `research/aw-mj-2026-11-27/work/controls.md:51`: "Job folder: none found." A search of `projects/` (run to completion, 14 s, no match), `presets/`, `handoff/` (md, txt, json, tsv, csv, py) for `N8t8ur5m88k` and "NO Idea How Famous" found nothing. In `research/` the id or title is in 36 files (full-tree search, run to completion). I read the lines in `controls.md:50-60`, `pass2/BEATS.md:183`, `PITCH-moonwalk.md:32`, `TEARDOWN.md:29`, `TEARDOWN-v2.md:87`, `POOL.md:28`, `PITCH-2026-12-05.md:182`; the others are pull tables and indexes (`aw.tsv`, `all_channels.md`, label tsv files, `ondisk_*.tsv`, `winners-table.md` and so on) where the Short is one row. None holds a cut list or EDL.
- The Short's own source copy: `research/aw-mj-2026-11-17/dl/N8t8ur5m88k/N8t8ur5m88k.mp4` (downloaded from YouTube) and contact sheet `research/aw-mj-2026-11-17/proof/aw566k_N8t8ur5m88k_1fps.jpg`.
- `controls.md:52-56` (written by eye from the contact sheet, 27 Nov): Paris on Call Her Daddy 0-7 s; a man in headphones on a plane 7-10 s; Shannon Sharpe 10-16 s; Lionel Richie 17-22 s; **"Michael [himself] 'It's my dream to go in a supermarket and just shop and put things in a basket, because I can't do it' (23 to 28 s)"**; a man in a Maryland cap 29-32 s ("The closest thing to a superhuman"). Same Short: `research/aw-mj-2026-11-17/pass2/BEATS.md:183` (C24, "CHD + supermarket line"); `research/aw-theory-book-2026-12-05/PITCH-2026-12-05.md:182` ("His supermarket line is in our 566,356 Short").
- I looked at the contact sheet myself. The burned captions in Short seconds 23-28 read: "IT'S MY DREAM" / (blurred word) / "AND JUST SHOP" / "AND PUT THINGS" / "IN A BASKET" / "BECAUSE I CAN'T DO IT". There is no "BE LIKE EVERYBODY ELSE" caption.

**Which PHM spans and words it used (my waveform measurement, not from a project file).** I extracted the Short's audio (ffmpeg, 16 kHz mono, to a scratch folder) and cross-correlated 0.4 s windows against `projects/katherine-never-got-over-him/win/PHM_0_4666.wav`, 1270-1510 s. No transcription, no playback. A shift that stays constant means one continuous piece of the film; a change in shift means a cut. Windows with corr 0.7 or more are solid.

| Short seconds | Best match in PHM | shift (PHM minus Short) | corr |
|---|---|---|---|
| 22.8-23.2 | 1299.81 | 1277.01 | 0.56 (starts here; R1 "it's" starts 1299.70) |
| 23.0 to 26.2 (every step of 0.2 s) | 1300.01 to 1303.21 | 1277.01 (constant) | 0.66 to 0.95 |
| 26.4-26.8 | 1304.79 | 1278.39 (jump: +1.38 s) | 0.52 |
| 26.6 to 27.4 | 1304.99 to 1305.39 | 1278.39 | 0.83 to 0.90 |
| 27.6-28.0 | 1306.31 | 1278.71 (jump: +0.32 s) | 0.62 |
| 28.0 to 28.4 | 1306.71 to 1306.91 | 1278.71 | 0.86 to 0.87 |
| 28.4-28.8 | 1307.11 (R1 "do" ends 1307.04) | | 0.44 (tail) |

Reading it with R1's words: Short 23-26.3 = "it's my dream to go in a supermarket and just shop" (1299.8 to about 1303.3). The cut at about Short 26.3 jumps over R1 "be like everybody else" (R1 1303.34-1304.70) to "and put things in a basket" (about 1304.7-1305.9). A second small jump (0.32 s, probably a trimmed pause) before "because I can't do it" (about 1306.3-1307.1). Shorter version of the claim: **PHM about 1299.8-1303.4 + 1304.7-1305.9 + 1306.3-1307.1, about 7.7 s of film, and "be like everybody else" is NOT in it.** For Short seconds 0-22 and 29-32, no window matched PHM 1270-1510 (best corr 0.11 to 0.20, which is noise). That check only covers 1270-1510 of the film.

**Outcome:** the supermarket line has been used on our channel. Spans not recorded as used on any posted Short: the mall (1330-1352), cousins and bag boys (1354-1365), "30 years" and Disneyland (1484-1501), and "be like everybody else" itself.

## 3b. Other Short cut sheets that use PHM 1280-1500
I searched `projects/`, `presets/`, `handoff/` and `research/` (to completion) for the phrases and the id. The only cut-level hit for a posted Short is 3a. Other PHM mentions are ideas or banks, not cut sheets: `research/aw-mj-2026-11-17/pass2/BEATS.md:41` (A16: the supermarket line is a catalogued beat, "YES inside 'Daughter Had NO Idea How Famous He Was'"), `research/aw-theory-book-2026-12-05/redo/BANK-mj.md:106, 324`, `...:266` (MJ-181, a Chris Story Short about the same mall story, "the line is in our 566,356 Short"). No file records a posted AW Short using the mall, bag boys, "30 years" or Disneyland PHM spans. Caveat: most posted AW Shorts have no job folder, so this is "no record", not proof.

## 3c. "Why Speed Left His Mom's House" (jXnd11_ZB_8)
- Record: `research/aw-theory-book-2026-12-05/tables/aw.tsv:3`: published 2026-12-05T06:16:47Z, 33 s, 3,253 views, 145 likes, 2 comments.
- **Mapping to a build is not confirmed.** `redo/BANK-speed.md:14`: "No file maps this id to the 4 Dec 'Speed Bought Mom A HOUSE' build... `DELIVERY.md:90` lists 'Why Speed Left Mom's House' as an alternate title"; `redo/VERDICTS.md:172`: "title differs, unclear". The matching build is `projects/speed-bought-mom-a-house/` (delivered 4 Dec, 32.82 s, `DELIVERY.md:3, 8`; v2 5 Dec, `RUN.md:3-6`). The posted Short (33 s) fits it in length.
- **Spans used. Planned vs delivered.** The delivered cut follows HIS own live re-cut of the sequence, not the LEAD v2 text: he removed the "$20" words, added a hook and a tail (`projects/speed-bought-mom-a-house/BRIEF.md:14, 51-52`, `DELIVERY.md:3-8` and the 0-32.82 s table at `DELIVERY.md:20-31`). The source spans are in `build/make_timeline.py:32-40` (`HIS` table, in-point + timeline duration = out; my arithmetic for the outs, rounded to 0.01 s). Aspire is `_Or7gHGYb9Q`; P1 = `yt/P1_1505-1635.mkv`, P2 = `yt/P2_4320-4510.mkv`.

| Delivered piece (timeline s) | Source file time (s) | Episode (audio) time | Words |
|---|---|---|---|
| hook 0-2.12 | P2 5.33-7.45 (`make_timeline.py:39`) | about 2599.3-2601.4 (P2 + 2593.99, my arithmetic; the offset drifts about 1.4 s inside P2 per `SEQUENCES.md:71`) | "About 15, I was making around six figures." |
| 2.12-3.37 | P1 30.35-31.60 (`h1`) | about 999.2-1000.5 (P1 + 968.87 from `SEQUENCES.md` beat 1) | "Like, look, mom, this is my" (the "$20 ... paycheck" words are skipped: gap 31.60-32.58) |
| 3.37-8.17 | P1 32.58-37.38 (`h2`) | about 1001.5-1006.3 | "Google AdSense paycheck ... wasn't really clicking with her" |
| 8.17-11.45 (slot A on a photo, then face) | P1 71.32-72.83 (`A`) and 73.33-75.10 (`h4`) | about 1039.7-1043.4 (P1 + 968.35) | "I left [you know] because she didn't want that going on around her house" |
| fireworks 11.45-17.48 | not Aspire: FW file 136.20-139.32 and 139.58-142.50 (`h5`, `h6`) | n/a | mom off camera, "turn that stream off" |
| 17.48-19.93 | P1 81.33-83.78 (`h7`) | about 1049.7-1052.1 (P1 + 968.37) | "I moved in with my dad ..." |
| 19.93-25.28 | P1 50.55-52.65 (`h8`, `h9`), 53.32-55.10 (`B`), 55.38-57.30 (`h11`) | about 1019.4-1026.2 (P1 + 968.89) | "I love my mom ... she made my career" |
| 25.28-29.37 | P2 75.02-75.70, 75.90-76.78 (`h12`, `h13`), 85.75-86.98, 87.50-88.78 (`h14`, `C`) | about 2669.0-2670.8 and 2679.7-2682.8 (P2 + 2593.99) | Emma: "Have you bought like a house?" / "I bought my mom a house." |
| tail 29.37-32.82 | P2 89.40-90.63 and 93.33-95.55 (`make_timeline.py:40`: 74 and 133 frames at 60 fps) | about 2683.4-2684.6 and 2687.3-2689.5 | "Then I bought my dad a car." / "Then I bought my dad a house again." |

  Planned LEAD v2 (`SEQUENCES.md` LEAD v2 table, `BUILD-BRIEF.md:46-52`) had P1 30.34-37.36 incl. the "$20" words and an `A` time column 999.21-1006.23, 1039.67-1043.43, 1047.66-1052.12, 1019.44-1026.15, 2669.02-2670.72, 2679.76-2682.73. The delivered ranges sit inside the same bands.
- **None of the five P4 spans were used.** P4 file 6.0-108.5 = episode 1242.59-1345.09 (my arithmetic, +1236.59). The build's Aspire spans sit at episode about 999-1052 and 2599-2689, and the fireworks file is not from this episode. P4 appears only as BACKUP 2 ("Speed Can't Buy Gum", `SEQUENCES.md:233-246`), whose beats are the same five spans; no build folder for BACKUP 2 was found. A search of `projects/speed-bought-mom-a-house/` (md, py, json, sh, tsv, txt) for the Aspire P4 file found no use: the delivered timeline table (`DELIVERY.md:20-31`, 0-32.82 s) has no deli, gum, mall, Indonesia, hotel or lonely line, and the build brief lists P1, P2 and FW as its only sources (`BUILD-BRIEF.md:21-23`). Do not confuse the `P4` key in `build/make_timeline2.py:29, 40`: that is `auSbPov16vA_win24.mp4`, a different video. A search of `presets/youtube-shorts/abundance-wisdom/*.md` for "Left His Mom", "Left Mom" and the id found nothing there. Same caveat: no file proves the posted Short is exactly this build.

---

# Part 4. Small facts

## Instagram numbers, reel `DggoVCkNdjG` (@caramelmagazineusa)
File: `research/aw-speed-2026-12-04/IG-LOG.md`.
- **Line 20:** `| 16:33 | post DggoVCkNdjG @caramelmagazineusa (top of #ishowspeed, 2026-12-04T02:28:24Z) "#IShowSpeed is getting candid about the realities of fame ... going to the mall alone to enjoying dinner with his family" (= Aspire L2, fame cost) | loaded | 47.3K / 837 / 1.3K / 2.5K in ~8 h. Comments: "He the MJ of Streaming 🔥" 60; "Low key flex keep going speed" 6 |`
- **Line 21:** `| 16:52 | @caramelmagazineusa /reels/ tiles (views) | 15 tiles | **DggoVCkNdjG (the Aspire fame-cost clip) 754k in ~9 h**; ...`
- Column order, from `IG-LOG.md:3`: "likes / comments / reposts / shares as the post page shows them; views from the Reels tab tiles". So: likes 47.3K, comments 837, reposts 1.3K, shares 2.5K (post page, in about 8 h); views 754k (Reels tab tile, in about 9 h).
- The hour: rows stamped 16:33 (post page) and 16:52 (tile), PKT, 4 Dec 2026. `IG-LOG.md:2` says the stamps are estimates and the ORDER is right, "the times are not". The post time 02:28:24Z and "~8 h" would give about 10:28Z (15:28 PKT); the 16:33 stamp is about 9 h after posting. The log is not consistent with itself on the hour, so give the numbers as "about 8 to 9 h after posting".
- The same numbers are quoted in `SEQUENCES.md:253` ("754k views / 47.3K likes / 2.5K shares in about 9 h") and `SEQUENCES.md:269`.

## Episode time to P4 file time
`research/aw-speed-2026-12-04/SEQUENCES.md:233`: "File time = A − 1236.59 s, measured (two probes, both agree: no drift in P4)." Also `SEQUENCES.md:303`: "P4 ✅ `yt/P4_2030-2225.mkv` | 20:30-22:25 (115 s) | BACKUP 2 beats 1-5 | 1243-1342; V − A = −6.59, constant". (A = the podcast audio time = episode time. V − A = −6.59 means video time is 6.59 s below audio time: 1236.59 − 6.59 = 1230 s = 20:30, where the P4 video file starts.) I checked it myself against the word files: the A word times minus the P4-file word times for the same words gave 1236.6 for 110 words (3 words at 1237.1, 1237.3, 1236.8 each).
