# Before/After review kit (Onyx, built 2026-11-27)

Replaces the face-cam reaction (Affan, 11-27: no more reactions). A code-built 16:9 video: **a real breakdown of their Short (what works, what could go further, in his terms: `BREAKDOWN-LENS.md`), then our sample**. Not a pitch: the BEFORE half must teach the host something true about their own Short. He records nothing. The email that ships it is S7 in `my-businesses/onyx-email-formats.md`. Pilot: `projects/doublecoverage-masvidal-ufc-pay/review-ba/`.

## Run (jobs 2-5 = measure, a JSON, one command)
```
python presets/youtube-shorts/onyx-samples/kit/before-after/analyze_short.py <their.mp4> projects/<job>/review-ba/analysis --views N --median N --title "..."   # measured facts + 0-5 s strip

python presets/youtube-shorts/onyx-samples/kit/before-after/build_ba.py projects/<job>/review-ba/ba.json
```
Writes `projects/<job>/review-ba/<job>.review-ba.mp4`, `ba-report.json` (gains, LUFS, cue levels, timeline, every text box), and copies the mp4 to `X:\Claude Projects\Exports\` (`--no-copy` skips it). PIL + numpy + ffmpeg, no browser, ~4 min. It never plays anything.

## ba.json (all fields)
| field | meaning |
|---|---|
| `job`, `show` | folder name; the show's name for the title card ("<show>'s Short: BEFORE vs AFTER") |
| `their.video`, `their.segments` | their Short (repo-relative) and the `[start,end]` source seconds to play. A Short of 30 s or less plays whole `[[0, dur]]`; a longer one = its opening ~20 s plus the moment a pointer refers to, e.g. `[[0,20],[41,47]]` (hard cut between) |
| `their.facts` | NOT rendered: write where each pointer comes from (frame times, ASR words, view count WITH its date). A pointer with no fact here does not ship |
| `ours.video` | the FINAL sample (never re-rendered, never touched) |
| `header_lines[]` | 1-2 lines above the callouts, e.g. `["84K VIEWS ON 26 NOV", "2.4x THIS PAGE'S MEDIAN"]` (dated, from the API) |
| `pointers[]` | the breakdown callouts, 4-6: `{kind: works\|further, label, text, at}`. Shown as `WORKS · LABEL` (green check) or `GO FURTHER · LABEL` (white arrow); 3 slots that scroll up when the 4th arrives. `at` = seconds into THEIR clip as played; `
` in `text` = a forced line break; 2 lines max, 52 px. At least 2 `works`; every one true and backed in `their.facts` |
| `after_header[]` | `[{text, tone: gold\|white\|muted}]`, 2-3 lines of MEASURED editing stats over the AFTER column (e.g. `8 MOTION GRAPHICS` / `IN 39 S. THEIRS: 0` / `FACE ALONE: 4.6 S MAX`). Evidence in `ours.facts`: count the designed graphics from the sample's own `yt/spec.json` (overlay ids, DOC, SPLIT) and the face-only shot frames; never claim more |
| `tags[]` | `{text, in, out}`: 3-6 gold tags, seconds into OUR sample, each answering a `further` callout, pointing at a graphic as it plays, or naming what the episode gave ("NEW HOOK", "ONE NUMBER, $20M", "CONTEXT FROM THE EPISODE", "THE PAYOFF") |
| `end` | `label` ("Original Short"), `handle` ("@..."), `lines[]` = the host's conditions (credit, "tag @X", "link back") plus any credit. No CTA, no price, no links on screen |
| `audio` | `target_lufs` (default -15), `sfx_under_db` (default 12) |

## The look (numbers are constants at the top of `build_ba.py`)
Black, Inter Black/Bold, gold accent. **NO intro card (Affan 11-27): their Short starts at frame 0**, and a credit line (`SHOW · ORIGINAL: @handle`, `credit_parts`) sits across the TOP for the whole video until the end card. BEFORE: left phone (504x896 screen) plays their Short with its audio; the dated header and the callouts (green = works, white = go further, 52 px) rise in on the right at their `at`. The callouts clear 0.25 s BEFORE their Short ends; there is NO hold and NO gap: the transition starts the instant theirs ends and OUR Short starts 0.2 s later while the phone slides in (0.45 s, motion blur). The BEFORE phone sets back to 0.70, dims, and moves left to make room for the AFTER column: a measured editing-stats block (`after_header`) and the tags (one at a time). Transition 0.85 s: left phone scales to 0.86 and dims to 38 % (label stays BEFORE), right phone slides in with 12-sample motion blur (AFTER). Our sample plays whole; gold tags rise/riseOut in the right column. 0.6 s hold, phones out, end card 3 s. Everything 60 px inside the frame (the build aborts if any text box is not). Type is never under 48 px.

## Audio (measured, static)
Each source: ebur128 integrated LUFS, ONE static gain to the same target (never past -1 dBFS true peak; a cap is logged in the report). Only the playing phone's voice; no music. **SFX palette v2 (Affan 11-27: the first swishes were "cheap sounding and no variety")**: tonal and physical Epidemic sounds, no noise whooshes, in `sfx/` + `sfx.json`. A DIFFERENT sound per role and rotation inside a role: WORKS callouts = glass/ping, GO FURTHER callouts = card turn / fold / page, the phone = a card slide plus a soft thunk on landing, tags = lift / data blip / pop / ping (override per tag with `tags[].sfx`), a soft low hit on the title, a very quiet glass on the end card handle. 14 cues, 12 distinct sounds, no neighbouring repeat. Each cue's PEAK sits `sfx_under_db` (default 12) + a role delta (sfx.json) under that section's voice peak; each has a 3 ms fade in and a tail fade; `ba-report.json` lists sound, time and level per cue. To add variety, add a file to `sfx/`, a library entry (its `offset` = seconds to its peak) and put it in a role list.

## QC the build must pass (an Opus cold read, defects only)
A/V sync (their audio and picture, ours: xcorr 0 ms, frame match), the two sections within 0.5 LU of each other, every SFX cue 11-17 dB under its voice peak (the report), no two neighbouring cues the same sound, text inside the frame at every pointer/tag, every callout true to `their.facts` (evidence, dated numbers), at least 2 `works`, tone constructive, conditions on the end card.

## Per-job run order (jobs 2-5 were built this way, 11-27)
1. `analyze_short.py <their.mp4> projects/<job>/review-ba/analysis --views N --median N --title "..."` (cuts, loudness, whether speech runs to the last frame, the 0-5 s strip). READ the strip and an overview of their Short; count THEIR designed graphics from frames and OURS from the sample's proof sheet / 1 fps contact sheet; write each count and its evidence into `their.facts` / `ours.facts`.
2. Write `projects/<job>/review-ba/ba.json`: `job`, `show`, `fps` (the SAMPLE's native rate, e.g. `[24000,1001]`, `[25,1]`), `credit_parts` (`[[text, muted|white|gold], ...]`), `their`, `ours`, `header_lines`, `pointers`, `after_header`, `tags` (each with `sfx`), `end`. A Short over 30 s plays its opening ~20 s (plus a second segment when a callout needs it: `segments: [[0,22],[41,48]]`).
3. `python .../build_ba.py projects/<job>/review-ba/ba.json --no-copy` (it aborts if any text is outside the 60 px safe area or the callout column does not fit: shorten the text, never shrink type below 48 px).
4. `python .../qc_ba.py <ba.json>`: gap <= 0.3 s, section loudness within 0.5 LU, audio offsets, frame match, cue levels, no repeated neighbouring sound, text bounds, length. ALL PASS before anything else.
5. `python .../sheet_ba.py <ba.json>` -> `frame-sheet.jpg`; LOOK at it.
6. Copy the mp4 to `X:\Claude Projects\Exports\<job>.review-ba.mp4` (md5 equal). One Opus QC pass over the batch (defects only).
Loudness rule: both sections go to the common target (-15 LUFS); if a source cannot reach it without its true peak passing -1 dBFS, BOTH drop to what it can reach (ba-report.json `gains` says so).
