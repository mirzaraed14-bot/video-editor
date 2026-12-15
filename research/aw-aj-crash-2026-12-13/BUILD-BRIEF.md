# BUILD BRIEF: Anthony Joshua "near and dear" (AW Short, raw cut only)

Written 13 Dec 2026 ~04:50 PKT by the research session (aw-aj-crash). Self-contained: build from THIS file.
From BRIEF.md only these sections still apply: § Words, § Facts, § Hard line. Everything else below v2 there (v1 table, v1 shares,
Risks, Affan's calls, build notes) is superseded.

## Affan's go (13 Dec ~04:15, his words)
"Yes add it and build the raw cut in Premiere And also if there is more sensitive stuff related to the accident which got reported
things like that we can definitely add that you know to make it just more painful ... I just want the best most painful most
emotional sequence possible for this"

## Rules for this build
- Read first: `presets/youtube-shorts/abundance-wisdom/SESSION-START.md`, `SOP.md`, PLAYBOOK § 0 (sequencing). Quote the cost first.
- Job folder: `projects/aj-near-and-dear/` with `raw/` (COPY the files below from `research/aw-aj-crash-2026-12-13/dl/`, never move)
  and a `RUN.md` with a "▶ STATUS: resume here" block.
- Premiere: take `projects/_onyx-batch2-2026-10/.locks/premiere.lock` for every Premiere window. Build a NEW sequence in his open
  AW project, named "Anthony Joshua near and dear - raw cut", 1080x1920. Never save his project, never export, never move his
  playhead in his own sequences, never play anything out loud.
- **No YouTube calls.** `youtube.BLOCKED` is up (HTTP 429, 04:20). Only the hub clears it. Row 7 waits for that (see below).
- Stop at the raw cut and report to the session that started you. No captions, grade, SFX or music in this pass unless the
  PLAYBOOK's raw-cut step includes them.

## Files (all in research/aw-aj-crash-2026-12-13/dl/)
| File | What | Time mapping |
|---|---|---|
| presser_bbc_kK0FrUc4_dI_0440-0612.mp4 | BBC Sport post-fight presser, 1080p25 | file 0 s = source 04:40 |
| news_No10vBkqgP8_0000-0050.mp4 | Sky News breaking report, 1080p | file 0 s = source 00:00 |
| news_aAYToGrpw1U_0000-0050.mp4 | ITV News report, 1080p25 | file 0 s = source 00:00 |
| news_aAYToGrpw1U_0108-0122.mp4 | ITV News, table-tennis section | file 0 s = source 01:08 |
| news_aWurpkStdhI_0000-0050.mp4 | BBC News report, 720p | file 0 s = source 00:00 |
| netflix_T5gJPXweuYo_0200-0300.mp4 | Netflix official highlights, 1080p60 | file 0 s = source 02:00 |

Word times: presser = `asr/presser/transcript/words.json` (WhisperX; add 280 s for source time; it mishears "Latz is cool" as
"that's his call" and "That hurts a lot" is missing). News lines = YouTube caption tracks in `subs/` (re-time them on your own
transcription before cutting).

## THE SEQUENCE (v2). All times are SOURCE times.
| # | Speaker | Exact words | Sound from | Picture | Notes |
|---|---|---|---|---|---|
| 1 | Joshua | "My brothers, man. I can't talk with it." | presser 05:03.1 → 05:05.3 | same, 9:16 face crop | Hook. No label. |
| 2 | (none) | head drops | presser 05:05.3 → 05:06.2 | same | Stop before "It does" (05:06.3). |
| 3 | Sky anchor | "A little more breaking news to bring you" | Sky No10 00:00.0 → 00:02.1 | same, anchor on camera | Label "Sky News · 29 Dec 2025 · Nigeria". |
| 4 | ITV reporter | "Grimacing in pain, Anthony Joshua is pulled from the wreckage of a crumpled SUV, having narrowly escaped death." | ITV 00:00.6 → 00:09.0 | ITV 00:00.6 → 00:09.0, crop x≈656 (608x1080 strip) | ITV's burned-in "FROM X / @AKINYEMIABDULQ1" credit sits bottom-left ~00:02–00:05.3: start the "ITV News" label after 00:05.3 or place it above the credit. |
| 5 | BBC anchor | "Two of his friends who were part of his training team were killed in the accident." | BBC aWur 00:13.4 → 00:18.1 | ITV 00:09.0 → 00:13.7 **MUTED** (ITV's voice-over resumes at 00:09.6) | He cries out in pain from ~00:12. Label "BBC News · Sina Ghami & Latif 'Latz' Ayodele". |
| 6 | ITV reporter | "Both were just 36." | ITV 00:34.7 → 00:36.5 | ITV 00:13.7 → 00:15.5 **MUTED** | Cut before ITV's dissolve to the wreck photo at 00:16.25. |
| 7 | Roberto (Sina's childhood friend) | "His mom's devastated. Sina was her everything." | Sky "Friends mourn" bQYjN6SYB6s 02:29.6 → 02:32.05 | same (verify he is on camera) | **NOT ON DISK.** Leave it OUT: close the gap, drop a sequence marker "ROW 7 Roberto goes here" between rows 6 and 8. When the hub clears YouTube, pull 02:25-02:40 via pace.sh and slot it in; the caption-track out point is tight ("Her brothers" at 02:32.08), set it by ear-free waveform/word timing. |
| 8 | Joshua | "That hurts a lot. It hurts a lot." | presser 05:29.6 → 05:31.8 | same | Label "BBC Sport · after beating Tyson Fury". Applause under its start (measured audible). |
| 9 | Joshua | "But Latz is cool. We would have a lot of fun, you know, leading into Christmas and stuff like that." | presser 05:33.0 → 05:39.2 | presser on V1; **V2 cutaway 05:35.3 → 05:39.2 = ITV 01:13.0 → 01:16.9, MUTED** | Table tennis: Joshua and Latz, the phone video ITV says he posted "just hours before the incident". Start at 01:13.0 or later (a "JAKE VS JOSHUA (2025) NETFLIX" credit is on screen to ~01:12.5). The phone strip is ~1140 px wide with both players far apart: letterbox it (fit width, blurred bands), don't 9:16-crop it. Label "Joshua & Latz, hours before the crash · ITV News". Keep it a separate V2 clip: Affan may disable it (it shows Latz). |
| 10 | Joshua | "That's like my brother, innit. Sina was like my commander." | presser 05:39.8 → 05:42.3 | same | |
| 11 | Joshua | "It was just a good, good friendship, solid friendship. And it still stands until today, you know, for life, innit, from now and forever, innit. That's why we hold them near and dear." (applause) "Yeah. … Near and dear." | presser 05:43.1 → 05:55.2, ONE continuous take | presser on V1; **V2 cutaway 05:45.8 → 05:50.7 = Netflix 02:49.4 → 02:54.3, audio MUTED by default** | Hand-raise: referee holds both wrists, lifts Joshua's right arm ~02:51.9–02:53.4 while his left glove is on his chest. Crop x≈300–330 (608 wide) keeps Joshua + the referee's lifting hand and keeps Fury (and Fury's own raised arm at ~02:48–02:50.5) OUT. Label "Beats Tyson Fury · 11 Dec 2026". Back on his face for "That's why we hold them near and dear". Last frame = "Near and dear." |

Without row 7 the cut runs about 43.1 s (45.6 s with it).

## Checks before you report
- **Hard line, frame by frame at native size:** ITV 00:00.6–00:15.5 (rows 4–6), ITV 01:13.0–01:16.9, Netflix 02:49.4–02:54.3. No
  victims' bodies, no blood, no wreck with people in it, no wreck stills, no friends' photos. (Research sheets in `frames/` show
  none, at 1 s steps: `itv_0.6-15.5_crop916_1s.jpg`, `netflix_handraise_crop916.jpg`, `itv_tt_0111-0115.jpg`.)
- No stray ITV voice under rows 5, 6, 9; no Netflix commentary under row 11.
- Loudness: presser −25.6 LUFS vs news −22 to −23.6: level the voices to match before reporting (voice-first).
- Rule 1 readback with `source_share.py`.
