# BRIEF: Afterhours 50, "GTA 6 Is Getting More Story? (What Rockstar Actually Said)"

## ▶ STATUS: resume here (see RUN.md for the step state)
Built from `X:/Claude Projects/GTA 6/research/story-dlc-2026-12-02/EDIT-BRIEF.md` (his words verbatim there). Cards: `POSTS.md` text verbatim.

## What he asked (3 Dec)
- The tweet/quote on screen, full-frame, whenever he reads it off the screen; words light up as he says them; no zoom on a read line.
- Video 48's look, "a little bit more complex": GTA 6 Vice City pink-purple backdrop with a subtle animated static/grain behind cards
  (default; "pinkish purple static" may have been voice-dictation for "aesthetic": his call).
- Remove the dandruff specks in his hair (hair only; frame-exact copy of the raw).
- Mix of him talking, motion graphics, reading posts, facing the camera.

## What this one does better than 48 (floor 5 % on long-form, CLAUDE.md learning loop 5)
1. Post and quote cards are REBUILT from the verbatim text (own layout, a box per word) and each word lights as he says it, instead of
   screenshots with hand-measured phrase wipes.
2. Read spans cover him completely: no live cam box, no zoom on them (48 kept a cam box).
3. Hair clean-up on a frame-exact derivative of the raw (new).
4. New moves from the catalog, not yet used on this channel: highlighter-clipping strips for the replies, a quote board the camera
   glides across, a drawn "three reasons" tree, a trading-card wall for the older expansions, section slam cards at the turns.
5. Tighter cut: every failed take and restart removed (list in work/cut/RETAKES.md), pads 20/15 ms.

## Rules carried
Spoiler warning whole with no story picture under it; hook shows only the FIRST SENTENCE of ViralCrave and AnarchyCrave. Reply handles
mosaicked except BecksGTA. Q2 never credited "Rockstar said". Q11 two quotes, never joined. Zooms 1.30/1.50 only, ~10/min of non-read face
time, >= 0.8 s apart, music out under each. SFX on every graphic entrance (premium, Epidemic). Music mellow -> build -> mellow.
No captions. No save, no export. Work in silence. Nothing on C:.

## Catalog pass (video 50)

**Read:** all of `research/effects-catalog/CATALOG.md` (FX-01..FX-81) + `catalog.json` notes; all 80 main stills and 57 motion strips in `shots/` (FX-81 has no still; contact sheets in `work/catalog/`); 48's pass and what 48 shipped (`work/opener/scenes48.json`); EDITOR § 0/3/7; SCRIPT, POSTS, EDIT-BRIEF. Graphics-layer ideas only, re-timed to 2-4 s changes. No cam transcript yet: rows are keyed to script beats and POSTS ids; word times come from `words.json` at build.

**Every row:** 1920x1080 59.94, offline PIL/numpy/cv2. A read post or quote = a card covering him completely, words lighting as he says them, no hard-cut zoom. Text rises (about 8 f, 26 px, ease-out) or slams (scale 1.25 to 1.0 with blur), never pops; catalog pop/overshoot/typewriter entrances are converted. Every entrance gets a crisp premium SFX. On-screen words = POSTS text and credit lines, the Community Note, or his own words: no invented verdict labels. Kit: PINK (238,42,154), CREAM (246,241,220), YEL (255,230,0), BLK (8,8,10), Inter-Black, Vice City pink-purple backdrop with faint animated grain (no scanlines). Colour code: pink frame = Rockstar's own words; cream = rumour posts, replies, Schreier and the podcast.

**Hook (0:00 to the spoiler warning):** only the P1 and P2 cards, first sentence each; their counts are part of the cards (side by side on "Over three million views"). No title card, number slam, tag or picture. The script's optional title-card cue in beat 0 conflicts with this limit, so it is not used.

