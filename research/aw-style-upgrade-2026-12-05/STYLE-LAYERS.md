# STYLE-LAYERS: what to add on top of the AW base style (5 Dec 2026)

Affan's ask (relayed by the hub, 5 Dec): keep the theme, ADD layers on top of the base style, so a Short feels expensive
and hard to copy, and a viewer thinks "I have to subscribe". The bar is the Speed edit
(`projects/speed-bought-mom-a-house/`, v2).

**Watch first:** `demos/BEFORE-AFTER.mp4` (44 s; a copy is in `X:\Claude Projects\Exports\aw-style-upgrade-BEFORE-AFTER.mp4`).
Each layer plays the same span twice: the shipped v2, then v2 plus the new layer. The six single demos are in `demos/`.

Sources for every number below:
- `REFS.md`: the reference Shorts stepped frame by frame, with views from `api/latest_shorts_500k.txt` and `api/v_<channel>.json` (YouTube Data API, read 5 Dec).
- `ig/IG-LOG.md`: Instagram grid and post numbers.
- `demos/work/timings.txt`: measured render times.
- `demos/work/qa.txt`: picture match, frame alignment, loudness and SFX levels (`demos/tools/qa.py`).
- The Speed job's own files (`captions/captions-plan.json`, `RUN.md`).

---

## 0. Read this first: what the evidence says about more layers

**AW's own winners are LOW-layer.** Six of AW's latest 50 uploads are above 500K (`api/latest_shorts_500k.txt`):
- MJ's Mother Refused To See His Body, 2,020,260 views;
- MJ's Daughter, 1,538,787 views;
- Oldman Sirius, 1,120,744 views;
- MJ Became The BEST Dad, 635,890 views;
- How MJ's Family Found Out, 598,198 views (sheets made, not read in detail);
- MJ's Son Saw His Dad AGAIN, 572,659 views (06cXi5cJXMQ, not stepped through).

