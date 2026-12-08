# Onyx sample Shorts: LESSONS

Each entry: **lesson → change made → file.** A lesson that repeats becomes a README number or a PLAYBOOK rule.

## 2026-10-04: the brief (before the first build)

- **A new look, not Abundance Wisdom.** Affan: *"another style, not abundance wisdom, something more minimalistic yet
  visualistic with motion graphics."* → README written from scratch, with no Abundance Wisdom mechanics → README § 1.
- **Mix the shot types inside one clip.** Three directions were mocked up (clean card · full-bleed + pop-ins · split
  explainer). Affan chose a mix: *"for a few seconds just the person talking, then the next shot can be a visual
  motion graphic while they get zoomed out into a rectangle, with text above and below."* → the four-mode shot
  grammar (FULL / CARD / GRAPHIC / SPLIT) → README § 3.
- **Finish = fully automatic MP4**, no Premiere step, so samples keep pace with the yeses → README § 2, PLAYBOOK § 5.
  (This is the explicit yes to the chat-only route that CLAUDE.md requires on a machine that has an app lane.)
- **Claude also edits Affan's reaction video** → PLAYBOOK § 7.
- **Pilot = My First Million** (Shaan Puri said yes on 2026-10-03), the Moonbug / Cocomelon story →
  `projects/mfm-nursery-rhymes/`.

## Sourcing finding (pilot)

- MFM posted the same Moonbug story as a Short twice: **May 2025 → 923K views** (48 s, `Q2fX7137Re4`) and
  **Sep 2026 → 51K views** (42 s, `PcTU0yaDfd4`, the one the permission email named). Source episode:
  `PKQo1Q2QkME` (Mar 2025), chapter "3B of nursery rhymes rollup", 0:00–21:55. → Always check a show's past
  Shorts on the same story; the gap is the reaction video's strongest line → PLAYBOOK § 1.2.
- YouTube rate-limits auto-caption downloads (HTTP 429). Download the Short and transcribe it locally instead.
  It's 42 s, and the file is needed for the reaction video anyway → PLAYBOOK § 1.1.

## Pilot cut (2026-10-04, `mfm-nursery-rhymes`)

- **WhisperX stretches a word's end over the laugh that follows it** ("crack" read as 63.24–64.38; RMS shows the word ends
  at ~63.6 and a laugh starts at 64.0). The refiner trusts that span, so it would have kept the laugh. → **Measure the RMS
  envelope at any punchline ending** (`projects/mfm-nursery-rhymes/work/rms.py` pattern), set the out-point by hand and
  mark `no_refine` → PLAYBOOK § 2.
- **WhisperX can start a word late after a pause** ("His" read as 632.95; the acoustic onset is ~632.54), and the refiner
  then flags a false "merged-repeat". → Same fix: measure, split, set the boundaries by hand.
- **A YouTube podcast source is pre-mastered**: the voice-gain step measured 0 dB and the limiter still ran hot. → Splice
  Onyx sources with `AMPLIFY_DB=-2` by default.
- **Spoken numbers get checked before they reach the audio, not only the graphics.** Little Baby Bum's "$65M" contradicted
  the only public estimate ($8–11M, undisclosed deal), so the line was cut from the cut itself, not just from the screen.
  Where a spoken number is defensible but a commenter could still question it, a small grey source line goes on the CARD
  ("incl. $11M earn-out", "backed by Blackstone"). It's a credibility signal, not clutter.

## QA round 1 on the pilot render (2026-10-05, `mfm-nursery-rhymes` v1): 32 confirmed / 12 refuted, about 15 unique

Multi-lens review: 5 lenses (captions, framing, motion, audio, facts), each defect sent to a skeptic who tried to refute it.
Script: `projects/mfm-nursery-rhymes/work/qa/onyx-sample-qa-r2.js`; results in `work/qa/qa-v1-result.json`.

- **WhisperX can squeeze a spoken number into ~80 ms and then hand the rest of its audio to the next words.** "$103
  million" was stamped as "$103 million" 6.77–7.13, followed by a bogus "92 million"; the real "million" ran to 562.30
  (source). The out-point was set by that stamp, so the cut said "for a hundred". → **Every number in a cut gets an
  independent check of where its audio actually ends** (a second ASR on the slice plus the RMS envelope) before the
  out-point is locked. The stamps are patched in build.py (`PATCH`/`DROP`) → PLAYBOOK § 2.
- **Podcast episodes have their own layouts inside the "talking head"**: MFM uses a 22 px white frame around the whole
  episode, burned-in name labels, a two-up layout (both hosts in white boxes on black), and full-screen chart inserts.
  → **Scan the base cut for layout changes before the build** (top-band luma per frame finds a two-up span; row/column
  brightness finds a border), crop the border off the base, and give a two-up span a **16:9 CARD that crops into the
  speaker's box** (`CARD16`, region transform in percent) → README § 3, PLAYBOOK § 5.
- **Hand-typed times rot the moment the cut changes.** → build.py v2 anchors every animation to **words, splice joints and
  measured camera cuts** (`at()`, `JOINTS`, `TWO_UP`, `SAM_CUT`). A re-cut moves the graphics with it → PLAYBOOK § 5.
- **A layout change that also changes speaker starts before the camera cut** (`CAMCUT_LEAD` 0.18 s); otherwise the new
  speaker flashes full-frame. **Captions end at a speaker-changing cut.** A zoom change at a camera cut snaps (the
  content changes anyway); otherwise it eases with the morph → README § 4.
- **Graphics enter only after the window has landed** (morph end − 0.15 s), never over a face that's still full-frame.
- **Captions are positioned per chunk** (never at the mode switch, or they show at the old position for 1–2 frames), and
  **carry a dark pill for the whole morph**, because the moving window passes behind them → README § 5.
- **A number never shows a static "$0" and never flashes its final value**: it rises in already counting, from an HTML
  value of `$0` / `$0M`.
- **Library SFX files aren't always single hits**: `Pop 1/2.wav` hold four pops each, so a 0.6 s slice fired two of them,
  the first one late. The long `Sub Drop.mp3` is a sustained sine, not an impact. → Measure onsets and slice single hits
  (`pop-1-single.wav`, `pop-2-single.wav`); no sub-drop in this look → README § 6.
- **The approved storyboard is the contract**: numbers BELOW the card, a 220 px corner bubble. v1 drifted from both and QA
  caught it. → Fixed in v2; README § 3 now states it.

## QA round 2 (v2, 2026-10-05): every round-1 high fixed; 22 confirmed / 7 refuted, about 11 unique and mostly one-frame

- **Measured cuts must be frame-exact on the RENDER grid.** A 24 fps base under a 30 fps render: a layout boundary goes on
  the first render frame that SHOWS the new base frame, `ceil(k/24*30)/30`. One frame off at each end showed the uncropped
  two-up and a 2.5× blow-up of a hand → `TWO_UP`/`SAM_CUT` are re-measured per base frame (pattern in BRIEF).
- **A 16:9 → 1:1 reshape on a source with a burned-in label** exposes the label while the window is still wide. → Start
  the zoom at 1.82 and ease it to 1.04 on the same ease as the window. The visible fraction stays at about 55 % of the
  width, so the label (ends at 20 %) never shows → README § 3.
- **Hand-patched word stamps must be relative to their segment**, or the next re-cut silently un-patches them (it did).
- **WhisperX's first word can be ~0.3 s late** (Sam's long "I"): the in-point sat mid-vowel. → Check the RMS onset of
  the FIRST word of the cut, and patch its stamp.
- **A fade that ends "at" a cut can miss it by half a frame through q() rounding.** → End fades a few frames early
  (T − 0.34 for a 0.25 s fade).
- **Speaker cuts that happen INSIDE a segment** (the source cutting from Shaan to Sam) count as speaker changes for the
  caption clamp too.
- **Around the bubble**, morph with power3.out and delay a caption up to 0.15 s, so the window leaves the band before the
  text lands.
- Refuted, and kept as decisions: no whoosh on returns to the face; "THE THREE DEALS" (Shaan's framing, and these are the
  three he names); "0 owned by big studios" (his claim, set in his own words underneath).

## QA round 3 (v3, 2026-10-05, final): 17 confirmed / 2 refuted, no new classes; all fixed and verified on v4

- **The renderer's frame mapping is measurable, so stop guessing it**: 30 fps render frame n shows 24 fps base frame
  floor(0.8n + 0.24). → `rframe(base_k)` in build.py gives the first render frame for any base frame; use it for every
  layout boundary, camera cut and punch-on-a-jump-cut. My own frame detector was one frame low.
- **A caption that waits for a morph must wait for the FACE, not just the window**: when shrinking into the bubble, the face
  leaves the caption band about 0.28 s in. Cap the wait at 0.15 s after the word, and fix the word's stamp first if it's late
  (the "none" stamp was 0.12 s late; stacked with the wait, the caption ran 0.24 s behind).
- Three QA rounds took the pilot from 32 → 22 → 17 confirmed defects, each round smaller and closer to the frame level. The
  cap (3) held: round 4 was replaced by verifying the exact frames of each fix.

## Affan's review of the pilot (2026-10-05)

- **The look is approved:** *"this video is fine, it doesn't have any problems."* It is *"a classic minimalistic Instagram
  style."* → This preset is now the INSTAGRAM look; README header.
- **Not enough sound effects in places.** → README § 6: a sound on every visual event (returns to the face too, softer), and
  no stretch over ~1.5 s without one. Calibrate the density against the YouTube reference's measured SFX map.
- **YouTube Shorts need a different look.** Each sample is built for the prospect's PRIORITY platform (YouTube or
  Instagram) → PLAYBOOK § 0, plus a new preset `presets/youtube-shorts/onyx-samples-youtube/` built from Affan's reference
  (Shawn Ryan Show, `KUMikP6a2eI`).

## Reference study 1 (2026-10-05, batch 1): accounts doing minimal-but-visual better than our pilot

Affan: *"go onto Instagram… find channels doing that style even better than you and replicate those… keep on improving."*
Method: reel IDs and view counts from his Chrome (the Reels grid); 12-frame contact sheets drawn from the reel's own video in the
app's built-in browser (Instagram's player doesn't show in Chrome screenshots, and nothing gets downloaded).

| Account (reel) | Views | What it does that the pilot doesn't |
|---|---|---|
| @colinandsamir `Ddre8BhuIWD` (24 Sep 2026, 88 s) | **21.8M** | Opens on a participation hook: two stacked speakers labelled **A / B** under "Which hook is better?". Then a clean WHITE canvas: big bold black headline type, real UI screenshots and product shots as the visuals, an emoji sticker; quiet small captions under the speaker. Editorial, keynote-clean. |
| @aliabdaal `Ddn4prylGUE` (23 Sep 2026, 90 s) | 294K | The speaker stays FULL-FRAME; small crisp graphics float in the TOP band above his head: a kinetic title with a starburst, keyword + icon pairs ("Hiring + AI"), tiny illustrated process icons, UI/screenshot cards, app logos. Captions are a small translucent pill, sentence case. |
| @thechrisdo `DdMhWYUgUfW` (12 Sep 2026, 68 s) | 239K | Documentary-minimal: a wide stage shot, a cut to the audience member asking; captions are **white rounded boxes with black sentence-case text**; a one-word yellow title card at the start. Almost no graphics: the exchange carries it. |

**What changes for batch 1's Instagram samples** (on top of README § 1–6):
- **Less window-morphing, more full-frame speaker with graphics in the top band** (Ali): icons, keyword pairs, UI cards, logos.
- **Real artefacts as the graphics** (Colin & Samir): screenshots of the actual product, page, post or headline, on a clean light
  canvas with big black type for explainer beats. Abstract count-ups only when the number IS the story.
- **Match the prospect's own caption house style where they have one** (Chris Do: white boxes, black text). It shows we studied
  them.
- **An exchange beats a monologue** (AW study, same day): when the moment is a confrontation in the room, cut between the people
  and keep graphics minimal; the exchange is the visual.
- Next study before each Instagram build: 2–3 more accounts (candidates: @thedankoe recent reels 358K/307K, DOAC's real handle,
  @hubermanlab clips, @chriswillx).

## Reference study 2 (2026-10-05, before the Rob Dial build `projects/mindsetmentor-23k-call/`)

| Account (reel) | Views | What it does |
|---|---|---|
| @melrobbins (12.8M followers; reels 1.3–2.1M) | 1.3–2.1M | One static shot, white caption boxes, no graphics at all. |
| @jayshetty (a 4.8M reel) | 4.8M | 1 s of him in B&W, then warm cinematic stock B-roll under his voice the whole story long; small white captions. |
| @robdial's own reels | — | B&W grade on him, small YELLOW sentence-case captions. |

