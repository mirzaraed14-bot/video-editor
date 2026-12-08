# SEQUENCE (8 Dec 2026): Gambon × Felton, "the Ferrari take". TEXT ONLY: no build, no Premiere

**Max effort: done, with two named limits:**
- **Nothing was heard by ear** (we work silent). Every used line has 2 ASR passes.
- **15 untitled tiles from Instagram's "michael gambon interview" grid were not opened** (no captions or alt text; codes in `IG3.md`).

**What was done:**

| Area | Work |
|---|---|
| YouTube | 25 of 25 searches (lane `aw-gambon`), plus `videos` and `commentThreads` reads |
| Instagram | 48 loads over 3 passes (25 + 16 + 7). Pass 3 ran pass 2's 7 unrun loads after the hub's GO (02:00 probe clean): no block, no new hit (`IG3.md`) |
| Downloads | 11 paced pulls |
| Transcription | large-v3 on every source, plus a second pass on every used line: a second large-v3 run on a joined clip for rows 1 and 9-13 (`asr/A_220-268_joined.*`); medium.en for row 6 (`asr/A_tea_*`) and for rows 2-5, 7, 8, 14 and 15 (`asr/second_pass_joined.*`). Two extra re-runs on the whisper line's end |
| Picture | Frames stepped per beat, plus a frame scan (showinfo) of every row's span |
| Audio | LUFS and the noise floor measured; every edge energy-scanned |
| Checks | Anchor test, and a Codex web fact check (`FACTS.md`) |
| Variants | 3 hooks and 4 orders compared |
| Review | 2 advisor calls (Fable). A Sonnet cold read and a scoped Sonnet re-read of the final, with every fix applied (lists at the end) |

## Sources
- **Words:** every line is copied from a word file through `tools/words_span.py` (`SEQUENCE-words.txt`). `[=X]` marks an ASR mishearing, with the word actually said.

| Tag | Source | File |
|---|---|---|
| A | `4Jbm-PimVL0`: Josh Horowitz Clips, Happy Sad Confused; Felton. CinemaBlend reported it on 4 Apr 2026 | `dl/4Jbm-PimVL0_s*.mkv`, 1920x1080, 23.976 fps |
| B | `J4TfbOV7pLE`: GQ, 5 Oct 2023; Radcliffe | `dl/J4TfbOV7pLE_s0-47.mkv`, 1080x1920 |
| C | `dDGyEsj4vls`: The Jonathan Ross Show channel; Gambon on ITV, S3E6, broadcast 22 Sep 2012 | `dl/dDGyEsj4vls_s120-240.mkv`, 1920x1080 |
| F | `lmlX39gM9-c`: Movieclips, the official HBP tower scene; picture only | `dl/lmlX39gM9-c_s0-120.mkv`, 1920x1080 |

- **Times:**
  - Source seconds are the cut points, handles included. Every edge was measured on the waveform, and every span was frame-scanned for camera cuts.
  - Timeline seconds are the position in the Short (`tools/timeline.py`).
- **Build note:** the hook (A 239.63-243.09) crosses the 240 s seam between two pulled sections, so the build takes it from one continuous source file.
- **Layout:** 9:16. Captions sit just under the lips, and labels are low. No music bed. Two subtle subscribe pills, after row 5 and after row 11.

## ▶ RECOMMENDED: his sheet's order, trimmed (52.9 s)
His seven beats, in his order: hook, setup, Radcliffe proof, pre-action trick, tea break, payoff, Gambon closer.

The join is in their own words: Radcliffe's "...right up until the word action," hands straight to Felton's "just before action, Sir Michael Gambon would whisper...".