The four read in detail (`REFS.md` § AW's own) are mostly a face, captions at the lips, letterbox inserts and name tags.
Two of them carry the two subscribe pills, and one has a single colour drain. None has motion-graphic cards.

The rest of the lane is the same:
- **Bolt "Fastest Mascot", 21,947,428 views:** no motion graphics before 49.5 s and one flash on the payoff.
- **Bucketz, 580k on Instagram:** a plain square source.

What this means:
- **In this lane, nothing yet shows that more layers bring more views.** The story and the footage win.
- So **every layer below is a hypothesis.** It earns its place only if it (a) rides a story beat that the words already
  make, (b) never covers the face on an emotional line, and (c) never slows the story down.
- Cap: **at most 3 new layers per Short.** Every layer is used where its beat exists, never "because we have it".
- The premium evidence comes from outside the lane:
  - Cleo Abram, 4,353,582 and 9,985,345 views (plus 3.4m on Instagram);
  - Zack D. Films, 30,726,719 views (plus 10.3m on Instagram);
  - Johnny Harris, 8,541,383 views;
  - Magnates, 2,030,029 views;
  - and three LONG-FORM doc videos, for the grammar only: SunnyV2 9,105,949 views (8:38), Moon 3,066,448 (18:29) and ColdFusion 2,931,018 (26:23).
- Those channels win with layers that **show what the words say**: a number you can see, a hidden answer, a label riding its
  subject. They do not win with decoration. Every layer below was chosen on that test.
- How to find out whether it works for AW: § 7.

## 1. The bar: what the Speed Short (v2) already carries

From `projects/speed-bought-mom-a-house/build/finish.py` and its `RUN.md`:

- **The house engine:**
  - Topaz;
  - the head lock;
  - the README § 3 push-in, one per shot change;
  - the § 7 transitions (cyan blur, peach exposure, purple dip);
  - his AE grade;
  - glow bars on the letterbox;
  - the CapCut caption pass.
- **Graphics:**
  - the **photo cards** (`box_layer`, `card_*`): a white box with glowing edges and the picture inside; it settles with a small tilt, the edge glow breathes, dust drifts and a light sweeps the border;
  - the **six-segment gold meter** under "SIX FIGURES" (`meter_mg`);
  - the **date lower third** "JULY 4, 2022" (`lower_thirds`);
  - the **RUINED strike** and the **MADE / MOM A HOUSE gold bloom** on the captions (`cap_fx`);
  - **FX-58 speaker subs** for his mom;
  - **Emma reaction cutaways** (README § 13);
  - the letterboxed fireworks stream;
  - **two SUBSCRIBE pills** at 14.4 s and 20.0 s (README § 12).

So the Speed edit is already the most layered AW Short. The upgrade is **not more of the same**. It adds layers of a new
KIND: ones that turn the spoken line into something you see.

## 2. Catalog pass (`research/effects-catalog/CATALOG.md`, 80 moves)

**Already used on AW** (Speed and the house template):
- FX-71 Funnel Count (the CTA research);
- FX-41 Year Ghost;
- FX-37 Ghost Dissolve;
- FX-43 Tape Morph;
- FX-55 Red Pen Underline (in the strike);
- FX-29 / FX-33 Float Frame and Dust Void Drop (the photo cards);
- FX-13 Depth-Sandwich, done through `viewer_cutout`;
- FX-78-lite memory look;
- FX-58 Speaker-Coded Subs.

**The last videos leaned on:** photo cards, the date lower third, caption strike/bloom and the meter.

**Moves not yet used on AW that this upgrade brings in:**

| Catalog move | Becomes |
|---|---|
| FX-16 Portal Zoom (Magnates) + FX-17 Loupe Letter (Magnates) | **Memory Lens** (layer 1) |
| FX-22 Red Isolate Photo (LEMMiNO) + FX-35 Blur-Isolate Row | **Colour Isolate** (layer 3) |
| FX-54 Dark Headline Card (Coffeezilla) + FX-45 / FX-67 highlighter | **Proof Card** (layer 4) and **Rebuilt Headline** (layer 9) |
| FX-23 Pointer Tag (LEMMiNO) | **Tracked Pin Label** (layer 7) |
| FX-79 Flash-Forward Echo (JxmyHighroller) | not used here; noted as a hook idea in § 6 |

---

## 3. The ranked layers (each one demoed)

The ranking weighs four things: how often the beat shows up in AW stories, how well the move worked for 500K+
winners, how few rules it bends, and how cheap it is.

The minutes combine two figures:
- **render time measured** in `demos/work/timings.txt` (the time to render the clip on its own);
- **hands-on minutes**, which are an estimate, marked as such.

Times in the demos are caption-line starts, or a lead of up to 0.1 s before the word in `words.json` (for example the
lens dot at 10.02 s; "that" starts at 10.11 s).

Every quality check quoted below is in `demos/work/qa.txt`:
- the base picture against the shipped v2;
- the frame alignment;
- loudness;
- SFX levels.

**Entrances vs cuts:** graphics enter on a word, mid-shot (a reading of the V1-cut rule that Affan confirms as `ADOPT.md` D4). Exits and full-frame picture
changes land on a V1 cut or inside a § 7 transition.

### 1. MEMORY LENS: the signature move  (`demos/lens.mp4`, Speed 9.3-12.3 s)

**What it looks like** (on "SHE DIDN'T WANT THAT GOING ON AROUND HER HOUSE"):
- A gold dot pops just before "THAT" (10.02 s), low and right of the chin.
- A circular lens springs open from it (10.14 s). It has a gold gradient rim with a glow, a thin white inner line and a soft shadow.
- Inside the lens is THE THING HE MEANS: the 2022 fireworks stream, warm-tinted and vignetted.
- From 11.12 s the lens grows to fill the frame (frame 686).
- At 11.45 s the existing cyan blur cut takes it to the next shot of the SAME 2022 stream (a different moment, framed closer). The blur covers the change: `demos/work/lens_seam.jpg`.

**References:**
- Cleo Abram nD-hGu_-raE (9,985,345 views): the PIN LENS at 17.0-20.7 s. A lime dot lands on the subject and opens into a circular lens with a lime rim showing the inside (`REFS.md`).
- Zack D. Films on Instagram, Dgf1SwgB7BX (10.3m views, 31.5K shares): the camera goes INSIDE the subject (`ig/IG-LOG.md`).
- Catalog: FX-16 Portal Zoom and FX-17 Loupe Letter.

**Beat and frequency:**
- The beat is any line that points at the PAST or at something off-screen: "back then", "that", "when he was 12", "the night it happened". Nearly every AW story has one.
- **One per Short, never two**, only where the story has a past beat. Rare inside a Short, constant across the channel.

**Why it may push a subscribe (hypothesis):**
- It is the one move that **only a story channel** has a use for: it opens the past inside the present.
- If it shows up in every AW Short, the gold ring becomes "the AW thing": recognisable in one frame, and something a viewer comes back for.

**Engine module:** `lens(rr, img, t, spec)` in `demos/aw_layers.py` (lines 270-312).
- **spec:** dot centre and radius (measured off the chin, in the label band), the source span (any timeline shot or raw clip), and the dot / open / expand times set from `words.json` (a lead of up to 0.1 s). The expand end must land on a V1 cut.
- The content is sampled from the stage picture of that span, so it already has Topaz, the grade and the head lock.
- It goes in `finish.frame()` after the graphics and before the captions.

**Minutes per Short:**
- Render 15.2 s for 180 frames, stand-alone. Inside the finish render it adds only the lens's own drawing.
- Hands-on: about 3 min to pick the span and the word (estimate).
- At 3 Shorts/day with 1 lens each (about 3.3 min per Short): **about 10 min/day.**

**Rules it touches:**
- **Overlay edges on a V1 cut:** the exit is kept on the cut (the lens fills the frame by frame 686, then the 11.45 cut and its cyan blur take over). The entrance rides the word, mid-shot (`ADOPT.md` D4).
- **One push-in per shot change:** the lens expansion IS the transition, and the new shot keeps its own § 3 push-in.
- **White edge line on overlays:** kept (the inner white line).
- **Known faces crisp:** the source is sampled at native resolution or better.
- **Labels low:** the lens sits at y 1267-1597, under the captions and above y 1620.
- **Face cam ≤ 4 s:** helps; it is an overlay on a face span.
- **SFX:** one `cm_clean` on the dot.
  - It is set at −17 on the `mix.py` `put()` scale and measured 16.6 dB under the voice's loudest moment (`qa.txt`). That is inside README § 12's CTA band of 15-19 dB under.
  - That is about 7 dB LOUDER than Speed's own card cue (`projects/speed-bought-mom-a-house/build/mix.py`, `CARD_DB = -24`, same scale). The voice-first note asks for about 8 dB under voice peaks, so no house number fits exactly.
  - Chosen for "SFX on every graphic" (heard on a phone). The level is Affan's call by ear.
  - The existing transition whoosh carries the cut.
- **No README rule changes,** if D4 = a (entrances mid-shot).

### 2. HIDDEN ANSWER: the answer is on screen before it is said  (`demos/reveal.mp4`, Speed 26.5-29.65 s)

**What it looks like:**
- On "MY FIRST BIG PURCHASE" (27.47 s) a small tracked header rises in the label band.
- Under it, ONE pill holds the answer, mosaic-hidden (22 px blocks).
- On "HOUSE" (28.78 s) the mosaic clears in 0.18 s. The pill fills gold with dark text, pops 7.5 % and blooms OUTSIDE the pill only, so the text stays sharp.
- It rises out inside the purple dip.

**References:**
- Cleo Abram kCD532ylVGc (4,353,582 views): a MOSAIC block sits where the hidden chamber will be from 3.5 s until it resolves at 46 s. Her REDACTED LIST at 19-20.5 s comes back clear at 34.5-37 s (`REFS.md`).
- Cleo on Instagram, Der9FQ6Iwnj (3.4m views, 28.5K shares): the hidden number "???" on the scale.

**Beat and frequency:**
- The beat is a question the story answers a few seconds later: "what did he buy first", "how old was she", "who called".
- **0-1 per Short. It ONLY works when the answer is not said before the pill appears.**
- On this Speed span Emma's question already says "HOUSE?" (25.18-26.75 s), so the mystery is weak here. The demo shows the mechanics, not the best beat.

**Why it may push a subscribe (hypothesis):** an open loop on screen holds the viewer to the payoff, and the payoff
lands as a visible "click". Viewers who feel a channel always pays off its loops come back.

**Engine module:** `reveal(rr, img, t, spec)` plus `mosaic()` in `demos/aw_layers.py` (lines 465-550).
- **spec:** header text, answer text (verbatim from the transcript), the pill y, and the show / reveal times from the word starts.

**Minutes per Short:**
- Render 13.3 s for 189 frames.
- Hands-on: about 2 min (estimate).
- If 2 of the 3 daily Shorts have a fitting beat (about 2.2 min each): **about 5 min/day.**

**Rules it touches:**
- **Labels low:** kept (pill y 1404-1500).
- **Never over a CTA pill or a label card:** a placement check is needed, because the CTA centre is y 1392.
- **Verbatim answer:** kept. No invented options.
- In the demo the pill and the caption's MOM A HOUSE (v2's own bloom) are both gold. Caption colours follow README § 8 unchanged. If the double gold reads as too much, the fix is a § 8 change (it would join `ADOPT.md` D3).
- **SFX:** `cm_clean` on the pill's entrance (21 dB quieter than the voice) and `cm_wide` on the reveal (about 18 dB quieter, `qa.txt`).