**Heads-ups for the BRIEF:** (1) 48 kept a live cam box on post cards; drop it on read spans here. (2) He sits much closer in this raw (`work/frames/f420.png`, `f800.png`: head about x 760-1280, crown about y 65-110): 48's `face_frame` zoom centres (380 at 1.30, 340 at 1.50) would put the window top near y 88 / 113, over the crown; re-measure. (3) CLAUDE.md sets the long-form floor at 5 % better, EDIT-BRIEF says 1 %: plan for 5 %.

### 1. Moves that fit

| ID | Does | Beat | Re-timing | Build (offline) |
|---|---|---|---|---|
| **FX-34 Read-Along Highlighter** (upgrade: per word) | each word lights as he says it | hook P1 + P2 (first sentence); P1 and P2 full, P3, P7-P9 if said; every quote card Q1-Q11 | follows the voice; card rises in, something changes every 2-4 s | own PIL text layout gives one box per word; 45 % dim layer, bright layer revealed by a left-to-right mask over each word's start/end; CAL, hard drive, NIKO BELLIC keep a yellow block, SIDEWAYS, NARRATIVE NEED, MAY WELL fill pink. P1/P2 end at "Show more"; P2 never finishes its sentence |
| **FX-68 Data-Point Clipping** (dive) | dive from a small item to full size | beat 2 reality check: full P1, then its Community Note P1n | P1 whole 1 s, dive 0.5 s, hold while read (about 4 s), no dive back | one tall canvas, note under the post as on X; eased crop window, 4 sub-frame blend during the dive; note words light (FX-34) |
| **FX-67 Highlighter Clipping** (new) | cut-out text strips stacking, key clause on a yellow block | beat 2 replies P5 then P6; optional P7/P8 first lines | P5 about 5 s, P6 stacks under it about 4 s; P7/P8 about 1.5 s each | each line its own cream rectangle with a ragged right edge (random polyline mask) and soft shadow on the darkened backdrop; strips rise; likes as the small source line; BecksGTA named, P6 avatar and handle mosaicked |
| **FX-35 Blur-Isolate Row** (first build) | all blurred but the line spoken | beat 2 Gaming.Bo3.gg P4 | 0.25 s blur-in; "15 missions" line sharp about 5 s; mask walks to "grain of salt" about 3 s; "Source: ViralCrave / Leakroad" sharpens (shown, not said) | sharp render + GaussianBlur copy, feathered row mask from line boxes, mask lerps between rows in 0.2 s; account row stays sharp; numbers 26 / 65 / 690 / 36K |
| **FX-12 Tumbling Debris Chapter** + **FX-80 Black-Beat Ident** | black blink, then a title slams over a tumbling backdrop | section turns after the warning, copy from his lines: THE RUMOURS, WHAT ROCKSTAR ACTUALLY SAID, ROCKSTAR HAS DONE THIS BEFORE, WHY IT MIGHT NOT HAPPEN; beat 1 only if he wants a plain MAJOR SPOILERS card instead of face | 8-10 s becomes 0.2 s black + 1.0-1.4 s title, over his turn line or the first second after it | letters scale 3.0 to 1.0 with radial blur, 2 f stagger; 5-6 drawn flat shapes (palm fronds, sun bars) drift and rotate (warpAffine) with depth blur; no photos; hard cut out |
| **FX-64 Orange Grid Canvas**, recoloured (new) | all quotes live on one board; the camera glides between them | beat 3: run A Q1-Q3, run B Q4-Q8 | 0.3 s eased move per quote; long quotes (Q2, Q6) get one reframe at a phrase break | 7680x4320 canvas of pre-rendered panels with verbatim credit lines, per-frame crop + resize, 4-5 sub-frame blend while moving, next panel dim until reached; darkened map / casino plates in Q6/Q7 only if captured. If "no zoom on a read line" covers card pushes, move only between quotes |
| **FX-11 Rival Colour Split** | two colour halves for the two readings | beat 3 "So 'sideways' could mean new games, faster. Or more GTA 6." | about 6 s: left slams on "new games, faster", right on "more GTA 6", both stay level on "they don't say which"; optional P9 then gets its own FX-34 card (PABLO TORRE FINDS OUT, ON X) | pink and purple gradients, slanted seam by polygon mask, SIDEWAYS on the seam, halves travel 15 % in from the edges; no heads, no winner |
| **FX-08 Black Table Tiles** + **FX-38 Hard Push Slide** | two proof tiles; a literal sideways shove | beat 3 GTA III 23 OCT 2001, then VICE CITY 29 OCT 2002; the push also lands on "sideways" going out of Q2 / Q5 | tile 1 1.5 s, tile 2 docks for 2.5 s; push 12-15 f | rounded-corner tiles (4 % radius) on the backdrop, 102 to 105 % drift, dates rise; push = both full frames offset in x on one ease with horizontal blur. Box art still to fetch (`assets/boxart` empty) |
| **FX-63 Tilted Board Title** (new) | pull back and tip the whole board | end of beat 3, "So there's room." | about 2.5 s, then hard cut to face for "But as I'm recording this..." | the FX-64 canvas, homography (getPerspectiveTransform) eased from the Q8 window to a 40-50 degree plane in black; SO THERE'S ROOM rises low-left; no long black before it |
| **FX-18 Karaoke Leader Quote** | big short quote, key words fill as said, leader line | Q9 Nelson (beat 4); "May well." (beat 5) | 2.5-4 s, hard cut out (no fly-through) | curly quotes in heavy caps on darkened gameplay or backdrop, pink duplicate revealed per word, cv2 line drawn over 10-12 f, credit small beneath; no portraits |
| **FX-52 Corner Exhibit Box** (new) | exhibit beside him while he talks | beat 4 "I did a whole video on why Niko's even in this game." | 1.5-2.5 s | his 21 Nov thumbnail, about 560x315, 3 px white stroke, x 60-620 y 100-415 on the 1.0 framing; box rises. Only on a span where he is on the lens and his measured head stays right of x 700; otherwise a full-frame thumbnail card. Thumbnail still to fetch |
| **FX-66 Trading Card Wall** (new) | a card per game, added into a wall | beat 5 "The Lost and Damned... The Ballad of Gay Tony... Undead Nightmare" | one slam per title about 1.5-2 s, wall holds 1 s | 3:4 box-art slot, white border, pink strip (GTA 4 / GTA 4 / RED DEAD REDEMPTION), black name panel; no dates, no stickers. Needs box art |
| **FX-26 Inverted Newsprint**, as our own page (new) | tilted page, shallow focus, key phrase turns accent | beat 5 Q10 "substantial additions", then "They never came." | about 4 s + 1.5 s slam | our typeset dark card (the quoted words + ROCKSTAR, DEC 2013 · AS REPORTED BY GAMESRADAR; no masthead, no invented body copy, so it never poses as a clipping), warpPerspective about 25 degrees, gradient blur mask, 100 to 106 % push; THEY NEVER CAME slams as the page greys |
| **FX-09 Demand Tree** (new) | branches draw from one root as reasons are spoken | beat 5 Sarwar, "Three reasons" | about 9 s, one branch per reason, 2-3 s each; then Q11 as two separate quotes | root THREE REASONS with Q11's credit line; 4 px pink path drawn by progress, glowing end dot (blur + add), black label strip wipes in over 8 f, text rises: PS4 / XBOX ONE / PC · GTA ONLINE · RED DEAD 2; whole layer rotated -8 degrees with a push, levels out at the end |
| **FX-73 Chart Reprise Push-In** | the same tree returns with one branch lit | beat 6 "GTA Online was one of the three reasons..." then the Red Dead 2 line | about 3 s + 4 s | same tree render, other branches dimmed 30 % and blurred; push on GTA ONLINE, glide to RED DEAD 2, NO SINGLE-PLAYER DLC EITHER rises |
| **FX-74 Shot Chart Verdict**, reduced to a check | rows arrive, then change state together | beat 6 "No Newswire post about more story, nothing on their X, no date." | about 4 s: a row per clause, all fill together after "no date" | three rows in his words: NO NEWSWIRE POST ABOUT MORE STORY / NOTHING ON THEIR X / NO DATE; outline to filled pink; no tally, no rumour text, nothing struck through (48 lesson: a fact card read as "these are fake"). Re-check before the edit (SCRIPT hard gate) |

