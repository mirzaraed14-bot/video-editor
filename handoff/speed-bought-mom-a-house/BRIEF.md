# BRIEF: "Speed Bought Mom A HOUSE 🥹" (AW Short): STOP 2, the finish

## ▶ STATUS: resume here
- 5 Dec ~01:30: v2 DELIVERED (calm head tracking, his "Build Fix 2"); `Speed Bought Mom A House v2.mov` in both export folders. `DELIVERY.md` § v2, `RUN.md` top block.
- 4 Dec ~20:23: finished Short DELIVERED, waiting for his review. `DELIVERY.md` = what is in it and his open calls; `RUN.md` = state. Added at QA: the fireworks band reframed (stream's social bar + dark top strip gone), first subscribe pill lifted off the bottom bar.
- 4 Dec ~19:00: Affan sent the walkthrough + "start the build". Walkthrough read, live sequence read (read-only, 18:39-18:40). Next: catalog pass + research (below), then the code build from the live read. See `RUN.md` for the job state.
- **Premiere stays read-only** (advisor + 14 Nov practice): the Short is code-built from the live read-back and rendered; his sequence is not written to and does not carry the new hook / dad lines.
- Re-run `premiere/read_window.py probe.js probe.live.out` before the timeline lock AND before delivery; if he moved anything, rebuild from the new read.

## HIS TELLA (4 Dec ~18:27-18:32, 5:06) https://www.tella.com/video/ishowspeed-video-editing-tutorial-1chwek25
Downloaded without a browser: `guide/dl/guide.mp4` (34.6 MB, from prod-stream.tella.tv). Transcript small.en CPU: `guide/work/guide.small.en.txt` (+ words json). Frames: `guide/sheet1..8.jpg` (`analysis/guide_sheet.py`).

### What he asked for (his words, lightly cleaned; walkthrough seconds)
1. (15-56) "I've removed the $20 part and you're going to use the hook: 'I made six figures at the age of like 15'. He says something along the lines of that inside the same podcast. Use that as the starting bit, then continue... we don't want people to know [it was $20]: frame it as the six figures was the Google AdSense paycheck, because 'first six figures at 15' is a better hook."
2. (62-76) "little trim here" (he made it himself).
3. (77-108) "Here you will use an old image of Speed, with his dad. I believe we've already made this type of short before, so pull the picture from there, but if you find a better one where he moves in with his dad, a picture with his dad in his dad's house... **that white box, glowing edges, inside it a picture, and the rest of the background blurred**." (slot A, he dragged it to V2)
4. (108-133) "What's going on around her house: **put a lower third when this happened**, and obviously **this will be in the letterbox format**." (the fireworks clips selected on screen at 128 s)
5. (133-161) "So at the age of around 15... we're gonna cut this part" (he cut "So at the age of around 15," and "you know").
6. (162-180) "Have you bought like a house? My first big purchase was I bought my mom a house." (he razored the pauses himself)
7. (180-196) "**Then we put the part where he says 'I also bought a car for my dad' and 'then I bought a house for him also'**, something like that. Make sure you put those bits in."
8. (197-207) "'I bought my mom a house': **if you can find an overlay of Speed with his mom in front of the new house, that would be insane. Same with the dad and the dad's house.**" (slot C, dragged to V2)
9. (213-246) "'...put her out there... she ruined my career, she made my career': **here put another overlay of Speed with his mom**." (slot B, dragged to V2)
10. (246-303) "Classic Abundance Wisdom style. **Really lock the editing; you slip here and there.** Do some more cool editing effects: we want our editing improved creatively and overall **by 5 % every time**; more creative effort and really cool visuals = people subscribe more, makes the channel unique. **Start the edit now**, but don't forget the roots of the Abundance Wisdom style."

## HIS CUT = the live sequence "Speed Bought Mom A House - raw cut" (ABW11), read 4 Dec 18:39-18:40
Active sequence ours, playhead 21.367 s, end 27.250 s, no transitions, speed 100 % on all. Raw: `premiere/probe.live.out`, `premiere/readback.his-live-1840.tsv`.
**Source span = in-point + timeline duration. Premiere's outPoint column over-states every tail by 0.20-0.25 s: never use it** (P1 83.9999 would let in "and I" + the ad read).
P1/P2 = `seq_src/sbm_p1_v1.mov` / `sbm_p2_v1.mov` seconds. FW = `projects/speed-kicked-out-three-peat/mom/local/E_fireworks_room.mp4`.

| # | tl in-out | src | in + dur | track | words (word files) |
|---|---|---|---|---|---|
| 1 | 0.000-1.250 | P1 | 30.350 + 1.250 | V1 | "Like, look mom, like, this is" |
| 2 | 1.250-6.050 | P1 | 32.583 + 4.800 | V1 | "Google AdSense paycheck. Like, look, look, look, this is my paycheck. But it just wasn't really clicking with her." |
| A | 6.050-7.567 | P1 | 71.317 + 1.517 | **V2 slot** | "I left [you know] because" |
| 4 | 7.567-9.333 | P1 | 73.333 + 1.767 | V1 | "she didn't want that going on around her house." |
| 5 | 9.333-12.450 | FW | 136.200 + 3.117 | V1 | mom "What the f*ck is you doing?" / "I didn't know" |
| 6 | 12.450-15.367 | FW | 139.583 + 2.917 | V1 | "Oh my God... stop... Turn that stream off!" (ends 142.50; "out/off" ends ~142.58 by ASR: **his trim, flag, don't fix**) |
| 7 | 15.367-17.817 | P1 | 81.333 + 2.450 | V1 | "I moved in with my dad, continued my streaming career," |
| 8 | 17.817-18.633 | P1 | 50.550 + 0.817 | V1 | "and I love my mom," (ends 51.367; "mom" ends 51.41: **his trim, flag**) |
| 9 | 18.633-19.467 | P1 | 51.817 + 0.833 | V1 | "and I don't want to" |
| B | 19.467-21.250 | P1 | 53.317 + 1.783 | **V2 slot** | "maker put her out there as like," |
| 11 | 21.250-23.167 | P1 | 55.383 + 1.917 | V1 | "she ruined my career because she made my career." |
| 12 | 23.167-23.850 | P2 | 75.017 + 0.683 | V1 | Emma "Have you bought" |
| 13 | 23.850-24.733 | P2 | 75.900 + 0.883 | V1 | Emma "like a house?" |
| 14 | 24.733-25.967 | P2 | 85.750 + 1.233 | V1 | "my first big purchase" |
| C | 25.967-27.250 | P2 | 87.500 + 1.283 | **V2 slot** | "was I bought my mom a house." |

V1 10/11 meet at a sub-frame (my beat-5 fix, STOP 1): round every edge to whole 60 fps frames in the build.

### To add (my part)
- **Hook, before span 1:** P2 ~5.33-7.50 "About 15, I was making around six figures." (words 5.36-7.42 mezz time; 1.4 s pause before "About" in the video). Frames + join ASR to check.
- **After span C:** P2 ~89.38-90.62 "Then I bought my dad a car." and ~93.30-95.15 "Then I bought my dad a house again." (skip "That was the first big purchase" 90.80-93.34). "again" = one-word trim option to flag.

### Overlay slots
- **A:** old photo of young Speed with his dad (dad's home if possible). Start from `projects/speed-kicked-out-three-peat/assets/photos/ig/SOURCES.md` (ranked: Christmas crop ~14-15 at dad's home, no children, shipped 14 Nov).
- **B:** photo of Speed with his mom.
- **C:** Speed with his mom in front of the new house. "If you can find": only a REAL picture; never generate one; say so and fall back if none.
- **Dad lines:** dad / dad's house picture, real ones only.
- Style of all photo slots: white box with glowing edges, the picture inside, background blurred (his words, item 3).
- **Fireworks (spans 5-6):** letterbox format + lower third saying when: default **date only** (JULY 4, 2022); the age line is his call (an on-screen "17" fights the hook's "15"). Re-check the chat column on every final frame (the letterbox changes the crop). f-word audio: as the 14 Nov file shipped it; caption F*CK.

## Catalog pass (4 Dec ~19:10, before any edit; CLAUDE.md learning loop #5)
Read all of `research/effects-catalog/CATALOG.md` (FX-01..81) and looked at all 137 stills (`guide/work/catq_0..3.jpg`, composed from `projects/harry-potter-prank/proof/catalog/cat_00..13.jpg`).

**Last AW Shorts leaned on:** 14 Nov Speed: FX-71, FX-58, FX-78-lite, FX-40 creep, impact/shake, ticking year label. MJ LAST Tour (4 Dec): FX-42 idea, FX-41/04 era in the label, FX-80, FX-50. Earlier: FX-23, FX-55, FX-17/26/34, FX-37, FX-43.

**Format research (files on disk, read 4 Dec by the research session):** the arc's biggest Short, Wholesome Wendy "Speed Bought His Mom A House 😭" 11.3M (24 s), has top comments asking for the dad side ("Bro what about the dad", "Dad deserves the house not the mom"): his dad lines answer that. The 28.8M "The Side of iShowSpeed Nobody Talks About" top comment praises him for respecting the mom who did not support him: our "she made my career" turn. (`research/aw-speed-2026-12-04/CANDIDATES.md`.)

**Moves in this build (inside the AW house look; his items first):**
- **Hook = a six-segment gold meter under SIX FIGURES** (built; it replaces the planned FX-13 giant "15"): six places fill left to right as he says it, then one soft bloom. No number and no money word. His framing ask is about the six figures, so the accent sits there, not on the age. NEW on AW.
- **His photo slots = FX-29 Float Frame + FX-33 Dust Void Drop** around his own spec (white box, glowing edges, picture inside, blurred background): the card settles with a small tilt, the edge glow breathes, sparse film dust, one glass light sweep, background drifts the other way. NEW on AW.
- **Fireworks = letterbox + date lower third + FX-58** speaker-coded mom lines (italic gold), as the 14 Nov file.
- **The turn "ruined → made":** RUINED gets a drawn strike (FX-55 mark applied to a caption word), MADE lands gold with a soft bloom. NEW on AW.

**Fit but not used:** FX-71 counter (just used) · FX-42 kin tag (captions already say mom/dad) · FX-43/FX-37 on the photos (a double exposure blurs faces) · FX-41 giant year (used 3× lately) · FX-15 ink bleed (fights the gold look).

**Better than the 14 Nov Speed Short:** the six-places hook meter, the animated dust-void photo cards (the 14 Nov card was still), and the ruined→made caption turn (all first on AW), plus the audio limiter latency fix and a per-caption sync table.

## Guards
- No on-screen text or graphic claiming more than the spoken words (no "$20" card, no "six-figure check" graphic). Captions = exactly what the final mix says.
- AW house rules: captions kit (3 words, colour 1/3, no , . ), subscribe CTA twice mid (README § 12), NO end screen, NO music bed, POP grade as AW (README § 6), head steady, faces never washed, labels low, no stray frames at overlay edges, SFX audible on every graphic but voice first.
- Never save or export from his Premiere. Never write to his sequence. Silent work (no playback).
- Deliver renders to the AW Exports folders (never C:).
- Open items for the delivery note: the $20 framing consequence (once), "again", his two clipped word tails, age line on the fireworks label.
