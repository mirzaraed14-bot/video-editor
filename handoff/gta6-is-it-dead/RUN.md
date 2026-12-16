# RUN: video 54, "Is GTA 6 dead?" (C1561, Affan Afterhours long-form)

## ▶ STATUS: resume here (16 Dec ~19:58 PKT)
- Step 1 intake DONE: `raw/C1561.MP4` (copy, 5,570,625,120 bytes = original; original untouched, read-only).
- Gate DONE (`research/gate/GATE.md`): Twitch live 16 Dec 14:53 UTC GTA V 204,631 vs GTA VI 36,047 (holds on LIVE; on TwitchTracker's
  Dec monthly AVERAGE GTA VI leads 121,866 vs 52,032, so never "on average"). YouTube API 2/12: no new video takes his angle; not a stop.
- RUNNING: ASR `work/asr_queue.sh` (large-v3, CUDA only) is WAITING for .asr-lock (held by another session's abw12-c1553-short ASR
  since 19:51:32); echo removal part 1 `work/audio/run_clean_part1.sh` (CPU) -> `audio/echo/wpe_dfn.wav`.
- Premiere: his OPEN project is **ABW12** (AW Shorts), active "Sequence 03". GTA sequences live in ABW11. Never switch/close his
  project without his word: ASK him before the build step (which project to build "GTA 54 - ..." in).
- NEXT: transcript -> his spoken claims vs CLAIM-SHEET (premise message if broken) -> cut.

## Facts
| | | |
|---|---|---|
| format | long-form 16:9 (probed 1920x1080, 60000/1001, 729.729 s, pcm_s16be stereo 48 kHz = DJI mic voice) | |
| lane | Premiere (`.setup-complete` lane=premiere); GTA home = ABW11; his open project now = ABW12 | new sequence "GTA 54 - <title>"; never save/export |
| preset | presets/youtube/affan-afterhours/ (+ -facecam); baseline = his last upload "How Manni L Perez Got Picked To Play Lucia In GTA 6" (12 Dec, 9:30) + GTA 49-51 timelines | |
| lane gaps | step 4 grade SKIPPED (channel: no grade, the LED room is the look); step 8 export SKIPPED (he exports himself, no AME) | |
| constraints | Sonnet + advisor, no Fable agents; silent (ffmpeg -f null only); nothing on C: (except transcribe.sh's /tmp json); no commits; no deletes; one ASR (.asr-lock + gpu.lock); never move his playhead; message before any save; no writes once he is in the delivered sequence | |

## Steps
| # | step | state | produced / why |
|---|---|---|---|
| 1 | intake | done | raw/C1561.MP4 (cp, size + first 100 MB byte-identical) |
| gate | Twitch + YouTube API | done | research/gate/GATE.md |
| 2 | rough cut | running | ASR queued |
| 3 | audio polish | - | echo removal part 1 running (CPU) |
| 4 | grade | SKIPPED | channel rule: no grade |
| 5 | graphics | - | |
| 6 | SFX | - | |
| - | music | - | channel: his Epidemic beds, out under every zoom |
| 7 | review | - | his |
| 8 | export | SKIPPED | he exports himself |

## Request coverage
- His words (16 Dec): "X:\Recordings\Afterhours\C1561.MP4 start an editing session in premiere of this video" -> a full build on a new
  Premiere sequence, better than his last upload; premise check first (HUB-BRIEF.md).