**Conditional (only with the asset in hand):** FX-22 pink isolate on the casino exterior (Q7, his capture); FX-23 pointer tags on gameplay that shows the thing named (casino; never guessing which map areas Donkin meant); FX-71 "130+ HOURS" over gameplay, and 2,390,670 views on the SECTION VI line; FX-41 year ghost 2013 / 2017 over gameplay only. Beat 1, his theory, his problem and his bet stay on his face (at most a low-band card).

### 2. Not yet used on this channel
Checked: the .md/.py/.json/.html files of the gta* and other Afterhours job folders for FX ids (a mention is not a build).
- **No mention in any job:** FX-09, FX-26, FX-52, FX-63, FX-64, FX-66, FX-67.
- **Considered before, never built:** FX-12 (rejected on complete-guide as trailer-like for a guide; this is a speculation story, and the shapes are drawn), FX-35 (rejected on everything-new because it blurred gameplay being sold; planned on 48, not shipped; here it blurs a text post), FX-74 (planned on 48, `fact_card` exists, not in the shipped scene list).
- **Used or planned before, new job here:** FX-34 (per word, rebuilt cards), FX-68 (Bigfoot map pins before; post-to-note dive now), FX-73 (tree reprise), FX-11, FX-08, FX-38, FX-18, FX-80.