### 3. COLOUR ISOLATE: the world drains, he stays in colour  (`demos/isolate.mp4`, Speed 23.0-25.6 s)

**What it looks like:**
- On "SHE RUINED" (23.40 s) the background (curtain, room) drains to a cool grey in 0.32 s. Speed stays in full colour, cut out by a person matte.
- On "MADE MY CAREER" (24.52 s) the colour floods back out from his face in 0.5 s.
- The words say a thing was taken, then given back, and the picture does the same.

**References:**
- **A related in-lane move:** AW's biggest Short, "MJ's Mother Refused To See His Body" (2,020,260 views), has ONE colour drain on "NO HE DIDN'T MAKE IT" at 29.3-31.3 s. It turns the FACE grey, the opposite of this layer, and the job-file match is only "probable" (`REFS.md`).
- Zack D. Films XlN1Ms4T6NU (30,726,719 views): SUBJECT FILL. One silhouette fills colour to say "this one".
- Catalog: FX-22 Red Isolate Photo.

**Beat and frequency:**
- The beat is the TURN: loss, betrayal, the moment that changed everything.
- **At most 1 per Short.** It is the strongest of the grade moves and must stay rare.

**Why it may push a subscribe (hypothesis):** it makes the emotional line feel like a film moment. AW's own top Short
already used a colour change on its turn, so the idea is not foreign to the channel.

