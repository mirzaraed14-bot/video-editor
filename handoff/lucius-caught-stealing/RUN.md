# RUN: Lucius Malfoy Got Caught Stealing (AW Harry Potter Short)

## ▶ STATUS: resume here
- **15 Dec 2026 ~18:15, v3 DELIVERED (Exports + outputs only, v2 kept): hair-edge fix in the Colour Isolate (hub defect: magenta fringe on the hair + dark cut-out halo, 25.6-27.5 s).** `outputs/Lucius Malfoy Got Caught Stealing v3.mov` sha256 `85f3c3232597bc1cbd83fa6efdff1fd9a1dcf02a6afbadca75d190c29f603ba0` at outputs and `X:\Claude Projects\Exports\`; 1944 frames, audio md5 identical to v1/v2, -14.1 LUFS / -1.6 dBFS. Only frames 1500-1699 re-rendered (`full/finish_win_step.sh v3`, one gpu.lock hold, 200 frames, pipefail) and spliced into the v2 finish pass (`full/mux_win_step.sh v3`); the engine fix is `_iso_edge` in `full/finish.py` (v2 engine kept as `finish_v2.py`): matte erode 1 px + (m-.40)/.35 ramp, hue-targeted despill of wall pink on the hair/skin edge (inner 0-32 px, outer 0-8 px, rotated toward the hair's hue 16 deg, -30 % sat, -25 % value), halo eased 85 % toward the local wall luma, all scaled by the layer's own drain factor so it fades as colour floods back. aw_layers untouched. Flood-back frames (1662, 1676) and the ears (1580) checked. Final Renders stays EMPTY for Lucius (hub). Open for Affan unchanged (guard line, labels, puppy cutaway, caption overhang).
- **15 Dec 2026 17:40, the full edit v2 is DELIVERED to Exports ONLY and gated; waiting for Affan's review.** Final Renders gets nothing until his call on the open items below (hub rule). Premiere stayed READ-ONLY (nothing saved/exported, his playhead and active sequence untouched). Built as code on HIS 32.40 s cut (`full/cut.json`, notes in `REVIEW1.md`).
  - **Final:** `outputs/Lucius Malfoy Got Caught Stealing v2.mov` (1080x1920, 60 fps, 1944 frames, 32.400 s, h264 crf 8 + pcm_s24le), copy in `X:\Claude Projects\Exports\`. sha256 `e49fd529fc44f593d31d9a6230a55bb1ae05b98b0ed73b0f7c2972744ae481aa` at both paths. Audio md5 `3a2c463ea905e367d40e3dbe3d13dee0` = identical to v1. v1 (`...v1.mov`, base kit only, sha256 `c474a592...`) stays in Exports as the fallback; its Final Renders copy was removed 15 Dec (open items).
  - **v2 = v1 + three layers from the style session (aw-style-upgrade, 15 Dec):** (1) **Colour Isolate** (`aw_layers.isolate`, 5 Dec demo reel only, not yet through a delivered review): wall drains to grey on "Deeply humiliating" (25.25 s), colour floods back out of him on "Big mistake" (27.543 s); matte `full/matte_iso.mkv` from stage A, zoomed with the picture. (2) **E17b light leak** (Speed v4, passed): Isaacs into the gold coins at 4.967 s, flare + white-out capped 0.40 + warm edge leak into the gold; I added a broad Gaussian face guard on the outgoing Isaacs picture (his face rule). Replaces the green dip there. (3) **E05 eye-line match cut** (Speed v4 + Gambon, passed): Isaacs into Felton at 28.117 s, 8 frames (`full/e05_eyes.py` -> `e05_eyes.json`, outgoing Isaacs warped from his unzoomed frame). Replaces the cyan blur there. NOT used: Memory Lens (cheap AF), E07 (no beat: the only lead-in before an overlay is a 0.58 s Isaacs beat), Hidden Answer, Photo Depth.
  - **Matte edge fix (my own check at 100 %):** the first v2 render showed a thin pink rim round his ears/jaw on the isolate; the wrapper in `full/finish.py` now erodes the zoomed matte 3 px and steepens it ((m-.45)/.30), `aw_layers` untouched; the rim render was discarded, the delivered v2 is the corrected one. Real-speed clips of the three moves (with the A1 audio): `outputs/moves/` and `X:\\Claude Projects\\Exports\\Lucius v2 moves\\`. The Colour Isolate has no sound cue (none in the demo spec).
  - **Engine files:** `full/finish.py` (v2; `finish_v1.py` = the v1 engine), `full/build.py` (timeline source: transitions `leak`/`e05`, `isolate` key), `full/finish_step.sh` (the GPU step: finish only, pipefail, frame count check, >= 8 GB free commit), `full/mux_step.sh` (CPU: pills + mix), `full/deliver.sh` (Exports only unless `DELIVER_FINAL=1`).
  - **Gates (all PASS unless noted):** every voice clip vs its source file lag 0.0-0.1 ms (limit 16.7 ms); 65 captions start median 5 ms / worst 51 ms after the word, none over 0.1 s; caption table (wav2vec2 + energy rise) none failing on both measures, 5 flagged where the measures disagree (BLEW IT, EVERYTHING WAS, I TOOK NOTHING, STEAL AS MANY, I HAVEN'T STOLEN: within 0.11 s of one measure); lip sync PASS on Isaacs/Felton/Rory (one frame); mix -14.1 LUFS, -1.6 dBFS, LRA 6.5, no music; nb_frames 1944 of 1944 at finish, mux and final. YAVG stray-frame scan flags ONE frame, 297 (4.95 s): by design, the light leak's last outgoing frame (luma 131 at the peak, 111 on the gold frame 298), E17b's hard cut out of the white-out; checked on the detail frames. PSNR v1 vs v2: the frames that differ are the three windows plus the cyan blur it replaced on Felton plus x264 ripple (43-54 dB); audio identical.
  - **Source share (his A1):** Isaacs 86.8 % (3 videos, 3 speakers on camera, all HD). Over the 80 % note by the single-interview rule; comes from his own deletion of Row 7; the hub raises it with him, the cut is not changed for it.
  - **His notes, row by row:** gold coins in the letterbox, pile kept in the middle, no head tracking: done. Dogs kept; one search for a Lucius-with-a-visitor clip found nothing usable (YouTube was blocked then cleared; no pull made). Face a little lower, lips y905, captions just under: done on all three speakers. Pauses untouched. "Base style plus creative effort": v1 = base; v2 adds the three layers above.
  - **OPEN FOR AFFAN (so Exports only):** (1) **EAR CHECK** of the guard line at 19.73-20.30 s: audio supports "Hi, Jase" (about 280 ms, two syllables; large-v3 heard "hi, Jase" on the raw cut, medium.en and small.en heard "all right", per the hub); the locked text says "All right, Jase"; the caption says HI JASE, never dropped. (2) The Colour Isolate has not been through his review on a delivered Short. (3) Taste calls: BIG MISTAKE (27.55-28.28) and A FORTUNE (30.18-30.95) hold on screen for about 10 and 8 frames over the next speaker (captions end where the next one starts, as in v1);  JASON ISAACS / LUCIUS MALFOY label under the 0-2 s hook; white TOM FELTON label on the cream cardigan; puppy cutaway 12.8-13.95 s (shoe top-left, puppies low: source content); the 0.58 s Isaacs beat between the Snape and gold covers opens from black (about 8 dark frames, house fade) and now also carries the leak.
  - Tool notes sent to the hub (rdt=0 Topaz, memory-starved retries, gpu.lock no FIFO, mezz round-near frame rule, and from v2: the Paris engine port of isolate / E05 / E17b).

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
