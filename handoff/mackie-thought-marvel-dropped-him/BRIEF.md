# BRIEF (full edit): his Tella walkthrough of the raw cut, 15 Dec 2026
Source: https://www.tella.com/video/video-editing-and-sequence-walkthrough-a10y88bk (2:47, recorded 12:19 PKT). Files: `walkthrough/` (guide.mp4, guide.words.json, frames/).
His go (typed by Affan in the hub chat, relayed by the hub): "forward This video the Anthony Mackie session whoever is whatever session is making that and tell it to start the build".
The walkthrough covers ONLY this Short (nothing for the hub to sort out). His screen audio was NOT muted: his raw cut plays under the recording, his own words are in between (ASR of the recording reads some of the playback, e.g. "f***ing Captain America": the audio has no swear, checked on the source words 104.55-106.21, no gap).

## The cut: HIS live, tightened sequence (read-only readback `premiere/readback_his_cut.tsv`, 15 Dec 12:34)
`Mackie Thought Marvel DROPPED Him - raw cut`, 39.4501 s (2367 frames at 60), V1/A1 19 clips, V2 5 clips. My raw cut was 41.3334 s. What he changed (all measured):
| Where (his timeline) | Change |
|---|---|
| 0.85 | 0.333 s out of row 1 (file 44.917-45.250) |
| 4.95-6.10 / 6.10 | 0.350 s out of row 2 (file 17.633-17.983) |
| 22.70 | row 5 now starts 0.683 s earlier because of the trims above; 0.250 s out of it (file 42.717-42.967) |
| 29.68-32.57 | 0.267 s out of row 7 (file 81.117-81.383) and 0.167 s off its tail (ends file 83.583) |
| 34.77-37.87 | 0.517 s out of row 8 (file 53.683-54.200) |
| V2 25.8167-26.95 | NEW: Evans's own Fallon picture (file 51.883-53.017, picture only) over the last 1.13 s of Norton's line |
| V2 26.95-29.6833 | row 6's video lifted to V2 (V1 empty there; audio stays on A1) = his overlay slot |
| V2 (my C2 Evans cutaway) | deleted by him |
| kept | C1 shield cover 14.35-16.55, C3 lookup 29.683-30.567, C4 two-shot 37.867-38.567 |
His edit points are decisions: nothing of his is re-timed.

