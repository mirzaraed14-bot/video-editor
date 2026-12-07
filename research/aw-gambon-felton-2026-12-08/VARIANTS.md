# VARIANTS (8 Dec 2026, ~01:25 PKT): the beat bank, hooks and orders, BEFORE the advisor call

All times are source-clip seconds, taken from large-v3 word files (`asr/*.words.json`, read with `tools/words_span.py`).
- **A** = `4Jbm-PimVL0`: Felton, Happy Sad Confused. 1080p; the 9:16 crop drops the HSC bug.
- **B** = `J4TfbOV7pLE`: Radcliffe, GQ 2023. Native 1080x1920.
- **C** = `dDGyEsj4vls`: Gambon, The Jonathan Ross Show. HD.
- **F** = `lmlX39gM9-c`: Movieclips, the official HBP tower scene, 1080p. A MOVIECLIPS bug sits bottom left.

**Picture:** CU = the speaker's close-up. WIDE = the HSC two-shot, where Felton is too small for 9:16, so it needs a cover.

## Beat bank
| id | src | in-out | dur | words (verbatim) | picture |
|---|---|---|---|---|---|
| HOOK | A | 239.68-242.99 | 3.31 | "Do you have any idea how much they pay me per day to be here?" (onset measured: "Dear boy," ends 237.90, silence to 239.65, speech from 239.70; the aligner stretched "do" to 237.97) | CU (the cut to CU is at ~238.7) |
| SET1 | A | 139.90-142.28 | 2.38 | "it's draco killing dumbledore it's a big one" | CU to 142.2 |
| SET2 | A | 156.55-163.28 | 6.73 | "because everyone was there on set that day, I must have bumbled my way through the first three attempts" | CU |
| RAD | B | 27.35-32.53 + 34.57-40.67 | 11.28 | "he could make me laugh very, very easily, making me laugh right up until the word action, [cut 'at which point I was pretty much unable to recover,'] and he could just snap into a performance with just inherent gravitas and charm." (full span 22.50-40.67 opens "Michael Gambon could do that to a frustrating degree. He learned that he could, when I was a teenager,") | CU vertical |
| WH1 | A | 20.18-26.74 | 6.56 | "And just before action, Sir Michael Gamble[=Gambon] would whisper in your ear, like, who am I playing again?" | CU to ~26.9, then Josh |
| WH2 | A | 32.61-34.57 | 1.96 | "he's like, wait, wait, wait, wait, wait, where am I?" | WIDE |
| WH3 | A | 50.54-56.46 | 5.92 | "and then action. And he's right on it. He'd jump straight into this... epic performance" | CU |
| TEA | A | 178.43-181.15 | 2.72 | "he asked for a tea break which no one says no to" | CU |
| AIR | A | 195.11-198.25 | 3.14 | "And he invited me out for a breath of fresh air." | CU |
| SORRY | A | 200.19-203.89 | 3.70 | "Which, of course, I went out and just apologised profusely. I said, I'm sorry, sir." | CU (hands over face ~201-203) |
| STARE | A | 209.84-212.64 | 2.80 | "He'd stare at me as if he was pissed off." | CU |
| DEAR | A | 236.38-237.94 | 1.56 | "and then says, dear boy," | WIDE |
| PAY | A | 239.68-242.99 | 3.31 | = HOOK, the callback | CU |
| FERR | A | 244.29-248.89 | 4.60 | "If you keep effing it up at this rate, tomorrow I'll have a new Ferrari." | CU |
| RELAX | A | 261.61-263.62 | 2.01 | "just relax and have some fun." (the sentence opens "And he cares as much as I do to" at 258.85) | CU |
| USED | A | 264.26-266.20 | 1.94 | "And next take, that's the one they used." Source A ends at 269 | CU |
| F-HELP | F | 9.61-10.67 | 1.06 | Dumbledore (film): "Please let me help you." | film CU Dumbledore |
| F-DO | F | 15.39-16.17 | 0.78 | Draco (film): "I have to do this." | film CU Draco |
| GAM1 | C | 196.55-198.15 | 1.60 | "I think I was seven years on those." | CU Gambon (Ross's cutaway "Wow" at 198.23-198.5 is dropped) |
| GAM2 | C | 200.47-203.57 | 3.10 | "And they've been the greatest years of my acting life, really." | CU Gambon |

## Hooks
- **H1** "Do you have any idea how much they pay me per day to be here?" Felton's CU (3.3 s). It is the cold open of BOTH winners: 1.76M, and 1.2M from another telling.
- **H2** "It's Draco killing Dumbledore. It's a big one." then "I must have bumbled my way through the first three attempts" (stakes first, about 9 s to the turn).
- **H3** "Sir Michael Gambon would whisper in your ear, like, who am I playing again?" (the whisper half: about 300K at best, 1/5 of the Ferrari half).

## Orders
- **V1, his sheet order:** H1 → SET1 → SET2 → RAD → WH1+WH2+WH3 → TEA → AIR → SORRY → STARE → DEAR → PAY → FERR → RELAX → USED → GAM1+GAM2. About 70 s of speech, about 73 s cut.
- **V2, story first with a coda:** H1 → SET1 → SET2 → TEA → AIR → SORRY → STARE → DEAR → PAY → FERR → RELAX → USED → RAD → GAM1+GAM2. About 56 s of speech, about 58 s cut.
- **V3, lean, winner-length:** H1 → SET1 → SET2 → TEA → AIR → SORRY → STARE → DEAR(+"dear boy" only) → FERR → RELAX → USED → GAM1+GAM2. About 38.4 s of speech, about 41 s cut.

**Not used anywhere:**
- the "17-year-old" line (Felton was about 20 at HBP);
- "Fuck that up, didn't I?" (a meta aside);
- "He never liked to be called Sir Michael, but Mickey G would..." (an aside);
- "I've done everything I possibly can do to, he's like, just give me a couple more takes" (the speaker is ambiguous).

**Rejected sources:**
- **The 2009 HBP London press conference** (phase9tv parts 1-10, all `sd` per `api/s22.videos.json`): Gambon's "Who kills me?" and "I never laugh", and Radcliffe's "least professional actor I've ever worked with ... and the most respected". It is the anchor test FAIL: the face crop at 3x is mush (`anchor/sheet_anchor.jpg`, bottom right). It is also known only through Nida's re-uploads (`8HA_0PVmTh4`, `vQ0OEYCMRro`), which are competitor re-cuts.
