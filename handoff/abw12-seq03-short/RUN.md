# RUN: abw12-seq03-short (@affanwizu captions, ABW12)

## ▶ STATUS: resume here
**2026-12-15 (v2): RETIMED for his speed changes, caption_qa PASS, hand-off sent.**
- File: `abw12-seq03-short.srt`, 50 cues, 0 → **51.750 s**.
- Style: NORMAL yellow single-line.
- Baseline: **y1209** (same footage; the v1 measure stands).
- His changes to Sequence 03, now 19 clips:
  - 5.42-7.02 slowed to **0.7x** ("bench press kitna karte ho");
  - 29.33-31.02 slowed to **0.8x** ("kangla bh*rwa hai aapka larka");
  - 0.15 s trimmed off the head.
- How: no new transcription. Every cue, and every word in `words.json` and `codeswitch.json`, was mapped old cut → source → new cut. A clip with `sp` stores `i0` in sped time, so its source start is `i0 * sp`.
- v1 (51.083 s) is kept in `v1/`. `work/redecode.txt` and `work/probe.txt` still carry v1 times.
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
