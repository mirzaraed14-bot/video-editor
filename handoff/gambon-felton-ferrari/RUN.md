# RUN: Dumbledore Saved Draco's Worst Take (gambon-felton-ferrari), AW Short

## ▶ STATUS: resume here (8 Dec 2026, ~17:00 PKT). REVIEW v2 DELIVERED = the one to watch (his go; brief `BRIEF-STOP2.md`).
- **Title + tags (his ask, "title and tags for yt"):** `TITLE-AND-TAGS.md`. Pick "Dumbledore Saved Draco's Worst Take 🥹" (5 words,
  35 chars), 5 alternates, 18 tags, 3 hashtags. No new YouTube calls. Nothing posted.
- **IN FINAL RENDERS (his word, typed here 8 Dec: "put in final renders"):** review v2 copied unchanged as
  `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\Dumbledore Saved Draco's Worst Take.mov`, sha256 3a080b29...2055 =
  `outputs/...review v2.mov` (`logs/deliver_final_renders.log`). His split-layout question stays open: a stacked version would be a v3.
- **Hub gate on v2: PASS (all 5 items, hub re-measured).** The tool bugs are in `lanes/chat-only/lab-notes.md` § 2026-12-08. For later
  pulls, keep every YouTube section at 2:00 or less (`zfN8FVA3yvc` 8:00-10:31 ran 151 s). On his notes: edit the source, re-render only the
  touched chunks, deliver v3 to Exports, and send it to the hub for the gate. In anything he reads, say "the raw cut" / "the full edit",
  never the stage labels.
