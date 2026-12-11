# Arabella's span in ET `F10Zl6Gp3gc` (1080×1920, 29.97 fps; file ../aw-hp-newcast-2026-12-09/src/F10Zl6Gp3gc_s0-120.mkv)
Sheet: `sheet_F10_arabella_20.9-34.1_2fps.jpg` (2 fps, 20.9-34.1 s).

- **On camera for every word.** There is no cutaway in 21.1-33.8. One locked shot (medium-wide, seated, red tracksuit). The face sits
  at about y200-550 at full scale.
- **ET burn-ins:**
  - ET logo, top right (same place as in Dominic's span: x896-987, y170-263).
  - ET word captions at about y1400-1500.
  - **A photo card of young Emma as Hermione** (Chamber-era still) over her lap, about 21.4-24.9 s, top edge about y1016 as in
    Dominic's span. Not measured frame by frame yet.
  - The window y0-1000 removes the card and the captions, as in the earlier lane's proof. Card clearance is still to prove on
    these frames with `tools/window_proof.py` (earlier lane).
- **Words: ASR (medium.en, earlier lane) vs ET's own burned-in captions.** Three differences to settle by a second ASR pass:
  1. 21.546-21.646: ASR "Emma", ET caption "**Em**". The word lasts only 0.10 s, which is consistent with "Em".
  2. 30.657-31.098: ASR "So, you know,", ET caption "**So yeah**".
  3. 33.04-33.141: ASR "if I ever meet **you**", ET caption "and if I ever meet **her**".
- **Gestures:** big hand moves at 28.2-29.3 ("because I was a big Harry Potter fan").

## Tie-break (10 Dec 21:29, `asr/arabella_models.log`; four independent reads, the two medium.en runs counted as one)
| Word | medium.en (×2) | medium (multilingual) | small.en | ET's burned-in caption | Settled |
|---|---|---|---|---|---|
| 21.55 "Emma" / "Em" | Emma | Emma | Em | Em | **Unresolved, 2-2.** Written "Em[ma]". Not in the O2 span |
| 30.66 "So, you know," / "So yeah" | So, you know | (none) | so | So yeah | **Unresolved.** The cut starts at "hopefully" (31.118) to avoid it |
| 33.04 "meet you" / "meet her" | you | her | her | her | **"her", 3-1.** She speaks about Emma, not to her |
Mouth frames (`proof/mouth_F10_*.jpg`) settle neither: "Emma" and "Em hasn't" make the same open-closed-open lips, and 33.0-33.2 shows
no clear lip rounding for "you", so they lean weakly toward "her".

## Card clearance, proved frame by frame (10 Dec 21:47, `tools/window_proof.py` on 21.0-25.3, 129 frames)
- ET's young-Hermione photo card is on screen from **21.467 s to 25.004 s**. Its top row never rises above **y1031**, so it stays
  31 px below the y0-1000 window.
- Straight-edge share inside y900-1000 is 0.0 on every frame. The up-to-82 bright pixels there are her white jacket zip puller,
  not the card (`window_edge_24.0_y860-1120.jpg`, red line = y1000).
