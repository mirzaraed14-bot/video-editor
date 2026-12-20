# RUN: dumbledore-hardly-knew-lines (AW Short, "Dumbledore Hardly Knew His Lines")

## ▶ STATUS 20 Dec 2026 ~08:22 PKT: FULL EDIT v1 DELIVERED WITHOUT THE TWO FILM SCENES (YouTube still BLOCKED). Usage 84 % at start, 85 % at end. Resume here
**Files:** master `X:\Claude Projects\Exports\Dumbledore Hardly Knew His Lines.mov` (H.264 crf5 + PCM 24-bit, 1080x1920 60 fps, 1375 f = 22.917 s = his cut, -14.1 LUFS, peak -1.5 dBFS) + `... - review.mp4` (9.7 MB). Copy in `outputs/`. NOT in Final Renders, nothing saved/exported from Premiere, no new Premiere sequence (his ABW12 raw-cut sequence untouched; read back read-only 07:42).
**20 Dec 08:45 non-YouTube hunt (hub order): FAILED, see `broll/film/SOURCES.md` (Dailymotion/archive.org searched, 4 candidates checked by frames/ASR, none is the right scene).** v1 stays. **NOT DONE:** the two real film scenes ("I can touch you now" after Fiennes, most likely Goblet of Fire graveyard; King's Cross "Harry" after Gambon, Deathly Hallows 2): `.locks/youtube.BLOCKED` (429, 06:50, damon), nothing on disk, no stand-in footage exists, so v1 has NO inserts (saturation drains across "I can touch you now", then a push-through into Gambon). To add them when YouTube is clear: pull both via pace.sh, verify each film, mezz `src/film1_m.mov`/`film2_m.mov` + level-baked `src/film1_v1.wav`/`film2_v1.wav`, ASR -> `asr/film1.fw.json`/`film2.fw.json`, set `FILM1_D`/`FILM2_D`, run WITHOUT `NOFILM=1`: voice.py -> caps_plan.py -> comp.py render -> mix.py -> export.sh. Film slots/transitions/SFX/CTA times are already wired.
**Defaults (not asked):** letterbox = the whole quiz (0-6.0 s, his "letterbox on this"); name labels NICK FROST / JOHN LITHGOW added (no burned name on them); Gambon lower third + table hidden by a bottom shade on the face pieces; CTA mid prompts at 10.93 and 16.12 s; his tighter cut kept as is (row 6 ET deleted, "Well," off row 7, 0.18 s off the tail of "now"). Digital Spy share is 73.8 %, JOE 26.2 % (A1 seconds); ET gone. Fresh-eyes review round NOT run (budget): QA = frame sheet, final-audio ASR (every line whole), ebur128, ffprobe.
**Caption stack:** AW engine + cta.caption_stack (Deep Glow fit, bevel, 2 hard shadows, gain 0.8) + a soft wide shadow; faces lips y750, captions y948.
**Direction:** `DIRECTION-TELLA-1220.md`. **His cut** (ABW12 raw-cut sequence read back READ-ONLY 07:42 -> `premiere/readback.tsv`): 22.917 s, V1 13 clips, V2 empty. He deleted row 6 (ET Lithgow), cut the quiz take into 3 pieces, trimmed "Well," off row 7, trimmed the tail of "now", tightened row 8's two 2 s pauses. Everything in `build/cuttable.py` is that snapshot (never write into his sequence).
**Build (code, no Premiere write):** `build/cuttable.py` (timeline + the two FILM inserts after "now" and after "Harry", durations `FILM1_D`/`FILM2_D` env, default 3.2/3.6) -> `build/voice.py` (voice; Gambon from `work/dsg_dn.wav` = fixed-profile denoise, 14 dB, zero lag, via the onyx-samples-youtube kit) -> ASR `asr/final16k.fw.json` (faster-whisper, GPU lock; wav2vec2 drifts 0.5 s here, not used) -> `build/caps_plan.py` -> `captions-plan.json` -> `build/comp.py` (frames) -> `build/mix.py` (voice + SFX + CTA cues, -14 LUFS, -1.6 ceiling) -> `build/export.sh` (needs its CTA times/name edited: CTA_T in build/events.json).
Run python through `build/run.sh <script> <args>` (uv env: opencv + numpy + pillow + scipy + fonttools; UV_CACHE_DIR workaround) or the whisperx-venv python for voice/mix/caps_plan.
**Done:** framing (lips y750, one head size per camera, 4 % push), quiz = letterbox band (his note) with glow bars + name labels (NICK FROST, JOHN LITHGOW), saturation drain across "I can touch you now" (piece 7), push-through transitions box<->face, caption glow stack (cta.caption_stack), bottom shade on face pieces (hides burned lower thirds), SFX events (events.json), two mid CTA cues. Proof frames `proof/f_*.png`, sheets `proof/sheet*.jpg`.
**NOT DONE:** (1) the two real film scenes (Goblet of Fire graveyard "I can touch you now"; Deathly Hallows 2 King's Cross "Harry"): YouTube BLOCKED (429 flag 06:50, `.locks/youtube.BLOCKED`), nothing on disk. Slots are `film1`/`film2` in comp.py (`src/film1_m.mov` + `src/film1_v1.wav`, 60 fps mezz + level-baked audio, ASR -> `asr/film1.fw.json` for captions). If still blocked at the end: drop the inserts (`FILMS = {}`), list as not done. (2) full render + export + review copy.

Brief: `research/aw-ten-2026-12-19/aw-hp-series19/BRIEF.md` ▶ STATUS (8 rows, "What is a Horcrux?" dropped). Rules: `research/aw-ten-2026-12-19/BUILD-GO.md`. Hub: `local_3ae3a4cf-7107-4cdf-a50e-e1b313072860`.
Kit forked from `projects/kai-confused-avengers` (same scripts). Raw cut only: framing, no tracking, no zoom, no graphics.

## ▶ STATUS: resume here (20 Dec ~00:50 PKT) RAW CUT PLACED AND VERIFIED; reported to the hub; waiting for Affan's creative direction
**Sequence "Dumbledore Hardly Knew His Lines - raw cut"** (ABW12, own bin, 32.533 s = 1952 f, V1/A1 11 clips, 16 markers), UNSAVED, no export.
His active sequence ("Cruise Gets Another Safety Guy - raw cut", ticks 0) restored, ticks identical. `analysis/verify.py`: 0 mismatches (`premiere/READBACK.md`). Do not re-run `run_window.py --run`.
Shares (A1 seconds, source_share.py): Digital Spy 22.12 s 68.0 % (ds_v1 9.05 + dsg_v1 13.07, same video), JOE 6.53 s 20.1 %, ET 3.88 s 11.9 %. Voices: quizmaster (off camera), Frost, Lithgow, Fiennes, Gambon.
Audio: per-source static gain into a -1.8 dBFS limiter to -17 LUFS (`proof/LOUDNESS.md`): joe -0.9 dB, ds +13.9, et +8.6, dsg +25.0 (Gambon row 8 is very quiet, raw speech about -40 LUFS; 3.85 % of its samples limited by more than 3 dB, expect hiss in his two 2 s pauses). Row 2 has no +1.1 dB clip trim (cut.json was regenerated after the bake): it sits at -18.1 LUFS.
Placed audio re-transcribed (`asr/readback.txt`, `asr/readback_16k.fw.json`): every row whole.

| Row | Source as laid (PLAYER clock) | Words as laid |
|---|---|---|
| 1 | JOE `mT-TEM6PAKM` 0:51.12-0:52.38 | Quizmaster (off camera): "What is Voldemort's real name?" |
| 2 | JOE 1:02.90-1:03.98 | Nick Frost: "Richard Peterson." |
| 3 | JOE 1:08.73-1:12.92 (one take, rows 3+4) | Lithgow: "I've got it. Ralph Fiennes." / quizmaster: "No, not the actor." |
| 5 | DS `U5don9ACZEI` 3:06.17-3:08.50 + 3:10.15-3:10.80 + 3:12.27-3:13.90 | Fiennes: "Well, the only line that I can remember is, / um, / I can touch you now." |
| 6 | ET `3CpIgZms_xk` 0:05.77-0:07.20 + 0:08.87-0:09.85 + 0:09.85-0:11.32 | Lithgow: "I have not watched the films." / "I said, nope, this is just gonna be all me." |
| 7 | DS 5:11.70-5:16.13 | Gambon: "Well, I hardly ever knew my lines in the film (Coltrane laughs) anyway." |
| 8 | DS 5:20.83-5:33.90 | Gambon: "My favourite line is when I appear as a ghost on this station platform, and I say, Harry. And I felt like crying. That's my favourite line." |

### Differences from the BRIEF
1. Row 1 picture: the quiz question plays over JOE's OTHER pair (Janet McTeer + Paapa Essiedu, Essiedu laughing, burned "Question" card). Lithgow/Frost are not on screen until file 21.8 s. The BRIEF's "Lithgow close single (frame 48 s)" is the previous question's answer card. Window centred between McTeer and Essiedu.
2. Length 32.53 s, not 40-44 (the BRIEF's timecodes were cue level; rows 1-4 are 7 s together, the Fiennes row is 4.6 s after the pause trim).
3. Row 5: Fiennes pauses 4 s inside the line ("is," ... um ... "I can touch you now"). Kept the line whole, cut 1.9 s + 1.0 s of silence (two jump cuts, same camera, camera zoom changes across them). Burned lower third "Ralph Fiennes / Lord Voldemort" is in his picture.
4. Row 7: Gambon says "...in the film, anyway." with about 1 s of Robbie Coltrane laughing before "anyway" (ASR drops "anyway"; mouth + energy confirm it). Gambon lower third burned in from 139 s.
5. Row 8 ends "That's my favourite line." (BRIEF "That's my favourite."), "favourite" stays. Two real pauses of about 2 s inside the row, kept.
6. Row 6 (ET): second half starts under film footage (Great Hall B-roll, ET's J-cut); Lithgow on camera from 9.85. ET has a soft music bed under both snippets.
7. Rows 3 and 4 are ONE take (laid as one clip, 0.5 s pause kept).
8. Share: Digital Spy 68.0 % (BRIEF ~58 %), JOE 20.1 %, ET 11.9 %.
9. Fresh-seq WhisperX word times drifted 0.5-0.7 s on JOE rows 3-4; cut points come from the audio envelope + JOE's burned caption timing + faster-whisper, then re-read on the laid audio.

### Notes for the full edit / EAR CHECKS (markers on the timeline)
- JOE burned in: logo top left, score box top right, caption strip bottom centre ("NOT THE ACTOR."); picture 25 fps duplicated to 60. ET: ET bug bottom left, JOHN LITHGOW name bar 7.0-7.25 s. DS: Digital Spy bug top left, lower thirds (Fiennes 12-15 s, Gambon 139-141 s).
- Soft pictures: Digital Spy 2011 (Fiennes, Gambon) soft, clean, no upscaling needed (note only).
- Ear checks: row 1 start (in the 50 ms dip after "is,"), row 3 start (30 ms dip between "his name." and "I've"), row 6a start/end ("films." final s is weak, ASR hears "film"), row 6b start (inside the montage sound), row 8 end (0.28 s after "line.").
- Picture cuts: ET picture cuts to Lithgow at file 5.767 = the audio "I". Row 5a/5b/5c share one head position but the camera zoom differs.
- Mezzanines: `src/<key>_m.mov` (60 fps CFR PCM), baked `src/<key>_v1.mov`; `dsg` = Digital Spy 144-160 s re-encoded alone (file t = DS file t - 144) for Gambon's own gain.
- Rebuild chain: pull.sh -> make_mezz.sh -> make_cutjson.py -> level.py (UV_CACHE_DIR workaround) -> plan_cut.py -> premiere/run_window.py.
