# @affanwizu: per-reel procedure

## 0. FULL EDIT from a raw take (the creator hands over a sequence with ONE uncut take)
First run 2026-09-19 (ABW6 · Sequence 18 → `projects/dowry-beggars`). The fast path, in order:
1. Read the sequence (V1/A1 clips, source paths, Motion). Clone it as `<name> RAW (backup)` first.
   Hardlink the raw into `projects/<job>/raw/` (same drive = instant; `ln`, never move).
2. `WHISPERX_DEVICE=cpu transcribe.sh <job> --lang ur` whenever the GPU is busy (nvidia-smi > ~5 GB used).
   ~4 min for a 2.5 min take. In parallel: an `en` faster-whisper pass for meaning (it TRANSLATES, it does
   not romanize; still enough to read the retakes).
3. Author `cuts.json`: last take of every repeated line, the graft on mid-line restarts, end chatter dies.
   `RENDER=0 splice.sh` → `PYTHONUTF8=1 POLISH_TAIL_MS=20 POLISH_LEAD_MS=15 polish-boundaries.py` (the creator's tight
   edges) → `RENDER=0 splice.sh` → `dead-air-qa.py`. Open the hook on its strongest word (drop a leading "agar/aur").
4. Fresh-eyes: script-flow + mechanical (slice re-ASR) subagents, Sonnet, in the background.
   Urdu note for the flow reviewer: a trailing "agar …" clause belongs to the sentence BEFORE it (not dangling).
5. Replay into the creator's sequence: picture from the MP4 on V1, sound from the creator's extracted WAV
   on A1 (sample-identical to the MP4 audio, checked), then build the rest of the stack from [`reel-recipe.md`](reel-recipe.md):
   Scale 125 / Position x ≈ face + 50 px right, Black Video on V2 (36 %, end fade), Adjustment Layer crop 17/16 on V3,
   3 punch-ins (155–170) on the insult / one-word payoff / closing punchline. Propose a title and ask for the song.
6. Captions: `python presets/instagram/affanwizu/cut_reference.py projects/<job> --scale 125 --x <x>`
   → `projects/<job>/captions/` is a normal caption job (steps 3–5 below), then
   `build.py <job>/captions --style yellow --srt --dur <sequence end>` → an EDITABLE caption track (.srt):
   the creator drags it onto the sequence at 00:00 and applies the "affanwizu yellow" Track Style. No render.

## Captions only (the creator hands over a finished cut)

The creator hands over a **finished cut**. We return the same cut with captions, and touch nothing else.

## 1. Intake
- **Read the sequence before trusting its name, every time, even one already delivered** (a rule since the second
  repeat, 2026-12-08). He reuses tabs: "MJ Showed His Mother" held a new Urdu reel (11-08), and "Sequence 38" was re-cut
  with a different take after its captions shipped (12-08). Run `sequence_reference.py` into a scratch folder and diff
  `sequence.json` against the existing job. If it is the same, re-send the .srt. If it differs, open a NEW job named after
  the source (`abw11-c1526-short`), never overwrite the delivered one.
- Job name = the reel's topic, kebab-case (`never-insult-the-little-ones`), never the file name.
- **Copy** the cut into `projects/<job>/raw/` (never move it). It must be the ONLY video in `raw/`,
  exported **without** captions, 9:16 (1080×1920; a 4K export renders the same look at 2×).
- Confirm the language: these reels are Urdu, but the shoot folders also hold English GTA takes.
  If in doubt, listen to a few seconds, or let Whisper detect it (Urdu often reads as `hi` or `ur`).

## 2. Transcribe (once)
```bash
.claude/skills/rough-cut/scripts/transcribe.sh projects/<job> --lang ur
```
→ `transcript/words.json`: Urdu-script words with frame-accurate timings (10 s chunks; the 30 s
default dropped 10 s of speech on balcony).
With After Effects / Premiere open the GPU is full and this crawls: prefix `WHISPERX_DEVICE=cpu` (~90 s for a 40 s reel).

