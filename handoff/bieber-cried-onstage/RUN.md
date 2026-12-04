# RUN: bieber-cried-onstage ("Why Justin Bieber Cried Onstage 💔"), Abundance Wisdom Short

## ▶ STATUS: resume here
- **2 Dec 2026 07:30: BLOCKED ON YOUTUBE AGAIN (mid-build). STOP 1 not placed. Premiere never touched, nothing saved or exported.**
  - At 07:26:01 session aw-buffett got a real "Sign in to confirm you're not a bot" on j3qiDOL5V4M and set `youtube.BLOCKED`; aw-caine and then my own queued VMA pull hit the refusal (rc 75). **No bot page was ever seen by this job's own pulls.** (My `pull.sh` failure handler greps the log for "Sign in/not a bot", so it re-wrote the flag text when pace.sh refused; harmless because the flag was already set legitimately, but the flag text now carries my nesting: only the hub removes it.)
  - **Hub: please clear `youtube.BLOCKED` after a probe, then message "clear"; then run `bash analysis/pull.sh`-style pulls, ONE at a time via `pace.sh youtube`, for the 3 REMAINING sections:**
    1. `xmUwF7y5FxM` VMA `*4:50-5:48` (beat 8; fallback ET `uiIBBdAYgqo`)
    2. `q_jckH81UlU` Fallon `*0:00-2:00` (beat 9; widen only if the answer runs on)
    3. `1bxMsVOlZEA` BBMA `*2:00-3:40` (beats 1-2: his "I'm 19 years old..." and "This is not a gimmick..." speech; BBMA 0:00-2:00 is already on disk and his speech only starts in its last seconds)
    Command per section (the form in `analysis/pull.sh`): `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp --no-playlist --download-sections "*<from>-<to>" -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 -o "<name>.%(ext)s" <url>` in `raw/`, names `vma`, `fal_a`, `bbma_b`. Then delete nothing; `analysis/lib.py` already maps the section files (`SEC_START` = YouTube second of each section's first frame).
  - **Already on disk (`raw/`):** `bbma_a.mp4` (BBMA 0:00-2:00, 720p, small.en read), `apo_a.mp4` + `apo_b.mp4` (TODAY 0:00-2:39, 1080p), `hl_full.mp4` (Hollywood Life `0anNXXrIpxM`, the full apology video, 240p), `et_a.mp4` (ET `gF1W2luUyhU` 0:00-2:00, 720p, NOT used), `comp_a.mp4` (O6ZglDdrI08 0:00-2:00: a music montage, NOT used). Proof sheets in `proof/`.
  - **DONE OFFLINE (2 Dec ~08:00, on the hub's "build as far as you can"):** beats 4-6 are fully prepared from `hl_full`: measured edges (`analysis/pieces.py`: B4 27.40-35.88, B5a 40.68-42.82 [his false start "And I was," at 37.99-40.03 stays OUT], B5b 47.23-52.84, B6 56.98-60.84, HL section seconds), `plan.json` (24.167 s so far: C3 gap 0-2.0, B4 2.0-10.48, B5a 10.48-12.65, B5b 12.65-18.28, B6 18.28-22.17, C7 gap 22.17-24.17), HL mezzanine `seq_src/hl_hl_s27.100.mov` (60 fps CFR, PCM, **+14 dB PRE-GAIN baked in because the source is -42 LUFS and Premiere's Volume>Level tops out at +15 dB**), review gains (`analysis/gains.json`: total +24.1 / +22.3 / +26.8 dB = Level +10.1 / +8.3 / +12.8; resulting -18.5 / -18.5 / -17.0 LUFS, sample peaks -1.7 / -0.7 / -2.3 dBFS: beats 4-5 stay a hair over -1.8 for the finish limiter, MJ rule), `premiere/place.jsx` + `place_rows.json` (HL 800 %, face centred), **gapped small.en re-read of every span = exact words** (`raw/gapped.small.en.txt`; the trailing "We'll be right back." in it is a hallucination on the silence padding), first/last frame proof `proof/frames_first_last_lifted.jpg` (lifted for viewing only; Bieber on camera in every span).
  - **NOT placed in Premiere (my call, said out loud):** the hub asked to build as far as possible, but only beats 4-6 are on disk (BBMA 0:00-2:00 holds none of his speech: it is crowd, music and the host; beats 1, 2, 8, 9 need the 3 pulls). A 3-beat fragment in his ABW11 would force a SECOND Premiere window to re-time every clip when beats 1-2 land in front of it, and `run_window.py` refuses to rebuild over an existing sequence. So the single window waits for the pulls. If Affan/the hub want the fragment in Premiere anyway, say so and I place it (one window, gaps marked for beats 1-2 and 8-9).
  - **After the 3 pulls:** small.en reads of vma/fal_a/bbma_b; measure edges (`analysis/bursts.py` / `quiet.py` / `strip.py` / `faces.py`, crop windows for the BBMA subtitles/bugs/lower-third, the VMA and Fallon framing: add their `FRAME` entries in `premiere/build_place.py`), fill `analysis/pieces.py` (commented B1, B2, B8, B9 lines), then `cutlist.py` -> `make_mezz.py` -> `levels.py` -> `gains.py` -> `build_place.py` -> `gapped.py` + `wait_asr.sh` re-read -> `assemble.py` re-read -> ONE Premiere window under `premiere.lock` (`premiere/run_window.py --check` then `--run`; `verify_readback.py` still the MJ version: adapt for gap rows) -> READBACK.md PASS -> proof frames + `proof/LOUDNESS.md` -> STOP 1.

## What is known so far (words HEARD, small.en CPU; the press quote differences are in bold)
| beat | source | heard |
|---|---|---|
| 4 | HL 27.28-35.80 (TODAY 41.4-49.6 has the same) | "I didn't want to come off arrogant or conceited, **or** basically how I've been acting the past year, year and a half." (press has no second "or") |
| 5 | HL 38.4-42.9, then 47.3-52.7 | "I'm not who I was pretending to be." (he starts "And I was, I'm not..." with a restart) ... **"And why I say pretending is often"** ... "we pretend to be something we're not as a cover-up of what we're truly feeling inside." The press "..." elides that middle clause: cut inside one answer, order kept |
| 6 | HL 57.6-60.7 | "Just being young and growing up in this business is hard." He continues ", growing up in general is hard": the placed line stops at the first "hard" |
| 1, 2, 8, 9 | not pulled yet | not heard yet |

## Picture decisions (decided without Affan / the hub)
- **The apology picture is the problem.** HL is **136x240 portrait VP9 240p, luma average 26 (near black)**: yt-dlp offered nothing better for that id (the n-challenge warning is on every pull). TODAY's copy is a 1080p container but a tightly zoomed, macroblocked crop (luma ~45) under NBC's lower-third, and only carries beat 4. ET's copy (720p) shows the video in a small dark window with host talk around it: unusable. Decision: beats 4-6 all from HL (one source = one continuous picture, clean, sound exact), fill-height (scale 800 %), face centred (head fills the frame, hair clipped at the top); the look is very soft and dark: a grade/brightness lift is STOP 2, and TODAY's brighter crop remains a swap for beat 4 if he prefers.
- BBMA: sunglasses, burned-in Portuguese subtitles early on the upload, ABC bug bottom-right, small red bug top-right, a red lower-third early in his speech: all cropped by the 9:16 window (to measure on `bbma_b`).

## Pull list (exact), each section <= 2 min
| # | Id | What | Sections |
|---|---|---|---|
| 1 | `1bxMsVOlZEA` | 2013 BBMA, Milestone Award (ABC, 720p) | `*0:00-2:00`, `*2:00-3:40` |
| 2 | `yoykIaeMKdA` | TODAY (NBC) 30 Jan 2015, carries his apology video (1080p) | `*0:00-1:20`, `*1:20-2:39`. Fallback if a line is missing: Ellen `2yaVKTI8d2E` (1080p), then `O6ZglDdrI08` (720p low bitrate) |
| 3 | `xmUwF7y5FxM` | full 2015 VMA performance (fan upload, 720p) | `*4:50-5:48` |
| 4 | `q_jckH81UlU` | Tonight Show 2 Sep 2015 (1080p) | `*0:00-2:00` (widen only if the answer runs on) |
| 5 | `uiIBBdAYgqo` | ET, VMA tears (720p, narrated), BACKUP | only if #3 fails |

## Beat plan (empty marked slots for 3 and 7)
1 BBMA boos + "I'm 19..." · 2 BBMA "This is not a gimmick..." · 3 CARD slot ~2 s "CARD: WHAT HE WAS FEELING" · 4-6 APO his own clip only · 7 CARD slot ~2 s "CARD: MTV VMAs · AUGUST 2015" · 8 VMA ~5:15-5:40 (~6 s) · 9 FAL answer, hard cut.

## Heard words per beat
(none yet: nothing on disk)

## Decided without Affan
(none yet)

## Disclosures
- Weekly meter: not readable from this session (no usage tool call made yet).
- Downloads: none.