### 3. What 48 leaned on
**Shipped** (`scenes48.json`, 50 scenes: 32 face, 14 post, 3 clip, 1 counter): real post screenshots on a blurred fill with the live cam box top-left, a slow 1.00 to 1.05 card push, hand-measured phrase highlighter wipes, punch-ins on frozen stills, a swap pile-up, one "what the post claims" dossier, low-band bet cards, ALLEGED / UNOFFICIAL pills, an fps counter card, the 19-months card, an opener title behind his matte over a posts plate, about 58 hard-cut zooms at 1.30 / 1.50.
**Proposed in 48, never built:** FX-74 fact card, FX-35, FX-17 loupe, FX-80, FX-04 / FX-41 day counter, FX-73.
**What makes 50 visibly richer:** rebuilt cards with per-word light instead of screenshot + phrase wipe; camera travel between facts (canvas, board tilt, tree) instead of card swaps; four section slams; no cam box on read spans; dossier and pile-up not repeated as main devices.

### 4. Rejected
- **FX-49 / FX-46 / FX-56** (scanline skin, CRT and phone witnesses): scanlines are out for this look, retro-goofy, and they shrink the evidence.
- **FX-30 / FX-37 / FX-40** (whisper card, ghost dissolve, slow-burn portrait): slow holds against 2-4 s changes; a dissolve ghosts over his face.
- **FX-81** stepped low-fps motion: AW's style.
- **FX-53** HUD host inset, and **FX-52 on read lines**: his face stays visible while he reads.
- **FX-01 / FX-20 / FX-24 / FX-61 / FX-62** (maps, earth flyovers): would invent places, including which areas Donkin meant.
- **FX-13** depth-sandwich type: not allowed in the hook, needs a matte, and 48's opener already did it.
- **FX-16** portal zoom: eased dive into a playing clip, rejected on 48.
- **FX-60** tape deck waveform: no audio clip in hand (the script does not wait for the Schreier clip).
- **FX-10 / FX-31 / FX-51** (host set-ups): shoot specs, not graphics.
- **FX-14 / FX-15 / FX-43 / FX-44 / FX-47 / FX-48** (painted skies, ink bleed, tape morph, halftone, eyelid vignette, stand-in footage): slow, goofy or stand-in material this story does not have.
- **FX-57 / FX-59** (propped phone, holo wall): a practical or 3D set.
- **FX-69 / FX-72** (data charts): the script has no data series to plot.
- **FX-28 / FX-32** as main devices: 48 leaned on them, and read spans need the text itself.
