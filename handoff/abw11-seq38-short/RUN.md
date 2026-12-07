# RUN: abw11-seq38-short (@affanwizu captions, ABW11)

## ▶ STATUS: resume here
**2026-12-08: DONE, caption_qa PASS (no warnings), hand-off sent.** `abw11-seq38-short.srt` has 41 cues covering 0 → 47.800 s. Style: NORMAL yellow single-line (he said only "caps"). Baseline **y1211** (median chin + 115).

Sequence: **ABW11 · Sequence 38**, 15 V1/A1 clips of `X:\Recordings\Btch 30 Nov\C1527.MP4` at 60 fps. A2 holds a music bed (Talha Anjum "Hold Out" instrumental, 0 → 30.53 s), which is not captioned. It was read only; nothing changed in Premiere.

## Content
- Your parents shouldn't have to tell you "focus on work, focus on studies". If you get taunted for it, you're not on the right track.
- Generational success comes from what you're locked in on by yourself.
- TikTok and YouTube pay crores, and your own field has opportunities too: you just don't know it yet.
- Pick the thing you'll wake up and start working on by yourself.
- The ending loops back into the opening line.

## Timeline gap
30.53 → 38.32 s (7.8 s) is EMPTY on every track: no V1/A1 clip, and the music ends at 30.53. It is digital silence (-91 dB). The caption is blank there (`@30.53 |`). This is named in the hand-off in case he means to put something in it.

## Steps
1. `sequence_reference.py "Sequence 38"` → 47.800 s, GATE A OK, 1 timeline gap.
2. `chin-line.py` → y1211.
3. `work/run_all.sh`: transcribe ok, 5 ur/hi/en windows (`work/redecode.txt`), codeswitch ok.
4. `transcript_check.py`: SILENCE 30.50-38.32. Checked with `volumedetect`: -91 dB, a true gap (see LESSONS 2026-12-08).
5. `captions.txt` → `build.py --y 1211 --srt --dur 47.8` → caption_qa **PASS**.

## Flags for his ear
- 12.62 "dil ni jata": could be "chahta".
- 16.94 "kisi ko aapko": the hi listener heard "isi ko".
- 38.90 "karni parti hai": the ASR wrote "barhti".
- 4.18 the "ye, ye sab" stammer is captioned once.
- 47.10 his last word is cut by the loop; the caption ends on "lene ni".
