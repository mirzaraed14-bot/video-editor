# RUN: hp-literally-the-trio (AW Short, "They're Literally Harry, Ron, Hermione 🥹")

Brief: `BUILD-BRIEF.md` (5 locked rows, approved "Yes, build it", 2026-12-17T12:25:30Z). Shared rules: `research/aw-mj-2026-12-14/BUILD-COMMON.md` (brief wins).
Started by aw-hp15 (`local_28d301a3-67ef-484a-bf75-32b114c1db10`). Hub: `local_3ae3a4cf-7107-4cdf-a50e-e1b313072860`.

## ▶ STATUS: resume here (18 Dec ~07:15) v2 DONE AND PLACED: only the hub report / his review is left
Master outputs/hp-literally-the-trio.v2.mov (2164 fr, 36.067 s, sha 8a8650fa6faa9567, -14.0 LUFS / -1.6 dBTP; copy in X:\Claude Projects\Exports\;
phone outputs/hp-literally-the-trio.v2.phone.mp4 21.9 MB) is in ABW12 as the NEW sequence "They're Literally Harry, Ron, Hermione - full edit v2"
(V1+A1, 1080x1920 60 fps; his active sequence "GTA 54 - Is GTA 6 Dead" restored, playhead ticks identical). The first sequence "... full edit"
(no v2) holds the v1 master with torn frames: Affan may delete it. QA: qa.py PASS (21 dialogue pieces 0/-1 sample, captions median .050 max .093 s),
gate_tables: letterbox rows fail only because the trailer shots are dark; joints flags are pose changes (head box centre measured on the rendered
frames steady within 20 px, eyes y within 8). Fixed on the way: wrong face tracked (guard_x vs content_x), stray frame at 26.9, 13 head jumps,
55 torn flow in-betweens (build/fix_tears.py, analysis/tear.py; S03 S04 S16 are fast head motion, untouched). Nothing to Final Renders.

## ▶ STATUS: resume here (18 Dec ~06:30) v2 RENDERING (torn in-between frames replaced)
build/fix_tears.py swapped 116 torn flow frames in renders/stageA.mov (raw kept: stageA_raw.mov; list build/tears.json). Running:
`STEPS="topaz taps" OUT=hp-literally-the-trio.v2.mov bash build/chain.sh` (logs/chain4.log) -> outputs/...v2.mov. Then: check frames 2,36,256,707,1885;
build/qa.py + gate_tables.py; phone + Exports copy; `AW_NAME="They're Literally Harry, Ron, Hermione - full edit v2" python -I premiere/fe_place.py <v2>`
(check the bin/sequence with premiere/fe_check*.js if the bridge says "not running"); report to the hub.

