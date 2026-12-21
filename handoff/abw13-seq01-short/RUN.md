# RUN: abw13-seq01-short (@affanwizu captions, ABW13 Sequence 01)

## ▶ STATUS: resume here
**2026-12-21: DELIVERED. caption_qa PASS (no warnings), .srt sent.**
- File: `abw13-seq01-short.srt`, 135 cues, 0 → **117.100 s**. Style: NORMAL yellow single-line (he said "caps abw13").
- Baseline: **y1205** (median chin y1090 + 115; lowest chin y1237 at 76.8 s).
- Read only; nothing changed in Premiere.

## Sequence
- ABW13.prproj · Sequence 01: 62 V1 clips of `X:\Recordings\PBU\C1567.MP4`, 60 fps, no gaps.
  - Speed 1.15x, except five 0.8x slow-mo clips: 8.45, 13.90, 50.65, 61.60 and 87.30 s.
  - Position 0.5,0.5, Scale 100.
- A1 matches V1 (voice only). Nothing on V2+ or A2+. GATE A OK (audio 117.100 = cut).

## Content
- Avengers Doomsday spoilers: fun as entertainment, but the ending-explained videos are technically right.
  - Tony Stark brought back.
  - No epic fight sequences (black smoke).
  - Wanda captured off-hand; Loki killed off screen.
  - A rumoured 3-hour director's cut.
- The movie is Doctor Doom aura farming: Thor sees Stark's face and goes slack.
- Go for fun if you're not a Marvel fan. The ending was great: Battleworld, Sue Storm as Malice, Reed Richards a priest who glazes Doom.

## Steps
1. `sequence_reference.py "Sequence 01"` (ABW13.prproj) into scratch (abw13s01), copied here.
2. `chin-line.py` (cached env python) → y1090 → y1205.
3. `work/asr_once.py`: 73 segments, 12 windows (~11 s each, ~2.5-3.3 min per window), codeswitch and alignment → 529 words, last ending at 117.04. About 56 min end to end.
4. transcript_check: 3 DROPs (30.50, 33.90, 36.33). All were English stretches ("makes sense / fight sequences / which is very true / quote unquote epic sequence") that every window read.
5. Probes:
   - `work/probe.txt`: 4.6-6.0, 7.2-8.6, 22.1-25.0, 44.8-48.4, 50.3-52.1, 53.5-56.0, 75.0-76.9, 84.8-87.4, 89.0-93.9.
   - `work/probe-2.txt`: 52.0-55.0, 53.65-54.45, 91.7-93.5.
6. `captions.txt` → `build.py --style yellow --y 1205 --srt --dur 117.100` (cached build env) → caption_qa **PASS**.

## Flags for his ear
- 53.70 **"matlab bhaate ni yar"** (= it doesn't sit right).
  - First pass: ur "تھاتے/کھاتے نا یار", hi "खाते ना यार", en "they didn't eat".
  - Second pass: ur "پھاتے / بھاتیں نہیں", hi "भाते नहीं".
  - Every decoder has "-aate na(hi)". If it was "pata ni yar" or "ghatiya", change that word.
- 44.92 **"agar doom ne movie mai bola"**: hi (both passes) and the ur window read "doom ne"; the ur probe and the first pass read "tum ne". Kept "doom ne" because he says "aap", not "tum", to Marvel in the same sentence.
- 84.86 **"wo stark ka face dekhta hai"**: every decoder wrote "star". Read as Stark (Doom wears RDJ's face; Tony Stark is "ٹونی سٹار" at 17.0 s too).
- 92.76 **"ki movies ni dekha"**: decoders heard "kaha / kha / likha" (en "haven't seen"). Read as a clipped "dekha".
- 76.00 **"aap mujhse summary pucho"**: the first pass had "mujh se"; the ur windows "ise / hum ise", hi "मुश्चा". en "if you ask me the summary".
- 22.54 **"wapas lia hai"**: ur and hi (window and probe) both; the codeswitch heard "wapas le aaye".
- 5.30 **"dekh kar aya hun"**: ur heard "aaye hun"; written as standard "aya".
- 46.80 **"collect kare heroes waghera to"**: word order as ur and hi heard it; hi also has a "you know" before "collect".
- 13.30-15.64 quoted as his inner realization: “yar ye log to technically” / “sahi keh rhe hain”.
- Swears: "holy shit" plain (his past captions keep "shit"); "f*cking" starred (as ABW10 Seq 40).
