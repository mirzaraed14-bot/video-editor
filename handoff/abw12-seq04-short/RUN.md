# RUN: abw12-seq04-short (@affanwizu captions, ABW12)

## ▶ STATUS: resume here
**2026-12-15: DELIVERED. caption_qa PASS, .srt sent.**
- File: `abw12-seq04-short.srt`, 40 cues, 0 → **37.750 s**. Style: NORMAL yellow single-line (he sent only the Sequence 04 tab).
- Baseline: **y1273** (median chin y1158 + 115). The zoomed clips (135-163 %) push the chin lower than Seq 03. Picture band y422-1498 (adjustment-layer crop 22 %), and the captions sit inside it.
- Read only; nothing changed in Premiere.

## Sequence
- 22 V1 clips of `X:\Recordings\PBU\C1551.MP4`, most at 1.1x, with slow-mos:
  - 1.70-3.55 at 0.8x;
  - 20.67-21.88 at 0.8x ("execution");
  - 24.38-26.05 at 0.8x;
  - 32.25-34.02 at 0.7x.
- 3.55-5.22 is a Doctor Doom still (Screenshot 2026-12-15 194753.png) with no voice; the caption is blank there.
- A2 is the WWE Undertaker theme, 0-35.17, and is not captioned. Black Video on V4 at 0.82-3.17, 19.45-22.13 and 31.18-33.72.

## Content
- Avengers Doomsday is out in 3 days, and he wants everyone to die:
  - Doom rips Spider-Man's webs out of his veins and strangles him with them;
  - Thor's hammer is next;
  - a Doom fart wipes out the Thunderbolts;
  - Shang-Chi gets soup thrown in his face;
  - Professor X is told to climb the stairs.
- The plan for the film: massacre, execution, kids crying and traumatized in the cinema. Let the Avengers win at first, then the Sentinels arrive in the last minute, and it ends on an MF DOOM song.

## Steps
1. `sequence_reference.py "Sequence 04"` into scratch, copied here. GATE A OK.
2. `chin-line.py` → y1158 → y1273.
3. ASR on a memory-starved PC (see LESSONS 2026-12-15):
   - `run_all.sh` failed twice (logs in `work/fail1/` and `work/run_all.log`).
   - `work/asr_once.py`: one load, then the decode, 4 ur/hi/en windows (`work/redecode.txt`), codeswitch, and ur alignment (`transcript/words.json`).
   - The decode was recovered from `work/asr_once.try2.log` → `work/segments.json`.
   - transcript_check: complete; the only silence is 3.50-5.23.
4. Five probes in `work/probe.txt`: 8.6-10.7, 19.2-21.8, 27.4-29.3, 13.5-16.2 and 20.5-21.95.
5. `captions.txt` → `build.py --y 1273 --srt --dur 37.75` → caption_qa **PASS**, with one CONNECTOR warning at 27.79: every listener, including codeswitch, heard Urdu "aisa ni hai".

## Flags for his ear
- 0.00 "avengers doomsday": every listener wrote "Doom se" / "Doom". Read as Doomsday because it releases 18 Dec, 3 days after this cut.
- 9.22 "thor ka hammer usi ka": the en windows heard "Thor's hammer", and ur/hi wrote "aur ka hammer". The last word was heard as kia/ke/ka, and the clip cuts right after it.
- 13.88 "shang-ching-chong ke munh pe": all three probes heard "shang ching chong", his riff on Shang-Chi. It's kept as said; it's a mock-Chinese phrase, so it's his call.
- 19.50 "massacre" and 20.60 "execution": the first decode's "aise karte hain" was "massacre" mis-split. Probes heard only massacre, then execution.
- 28.18 "doom ko shuru se / jita hai": ur heard "jita hai" and hi "jata hai". One probe heard "aisa liye" in place of "aisa ni hai".
- 23.64 "akre hue": ur "اکڑے ہوئے"; the en window heard "dumb".