**The cut lives in Premiere (the usual case):** one command reads the sequence through the bridge and
rebuilds it into `raw/` (gaps kept, sample-exact audio, Gate A checked, `--dur` printed):
```bash
python presets/instagram/affanwizu/sequence_reference.py "Sequence 31" projects/seq31-short
```
Then transcribe that. Gaps in the sequence stay gaps; a title stretched past the cut on V2 doesn't extend it.
Speed-changed clips are played at their own speed (Premiere reports their in point divided by the speed: ABW10 Seq 12),
and the tool aborts if any clip returns less audio than it fills on the timeline. **The first caption line starts at
`@0.00`, never an empty line:** Premiere lays an .srt's first cue at the drop point, so a late first cue shifts them all.

**Then the English listener** (every job, ~1 min per minute of audio on CPU):
```bash
python presets/instagram/affanwizu/codeswitch_pass.py projects/<job>     # → transcript/codeswitch.json
```
The Urdu pass translates or drops his English connectors. This second pass re-decodes every ≤10 s stretch
with a code-switched prompt so English stays English. It hallucinates sometimes, so it is never the transcript:
`words.json` stays the timing backbone, and this pass only answers "was English said here?".

**GATE A — the rebuild must equal the sequence end.** `sum(clip durations)` is NOT the sequence
length: a concat of the clips silently closes every gap, and then every caption after the first gap
is early by the gap. Compare `ffprobe` duration against the sequence end BEFORE transcribing; if it
is short, insert `color=black` + `anullsrc` for each gap (seq17: one 3.27 s gap at 175.4 s, rebuild
181.65 → 184.93 s, sequence 184.92). A frame of rounding is fine; a tenth is not.

**GATE B — prove every silence is silent, INCLUDING the tail after the last word.** One command does it (after
`codeswitch_pass.py`): `python presets/instagram/affanwizu/transcript_check.py projects/<job>` prints every DROP, the
dropped ENDING, every LOOP and every true SILENCE (end the caption there), with what the English listener heard in each
bad window. Exit 1 = re-decode those windows before writing. By hand, the same check is: WhisperX drops speech in long Urdu takes without any
warning, and a dropped span looks exactly like a pause in `words.json`. For EVERY speech gap > 1.5 s:
```bash
ffmpeg -hide_banner -nostats -ss <t> -t <len> -i <cut> -map 0:a -af volumedetect -f null NUL 2>&1 | grep mean_volume
```
Real silence reads ≈ −55 dB. Anything near the take's speech level (≈ −26 dB) is **dropped speech** —
re-decode that span (faster-whisper, `language="ur"`, `vad_filter=False`, `word_timestamps=True`) and
splice the words back in. Seq17 hid 11 s of dialogue in two such gaps, including the reel's core stat.
**The ending is the usual victim** (Seq 17 and Seq 20 in a row): WhisperX drops the second-last sentence and squeezes the last one 3–4 s early, so `words.json` ends before the cut does. Whenever the last word ends > 1 s before the sequence end, re-decode the final 6–10 s wide and time the closing lines from that (`@<sec>` keys). Re-decode a WIDE, well-bounded span: short windows hallucinate (a 3.4 s slice invented a sentence that
a 16.5 s slice around it disproved).

## 3. Draft the phrasing
```bash
uv run presets/instagram/affanwizu/build.py projects/<job> --prep
```
→ `captions.draft.txt`: the Urdu words grouped by pauses, each line keyed by the `<word#>` it starts on.
This draft is only a timing scaffold. The phrasing in it is mechanical.