**Engine module:** `isolate(rr, img, t, spec)` in `demos/aw_layers.py` (lines 358-384).
- The matte comes from `demos/tools/matte.py`: MediaPipe `selfie_multiclass` plus a guided filter.
- **spec:** drain and fill times, and the colour-return centre (the face).
- For adoption, apply it BEFORE the graphics are drawn, so the graphics keep their colours. The demo applied it to the finished frame, so this order is not yet tested.

**Minutes per Short:**
- Matte: 21.4 s for a 2.7 s span. Render: 11.2 s for 156 frames.
- Hands-on: about 2 min (estimate).
- About 2.5 min per Short: **about 8 min/day** at 3 Shorts.

**Rules it touches:**
- **Faces never washed out:** kept on the demo span (one person in frame, full colour). Unverified beyond it: hair and skin edges must be checked per shot, and the grade-stage order is untested (`ADOPT.md` § D).
- **His grade stays:** the drain is a move on top of his AE grade, not a swap of it.
- **Matte limit:** the matte merges people who stand close together (the dad / Mastros test, § 4), so use it on shots with one person.
- **SFX:** one soft `cm_wind` under the drain (about 20 dB quieter than the voice, `qa.txt`). The fill rides the existing MADE bloom.

### 4. PROOF CARD: the object he talks about, rebuilt as a card  (`demos/receipt.mp4`, Speed 3.0-8.6 s)

