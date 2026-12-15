# RUN: abw12-seq03-short (@affanwizu captions, ABW12)

## ▶ STATUS: resume here
**2026-12-15: DONE, caption_qa PASS, hand-off sent.**
- File: `abw12-seq03-short.srt`, 50 cues, 0 → 51.083 s.
- Style: NORMAL yellow single-line (he said only "caps").
- Baseline: **y1209** (median chin y1094 + 115; lowest chin y1192 at 47.8 s, clear).
- Sequence: **ABW12 · Sequence 03**, 18 V1/A1 clips of `X:\Recordings\PBU\C1550.MP4`, 60 fps, voice only (no A2+).
- It was read only; nothing changed in Premiere.

## Content
- He argues against "don't ask a boy's salary": money is tied to capability.
- With 50 thousand in the bank, why would they give you the daughter they raised for 25-26 years?
- After family, education and ethics, ask how much he makes. Asking indirectly is fine.
- His opinion: 3 million is the bare minimum, and otherwise you have more important things to focus on.

## Steps
1. `sequence_reference.py "Sequence 03"` into scratch (no earlier job), copied here. GATE A OK.
2. `chin-line.py` → y1094 → y1209.
3. `work/run_all.sh`: 5 windows, codeswitch ok. transcript_check: complete.
   - codeswitch invented the last line ("mai ne koi video dekha"); the windows have "important things to focus on".
4. Five probes, in `work/probe.txt`.
5. `captions.txt` → `build.py --y 1209 --srt --dur 51.083` → caption_qa **PASS**.

## Flags for his ear
- 28.88 "kangla bh*rwa hai": two probes and a window heard "barhawa" (starred as a swear). codeswitch heard "kangla para hua".
- 22.38 "25 26 saalon ne isko pala hoga": all listeners heard "saalon ne"; it could be "saal unhone".
- 44.28 "abhi dekhna yahan comments phatenge": the listeners heard "bhi dekhna".
- 24.44 "wo aise de den haan": ur wrote "aisi".
- 33.48 "kitne banate / kitne ho bhai": kept as said, including the repeat.