## His notes = rows to check on the final (his words from the recording, word for word)
| # | His words (Tella) | Where (his cut) | Done |
|---|---|---|---|
| 1 | "This is the sequence. I'm just cutting some, like, tiny bits up to make it just more tighter." | the whole cut | DONE: built on HIS cut, nothing re-timed; 39.450 s = 2367 frames, his cut read at 12:34 (stored), then re-read at 13:06, 13:57 and 15:19 (after the final render): all identical, 70 of 70 lines; every A1 clip sits at 0.0-0.1 ms against its source file |
| 2 | "for this overlay, we're going to actually remove this and ... And we're going to transition to hair [= here, ASR]." | the Evans overlay on V2 from 25.817 (V2 clip start) | DONE (read as 'transition to here'): cyan blur transition into his grey Evans picture at 25.817; frame at 25.9 s checked. Open for his eye if he meant something else |
| 3 | "But for this particular part, it will be with zero saturation. And then when he actually starts, like, when you can actually hear his voice, that's when the saturation will fade to, uh, back to its original hundred value." | 25.817-26.95 grey, colour back as Evans's voice starts (26.95) | DONE: measured mean saturation 0.000 at 25.90 s, full colour (0.26, same as the other shots) at 27.10 s; colour returns 26.95 to 27.32 as Evans's voice starts |
| 4 | "The head tracking is very bad. I know because it's like keyframe and stuff, but make sure that you get that properly as well." | every talking shot (the raw cut's keyed Position is sparse): per-frame head lock | DONE: per-frame YuNet nose track on every take, nose pinned to one point per frame (smoothed sigma 4); lip-sync gate (stageA face vs the mezzanine frames under the same lock, 60 fps grid): 0 frames late on 11 takes, 1 frame (16.7 ms) late on fan2a and cry2a, fan0a split between 0 and 1 frame; limit is 1 frame |
| 5 | "And also a lot of times the, the faces of people are like two up above. They have to be like in some sort of like constant-ish position. So that because captions are going to be here, so we can't have faces all the way up." | all faces at one steady height (captions just below the lips) | DONE: nose y 700-763 on all four cameras (build log) (contact sheet `full/_sheet/framing.jpg` and the final); captions at y~940-1130 just under the lips; zoom depth eased only where the face box would cross y205 |
| 6 | "So this whole part will be covered with an overlay. ... I don't mind this overlay. But still, it has to cover the whole ending. And then just fade to black." | V2 two-shot over all of V1 clip 17 (37.867-39.450, "Captain America as a black dude"), then the picture fades to black | DONE: his two-shot (17 native frames of Evans + Mackie as Cap, Apollo-slowed to 95 frames) covers 37.867-39.450 end to end in the AW glow-bar box; the picture fades to black 38.75 to 39.45 and the payoff caption BLACK DUDE (green) stays readable until 39.3, then dips with it; last spoken word ends 39.33 |
| 7 | "Again, base style plus creative editing effort on top of the base style. That's how you're going to do it. So start the build now." | base style = AW house kit (Topaz, head lock, AE grade, zooms, transitions, CapCut-morph captions, 2 subscribe prompts, name labels, SFX, no music); on top: only moves already in Shorts he accepted | DONE: house kit as listed in the report (Topaz, head lock, AE grade, 9 README §7 transitions, CapCut caption pass, 2 subscribe prompts at 8.4 and 19.4, 3 name labels, SFX, no music); on top only the accepted AW moves plus the two things he asked for that AW had no recipe for (real slow-motion ending, fade to black) |

## House kit (hub gate item 1): Topaz every take, head lock, AE grade, README §3 zoom depths eased, transitions on shot changes, CapCut caption pass just under the lips, glow bars / white edge on any letterbox or box, 2 subtle SUBSCRIBE prompts (outside the first 5 s, never on the payoff), soft SFX on every entrance, NO music, name labels LOW (ANTHONY MACKIE at his first line, CHRIS EVANS at his first line).

## Catalog pass (15 Dec 2026; CLAUDE.md "learning loop" rule 5)
Read `research/effects-catalog/CATALOG.md` (FX-01..81) in full and looked at all 79 stills and all 58 filmstrips in `research/effects-catalog/shots/` (contact sheets in `full/_sheet/cat_*.jpg`).
- **The catalog is documentary long-form (maps, dossiers, evidence walls, scorebugs).** This is a face-led AW Short with no cards, so almost none of it applies; the Short's creative layer is his own five asks plus the moves AW already accepted. Honest read: nothing to borrow for a map, card or chart, so none is forced in.
- **Moves that fit, all already accepted on AW Shorts (nothing new on top of what he approved):** colour-coded captions, the transition zoom, the six README §7 colour transitions, glow-bar letterbox on every overlay, a name label from the bottom, a saturation drain and return (Paris 5.6-8.05), the two subscribe prompts.
- **Catalog frames used as the reference for the two moves he asked for that AW has no recipe for:** (1) the closing "fade to black" = `df-eyelid-vignette` (the picture goes dark, not a cut to black); (2) the slowed ending = `pc-slow-burn-portrait` / `df-halftone-push` (a held, slow push on a face as the closing beat).
- **Not used on this channel yet and left alone:** all card, map and chart moves (no data on screen in this story); `pc-ghost-dissolve` (a crossfade between two pictures) would soften the Evans to Mackie handover but he asked for a hard grey-to-colour drain there.
- **What the last Short (Paris, 14 Dec) leaned on:** the saturation drain (kept, he asked again), the emphasis zoom and the hit shake (NOT repeated: he did not ask for either on this one).

## What is better than the last Short (rule 5, measured on the final)
1. **One nose height for every camera.** Paris locked per take; here every take (4 cameras, 3 face sizes) is locked to one nose y band (700-763) and a zoom picked from the measured face height, so a close and a wide face sit at the same distance above the captions (his note 5).
2. **Per-frame head lock from a YuNet nose track** on every talking take (his note 4), with the nose smoothed (sigma 4 plate px) instead of sparse hand keys.
3. **Topaz from the NATIVE files per take** (24/25/30 fps sources, Iris x4 then Apollo to 60 fps), never from the 60 fps mezzanines, so the detail comes from real source pixels and no frame is interpolated twice.
4. **The ending is a real slow-motion shot** (17 clean native frames of Evans + Mackie as Cap, Apollo-slowed to the 95 frames his note needs), not a freeze, and it is covered in the same glow-bar letterbox as every overlay.

## Creative moves, tied to beats (his cut times)
| Beat | Move |
|---|---|
| 0.00 "Damn." | open on the Fandango wide, source cut into the close at 2.35; captions from frame 1; NO label (hook = claim only) |
| 3.85-5.60 | CHRIS EVANS label from the bottom (Evans = the Fallon clips only; first time he is named), role line under it |
| 12.45-14.15 | ANTHONY MACKIE label (Mackie = the Fandango, Norton and IMDb clips; the grey-suit Norton clip at 22.7-25.8 is Mackie too: his first return after the hook window; the viewer needs the name as he takes over the story) |
| 8.4 and 19.4 | the two SUBSCRIBE prompts (2.8 s each; outside the first 5 s, labels, overlays and the last 3 s) |
| 14.35-16.55 | his C1 shield cover: AW letterbox + glow bars, cyan blur in |
| 25.82-26.95 | his Evans picture at ZERO saturation, colour back over ~0.37 s as his voice starts (note 3) |
| 29.68-30.57 | his C3 lookup cover |
| 30.85-32.55 | ANTHONY MACKIE label again as he returns after Evans (Paris precedent: a second label when the person returns) |
| 37.87-39.45 | his two-shot slowed to cover the whole ending (note 6), then fade to black |
| every entrance | one soft SFX (cm_* family), no music (AW Shorts ship without a bed) |

## Defaults I chose (a small question does not stop the build; all listed in the report)
- Labels: CHRIS EVANS 3.85 s, ANTHONY MACKIE 12.45 s and again 30.85 s (nothing in the 0-3 s hook window). The earlier BUILD-BRIEF put the Mackie label at row 1 (0 s): the hook rule wins; his Fandango face is on screen from frame 1 unlabeled, named by Evans's voice at 3.5 and by the label at 12.45.
- "transition to hair" read as "transition to here" (ASR slip): a cyan blur transition into his grey Evans overlay at 25.817.
- His mumbled line "he goes, he hands him the shield" stays as spoken.
- Title: his pick still open between "Mackie Thought Marvel DROPPED Him 🥹" and "Evans Told Mackie Too EARLY"; the file carries the first.
- Cost expectation (rule: quote before building): an AW Short fully in code is about 4-6 % of the weekly cap (about $90-130; 1 % = $22), most of it machine time (Topaz, render); I count the Fable advisor calls at about $5 each.