**What it looks like** (on "MY GOOGLE ADSENSE PAYCHECK ... LOOK THIS IS MY PAYCHECK, BUT IT JUST WASN'T REALLY CLICKING WITH HER"):
- On "PAYCHECK" (4.33 s) a dark frosted-glass card rises in under the captions. Its pop peaks at 4.53 s, 0.2 s into the 0.40 s rise, the same offset Speed's own `mix.py` gives its card cues (`c['t'] + 0.2`). It has a gold dot and "GOOGLE ADSENSE" in small tracked caps, three line skeletons that draw in, and "PAYCHECK" big in Gretaros gold.
- On "MY PAYCHECK" (5.73 s) a glowing gold underline swipes in.
- On "WASN'T REALLY" (6.83 s) the card drains to grey, sags 10 px and tilts 1.6°: the money didn't impress her.
- It leaves hard on the 8.167 s cut.

**References:**
- **In-lane:** Wholesome Wendy Wn5wh7kz4AA (3,342,421 views). THE RECEIPT at 26-37 s: the proof is rebuilt as a phone showing the real comment (`REFS.md`).
- SunnyV2 fwUnwrITse4 (9,105,949 views): a rebuilt headline with a highlight wipe.
- Cleo nD-hGu_-raE (9,985,345 views): a highlighter swipe on the bag line.
- Catalog: FX-54, FX-45 and FX-67.

**Beat and frequency:**
- The beat is a spoken OBJECT: a paycheck, a contract, a letter, a headline, a text message, a price.
- **0-1 per Short.**

**Why it may push a subscribe (hypothesis):** proof makes a story feel true. A channel that SHOWS the receipt reads
as researched, not retold.

**Engine module:** `receipt(rr, img, t, spec)` and `receipt_assets()` in `demos/aw_layers.py` (lines 185-263).
- **spec:** the kicker line, the hero word, an optional underline time, an optional fail time, and the exit cut.
- All text comes from the transcript.

**Minutes per Short:**
- Render 38.1 s for 336 frames with the first 72 px rise; 52 s for the 28 px re-render (`timings.txt`; the machine was busier).
- Hands-on: about 4 min (estimate). The text must be checked word for word.
- About 4.6 min per Short. If 2-3 of the daily Shorts have a spoken object: **about 9-14 min/day.**

**Rules it touches:**
- **"Document, don't manufacture" is the DECISION here** (see `ADOPT.md` D2).
  - The demo card shows ONLY his own spoken words ("Google AdSense paycheck" is what the mix says: Speed `RUN.md`).
  - It has no amount and no logo. It is styled like a pay slip (three blank lines), but no slip is reproduced.
  - On Speed it also supports the framing Affan chose: the source figure was $20, and his brief says to "frame it as the six figures was the Google AdSense paycheck" (Speed `BRIEF.md`, item 1). Speed `RUN.md` already ruled that "no graphic claims a six-figure cheque", and the card shows no figure.
