# RUN: abw11-seq31-short (@affanwizu captions + echo removal, ABW11)

## ▶ STATUS: resume here
**2026-12-01: captions DONE (caption_qa PASS), no-echo voice DONE as a file, NOT placed in Premiere.**
- `abw11-seq31-short.srt`: 56 cues, 0 → 51.983 s, NORMAL yellow single-line (he said only "caps"), baseline **y1214** (median chin y1099 + 115; lowest chin y1142 at 8.3 s).
- `outputs/abw11-seq31-short.voice-no-echo.wav`: his request "remove the echo from my mic as well in the audio". 48 kHz 16-bit stereo (dual-mono like the source), 51.983 s, sample-aligned to Sequence 31 at 0 (xcorr lag 0), level-matched (+0.99 dB after processing). Placement = A3 at 00:00 + mute A1.
- **Not placed:** Premiere's DeReverb needs QE = Sequence 31 ACTIVE, but "GTA 48 - PC Didn't Wait" was active (not switched); then the bridge stopped answering (heartbeat alive, ping timed out twice), so the A3 placement was not run. No command file left pending. Asked him: place it, or drop it himself.
Sequence: **ABW11 · Sequence 31**, 21 V1/A1 clips of `X:\Recordings\Btch 30 Nov\C1525.MP4`, 60 fps, A1 Volume 0 dB on every clip, A2 holds 1 muted clip, A3/A4 empty. Read only, nothing changed in Premiere.

## Content
Maturity has nothing to do with age: it is how much control you have over your life; kids who decide for themselves young vs grown men whose parents decided everything; immature people don't know the real world; not about money either: less privilege → more grounded people, and complete idiots with a lot of money.

## Steps
1. `sequence_reference.py "Sequence 31"` → 51.983 s, GATE A OK, A1 only (no voice clips on A2+).
2. `chin-line.py` → median y1099 → baseline y1214.
3. `work/run_all.sh`: transcribe ok (1), 6 windows, codeswitch ok (1). Probes `work/probe.txt`: 42.6-45.0, 45.6-48.6 (+ 5.0-7.8, 2.0-4.4 confirmations).
4. `captions.txt` → build.py `--y 1214 --srt --dur 51.983` → caption_qa **PASS** (known false warn: "script" prompt echo at 14.66).
5. Echo: `presets/instagram/affanwizu/dereverb_voice.py` (WPE taps 30 delay 2 + late-echo suppression floor -9 dB + level match) on the lossless A1 rebuild (`work/a1-lossless.wav`). Measured, not heard: room floor in quiet frames -64.6 → -70.5 dB, fastest decays -289 → -410 dB/s (≈ 40 % faster), quiet-frame bin jumps 3.94 → 4.18 dB and flatness unchanged (no warble). WPE alone (no suppression) was ~15 % and -2 dB.

## Flags for his ear
1.59 "aa jaegi" (hi/en heard "aaj ki" / "today's") · 44.09 "ghaur kare ke" (the verb is unclear: kar rahe / karenge / karaye) · 47.33 "bounded" (all listeners; not "grounded") · 6.05 "bade naujawan" (probe: ur "bade naujawan", hi "budhe naujawan", en "young people").
