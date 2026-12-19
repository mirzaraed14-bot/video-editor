# RUN: mj-nobody-compares (AW Short, "Nobody Compares To MICHAEL 👑")

Brief: `BUILD-BRIEF.md` (6 locked rows, approved 16 Dec: "Yes, build it"). Shared rules: `research/aw-mj-2026-12-14/BUILD-COMMON.md`.

## ▶ STATUS: resume here (19 Dec ~09:00 PKT) — v6 DELIVERED = v5 (end-zoom) + his artifact note (Weeknd, Fallon, Usher); reported to the hub; hub decided to KEEP the blur cut (`cyan`) into the photo and will tell Affan so he can veto it
- Affan's note (hub, verbatim): "artifacts as well on weekends face and on Jimmy Fam Jimmy Fallon ... on his coat ... probably a Topaz error", then "same with usher".
  FOUND at 1:1 stage by stage (REPORT.md § v6 artifact pass): The Weeknd's blocks are in the SOURCE (423 kbps download `raw_r3.mp4`, worse after the
  r3_m/r3_v1-3 re-encodes; already in stage A; Chronos does not add them; the grade's shadow lift and Sharpen 40 make them visible), NOT Topaz. Usher's dotted denim and the
  Fallon tie/coat lattice are made by Topaz IRIS (they start at stage T). FIXED at the source: `src/r3_v7.mov` (`prep_src.py r3` re-run from r3_v1 with
  `R3_DST/R3_CRF/R3_VF`, chain in `logs/r3_v7_vf.txt`: deblock + gradfun + luma-only blur (sigma 2.2) confined to the darks + chroma blur (sigma 1.5), crf 8) wired in `make_timeline.py` 'wk';
  Iris recipe for S16/S21/S22 only (`topaz.py` `IRIS_OVERRIDE`, preblur .35 noise .55 details -.2 halo .25 blur .2 compression 1.0).
  Weeknd frame 1136 (last frame of S12) was a torn double face in every build incl. the delivered v5 (stage_a's dedup path blended across the show's own camera cut; its cut guard misses dark pictures): FIXED with `hold_src = 8.0` for S12 in `make_timeline.py`.
  Chains: `full/build/chain3g.sh` (Usher/Fallon/first Weeknd plate), `chain3h.sh` (chroma 0.9 plate, rejected), `chain3i.sh` (plate C2), `chain3j.sh` (FINAL: S12 hold: stage A S12 -> Topaz S12 -> finish chunk 1000 -> export).
  Three earlier builds were REJECTED after measuring (gradfun only: crawling dither; chroma 0.9: fainter mesh left; C2 plate with the torn frame 1136); they stay in outputs as `.v6a-gradfun-rejected.mov`, `.v6b-chroma0.9-rejected.mov`, `.v6c-frame1136-torn.mov` (each with its phone copy).
- Files: `outputs/nobody-compares-to-michael.v6.mov` = `outputs/nobody-compares-to-michael.mov` = `X:\Claude Projects\Exports\nobody-compares-to-michael.mov` (sha256 2c8d5c08...025568,
  282,061,561 B). v5 (end-zoom only) kept as `.v5.mov` (outputs + Exports, sha256 71748c4d...dd439e), v4 as `.v4.mov`. Phone copy `outputs/nobody-compares-to-michael.phone.mp4`
  (+ Exports), 26,231,264 B, sha256 d1920bd2...66b97, `full/build/phone_copy.sh`; also `.v6.phone.mp4` (same file); v5's is `.v5.phone.mp4`. Proof: `proof/artifacts/` (stages/, 1:1 old|new crops, phone_copy/, fallon/, silent 60 fps old|new clips incl. native 1:1 Weeknd crops, per-frame PSNR, joints).