- **Censor rule:** drug and self-harm words stay censored on every card, pill and headline, exactly as in the captions.
- **Labels low:** the resting card is at y 1301-1591. The first demo rose from 72 px lower, and its bottom dipped under y 1620 for about 0.1 s while it faded in. **The demo now rises 28 px.** Measured against the BEFORE frame by frame, the card itself ends above y 1615 throughout. Only its soft drop shadow reaches about y 1630, and that is background darkening, not a key visual.
- **Edges on cuts:** the exit is hard on the 8.167 cut. The entrance rides "PAYCHECK", mid-shot.
- **SFX:** `cm_wide` on the entrance (18 dB quieter than the voice) and `cm_brush` on the underline (22 dB quieter, `qa.txt`). The entrance cue is about 7 dB louder than Speed's own card cue: Affan's call by ear.

### 5. PHOTO DEPTH: the still becomes a 2.5D shot  (`demos/depth.mp4`, Speed 7.9-9.95 s, the S04 Christmas photo card)

**What it looks like:**
- Inside the existing photo card, the people are cut out (`demos/tools/still_depth.py`: MediaPipe matte, with the backdrop filled in behind them).
- The people push in 5 % and drift 6 px; the backdrop pushes 1.8 % and drifts −8 px the other way.
- A flat photo gains a slow camera move with depth. The card frame, tilt and glow are unchanged.

**References:**
- Magnates A1zK48vHp3k (2,030,029 views): price tags slide with parallax as the camera trucks.
- Moon 0fC1uf1vYuA (3,066,448 views): tilted archival photo cards with depth.
- The doc channels' photo grammar: FX-29 Float Frame and FX-44 Halftone Push.

**Beat and frequency:** every still photo card. That is 1-3 per AW Short, the most frequent layer here.

**Why it may push a subscribe (hypothesis):** low. It is polish that makes the Short feel "produced" (premium feel), but
nobody subscribes for parallax. It ranks 5th for that reason, even though it is the cheapest win.

**Engine module:** `depth_prepare()` and `depth_print()` in `demos/aw_layers.py` (lines 319-351).
- They write the moving print into the card's `lay` image, so `finish.py`'s card look stays as it is.
- One still costs one `still_depth.py` run: 3.9 s.

**Minutes per Short:**
- Render 22.5 s for 123 frames, stand-alone.
- Hands-on: about 1 min per still. Check the cut-out edge on hair (estimate).
- At 2 stills per Short (about 2.9 min per Short): **about 9 min/day** at 3 Shorts.

**Rules it touches:**
- **Known faces crisp:** the 5 % push stays inside the still's own resolution.
- **Minors rule:** a public figure's own teen photo is OK (memory `feedback-minors-rule-hp-film-ok`).
- **Document, don't manufacture (small):** the strip of backdrop hidden behind the people is filled in by `cv2.inpaint`. Only 6-14 px of it ever shows, as the planes slide. Check that edge on every still.
- **One push-in per shot change:** the card already moves (settle, tilt, background parallax). This adds a second, slower move INSIDE the print. Affan judges whether two moves read as one.

### 6. GUESS CARD: two options, one wins  (`demos/guess.mp4`, same span as layer 2). **A rule decision, not a default.**

**What it looks like:**
- Two pills, "A CAR" and "A HOUSE", under the header.
- On "HOUSE" the right one fills gold, pops and blooms; the left one dims and drops 6 px.

**References:**
- Cleo on Instagram, Der9FQ6Iwnj (3.4m views, 28.5K shares): the GUESS CARD at 10 s, with four options, one highlighted and a "◀ ?" pointer (`ig/IG-LOG.md`).

**Why it may push a subscribe (hypothesis):** it makes the viewer guess, and a guess is the strongest hold there is.

**The catch:**
- Both options are his own words. "A CAR" is what he bought his DAD, said 1.3 s later (30.07-30.50 s in
  `captions/captions-plan.json`).
- But the card frames them as two answers to ONE question ("my first big purchase"), and he never framed it that way.
  So the card adds a choice the story did not make.
- Whether that is allowed is Affan's call (`ADOPT.md` D1). The fully rule-safe version is layer 2 (HIDDEN ANSWER).
- If allowed, the rule would be: **every option must be a real thing from the same story, verbatim. Never an invented
  decoy.**