- **v2:** `outputs/Dumbledore Saved Draco - review v2.mov` + `X:\Claude Projects\Exports\` copy, sha256 3a080b29...2055 on both
  (`logs/deliver_v2.log`). Same picture as v1 (`renders/finish.mp4`); the mix is `renders/mix_v2.wav` (`logs/mix_v2.log`).
- **v1 -> v2:** the Dumbledore cover entrance at 18.017 was the one picture entrance with no sound. `make_timeline.py` `sfx_extra` now
  carries cm_wind at -21 dB there, so every v1 swish keeps its sound. The timeline diff is `sfx_extra` only, and pieces/centers/picks are
  byte-identical (v1 copies in `build/_v1_snap/`). The mix diff is confined to 17.51-19.13 s, the static gain is unchanged (+4.00 dB), and
  `renders/fx_sfx.wav` is still valid.
- **QA v2 PASS** (`logs/qa_v2.log`, `proof/qa_v2/`): identical to v1 except the delivered-vs-mix correlation around 18.0 (the new sound).
- **Checked before hand-off** (`proof/qa_v1/check/`):
  - the beat-drop exposure blur (frames 2512-2563);
  - "DEAR BOY" quoted and greying in;
  - "playing again?" is right (4 ASR passes, SEQUENCE.md);
  - Felton's skin after the grade (one frame: R/G 1.42 -> 1.53, face-zone clip 0.2 % -> 1.5 %), disclosed, not changed;
  - a split still for him.

## (superseded) STATUS (8 Dec 2026, evening PKT). Review v1 delivered.
- **Review copy:** `outputs/Dumbledore Saved Draco - review v1.mov` and `X:\Claude Projects\Exports\Dumbledore Saved Draco - review v1.mov`,
  sha256 1ad03de9...0b4b on both (`logs/deliver_v1.log`). 1080x1920, 60 fps, 2919 frames, 48.650 s, PCM 24-bit, -14.1 LUFS, -1.6 dBTP.
  NOT in Final Renders, nothing written to his Premiere (read-only, his sequence + playhead unchanged).
- **QA PASS** (`logs/qa_v1.log`, sheets `proof/qa_v1/`): all 28 dialogue pieces +0/-1 samples, delivered audio = mix +0, 79 captions median
  0.051 s / max 0.100 s off the words, near-black only in the three purple dips (f 652-655, 1006-1010, 1728-1735), no 1-frame spikes.
- **Effects in this copy (both his 7 Dec picks):** E03b take counter TAKE 1/2/3 (8.25-10.85, over Felton's "bumbled my way through the first
  three attempts"), E05 eye-line match cut Draco -> Gambon at 43.150 (his "transition into this"). Both live in `build/fx/render_gff.py`
  and come out by dropping them from `build/layers.json` + a finish re-render.
- **Gambon's Ross skin** toned down (pre-grade `SAT_LEVEL['GR'] 0.70`, `TINT['GR']`, variant B of `proof/stop2/grade/gr_variants.jpg`);
  pre-fix finish kept as `renders/finish_pregr.mp4`.
- **Open for him (hand-off line 1):** split layout (built side by side with a white line; stacked = `gff_split_n1_v2.mov` + timeline swap);
  N3 = Gambon alone (no Felton + Gambon BTS exists in the pulls); N2 slowed to 0.415x with flow to fill his slot; room tone drops ~9 dB at
  40.917 (his cut); the hook is also Gambon's line but carries no quote marks; E07 / E17b offered, not used.
- **Next:** nothing until he reviews. A change = edit the source (`make_timeline.py`, `captions/captions.txt`, `build/fx/render_gff.py`),
  re-render only the touched chunks (`win/finish_chunks.sh`), re-mix if audio moved, `build/export_cta.py`, `build/qa.py`, deliver as v2.

## (superseded) STATUS (8 Dec 2026, ~16:00 PKT). THE FULL EDIT IS RENDERING (his go; brief `BRIEF-STOP2.md`).
- **His timeline re-read 15:58 (read-only, his active sequence + playhead unchanged): identical to 15:17** (`premiere/readback_1517.tsv`).
- **Built:** `build/make_timeline.py` (30 shots, 48.650 s, 2919 frames at 60), `renders/dialogue.wav` (his clip Levels, 15 ms joints),
  captions (`captions/captions.txt`, 79), the N1 split `seq_src/gff_split_n1_v1.mov`, the N2 / N3 BTS `seq_src/gff_n2_bts_v1.mov` /
  `gff_n3_bts_v1.mov` (`build/bts_mezz.py`, `build/overlays/ovdef.json`), effects E03b + E05 (`build/fx/render_gff.py`, `build/layers.json`),
  Topaz plan (`build/topaz.py`), review-copy delivery to Exports only (`win/deliver.sh`).
- **Order from here (GPU steps via `bash build/gpu_run.sh "<what>" <log> <cmd>`):** stage A render -> Topaz (`build/topaz.py`) ->
  caption pass (`captions/capcut_pass.py renders/caps_code.mov renders/caps_capcut.mov`) -> E05 taps (`render_gff.py taps`), read the
  pupils into `build/fx/eyes_gff.json` -> fx SFX stem + mix (two passes for the static gain) -> `win/finish_chunks.sh` -> `build/export_cta.py`
  -> `build/qa.py` -> `win/deliver.sh` -> hand-off (plain words) + hub.
- **Open for his hand-off:** split layout ("white line at the bottom"); N3 = Gambon alone (no Felton + Gambon BTS exists in the pulls);
  room tone drops ~9 dB at 40.917 (his cut); E07 / E17b offered, not used.

## (superseded) STATUS (8 Dec 2026, ~15:40 PKT)
- **His go (typed here):** the Tella guide https://www.tella.com/video/harry-potter-video-editing-guide-19fg0sub + "start the build keep in
  mind the enhanced editing goals". Guide fetched (no browser, nothing played): `guide/` (transcript, words, frame sheets).
- **His timeline was read at 15:17 (read-only, his state unchanged):** `premiere/readback.tsv` (STOP 1 copy: `readback_stop1.tsv`).
  48.650 s; photo + CV1a/CV1b deleted; three face clips dragged up to V2 = his overlay slots; his music on A2 (we ship NO music).
  Clip words: `analysis/his_cut_words.md`. **Re-read and diff his timeline right before the render.**
- **His V1 has holes under the three V2 face clips:** those face clips ARE the base picture (never black). A slot whose footage is not
  found clean keeps his face and is named on line one of the hand-off.
- **Plan (advisor-checked 15:40):** catalog pass into the BRIEF -> read his "here"s at full size (split layout 34-50 s, grey span
  161-188 s, exposure cut 188-200 s) -> sourcing (disk first; YouTube only via the lock) -> redo edges / loudness / words on HIS 28 clips
  -> engine fork from `projects/speed-mj-cant-go-shopping/build/` -> render -> QA (HUB DELIVERY GATE) -> review copy, report.
- The hub's photo default is VOID (he deleted the photo). The R12 room-tone jump and the not-clean edges still go into the audio pass.


## (superseded) STATUS (8 Dec 2026, 14:20). STOP 1 (the raw cut) DELIVERED.

- **Sequence `Dumbledore Saved Draco - raw cut`**, in the bin `Gambon Felton Ferrari`, in his open ABW11. It was cloned from his `Sequence 02`
  (1080x1920, 60 fps, V3/A4, no setSettings). His `Sequence 02` was not touched: 26 clips before and after.
- **Read-back: PASS** (`premiere/READBACK.md`).
  - V1/A1: 16 spans, butt-joined.
  - V2: 5 film covers plus the Gambon still.
  - V3+ and A2+: empty.
  - 54 markers.
- **His state, restored and proved in both windows.** His active sequence `HP Trio Almost Quit - raw cut` and his playhead (ticks 5198860800000) read back identical.
- **Project UNSAVED.** This job never saved, exported or used `app.open`. ABW11 is open from the deep auto-save path, so his Ctrl+S writes there.
- **Hub check PASSED (14:25 PKT):** read-back, his restored state, the covers sheet and the split proof. ABW11.prproj was last written at 01:14, so this job never saved it.
- **STOP 2 defaults from the hub** (only once Affan says go):
  - The Gambon still is grainy at 100 %. Show it as a portrait box over a blurred copy, not a full 9:16 fill (memory feedback-sourced-stills-must-be-hq). No AI upscale on his face.
  - The 7 edges that aren't clean and the R12 +10.6 dB room-tone jump go into STOP 2's audio pass.
- **Next:** nothing, until Affan says go. STOP 2 adds captions, labels, cards, grade, head lock, SFX and CTA, and is a new pass on his word.
- **To resume:**
  - `python -I premiere/run_window.py --readback` re-reads the sequence by name, in a short lock window.
  - Never re-run `--run`: it refuses because the sequence exists.

## The two Premiere windows (log: `premiere/run_window.log`, `logs/run_window_*.out`)

1. **14:17:53-14:18:08.** The clone and the empty sequence were made. `place.jsx` never reached Premiere: the bridge takes the script on the
   command line, and a 30 K script hits the Windows 32,767-character cap (WinError 206). Nothing was placed, and his state was restored.
2. **14:19:33-14:19:52.** `run_window.py --place` placed into the empty sequence. The 54 markers went in a separate call
   (`marks_00.jsx`). `pp.py` now refuses any script whose command line would exceed 32,000 characters. This tool bug is reported to the hub with this STOP 1 report.

## The cut, as placed (true source seconds; the mezzanines run on the true time base)

| id | row | speaker | src | placed in-out (true s) | timeline | length | research length | delta | words heard after placement (medium.en) | LUFS raw / after | edge in | edge out |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 1 | FELTON (as Gambon) | A228 | 239.570-243.136 | 0.000-3.567 | 3.567 | 3.46 | +0.11 | Do you have any idea how much they pay me per day to be here? | -22.9 / -18.5 | clean | clean |
| R2 | 2 | FELTON | A120 | 139.803-142.353 | 3.567-6.117 | 2.550 | 2.46 | +0.09 | This Draco killing Dumbledore, it's her big one. | -16.3 / -17.1 | clean | NOT CLEAN (-37.6 dB vs pause -42.8) |
| R3a | 3 | FELTON | A120 | 156.520-159.653 | 6.117-9.250 | 3.133 | 3.09 | +0.04 | because everyone was there on set that day I must have | -16.4 / -17.0 | NOT CLEAN (-31.2 dB vs pause -42.3) | clean |
| R3b | 3 | FELTON | A120 | 160.320-163.453 | 9.250-12.383 | 3.133 | 3.04 | +0.09 | bumbled my way through the first three attempts. | -17.0 / -17.1 | clean | clean |
| R4 | 4 | RADCLIFFE | B | 26.350-32.533 | 12.383-18.567 | 6.183 | 6.16 | +0.02 | When I was a teenager, he could make me laugh very, very easily, making me laugh right up until the word action. | -17.6 / -17.0 | clean | HARD, 10 ms fade |
| R5 | 5 | FELTON | A0 | 21.100-26.750 | 18.567-24.217 | 5.650 | 5.62 | +0.03 | Just before action, Sir Michael Gamble would whisper in your ear, like, who am I playing against? | -21.8 / -18.1 | clean | clean |
| R6 | 6 | FELTON | A120 | 178.253-181.970 | 24.217-27.933 | 3.717 | 3.60 | +0.12 | He asked for a tea break, which no one says no to Sir Michael Gammon. | -18.3 / -17.1 | clean | clean |
| R7 | 7 | FELTON | A120 | 200.653-203.987 | 27.933-31.267 | 3.333 | 3.34 | -0.01 | I went out and just apologized profusely. I said, I'm sorry, sir | -20.8 / -17.0 | HARD, 10 ms fade | clean |
| R8 | 8 | FELTON | A120 | 209.787-212.737 | 31.267-34.217 | 2.950 | 2.95 | -0.00 | He'd stare at me as if he was pissed off. | -19.9 / -17.0 | clean | clean |
| R9 | 9 | FELTON | A228 | 228.970-231.570 | 34.217-36.817 | 2.600 | 2.55 | +0.05 | He offers you a cigarette breath of fresh air | -20.6 / -17.1 | NOT CLEAN (-27.4 dB vs pause -43.4) | NOT CLEAN (-30.9 dB vs pause -43.4) |
| R10 | 10 | FELTON | A228 | 236.303-238.036 | 36.817-38.550 | 1.733 | 1.71 | +0.02 | And then says, dear boy. | -19.1 / -17.1 | NOT CLEAN (-37.0 dB vs pause -43.2) | clean |
| R11 | 11 | FELTON (as Gambon) | A228 | 244.153-248.953 | 38.550-43.350 | 4.800 | 4.79 | +0.01 | If you keep effing it up at this rate tomorrow, I'll have a new Ferrari | -21.4 / -17.2 | clean | clean |
| R12 | 12 | FELTON | A228 | 261.553-263.736 | 43.350-45.533 | 2.183 | 2.16 | +0.02 | Just relax, man. Have some fun. | -29.6 / -19.0 | NOT CLEAN (-33.9 dB vs pause -45.4) | clean |
| R13 | 13 | FELTON | A228 | 264.136-266.370 | 45.533-47.767 | 2.233 | 2.09 | +0.14 | And next take, that's the one they used. | -17.4 / -17.1 | clean | clean |
| R14 | 14 | GAMBON | C | 196.487-198.170 | 47.767-49.450 | 1.683 | 1.70 | -0.02 | I think I was seven years on those. | -22.6 / -17.1 | HARD, 10 ms fade | clean |
| R15 | 15 | GAMBON | C | 200.353-204.587 | 49.450-53.683 | 4.233 | 4.17 | +0.06 | And they've been the greatest years of my acting life. They've been fantastic. | -24.4 / -19.7 | clean | NOT CLEAN (-49.1 dB vs pause -56.7) |

**Total: 53.683 s** against the research plan's 52.89 s (the research spans sum to 52.89 s). An in-point can land only on a
source frame (41.7 ms steps at 23.976, 33.4 ms at 29.97), then on the 60 fps grid. Each edge went OUTWARD to the nearest clean landing, so
no word is clipped. That gives R1 +0.11 s and R2 +0.09 s, and the edge moves below add the rest. Each row's change is in the "delta" column.

**Edges** (25 ms RMS at the cut against the nearest real pause, within 3 dB = clean; `analysis/edges_plan.json`):
- **Hard edges, each with a 10 ms fade written as Level keys:** row 4 out, row 7 in, row 14 in.
- **Not clean, and why:**
  - **R2 out** (-37.6 vs -42.8): the wide shot at 142.35 caps it, and the low tail of "one" is still sounding.
  - **R3a in** (-31.2): a dip inside running speech, with no pause to cut in.
  - **R9 in** (-27.4): low-frequency rumble.
  - **R9 out** (-30.9): "air" runs into a laugh at 231.59.
  - **R10 in** (-37.0): room noise of the wide shot.
  - **R12 in** (-33.9): the closure of the "j" in "just". An earlier in also catches the neighbouring "to".
  - **R15 out** (-49.1 vs -56.7): only 50 ms before Ross's "In".
  - Each one has an EDGE NOT CLEAN marker. R9 and R10 sit under the photo, so only their sound is exposed.
- **Edges moved from research:**
  - **R6 in** to 178.25: the breathy "H" of "He" starts about 178.27.
  - **R13 in** to 264.14 ("And" starts at 264.18). **R13 out** to 266.37, before a laugh at 266.38.
  - **R15 in** to 200.35 ("And" starts at 200.39).
  - **R3b out** +73 ms, to keep the "s" of "attempts".
  - **The row 3 joint** keeps 0.398 s of the 1.1 s hesitation: "have" ends at 159.380, "bumbled" starts at 160.445.
- **Row 5 to row 6 split.** Row 5's sound runs to 26.75 so that "again?" stays whole. Its picture switches to row 6's Felton close-up
  (A120 frame 1394) for the last 3 timeline frames. Josh (A0 frame 640, from 26.6934) never shows.
  - File: `seq_src/gff_r5split_v1.mov`. Proof: `analysis/make_split.py` (FRAME CHECK PASS, audio bit-exact).
  - The verifier checked it again from the read-back in-point.
- **The seam at A 240 s.** Rows 1 and 9-13 come from ONE continuous pull (A228). It was matched by audio against A120 before the seam
  (19.226 ms, spread 0) and A240 after it (18.509 ms, spread 0.015 ms) (`analysis/timebase.json` "pull").

**V2 covers** (picture only). The film is letterboxed (picture rows 140-939); at 243 % the bars and the MOVIECLIPS bug stay out of frame.

| cover | timeline | length | source frames shown | scale / position | note |
|---|---|---|---|---|---|
| CV1a Draco CU (F 11.72-13.17) | 8.483-9.933 | 1.450 | F 280-315 | 243 % / 1.0265,0.5000 | row 3 from "I must have"; F Draco wand up, lips still ("help." ends 11.63, "Don't" 13.29) |
| CV1b Draco CU (F 14.30-15.20) | 9.933-10.833 | 0.900 | F 342-364 | 243 % / 1.0220,0.5000 | continues CV1a across the row 3 joint; his "I" starts ~15.25 |
| CV2 Dumbledore CU (F 7.53-9.50) | 20.133-22.100 | 1.967 | F 180-227 | 243 % / 0.2998,0.5000 | row 5 on "Sir Michael Gambon would whisper in your ear"; Dumbledore silent 7.49-9.61 |
| CV3 Dumbledore stern (F 17.02-18.92) | 31.267-33.167 | 1.900 | F 407-453 | 243 % / 0.3605,0.5000 | anchored on the row 8 cut; lips still, Draco off screen |
| PHOTO Sir Michael Gambon (2013, CC BY-SA 3.0) | 34.217-38.550 | 4.333 | still | 100 % / 0.5000,0.5000 | rows 9-10 (the WIDE two-shot underneath, framed on Felton); File:Michael Gambon.jpg, IamIrishwikiuser, CC BY-SA 3.0: credit in the description |
| CV4 Draco CU (F 16.25-16.80) | 47.217-47.767 | 0.550 | F 389-402 | 243 % / 1.0130,0.5000 | anchored on the row 13 OUT; last F frame shown 402 (16.77): never frame 403 (16.81, Dumbledore) |

- **Frame checks:**
  - Every F frame shown was checked through its 9:16 window (`proof/covers_F.jpg`): Draco or Dumbledore only, no logo or promo frame,
    and the first and last frames are clean.
  - CV4: Draco's lips are closed. The film audio is at room level (-41 to -45 dB) from 16.14 (`proof/cv4_mouth_F380-403.jpg`), and frame 403
    (Dumbledore) is never shown.
  - Minors: HP cast only.
- **The F covers will look soft at 2.4x.** That is a STOP 2 item (Topaz, if Affan wants it).
- **Photo (rows 9-10):** File:Michael Gambon.jpg (Wikimedia Commons, IamIrishwikiuser, 15 June 2013, **CC BY-SA 3.0: credit in the description**).
  - It is black and white. Cropped, then Lanczos x1.25 only, with no AI upscale on a real face.
  - Under it on V1 is the wide two-shot, framed on Felton.
  - The other candidates are in `proof/gambon_photo_candidates.jpg` (`stills/wikimedia/CREDITS.md`). **Affan decides.**

## Loudness (`proof/LOUDNESS.md`)

- **Level per row:** set toward -17 LUFS, with true peak at or below -1.8 dBTP and gain capped at +15 dB.
- **Rows held short of -17 by the peak cap:** R1 -18.5, R5 -18.1, R12 -19.0, R15 -19.7 LUFS.
- **R12 needs +10.6 dB** (raw -29.6 LUFS). Its room tone sits about 10 dB above R13's at that cut.
- **C noise floor:** quietest 0.3 s near the cuts is -56.4 dB raw. Inside the R14 span it is -33.3 dB (speech fills that short span).
  The brief quoted about -39.7; that measurement was not repeated in the same way, so the mismatch stands as reported.
- **Not done at STOP 1:** no limiter, no polish. The house audio chain is a STOP 2 step.
- **How the levels were checked:** the A1 gains and the three 10 ms fades were checked only by reading back Premiere's values and keys.
  Nothing was bounced and nothing was heard.

## Words (machine-read, NOT heard by ear)

The machine read the same words before and after placement (`proof/WORDS_AFTER.md`). It differs from SEQUENCE.md in these places,
none of them an edge problem:

| row | SEQUENCE.md | machine read |
|---|---|---|
| R2 | "it's draco killing dumbledore it's a big one" | "This Draco killing Dumbledore, it's her big one." (first word at A 139.80 = tl 3.57, and "her" near tl 6.0: listen) |
| R5 | "Gambon", "again?" | "Gamble", "against?" (known artifacts: research settled on Gambon / again) |
| R6 | "Gambon" | "Gammon" |
| R9 | "a breath" | "breath" (no "a") |
| R12 | "just relax and" | "Just relax, man" |
| R15 | "really" | not read, though it is in the source at C 203.37, inside the span |

R4 ends on "action." with nothing after it. No span picks up a fragment of a neighbouring line.

## Framing

- **Crops:** every 9:16 crop is static, centred on the row's median face.
- **R5 and R6 share cx 1090**, so the split has no sideways step.
- **Face drift inside a row:**
  - R5: 960 to 1128, up to 139 source px from its cx.
  - R3b and R15: about 80 px.
  - R9: the wide shot, under the photo.
- The face stays inside the window everywhere, but R5 will want tracking or a head lock at STOP 2 (`analysis/faces.json`).

## Open gates (restated)

- Nothing has been heard by ear yet.
- The Instagram proof for this sequence is weak.
- "Seen it" risk: the Ferrari story is known.
- Length: 53.7 s, against the winner's 39 s.

## Not at STOP 1 (by the brief)

No captions, labels, cards, grade, zoom, transitions, SFX, CTA, music, Topaz or head lock. Their slots are markers:
- 3 label slots (LOW, top at about y1260-1280);
- 4 card slots;
- the photo;
- 2 CTA slots;
- 4 caption notes;
- 11 HEAD LOCK markers;
- edge and move notes;
- END.

## Cost

**Not measured per job.** The usage tool gives only the account-wide figure: **25 % of the weekly all-models limit** at 14:20 (Fable 3 %).
The memory file `reference-usage-costs.md` lists per-job costs, but has no entry for an AW raw-cut STOP 1, so there is no figure to quote.

## Time bases (`analysis/make_mezz.py`, `analysis/mezz.json`)

- The mezzanines `seq_src/gff_<key>_v1.mov` run on the true time base: file time t = true W0 + t, for picture and sound.
  - W0: A0 0, A120 120.036583, A228 228.019458, B 0, C 120.0199, F 0.
- Verified frame by frame and by audio cross-correlation (`analysis/verify_mezz.json`; lags under 0.03 ms).

## Files

- **Plan:**
  - `analysis/plan_edges.py` writes `analysis/edges_plan.json`.
  - `analysis/plan_cut.py` writes `premiere/plan.json` and `proof/LOUDNESS.md`.
  - `premiere/build_place.py` writes `place.jsx`, `marks_00.jsx` and `place_rows.json`.
- **Words** (WhisperX medium.en on the GPU, under `.asr-lock` and `gpu.lock`):
  - before placement: `asr/pre_*.words.json`;
  - after placement: `asr/post_*.words.json`;
  - comparison: `proof/WORDS_AFTER.md`.
- **Proof sheets:**
  - `proof/covers_F.jpg`;
  - `proof/rows_edges.jpg`: the first and last frame of each row, plus the frame either side. It was redrawn after the R5/R6
    framing change, and the R5 last frame and R6 first frame were checked again: same framing, no step;
  - `proof/rows_lips.jpg`: each row at its first word onset; the mouth opens on the word;
  - `proof/cv4_mouth_F380-403.jpg`;
  - `proof/gambon_photo_candidates.jpg`;
  - `proof/B_row4_cut29.53.jpg`: GQ's own punch-in at B 29.53, left as is (marker).
- **Premiere kit** (forked from `projects/neverland-wasnt-for-us/premiere/`):
  - `run_window.py`, with `--check`, `--run`, `--place` and `--readback`;
  - `place.tmpl.js` and `marks.tmpl.js`;
  - `readback.js`;
  - `verify_readback.py`, which writes `READBACK.md`.