- Untouched: audio md5 3dfd21ed... (decoded) = v4/v5, `renders/mix.wav` f2dea01a..., `renders/caps_capcut.mov` c27d18f4... hash-identical; 1600 untouched frames PSNR >= 45.6 dB vs v5 (median bit-identical). qa.py: only the known false positive (logs/qa10.log); motion_qa re-run (logs/motion_qa10.log).
- Decided by the hub: KEEP the blur cut (`cyan`) into the photo (v5 question answered); the 18-frame dim of Gordy is gone, the hub tells Affan. Residual / not verified: REPORT.md "Not fixed / not verified" (faint texture left in the Weeknd's darkest background; Fallon hair ~10 % softer; other dark shots not scanned for the dedup cut-guard miss).
- Old Topaz parts backed up in `full/renders/topaz_pre_art/`; `src/r3_v3.mov` (delivered Weeknd plate), `r3_v4.mov` (rejected), `r3_v6.mov` (rejected), `r3_v7.mov` (final) kept.

## (earlier status, 19 Dec ~04:30 PKT) v5 = the last-bit fix
- Affan's note (hub, verbatim): "the last bit is doesnt properly have blurmocurve zoom in the michael celebs short". Done: the stage photo
  (35.87-37.87) is now its own zoom layer with the house curve and shutter blur, Gordy's layer ends AT that cut, and the cut is the cyan
  blur cut (was `expo`). Source edits: `build/make_timeline.py` (GROUPS split at 2152, photo pivot = his lips, TT[2152] 'cyan'),
  `build/make_mj_plate.py` (zoom read from `zoom_layers.json` through finish.py's own `z_at`, same shutter sub-sampling), then
  `finish.py centers`, plate re-render, `build/chain3f.sh` (finish chunk 2000 only + export).
- Files: `outputs/nobody-compares-to-michael.v5.mov` (= `outputs/nobody-compares-to-michael.mov` = `X:\Claude Projects\Exports\nobody-compares-to-michael.mov`,
  sha256 71748c4d...dd439e), the old master kept as `.v4.mov` (outputs and Exports), phone copy `outputs/nobody-compares-to-michael.phone.mp4`
  (the old one is `.v4.phone.mp4`). Proof: `proof/last_bit/` (v4 vs v5 strips, 60 fps clips of 34.0-37.87 s, `checks_v4_vs_v5.txt`).
- Untouched: audio md5 = v4 (3dfd21ed...), `renders/caps_capcut.mov` and `renders/mix.wav` hash-identical, frames 0-1984 bit-identical.
- Gate table and open points: `REPORT.md`. `outputs/*.v1/v2/v3.mov` are superseded.
- A note changes only what it names: re-render just those shots (`full/build/chain3a-f.sh` show how).
- Engine in `full/` (code-built AW engine). Done: sources (`build/prep_src.py`), timeline 2272 frames = 37.87 s
  (`build/make_timeline.py`), head lock (`build/track.json`), captions (`captions/captions.txt`), MJ photo plate
  (`build/make_mj_plate.py`), mix + stems (`build/mix.py`, `renders/stems/`).
- **Affan, 18 Dec ~03:20, verbatim: "The **** do you mean place the premiere sequence You're editing this here not on premiere
  This is the final render". NO Premiere sequence. The code-built render IS the final.**
- First export done 04:32 (QA PASS, -14.1 LUFS). Eye check found: Kendrick label running onto Jimmy Fallon; the Weeknd
  name card left in (only "Act..." visible) + a yellow ghost of the subtitles; Bieber teal/peach split from the prep
  curves. Fixes: label 21.22-22.88, `src/r3_v3.mov`, `build/jb_lut.json`.
- Also found: one frame of Chris Brown flashing at 3.53 s (S05 `floor_src`); Bieber now gets the grade at half strength
  (`grade_mix` in make_timeline). `src/r3_v3.mov`: name card gone, subtitle lines filled from above/below.
- First export kept as `outputs/nobody-compares-to-michael.v1.mov` (compare PSNR/audio md5 against the new one).
- Fix pass 1 DONE (chain3a): S05 frame flash gone, Bieber test frame passes, stageT 2272.
- Fix pass 2 DONE (chain3c): Weeknd front shot clean, name card and subtitles gone, qa/gate_sync/motion_qa re-run,
  audio md5 = v1 (sound untouched). Bieber sound measured: bass 6.7 dB down against the voice, quiet floor 11 dB lower.
- Fix pass 3 DONE (chain3d): "is better than" came up late (aligner put "is" at 5.43, voice starts 5.28; words.json
  corrected). qa/gate_sync pass, master and phone copies made.
- Lip sync: every shot's picture and sound come from the same source time (0 frames, 25 shots); the mouth-motion
  proxy's -2..-4 frame lead is the same before Topaz.
- qa.py's one flag (caption "the one that") is a false positive: the energy rise at 16.80 s is inside "definitely".
  The other "measures differ" captions are the same thing: the level rise belongs to the word before them.
- Report must say: Fandom refused the script download (403), the picture was then opened in his Chrome and saved from
  there; STARWATCH logo removed from the Bieber shot; other channel logos and the CBS banner kept; "And" before "Off the
  Wall" is clipped in his cut, not captioned; shrines line bleeped on "sh*t"; uv shared cache is broken on this PC.

## Earlier status (raw cut, 17 Dec)
**RAW CUT PLACED AND CHECKED. Waiting for Affan's creative direction for the full edit. Do not write to the sequence.**
- **Hub ruling (17 Dec, after its gate PASS): NO more writes to the sequence, not even small fixes, unless the hub says
  so (he works in delivered sequences). Any fix goes to the hub as a note.** Stand by; the hub passes on his direction.
- Full edit: The Weeknd's printed subtitles must be covered or cropped (hub), choice after his direction.
- Open with Affan: keep or cut Kendrick's "I wouldn't want to go past that, though. No. No."
- ABW12: sequence + bin "Nobody Compares To MICHAEL - raw cut", 16 pieces, 25 markers, 49.6 s. NOT saved.
- Placed 18:18 PKT under premiere.lock; his active sequence ("Dorka last Pup Cup - raw cut") and playhead restored;
  Sequence 02 untouched.
- 18:38: one write after placing, his sequence not active: row 3 piece 3a Position x 1.1617 -> 1.0556 (cx 372 -> 415,
  his face was at the right edge) and the ROW 3 marker got its EAR CHECK. Read back again: mismatches none, flashes 0
  (`premiere/fix_r3.jsx`).
- Also still there: "Nobody Compares To MICHAEL - raw cut (Gordy only)" from the first partial pass. Not the one to open.
- Checks: read-back mismatches none; placed audio re-transcribed = the lines; flashes 0; every row -17.0 LUFS.
- Proof: `premiere/READBACK.md`, `proof/placed_sheet.jpg`, `proof/LOUDNESS.md`, `asr/placed.txt`, `proof/anchor.jpg`.

## Run order (from this folder; uv = `uv run -q --no-project`)
1. `bash analysis/pull.sh r1` (rows are always named; `pull.sh r2 r3 r4 r5` only after the hub's go). One pace.sh call per
   row, HLS only, stops and flags on a bot page / 429 / 403, never retries.
2. `bash analysis/make_mezz.sh r1` -> `src/r1_m.mov` (60 fps, source size, PCM); then
   `uv --with numpy python -I analysis/av_check.py r1`.
3. `bash analysis/asr_rows.sh r1` (background; gpu lock) -> `asr/r1.txt`, `.words.json`. Edges with `analysis/env.py
   src/r1_m.mov t0:t1` (`analysis/tail.py` for a tight end).
4. `uv --with opencv-python-headless --with numpy --with pillow python -I analysis/frame_pick.py src/r1_m.mov a-b` -> one
   static cx per piece; a shot change inside a piece = split it (`"cont": true`).
   Section pulls (r1, r2, r4, r5): `... analysis/lipsync.py r1 x_lo:x_hi:a-b` (trust a lag only with a decent correlation
   that agrees across spans; fix with `DELAY_r1=N bash analysis/make_mezz.sh r1` before anything is imported).
5. Quality gate: `analysis/anchor.py proof/anchor.jpg "r1@x|src/r1_m.mov|t"`, `analysis/sheet.py`, child check.
6. Add the row to `analysis/edges.json` (in/out in mezzanine seconds, `cx` in source px, ids like 1a, 1b) ->
   `python -I analysis/make_cutjson.py` -> `uv --with numpy --with scipy --with pyloudnorm python -I analysis/level.py`
   -> `python -I analysis/plan_cut.py` -> `python -I analysis/flash_check.py`.
7. `IDLE_MIN=5 python -I premiere/run_window.py --check`, then `--run` (builds `place.jsx` itself, takes `premiere.lock`,
   restores his sequence and playhead, never saves).
8. `python -I analysis/verify.py`; `uv --with numpy --with pillow python -I analysis/placed_proof.py`; re-transcribe
   `asr/placed.wav` (gpu lock); `python -I ../../presets/youtube-shorts/abundance-wisdom/source_share.py
   premiere/readback.tsv`; LUFS in `proof/LOUDNESS.md`.

| Row | ID | Section | off (s) |
|---|---|---|---|
| 1 | `IFqiYjXP-84` | `*12:40-13:25` | 760 |
| 2 | `qj6sTnOpiBg` | `*1:20-1:50` | 80 |
| 3 | `C_08T9l8xes` | whole | 0 |
| 4 | `9pypMiMf9C0` (official only, never `bFtDSPWueNw`) | `*0:00-2:00` | 0 |
| 5 | `mxljuKYRSGM` | `*1:55-2:25` | 115 |

**Framing:** one static Position per piece. No tracked or pan keys on a raw cut (Affan 15 Dec; this overrides the
"Position keyed on the tracked face" line in BUILD-COMMON).

## Block history (17 Dec)
- 00:18:59 cleared by the hub; 00:22 the first row 1 pull hit "Sign in to confirm you're not a bot"
  (`logs/pull_r1_blocked_0022.log`); this session wrote the flag 00:23:24.
- 17:35:58 cleared by the hub on Affan's go after its own probe (`logs/hub_probe_2026-12-17.log`): "ONE pull first
  (mj-nobody-compares r1), the rest only if it lands".

## Row 6, Berry Gordy (measured, in `analysis/edges.json`)
Source: `E:\Bullshit Folder\Henry\Michael Jackson Memorial Service 1958-2009 (4K).mp4` (1920x1080, 60 fps, AAC 44.1 kHz).

| Piece | In | Out | Words |
|---|---|---|---|
| 6a | 3611.70 | 3615.50 | "I feel the King of Pop is not big enough for him." |
| 6b | 3621.40 | 3626.6667 | "I think he is simply the greatest entertainer that ever lived." |

- Length 9.07 s (brief planned ~14 s), so the whole Short should land near 57 s, not 62.
- JUMP CUT 6a→6b: removes the first "I think he is simply" (restart) and its pause; about 0.38 s pause left. EAR CHECK.
- EAR CHECK end: the final "d" releases at 3626.56-3626.62; clapping starts about 3626.74. The out point sits between.
- Picture (`proof/r6_sheet.jpg`): only Gordy; no child, no casket. CBS News lower third crosses the bottom of the frame
  (about y 1455-1770 at delivery) and stays; the "LIVE" badge and cbsnews.com sit outside the window.
- Framing: one centred crop (Scale 177.78, Position 540,960), no keys. Preview: `proof/r6_crop.jpg`.
- Clip file: `src/r6_gordy_m.mov` = disk 3609.00-3630.00. Checked against the disk file 17 Dec: audio 0.0 ms, picture
  0 frames off. The mouth-vs-voice lip-sync proxy was inconclusive on him (weak correlation).
- Words file: `asr/r6_3590.words.json` (file time = 3590 + WAV time).

## Differences from the brief
- **Row 4, attribution (the one that matters):** the approved text gives "Want to go past that, though?" to Fallon. In
  the official clip it is KENDRICK (mouth frames 35.4-40.5 s), and the line is "I wouldn't want to go past that, though."
  Kept whole, so it is not turned into a question. His "No. No." follows. Removed: "The legend." and "But what if you had
  13? No. I take back. I can't,". Fallon's line says "had ... for Thriller" (brief: "have ... with Thriller").
- Row 4: an "uh" is still inside "I can't, uh, fathom" (about 0.8 s pause).
- Row 5: the "And" before "As long as" is cut (EAR CHECK marker).
- Length 49.6 s (brief ~62 s): row 6 is 9.07 s, and dead air is out of the other rows.
- Row 1 end: the last 9 frames are a replay of the wide shot (150 ms loop, not a freeze): the show cuts to the close-up
  before "Jackson." has finished.
- Row 1 piece 1cc: Chris leans to the left edge of the static window around timeline 9.4 s (laughing). Full edit tracks.
- Row 3 start: "And Off the Wall" is one breath; the "And" is cut (EAR CHECK marker).
- Row 3: the printed subtitles stay, cut off at the right edge of the 9:16 window. Dark picture, no grade yet.
- Row 6: CBS News bar stays in frame. Row 2: one letter of the StarWatch logo shows bottom left; the source is pale.
- Row 4 pull is `*0:00-2:00` of the 2:07 clip.

## Checks, extra
- Anchor test (row 5 Usher): a little soft and dim, softer than the Prince ABC panels, clearly above the floor. The
  Prince reference file is no longer on E:, so compared by eye with `whitney-bobbi-last-day/proof/anchor_compare.jpg`.
- LUFS: -17.0 per row (`proof/LOUDNESS.md`).
- Anchor test ran after placing, by eye, without the Prince reference file.
- Lip frames: rows 1-2 are inconclusive (listener on camera, profile, mic); the files match the downloads.
- Lip sync: mezzanines match the downloads (0.0 ms, av_check). The mouth proxy reads +50-80 ms on row 4 (sound after
  picture) in three windows; lip-closure frames are mixed (0 to 5 frames). Official upload pulled from 0:00, so nothing
  was shifted. Watch Kendrick's lips once. The proxy is unusable on rows 2 and 5 (mic over the mouth).
- Source share: r1 26.1 %, r4 23.4 %, r6 18.3 %, r3 12.3 %, r2 10.0 %, r5 9.9 %.
- Children seen: none.

## Cost
Quoted: about 2 % of the week for the whole raw cut.