**Engine module:** `guess(rr, img, t, spec)` in `demos/aw_layers.py` (lines 385-458).
- Render 81.5 s for 189 frames. Two frosted-glass pills make it about 5× the single-pill layer 2: hidden answer re-timed at the same moment, 15.2 s (`timings.txt`).
- It can be sped up by drawing both pills in one glass pass.

---

## 4. Layers without a demo (ranked 7-13)

The same fields, shorter. All are cheap in the engine, because each reuses an existing piece.

| # | Layer | What | Reference (views, source file) | Beat / per Short | Engine | Rules touched |
|---|---|---|---|---|---|---|
| 7 | **TRACKED PIN LABEL** | a name box in the label band with a thin leader line UP to the person it names, riding that person as the shot moves | Johnny Harris _FsJJGlT4uo 8,541,383 (FALLING CONE pin, 38-45 s); Cleo nD-hGu_-raE 9,985,345 (radiating pins, 46.7-51 s); FX-23 Pointer Tag (`REFS.md`) | naming someone in a GROUP or wide shot (mom in the fireworks stream); 0-2 | `lt_card` plus a leader line; the anchor comes from `head_track.py` | labels LOW: the box stays at y ~1260-1280. The line must stop at the shoulder or body, never cross the caption band or the face. |
| 8 | **CUTOUT + RIM GLOW + TAG** | the person cut out with a GOLD rim glow tracing the silhouette, and a name box sliding in beside them | SunnyV2 fwUnwrITse4 9,105,949 (3-7 s) (`REFS.md`) | introducing a key person; 0-1 | `viewer_cutout` + the glow stack + `lt_card` (all exist in `finish.py`) | known faces crisp; faces never washed (the rim glows outside the edge only) |
| 9 | **REBUILT HEADLINE + HIGHLIGHT WIPE** | a real headline rebuilt verbatim (outlet name, date), with a gold box wiping in behind the key phrase | SunnyV2 9,105,949 (8-10 s, 57-59 s); ColdFusion PptRrzYY61w 2,931,018 (WSJ card, 8-12 s); FX-54 (`REFS.md`) | a news or press claim; 0-1 | the proof-card module with a headline layout | verbatim only (`ADOPT.md` D2); fact checked against the source |
| 10 | **THEN / NOW LABELS** | on a README § 13 stacked split, a small gold year tag in each panel's outer corner ("2022" / "TODAY"), away from the seam | Moon 0fC1uf1vYuA 3,066,448 ("ROME, 146 AD / TODAY", 6-12 s); Bolt Jto9GJpXdHM 19,870,412 tags every archival ride with place and year ("TULSA 2013", "WORLD FINALS 2011", 17-22.5 s) (`REFS.md`) | then-vs-now comparisons, or a run of past events on archival clips; 0-1 | the § 13 split + `lt_card` | the seam belongs to the white line and the captions, so the tags stay off it |
| 11 | **SUBJECT FILL** | in a group shot, ONE person's silhouette fills soft gold for 0.5 s to say "this one", then returns | Zack D. Films XlN1Ms4T6NU 30,726,719 (6.0-6.5 s) (`REFS.md`) | "and HE was the one who..." in a crowd; 0-1 | the isolate matte, inverted | faces never washed: the fill covers the body below the chin only (or is a gold outline), never the skin of the face |
| 12 | **ENTITY COLOUR** | a recurring person or thing keeps ONE caption colour through the Short (the villain is always the same red) | Bolt Pfxp6mysc90 21,947,428 (cyan = THE FREEZE every time); Bolt 1E_vrFOxHYc 12,101,896 (SHOOT red all 5 times); Bolt Jto9GJpXdHM 19,870,412 (8 SECONDS / EIGHT green both times, but BUSHWACKER red once, then white): the key IDEA keeps its colour, not every name (`REFS.md`) | any Short with a named antagonist / hero | captions plan only (the CapCut pass) | conflicts with README § 8's "vary the accent" and "about one caption in three": a decision (`ADOPT.md` D3) |
| 13 | **LIVE READOUT** | one small rebuilt readout (a clock, a score, a count) in clean white type that ticks in sync with the footage and LANDS on its payoff value | Bolt Jto9GJpXdHM 19,870,412 (ride clock 0.31 → 7.81 at 36-43.5 s, replay to 8.00 held on "SAID EIGHT"); Bolt 1E_vrFOxHYc 12,101,896 (score bug "70' MC 0-0 LEI" flips to 1-0 at 38.5 s) (`REFS.md`) | a story that hinges on a number reaching a value (a ride, a score, a countdown); 0-1 | new: a small `lt_card`-style pill with a counter driven by the footage's own timing | labels low: Bolt puts it at the top of the band, AW puts it in the label band (y ~1260-1280). The value must be the real one: a rebuilt readout is a rebuilt artifact (`ADOPT.md` D2). |

