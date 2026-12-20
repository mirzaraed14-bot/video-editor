# RUN: abw12-seq08-short (@affanwizu captions, ABW12 Sequence 08)

## ▶ STATUS: resume here
**2026-12-20: DELIVERED. caption_qa PASS (one allowed HANGING), .srt sent.**
- File: `abw12-seq08-short.srt`, 45 cues, 0 → **41.317 s**. Style: NORMAL yellow single-line (he said "caps").
- Baseline: **y1228** (median chin y1113 + 115; lowest chin y1228 at 35.8 s).
- Read only; nothing changed in Premiere.

## Sequence
- ABW12.prproj · Sequence 08: 20 V1 clips of `X:\Recordings\PBU\C1555.MP4`, all at 1x, 60 fps, no gaps.
- A1 is voice only. Nothing on V2+ or A2+.

## Content
- Creators post their own edits, a song and camera rolls. That's ego stroking: nobody shares "this guy made his edit" to their story, so 3 lac views bring 30 followers.
- His content gets shared because he doesn't talk about himself; he gives an incentive. "aaj maine ye ye ye kia" gets "hum kia karen".
- Think like a salesman: make videos people rewatch, share because they're relatable, and like. Then the others cry that their followers are low.

## Steps
1. `sequence_reference.py "Sequence 08"` into scratch (s08), copied here. GATE A OK.
2. `chin-line.py` (cached env python) → y1113 → y1228.
3. `work/asr_once.py`: 22 segments, 4 windows, codeswitch and alignment → 171 words, last ending at 41.26. About 13 minutes, slower than usual: about 2.5 min per window.
4. transcript_check: one DROP at 29.62-30.80, a gap in the alignment. Every window and probe heard "perspective se socho aap" there, so it is captioned.
5. Probes (`work/probe.txt`): 11.6-13.8, 22.6-26.0, 28.3-32.4, 32.8-34.6, 39.6-41.317.
6. `captions.txt` → `build.py --style yellow --y 1228 --srt --dur 41.317` (cached build env) → caption_qa:
   - It FAILED HANGING at 16.77 "mera content alhamdulillah" (2.17 s for 3 words).
   - The 100 ms loudness profile shows continuous speech (mera content 16.9-17.8, a dip, alhamdulillah 18.0-18.8): 9 syllables in 1.9 s. All four readings have exactly these words.
   - Allowed in `qa-allow.json` with that reason → **PASS**.

## Flags for his ear
- 30.28 **"socho aap aise mai"**: ur, hi and the codeswitch all wrote "aisi mai"; I read it as "aise mai" (= in that case). en: "Think from the salesman's perspective. What videos should I make…".
- 11.86 **"kon sochta hai aise yar"**: the windows had no "hai"; both probes and the codeswitch did.
- 7.90 **"ye maine story pe share karni hai"**: "maine" as said (not "mujhe").
- 26.26 **"ye ye ye kia"**: 3 "ye" (ur); en heard 4 "this", the last being "kia".
- 39.96 **"follower kam aa rhe hain hamare"**: singular "follower", as said.
- 13.72 **"unke honge / 3 lac views honge"**: "teen lakh" written as digits plus "lac".
