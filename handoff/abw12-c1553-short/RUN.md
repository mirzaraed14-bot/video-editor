# RUN: abw12-c1553-short (@affanwizu captions, ABW12 "Sequence 03", new cut)

## ▶ STATUS: resume here
**2026-12-16: DELIVERED. caption_qa PASS, .srt sent.**
- File: `abw12-c1553-short.srt`, 85 cues, 0 → **86.650 s**. Style: NORMAL yellow single-line (he said "caps").
- Baseline: **y1225** (median chin y1110 + 115).
- Read only; nothing changed in Premiere.
- This is a NEW "Sequence 03" in ABW12.prproj from C1553.MP4. It is NOT the C1550 Sequence 03 in `abw12-seq03-short`, which is untouched. It's named after its source, like `abw11-c1526-short`.

## Sequence
- 29 V1 clips of `X:\Recordings\PBU\C1553.MP4`, all at 1x, with no gaps.
- A1 is voice only. Nothing on V2 or above.

## Content
- The Pakistani (Urdu) content market has huge potential next to English. Most influencers make edits, fit checks, get-ready-with-me videos and family vlogs, and few make value-based content.
- He is the proof: 57000 followers on 20 % effort (music, cuts, captions from Claude).
- Bring something unique that people can benefit from. Give him only the Urdu page and he'll show 50000 followers a month.
- Someone is coming who will roll over all these creators, and it could be you. It's an untapped market, and he's not talking about one-hit wonders.

## Steps
1. `sequence_reference.py "Sequence 03"` into scratch (s03new), copied here. GATE A OK.
2. `chin-line.py` → y1110 → y1225.
3. `work/asr_once.py` (the single-load chain from abw12-seq04-short, at 4 threads this time because memory was free):
   - the decode, 9 ur/hi/en windows (`work/redecode.txt`), codeswitch, ur alignment;
   - about 12 minutes in total;
   - transcript_check: complete.
4. Five probes (`work/probe.txt`): 2.4-7.6, 16.8-20.7, 38.7-42.6, 43.9-47.5 and 52.4-55.0.
   - One code-switch probe at 38.6-41.2 (`work/cs_probe.txt`) only echoed the prompt, so it was not used.
5. `captions.txt` → `build.py --y 1225 --srt --dur 86.65` → caption_qa **PASS**.
   - One SPELLING fix: "kar rahe" → "karhe".
   - One CONNECTOR warning at 39.52 ("shayad").

## Flags for his ear
- 6.99 "aapki sochen": ur heard "aap ki soche" and hi "aapki sochiye". It could be "aapki soch se..." or "aap sochen".
- 17.08 "hard process": all three listeners wrote "hot process". Read as "hard" from the sense.
- 38.94 "or isse shayad nearly": ur/hi heard "shayad nazar nahi hai" and en heard "nearly 10,000". caption_qa flags "shayad" as a possible "most likely".
- 44.98 "cuts lagao": the probes heard "lagao" and the first window heard "lagata hun".
- 45.50 "captions claude deta hai": ur heard "claude" and hi heard "plot".
- 74.17 "rol dega sab": ur "روڑ دے گا"; en heard "give you a hard time".
- 80.12 "untapped AF market hai": AF is kept as the acronym, not starred.
- "par" vs "pe": "par" where the hi listener also wrote पर (22.6, 49.5, 81.8, 82.2) and "pe" elsewhere.