## 4. Write `captions.txt` (Claude)
Rewrite the draft as Roman Urdu, one caption per line, in the creator's spelling ([`roman-urdu.md`](roman-urdu.md)):
```
0   | mere physics ke teacher ne mujy
6   | aik baar kaha tha puri class ke saamne
14  | ke mai waiter banunga
@12.60 | aik larki ne na          # '@seconds' when Whisper missed the word the line starts on
```
- **Phrasing** = the creator's: a natural spoken phrase, usually 3–5 words, never over ~38 characters
  (one line, never wrapped). A word said alone between pauses gets its own line (`to`, `jo`).
- A line switches on the **start of its first word** and holds until the next line. There is never a
  gap, and the first line shows from frame 0.
- Fix Whisper's mishears from context (teacher, bezti, balcony, mentally…). **Show the creator every
  word you were unsure of.** Don't guess silently.
- **English = what he SAID, never the Urdu Whisper wrote in its place** (the creator's #1 complaint,
  2026-10-01). Write with `codeswitch.json` open next to `words.json`: every English word it heard goes into
  the caption in English. Whisper's usual stand-ins: ایسا = *doesn't mean*, ایسی طرح = *it's just that*,
  خاص طور = *especially*, اسی طرح = *etc*; its usual drops: *most likely*, *but*, *as such*, *believe me*.
  When the two listeners disagree, re-decode that span WIDE with `language="en"` and decide by ear.
- **Quoted speech** (a boss, an ad, his inner voice) gets quotes, one pair per line. **Repeats** (`bohat bohat
  bohat`) are counted by ear: Whisper collapses them.
- **Spelling** = the 🔒 table at the top of [`roman-urdu.md`](roman-urdu.md) (aapko, isme, or, kia, lye, chahye,
  hazar, lac, digits). `caption_qa.py --fix` applies it.
- Style: `--style white` (commentary/rant reels) or yellow (aesthetic deep talks). Say which in the hand-off.
- Repeated line across takes → caption what's in the cut. (The cut is theirs, so retakes are already gone.)

## 4b. QA gate: must PASS before anything goes to the creator
```bash
python presets/instagram/affanwizu/caption_qa.py projects/<job>          # after build.py --srt
python presets/instagram/affanwizu/caption_qa.py projects/<job> --fix    # respell captions.txt in their typing, then rebuild
```
- **FAIL hanging caption** = Whisper dropped words under that line (it measures speech with a separate
  detector, so it can't be fooled by the transcript). Re-decode that span WIDE with `language="ur"` AND
  `language="en"`, add the missing line(s), rebuild, re-run. On its first run it found three real drops in
  shipped work: Seq 17 "2 million followers" and "she is the attraction, right? she is the marketing",
  Seq 11 "founder explains the science of perfumes in an entertaining way". Zero false alarms on the
  creator's own 211 lines.
- **warn CONNECTOR / LONG WORD** = listen to that spot and caption the English he actually said.
- **warn SPELLING** = `--fix`. Resolve every warning or say in the hand-off why it stays.

## 5. Review sheet → creator
Send the lines with their timings (`build.py` prints the sheet) before rendering anything long.
Spelling fixes go back into `captions.txt`, and any NEW rule goes into `roman-urdu.md` + `LESSONS.md`.

## 6. Render
```bash
uv run presets/instagram/affanwizu/build.py projects/<job>            # burned → outputs/<job>.captioned.mp4
uv run presets/instagram/affanwizu/build.py projects/<job> --alpha    # transparent layer → hf-graphics/captions/renders/captions-alpha.mov
```
Burn = a finished file to post. Alpha = a ProRes 4444 layer the creator drops over their own timeline.
`--title "…"` adds the top title in the same style (off by default: the title is theirs).
`--until 10` = quick preview.

**Into Premiere:** import the alpha layer into a "Claude captions" bin and `overwriteClip` it at 0 on
the TOP EMPTY video track of the creator's sequence (never a track with clips on it), then read it back.
Don't save their project for them.

## 7. Hand-off
Copy the deliverable to `~/Downloads/`. Then log what the creator changed in [`LESSONS.md`](LESSONS.md).
