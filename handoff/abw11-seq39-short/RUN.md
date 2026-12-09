# RUN: abw11-seq39-short (@affanwizu captions, ABW11)

## ▶ STATUS: resume here
**2026-12-10: DONE, caption_qa PASS, hand-off sent.**
- File: `abw11-seq39-short.srt`, 46 cues, 0 → 46.367 s.
- Style: NORMAL yellow single-line (he said only "caps").
- Baseline: **y1160** (median chin y1045 + 115; lowest chin y1085 at 11.8 s, clear).
- Sequence: **ABW11 · Sequence 39**, 18 V1/A1 clips of `X:\Recordings\Btch 30 Nov\C1529.MP4`, 60 fps, nothing on A2+.
- It was read only; nothing changed in Premiere.

## Content
- Study at uni only for the degree ("just let me pass") and your salary most likely isn't special.
- The people who weren't toppers but did extracurriculars in their field earn significantly more than those who just passed. That means events, posting on LinkedIn consistently, and freelancing during the semester.
- His own outcome would have been the same if he hadn't switched.
- Universities aren't fully equipped to make you.

## Steps
1. `sequence_reference.py "Sequence 39"` into scratch (no earlier job), copied here. GATE A OK.
2. `chin-line.py` → y1045 → y1160.
3. `work/run_all.sh` was interrupted when the session ended (see LESSONS 2026-12-10).
   - On resume: no decoder alive, so the stale `.asr-lock` was removed and the run re-launched.
   - Result: 5 windows, codeswitch ok.
   - transcript_check: complete.
4. Probes (`work/probe.txt`): 8.4-13.4 and 5.4-8.0.
5. `captions.txt` → `build.py --y 1160 --srt --dur 46.367` → caption_qa.
   - Fixed: karhe (spelling), and a 6-word line split.
   - Two ENGLISH warns dismissed (codeswitch only).
   - Result: **PASS**.

## Flags for his ear
- 9.44 "dimagh hota hai yar": the listeners heard "hota hai", "milta hai" and "bahut hai"; English heard "I used to think".
- 11.60 "hamare batch mai": every listener heard "base/bes". I wrote "batch".
- 6.82 "koi khas ni hui": heard the same three times, though "hogi" would fit the sense.
- 12.94 "wo as such": ur heard "unhone".
- 25.68 "semester ki during": as said.