## ▶ STATUS: resume here (18 Dec ~06:05) PLACED; fixing torn in-between frames before the hub report
Master outputs/hp-literally-the-trio.mov (2164 fr, sha f4fbc40a45344e7f; Exports copy + outputs/*.phone.mp4 21.8 MB) is in ABW12 as a NEW sequence
"They're Literally Harry, Ron, Hermione - full edit" (bin of the same name; verified V1+A1 0-36.067; his active sequence and playhead unchanged;
the bridge said "not running" while the import had in fact finished). QA: qa.py PASS; gate_tables: letterbox rows fail on dark trailer footage.
FOUND AFTER: stage A flow in-betweens tear the white shirt in the sofa wide shots (frames 2, 34-38, 1885; analysis/ghost.py). Test running:
build/test_ghost.sh (INB_BLEND empty) -> proof/final/ghost_test.jpg. Then: fix, re-render the affected ranges only, re-QA, replace the sequence
with a "v2" one (same guards), report to hub.

## ▶ STATUS: resume here (18 Dec ~04:40) FULL EDIT RENDERING
Full-edit go from his Tella notes (BRIEF.md § 2). Built: build/make_timeline.py (live cut, 2164 frames), renders/dialogue.wav, renders/mix.wav
(-14.0 LUFS), captions/ (70), HBO inserts src/H1-H3b.mov, track.json; framing sheets checked (proof/stagea_sheet.jpg, inserts_sheet.jpg).
Running: `bash build/chain.sh` (stage A -> caption pass -> Topaz -> match-cut eyes -> stills; logs/chain.log). Next: check proof/finish_stills.jpg ->
`bash ../../lanes/chat-only/gpuq.sh hpt-finish bash build/run_gpu.sh finish` -> build/export_cta.py -> outputs/hp-literally-the-trio.mov ->
build/qa.py + gate_tables.py -> phone copy < 30 MiB -> copy to X:\Claude Projects\Exports\ -> `python -I premiere/fe_place.py <master>` (NEW
sequence; it refuses if he is at the PC or in our sequences) -> report to hub. Premiere: never save, never move his playhead, hold premiere.lock.

## ▶ STATUS: resume here (17 Dec 2026 ~20:20, RAW CUT DONE AND REPORTED: waiting for Affan's creative direction)
Re-transcription of the timeline sound (`asr/mix.txt`): all five rows present, nothing extra, ends on "three.". Two words to
hear: 12.98 s "Harry Potter (World?)" (both ASR passes, p 0.18); 56.98 s "You're Ron!" (this pass heard "wrong").
Nothing further until he sends the full-edit direction. Head tracking starts only then.
**HOLD (hub, 17 Dec, gate PASS): no writes to the sequence without the hub.** Hub's notes: row 3 is soft but reads; the
4-frame picture delay is for Affan to check by eye.
**Sequence "They're Literally Harry, Ron, Hermione - raw cut"** (ABW12, bin of the same name, 60.300 s, 15 pieces, 18 markers), UNSAVED.
His active sequence ("Dorka last Pup Cup - raw cut") and playhead restored, ticks identical; "Sequence 02" untouched. `premiere/READBACK.md`:
no mismatches. (Readback `out` = in + length + 0.25 on every clip: the kit's handle, stale after the `.end` trim; timeline ends are right.)
Rows: 1 0.00-13.88, 2 13.88-18.47, 3 18.47-28.08, 4 28.08-44.72, 5 44.72-60.30. LUFS per row -17.05 / -16.74 / -17.03 / -16.95 / -17.01,
peak -1.80 dBFS, no silence >= 0.6 s. Source share: Fallon 84.1 %, Hugo 15.9 %. Flash check 0.
Do not re-run `run_window.py --run` (the sequence exists).

**Steps (one stream at a time):**
1. `bash projects/hp-literally-the-trio/analysis/pull.sh fallon`, then `... hugo` (background; pace.sh 180 s FIFO; stops and flags on a bot page).
2. Probe both files: `ffprobe` streams + start_time; first audio packet pts vs dts (the mezz script prints it).
3. `bash analysis/make_mezz.sh` -> `src/fallon_m.mov`, `src/hugo_m.mov`.
4. Word pass: wait for >= 2.5 GB free RAM and >= 5 GB commit headroom; `python -I analysis/slices.py` prints the args; then
   `bash projects/_onyx-batch2-2026-10/lock.sh gpu "$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe" -I analysis/asr_read.py <args>`.
   Edges: `analysis/env.py` (and `tail.py` for a tight end: row 5 "three.", row 4 "part."). Edges only from this pass.
5. Picture: contact sheets per row window (`analysis/sheet.py`), shot cuts per row (`analysis/flash_check.py`-style scene detect), faces (`analysis/faces.py`),
   anchor test (`analysis/anchor.py`, vs Prince ABC panels), lip sync per section (`analysis/lipsync2.py`, mediapipe 0.10.21, py 3.11).
   Row 3 picture is a note only; any OTHER row clearly below the anchor test = one message, stop before Premiere.
6. Write `analysis/make_cutjson.py` (rows, static framing, markers) -> `plan_cut.py` -> `level.py` (bakes `*_v1.mov`) -> `premiere/run_window.py --run`
   (clones ABW12 "Sequence 02"; `--run-new` uses `src/hpt_helper_1080x1920_60.mov` if the project has none). Takes `premiere.lock`; records and restores his active sequence + playhead; no save.
7. `analysis/verify.py`, `source_share.py premiere/readback.tsv`, re-transcribe the read-back audio, `flash_check.py`, LUFS per source.
8. Report to Affan (starts "Affan,") and to the hub: text sequence first, word for word as placed, then every difference from the brief.

## Planned rows (BEFORE measuring; brief's times ±1-2 s)
Mezz time = source time - 15.0 (Fallon) or - 108.0 (Hugo), nominal. JSON: `analysis/rows_plan.json`.

| Row | Who | Source s | Mezz s | Words |
|---|---|---|---|---|
| 1a HOOK | Dominic | Fallon 18.5-20.8 | 3.5-5.8 | "I went to the Harry Potter tour in London" |
| 1b | Dominic | Fallon 32.3-44.0 | 17.3-29.0 | "And I remember the day ... when I was like five." |
| 2 | Fallon, Dominic | Fallon 71.4-76.6 | 56.4-61.6 | "Now you are Harry Potter. That's got to feel cool." / "Yeah. It's weird, man." |
| 3 | Hugo, Dominic | Hugo 112.8-121.8 | 4.8-13.8 | "Who told you you're going to be Harry Potter?" / "I was with my dad ... I was a bit shocked." |
| 4 | Fallon, Arabella | Fallon 106.0-122.6 | 91.0-107.6 | "Where were you when you found out?" / "Well, my mum and I ... I actually got the part." |
| 5 END | Alastair, Fallon | Fallon 206.6-222.8 | 191.6-207.8 | "I started reading the books ... halfway through book three." ends on "three." |

Out on purpose (brief): "And then" before row 1; the tour description and "What was the tour?"; the snitch photo and home video
of Dominic at five (0:46-1:08); "Wow. Baby." before row 2; "Arabella..." after it; "And so I was sort of sitting there" after row 4;
"And then, um," before row 5; Fallon's "Oh, my God. You're in for a treat." after "three."; the optional audition tape.

## Framing and picture decisions
- 9:16, 1080x1920, Scale 177.78, **one static Position per piece** (Affan 15 Dec: no tracked or pan keys on a raw cut; this overrides the brief's
  "Position keyed on the tracked face"). Where Fallon's camera switches shot or speaker inside a row, the row is split into pieces at the picture
  cut: A1 stays one unbroken take (`cont` pieces, no fade at the join).
- Row 3: frame Dominic's face; raise the frame only if it keeps his face whole and centred and drops the Portuguese subtitles. Never aim at the Hugo
  Gloss logo. Last ~1.3 s is Hugo's HBO-footage cutaway (kept, listed). Anchor result reported, never a stop.

## Markers planned
- One per row (number + words); LOW labels (top y1260-1280): row 1 after 3 s "DOMINIC McLAUGHLIN, HBO'S NEW HARRY", row 4 "ARABELLA STANTON,
  HBO'S NEW HERMIONE", row 5 "ALASTAIR STOUT, HBO'S NEW RON". Hugo not labelled.
- Two SUBSCRIBE slots of 2.8 s (about row 2/3 and row 4), outside the first 5 s and outside row 5.
- JUMP CUT: 1a→1b, row 3 ("you're like," out), row 5 in ("And then, um," out), and every row join. EAR CHECK: 1 in ("I"), 1a out ("London"), 1b out ("five."),
  3 Hugo in ("Who"), 3 Dom in ("I was"), 3 out ("shocked."), 4 out ("part."), 5 in ("I started"), 5 out ("three.").
- BEEP marker on any unbleeped swear; flag any child besides the three cast.

## Cost
- Quoted: about 1.5 % of the week (~$33) for the whole raw cut. No research, no helpers, no advisor calls (SESSION-START's cost rule).
- Used so far: orientation and set-up only.

## Differences from the brief
- One static Position per piece, not Position keyed on the tracked face (Affan 15 Dec rule for raw cuts).
- Row 2a: the wide shot is framed on Dominic (213 %, top anchored, centre x 985), not on Fallon: Fallon's side shows the
  snitch photo (held up at 71.4 s source, then propped on the desk). With this framing the photo is never on screen.
- Row 3 framed at 213 %, top anchored: drops the Portuguese subtitles (and the HUGO GLOSS logo falls outside). Picture:
  Hugo close-up, then the wide on Dominic, then about 2.1 s of HBO series cutaway (brief said ~1.3 s).
- Row 5d: the source cuts to Fallon at his desk for "You're Ron!"; framed on Fallon.
- Picture delayed 4 frames against sound in both mezzanines: the section pulls read picture-ahead (lip proxy +80..+110 ms,
  lip-closure frames 90-130 ms). After: +50 ms (Fallon) / 0 ms (Hugo); approved AW Shorts read +30..+70 on the same
  proxy. Not confirmed by eye or ear.
- Words: the ASR heard "Harry Potter World" where the approved text has "Harry Potter" (1b), and "you you were" /
  "you're going to be" in the two reads of Hugo's question. Text kept as approved.