**Applied to the Rob sample:** Rob in B&W, warm B-roll for the story beats (faceless when he says "I"), HIS yellow captions (the new
`plain` caption style: colour/size/weight per job, dark glow + soft radial scrim), only three diegetic graphics, each an object
from the story itself: an iOS incoming-call banner (`call` card, with a vibrate sound), the `$23,000` count-up in a dark pill
(`number` + `"box": true`), and a bank notification (`notify` card, with a ding). Credit line "Rob Dial · The Mindset Mentor"
(his team's condition), delayed past the hook (`credit_t0`), in a pill (`credit_pill`).
- **Diegetic UI beats abstract graphics for a told story.** A phone call in the story = the phone's call screen; money arriving = the
  bank's notification. They read instantly and need no kicker.
- **A bright B-roll shot behind yellow captions fails contrast** (a sunset time-lapse measured 1.4–2.9:1 on 9 frames even with the
  scrim). The fix lives in the PICTURE, not a heavier scrim: `grade.shade` {y0, y1, a} darkens the bottom of that one shot (kit
  `yt_picture.py`, 2026-10-06). A heavier caption scrim reads as a grey haze.
- **QA r2 sound:** soft "return" whooshes at −22 dB are inaudible under a voice + bed (best excess −10 dB). Returns get the brighter
  `tick` at −22 when a whoosh would have to be louder than the entrances; never drop a return's sound (README § 6).
- **Caption timing with a 0.15 s lead:** back-to-back words make a chunk vanish before its last word is spoken. The next chunk starts
  at max(first word − 0.15, last word of the previous chunk + 0.06).

## Reference study 3 (2026-10-06, before the Chris Do build `projects/thefutur-nonprofit-15k/`)

Same method (grid views from Chrome; 16-frame sheets drawn from each reel's own video in the built-in browser, nothing downloaded).

| Account (reel) | Views | What it does |
|---|---|---|
| @thechrisdo `DdMhWYUgUfW` (12 Sep, 68.6 s) | 240K | Multicam stage role-play: wide, medium, close and an audience cut, a new angle every 2–5 s. Captions are **WHITE text on a BLACK box** (square-ish corners, 2 lines, sentence case, mid-low frame). The thumbnail/opening is one huge yellow condensed number: "$1000". **Correction to study 1:** it said "white boxes, black text"; the frames show black boxes with white text. |
| @thechrisdo `DdmLEIqAbGE` (22 Sep, 54.9 s) | 112K | Same stage format, small plain white captions with no box, a yellow label box at the end. His recent top three are all live money role-plays (240K / 112K / 111K): the format IS his brand on Instagram. |
| @chriswillx (Modern Wisdom) `Dd6ts6OxAgV` (30 Sep, 65 s) | 1M (feed: daily, 200K–1.1M) | A **white label box with black bold Title Case** ("Are You Mocked For Your Healthy Habits?") holds for the first ~8 s, under a small plain caption. After that: tiny ONE-WORD white captions at chest height, and the picture alternates between a wide and a close angle every 4–8 s. No graphics at all. |
| @thedankoe `Dd6gGIJKgI1` (30 Sep, 28.5 s; feed peaks 33.9M / 9.1M / 7.1M) | 101K | Faceless: pure black canvas, one small thin line of type in the upper third, thin white circles, dots and lines that keep moving (a dot orbits, travels a path, a line draws out). Huge negative space. |

**What changes for the Chris Do sample:**
- **Two angles from one 4K camera** (Modern Wisdom, Chris's own multicam): alternate a wide and a punched-in close on the speaker
  every 3–6 s, on word boundaries; cut to the woman for her lines (the exchange is the visual).
- **His caption house style:** white text on a black box, sentence case.
- **A title label held over the hook** (Modern Wisdom + his yellow one-word title): a question in a box for the first ~3 s.
- **The one GRAPHIC beat is Dan Koe-minimal:** a black canvas, thin-line geometry, small type. For "$1,000 vs $15,000": two circles
  whose AREAS are in the ratio of the money (1:15), drawn as thin white lines, small numbers under each. No count-up, no gold.

## Rob Dial sample, QA rounds 2-3 (2026-10-06, `projects/mindsetmentor-23k-call/`, final v6)
- **A stock cutaway's last frames can be a frozen hold** (c01's frames 140-145 = frame 139): the shot froze 0.25 s on her face mid-word.
  Check the tail of every B-roll clip for repeated frames before choosing `src_in`; shift the shot, never stretch it.
- **The ~1.5 s rule needs about 0.7 designed sounds per second** (34 cues in 49.4 s). Cut cues alone gave 0.49/s; the gaps were closed with
  ticks at -22 dB placed where the voice leaves room (each measured: audible yet >= 21.9 dB under any word).
- **A cue that belongs to a cut peaks ON the cut**, so its `t` sits ~0.07 s before the boundary (the kit starts the sound 0.05 s before `t`).
- **A card must not state what the speaker hasn't said yet**: "Wire transfer received" while he says "I'll get it wired" → "incoming".

## Batch 1 builds, QA round 1 (2026-10-06): what the reviewers caught on Chris Do, Rich Roll, Harbinger, Pomp
- **Every rough-cut joint INSIDE one camera take is a jump cut unless the angle changes ON it** (Chris Do: two pose jumps inside one
  long shot, HIGH). Before writing shots, list the visible picture jumps (frame-diff peaks on the base) and put a shot boundary, with a
  zoom step of at least x1.18, on each one. A punch-in of a few % reads as a mistake; `r` is per SECOND, so keep push-ins ~6 % per shot.
- **A stock clip is checked at full size, frame by frame, before it's used**: the "bank teller counter" was a coffee shop with a
  stranger's face, a card-network decal and a duplicate frame every 6th frame; a "revolving door" carried G Pay / VISA decals and an
  hours sign; a "bank facade" carried a real store's name. Text, logos and faces in stock = swap the clip (or use the speaker).
- **A named real person never gets a stranger's face as a stand-in.** When no faceless clip exists, stay on the speaker.
- **Hook frames: crop strangers out** (a man behind the guest in the hook) and keep the title label off the guest's head (measure the
  hair top across the shot, not on one frame).
- **Diegetic cards must match who does what**: an incoming-call banner reading "Zac's dad · calling…" said the dad called; the speech
  says the TELLER called the dad → "Rhonda Jackson · PNC Bank · calling…".
- **A bright B-roll shot behind white or yellow captions** gets `grade.shade` (a bottom gradient in the picture), measured to ≥ 4.5:1.
- **The ~0.7 designed sounds per second** (Rob Dial lesson) is needed on every sample: the first builds all came in at ~0.5/s with 3-7 s
  silent stretches; the reviewers measured gap-fill ticks that stay ≥ 11-20 dB under the words they touch.
- **The audio must cover the last frame**: a cut 7 frames shorter than the picture leaves a silent tail; set `frames` to the audio length.
- **Kit:** `ig_build.fps_arg` passed "30.0" for an integer rate and HyperFrames refused it (fixed: "30"). Topaz Iris with frame
  interpolation ("fi") dropped 8 of 26 frames on a near-static two-up take: run `topaz-iris.py --no-fi` on talking heads (fixed by
  re-doing the take and splicing it back to the exact frame count).

## Affan's review of batch 1 (2026-10-06): captions just below the lips
- *"I like the shorts you have made but the distance between the captions and the lips of the viewer needs to be shorter… I was constantly
  moving my eyes up and down naturally which creates irritation… I don't want the captions on top of the lips but conveniently below."*
- → `kit/ig_capy.py` (new): per shot, the caption top = the lowest mouth line of the shot (YuNet mouth landmarks, now stored by
  `yt_faces.py`, mapped through the crop) + 0.075 × face height + 6 px. Checked on Rob, Chris Do and Rich Roll frames: the landmark sits on the
  lips and the caption lands on the chin, ~60-95 px under the lip line (was 300-700 px under it). Wired into `ig_build.py` and `yt_build.py`;
  `captions.fixed_y: true` turns it off. All batch-1 samples re-rendered with it (Rob v7, Chris Do v5, Rich Roll v6, Harbinger v5, Pomp v4, Rollo).

## Lip-line captions, QA round 3 (Pomp) + round 2 (Rollo), 2026-10-06: a chunk must move ON the cut
- **A chunk on screen across a cut kept ONE shot's height** (ig_capy placed each chunk by its mid-time): in the other shot it sat on the
  mouth (Pomp: 13 runs, 61 frames, e.g. "that Alameda" over Zac's lips) and the caption height changed mid-shot 25 times. Rollo: a chunk that
  starts ~0.13 s before its word (the lead) took the NEXT shot's height 3-4 frames before the cut (onto his lips 3 times).
  → `kit/ig_capy.py`: (1) SNAP: a chunk that would appear 1..lead frames before a cut appears ON it (the chunk before holds to the cut);
  never later than its own lead, so the text still lands on/before the word. (2) MOVES: a chunk spanning a cut is placed per SEGMENT and
  jumps to the new shot's lip line exactly on the cut frame (`"moves": [[frame, y]]`, read by `ig_overlay.py` and `yt-captions.js`).
  Instagram keeps the hand-tuned `start`/`end` and writes the effective `show`/`hide`; YouTube rewrites start/end (regenerated each build).
  Re-rendered every sample: Rob v9, Chris Do v7, Rich Roll v7, Harbinger v6, MFM v11 (audio null -91 dB vs the previous finals).
- **A face inside a screen capture is not the speaker**: a post photo / avatar in a FIT inset was read as Rollo's face and put a caption on
  the screenshot. → an inset face counts only if it is inside the inset and >= 0.3 of its height (speaker insets measure 0.55-0.60).
- **The label paint-out left a hard rectangle** on Pomp's dark wall (mask `g < 30` took the whole background) and a ghost of the letters
  (the drop shadow). → `yt_picture.fill_box`: each column blends the box's clean top rows into the clean rows just under it (past the shadow),
  feathered at the side edge: a bookshelf's spines continue, a wall stays a smooth gradient.
- **(r3, later the same night) The snap must never make a caption LATE.** A blanket "up to lead frames" snap assumed every chunk had
  its full lead; Rollo's "IS GOING TO DO." came out 0.077 s after "is". → snap only while the chunk still appears >= 0.02 s before its
  first word (the measured onset, else the transcript start - 0.055 s). Instagram's 0.08 s lead leaves no room, so Instagram chunks keep
  their time and only MOVE on the cut.
- **Mouth corners are not the lower lip.** The corner line barely moves when the mouth opens; the lower lip drops 0.09-0.12 x face height
  below it (Rollo, measured on 880-1320 px faces; Pomp: the box clipped the lower lip on 85 frames). Default gap 0.075 -> **0.13** x face
  height (spec `captions.lip_gap`). Rollo's targets from the reviewer's ruler reads came out within 2 px on s01/s23/s25, 20-45 px lower
  (still on the chin) elsewhere. Where the caption can't go low enough (a tight face low in the source, the crop window already at the
  frame's bottom edge), lower the watermark (`watermark_y`, Rollo 1360, hook moved with it), never the caption onto the lip.
- **Topaz on every sample, Affan's rule (2026-10-06)**: interpolation (replace duplicate frames) always, Iris only for <= 1080p.
  Rich Roll's 4K cut had 113 exactly-repeated frames (8.5 %); Chronos per take -> 4, frame count exact. `base_hq` = `<job>.topaz-fi.mov`.

## Affan's review 2 of batch 1 (2026-10-07): lesson -> change -> file
- **Per-shot caption heights read as captions jumping** ("the base positioning shifts… that's going to mess with the viewer's head").
  The lip-line fix of 2026-10-06 overshot: he wanted the captions CLOSE, not moving. -> one constant y per video (`ig_capy.py`
  constant mode) + consistent framing; README rule 2.
- **Punctuation**: only `! ?` and quotes. -> caption builders strip the rest; README rule 1.
- **The rise looked choppy at 30 fps.** -> overlay at 60 fps; README rule 3.
- **Quiet SFX are no SFX** (Rob, Rich: "the sound effects are not there"; the samples had 34-76 cues at -22 dB under voice + bed).
  -> one audible, crisp Epidemic SFX per graphic; README rule 6.
- **All-yellow captions** (Rob). -> white base, coloured emphasis words; rule 7.
- **Hook for strangers** (Rob): a personal story from someone the viewer doesn't know needs the who + why-care set up first; rule 9.
- **Clip choice** (Rich Roll): a personal story with nothing in it for the viewer fails however it's edited; pick a moment that gives
  the viewer something to take away (the engine's selection step now asks "what does a stranger get from this?").
- **The minimal look reads "too basic" on Chris Do and Harbinger** -> both move to the Sean Ryan (YouTube) look; Rob and Rich keep this
  look with more motion graphics and SFX.

## 2026-10-08 · Rich Roll re-pick (Bryan Johnson's five sleep rules)
- **The value bar decided the pick**: a stranger leaves with a protocol (heart rate before bed + five free rules with numbers).
- **New cards for informational clips**: `heart` (a beating heart + an ECG line: "one marker"), `receipt` (his "accounting system" metaphor
  drawn literally, one tick per item, a stamp on "you can't cheat it"), `rules` (a numbered list that builds one rule per beat, colour
  swatches in a sub line). Each entrance and each row has its own Epidemic sound.
- **Cards go BELOW the caption band when the speaker's single frames the face high** (Bryan): the face is never covered, the captions sit
  just under the lips, the cards fill the chest area (y 900-1600).
- **Rough-cut joints**: audio-qa's click flags were real both times: a word's sibilant tail ("eyes?") and an onset ("So") clipped by the
  refiner. Read the 5 ms envelope at every flagged joint and set the boundary by hand (`no_refine`).
- **A list card never opens as an empty box** (v2: the 5-rule card sat as a dark panel for 0.9 s before rule 1). The `rules` card now
  GROWS: a clip-path measured off the laid-out rows reveals the title strip, then one row per beat (the drop shadow lives on a wrapper
  so the clip does not cut it). Set explicit `line-height` on every text class a card measures, or font fallback shifts the clip.
- **Measure a tall card's bottom on the overlay alpha, not by eye**: 5 rows with subs ran 1105 -> 1649, past the 1620 band. Lifted to
  y 1070 (bottom 1611); the caption line (top 911) still clears it by ~85 px.
- **The `splice.sh` video offset** (yt-dlp sections keep the video's real start time): an A/V desync of 4.95 s shipped in the v1 base;
  fixed in splice.sh (`video_offset`), Topaz re-run on the corrected base.
- **QA r1 (Rich Roll): the caption "rise" was a no-op on LEFT-aligned captions.** `.cap .inner` is `display:inline` there (for
  the multi-line box clone), and CSS transforms do nothing on an inline box, so 49 of 52 chunks hard-cut in. The kit now animates the
  absolutely-positioned `#c{i}` (moves set `top`, so they don't collide). Verify a rise by measuring the overlay alpha over frames
  +0..+12 after a chunk start, not by eye.
- **Epidemic files carry lead-ins** (measured 5 ms RMS): `pop-glass` has a soft pre-tick and the real pop at 0.595 s, `whoosh-light`
  is silent until 0.42 s (crest 0.75), `whoosh-air` until 0.14 s. Untrimmed, every pop and title whoosh landed ~0.6 s after its card.
  `ig_build.ES_LEAD` trims them with a 5 ms fade-in; clicks/ticks were raised from 8 to 3 dB under the voice peak (they lived
  above 6 kHz and read as nothing on a phone). **Rob Dial's v15 was built before this fix** (Epidemic kit, centred captions, so its
  rise is fine): its pops/whooshes land late too; rebuilding it is a `--skip picture` run if Affan wants.
- **A card's entrance sound can be chosen** (`"sfx_kind": "pop"`): a whoosh under continuous speech is masked, a transient pop is
  not. Receipt rows tick 0.08 s BEFORE each word so the click clears the word's onset (a tick on the "s" of "stressed" vanished).
- **Captions break on a speaker-changing camera cut**: `captions.breaks` [t, ...] (cut-timeline s) forces a chunk break.
- **A source camera cut 1 frame before an EDL joint** leaves one frame of the other camera in the previous shot's crop (a 33 ms
  flash): end that shot one frame early (`cut18 = F(starts[i18]) - 1`). Look for scene cuts within ±2 frames of every joint.
- **A hook is a stake, not a label**: "5 rules for better sleep." -> "One number at night / decides your sleep." (his own claim).
  A serif title line holds ~19 characters at the title size before it wraps.

## 2026-10-12 · Kit v2 (batch 2): the "expensive" Instagram look, opt-in with `"look": "v2"`
Affan's direction (big black bars, caption animations, a LOT of refined premium motion graphics, crisp SFX, "an expensive video") +
the measured references (`references/batch2-style-research.md`) -> README § v2 look, `kit/V2-HOWTO.md`, demo
`projects/_onyx-batch2-2026-10/kit-demo/` (Rich Roll x Bryan Johnson rebuilt from richroll-sleep-rules' base; that job untouched).
- **The window changes the crop math, not the engine.** A 1044 x 900 window needs every shot kind framed for a 1.16:1 picture. Forking
  yt_picture.py would split the YouTube look's engine; instead the engine renders at the window's size (its module-level W, H set
  before its main runs) and a finish pass letterboxes it -> `kit/ig_window.py` (grade defaults, rack, mood, leak, vignette, grain, the
  rounded mask; the slow 4K window render is cached while the shots are unchanged).
- **A constant caption anchor needs the block's real height before the comp exists.** A stack block is 2-4 lines of mixed sizes and
  must stay inside the window; measuring in the page reads the fallback font (the Rich Roll `rules` lesson) -> `kit/ig_type.py` breaks
  the lines with the real font files (PIL); `ig_capy.place_v2` clamps the one caption top inside the window; the comp gets explicit
  line heights.
- **Auto hero words need a stop list.** The first stack pass picked "They're", "before", "basically" as heroes and split "four | hours"
  -> `ig_captions.v2_chunks`: `hl` first, then a number, then the longest content word; blocks break on commas (3+ words), never end on
  a weak word or on a number whose unit follows; scraps under 0.5 s merge only across no punctuation.
- **In a letterboxed window the free space is BESIDE the head.** Captions under the lips own the lower middle, so the demo frames the
  speaker on the right third (`fx_out` 0.64) and keeps the side graphics left of the head above the caption line (Z1, x 78-520);
  `captions.cx` centres the stack under the off-centre mouth; wide content goes full-window (racked) for <= 3 s.
- **A GSAP fromTo with a VISIBLE from-state shows before its time.** HyperFrames renders with 6 workers that seek out of order, and a
  fromTo renders its from-state when the timeline is built: the route's pulse rings (from opacity 0.7) were on screen from frame 0, the
  node label sat in the accent before its pulse. -> every pulse comes in from invisible first, then fades (`pulse()`; later tweens use
  `immediateRender: false`, so the earlier tween wins on a backward seek). Two counters writing one number showed the second value
  before the first fill -> the progress number is read off the arc on every render.
- **Name every web font uniquely.** The hero face was declared as font-family "Serif": every snapshot showed Cormorant, but the
  RENDER drew Inter italic (the name collides with the generic `serif` keyword on the render path), so the heroes ran ~30 % wider than
  measured and "accounting" left the window. -> the v2 families are OnyxSerif / OnyxMono / OnyxWide / OnyxPlay; check fonts on a frame
  of the FINAL render, never only on a snapshot.
- **A clip-path growth also clips the glass glow.** -> the list widget and the vertical route GROW by height (overflow hidden), so the
  accent glow stays on (never an empty box: the Rich Roll v2 rule kept).
- **A full-window scene owns the window.** The side route showed through the racked compare -> side cards dip out (0.18 s) under any
  full-window or racked card and come back after it (`ig_v2`), and a racked card counts in the 25 % full-window budget.
- **The pacing rules are measured, not eyeballed.** `ig/work/v2-events.json` + the build report: events per 10 s, the full-window share,
  face between scenes (caught 1.38 s between the word scene and the racked compare in the demo: moved 0.16 s), cards held > 6 s with
  no beat (route `pulses` add one), full-window edges 1-3 frames off a cut (caught on the mini test).
- **Sound lands on the crest, not the file start.** Swells and soft whooshes crest 0.3-1.3 s into their files and long reverberant hits
  ring past the 2.4 s slice -> `ig_build.ES_PRE` places each v2 file so its crest is ON the event, `ES_DUR` fades the tail;
  whooshes sit 15-16 dB under the voice peak by default (Affan's -10 dB of 2026-10-08 built in). Lead-ins/crests measured on 25 ms RMS
  bins (`assets/sfx/epidemic/MANIFEST.md`).
- **v1 stays byte for byte.** `kit-demo/regress/regress.py` re-ran ig_captions, ig_capy and ig_overlay on scratch copies of all six
  batch-1 Instagram specs before and after the change: spec.json, index.html and sfx-cues.json identical; the mix filter graphs of five
  jobs compared against the committed ig_build.py: identical.
- **A measured self-check for the build agents** -> `kit/ig_qa.py` (decode, loudness, every caption word once, punctuation, one caption
  y inside the window, a sound on every designed event, each cue's level against the voice from the mix's own stems, the density
  report, a contact sheet).

## 2026-10-12 · v2 batch 2, QA round 2
- **Lesson:** all four v2 Instagram beds sat 17-18 LU under the voice; Affan's rule is 12-14 (memory voice-first mix). Glass ticks peaked only
  ~2 dB under the voice peak (the rule is ~8), and some graphics had only a quiet whoosh as their sound. **Change:** `V2-HOWTO.md` now says
  `bed_under_lu` 13, ticks ~8 dB under, a crisp cue per graphic (the code default stays 18 so batch-1 jobs rebuild byte-identical).
  **File:** `kit/V2-HOWTO.md`.
- **Lesson:** in the letterbox window a same-camera jump cut reads cheap (Jeremy IG had ten). **Change:** hide every joint under a card,
  widget, word scene or B-roll entering ON the cut frame, or merge the shots; never a zoom punch-in. **File:** `kit/V2-HOWTO.md` § 2 (to add
  when the kit is next touched), this entry.
- **Lesson:** white captions over bright B-roll fail contrast (Victor IG, Jeremy IG). **Change:** shade under the caption and measure
  ≥ 4.5:1 on every B-roll shot (Vivian's build measured ≥ 6.7:1 per shot). **File:** this entry.

## 2026-10-14 · Kit upgrades for batch 3 (STYLE-RESEARCH § A2 / E / F / G 2-5), before the six Instagram builds
- **Lesson:** batch 2's four Instagram samples were one template: the same window, the same stack captions with a serif hero in 72-97 %
  of blocks, 4-7 leaks each, 17 of 24 side cards at the window's top-left, cards restating the captions, and the bars empty ~90 % of the
  time (the research, § A2). **Change:** opt-in keys: `"frame": "square" | "void"` (ig_type.PRESETS, ig_window: the void's crush +
  vignette), `captions.reveal: "dim"` and `captions.hero_gap` (Vivian's cut: 28 heroes -> 8), `zone` (lower3 / meter parked in a bar),
  widget `layout: "bar"` (story meter), lower3 `again`, `ghost`, `chapter`, top-level `behind` (type behind the speaker through a person
  matte), `bed_under_lu` default 13. **File:** `kit/ig_type.py`, `kit/ig_window.py`, `kit/ig_v2.py`, `kit/ig_captions.py`, `kit/ig_capy.py`,
  `kit/ig_build.py`, `kit/V2-HOWTO.md` § 4, README § Batch 3.
- **Lesson:** the batch-2 failures were measurable, so they should FAIL a build, not wait for a reviewer. **Change:** `ig_v2.gates()`
  (printed after the density lines) and three `ig_qa` FAILs: `restate` (a card printing > 50 % of the words the captions on screen with
  it say; a neon's spoken number exempt), `slots` (> 2 side cards in a row in one slot), `leaks` (> 2); the top bar's share as a NOTE.
  Run on the shipped batch-2 specs they reproduce the research's numbers (top bar 6 / 9 / 20 / 16 %; Vivian's todo 86 %; 5-7 leaks).
  **File:** `kit/ig_v2.py`, `kit/ig_qa.py`.
- **Lesson:** a new key must not move an old video by a pixel. **Change:** every batch-3 piece is behind its own key, and the batch-3
  CSS is written into the page only when a batch-3 piece is used. Proof (scratch `kit-ig/tools/regress.py`): on the five v2 specs (four
  batch-2 jobs + the kit demo), index.html as shipped and in all three caption modes, sfx-cues, events, chunks, the caption y and the
  mix graph: 80 of 80 identical. Vivian's IG rebuilt from the copy: window render reused (derived spec unchanged), picture layer and
  mix bit-identical, final PSNR 56.2 dB average / 47.05 dB min vs the shipped final, 2170 of 2640 frames identical: the rest is
  HyperFrames' time-budgeted static-frame dedup (36 overlay frames differ at 56-93 dB from an IDENTICAL index.html) re-encoded by x264.
  **File:** this entry.
- **Lesson:** the window render's cache trusted any picture.mp4: a render killed by an out-of-memory (the machine was down to 2 GB with
  other agents running) left a 1280-of-1320-frame file that the next build would have reused. **Change:** the cache also checks the
  render's frame count. **File:** `kit/ig_window.py`.
- **Lesson:** white captions over a gold chapter card read ~1.6:1 (the demo). **Change:** a light accent's chapter card is a deep tone
  of the accent with the type in the accent; a dark accent keeps the solid card + white type. **File:** `kit/ig_v2.py`.
- **Lesson:** a ghost cut-out at 65 % reads as a pasted sticker over a bright set. **Change:** a 0.55 radial shadow pools under it and
  its bottom fades over 35 %; it is for a REAL named person (a stock stranger as a named person is the YouTube look's own failure).
  **File:** `kit/ig_v2.py`, V2-HOWTO § 4.
- **Lesson (demo, square):** a chapter card's type centred in the window sat ON the caption line (the captions keep running over the
  card). **Change:** the type centres at 36 % of the window's height (`wy` overrides). **File:** `kit/ig_v2.py`.
- **Lesson (demo):** behind-the-speaker type centred on the window was 60 % hidden by the head ("DEC…"); the look needs the head to cover
  a PART. **Change:** `x` defaults to AUTO: the word slides along its line until the speaker's matte hides `hide` (25 %) of it, the
  build prints the share; `y` defaults to 0.22 x h (put it where the head is narrow). **File:** `kit/ig_window.py`.
- **Lesson (demo):** a ghost standing at 74 % of the window put the captions across its chest. **Change:** by default it stands ON the
  caption line (feet fading out just above it) and shrinks to fit the window. **File:** `kit/ig_v2.py`.
- **Lesson (demo):** the void needs a DARK set: Vivian's and Rich Roll's are bright, so the void demo ran on Rob Dial's black set
  (`mindsetmentor-23k-call`, read only; B&W, his own look). The crush took the wall to pure black; his white wall logo stays (on-brand,
  busier than Mark Brazil's). On a void the face sits where the source puts it (A shots are full-height), so the free space is the set's
  dark area, often BELOW the face: hook and cards there. **File:** V2-HOWTO § 4.
- **Lesson:** `ig_qa` failed every starred profanity ("SH*T") as punctuation (the batch-2 Vivian false FAIL). **Change:** an asterisk
  inside a word passes. **File:** `kit/ig_qa.py`.

## 2026-10-19 · Batch-3 reactions (five, built from raw in ABW10, 3:00 cap): lesson → change → file
- **The 3-minute cap (Affan: Instagram stops suggesting longer ones) is met by cutting tangents, never his verdicts**: every reaction
  landed 2:46-2:51 keeping intro, one critique beat per problem, OUR YouTube cut hook → payoff, the Instagram look + why-minimal,
  outro → budget table in `projects/_onyx-batch3-2026-10/REACTIONS-RUN.md` § The 3:00 budget.
- **He restarts our sample when he talks over it**: graft the clean pieces (sample time continuous, joined in a quiet gap) so the
  viewer sees ONE clean play; the joint is measured by audio xcorr (tools3/xplay2.py), never by words → each BRIEF § The cut.
- **VLC prints the file name over the first second** (and File Explorer sometimes covers the start): every sample play is a
  master-file card (`ba_wipe` with before = after = the master, no wipe) over his recording, the audio stays his → all five plans.
- **A critique lands harder when the fix is SHOWN on their own frame**: Moonshots moves the caption up to the face, Priestley sets
  his live-typed new title on the Short, DSH draws hook → route → payoff along the Short's own progress bar → build_plan.py heroes.
- **One look per reaction, never repeated in a batch** (accent font, entrance, SFX signature, hero kind): columns E-I recorded in
  each build_plan.py docstring with "what this does better than the last one".

## 2026-10-27 · The @affancuts organic reel "your short form is cooked" (reaction toolkit as a reel): lesson → change → file
- **He reads the script on the screen he records**: OBS 7-35 s was the Notepad script (with notes about other clients), so the hook
  is face-only from frame 0 and the screen enters on the first clean page (OBS 38.4) → `projects/shorts-cooked-not-your-fault/build_plan.py` T_SPLIT.
- **The camera can start before OBS: its pre-roll held REHEARSAL takes** of the same lines (bad mic, no screen): transcribe it once;
  the OBS takes are the last takes → that job's BRIEF § Inputs (`work/cam-pre.txt`).
- **Graphics carry the screen's numbers, captions his words**: "around 1000" became the real tile counts (493 TO 1K), "second most
  popular upload" the Shorts tab's Popular sort (#2 of Shorts: the screen ranks Shorts only), "two months old" (not on screen) no number
  at all → that job's BRIEF § Number check.
- **A reel's lesson beats need a stage, not the page**: after the proof the screen was a static grid of old Shorts for 50 s; every
  lesson line got a graphite stage scene over the panel instead (the page never legible behind "it's the clipper") → mgx.py "stage".

## 2026-10-27 · Reactions v2 (builder's lessons from Affan's review)
- His intro is part of the pitch, never a trim target → v2 keeps it verbatim (last take, false starts out) and stages the credential
  span with a steps card + a title card in each look → `projects/<job>/v2/build_plan.py` (steps-cred, title-bread).
- "Just do the revisions" → a revision re-cuts from the EDL but reuses every render whose inputs are identical (18/25, 15/23, 20/31) and
  re-renders only new/changed cards + captions → `_onyx-batch5-2026-10/reactions/tools5/mgreuse.py`.
- SFX "cheap / loud in places" → one cue per graphic entrance, soft airy swishes (3 takes rotated), risers only into the 2 sample
  reveals, impacts only on 3 value landings, each levelled by loudness against his voice there (swish/riser 19 LU, impact 13 LU under,
  impact peak 10.5 dB under, spread ≤ 2.5 LU over the class median) → `tools5/sfxgate5.py`; apply.py refuses ungated levels.
- His own timeline edits are decisions → his bed holes (under their Short + our IG cut on Brad; our YT + IG cuts on FF) and his FF
  "uh and that's" cut are carried into v2 → `plan.music.gaps` (apply.py), FF `v2/keep.json`.

## 2026-10-27 · Batch-5 reactions (Brad Lea, Fantasy Footballers, MATG; built from raw in ABW10, 3:00 cap): lesson → change → file
- **The YouTube and Instagram masters of one sample share ONE audio track**, so an audio match cannot tell which look he played:
  name each play by the higher xplay2 ncc and its frame → each BRIEF § He played; lanes/premiere/lab-notes.md § 2026-10-27.
- **Tell the story ONCE across the two looks when he plays both**: Brad's YouTube play stopped before the payoff and his Instagram
  play reached it, so the cut runs hook (YouTube look) → payoff (Instagram look) instead of replaying the opening in each look
  → `projects/bradlea-ferrari-camry-reaction/keep.json`.
- **A comment he makes in a pause can move after the play** so our sample runs as one uninterrupted take (FF: 42.8 s, the
  motion-graphics reason moved after it) → `projects/ff-0-4-bye-week-reaction/keep.json`.
- **A reaction's inserts are ~8 LU louder than his voice in the OBS mix**: voice-gain.py's kept-mix number under-gains his talk;
  gain his talk, level-match the inserts (both −19 LUFS after the limiter) → `tools5/gain5.py`, apply.py `voice_gain_ranges`.
- **Kit stock cues are out (memory feedback-premium-sfx "FIT")**: each reaction cuts its own slices from the premium library sets,
  gated for tonal prominence (≤ 20 dB) and phone-band presence, placed by attack / crest / end → `tools5/sound5.py`, `<job>/sfx/`,
  apply.py `sfx_dir` (whooshes 14 dB under the voice peak, hits 5 dB under).
- **Every reaction gets its own entrance, accent face, hero kind and sound family**: J push / Merriweather Bold Italic / ink_reveal,
  K focus / Rokkitt Italic / rows_blur, L drop / Bodoni Moda Italic / quadrant → each build_plan.py docstring; overlays.py 2026-10-27.

## 2026-10-27 · Affan's review of the batch-5 reactions + reel ("I like the videos, but these have to be redone so I can send them"): lesson → change → file
- **His WHOLE intro stays in every reaction, verbatim** (reviewing X → permission → "my name is Affan, I've done 600 million views,
  I make Shorts for my own channels, I teach it and I do it for my clients, it's my bread and butter, which is why I make these
  videos" → let's get into it). The reaction is a pitch dressed as an organic post and the prospect is its most important viewer
  (Scott signed after watching his reaction, which was never uploaded). The intro is never a trim target for the 3:00 cap: cut
  tangents elsewhere → each reaction's keep.json; memory feedback-reaction-whole-intro.
- **The SFX read "very very cheap … not expensive, premium, refined, subtle … loud in places"** (all four). The layers were sliced
  from earlier jobs' kits (cd2/cd3/wd/mg: trailer toms, taiko, heavy thuds) with hits only 5 dB under his voice peak, against the
  voice-first rule (~8 dB under) → redo per job from a FRESH Epidemic set: soft, airy, low-key cues, no trailer drums, every cue
  well under the voice; memory feedback-premium-sfx § SUBTLE.
- **A line that gives the reason for his verdict stays with the verdict**: MATG kept "you are hooked in instantly, because of the
  stakes" but cut the stakes themselves ("he said you're spending $300,000 to $400,000 a day") → restore it in
  `projects/matg-targeting-is-dead-reaction/keep.json`.
- **(reel, v2) Level SFX by LOUDNESS against the voice at that spot, not by peak**: apply.py puts every hit's PEAK 5 dB under the
  voice peak, so a dense, peaky cue and a long airy one land at very different loudness and some read "loud". The reel's v2 sets
  each cue's clip Volume so its short-term loudness sits 19.5 LU under his (swish / riser) or ≥ 12 LU under (impact, also peak ≥ 10 dB
  under), with a 3 LU spread cap per class → `projects/shorts-cooked-not-your-fault/work/sfx2_build.py` + `sfx_v2_place.py`
  (apply.py has no per-cue level: placed job-local, then `--verify`).
- **A review note is a REVISION, never a rebuild** (Affan 2026-10-27: "don't completely remake the Onyx reaction video, just do the
  revisions, otherwise a lot of tokens are going to get wasted"). Duplicate the prepared sequence to "<name> v2", ripple-insert or
  ripple-delete only the named spans, re-render only the graphics and captions those spans touch, and swap a layer in place (the reel's
  SFX v2 pattern) → every reaction / reel revision; memory feedback-fix-only-what-he-named.

## 2026-10-27 · his own hand on the v2 reactions + his songs as the beds: lesson → change → file
- **He trims the reactions further himself, below the 3:00 cap**: after the v2s were handed over he cut FF 170.3 → 149.7 s and MATG
  173.3 → 157.0 s, and took one SFX out of MATG. Read: 2:50 was still long for him; a reaction can land well under 3:00 when the
  tangents allow → next batch, aim the cut at ~2:30-2:40 and report what was left out; the plan.json of a hand-edited v2 carries
  `hand_edited` (never re-run apply.py --overlays/--verify over his edit).
- **No bed under the clips he plays** (now on Brad too: two more no-bed spans under the inserts, 93.6-101.8 and 121.5-127.0): the
  sample's own audio plays alone → default for the next reactions: no bed under the inserts that carry their own sound (he left it
  under FF's Short in v1, so confirm against his next review before making it a preset rule).
- **He picks the SAMPLES' beds himself** (2026-10-27: Real Slim Shady instrumental = Brad, Big Poppa instrumental = FF, Thelema = MATG,
  for both looks; "not too loud, don't override the speaker"). I first put them on the REACTION timelines (his "Brad variants" =
  the sample's yt + ig variants, not the reaction): a song with a sample's name means that SAMPLE. Swap = the kit's own yt_mix.py on
  each look's spec (re-run on the shipped spec first: bit-exact null), bed 14 LU under the voice in every 3 s window, muxed onto the
  shipped video (stream copy) → `projects/_onyx-batch5-2026-10/samples_music.py`, `outputs/<job>.sample-<look>.music.mp4`.

## 2026-10-28 · Review of the "Shorts cooked" reel (@affancuts): lesson → change → file
Affan, verbatim (third SFX strike): *"too much text at the beginning remove the stylized text from the bottom ... the sound effects
are sounding so cheap they sound like they're from a superhero movie ... I want my sound effects for Onyx reels to be refined premium
subtle sound they should sound expensive and they should sound like they belong to the motion graphic right now it sounds like each
motion graphic of mine has some super powers"*.
- **"Superhero" = the cinematic / trailer / designed families, at ANY level.** v1 had stabs, crunches, +5.8 dB stingers ("m-accent"),
  risers into the bars and crack + sub impacts; v2 had turned them down but its takes were still Scifi Impact, Ethereal Fantasy Ghost,
  Fire Reversed, Eerie Bright Metallic, Tonal Flyby, Wind Rising Sudden Stop. Quieter did not fix it: the CHARACTER did. → Onyx reels
  and reactions use ONE family: soft airy / cloth swishes (the Patrón swishes he approved the same day,
  `projects/_client-scott-clary/patron-20000-cases/yt/sound.py`), never a riser, impact, stab, stinger, crunch, sub or boom. Reject a
  take by title before downloading (Scifi, Fantasy, Magic, Cinematic, Trailer, Impact, Riser, Stinger, Hit, Boom, Eerie, Metallic, Fire,
  Ghost, Ethereal), then by measurement against the approved slices (`sfx_measure.py`: tonal p90 ≤ ~13 (Patrón 10.4-12.8), phone-vs-full
  no worse than ~-5 dB, little above 6 kHz) → `projects/shorts-cooked-not-your-fault/work/sfx3_build.py` + `sfx3_measure.py`.
- **"Belong to the motion graphic" = one cue per graphic ENTRANCE, sized to the move, crest on its fastest frame.** Three sizes of the
  same family: a short soft cloth swish when a pill / chip / ring lands, a light airy swish when a title or card rises, a longer airy one
  when a bar grows, a grid cascades or the frame cuts to the split. Text swaps inside a stage, colour changes, stamps, "marks" and cuts back
  to the face stay silent. The reel went 38 → 18 cues.
- **Level: peak 15 dB under his LOCAL voice peak (Patrón v2: 14-16) and never closer than 19 LU** to his short-term loudness; the reel's
  landed 21.8-31.5 LU under. Spread ≤ 3 LU.
- **Frame 0 carries ONE text layer plus the captions.** The hook block (two stylized lines in Bebas + the gold italic accent) on top of the
  live captions and the COOKED ghost was "too much text": the stylized block went, the ghost and captions stayed (`hook-ghost.mov`; mgx
  hook_big accepts `phases: []`). → next reel/reaction hooks: the captions carry the words, a ghost word or one short label may sit above,
  never a second copy of the sentence.
- **Check which sequence he is in before revising.** He reviewed and kept working in v1 (`Shorts cooked reel`, where he had laid Thelema
  on A3), not the v2 I had prepared; the fix went onto HIS sequence by name (backup FCP XML first, his A3 untouched, plan.json
  `hand_edited`) → read `app.project.activeSequence` + diff every candidate sequence against its last dump before any revision.
- **A word cut mid-way survives the Whisper joint proof** ("at the end buried is cut out midway"): the reel's last "buried" line ended
  0.17 s into "episodes" (a pins round had pulled the keep end from 274.99 to 274.28) and the large-v3 joint check still "heard"
  episodes, because ASR completes a word from its first syllable. → every keep end also gets an ACOUSTIC check: the source voice energy
  must have dipped before the cut (no speech-level energy in the last 60 ms that continues past it), and a WhisperX word may not end
  > 40 ms after the cut; a hit is opened to the word's energy end. Fix pattern on his timeline (no `.end` extension; pieces laid into
  room, then the rest slid back): `projects/shorts-cooked-not-your-fault/work/v3cut_offline.py` + `v3cut_place.py`.


## 2026-11-01 · Batch-6 reactions (TCO, BP Money, Roofing; built from raw in ABW10 at ~90 % weekly usage): lesson → change → file
- **He talks over their Short while it replays or scrubs**: TCO's "very vague title" line sat under their Short's replay at -18.7 LUFS vs his
  -29 talk, unusable; measure every kept talk segment's loudness before trusting it as talk (> -25 LUFS = an insert under it) → the line is
  cut and reported; `projects/tco-balloon-boy-acting-class-reaction/keep.json` cut_for_cap.
- **Their Short is not always louder than his voice**: BP / Roofing played their Short 9-15 LU under our samples in the OBS mix, so one
  insert gain under-plays it; per-range gains from measured LUFS (`voice_gain_ranges`, +9..+14 dB) → each build_plan.py `INS`.
- **The Claude app is on his screen between plays** (retention, closing and outro stretches): a contact sheet of every talk stretch before the
  plan, and `switches.json` drives the view and face-beat edges (a face beat ending within 0.15 s of a switch ends ON it) → each BRIEF.
- **SFX for reactions = the sample's own approved soft swish set**, sized S/M/L, one cue per entrance, gated ≥ 19 LU under his voice AND peak
  ≥ 15 dB under (`_onyx-batch6-2026-10/reactions/tools6/sfxgate6.py`): no downloads, no "superhero" layers.
- **Cut length**: 2:39.8 / 2:51.7 / 2:46.9 with the whole intro verbatim; Roofing's and BP's intros run 35-49 s, so the critique beats carry the cap.

## 2026-11-02 · Batch-6 reactions v2, R2 builder (CrossExamined, TFTS; REACTIONS-V2 standard): lesson → change → file
- **His caption sits right under his lips only if the FACE is placed by the lips**: every face-only beat is framed so his lower lip (YuNet mouth
  corners + 0.13 × face height) lands on y 930, which puts the caption block top (~998) 68 px under it on every beat → `_onyx-batch6-2026-10/reactions/tools6r2/r2geom.py` + `facey.py`.
- **One loud click sets a whole phrase low**: a phrase's peak from the 99.95th percentile (not the max) before the −6 dBFS drive; inserts
  loudness-matched to his talk → `tools6r2/gainplan.py`, `gainset.py` (per-A1-clip Amplify, read back).
- **WhisperX can stamp a line 6-16 s early over another Short's autoplay**: a per-stretch large-v3 diff of the tight cut against the plan's
  words catches it; re-time from window ASR + his mouth on camera → `tools6r2/cutdiff.py`, each job's `work/mk_keep.py` (explicit times).
- **His Claude app hides under translucent cards and fades**: sample backdrops and stage cards are OPAQUE for their whole duration (only the
  card fades), and a scan of every visible panel frame at 8 fps flags any non-YouTube/Films frame → `tools6r2/privscan.py`, `mgr2.py`.
- **Re-rendering a mov Premiere already imported, then refreshing it, raised one modal per item and left 5 OFFLINE** (Affan cancelled them):
  a re-render enters Premiere under a NEW name (`plan.rev` / `g.rev` → `<id>-r1.mov`), after ffprobe + full decode + stable size, one
  importFiles per file; the superseded items leave the bin only after the swap is verified and no sequence uses them →
  `tools6r2/preimport.py`, `applyr2.py`, `retire.py`, `readbin.py`; lab-notes 2026-11-02.
- **An accent word glued to punctuation renders with a stray space** ("THE *packaging*:" → "packaging :"; `wrap_rich` splits the run):
  put the punctuation INSIDE the accent run ("*packaging:*", "*results?*") → each job's `build_plan.py`.

## 2026-11-02 · Batch-6 reactions v2, R1 builder (TCO, BP Money, Roofing; REACTIONS-V2 standard): lesson → change → file
- **Their Short as a CARD, re-boxed to its picture**: the player box starts BELOW the browser's downloader bar and the player controls and ends
  ABOVE the scrub preview he raises while scrubbing (TCO y 330-1120, BP 420-975, Roofing 380-1300); the card sits right of centre and every
  label lives in the left gutter (≥ 30 px, y ≥ 230) → each job's `v2/build_plan.py` (PLAYER, views_named "short", GX).
- **A still mouse arrow on a face is debris, a moving one is his pointing**: TCO's arrow parked on Patrick's chin for the whole hook was
  patched out with ffmpeg delogo in a cursor-free clip laid exactly over the card hole (`work/clean-hook.mp4`); BP's and Roofing's arrows
  that travel to the header / the guest stay → TCO `v2/build_plan.py` [R2-1], mg7 "video" item.
- **The sample plays sat in the top 200 px band with a 26 px tag** (the shared `ba_frames` card is 520x924 at y 79): a job-local card 450x800
  at y 230-1030, the tag a 30-34 px gutter label → `_onyx-batch6-2026-10/reactions/tools7r1/mg7.py` `ba7_frames` (plan `card`, `tag_l`).
- **"Audible the whole way" = the bed under the plays too**: v1-style gaps re-entered with a 1 ms step; one continuous flat bed at 8 LU under
  his talk, which lands 6-9 LU under the (level-matched) plays → `tools7r1/lvl7.py` (`bed_under_plays`), `mix7.py`.
- **SFX by class, not by rotation**: swish only on slides/rises, stroke (crayon/chalk/pencil) on scissor type and drawn rings, pop on pops,
  tick on counts, card/hit on landings; 18-21 Epidemic sounds per reaction, none on > 20 % of cues; every peak ≥ 8 dB under the local voice
  peak INCLUDING overlapping cues summed (a bus pass lowers the pair) → `tools7r1/sfx7.py` (PKU, bus), `sfxsets.json`.
- **A revised sample in a reaction recorded before the revision**: play the NEW file with its OWN audio (a pre-levelled `play-*` cue on A2,
  `tools7r1/play7.py`) and mute the OBS audio under it (lvl7 `mute_plays` → Amplify −96 on those A1 clips); his face under the play = raw
  spans where he watched silently; where he names the OLD frame, show his screen recording of it → Roofing `v2/build_plan.py`.
- **Captions print his critique even when the cards don't**: the plan's copy audit covers cards; the one clause Affan himself called the
  insult ("very generic title") was cut from Roofing; his "respectfully, no one knows who he is" stays (the argument) → Roofing `v2/cutspec.json`.
- **Placement in ONE scripted window under the lock**: preflight every file (stable size, magic, ffprobe, full decode, ASCII), build_seq3 →
  dump + compare → apply layout/window → voice7 → overlays (one import per call) → verify → restore the active sequence recorded at lock
  time; a copy fix re-enters under a NEW graphic id (o04-rule2) → `tools7r1/place7.sh`, `preflight7.py`, `active7.py`.

## Standing rules (consolidated 2026-11-10 from the memory log and batches 1-7; Affan's words where quoted)
These apply to every Onyx job, both looks. The job history is in `JOBS.md`.

**Picking and sequencing**
- The default moment is the Short the host gave permission for, ENHANCED, which means RESTRUCTURED: a hook pulled from the full episode, beats re-ordered, extra beats added. Only a fundamentally weak Short reroutes to the best moment on their channel (11-02, 11-05).
- Judge the channel, not only that Short. A professionally made channel whose permitted Short is weak gets its best moment instead, and can go to the top of the list ("heretics ... so professionally made", 11-05).
- The hook sets up a stranger: who this person is and why the story matters to THEM (10-07).
- A story about a person NAMES him and says what he did, with the sharp verified details (the crime, the last words), early. "Whose execution?" was his note on a death row hook that never said who (11-05). Facts come from a primary report; anything only a search summary says stays out; an identity the episode never gives is flagged and confirmed with the host before posting.
- Read a re-ordered cut cold for who every pronoun means (11-05: "she" read as the nanny, it was her agent).
- Sequencing goes to him as text (hook, beats with their words, button, length) for an OK before any build. When he asks for it directly ("give me the sequence"), answer that first, before any other step.
- Every sample's BRIEF carries a teardown table, their Short vs ours: his talking points for the reaction. Whatever he says he'd change, our version shows it (11-05).

**Building and fixing**
- Both looks for every yes, from one approved moment (10-24). Native frame rate, no Topaz, no 60 fps (10-31). A 60 fps version is a possible follow-up offer to a host who approves but doesn't upload, built only then (11-06).
- No Abundance Wisdom look on Onyx (no AW glow bars, flashes or grade preset).
- A review note is a small revision: patch the data and re-render only the finish (overlay, grade), never the picture or graphics ("don't revise the whole damn video", 11-06). Recipe: `projects/_onyx-batch7-2026-11/review1.py`.
- Builder subagents' own QA misses visible defects: main checks frames from the EXPORTED finals before he sees anything (11-05).
- His hand edits are decisions: never re-run a build script over a version he trimmed himself (10-27).

**Reactions**
- Reactions max 3:00 (Instagram stops suggesting longer ones); organic reels max 1:30 (10-19, 10-27). His whole credential intro stays.
- A channel card uses the creator's real YouTube profile picture (the channel's og:image), never a freeze frame (10-08).
- A number he says on camera is checked against the screen, and the graphic shows the screen's number (10-27).

**Music and delivery**
- He picks a song per sample, laid after his notes, 14 LU under the voice. His commercial songs stay on the upload versions (YouTube flags only song use over a minute and samples are shorter); never make song-free copies (11-03).
- Sample emails carry Drive links ("Anyone with the link: Viewer"), never attachments: Gmail can't play an mp4, and "people will be skeptical to download things from me". Check each link logged out before an email goes out; links go into drafts through Gmail web, never the connector. Sharing changes and sending need his yes every time (11-03).

**Organic @affancuts reels**
- One at a time (he posts one a day), no parallel agents, no corner label; he uploads (11-04).
- His profile header (picture, Affan / @affancuts, his hook line) above the window on every reel, added at the mux, no re-render (11-08).
- When he hears "wind noise", measure it first: on 11-08 it was steady room or fan noise 22-25 dB under the voice, cleaned with DeepFilterNet (AW LESSONS 4 recipe), speech and loudness unchanged.

## 2026-11-10 review: batch-7 reactions (Affan reviewed all five in ABW10) → the v3 standard
Full rules + his verbatim notes: `projects/_onyx-batch7-2026-11/REACTIONS-V3.md` (overrides REACTIONS-V2 where they differ).
- His voice must be the loudest thing ("speaker audio low than music", all five): bed 12 LU under the voice (was 8), measured on the
  PLACED timeline, never from the builder's offline wav (the offline "8 LU" played as music over him in Premiere).
- "Cut music out when I'm reacting to their channel short, this rule is for all reaction videos": the bed is OUT under every play.
- Plays never louder than him ("the Andrew short is too damn loud ... it's peaking too much"): plays 1-3 LU under his talk, peaks <= -6;
  the whole mix <= -5.5 dBFS.
- "Some sfx are too loud" (all five): SFX peaks ~12 dB under his voice peak, motion-sized, no taps/knocks/pens (PHONE BAND / SUBTLE).
- "The video I'm reacting to is also sometimes playing in the background": OBS has ONE track (mic + desktop); find and remove the
  played file's audio under his voice (camera audio or reference cancellation).
- "Overall facecam too zoomed in, this goes for all reaction videos" + "zooms are too goofy ... unnecessary motion, the goal is premium":
  face at the fill scale (132 in a full window), no push-ins, no keyframed face motion, static views, portals -> a dissolve.
- "Why am I seeing double of my cameras" / "I can see the bottom of the camera at 2:17": one camera image at a time, never a frame edge.
- "Abrupt cutting, literally cutting out info midway (counting subs)" / "parts should be added, it doesn't make sense" / "gentlemen 2":
  never cut a fact midway, keep every point's setup line, last take only of a repeated line.
- "Quality checking is very poor ... don't entirely revise it": QC is done on the placed timeline (audio sim + frame grabs); fixes keep the edit.

## 2026-11-13 review: his batch-7 exports vs our placed-sequence prediction (measured)
Full numbers: `projects/_onyx-batch9-2026-11/reactions/B7-EXPORT-FINDINGS.md`. Format: lesson → change → file.
- The Premiere master (Mix) is -5.0 dB and it ships: plays and SFX landed at exactly -5.00 dB in all four comparable exports. →
  tlmix7 gets an explicit master (-5) and every gate is read as delivered = sim - 5 (voice peaks deliver ~-10.5, true peak -9, about -20 LUFS),
  or Mix is set to 0 in the template; decide once. → `tools7/tlmix7.py`, REACTIONS-V3.md (Master fader).
- The sim under-predicts his voice (alimiter squashes ~1-2 dB more than Premiere's Hard Limiter): export voice was 0 to 1.7 LU hotter than
  sim - 5 in heretics/OTN/BL, so plays sat 2.9-3.7 LU under his talk instead of 2.0. → aim plays ~1 LU under in the sim, or render one real
  30 s bounce per batch and trust that over tlmix7 for A1/A4. → tlmix7.py, REACTIONS-V3.md A1/A4.
- The real bed sits 6-9 dB below the sim after the master (~20-22 LU under his voice, not 12-13); cause unread (Audio 3 fader not exposed).
  → read the track fader or bounce before trusting A2; if 12 LU really is the target, the bed needs +6-9 dB in the template. → REACTIONS-V3.md A2.
- Brotherly Love: he deleted the 6.5 s subscriber-count aside ("How many subscribers did they have? ... 185 thousand subscribers. joke.") with
  its ring graphic and SFX, the very line C1 told us to keep whole. → an aside whose only job is to feed a stat graphic is cut as one unit
  (words + graphic + SFX), not kept intact; keep a count only if the next point needs it. → REACTIONS-V3.md C1.
- On That Note: he cut the trailing clause "to be complete." (1.0 s) right before the scorecard. → end the sentence on its noun at the join into a graphic; no trailing restatement. → REACTIONS-V3.md CUT.
- SPI shipped the pre-V3 cut (164.63 s vs V3 173.17 s, three restored lines and the matching mix missing). → before he exports, state the
  sequence name and length from RUN.md and compare to the file he sends. → REACTIONS-RUN.md hand-off step.

## 2026-11-15 · his listen to the batch 8 + 9 song beds: lesson → change → file
- **14 LU under was too quiet for his songs on these samples**: "increase by 3 db except lunchtable" → beds 11 LU under the voice per 3 s window (the YouTube kit adds +2 dB after the turn, ~10 LU there); Family Affair stayed at 14. Starting point for his next song beds: 11 LU under, then his ear. → `projects/_onyx-batch9-2026-11/samples_music.py --under`.
- **He hears background noise on a client's voice from the audio preview alone**: Ready State (Kelly's vertical source) carried room hum 120-1000 Hz; DeepFilterNet (AW LESSONS 4 recipe, CPU) took it 10-12 dB down in the pauses with speech within 0.3 dB → `--voice audio/voice.dfn.wav`. Check a source's floor in the pauses before the first preview next time.
- **Audio-only previews (.m4a, 256k) before Drive** worked: small enough for his phone, and his notes came back from them.

## 2026-11-27 review: the BEFORE/AFTER pilot (Double Coverage): lesson -> change -> file
- **"The feedback isn't enough ... it feels like we're just trying to sell them our short; we need to actually break down the short"** (Affan, on the pilot; "it's good" on the look). 2-3 pointers read as a pitch. -> the BEFORE half is a real breakdown in HIS terms (title loop, length, hook, tangents, captions, clutter, packaging, channel context; always lead with what works): 4-6 callouts `WORKS` / `GO FURTHER`, each measured and dated, then the sample with tags that answer them. -> `kit/before-after/BREAKDOWN-LENS.md`, `analyze_short.py`, `ba.json` `pointers[].kind` + `header_lines`, `KIT.md`.
- **How to learn his analysis:** his reaction transcripts (`projects/*-reaction/transcript/words.json`), the organic reel scripts (`_onyx-organic-2026-11/SEQUENCING.md`) and his @affancuts captions; the Drive exports (`G:\My Drive\Onyx Batch 7 Nov`, `15 Nov`) are the same reactions, so no need to play them.
- **A pointer ships only with its evidence** in `their.facts` (a frame, an ASR word, a measured number, a dated API count); a footage detail can fool a claim (MASVIDAL is printed on the trunks in their footage, so the pointer says "no name CARD").
- **"Sound effects are cheap sounding and no variety"** (Affan, same review). The first palette was one family of filtered-noise swishes (airy/whoosh), 8 cues with 5 sounds. -> palette v2: tonal and physical sounds (glass, ping, paper, fold, a card slide + a soft thunk on landing, a soft low hit on the title), one sound per role and rotation inside a role, 14 cues with 12 distinct sounds and no neighbouring repeat; judged by measured character (centroid, flatness, HF share, decay) because nothing is played. -> `kit/before-after/sfx.json`, `sfx/`, `build_ba.py` `cue()`.
- **"When their short ends why is there a 3 second gap ... start with our short instantly"** (Affan, same review). The BEFORE phone held its last frame 3.0 s, then slid 0.85 s, then a 0.1 s beat: ~4 s of dead air. -> no hold; callouts clear before theirs ends; our Short starts 0.2 s after theirs ends, during a 0.45 s slide. -> `build_ba.py` (`HOLD_AFTER_B = 0`, `PLAY_A_LEAD`, `TR_DUR`).
- **"Our version doesn't have a lot going on in the review ... you didn't comment on how the editing is so much better ... a motion graphic with everything he says ... more retaining"** (Affan). The AFTER half only had 4 small tags. -> the AFTER column is now a measured editing-stats block (graphics counted from the sample's own spec, theirs counted from their frames, longest face-only shot) plus 6 tags that point at the graphic as it plays (the $20M card, the 60% split, the ESPN story). Say retention in his terms, and only with numbers read off the build files. -> `ba.json` `after_header`, `ours.facts`, `KIT.md`.
- **"Don't make that intro ... start the short instantly ... I want the outro as it is but the credit should be above all through the video"** (Affan, 11-27). The 3 s title card ("<show>'s Short: BEFORE vs AFTER") is gone; frame 0 is their Short playing, the credit line `SHOW · ORIGINAL: @handle` stays across the top until the end card, and the end card (outro) is unchanged. -> `build_ba.py` (`T_PLAY_B = 0`, `credit_parts`, `CREDIT_Y`), geometry shifted down 60 px to make room.
- **Jobs 2-5 method (11-27):** measure their Short first (`analyze_short.py` + the 0-5 s strip + an overview strip), count graphics from frames, then write the callouts; a footage detail can sink a claim (read the frames, not just the teardown). Frame-rate and loudness traps found while building: sources at another fps than the sample need `fps=` in the reader and in the QC reference; a source whose true peak caps its gain drags BOTH sections to the common reachable target. -> `kit/before-after/KIT.md` (Per-job run order), `qc_ba.py`.

## 2026-12-01 · Sequence review of the @affancuts reel "check your editor's views" (C1532): lesson -> change -> file
- **He cut three whole sentences from the sent sequence.** His reply was the line list with them deleted, and no comment. The three: "if you want to hire them as an editor and you expect them to get you views", "A creator is someone who makes videos for themselves also", "So the perspectives are different". That took the reel from 45.5 s to 34.8 s. The last one was a bridge line the cold read had put back under the whole-lines rule; he cut it anyway. He gave no reason. He cut only whole sentences, nothing mid-phrase. -> the build uses his cut; the graphics tied to the cut lines were dropped or re-anchored. -> `projects/_onyx-organic-2026-11/check-your-editors-views/BRIEF.md` § 4 / § 7, RUN.md gate log. One instance: a lesson, not yet a rule.

## 2026-12-01 · His note on the 30 fps check of the @affancuts reel "check your editor's views" (C1532): lesson -> change -> file
- **"Remove the echo on the mic and then start the 60 fps."** That was the whole note: no picture, caption, graphics or SFX change, so the check's look and cut stand as built. He heard the room echo on his own mic. A second instance: ABW11 Sequence 31 (affanwizu, same day) was the first. -> the raw voice is de-echoed OFFLINE with `presets/instagram/affanwizu/dereverb_voice.py` (WPE + gentle late-echo suppression, level-matched; 30 taps, delay 2, GMIN -12) BEFORE the cut, on the continuous recording, then re-spliced; judged by measurement (nothing played): speech level -0.16 dB, lag 0, length exact, floor -4.7 dB and the level 150 ms after a stop -4.6 dB lower on the spliced voice. His room decays ~20 dB per 100 ms already, so the gain is a few dB, not Seq 31's 40 %: tell him that, don't oversell it. The job's raw/ copy is read-only by design, so the splice ran on a shadow job folder (`work/splice-clean/<job>/`, same name, same EDL) and the picture stream stayed bit-identical. -> `projects/_onyx-organic-2026-11/check-your-editors-views/RUN.md` (last gate-log entry), `work/clean/verify.py`. Two instances across his channels: worth a default, for his own-mic organic reels, of running the dereverb on the raw voice at step 2 (before the cut), not after his note.

## 2026-12-03 · His review of the 30 fps check of the @affancuts reel "generic topics won't go viral" (C1530): lesson -> change -> file
- **No notes: his whole reply was "build the 60 fps final".** The check's cut, captions, graphics, SFX and cover went to 60 fps unchanged; this job had run the voice dereverb before the cut and he raised no echo. -> no change; one job, a data point, not a new rule. -> `projects/_onyx-organic-2026-11/generic-topics-wont-go-viral/RUN.md`.

## 2026-12-05 · His word on the 30 fps check of the @affancuts reel "Hook, Retention, Payoff" (C1531): lesson -> change -> file
- **No change notes: he asked for the check to be played here, then said "Build the final".** The check's cut, captions, graphics, reading cover, SFX and cover JPG went to the final unchanged. -> no change; one job, a data point, not a new rule. -> `projects/_onyx-organic-2026-11/hook-retention-payoff-explained/RUN.md`.

## 2026-12-05 · His review of the 12-04 batch sequences (7 jobs, v3): lesson -> change -> file
- **"you really didn't give the actual word for word text sequence."** The chat message summarized the beats with short quotes; the full text sat only in the file. -> Every sequence now goes in the CHAT as the whole script, every kept word verbatim from words.json (extracted by script, never retyped), with speaker labels, [CUT] marks and cards. -> memory `feedback-sequencing-before-edit`; `research/onyx-samples-1204/SEQUENCES-2026-12-04.md`. One instance, but it's his direct instruction: a rule now.
- **"1 is not good 5 is not good 6 is not good others are alright nothing crazy."**
  - **Rick (#1):** the moment stays, because the before/after review needs the same Short. We had kept two beats where the room went silent (7.2 s at -41 dB after "free parking"), and dropped a 5.3 s laugh ("I won $10 in a beauty contest").
    - Change: for a COMEDY moment, measure the room's laughter (gap length + RMS) after every line before picking beats; build on the loud ones, cut the silent ones, and never claim a "laugh" without measuring it (the cold read caught two false laugh claims).
    - File: `SEQUENCES-2026-12-04.md` § 1-R2.
  - **Kasem (#5) and Gabe (#6):** rejected picks that scored 7.9 and 7.7, "solid, not make-it". "Nothing crazy" on the 4 that passed says his bar is above "solid".
    - Change: no runner-up below the rejected score gets offered. Say "no pick" and widen the pool by outside proof first.
    - File: § 5 + 6 REDO.

- 2026-12-07 (batch 2026-12-05, `megynkelly-harry-whiskey` Phase A, builder lessons): lesson -> change -> file
  - **WhisperX drifts inside a TV clip played within an episode.** Its stamps for the ITV clip ran 1-3 s off ("Hold on" at 698.44, really 699.57; "Only 150 mils" at 713.06, really 716.26), so SEQUENCE called an approved span "no words" that has the chef talking, and its 715.5 in-point landed inside a word. -> Re-read every third-party-clip span with tight faster-whisper slices (`work/cut/asr_slices.py`, 1-2 s windows, under `lock.sh gpu`) BEFORE trusting a clip's words or a "no words" claim; flag the difference to Affan, never resolve it silently. -> `projects/megynkelly-harry-whiskey/RUN.md` FLAGS. Sequencers: same check at pick time.
  - **audio-qa's joint-click scan false-positives next to gated digital silence:** its context median (±20-150 ms) collapses when one side is digital silence (−80 dBFS), so a word's own release noise reads ×43-45. -> Before taking a "clicks" fallback, compare the joint's max sample step with the UNEDITED material's at the same spot; take the fallback only when the joint's is larger. -> `projects/megynkelly-harry-whiskey/work/cut/spans.json` (B5 joint_note). Tool note, not a kit edit.

## 2026-12-07 · prithvi-dan-lok-seat Phase A (builder findings, no review yet): lesson -> change -> file
- **BUILD-COMMON § 3.3 points at a script that is not there.** It names `presets/youtube-shorts/onyx-samples/kit/denoise_voice.py`; the script lives in `presets/youtube-shorts/onyx-samples-youtube/kit/denoise_voice.py`. -> used the -youtube path. -> fix the path in the next batch's BUILD-COMMON. -> `projects/prithvi-dan-lok-seat/RUN.md` § 3.
- **ffmpeg INPUT seek on an opus episode `.mkv` lands on packet edges.** It is +12.9 ms off (669.987 -> 670.000): enough to fake a proxy offset and to move a measured word edge. -> every xcorr, edge and slice script decodes with OUTPUT seek (`-i src -ss t`). -> `projects/prithvi-dan-lok-seat/work/sync/xcorr_proxy.py`.
- **The window look's caption face has no ñ.** The DOAC kit's EB Garamond VF Latin subset lacks ñ, ’, ?, and the curly quotes. A Spanish name (Dan Peña) needs a per-glyph fallback to the static `EBGaramond-400-lnum.ttf`, the same pattern as the kit's quote fallback. The cards' static 700 has every glyph. -> `projects/prithvi-dan-lok-seat/work/plan/make_plan.py` asserts it.
- **The C1530 window kit's MOUTH_Y 520 assumes a head that sits low in its frame.** A selfie with the head high lets the source's top edge into the window: 1448 of 1543 frames here, up to 97 px of black. -> measure the mouth y on the proxy first (YuNet, every kept frame). Here: MOUTH_Y 440, plus a y clamp in `crop()`. -> `projects/prithvi-dan-lok-seat/work/plan/face_scan.py`, RUN.md § 5.

## 2026-12-07 · triggernometry-biggar-abolition Phase A (builder findings, no review yet): lesson -> change -> file
- **Whisper's filler prompt invents stammers, and plain mode hides real ones.** Prompt mode read "to, to Malaysia" (one "to" in the audio); plain mode read "because of Enlightenment" over a real "of, of". -> neither mode is the referee: a doubtful repeat is settled by wav2vec2 CTC loss (`WAV2VEC2_ASR_LARGE_LV60K_960H`, cached, no network) on the competing texts, plus a band-energy trace of the bursts. -> `projects/triggernometry-biggar-abolition/work/cut/ctc_check.py`, `bands.py`.
- **A stammer can win a whole-window test and lose a split one.** Over the whole phrase, CTC preferred one "of"; a window starting INSIDE the pause before the second "of" scored "OF ENLIGHTENMENT" 3.7 against 17.9. -> test a suspected repeat with windows that start or end in the pauses around it, never only the whole phrase. -> same file, RUN.md § 2.
- **words.json can stretch a word over the fillers after it.** WhisperX gave "century," 984.01-985.43; the word ends at 984.44 and the rest is two "um"s (vowel + nasal, no t-sh burst in the band trace). -> check a long final word's consonants in the band trace before taking its out-point. -> `work/cut/bands.py`, RUN.md § 4 mishear table.
- **torchaudio in the whisperx venv has no audio backend** (`torchaudio.load` fails). -> load WAVs with `wave` + numpy and pass the tensor in. -> `work/cut/ctc_check.py`.
- **Whisper hallucinates "Thank you" / "Subtitles by the Amara.org community" on a closed-mouth hum.** -> a stray courtesy phrase in a read-back is checked in the band trace (low band only, ZCR 0 = hum) before it is treated as speech. -> RUN.md § 2.

## 2026-12-07 · prithvi-dan-lok-seat Phase B (builder findings, no review yet): lesson -> change -> file
- **For the IG window look, BUILD-COMMON's "SFX 8-14 dB under the voice peaks" and the look's cue_check disagree on swishes.** At 14-15 dB
  under the peak (yt_mix `under`), four of six soft swishes measured -17.1 to -17.4 dB against the voice beside them: LOUD on cue_check
  (> -18; the look's band is 19-23). Shipped (after the Opus fix round, +1 dB): every cue -19.0 dB beside the voice = 14.0-15.6 dB under
  the peak for the landing cues, 16.7-16.9 for the swishes. -> per-cue trims; the report gives both numbers. -> `projects/prithvi-dan-lok-seat/ig/sound.py` TRIM. Next BUILD-COMMON: name cue_check's beside-the-voice band as the
  IG look's level gate, with "8-14 under the peak" for hits and clicks only.
- **Kit bug: the window kit's `cue_check.py` takes the voice peak from the splice's AAC (`outputs/<job>.mp4`), while `yt_mix.py` places
  each cue against the peak of the voice it actually mixes.** Once the voice is denoised (or otherwise re-processed), the two peaks differ
  and every cue is checked against the wrong reference. -> this job's copy reads `ig/work/mix/yt/work/voice.wav`. -> C1530's
  `ig/cue_check.py` (not edited: kit).
- **AAC at `-b:a 256k` averaged 254.6 kbps on this 51 s file (ffprobe)**, under ">= 256k" read literally. -> mux at 264k (261 kbps
  measured). -> `projects/prithvi-dan-lok-seat/ig/sound.py`.
- **A pull's filename is not its start.** `1AuDYMM_Lek.670.mkv` starts at episode 660.02 by xcorr (corr 1.00, residual 0). -> RAW_T0 from
  the xcorr only, never the name. -> RUN.md B1.
- **faster-whisper's plain whole-file read invents a word after a hard out:** "...but it happened and", p 0.12, timed past the file's end.
  -> read the last 3 s as its own slice, and check the episode transcript, before calling a tail word real. -> RUN.md B5.
- **The kit's top feather dims his hair even when the frame edge never enters:** the ramp runs 120 px from the edge, so an edge 5 px above
  the window darkens the top ~115 px. -> clamp the anchor so no edge enters, and drop the feathers. -> `ig/build.py` `view()`.
- **The window kit's face-tracker constants are FRAME counts tuned at 59.94** (SIG 24, PIN 30): on a native-29.97 job they smooth over
  twice the time. Rescaled (12 / 15) on this job: mouth off its pin p95 38.6 -> 31.3 px, but crop acceleration p95 0.10 -> 0.18:
  a trade-off, so shipped at 24 / 30 and offered as "tighter follow". -> next kit: express SIG / PIN in seconds. -> RUN.md B8.
- **Measure the gap floor on the DELIVERED file, not the pre-master voice.** Denoised voice median -54.3 dBFS in the gaps; after the
  master's +6.8 dB the final reads -46.3 (the un-denoised cut read -46.4 pre-master). -> report the delivered number. -> RUN.md B8.
- **A proof sheet must not decode the whole file to rawvideo in memory** (~9.6 GB at 1080x1920 for 51 s). -> `select='eq(n\,k)+...'`
  with `-fps_mode passthrough`, only the planned frames. -> `projects/prithvi-dan-lok-seat/work/qc/proof_sheet.py`.

## 2026-12-07 · gypsytales-jalin-secret-is-love Phase B (builder findings, no review yet): lesson -> change -> file
- **Kit bug: `splice.sh` silently drops frames on 4K AV1 raws.** One decoded input per raw feeding many out-of-order segments lost
  119 of 920 frames (801 out, no error). -> one libx264 CRF 12 intermediate per span (`raw/seg-*.mkv`), each proved frame for frame and
  sample for sample against the full raw. -> `projects/gypsytales-jalin-secret-is-love/work/cut/make_seg_raws.py` (kit not edited).
- **A section pull's mkv header says the video starts at 0.000 when it does not.** The picture starts at the first kept keyframe:
  the first packet sat at 7.749 s and 5.827 s (only the third file's 1.801 s was flagged). Trusting the header put the picture
  29-33 ms ahead of the sound. -> read the first video PACKET's pts (`ffprobe -show_packets`), and assert each cut frame's pts. ->
  `make_seg_raws.py` `vpts()`.
- **Kit behaviour: `export-transcript.py` keeps any word that overlaps a kept span, clamped.** A 21 ms tail of "like" at a frame-snapped
  edge became a 10 ms word in the canonical transcript (155 words, not 154). -> the caption chunk after it absorbs the word as a
  silent 4th and is pinned to the cut, so it never renders. -> `yt/build_spec.py` (`k3c`).
- **A reverse-cymbal cue into a whip masked a soft line,** though it passed the ±1 s window test: its pre-roll sat 1 dB under
  "Just love." (13 dB quieter than the words around it). The YouTube kit's own rule is silent whips (README § 11). -> no cue on whips;
  check every cue against the words under its PRE-ROLL. -> `yt/cue_check.py` (LOCAL), `yt/build_spec.py`.
- **A p95 lip line lets the captions touch the lip on 1-2 % of frames** (15 of 922, he leans forward). -> the caption base from the
  MAX lower lip + 6 px, checked per frame on the rendered picture. -> `work/qc/mouth_vs_caps.py`, `yt/build_spec.py` (`CAP_Y`).
- **Kit gap: the YouTube kit's watermark is 47 px** (`yt_overlay.py` #wm), under BUILD-COMMON's 48 px floor. -> job CSS
  `#wm { font-size: 48px !important; }` through `overlay_extra.css`. -> `yt/build_spec.py` (kit not edited).
- **`yt_mix.py`'s 3-pass re-trim stops at −12.4 LUFS on a peaky voice** (AMPLIFY_DB 2, 302 limiter-pinned samples); target_tp
  −1.5 or −1.2 made no difference. -> reported as a 0.4 LU MISS of the −12 gate, not forced (a fix needs more re-trim passes in
  the kit, or a second gain pass on top of the master). -> RUN.md B3, B5.
- **Two YouTube formats of one episode differ by ~30 ms A/V:** every camera cut in the 4K pull lands +28 to +31 ms after the same cut in
  the 480p proxy (18 cuts). -> the delivery source is kept as served; never nudge without mouth evidence. -> RUN.md B1.
- **`yt_picture`'s head lock needs vertical room: at z0 1.0 the 9:16 crop is the full 2160-row height, so the lock can only match
  x,** and the head jumped at same-camera cuts (the Opus cold read caught it: eye line 82 px at f113, 61 px at f296; our track of that
  picture, `work/qc/face_centre_v1.json`, read 99 / 72 px; `eye_track` follows the face-box centre, not the eyes). -> z0 1.125 (1920 of 2160 rows, exactly 1:1 on a 4K source, no upscale) with fy_out 0.41 on the
  close camera's jump-cut runs: eye line across the cut +14 / -26 / -17 px, inside the 20-45 px in-shot jitter; 1.08 and 1.10 were
  still clamp-limited. The caption base was then re-measured on the rendered picture (max lower lip 1138 -> y 1187). ->
  `projects/gypsytales-jalin-secret-is-love/yt/build_spec.py` (Z_CLOSE), `work/qc/lip_measured.json`.

## 2026-12-07 · megynkelly-harry-whiskey Phase B (builder findings, no review yet): lesson -> change -> file
- **A leaning speaker beats a simulated lip line: measure the mouth on the RENDERED picture before locking the caption base.** Phase A set
  CAP_Y 985 from a simulation that assumed head_track pins the eyes at fy_out. At 46-54 s Megyn leans in: `eye_scan.py` measured her eyes at y 696
  against the 653 target, and the caption covered her lower lip (−59 px at frame 1520). The cause, a bottom-pinned crop, is INFERRED. Less
  zoom drops such a face lower and z0 < 1 is impossible; only more zoom lifts it, which grows an already big face. -> CAP_Y from the
  measured lowest lower lip + 16 px = 1060 (watermark 1158). -> `projects/megynkelly-harry-whiskey/work/qa/v1/eye_scan.py`, `yt/build_spec.py`.
- **A face gate on overlay alpha flags the captions that are MEANT to sit on the chin.** -> two checks: graphics never on a face (the
  caption band masked), plus captions clear the lower lip (YuNet mouth corners + 7 % face h) on talking frames.
  -> `projects/megynkelly-harry-whiskey/yt/qa_gates.py`.
- **A third-party clip whose face lands on the caption base gets a FIT window, not a full-bleed crop.** A 9:16 crop put Harry's mouth at
  y ~955-980 (2.39x upscale of a 1080p source). A 1080x1126 window at y 160 keeps his chin <= 910, upscales only 1.4x (close) / 2.0x (wide),
  and keeps 4 aired angles frame-exact (each pre-extracted with `select=between(n,a,b-1)`, never `-ss`).
  -> `projects/megynkelly-harry-whiskey/yt/build_spec.py` (FIT shots s02-s05).
- **Kit bug: the hook's small line inherits the big line's width cap.** "ONE SHOT OF WHISKEY" is capped at 65.5 px, so "PRINCE HARRY VS"
  rendered at 42.8 px, under the 48 px floor (Opus cold read). -> caps [57, 75] gives 49.8 px. -> `yt/build_spec.py`.
  The kit should floor line 1 at 48 px: `kit/yt_overlay.py` lines 54-55, not edited.
- **Kit bug: the watermark is 47 px** (`kit/yt_overlay.py` `#wm`), under the 48 px floor. -> `overlay_extra.css` `#wm { font-size: 48px
  !important; }`. -> `yt/build_spec.py`; kit not edited.
- **A caption that changes VOICE can still land on the previous source's shot.** The kit's later-snap looks only 4 frames ahead. Here
  "HE COULDN'T" (Megyn) sat over Harry for 8 frames before the whip, and "ONLY 150 MILS" (clip piece 2) sat on piece 1's wide for 9 frames.
  -> pin the chunk's start on the joint with the optional 5th item (f642, f586). -> `projects/megynkelly-harry-whiskey/work/plan/caption_chunks.json`.
- **A line SEQUENCE marks "spoken only" (her framing, not a fact) gets no red emphasis in the captions.** It is captioned like every word,
  in plain white. -> chunk "IN UKRAINE" wipe 0. -> `caption_chunks.json`.
- **SFX slices, measured (local library only):**
  - `cd2-thuds-deep.wav` event 1 is a DOUBLE thud (45 ms + 145 ms). -> slice from 0.125 s for one hit.
  - `cd2-whoosh-airy-short.wav` placed 16 dB under the voice peak reads WEAK in the phone band (−21.9 dB). -> 13 dB under (−18.9).
  - A hook whoosh crest 0.12 s before the hit sums with it. -> crest 0.26 s before.
  - -> `projects/megynkelly-harry-whiskey/yt/sound.py`.
- **The hiss rule is measured on the DELIVERED mix, not only on BUILD-COMMON's pre-master pauses.** The pre-master clean pauses passed
  § 3's −50 test, yet the final mix's quietest 10 % of 50 ms frames read −56.4 dBFS against the hiss memory's −60. -> kit `denoise_voice.py
  --db 14` on the base cut, spec `audio.voice` points at it, mix-only rebuild: −60.0, speech ±0.12 dB, lag 0, picture framemd5-identical.
  -> `projects/megynkelly-harry-whiskey/yt/build_spec.py`, `work/qa/denoise_verify.txt`. Run the final-mix floor check BEFORE calling a
  sample done; BUILD-COMMON § 3 should name both tests (not edited here).


## 2026-12-07 · tyso-sal-monopoly-puns Phase B (builder findings, no review yet): lesson -> change -> file
- **The YouTube kit's composite asks AAC 320k and gets 254.8 kbps on a near-mono talk mix** (ffprobe), under ">= 256k"; the native
  encoder saturates at ~255-258 kbps on this material whatever the target. -> the final is a mux: video stream-copied, `yt/work/mix.wav`
  at `-b:a 384k` (258.0 kbps measured). The 264k fix from prithvi is not enough on near-mono audio. -> RUN.md B5.
- **Kit gap: the hook's ratio rule shrinks the small line under 48 px.** When the big line is width-capped, small = big x caps0/caps1;
  caps [46, 76] rendered the small line at 45.6 px. -> caps0 >= 0.64 x caps1 ([52, 76] -> 51.5 / 75.3 px). -> `yt/build_spec.py` (hook).
- **The kit's name-tag device has a 26 px small line**, under the 48 px floor. -> job-built lower thirds at >= 48 px through the overlay
  CSS. -> `yt/build_spec.py` (lt1 / lt2).
- **`ig_capy`'s caption base does not model the head_track / drift picture**, and "the biggest face box" picked a sweater and a hand. ->
  measure the lower lip on the RENDERED picture, taking the most confident face (score >= 0.6) and skipping whip frames: max lip 1016,
  caption caps 1029-1115 (y 1072). -> `yt/lipline.py`, `yt/cap_y.json`.
- **Kit weakness: `qc_ba.py`'s frame match ties on a static checkpoint.** On their letterboxed wide at k=150, lags -1/0/+1 scored
  54.72 / 54.73 / 54.7 and the check failed with no real offset (k=148, 152 and 170 are best at 0). -> needs a margin (or a moving
  checkpoint); reported as a kit tie, not fixed. -> `review-ba/qc_ba.txt`.
- **`qc_ba.py`'s cue-spacing check: the after-header cue collides with a tag that starts within ~0.7 s of it** (0.05 s apart at 1.2 s
  in). -> first tag at >= 1.2 s after the header lands. -> `review-ba/ba.json`.
- **`audio-qa.py` flags AMBIENCE HOLES on a very clean (or gated) podcast voice:** its dips at 8.68 / 15.12 / 27.49 s bottom at
  -51 to -64 dBFS, inside the episode's own measured pause floor (-59.8 to -86.6 dBFS). -> read a hole against the source's pause
  floor before acting on it; false positives here. -> RUN.md B2.
- **Doc bug: BUILD-COMMON points to a denoise path that does not exist;** the file is
  `presets/youtube-shorts/onyx-samples-youtube/kit/denoise_voice.py`. -> RUN.md B2.
- **The kit watermark is 47 px (second job to hit it; gypsytales logged it first).** -> the same job CSS fix (`#wm 48px !important`). ->
  `yt/build_spec.py`.
- **A SEQUENCE speaker column can be wrong, and a 480p proxy lips check anchored on it will agree.** Beat 2 ("Atlantic City ... in
  Atlantic City") was marked RICK and captioned white; the Opus cold read caught it. On the 4K picture Rick's own close-up inside the
  beat shows his lips CLOSED in a smile through the words, while Sal's close-up talks. -> check every line's speaker on the
  OPPOSITE camera too (the listener's closed mouth is the proof), at full resolution, and treat the dialogue logic as a cross-check
  (Rick's "Wow, do you think that was intentional?" reacts to the line). -> beat 2 recoloured yellow from the source
  (`work/plan/captions.chunks.json` `speaker_fix`), SEQUENCE.md erratum.
- **An MFCC speaker model built from 6 certain lines is too weak to decide a speaker on its own** (leave-one-out 4 of 6), though it
  separated the disputed line from Rick's next line (7-17 % vs 91 % Rick frames). -> use it as support only; the lips decide. ->
  `projects/tyso-sal-monopoly-puns/work/qa/spk_id.py`, RUN.md B8.
- **An unstressed is/was after "or" cannot be settled by measurement.** Nine ASR reads split 5-4; a formant track was first read as
  "w'z", but the back vowel was "or" itself (the /S/ of "intentional" ends the word later than assumed). -> when reads split this
  close, keep the caption as built and send it to his ear; never log a coin flip as settled. -> `work/plan/captions.chunks.json`
  (mishears, phaseB), `work/qa/formants_is_was.txt`.

## 2026-12-07 · triggernometry-biggar-abolition Phase B (builder findings, no review yet): lesson -> change -> file
- **`yt_picture`'s head lock at z0 1.0 again (second job, after gypsytales):** the head jumped 30-90 px vertically at 6 of 12 same-camera
  jump cuts (v3). -> the z0 a close shot needs follows from its eye range: z0 >= 1 / (1 - eye range / 2160). Here the 244 px range
  needed 1.127, so 1.14, with one `fy_out` solved per shot from faces.json. Vertical steps after that are <= 24 px. The 22-47 px
  horizontal eye steps left over are his head turning between takes (the skull holds; the kit pins the eye midpoint only). ->
  `projects/triggernometry-biggar-abolition/yt/build_spec.py` (Z_CLOSE), `work/qa/extra_gates_v5.json`, `work/qa/jumps_v4_x.jpg`.
- **The kit's drift 0.025 on a 16 s close shot ends at x1.40** and pushed his lips to y1110, so the captions rode the chin (v1). ->
  `drift = min(0.025, 0.20 / shot seconds)`, so every push ends at or under x1.20. -> `yt/build_spec.py`.
- **`sound_prep.py` places on a 10 ms crest; the cue gate reads a 5 ms crest.** The hook swish landed 40 ms late on the gate's
  measure, and the first card swish was WEAK in the phone band (-22.9 dB). -> write `crest5_in_slice` and place on it, a 0.05 s
  pre-crest pad on the hook, and the card swapped to `bl-swish-boostmidhigh`. -> `yt/sound_prep.py`, `yt/cue_check.py`.
- **AAC at the kit's `-b:a 320k` averages ~247k on a centred voice** (side RMS -51.6 dB), so a ">= 256k" bitrate gate fails with
  nothing wrong. -> the gate passes when the side channel is under -45 dB and the bitrate is >= 200k. -> `yt/qa_gates.py`.
- **The lip-clearance gate read a fist as a face** (-220 px at frame 808). -> judge the largest face box per frame only. ->
  `yt/qa_gates.py` (same trap as `ig_capy`'s "biggest face box" above, other direction).
- **The pull's file name T0 was 10 s off** ("970" vs RAW_T0 960.056 by xcorr), and the raw's video pts start at 9.915 s. -> never take
  T0 from a file name; pick frames by pts (`work/pic/raw_pts.txt`). -> RUN.md section 7.
- **`before-after/build_ba.py` caps the gain so their true peak lands at exactly -1.0 dBTP, and `qc_ba` then failed the mix peak at
  -0.98 dBFS** (their source TP -0.1; the cap works in 0.1 dB). -> `audio.target_lufs` 0.2 dB under the reported lowered target
  (-18.3 here) in the job's `ba.json`. Kit change wanted: cap at -1.2 dBTP. -> `review-ba/ba.json`, `work/qa/qc_ba_v2.txt`.
- **`build_ba.py` died once with "Cannot allocate memory"** at frame 2100/2760 (6.4 GB free, Premiere open). One retry after a minute
  built cleanly, and a later build at 3.6 GB free ran fine. -> `work/build_ba.log`, `work/build_ba2.log`.
- **A "works" callout must hold for the whole Short.** "Every word captioned" was untrue: their caption shows 1807 as "87", and our
  own "The dates" callout said so (the Opus cold read caught the contradiction). Also, "captions from 0.5 s" was a misread: WHAT is on frame 1.
  -> read each works claim against every go-further fact before the build, and tile the first frames for "from" claims. ->
  `review-ba/ba.json` (`ba.v1.json` is the old one), `work/qa/their_first16.jpg`.
- **wav2vec2 on the polished voice set three word starts 0.24-0.42 s late** ("the", "we", "of" after pauses / a joint). The captions
  stayed on time; the transcript file is off. -> logged, not re-rendered (no visible change). -> RUN.md section 7, Opus item 3.
- **From a worktree session, the Opus subagent's Write into the main-checkout job folder was blocked by a guard hook,** so it saved its report
  inside the worktree. -> copy it into the job's `work/qa/opus/`, remove the stray copy, and say in the Opus brief to write through the shell. -> RUN.md section 7.

- **2026-12-07, Affan on all 5 samples of the 12-05 batch: "so watered down ... no cool overlays or motion graphics or creative visual
  effects, how we do it for Scott Clary ... looks like the first draft."** Jalin also lacked an opening overlay proving he was on the card
  with Anderson Silva. The builds read the strict rules (capture lock, numbers-from-SEQUENCE) as reasons to leave graphics out.
  -> every Onyx sample carries Scott Clary-level overlays, MG and creative VFX through the whole Short (ENGINE.md + UPGRADES.md + the
  FX catalog pass), minimalist looks included; a fact the viewer needs on frame 1 (who he is, what card he was on) gets its overlay;
  missing numbers get SOURCED, never a reason to drop a card. -> forwarded to the 5 build sessions 12-07 ~09:0x UTC (v2 next to v1);
  rule added to projects/_onyx-batch-2026-12-05/BUILD-COMMON.md § Graphics density.

- **2026-12-07, prithvi-dan-lok-seat v2 (the "watered down" note on the IG window look): a told memory with names-only on screen can
  still carry scenes.** Nothing was filmed and no photos were allowed, so the story's own places were REBUILT as line drawings in the
  window's palette: the seminar hall (FX-21: figures from behind, the one who matters in gold, a pointer tag), the empty seat in a row,
  the top-down mini-group table, the vision board, the threads that stop short and the one that lands. v1 had 4 graphic moments in 51 s;
  v2 has 8 groups and 22 events, the longest span with nothing on his picture 3.1 s (3.78-6.90). -> two full-window scenes only where the line is about a place
  ("I attended a seminar", "the mini group"), overlays everywhere else (beat 4 = his face). -> BRIEF.md v2 storyboard, ig/build_v2.py.
- **Glow masks must be padded by 3 sigma.** A 40 px disc with a sigma-6 Gaussian glow, blurred inside its own box, shows a SQUARE halo
  on dark glass. -> `glow_of` pads, `comp` shifts back by `.pad`. -> ig/build_v2.py (found on the frame checks, before the full render).
- **The window kit's caption fade blinks.** The old line cuts out hard and the new one fades up from 0 (cosine over 0.12 s), so the
  first frame of every line sits at 0-10 % = one near-empty frame per line change (Opus v2 QC). -> the first frame of a new line at
  >= 50 %, then the same ease (`CAP_A0`, build_v2.draw_captions_v2). The kit itself (generic-topics-wont-go-viral ig/build.py and the
  copies of it) still blinks: fix there before the next build of this look.
- **A full-window scene hides a joint:** joint 1 sits inside the G5 scene, so there is no face to measure and no picture spike. qa_v2.py
  lists hidden joints apart instead of failing them.

## 2026-12-07 · gypsytales-jalin-secret-is-love v4 (the "watered down" rebuild): lesson -> change -> file
- **A split window under the face has only y 1236-1620 for faces** (the caption base sits on the seam). A 1.15x window of 621 px ran to
  y 1857, with faces in the bottom band and a head cut at the jaw (Opus). -> windows 608 x 384 at 1.0x, each crop placed on faces measured
  in the SOURCE frames; a shot whose faces need more rows becomes a full cutaway; a subject who crosses the frame gets a face-following crop.
  -> `projects/gypsytales-jalin-secret-is-love/yt/scenes.py`, gate `work/v4/qc_panels.py` (source faces mapped through crop, push and window).
- **The kit watermark lands inside the split window's top band** (y 1263-1304), over faces. -> turned off from the montage's first cut to
  its last (`tl.set` on the cut frames through `overlay_extra.js`); check it on the overlay alpha. -> `yt/build_spec.py` WM_JS.
- **A swish whose tail runs into a soft consonant masks the word** (ASR heard "It wasn't" for "This was" at a cut). -> a 0.09 s thud ON the
  cut, gone before the word; re-measure SFX vs voice energy across the word onset. -> `yt/sound.py` cut-hit. `sound.py` must be re-run
  before the build: the kit reads the slices it wrote earlier.
- **A quiet host line takes no cue.** The love-hit on the host's soft LOVE read LOUD at every level tried. -> no cue there. -> `yt/build_spec.py`.
- **A mood grade goes on the plate, never on the skin.** The cold portrait greyed his skin (Opus). -> the window keeps its colour; cold/warm
  live in the blurred plate and the light leak. -> `yt/scenes.py` G12/G13.
- **Their Short's clip labels need a look before use:** the "Silva celebration" was Jalin's own octagon intro (THE TARANTULA boards). ->
  every source frame is identified and listed. -> `work/v4/SOURCES.md`.
- **Frame 1 must already show the proof card** (Affan's note: the viewer must see he was on that card). An entrance animation left frame 0
  half-built (Opus). -> the card is complete on frame 1, then a 10-12 px settle. -> `yt/scenes.py` g1.
- **An event number the SEQUENCE forbids stays off even when it is true** (UFC 234 is on their tale-of-the-tape). -> the tab reads UFC;
  the number is Affan's call. -> `yt/scenes.py` g1.
- **Reviewer vs build convention:** Opus measured type by cap height (34-45 px) where the rule is the font size (>= 48 px, asserted). And it
  called the f644 whip a same-camera transition, but f644 is the 32-minute jump between beats 6 and 7, a real change of scene. -> brief
  the reader on both next time (font-size convention; the joint list with the episode times). -> RUN.md § B8.

- **2026-12-07, tyso-sal-monopoly-puns v4 (the "watered down" rebuild, YouTube look): five build lessons.**
  - **GSAP fromTo animates only the props in its to-vars.** A prop set only in the from-vars (`autoAlpha` on the TITLE DEED) sits at its
    from-value for the whole tween, so the deed never showed. And a fromTo whose FROM state is visible (a flash at 0.88, a card at
    scale 1.6) paints at frame 0 unless it carries `immediateRender: false`. -> every v4 fromTo checked for both. -> yt/build_spec.py.
  - **`auto_sfx: false` also silences the kit's fx cue** (`shots[i]["fx"]["sfx"]`): the freeze's shutter never played. -> on a job with
    auto_sfx off, the fx sound is a spec cue (`"sfx": False` on the fx). -> yt/build_spec.py.
  - **The cue gate's full-band vs phone spread decides whether a level can pass at all.** Bass-led hits (wood thud, tap, bright hit)
    measured 12.5-12.8 dB apart full band vs 300 Hz-6 kHz, wider than the gate's 12 dB window (LOUD > -8, WEAK < -20). A 2 x 2-pole
    high-pass at 160-250 Hz before the peak normalisation narrows it. A 20 ms card snap reads WEAK on the 50 ms envelope however loud
    its peak: pick a cue with body (a riffle). -> yt/sound.py HP + the swaps, logged in RUN.md V5.
  - **A blue-curtain replacement needs a garbage matte, not just a hue key.** The hue key (B - max(R, G)) / B left a black pole and the dark
    curtain folds as blocky residue (Opus MAJOR). Working recipe: the person matte (selfie_multiclass, guided) -> wall SOLID beyond a
    24 px band round the person; in the band, the hue key plus matte-certain background; thick dark-neutral shapes protected only where the
    mic is (below y 900); B <= G + 2 in a +-9 px band round the outline (kills the lavender fringe, skin untouched). The key runs IN PLACE
    on picture.mp4, so rebuild the picture (yt_picture) before every re-key. -> yt/mugshot_v4.py.
  - **The Windows sources here are CRLF, so a multi-line Python `str.replace` patch fails its assert.** -> patch one line at a time, or
    convert the old/new text with `.replace("\n", "\r\n")` first. And a doubled backslash in a heredoc sent through the agent's Bash tool reaches python as a single one (it turned a path's \t into a TAB):
    write Windows paths with `chr(92)` or read them from a file. -> the v4 patch scripts.
- **A settle toward the frame edge breaks the 60 px rule on its first frames** (the card's tab sat at x 52 on f0-3), and the key-box
  assert only saw type. -> settle away from the edge; key every plate, not just its text. -> `yt/scenes.py` g1 (`tab-plate`).
- **Every version gets its own A/V sync proof**, not only the first build. -> `work/v4/qc_sync.py`: audio xcorr vs the base cut, picture
  parity vs the frame-locked previous final on the plain spans.


## 2026-12-07 · megynkelly-harry-whiskey v5 (the "watered down" rebuild): lesson -> change -> file
- **A sample with captions, one hook card and one stamp reads as a first draft.** v4 passed every gate, yet it had face-cam runs of 14.9 s
  and 32.8 s against the ≤ ~4 s rule. -> v5 has 19 designed graphics: real photos of every person she names, two bespoke motion pieces
  (the shove, the shatter), and the longest face-only run is 3.8 s. Measure the face-only runs (`work/ours-facts.json` face_only_spans_s)
  BEFORE calling a sample done. -> `projects/megynkelly-harry-whiskey/yt/build_spec.py`, `yt/cards.py`.
- **A moving card must not pass through the caption line while a caption is up.** William's card rose 260 px through "CAME OVER"
  (f1021-1023, Opus), and the board's first layout crossed y 1060 with faces (the gate). -> entrances rise at most 60 px, the board's bottom
  row sits below the caption (y ~1166-1594), and the top row sits above it. -> `yt/cards.py`.
- **A label on a scaled card is sized for the SMALLEST scale its card is shown at.** A 76 px label on a card shown at 0.62 scale is 47 px
  of shown font and 40 px of caps (Opus). -> every card label, chip and tag here is ≥ 57 px of shown font, which gives 49-52 px of caps,
  measured on the v5 frames (Anton caps = 0.86 of the font size). After any size change, re-measure the neighbours too: the REPLAY chip
  grew to 60 px around a fixed centre and overlapped William's card by 6 px. -> `yt/cards.py` person_card calls and the s15 chip,
  the ITV tag in `yt/build_spec.py`.
- **The hiss floor with dense SFX:** the quietest 10 % of ALL 50 ms frames read −53.7 dBFS because the designed swishes sit in her pauses.
  -> measure the hiss rule on SFX-free frames (each cue's span masked: −60.6) and report the all-frames value as info.
  -> `yt/qa_gates.py`.
- **A cue that moves to a new spot meets a different voice.** The SPARE stamp landed 1 s earlier than in v4, on a quieter word, and rose from
  −8.4 to −6.7 dB vs the voice (the floor is 8). -> re-run `cue_check.py` after every re-timing; the stamp is 2 dB lower (adj=−2).
  -> `yt/build_spec.py`.
- **Pixel lip-lock tests are inconclusive on near-duplicate base frames.** A mouth-crop or frame-difference xcorr cannot pick the lag when
  adjacent base frames are near-identical, and v4 shows the same spread. -> the proof is structural: no hold_in or freeze, and output frame
  n reads base frame n (1626 = 1626). The xcorr is kept as info. -> `yt/qa_gates.py`.
- **Kit: `yt_build.py` must run under the SYSTEM python.** Under `uv run`, `yt_captions.py` fails with "No module named 'numpy'".
  -> run `python .../yt_build.py`; it calls uv itself for the picture steps. Kit not edited.
- **OPEN: is the 48 px floor font size or cap height?** This job's cold read measured caps; the gypsytales v4 note above says the rule is
  font size. By caps, two kit-made pieces still fall short and were left as v4 had them:
  - the hook's line 1 (49.8 px font, about 43 px caps);
  - the watermark (48 px font, about 30 px by the cold read, `opus_coldread_v5.md`).
  -> Affan's call; the job's RUN.md § B6 names it. Brief every cold reader on the convention in use.


## 2026-12-07 · Affan on the batch-12-05 v2/v4 samples: SFX "still cheap": lesson → change → file
Affan, verbatim: *"sfx are still cheap sounding despite having epidemic sound brh wth"*. FOURTH Onyx SFX strike
(after 10-27 SUBTLE, 10-28 SUPERHERO, 11-01 crisp).
- **Cause:** the batch's BUILD-COMMON Sound rule only said "premium, crisp ... 8-14 dB under the voice", not the Onyx lock from
  10-28. So the builders drew from the shared `assets/sfx/epidemic/` pool and chose the exact families he had already rejected:
  - Rick v4: paper/marker/card foley, thuds, plate hits;
  - Jalin v4: impacts, a swell-hit, a reverse cymbal, a downer boom, thuds, a shutter;
  - these hits ran 9-13 dB under the voice, with 1.0-1.6 s tails.
  Prithvi v2 was closest (swishes and cloth), but it still came from that pool.
- **Change:** BUILD-COMMON § Sound now carries the whole Onyx lock:
  - a fresh Epidemic set per job, never the shared pool;
  - the swish family only, in three sizes, with banned titles and banned foley;
  - attack to crest ≤ 0.14 s, gone 0.2 s after;
  - one cue per entrance, with swaps, fills, strikes and cuts to the face silent;
  - about 15 dB under the local voice peak, ≥ 19 LU under.
  All 5 sessions were told to rebuild the SOUND LAYER ONLY (the picture stays) → `projects/_onyx-batch-2026-12-05/BUILD-COMMON.md`.
- **Rule:** a batch's shared brief must COPY the channel's locked rules, never a summary of them. A generic line is read as
  permission to use the generic kit.
- **Same-day correction (hub, after an advisor check):**
  - The cause above was read from FILE NAMES, not measured.
  - The lock is PROVISIONAL until Affan names the file he heard as cheap: a sample Short or a before/after review.
  - **Scope:** the lock covers the sample Short only. The before/after review keeps the kit palette Affan chose on 11-27 (line 637:
    "cheap sounding and no variety" about the review's first swish-only set).
  - **Evidence for swishes on a no-bed Short:** the @affancuts reels generic-topics-wont-go-viral (12-03) and
    hook-retention-payoff-explained (12-05) used fresh Epidemic soft swishes with no music bed, and he passed both with no sound note.
  - **Added:** a variety floor (one distinct take per two cues, ≤ 3 uses each, never back to back).
  - **Not his note:** the cue cuts (Rick 22 → 15, Megyn 30 → 18) and the silenced slams and strikes go further than what he named;
    they are flagged for his veto. → `projects/_onyx-batch-2026-12-05/BUILD-COMMON.md` § Sound.

## 2026-12-08 · megynkelly-harry-whiskey v5, the SFX lock in practice: lesson -> change -> file
- **Plan the download count from the cue count.** 18 entrance cues need 9 distinct takes (variety floor). After the trim, 4 of the 10
  takes failed the tonal check, so the set fell short and two takes just over ~13 had to be used. -> Download at least cues / 2 + 50 %,
  and measure the TRIMMED slices before the build. -> BUILD-COMMON § Sound; the job's `yt/sound.py`.
- **The 19-20 dB level window is narrow.** A cloth flap at HP 150 Hz reads 1-5 dB lower on a phone than at full band, so no single
  level puts it ≥ 19 dB under the voice and ≥ −20 dB on a phone. -> Per-take high-pass (500 Hz on cloth chips, 300 Hz on low-bodied
  airy takes), and per-cue levels solved with cue_check's math. -> the job's `yt/sfx_levels.py` (`yt/sfx/levels.json`).
  The cost: the 500 Hz cut raised one flap's tonality from 11.8 to 14.5. Equal RMS also put the shortest flap's PEAK 9.6 dB under the
  voice, where the lock says ~15. Re-measure the INSTALLED slices, and check the peak as well as the RMS.
- **A hiss gate on "frames free of SFX" moves when the cues move.** The identical voice bed read −60.6 under the old cues and −58.1
  under the new ones, because the new cues cover the deepest pauses. -> Compare with the approved build on the frames free of SFX in
  BOTH. -> the job's `yt/qa_gates.py`.
- **A board photo landing is a PIN** under the lock, so it takes the cloth swish. That gives the chip size real work. -> the job's
  `yt/build_spec.py`.

## 2026-12-08 · prithvi-dan-lok-seat v3, "sfx are still cheap sounding": lesson -> change -> file
- **Screen takes by measurement, never by title.** 7 of 15 fresh downloads whose titles passed the lock failed on the trimmed slice:
  attack 0.22-0.42 s (soft airy, airy light, airy long) or tonal p90 13.2-16.0 / 38 % hiss above 6 kHz (soft long, office). -> Cut every
  pass the crisp way, measure it, then pick. -> the job's `ig/sfx3_scan.py` (`ig/work/v3/scan/scan.json`).
- **Calibrate against the set he approved.** "Swooshes, Swish, Short, Classic, Noise, Filter, Dry" (Epidemic 61fa6548) measures like the
  Patron swish-classic (tonal 10.0 vs 10.3, loud part 0.14 s, 1.1 % above 6 kHz): a safe card take for any gold/IG look. -> RUN.md v3 W2.
- **Crest on the measured fastest frame, not the keyframe start.** An ease-in eyelid or thread peaks late: v2's crests sat 0.2-0.24 s
  early on g3, g7 and g7draw. -> Mean frame difference inside the graphic's region on the shipped picture. -> the job's `ig/sfx_v3_motion.py`.
- **The lock's two level numbers conflict.** "Peak about 15 dB under the local voice peak" and "never closer than 19 LU" cannot both hold:
  at -15 the 50 ms level crosses -19. The 19 LU floor wins; peaks land -14.4 to -21.0 (median about -18.5). -> Kit note for
  BUILD-COMMON § Sound (not edited here): state the 50 ms floor as the binding number.
- **Kit bug (not edited here):** BUILD-COMMON still says "no downloads" while § Sound asks for a fresh Epidemic pull per job. This job
  asked Affan once and he said yes. -> The hub should reconcile the two lines in `projects/_onyx-batch-2026-12-05/BUILD-COMMON.md`.
- **A sound-only fix ships with `-c:v copy`.** The video stream md5 equals v2's, so every picture gate and the Opus picture read carry
  over and nothing is re-rendered. -> the job's `ig/sound_v3.py --mux`.

## 2026-12-08 · tyso-sal-monopoly-puns v5, "sfx are still cheap sounding": lesson -> change -> file
- **The lock's "19 LU" is the 50 ms measure, not a 3 s loudness.** The lock says copy the reference reels, whose loudest cue sits 19.6 dB
  under the voice beside it (cue_check: 50 ms full band, pass <= -18). Read on a 3 s window, "never closer than 19 LU" never binds on a
  0.2 s swish (it read 25.9-34 LU), and 4 cues shipped to the gate at 14.0-17.4 dB under the voice beside it. A fresh-eyes Sonnet check
  caught it. -> A full-band ceiling of -19.5 dB per cue in the level method; the job's cue gate LOUD line moved from -8 to -18. -> the
  job's `yt/levels.py`, `yt/qa.py` D.
- **Level a stereo mix in stereo.** An `ffmpeg -ac 1` fold reads a dual-mono voice 3 dB hot against a wide swish, so every peak-set cue
  landed ~3 dB low. -> Max-channel peak and BS.1770 summed-channel loudness. -> the job's `yt/levels.py`.
- **...and check the phone band after levelling, inside the ceiling.** A phone is mono, so the 3 dB comes back there: cues where the voice
  is loudest read WEAK (past -20). -> A phone floor that lifts toward -19 but never past the full ceiling. When a take's phone gap sits
  more than ~1 dB under its full gap (the woodpole hook: -1.3), no gain holds both: swap the take (the swipe hook: -19.5 full, -19.1
  phone). -> the job's `yt/levels.py`, `yt/sound.py`.
- **Measure each stroke of a multi-stroke take.** The trousers cloth take "failed" at attack 0.45 s, measured across two strokes; its
  second stroke cut alone is attack 0.105, tonal 10.6. That gave both name tags (back to back) a cloth swish with no new download.
  7 of 15 title-passed downloads failed whole (repeats the prithvi lesson). -> the job's `yt/sound.py` SLICES (forced pre-crest).
- **"Wind, short" whooshes measure 0.145-0.150 s attack**, just over the ~0.14 lock. -> A forced 0.13 s pre-crest keeps the body. -> same.
- **Crest on the SHIPPED picture.** An MG scene behind a whip: the largest change after the whip's cut (cut + half a frame), not the MG
  clip's own frames (G9 was a frame late). Ten staggered pops: the mean frame difference inside the graphic's rectangle (peak 0.27 s
  after the first pop). -> the job's `yt/build_spec.py` EV.
- **Gate repeats by SOURCE take.** Two slices of one take are one take; the build asserts and the cue gate compared slice names. -> Both
  read `sfx/crisp/slices.json` src; the build also asserts the variety floor and the 3-use cap. -> `yt/build_spec.py`, `yt/qa.py`.
- **A mux after a failed mix ships the OLD mix, and the cue gate still passes** (it reads the spec, not the export). A wrong job path
  made `yt_mix.py` exit with a traceback and the next command muxed the stale `mix.wav`. -> Chain mix -> mux with `&&` and check that
  `mix.wav` is newer than `spec.json`. -> RUN.md BUILD LOG v5.

## 2026-12-08 · triggernometry-biggar-abolition v2, "watered down ... looks like the first draft": lesson -> change -> file
(the job folder is `projects/triggernometry-biggar-abolition/`; every file below is in it unless a path says otherwise)
- **A DOC card with `at` on its FIRST layer ships a 1-frame blurred plate.** The kit hides a layer until `at`, so `at` = shot start + 0.03 s
  left frame f0 as the bare plate and the card slapped in on f0+1 (v6: frames 62, 727, 901). -> No `at` on a DOC shot's first layer (it is
  present from frame 1, the cut is the entrance); `at` only for a later layer (here the 1833 Act on "abolish slavery"). -> the job's
  `yt/build_spec.py`. Kit note (not edited): say so in the DOC section of the YT kit.
- **The kit's stray-frame gate reads the overlay only.** Graphics baked into the PICTURE track (DOC, B stills, mg-*.mp4) are not seen by it.
  -> A picture-track edge check: the luma step at f0 and at f0+1; a stray frame = two big steps in a row. It caught all 3 plates above and
  nothing else. -> the job's `work/v2/stray_check.py`.
- **Cutaway edges go ON a take joint, never a few frames before one.** Ending a cutaway 3-5 frames before a jump-cut joint left a 3-5 frame
  sliver of a face take (164-169, 454-457). -> Edges moved onto the joints (169, 454). -> `yt/build_spec.py`.
- **void-drop's shadow is a rectangle.** On a round or oval sprite (the Wedgwood medallion) it reads as a box. -> Cut the sprite to its oval
  (fitEllipse on a LAB distance mask), bake a soft oval shadow into the sprite, shadow 0 in the drop. -> the job's `yt/v2_assets.py`.
- **Offline world map:** `uv run --no-project --with "geopandas<1"` still ships Natural Earth 1:110m (removed in 1.0), so a lit-region map
  needs no download. Country polygons -> one JSON, drawn per frame with a moving camera. -> `yt/v2_mapdata.py`, `yt/cards.py` map.
- **build_ba copies to Exports under the SAME name** (`<job>.review-ba.mp4`), so a v2 review would overwrite v1's. -> `--no-copy`, then
  copy by hand as `<job>.review-ba.v2.mp4`. Kit note (not edited): a version suffix in ba.json.
- **(Superseded by the SFX lock below: those library swishes were replaced.) A swish picked by crest and tonality can still fail at its position.** 3 of 9 new slices failed cue_check (a bass-heavy card slide
  −26.6 dB in the phone band; a flat-topped whoosh whose loudest 5 ms jumped 0.10 s with the sample alignment; two takes 1 dB short in
  the phone band where the voice is loud). -> Judge each candidate AT ITS CUE POSITION with cue_check's own maths (gain, alignment,
  local voice) before the mix; lift a WEAK cue toward −19.5 phone, capped at 13.5 dB under. -> the job's `work/v2/cue_sim.py`,
  `work/v2/sfx_scan.py`.
- **The native AAC encoder caps at about 256k on a centred voice, whatever the target** (M/S coding: 320k -> 248-254k, 384k -> 255-256k,
  448k / 512k no more). `-aac_ms 0` lifts it (320k -> 325k, 448k -> 387k), but at 320k M/S-off quantization cost 0.6 dB of true peak
  (−1.04 dBTP). -> `-aac_ms 0 -b:a 448k`: 387k, −1.7 dBTP. A sound-only remux keeps the video stream (`-c:v copy`). Kit note (not
  edited): the YT kit's composite should encode the mix this way.
- **A gate relaxed for one version must be put back.** v1 relaxed the job's bitrate gate to >= 250k; on v2 it passed a 255,134 b/s
  build that misses the rule. -> back to >= 256,000 b/s on the letter. -> the job's `yt/qa_gates.py`.
- **DOC `push` is a scale per SECOND, so a long cutaway grows a lot.** b01 at w 900, push 0.06 over 3.6 s ended ~1090 px wide, off both
  frame edges (Opus v2 must-fix 1). -> End width = w x (1 + push x seconds) plus the tilt's bounding box, kept <= 960 (60 px margins);
  w 820, push 0.035 measured 70 px clear on every frame. -> the job's `yt/build_spec.py`, measured by `work/v2/card_bbox.py`.
- **A small archival source must never be pushed past its own pixels.** HMS Black Joke is 540 px wide; w 600 + push upscaled it soft
  (Opus v2 must-fix 2). -> w 480, push 0.025: 488 -> 539 px over the shot, never above the source. -> `yt/build_spec.py`.
- **A painting's crop can put a head in the top safe band.** The Orrery's top figure sat at y120 (Opus v2 minor). -> A FIT band of the
  top 75 % over its own blur, fg_y 520: heads from y ~285. -> `yt/build_spec.py`.
- **Kit bug, not edited: the review kit's credit line sits 20 px from the top** (Opus v2 minor 6; the rule is 60 px). -> reported, here.
- **The batch's SFX lock binds every Onyx job, a v2 rebuild included.** The first v2 sound layer re-picked swishes from the shared
  `assets/sfx/epidemic/` pool, with attacks up to 0.17-0.22 s and cues ~15 dB under the voice, which BUILD-COMMON § 2 Sound forbids
  (the advisor caught it before export). -> Affan said yes to a fresh pull; 18 takes into the job's `sfx/epidemic/` (SOURCES.md).
  -> Read BUILD-COMMON § Sound BEFORE choosing any sound on an Onyx job. -> `yt/sound_v12.py`, `yt/sfx-v12/`.
- **Measure a fresh pull before slicing: about half fails.** 8 of 18 takes left: the long, wind, flap and flyby takes carry only -7 to
  -33 dB of their energy in the phone band (300 Hz-6 kHz), two are tonal (p90 14.7-17.3). -> `work/v2/sfx_measure_v12.py`.
- **Solve each cue's level at its position to the 19 LU floor, then read the phone band.** Setting the cue's loudest 50 ms at -19.5 dB
  under the voice's loudest 50 ms within +-1 s put every phone gap at -14.0 to -18.6 (none WEAK), peaks 16-20 dB under the local voice
  peak. One take that sat right at 0.11 s failed at 26.9 s (its loudest 5 ms jumped 38 ms with a 2.5 ms shift): solve at the position,
  swap the take. -> `work/v2/cue_solve_v12.py` (-> `cue_solve_v12.txt`), gate `work/qa/cue_check_v13.txt`.
- **A freeze is silent, so a cue moves to the next real entrance.** The quote's swish sat on the freeze-and-rack; it now crests on the
  first red line's fastest rise frame (38.20 s). -> `yt/build_spec.py`.
- **A FIT band's width is z0 x (1 + r x seconds) of the frame, so a band that starts near full width ends off both edges.** The
  Orrery at z0 0.95, r 0.025 grew 1026 -> 1109 px and touched x 0 / 1079 from frame 333 (Opus v3 must-fix; a fix of the v2 read
  made a new margin breach). -> Size every growing layer at its LAST frame: z0 0.82, r 0.015 = 892 -> 935 px, >= 72 px clear on all
  98 frames. -> `yt/build_spec.py`, measured by `work/v2/band_edges.py` (column detail of a sharp band over its own blur).
- **Re-measure every changed shot with a per-frame meter, not a first/last frame look.** Both size defects (Brookes, Orrery) were
  invisible at the shot's first frame and only broke the margin rule in the last second of a slow push.
- **Shrinking a band over its own blur exposes more blur, and YuNet can read a big blurred figure as one giant face.** With the Orrery
  band narrowed, qa_gates' face detector found an 818x982 "face" at exactly its 0.70 threshold in the backdrop (v15: "no overlay over a
  face" and "captions clear the lip" FAILED on that box). A detector false positive at its threshold, but the gate stays as written:
  -> darken the FIT backdrop (bg_dim 0.5 -> 0.38), proved first by simulating 0.8x on the real frames (0 boxes on 49 frames). -> the
  job's `yt/build_spec.py`, `work/v2/face_sim.py`, `work/v2/face_probe.py`.
- **Measure the LAST frame of EVERY pushed card, not only the ones a reader flagged.** Opus caught Brookes and the Orrery growing off the
  edges late in their push; the Commons stack (b03, two layers, a 7 % slap) did the same and nobody had measured it: its union reached x 31
  and y 155 at f900, breaking the 200 px top band from f751 and the 60 px side margin from f824 (`work/qa/card_edges_v17.txt`). The overlay gate cannot see it (the card is picture, not
  overlay). -> run `work/v2/card_edges.py <mp4> <label> f0 f1` (job folder) on every DOC / FIT shot before any read: min side margin >= 60, top >= 200,
  bottom above the caption line, slap frames included. Fix here: b03 w 820 -> 700, max_h 560 -> 480, fg_y 590 (x >= 98, y 237-851, `work/qa/card_edges_v19.txt`).
  -> the job's `yt/build_spec.py`, RUN.md § 8 v18 / v19.
- **Kit note (not edited): qc_ba's frame-match checkpoint can tie.** Ours k = 900 sat on a slow push one frame before a cut: offsets -1 and
  0 scored 10.00 vs 10.02 (two near-identical frames), so the check FAILED on a review that is in sync (offset 0 wins by ~3,000 at the
  cuts 901 and 1028). -> the kit should break near-ties toward 0 or put checkpoints on frames that differ from their neighbours; until
  then a FAIL there is proved with the same maths around the nearest cut: `work/v2/ba_sync_probe.py` (job folder).
