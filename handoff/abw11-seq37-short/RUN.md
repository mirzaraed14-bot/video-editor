# RUN: abw11-seq37-short (@affanwizu captions, ABW11)

## ▶ STATUS: resume here
**2026-12-06: DONE, caption_qa PASS (no warnings), hand-off sent.** `abw11-seq37-short.srt`, 62 cues, 0 → 55.600 s, NORMAL yellow single-line (he said only "caps"), baseline **y1199** (median chin y1084 + 115; lowest chin y1133 at 1.3 s, clear of the line).
Sequence: **ABW11 · Sequence 37**, 28 V1/A1 clips of `X:\Recordings\Btch 30 Nov\C1522.MP4`, 60 fps, nothing on A2+. Read only, nothing changed in Premiere.

## Content
Cricket balls landing in neighbours' houses as kids (never given back), none now; cricket's downfall; football is the next sport of Pakistani youth, futsal courts everywhere; if the Lyari talent story is true the government should invest; cricket won't get back to its level.

## Steps
1. `sequence_reference.py "Sequence 37"` → 55.600 s, GATE A OK.
2. `chin-line.py` → y1084 → y1199.
3. `work/run_all.sh`: transcribe ok (1), 6 windows, codeswitch ok (1). Probes `work/probe.txt`: 0.0-2.0, 8.3-12.2, 49.0-51.6.
4. `captions.txt` → build.py `--y 1199 --srt --dur 55.6` → caption_qa: one 6-word line split ("ye hai jo pull / hai na football ka") → **PASS**.

## Flags for his ear
0.00 "the na" (his cut starts inside "hote the na") · 9.26 "matlab aap sochen" (could be "aap sab sochen") · 50.77 "ho ni pa rha kuch" (heard "hui/hoi") · 24.49 "pull" (en heard "bridge").
