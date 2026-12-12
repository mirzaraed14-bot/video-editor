# RUN: abw12-seq02-short (@affanwizu captions, ABW12)

## ▶ STATUS: resume here
**2026-12-12: DONE, caption_qa PASS, hand-off sent.**
- File: `abw12-seq02-short.srt`, 33 cues, 0 → 31.083 s.
- Style: NORMAL yellow single-line (he said only "CAPS").
- Baseline: **y1243** (median chin y1128 + 115; lowest chin y1215 at 8.3 s, clear).
- Sequence: **ABW12 · Sequence 02**, 13 V1/A1 clips of `X:\Recordings\Btch 30 Nov\C1528.MP4`, 60 fps.
- A2 holds a music bed ("She Will (Slowed)" instrumental, 0-31.08 s at 0.9x), which is not captioned. The cut is A1 only.
- It was read only; nothing changed in Premiere.

## Content
The most valuable advice he has had, which people will call rude:
- Don't take advice from someone you don't want to be, however close or senior they are.
- At least one aspect of their life should be one you want.
- Ask "what do they have that I need?". If the answer is nothing, just listen, because acting on it will most likely cost you.

## Steps
1. `sequence_reference.py "Sequence 02"` into scratch (no earlier job), copied here. GATE A OK.
2. `chin-line.py` → y1128 → y1243.
3. `work/run_all.sh`: 3 windows, codeswitch ok. transcript_check: complete.
4. `captions.txt` → `build.py --y 1243 --srt --dur 31.083` → caption_qa.
   - Fixed: karhe (spelling).
   - Result: **PASS**.

## Flags for his ear
- 6.50 "karhe hain": codeswitch heard "kar rahe ho".
- 17.24 "uske pass": ur heard "iske".
- 26.84 "to aap sunen": could be "suno".
- 29.16 "to lagne ke chances": as said; en heard "chances of getting it".
