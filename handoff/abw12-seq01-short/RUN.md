# RUN: abw12-seq01-short (@affanwizu captions, ABW12)

## ▶ STATUS: resume here
**2026-12-11: DONE, caption_qa PASS, hand-off sent.**
- File: `abw12-seq01-short.srt`, 94 cues, 0 → 91.567 s.
- Style: NORMAL yellow single-line (he said only "caps").
- Baseline: **y1198** (median chin y1083 + 115). The lowest chin is y1218 at 68.8 s, during the blank stretch where he holds the phone.
- Sequence: **ABW12 · Sequence 01**, 41 V1/A1 clips of `X:\Recordings\Btch 30 Nov\C1547.MP4`, 60 fps, nothing on A2+. Two clips (68.30-73.27) run at 4x.
- It was read only; nothing changed in Premiere.

## Content
- Avengers: Doomsday bookings exposed Karachi's cinemas, with people climbing over each other at Nueplex.
- The Bahria Town cinema's (Raiha) gold membership is a waste of money:
  - it took 14 calls to get through;
  - "VIP box available" for the 21st became "sold out" 2 minutes after his WhatsApp.
- He calls live as proof and gets the PTA message, then "no answer".
- Online, all the cinemas here are useless.

## Steps
1. `sequence_reference.py "Sequence 01"` into scratch (no earlier job), copied here. GATE A OK.
2. `chin-line.py` → y1083 → y1198.
3. `work/run_all.sh`: 9 windows, codeswitch ok. Probes are in `work/probe.txt` (8 spans).
4. transcript_check: DROP 66.28-76.95, which is the phone call. The raw was decoded in `work/probe_src.txt`:
   - 66.6-68.3 is the PTA caller-tune message (captioned);
   - 68.45-73.27 is 4x, with no readable words (blank);
   - 73.27-76.6 is the "jawab mausool ni ho rha" recording (captioned).
5. `captions.txt` → `build.py --y 1198 --srt --dur 91.567` → caption_qa **PASS**. Two CONNECTOR warns checked against the en listener.

## Flags for his ear
- 4.58 "2 4 din pehle": the listeners heard "bajaar din pehle"; en heard "a few days ago".
- 10.76 "world mai": heard as "baldu mai".
- 13.00 "ajeeb chhapri pana": heard as "chhabri bana".
- 40.70 "bole": heard as "milne / bulne".
- 58.70 and 80.88 "message kara": ur heard "kar rha".
- 59.32 "wo bol rahi": could be "rahe hain".
