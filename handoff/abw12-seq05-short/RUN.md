# RUN: abw12-seq05-short (@affanwizu captions, ABW12 Sequence 05)

## ▶ STATUS: resume here
**2026-12-19: DELIVERED. caption_qa PASS, .srt sent.**
- File: `abw12-seq05-short.srt`, 61 cues, 0 → **50.417 s**. Style: NORMAL yellow single-line (he said "caps").
- Baseline: **y1237** (median chin y1122 + 115; lowest chin y1221 at 42.3 s).
- Read only; nothing changed in Premiere.

## Sequence
- ABW12.prproj · Sequence 05: 22 V1 clips of `X:\Recordings\PBU\C1552.MP4`, all at 1x, 60 fps, no gaps.
- V1 sits at Position x 0.3926, with the picture shifted left.
- A1 is voice. It is a mix of C1552.MP4 and `X:\Recordings\PBU\C1552 Audio Extracted.wav` (different in points from the picture; his edit). The captions follow the A1 audio.
- A2 is a Dolla $ign instrumental, not captioned.
- V2 is `Screenshot 2026-12-19 194946.png` at 9.37-14.35: an AI answer about Pakistanis pursuing a master's out of social pressure and fear of unemployment.
  - It is scaled 83 % and centred at y1432, so the strip spans y1377-1487. That is below the caption line at y1237, so they don't overlap.

## Content
- Lots of people wrap themselves in a master's degree like a blanket: "graduate with no job and the taunts start", so they apply right away.
- The education system is a bubble with no reality checks.
- A master's buys silence from relatives ("kia kar rha hai aapka larka" / "masters kar rhe hain bhai").
- A good job, a high-paying skill or a business is way harder than a master's.
- Sadly, that degree only helps people who actually do it for the work.

## Steps
1. `sequence_reference.py "Sequence 05"` into scratch (s05), copied here. GATE A OK.
2. `chin-line.py` → y1122 → y1237. It ran through the cached env's python (see the 2026-12-18 LESSONS entry).
3. `work/asr_once.py`: decode, 5 windows, codeswitch and alignment → 235 words, last ending at 50.36. About 8 minutes. The ur window 19.5-30.5 hallucinated ("جو بہترین باتیں ہیں"), so hi, en and the probes carried that stretch.
4. transcript_check: complete.
5. Probes (`work/probe.txt`): 6.8-9.8, 17.6-20.4, 19.2-24.6, 24.2-27.4, 27.2-31.2, 46.3-50.417.
6. `captions.txt` → `build.py --style yellow --y 1237 --srt --dur 50.417` (cached build env) → caption_qa **PASS**.
   - Warn at 1.60 "hold": codeswitch heard "blanket hold lete hain"; ur and hi heard "orh/oadh" (the idiom "blanket orhna").
   - Warn at 36.34 "yeah": see flags.
7. Spelling: "yar", "pese", "kese" and "nokri" are his. caption_qa now enforces yaar → yar, paise → pese and kaise → kese. Seq 06 had "yaar" twice, now fixed and re-sent.

## Flags for his ear
- 36.30 **"or building a good business"**: en heard "or", codeswitch heard "yeah", ur heard "you are building".
- 31.14 **"aap job ni hogi"**: both ur and hi heard "aap", not "aapki". Kept as said.
- 21.08-23.30 **"to ye pese kese banaya hai / to ye to wo / masters kar rhe ho"**: ur heard "masters kar rahe hain", hi heard "kar rahe ho aap". Possibly the questions people ask, but not quoted, because it's not clearly speech.
- 29.66 **"bhai chahye yar"**: ur and hi heard "chahiye yar"; codeswitch heard "ye hai". Put inside the parents' quoted answer.
- 7.80 / 8.48 **"apply karte the / foran karte the"**: ur and hi agree "karte the"; codeswitch heard "kar dete hain".
- 18.28 **"thori itne mile hue hote"**: as said.
