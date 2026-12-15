# RUN: Lucius Malfoy Got Caught Stealing (AW Harry Potter Short)

## ▶ STATUS: resume here
- **14 Dec 2026 19:52:** the raw cut is in Premiere. **Waiting for Affan's go. Write nothing to the sequence without it.**
  - Project `ABW12.prproj`, sequence and bin `Lucius Malfoy Got Caught Stealing - raw cut` (1080x1920, 60 fps, 48 kHz).
  - 36.28 s (2177 frames). V1/A1 = 11 clips, V2 = 4 film cutaways, 31 markers.
  - Read-back PASS (`premiere/READBACK.md`). NOT saved, nothing exported. His active sequence and playhead were restored (ticks identical).
- **Next (only on his go):** the full edit.
- **Full-edit notes:**
  - Reframe the newspaper cover: the fill crop cuts the headline. Film cutaways get the AW blur letterbox.
  - Head lock at the row 1 to 2 join (visible jump cut, same wide shot).
  - Levels: run the voice chain. Rows 1 and 5 are peak-limited at -20.5 LUFS here.
  - BuzzFeed wide-shot crops are softer than the close ones but usable (face 149 px in source, 265 px on screen); close shots hold up (`proof/sharpness_wide_vs_close.jpg`).
  - Captions follow his ear on "All right, Jase", "Well" and "they'll".

## Format
Short, 9:16. AW Shorts system (`presets/youtube-shorts/abundance-wisdom/`, SOP.md, SESSION-START.md). Lane: Premiere.

## Raw cut record (14 Dec 2026, Sonnet build session)
| row | who | timeline s | source file s (mezz = file time) | level: gain / LUFS |
|---|---|---|---|---|
| 1 hook | Isaacs | 0.000-1.833 | IS 40.233-42.067 | +3.5 / -20.5 |
| 2 | Isaacs | 1.833-4.500 | IS 3.750-5.317 + 6.600-7.700 | +12.4 / -17.2 |
| 3 | Isaacs | 4.500-10.567 | IS 15.533-21.600 | +7.7 / -18.8 |
| 4 | Isaacs | 10.567-18.267 | IS 21.600-22.967 + 23.817-30.150 | +10.7 / -18.7 |
| 5 | Isaacs | 18.267-25.650 | IS 34.683-42.067 | +3.5 / -20.5 |
| 6 | Isaacs | 25.650-29.217 | IS 43.233-46.800 | +10.2 / -18.2 |
| 7 | Isaacs | 29.217-32.000 | IS 46.800-49.583 | +6.7 / -17.1 |
| 8 | Felton | 32.000-34.700 | FT 42.600-45.300 | -1.3 / -17.0 |
| 9 end | Wilmot | 34.700-36.283 | AP 46.367-47.950 | +13.5 / -17.0 |

Cutaways (V2): Lucius close-up 0.00-0.95 (LUC 30.20), Snape turning 3.40-4.50 (SNP mezz 4.0), Gringotts gold 5.08-7.13 (GLD mezz 5.0, keyed), Snape with the Evening Prophet 10.45-14.35 (SNP mezz 5.47; covers the row 4 join).

- **Sources:** `seq_src/lcs_*_v1.mov`. Speaker files stay 1920x1080 at 60 fps (not 1080x1920), so the crop stays editable in Premiere (Scale 177.78 + face-keyed Position). SNP mezz second 0 = source 366.0; GLD = 540.0.
- **One YouTube pull:** `dl/8VhxLw7h7dU.mp4` through `pace.sh`. No bot page or 429; one yt-dlp "n challenge solving failed" warning.
- **Word re-read** (large-v3 on the placed audio of each row, `asr/p_r*`): every row returns its words with no piece of a neighbour word. It hears "hi, Jase" (locked text: "All right, Jase"), "a Daily Prophet" in row 5 ("the"), and no "Well" in row 4. "They'll" has very low confidence.
- **Edges** (`proof/EDGES.md`): above the 3 dB rule, no real pause there: rows 1 and 5 out, row 2 in / join / out, row 3 in, row 4 join / out, row 7 out. EAR CHECK markers on the ones that matter.
- **Lip sync:** IS and FT in sync (mouth strips). AP picture leads by about 1 frame at two consonants (`proof/lip_ap_bursts.jpg`); left as is.
- **Source share:** IS 88.2 %, FT 7.4 %, AP 4.4 %. 3 videos, 3 voices; over the 80 % line, which is a note.
- **Levels:** gain capped at -1.8 dBFS peak (`proof/LOUDNESS.md`). Gain steps at continuous splits: row 3 to 4 +3.0 dB, row 6 to 7 -3.5 dB.
- **Minors:** Wilmot (official AP press footage, no age on screen). A sliver of the other new-cast boy's trouser leg shows bottom right in row 9.
- **Proof:** `proof/rows_first_last.jpg`, `changes_composite.jpg`, `row4_newspaper_cover.jpg`, `timeline_every_1p5s.jpg`, `frame1_lucius_100pct.png`, `luc_pick_first_last.jpg`.
- **Scripts:** `analysis/plan_cut.py` -> `premiere/build_place.py` -> `premiere/run_window.py --run-new` -> `premiere/verify_readback.py`. Never re-run `--run-new` over the existing sequence.

- **Sequence route:** made from a helper clip (V3/A3), NOT cloned from the empty `Sequence 02`, which is untouched. Verified: size, fps, display, 48 kHz, PAR.
- **Position keys:** linear interpolation was set by script but is not read back.
- **Proofs** are rendered from the plan values the read-back confirmed, not grabbed from Premiere.
- **Row 2 pan:** the crop moves about 155 px in 0.3 s as he leans (timeline 2.1-2.4 s).

## Skipped, and why
No zooms, grade, captions, labels, SFX, music, Topaz or export: raw cut only (BUILD-BRIEF).

## Research
`research/aw-hp-series-2026-12-10/` (v8, sources, ASR, frames), `research/aw-hp-2026-12-14/` (API and Instagram checks).