**Rejected for AW, with the reason:**
- **Depth-sandwich type (FX-13) on face close-ups.** On Speed's frames the head fills 60-70 % of the width, so the type has nowhere to sit. Magnates needs a mid shot (`REFS.md`). It stays only via `viewer_cutout` on wide shots.
- **CG recreations of real people** (Wendy) and **generated scenes** (Magnates Rockefeller). They break "document, don't manufacture" and the real-likeness rule.
- **The ColdFusion / Cleo single-accent captions.** AW's caption colours carry meaning (README § 8). The single accent belongs on the GRAPHICS instead (§ 5 below).
- **A second flash on the payoff** (Bolt's light leak). AW already has the white flash and exposure-blur transitions.
- **Spotlight on one person in a crowd shot** (tried on the dad / Mastros still): the matte merged the dad, Speed and the people behind them. It needs a better matte before it can be a layer.

## 5. The signature: what makes AW recognisable in one frame

Every premium channel stepped through has ONE constant element:
- Cleo: lime on every label, number, "?" and the subscribe pill.
- ColdFusion: orange on every number, plus a corner mark.
- Moon: the "MOON" wordmark in every frame.
- Bolt: the lightning watermark and the fixed caption colours.

**Constant element (proposal): AW GOLD + the white glow line, on every new graphic, and no other accent colour.**
- The gold is the gradient the engine already uses (`finish.py GOLD`, #FF6B00 → #FAC504).
- The glow line is the README § 5 bar look.
- Every new GRAPHIC element above uses them (Colour Isolate and Photo Depth add no graphic): the lens rim, the proof-card underline, the reveal fill, the pin-label line, the rim glow and the then/now tags.
- Captions keep their README § 8 meaning colours. The single accent rule is for graphics.
- This needs no logo and no watermark. If Affan wants a mark as well, that is his design call, not invented here.

**Signature move (proposal): the GOLD MEMORY LENS (layer 1).**
- Every AW Short with a past beat opens it through a gold ring that grows into the cut.
- One frame of a gold ring with the past inside it says "Abundance Wisdom".

## 6. Hook idea from the catalog (not demoed)

FX-79 Flash-Forward Echo: the payoff shot appears in the 0-3 s hook in a dark grade, then returns at the payoff in its
natural grade. This is a sequencing move. It belongs to the raw-cut stage (PLAYBOOK § 0), like README § 13, and it must
keep "hook = claim only" (memory `feedback-hook-claim-only`).

## 7. How to know if it works (so this is not taste)

1. Adopt the `ADOPT.md` § A set, at most 3 new layers in any one Short, not all 13.
2. Log the layers used in each Short in its `RUN.md`.
3. After about 10 Shorts with layers and 10 without (same weeks, similar topics), the hub compares the YouTube Studio
   numbers: views, "viewed vs swiped away", average percentage viewed, and subscribers gained per 1,000 views.
4. Affan reads those (Studio is his, memory `reference-affanwiz-studio-access`).
5. A layer stays only if the Shorts that used it hold better. Otherwise it goes.
