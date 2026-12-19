# RUN: abw12-seq06-short (@affanwizu captions, ABW12 Sequence 06)

## ▶ STATUS: resume here
**2026-12-18: DELIVERED. caption_qa PASS, .srt sent.**
- File: `abw12-seq06-short.srt`, 55 cues, 0 → **48.000 s**. Style: NORMAL yellow single-line (he said "caps").
- Baseline: **y1227** (median chin y1112 + 115; lowest chin y1192 at 21.8 s).
- Read only; nothing changed in Premiere.
- **2026-12-19 fix:** "yaar" → "yar" at 9.00 and 15.44 (his spelling: yar 69 vs yaar 3). The .srt was rebuilt, caption_qa PASS, and it was re-sent.

## Sequence
- ABW12.prproj · Sequence 06: 21 V1 clips of `X:\Recordings\PBU\C1560.MP4`, 60 fps, 1080×1920, no gaps.
- Every clip is at 1.1x except a 0.8x slow-mo at 9.10-11.77 (the mocking line "yaar aap to marvel larper ho bro").
- A1 is voice only. Nothing on V2+ or A2+.

## Content
- Since the Avengers Doomsday tickets went on sale, the Spider-Man Brand New Day "humiliation ritual" is back: people mock anyone who hasn't watched the last 150 movies.
- He defends them ("tumhare abbu ka card thori istemal kar rha hai"). He's a kind of larper too.
- What he has seen: Civil War, Ultron, Endgame, Infinity War, Loki, all the Spider-Man ones, Doctor Strange and Multiverse of Madness.
- What he hasn't seen: VisionQuest, WandaVision, Ant-Man, Deadpool & Wolverine, X-Men.
- You won't be clueless without the backlog, because you'll get the base concept. Just don't shout "who is this" in the cinema; for that, go watch the movies.

## Steps
1. `sequence_reference.py "Sequence 06"` into scratch (s06), copied here. GATE A OK.
2. `chin-line.py` → y1112 → y1227.
   - `uv run` failed ("too many temporary files exist at path …\uv\cache"), so I ran the script with its cached env's python, `uv/cache/environments-v2/chin-line-*/Scripts/python.exe`.
   - `build.py` ran the same way (`build-e7dc…`). `caption_qa.py` and `transcript_check.py` ran with plain python.
3. `work/asr_once.py` (copied from abw12-c1553-short): 25 segments, 5 ur/hi/en windows (`work/redecode.txt`), codeswitch, ur alignment → 228 words, last ending at 47.94. About 8 minutes in total.
4. transcript_check: complete.
5. Probes (`work/probe.txt`): 4.6-7.8, 7.4-9.4, 29.2-31.6, 30.8-34.2, 33.4-36.6, 45.6-48.0.
   - `work/probe-fullwindows.txt` is a first probe run that went wrong. The sed that set asr_once's window list also hit probe.py's `W =` line, so the probe re-read the full windows instead of the spans.
6. `captions.txt` → `build.py --style yellow --y 1227 --srt --dur 48.000` → caption_qa **PASS**.
   - Warn at 7.82 "lekin": the ur window heard it, but the codeswitch, the probe and hi/en all heard "taake" / "so that".
   - Warn at 36.75 "aisa": the line is "magar aisa ni ke aap", as said.

## Flags for his ear
- 5.82 **"pichli 150 movies"**: he says "dedh sau" (the probe ur heard "ڈیڑھ سو"; hi/en heard "dedh four" / "1.5-4"). Written as digits.
- 8.14 **"doomsday samajh len"**: en heard "doomsday"; ur heard "doons day".
- 24.20 **"wo bhi dekhi thi maine"**: two listeners heard "thi"; the codeswitch heard "dekhi nahi".
- 29.74 **"marvel deadpool wolverine to"**: all three listeners heard "marvel". A one-syllable false start ("ek/X") at 31.44 is not captioned.
- 34.90 **"unhone banai hai aise movie"**: kept "aise" as said, not "aisi".
- 15.44 **"jaane do yaar use"**: ur heard "ise", hi heard "yaaro se".
