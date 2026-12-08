# RUN: abw11-c1526-short (@affanwizu captions, ABW11)

## ▶ STATUS: resume here
**2026-12-08: DONE, caption_qa PASS, hand-off sent.**
- File: `abw11-c1526-short.srt`, 38 cues, 0 → 38.550 s.
- Style: NORMAL yellow single-line (he said only "caps").
- Baseline: **y1215** (median chin y1100 + 115). The lowest chin is y1226 at 0.8 s, where he dips; it stays above the type.
- Sequence: **ABW11 · Sequence 38**, re-cut. 18 V1/A1 clips of `X:\Recordings\Btch 30 Nov\C1526.MP4`, 60 fps, nothing on A2+.
  - The sequence end reads 86.33 s, but no clip runs past 38.55.
  - It was read only; nothing changed in Premiere.

## Why a new job
"Sequence 38" first held 15 clips of C1527, delivered earlier today as `abw11-seq38-short`, which is untouched. His second "caps" on the same tab read back a different cut. Per PLAYBOOK § 1, this job is named after the source.

## Content
- He can't speak for girls, but boys shouldn't be "chhui mui".
- A privileged kid who temporarily lands somewhere underprivileged, or in a rickshaw, shouldn't go "uff allah, oh bhai, mujhse ni ho rha". The reverse holds too.
- You should morph into your surroundings: not everything is about you, and you shouldn't have one mode. Otherwise you'll be called "mummy daddy".

## Steps
1. `sequence_reference.py "Sequence 38"` into scratch, diffed against `abw11-seq38-short` (all clips differ), then copied here. GATE A OK.
2. `chin-line.py` → y1100 → y1215.
3. `work/run_all.sh`: transcribe ok, 4 windows, codeswitch ok.
   - transcript_check: DROP 21.48-22.67.
   - codeswitch hallucinated 9.6-30, so that span was timed from the windows.
   - Probes (`work/probe.txt`): 26.6-30.2 and 1.8-4.6.
4. `captions.txt` → `build.py --y 1215 --srt --dur 38.55` → caption_qa.
   - HANGING on "underprivileged environment mai", split 2+2.
   - Result: **PASS**.

## Flags for his ear
- 2.38 "larkon ko na": only the hi listener heard "na" (twice, in the window and the probe).
- 28.44 "karna aana chahye": the hi listener heard "aana" twice; ur heard "karna chahye"; en heard "should be able to".
- 0.00 "behalf pe": could be "par".
- 31.19 "samjhe": ur heard "samjhiye".
