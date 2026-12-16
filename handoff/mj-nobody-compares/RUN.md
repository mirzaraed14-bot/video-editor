# RUN: mj-nobody-compares (AW Short, "Nobody Compares To MICHAEL 👑")

Brief: `BUILD-BRIEF.md` (6 locked rows, approved 16 Dec: "Yes, build it"). Shared rules: `research/aw-mj-2026-12-14/BUILD-COMMON.md`.

## ▶ STATUS: resume here (16 Dec 2026, ~18:35 PKT)
**HOLDING for the hub's "flag cleared". No YouTube call made, nothing placed in Premiere, project untouched.**
- Flag: `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED`, created 15 Dec 18:35, last written 19:31 ("Flag STAYS").
- Hub (16 Dec): it cannot probe itself; it asked Affan to run the test in his PowerShell and will tell this session when
  the flag is cleared. **No YouTube call until the hub says so.**
- **Hub rule: report to the hub only** (`local_3ae3a4cf`), never to Affan in this chat; the hub posts to him.
- Rows 1-5 are not on this PC (checked `E:\Bullshit Folder`, `projects/`, `research/` by ID and name; the ID hits are
  search-result caches).
- Row 6 is done: words, edges, clip file, fixed framing (below).
- Written: `SEQUENCE-PLAN.md` (rows, markers) and `captions/captions-draft.txt` (full edit only, check against audio).

**When the flag is gone:**
1. Pull rows 1-5 into `src/`, one at a time, `-F` first, best HD, no subtitles:
   `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp -F <url>`, then the same with `-f ... --download-sections`
   | Row | ID | Section |
   |---|---|---|
   | 1 | `IFqiYjXP-84` | `*12:40-13:25` |
   | 2 | `qj6sTnOpiBg` | `*1:20-1:50` |
   | 3 | `C_08T9l8xes` | whole |
   | 4 | `9pypMiMf9C0` (official only, never `bFtDSPWueNw`) | whole |
   | 5 | `mxljuKYRSGM` | `*1:55-2:25` |
2. Word pass per row: `bash projects/_onyx-batch2-2026-10/lock.sh gpu <whisperx python> -I analysis/asr_read.py <wav> <base>`;
   edges with `analysis/env.py` (and `analysis/tail.py` for a tight end).
3. Anchor test for all six rows (row 3 is a note only; row 5 not a stop), contact sheets, child check.
4. Mezzanines + cut list + placement: copy `analysis/make_mezz.sh`, `make_cutjson.py`, `plan_cut.py`, `faces.py`,
   `premiere/build_place.py` from `projects/speed-teacher-worst-student/`.
5. Premiere (lock), one new sequence "Nobody Compares To MICHAEL - raw cut" in a new bin, markers per the brief.
6. Read back, `source_share.py`, re-transcribe, flash check, LUFS; restore his playhead and active sequence; no save.

**Framing:** one static Position per piece. No tracked or pan keys on a raw cut (Affan 15 Dec; this overrides the
"Position keyed on the tracked face" line in BUILD-COMMON).

## Row 6, Berry Gordy (measured)
Source: `E:\Bullshit Folder\Henry\Michael Jackson Memorial Service 1958-2009 (4K).mp4` (1920x1080, 60 fps, AAC 44.1 kHz).

| Piece | In | Out | Words |
|---|---|---|---|
| 6a | 3611.70 | 3615.50 | "I feel the King of Pop is not big enough for him." |
| 6b | 3621.40 | 3626.6667 | "I think he is simply the greatest entertainer that ever lived." |

- Length 9.07 s (brief planned ~14 s), so the whole Short should land near 57 s, not 62.
- JUMP CUT 6a→6b: removes the first "I think he is simply" (restart) and its pause; about 0.38 s pause left. EAR CHECK.
- EAR CHECK end: the final "d" releases at 3626.56-3626.62; clapping starts about 3626.74. The out point sits between.
- Picture (16 frames, `proof/r6_sheet.jpg`): only Gordy; no child, no casket. CBS News lower third crosses the bottom of
  the frame (about y 1455-1770 at delivery) and stays; the "LIVE" badge and cbsnews.com sit outside the window.
- Framing (measured, `analysis/faces_r6.json`, face on every frame): head centre x 934-1001, face box 833-1100 of 1920, so
  one centred crop, window x 656-1264 (Scale 177.78, Position 540,960), no keys. Preview: `proof/r6_crop.jpg`.
- Clip file: `src/r6_gordy_m.mov` = disk 3609.00-3630.00, so 6a = 2.70-6.50 and 6b = 12.40-17.6667 in the clip.
  A single ffmpeg trim command left it with no audio; the audio was decoded separately from t=0 and muxed.
- Words file: `asr/r6_3590.words.json` (file time = 3590 + WAV time).

## Differences from the brief (so far)
- Row 6 is 9.07 s, not ~14 s (the restart cut and its pause).

## Cost
Quoted: about 2 % of the week for the whole raw cut. Used so far: orientation and row 6 only.
