# BRIEF — Michael Jackson's LAST Tour 💔 · STOP 2 (the finished Short)

## ▶ STATUS: resume here
- **4 Dec ~09:20: Paris re-done after their note ("so pixelated"), new export delivered (SHA 02a0f9f0), waiting for their review.** Recipe: `stop2/paris_v2_test.py` (candidates) → `stop2/paris_v2_build.py` (full clips `_A`, `_D`) → `stop2/compose.py` (0.65 A base + 35 % D luma) → timeline `pre_sharp` paris 0, `sharp40` .5, `grain` paris .008 → `build/chain_paris_v2.sh` → proof `stop2/paris_v2_check.py`. Previous file: `renders/export_v1_blocky_paris.mov`; revert files `stop2/compose_before_paris_v2.py`, `build/timeline_before_paris_v2.json`, `renders/stageA_v1.mp4`.
- **4 Dec 2026 ~04:20: STOP 2 DELIVERED, waiting for their review.** `outputs/Michael Jackson's LAST Tour.mov` (hash-identical copies in `X:\Claude Projects\Exports\` and `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\`). Report to them: `DELIVERY-NOTE.md`. Open: their call on the 0.3 s male host at the CNN open, the title, the by-ear list.
- **3 Dec 2026 ~23:30 PKT: STOP 2 started on Affan's Tella `affans-video-1e4tb3wq` (3:46) + their trim.** Transcript `guide/guide_words.json` (medium.en CPU: the PC was short of RAM), frames `guide/sheets/`, their trimmed timeline `guide/his_trim_2314.json` (read OFFLINE from the project they saved at 23:14; Premiere not touched).
- Source on disk: concert = `raw/BJ30_MSG2001_billie_jean_1080.mp4` (copy of `E:\Bullshit Folder\Billie Jean [4K] 30th Anniversary, 2001 - Michael Jackson.mp4`: it is 1440x1080, 29.97 fps, NOT 4K).
- Build outside Premiere under `stop2/` (the newest AW kit). Their sequence stays theirs.
- **Cost quote:** a code-built AW Short ≈ 4-6 % of the week (usage-costs memory). Meter at the start of STOP 2: **58 % weekly** (resets in 3d 7h); STOP 1 ended at 53 %.
- **Concert picks (time in `raw/BJ30...mp4`, sheets `X:/Caches/mjlt/bj/s_0*.jpg`, one frame per 3 s):** slot 1 (16.050-17.067, "go into the audience") = an adult-crowd view with him on stage (candidates ~279 s arena wide, ~375 s crowd, ~384 s); slot 2 (17.067-19.033, "watch him perform") = a close/mid of him singing with the glove (candidates ~210-216 s, ~345 s). No children in either (audience shots with kids sit around 18 s: do not use). Find shot boundaries first.
- **Kit to fork:** `projects/caine-saw-her-on-tv/build/` (3 Dec, newest: `make_timeline.py`, `stage_a.py` head lock, `finish.py` with `grade_skin`, `mix.py`, `render_chunks.sh`, `export_cta.py`), house parameters in `research/bolt-style-2026-11-12/findings.md` § template (zoom table, transitions, captions y1040-1079, mix, export). MJ-specific precedent: `projects/mj-did-the-opposite/` (Paris interview footage, Iris A/B). Frame snap: `s0 = (round(s0*60)+0.25)/60`. 23.976-in-60 jitter fix: Chronos "replace duplicates" per shot.
- **Advisor's checks (3 Dec):** clip outs = in + timeline length (the +0.2 s in the parsed out is my placer's artefact) · c4 runs 0.1 s past my old s1 mezz out (re-cut audio from source) · c1 ends inside PHM flash 2 and c14 holds the child cover: carry both and re-prove on final frames · his ~8 razor joins need de-click + sample-step check · he removed the CNN J-cut hold: check the first ~16 CNN frames for Hammer and REPORT, don't fix silently · Paris crop is only 336 px wide: render 2-3 gentler upscales, A/B in the note; leave Katherine's, ask · captions: word times mapped through the cut from `asr/*.json`, verify on the final A1 (RAM tight, no big ASR load) · re-check the project mtime / live read under the lock before the final render.

## Build decisions (3 Dec ~23:35, cold-resume here; code in `stop2/`)
- ~~**Paris upscale DECIDED:**~~ (replaced 4 Dec, see STATUS) Topaz Proteus (prob-4, soft) 70 % + the source's own texture (no-AI lanczos) 30 % + fine luma grain (`stop2/paris_ab.py` variant C + `paris_ab2.py`; A/B proof `proof/paris_ab2_s4_561.60.png`). Iris ×4 dropped for Paris. ~~Katherine keeps Iris ×4~~ → replaced 4 Dec (below).
- **Paris letterbox = house band [370,1470]** with glow bars, window ~380×387 source px (less upscaling than STOP 1's 4:5). CNN keeps its 422 px band (749-1171) + bars, twin scaled to fill. Concert = band [370,1470], near-native.
- **Transitions:** none inside 0-5.833 · 5.833 peach (exposure, his) · 9.617 purple dip (his) · 12.567 / 14.217 hard (same camera) · 16.05 cyan · 17.067 green · 19.033 purple · 20.85 / 22.383 hard · 24.1 cyan · 25.717 purple · 27.533 cyan (cover crowd → him, inside c14) · 30.533 purple · 30.95 hard · 31.683 purple dip into CNN · fade out 36.35-36.75.
- **Zooms:** his README § 3 table, one push-in per shot change (long curve > 2.5 s). Exception to state: the Paris run (6.4 s) capped at .75 because her source is 480p.
- **Order:** `stop2/cut.py` (cut table) → `prep.py` (per-segment Topaz/Chronos clips in X:/Caches/mjlt/stop2) → `track.py` (nose lock) → `compose.py` (stage A + timeline.json) → forked caine `finish.py` / `mix.py` / `render_chunks.sh` / `export_cta.py` in `stop2/build/` → captions (AW kit) → QA.

## 4 Dec fixes (found on the first finish pass; each re-proved)
- **Home-movie lip sync:** the home movies are 24p in a 25 fps file; Chronos held pictures 1–2 output frames late → whole-frame `CLOCK` table in `stop2/compose.py` (never steps back inside a shot). `build/sync_check.py` (raw source frames warped into the build): all 16 synced pieces within one output frame.
- **Katherine = LETTERBOX, a reframe they did not ask for:** full frame (their 250 %) put the captions across her nose and the source ends at a burned subtitle bar (row 784). Now a wider crop (830,0,740,784), Proteus ×2, band `LB_KAT [420,1335]`, white edge lines, house zoom .67. Revert = full-frame picture layer `renders/stageA_before.mp4` frames 1142–1446 (old Iris ×4 clips `X:/Caches/mjlt/stop2/kat*_iris4_*.mov`).
- **Paris zoom pivot** moved to her mouth (540, 990) so lips stay above the captions.
- **Skin (not named by them; the standing "faces organic" rule):** his AE grade stack unchanged; each setup levelled BEFORE it (`sat_level` phmA .82 · phmB .76 · paris .84 · kat .76 + tint R×.92 · o2lectern .84 · o2him .80 · o2cover/o2crowd .84 · o2close .80 · cnn .84; concert untouched). Cheek sat / R:G, old finish → delivered file: Michael front .60/1.76 → .50/1.57 · Paris .57/1.61 → .50/1.53 · Katherine .65/2.21 → .51/1.74 (source .49/1.74) · CNN .57/1.84 → .55/1.76. Revert: `build/timeline_before_skin.json`.
- **White-flash ghost frame (found on the first export):** c1's last frame was a Chronos blend across flash 2 → `LAST_CLEAN` hold in `stop2/compose.py`; full stage A rebuilt, only frame 190 differs.
- **Mix limiter delay:** `build/mix.py` was 191 samples (4 ms) late through `alimiter` lookahead → `latency=1` on both stages; delivered lag 0 samples.
- **Zooms, departures from the table:** Paris run capped .75 (480p source), CNN .80 (422 px band). Everything else is their table.

## Their notes, resolved (walkthrough time → their timeline)
| # | note (Tella) | where on their cut | resolved |
|---|---|---|---|
| 1 | "bold motivation style, the color grading, the topaz and everything" (7-17 s) | whole Short | Bolt Motivation / house AW finish; faces stay organic |
| 2 | "keep the captions as mine, in my style" (19-23 s) | whole Short | AW captions (Gretaros kit) |
| 3 | "make sure the zooms are mine ... he's been reducing his zooms, I still want good subtle nice zooms like how we do it in the classic way" (31-45 s) | whole Short | THEIR zoom table (README § 3), not Bolt's smaller ones |
| 4 | "all these bits, no transition ... where he says action" (57-63 s; clips 1-4 selected) | 0.000-5.833 | no transitions on the hook's jump cuts |
| 5 | "this is where [the] transition bit will be, and it will be exposure transition" (64-69 s; trim cursor on the 5:49 cut) | **5.833** (c3→c4, "action, Michael") | exposure-blur transition (their Peach label) |
| 6 | "and then we'll fade to black to here, Paris" (72-76 s) | **9.617** (c4→c5) | dip to black into Paris (their Purple label) |
| 7 | "she looks absolutely horrible, her face looks all mashed up, AI-ish ... we shouldn't upscale it to the point where the face looks all pasty ... upscale in a way that preserves and enhances the human details" (77-111 s) | Paris, 9.617-19.033 | drop the Iris ×4 look; gentler, detail-keeping upscale; A/B in the note |
| 8 | "here you will actually use the concert ... the 30th anniversary Billie Jean ... use this one because it's in 4K" (114-157 s; they lifted two Paris pieces to V2) | **16.050-17.067** and **17.067-19.033** | concert picture in both slots, Paris's voice stays |
| 9 | "showing the crowd ... letterbox ... oh it's not actually in the letterbox, ok never mind" (170-182 s) | London crowd | nothing to do |
| 10 | "make sure that you put white glowing lines [on] the letterbox format like you normally do, or that Michael Jackson is dead" (183-203 s) | every letterbox shot incl. the CNN end | white glow bars on the letterbox edges (Paris, CNN, any letterboxed concert shot) |
| 11 | "start the build ... be very accurate, you have all the md files ... take your time, make it a nice video" (211-223 s) | — | go for STOP 2 |

## Coverage of their notes on the delivered file (4 Dec)
| # | done | proof |
|---|---|---|
| 1 | AW grade (layer 43) with skin levelled before it, Topaz on every source, head lock | `proof/report/skin_before_after.jpg`, `proof/qa/halfsecond.jpg` |
| 2 | AW captions (Gretaros kit, CapCut pass), wall-to-wall | `renders/caps_capcut.mov`, half-second sheet |
| 3 | their zoom table; departures: Paris .75, CNN .80 | `build/zoom_layers.json` |
| 4 | no transition 0-5.833 | `build/timeline.json` transitions |
| 5 | exposure-blur transition at 5.833 | `proof/qa/edits_1.jpg` |
| 6 | dip to black into Paris at 9.617 | `proof/qa/edits_1.jpg` |
| 7 | Paris: Proteus + source texture + grain, Iris dropped | `proof/paris_ab2_s4_561.60.png` |
| 8 | concert in both slots, Paris's voice kept | half-second sheet 16.05-19.03 |
| 9 | nothing to do | — |
| 10 | white glow lines on every letterbox (Paris, concert, Katherine, CNN) | half-second sheet |
| 11 | finished file exported and checked | `DELIVERY-NOTE.md` |

## Their cut (60 fps; source = container-clock seconds). Out = in + timeline length
| piece | timeline | source | span |
|---|---|---|---|
| c0 | 0.000-1.500 | PHM | 299.050-300.550 |
| c1 | 1.500-3.183 | PHM | 303.200-304.883 |
| c2 | 3.183-4.667 | PHM | 306.567-308.050 |
| c3 | 4.667-5.833 | PHM | 308.467-309.633 |
| c4 | 5.833-9.617 | PHM | 313.100-316.883 (tail 0.1 s longer than my cut) |
| c5 | 9.617-12.567 | CAI0 Paris | 497.470-500.420 |
| c6 | 12.567-14.217 | CAI0 | 500.753-502.403 |
| c7 | 14.217-16.050 | CAI0 | 560.550-562.383 |
| c8 | 16.050-17.067 | CAI0 audio, **V2 slot 1** | 562.683-563.700 |
| c9 | 17.067-19.033 | CAI0 audio, **V2 slot 2** | 564.317-566.283 |
| c10 | 19.033-20.850 | Katherine | 24.890-26.707 |
| c11 | 20.850-22.383 | Katherine | 27.390-28.923 |
| c12 | 22.383-24.100 | Katherine | 40.130-41.847 |
| c13 | 24.100-25.717 | O2 London | 18.607-20.223 |
| c14 | 25.717-30.533 | O2 | 40.600-45.417 (child cover must survive) |
| c15 | 30.533-31.683 | O2 | 47.753-48.903 |
| c16 | 31.683-36.750 | CNN | 113.955-119.022 |

Total **36.750 s = 2205 frames.** What they removed from my 48.0 s cut: both stretches of extra talk in the hook, the quiet stretch before "action", small Paris / Katherine gaps, "Thanks, and" before "see you again", both held J-cut pictures (V2) and both subscribe placeholders (V3).

## Standing rules carried in
- AW code-built Short: no music bed, no end screen, two subtle mid SUBSCRIBE prompts (README § 12; their placeholders were deleted: re-placed clear of the concert slot and the labels, one line in the note).
- Faces never flashed out; skin organic; no children on screen in new cover shots (concert audience picks = adults).
- Zooms: one push-in per shot change, their speed curve (README § 3). Captions README § 8 + colour mix.
- Never save / export / `app.open` in their Premiere; nothing on C:; no git push.

## Catalog pass / better than the last
Done 3 Dec ~23:50: `CATALOG.md` read whole; all 79 stills + 58 motion strips looked at (labelled contact sheets `X:/Caches/mjlt/stop2/fx/`).
- **Moves that fit and are in this build (inside the AW house look, nothing new invented):** FX-42 Kin Tag idea (every voice named with the relation: PARIS / HIS DAUGHTER, KATHERINE / HIS MOTHER) · FX-41/04 idea of dating the era, kept small in the label (LONDON MARCH 2009, CNN 25 JUNE 2009) · FX-80 black beat (their dip to black into Paris, and into CNN) · FX-50 mirror idea: his own stage footage under the words about performing (the concert slots they asked for).
- **Fit but not used:** FX-37 ghost dissolve and FX-43 tape morph (they named their own transitions; a double exposure would blur two faces) · FX-41 giant year over the picture and FX-49 scanline skin on the home movies (type or skin effects on faces: their "faces organic" rule) · FX-54 / FX-26 headline cards (the real CNN anchor is stronger than a rebuilt headline).
- **Last AW Short from this kit (`caine-saw-her-on-tv`)** leans on house transitions, zoom table, twin letterbox and lower thirds; its BRIEF has no catalog section to compare with.
- **Better than the last one here:** (1) the low-res interview gets a detail-keeping upscale (Proteus + source texture + fine grain) instead of a face-AI repaint; (2) the picture follows the words: crowd view on "go into the audience", him singing on "watch him perform"; (3) head lock per camera setup across all the hook's jump cuts.