| # | Timeline | Speaker | Source in-out | Words (verbatim) | Picture / [card] |
|---|---|---|---|---|---|
| 1 | 0.00-3.46 | FELTON (as Gambon) | A 239.63-243.09 | "do you have any idea how much they pay me per day to be here?" | Felton CU. **Hook = claim only:** no label; captions from frame 1, with "PER DAY" coloured. "do" is fused into "d'you": the word file prints "you have any idea" because the aligner smeared "do" across 237.97-239.67. Speech starts at 239.70 and the in-point is in silence |
| 2 | 3.46-5.92 | FELTON | A 139.84-142.30 | "it's draco killing dumbledore it's a big one" | Felton CU. The wide starts at 142.31, one frame after the out. [label low: TOM FELTON on MICHAEL GAMBON (Dumbledore)]: the name lands here, not at row 4 |
| 3 | 5.92-12.05 | FELTON | A 156.53-159.62 [cut] 160.34-163.38 | "because everyone was there on set that day, I must have [pause] bumbled my way through the first three attempts" | **Pause:** the hesitation after "I must have" (159.35-160.44, 1.1 s of silence) is tightened to 0.4 s. Both edges sit at -47/-56 dB, and the joint (tl 9.01) is under the film cover. **[cover]** from "I must have" (tl 8.28-10.63): F Draco CU, wand up, only where his lips are still: F 11.70-13.15 ("help." ends at 11.63, "Don't" starts at 13.29), then 14.30-15.20 (his "I" really starts at ~15.25 on the energy scan, not at the aligner's 14.27). Picture only, all inside one shot (F 11.39-16.81). The card takes over from 10.43. **[card]** take counter 1 ✗ 2 ✗ 3 ✗ on "first three attempts" (tl 10.43-11.95) |
| 4 | 12.05-18.21 | RADCLIFFE | B 26.37-32.53 | "when I was a teenager, he could make me laugh very, very easily, making me laugh right up until the word action," | Radcliffe CU (GQ, clean). [label low: DANIEL RADCLIFFE on Michael Gambon]. The out at 32.53 is a hard edge, because "at" starts at 32.54 (10 ms fade) |
| 5 | 18.21-23.83 | FELTON | A 21.13-26.75 | "just before action, Sir Michael Gamble[=Gambon] would whisper in your ear, like, [pause] who am I playing again?" | Felton CU. **[cover]** on "Sir Michael Gambon would whisper in your ear" (tl 19.74-21.70): F Dumbledore CU 7.56-9.52 (1.96 s, the full slot), picture only. The shot runs unbroken from before F 7.2 to after 9.8, and he is silent from 7.49 ("choices.") to 9.61 ("Please"). Back to Felton for "like, who am I playing again?". The 0.9 s pause after "like," stays (the comic setup). The second pass (medium.en) hears "Sir Michael Gambon". On the clip cut at 26.75 it heard "against?". Both models re-run on A 25.6-27.6, with the audio after the cut, hear "again?". So "again?" stands, in 4 passes, and the out loses nothing. **Split edit at the out:** the camera cuts to Josh laughing at A 26.69 and his laugh starts at 26.78. So the picture ends at 26.69 (the last Felton frame) and the audio at 26.75 (the -43 dB dip after "again?"). Row 6's picture starts 0.06 s early, at A 178.32 (the same Felton CU, checked) |
| 6 | 23.83-27.43 | FELTON | A 178.38-181.98 | "he asked for a tea break which no one says no to so michael gowan[=Sir Michael Gambon]" | Felton CU. **[card]** small clapper "TAKE 3 ✗" (back to the day of the scene), from "which no one says no to" to the row's cut (tl 25.40-27.43). "Sir Michael Gambon" is confirmed by re-transcription (medium.en "Sir Michael Gamow") and an energy scan. The line ends in a dip at 181.95 |
| 7 | 27.43-30.77 | FELTON | A 200.65-203.99 | "I went out and just apologised profusely. I said, I'm sorry, sir." | Felton CU, hands over his face ~201-203. **The in-point moved** from 200.15 to 200.65: this drops the orphan "Which, of course," and the old in-point sat on the tail of "okay" (-34 dB). The new in is the -36 dB dip, 10 ms before "I": a trough inside running speech, so it is a **hard edge with a 10 ms fade-in**. |
| 8 | 30.77-33.72 | FELTON | A 209.79-212.74 | "He'd stare at me as if he was [pause] pissed off." | **[cover]** on the row's cut, tl 30.77-32.67: F Dumbledore CU, listening and stern, F 17.0-18.9 (the shot runs from 16.81 to past 19.3; his lips are still, and Draco is off screen), picture only. It covers "He'd stare at me as if he was" and the first 0.6 s of the pause. Then it goes back to his face for the rest of the pause and "pissed off". The 1.1 s pause stays (the comic beat). Caption "p*ssed off" (call 3) |
| 9 | 33.72-36.27 | FELTON | A 229.01-231.56 | "He offers you a cigarette, a breath of fresh air." | The source is the WIDE two-shot, so **[cover]**: a real Gambon photo (a build-step source; HQ check per the stills rule). Fallback: a 9:16 crop of the wide on Felton |
| 10 | 36.27-37.98 | FELTON | A 236.33-238.04 | "and then says, dear boy," | WIDE, so **[cover]**: the Gambon photo continues (rows 9-10 are 4.3 s of stills). Fallback: F Dumbledore 28.00-29.71, a different shot from row 5's (the shot runs 27.82-30.28, with no dialogue at F 21.4-31.8) |
| 11 | 37.98-42.77 | FELTON (as Gambon) | A 244.21-249.00 | "If you keep effing it up at this rate, tomorrow I'll have a new Ferrari." | Felton CU. Caption "NEW FERRARI" coloured. "effing" stays as said. The in-point moved to 244.21 (-55 dB): speech energy rises at 244.23. **[card]** a Ferrari pop from "tomorrow" (tl 41.23-42.77) |
| 12 | 42.77-44.93 | FELTON | A 261.56-263.72 | "just relax and have some fun." | Felton CU. The source sentence opens "And he cares as much as I do to" (258.85) |
| 13 | 44.93-47.02 | FELTON | A 264.21-266.30 | "And next take, that's the one they used." | CU. **[card]** clapper "TAKE 4 ✓" on "And next take" (tl 44.93-46.47), the payoff of row 6's "TAKE 3 ✗". Then **[cover]** on "they used", anchored on the row's out (tl 46.47-47.02): F Draco CU 16.25-16.80, silent (his "this." ends at 16.17, and the film cuts to Dumbledore at 16.81), picture only. It shows the take itself |
| 14 | 47.02-48.72 | GAMBON | C 196.47-198.17 | "I think I was seven years on those." | Gambon CU (Ross). [label low: SIR MICHAEL GAMBON on the Harry Potter films]: the card carries "those". The in-point moved to 196.47 (the onset is at 196.49). C 196.38-196.48 sits at -28 to -32 dB, above C's -39.7 floor, so it is a **hard edge with a 10 ms fade-in**. The out is in silence (-55 dB at 198.13-198.19). Ross's "Wow" at 198.23 is dropped |
| 15 | 48.72-52.89 | GAMBON | C 200.42-204.59 | "And they've been the greatest years of my acting life, really. They've been fantastic." | Gambon CU to the end. The out is in silence (-50 dB at 204.54-204.60). Ross's "In what way" starts at 204.61 |

- **[cut] marks:** a hard cut between every row. Inside a row the source runs continuously, except row 3's tightened pause.
- **Picture:** the film covers (F) are picture only, and they sit only on spans where the on-screen face is NOT speaking (A/V sync rule). The film audio carries the score (-29.5 LUFS with music) and is never used.
- **Length:** 52.9 s, against the winner's 39 s (`api/s25.videos.json`: PT39S) and dns's 52 s.
- **Face cam ≤4 s without an overlay:** met with the cards in rows 6, 11 and 13. Labels hold 2.5 s (row 2's for its whole row). The longest run with no card, cover or label is 3.70 s (rows 5-6, across a jump cut), and a cut to another speaker resets the count. Runs: 3.46 / 2.36 / 3.66 / 1.53 / 3.70 / 3.34 / 1.05 / 3.25 / 2.16 / 3.37 s.

## Where this departs from his sheet
1. **Beat 3, Radcliffe:** the tail "[at which point I was pretty much unable to recover,] and he could just snap into a performance with just inherent gravitas and charm" (B 32.54-40.67) is dropped.
   - The join only works if Radcliffe ends on "action,".
   - The tail adds 6.1 s.
   - `VARIANTS.md` had planned a clean [cut] inside it.
2. **Beat 4, the whisper:** "and then action. And he's right on it. He'd jump straight into this... epic performance" (A 50.54-56.46, with the set going silent) is dropped.
   - Its edge runs straight into "He'd" with no gap, so it has no clean out.
   - It adds 5.9 s.
3. **Beat 5, the tea break:** 51 s of source becomes 12.4 s (rows 6-9). "Breath of fresh air" (A 195.11) and "I promise you, I've rehearsed the lines" (A 215.48) are cut. The cigarette line is kept, a 3,585-like comment on dns.
4. **Beat 6, the payoff:** it does not repeat the hook line.

## RUNNER-UP: the lean, winner-length cut (41.1 s)
- **The cut:** the recommended cut without rows 4-5 (Radcliffe and the whisper): rows 1 → 2 → 3 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 14 → 15, timeline 0.00-41.11 (`tools/timeline.py`, LEAN).
- **Gain:** it is tighter, and it is the proven length.
- **Cost:**
  - It loses the two "more and different" voices: Radcliffe, and the whisper half proven at ~300K.
  - Gambon's name is never said aloud before row 6, so row 2's label carries it alone.

## Hooks compared
| Hook | Words | Evidence | Verdict |
|---|---|---|---|
| **H1 (chosen)** | "do you have any idea how much they pay me per day to be here?" | The cold open of both winners: 1,757,791 (Fabian, `api/s25.videos.json`, read 8 Dec 01:15) and 1.2M (dns) | **Chosen.** Risk: the same first 3 s as two Shorts from the last 2 weeks ("seen it") |
| H2 (runner-up) | "it's draco killing dumbledore it's a big one" + "...bumbled my way through the first three attempts" | Stakes first. No Short opens on it (searched in s01-s25) | A fresher first frame, but ~8 s to the turn |
| H3 | "just before action, Sir Michael Gambon would whisper in your ear, like, who am I playing again?" | The whisper Shorts reach 301,175 / 280,563, about a fifth of the Ferrari half | Rejected as a hook. It is used mid-cut |

## Orders compared
- **V1, his sheet in full** (73 s): rejected.
  - It is too long and repeats the hook in the payoff.
  - The snap tail cannot be cut cleanly.
- **V2, story first with a Radcliffe coda** (58 s): rejected.
  - It is neither his order nor the proven length.
  - It puts 11 s after the punchline.
- **Recommended** (his order, trimmed, 52.9 s) and **runner-up** (lean, 41.1 s), as above.

## Defaults on every smaller call
1. **"17-year-old" (A 222.51):**
   - Felton was 20 during HBP filming: born 22 Sep 1987, principal photography 24 Sep 2007 to 17 May 2008 (Codex web check, `FACTS.md`).
   - **Default:** the line is cut, and no age appears on a card.
2. **The tea break** (his sheet: 2:57-3:48, 51 s of source):
   - **Default:** 3.6 s ("he asked for a tea break which no one says no to, Sir Michael Gambon"), plus the apology, the stare and the cigarette: 12.4 s for the whole beat (timeline 23.83-36.27), against the winner's 39 s for the whole Short.
3. **Swear words in captions:**
   - **Default:** the audio stays as said. The captions read "p*ssed off" and "effing" ("effing" stays, per the brief).
   - "Fuck that up, didn't I?" (A 233.08) is never used. "taking a piss" (A 250.63-258.15) is not in the cut.
4. **The cigarette:** not a drug or self-harm word. **Default:** said and captioned as is.
5. **The Radcliffe (B) and Gambon (C) voices:**
   - Both are real (transcribed twice, picture checked) and on-story.
   - **Default:** keep both.
   - Radcliffe confirms the habit and hands off to the whisper in his own words.
   - Gambon closes on the years. His line is about the Harry Potter years, not this take, so it is a warm close joined by a label card, not a reply to Felton.
6. **The film line "Please let me help you"** (F 9.61-10.67, the winner's ending): **default off.** His Gambon closer stands, and the film is picture only.
7. **Row 3's pause:** **default: tightened to 0.4 s** under the cover. Alternative: keep the full 1.1 s (+0.7 s).
8. **Overlap with aw-hp-angle Variant E "Draco's Wig Made Him CRY"** (lock 90K, still waiting on his call):
   - Both are Felton/Draco Shorts.
   - **Default:** if both ship, this one goes first (two outside 1M+ Shorts on this exact story in 13 days), and E goes at least 7 days later.
9. **Title (≤5 words):** **"Dumbledore Saved Draco's Worst Take 🥹"** (5 words, 35 characters). Alternative: "Gambon's Ferrari Joke Saved Felton".

## Gate statement (PITCH-CHECKLIST § 0)
| Gate | Result | Evidence |
|---|---|---|
| G1 Quotable image | PASS | "dear boy... tomorrow I'll have a new Ferrari"; "who am I playing again?" (A, quoted above) |
| G2 What's on screen | PASS (partial) | The official 1080p film shots of the tower scene cover the story (F). There is no BTS of the actual take. The cigarette cover needs a real Gambon photo (build step) |
| G3 Tone | PASS | A light podcast telling with laughter and a warm mentor story. Gambon's close is gentle |
| G4 Freshness | PASS as proof, with a named RISK | THIS story: 1,757,791 (`dpaJPydk5bE`, 25 Nov) and 1.2M (`KVqLtG2FRJU`, 3 Dec), plus Felton's own IG reel at 2.6M. Our join (Ferrari + whisper + Radcliffe + Gambon's own voice) was not found in 25 searches. **Risk:** a third telling within 13 days of two visible wins; the "same pair within 10 days of a visible win" rule gives 4 lost, 2 won. **Own channel:** `AW-SHORTS-NOW.md` (14 Nov listing) has no Gambon or Felton row. `RESULTS.md` holds AW's "Harry Potter Thought Snape HATED Him 💔" (12 Nov, the Rickman/Gambon prank on Radcliffe; 141,006 per `research/aw-hp-angle-2026-12-04/README.md`): a different story, so this is not a repeat |
| G5 Facts | PASS | **Primary:** Felton himself (A). **Other tellings agree:** the Phelps show (2020); the 2022 memoir (it says "by next week" where A says "tomorrow"; we use A's words); the dns stitch ("three or four takes" where A says "first three attempts"; our card uses A's number). **No dispute found** (Codex web check, `FACTS.md`). **Last 12 months:** Felton plays Draco on Broadway through 3 Jan 2027, and there was a minor necklace backlash on 24 Nov 2026. Radcliffe's *Every Brilliant Thing* closed 24 May 2026, and he commented on the HBO series on 10 Nov 2026. Gambon died Sept 2023 (AP, `api/s25.videos.json`). **ASR:** large-v3 on every used line, plus a second pass on every used line. The second pass agrees word for word on rows 2-4, 7, 8, 14 and 15, and confirms "Sir Michael Gambon" in row 5. Its one split ("against" vs "again" in row 5) was settled by re-running both models with the trailing audio: "again?" (`asr/A_whisper_end.*.txt`). **Not heard by ear** (we work silent) |
| Judgment | PASS | The viewer holds "Dumbledore = grave legend". The reversal: a joker who took the pressure off. Real comments: 682 likes on "He took the pressure off him" (dns); 98 on "Dumbledore spitted some wisdom irl" (Fabian); 27 on "the ultimate prankster" (`cqVrG0_o2J0`); and the 12.5M Gambon-Rickman prank video's top comments |
| Shape | PASS, with a note | **One arc:** Felton freezes on Draco's biggest scene → the legend who jokes right up to "action" takes him outside and jokes about his day rate → the next take is the one in the film → Gambon: the greatest years of his acting life (warmth, plus the wound of his death in 2023). The Radcliffe-to-Felton link is in their own words. Gambon's close is joined by a label card |
| Source quality | PASS | **Anchor test** (`anchor/sheet_anchor.jpg`): A, B and C are above the Prince panel at delivery size; the 2009 press-conference SD is rejected. **LUFS:** A -15.9 to -23.8, B -19.0, C -24.4. **Gap floor:** A -43 dBFS, C -39.7. **Voices:** first-party only. **Originals only, no competitor re-cuts:** Josh Horowitz Clips, GQ, the Ross channel and Movieclips. **No minors:** everyone is an adult, and the HBP cast was 18+. **Bugs:** the HSC bug is cropped out by 9:16, and so is the MOVIECLIPS bug (bottom left). **Geo:** all files downloaded from this machine, so none is geo-blocked |
| Proof | PASS for beat 1; WEAK for W, R and G | **YouTube:** 1.76M, 1.2M, 301K, 281K. **Instagram, beat 1:** Felton's reel at 2.6M / 323.7K. **W:** none in 3 passes and 7 phrasings. **R:** no GQ reel; the related prank reels have 291K / 241K / 173K likes. **G:** one loose match (`DNEIZaUMqkj`, 229 comments, 1.2K reposts, line unverified). **Pass 3** (7 loads after the hub's GO): 5 queries returned "No results". "michael gambon interview" gave 15 untitled tiles, not verified. Felton's reel `Cj5wXJmA4JG` still reads 323.7K likes |
| His rules | PASS | Censor default (call 3). No music bed. Two subscribe pills. Labels low, captions under the lips. Title ≤5 words. Face cam ≤4 s with the build notes (see Length) |
| Why interesting | | Dumbledore himself turned Draco's worst day on set into the take you saw, with a joke about his day rate, and the man calls those years the best of his acting life |

## Locked prediction (recommended cut)
**Lock (judgment, anchored on the base rates below, not computed from them):**
- Centre **140K**, range **30K-1.1M**, **P(≥500K) = 0.14**.
- Runner-up (lean): centre 120K, P 0.12.

**Base rates:**
- AW non-MJ: 3 of 41 at 500K+ since 1 Aug (`research/aw-mj-viral-2026-12-02/WINNERS.md:34`).
- AW HP: Oldman/Sirius 1,069,159 (an HSC source, and the only HP winner), Radcliffe "HATED" 141,006, Snape 37,267 (`research/aw-hp-angle-2026-12-04/README.md`).

**What lifts it:**
- The outside proof on THIS story is the strongest of any AW pick this month: 1.76M at 30x Fabian's median, 1.2M at dns's norm, and 2.6M on Felton's own Instagram.
- Gambon's own voice is new.

**What caps it:**
- The third telling with the same cold open in two weeks.
- The weak Instagram proof for the added beats.

**Biggest failure:** "seen it" at the hook.

**Pre-mortems:**
- **5K:** YouTube tests it on HP-Shorts viewers who saw Fabian or dns. They swipe on the identical first line, and the Radcliffe/whisper middle (12-24 s) sags before the tea break.
- **5M:** this becomes the definitive version because Gambon himself closes it. The "I can hear him" and RIP comments, plus Felton's Broadway Draco and the HBO series news, keep HP/Felton content hot.

## Cold read (Sonnet, 8 Dec ~01:45): fixes applied
| Finding | Fix |
|---|---|
| 1. Max-effort statement missing | Added at the top. IG pass 3 then ran the 7 unrun loads after the hub's GO |
| 2. Row 7 opened "Which, of course," with no antecedent, and its in-point sat on the tail of "okay" | In-point moved to 200.65 |
| 3. G5 overstated the ASR ("two passes agree") | A second pass was run on rows 2-5, 7, 8, 14 and 15 (medium.en, 01:51). It agrees, and its one split is settled (G5) |
| 4. Row 1's "do" | Annotated |
| 5. Clipped onsets | Row 11 in at 244.21. Row 14 in at 196.47. Row 13's cover is F 16.25-16.80 (a frame scan showed the film cuts at 16.81, so the suggested 16.4-17.0 would have flashed Dumbledore) |
| 6. Unnamed pauses | Row 3 tightened (call 7); rows 5 and 8 kept and named |
| 7. Gambon named late; sheet departures unnamed | Row 2's label names him; the departures section was added |
| 8. Own channel; Fabian count; lock basis | Own-channel line in G4; the count cited to `api/s25.videos.json`; the lock labelled as judgment |
| 9. Row 10's fallback reused row 5's shot | Now F 28.00-29.71 |

**Also found here:** row 5's out ran 3 frames onto Josh's cutaway and the start of his laugh. It is now a split edit (row 5).

## Final advisor call (Fable, ~02:00): fixes applied
- Every cover now fills its slot or is anchored on a row cut (rows 5, 8 and 13).
- The winner's length is 39 s, read from the file.
- The face-cam cards are in rows 6, 11 and 13, with the run list under Length.
- Rows 7 and 14 have hard edges with 10 ms fades.
- The ASR models are named from each file's `model` field.
- 141,006 is cited to its own file.
- After these, a scoped Sonnet re-read.

## Scoped re-read (Sonnet, ~02:10): verdict "fix first" on 2 defects, both fixed
1. **Row 3's cover ran 50 ms into Draco's "I" (~15.25).** It is now F 11.70-13.15 + 14.30-15.20, so the cover runs tl 8.28-10.63.
2. **Row 6's card led "which" by 0.1 s.** It now starts at tl 25.40, so the longest face-only run is 3.70 s.

Also confirmed: every timeline against `timeline.py`; row 3's joint and row 7's in-point; every cover inside one film shot; the header counts and models; the face-cam runs; the winner's PT39S.
