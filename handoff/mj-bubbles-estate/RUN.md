# RUN: mj-bubbles-estate (AW Short, "Michael's Estate Still Feeds Bubbles")

## ▶ STATUS: resume here (15 Dec 2026 ~08:00, RAW CUT PLACED AND CHECKED; waiting for Affan's creative direction)
- **Sequence** `Michael's Estate Still Feeds Bubbles - raw cut` (same-named bin), ABW12, 1080x1920 @60, **33.967 s**,
  V1/A1 11 pieces, V2 2 muted covers, 18 markers. **Not saved, not exported.** His active sequence ("Sequence 03") and
  playhead restored, ticks identical; "Sequence 02" untouched.
- **After this hand-off: no write to the sequence without his go.** Never re-run `run_window.py --run`.
- **Affan's go for placing (typed here, verbatim):** "Wait hold on why are you making the actual edit You're supposed to
  give me the raw build". This lifted the film-gate stop.
- **One open question to him:** tighter crop on the film row to take the watermark out (window 524x930 from the top,
  centre x ~930 for the Michael shot), or a cleaner copy. Not applied: it is a crop aimed at a mark (logo rule).

## Sequence as placed (word for word)
| Row | Timeline s | Source | Words |
|---|---|---|---|
| 1 HOOK | 0.00-8.37 | KIIS 653.98-662.35 | HOST: "Is Bubbles still alive in a retreat somewhere?" PRINCE: "Yes. He's at the Great Ape sanctuary, I believe in Florida. My father's estate still pays for his food." |
| F FILM | 8.37-13.20 | copy 1, 81.07-85.90 | MICHAEL: "I want you to meet my new friend, Bubbles." (at 10.72-12.94) |
| 2 | 13.20-21.10 | HOT 127.37-135.27 | HOST: "I mean, your dad really loved monkeys, huh? What was the monkey thing? What was that about?" PRINCE: "He loved animals as a kid. You know, I think his first pets were two rats." |
| 3 | 21.10-28.00 | HOT 162.25-169.15 | PRINCE: "Yeah, but then I guess as, you know, he was making more money, making more music, he was able to buy more animals, you know." |
| 4 END | 28.00-33.97 | KIIS 662.95-668.92 | PRINCE: "I am told he likes it in a backpack. I'm not sure why, but I've been told he likes to have his food given to him in a backpack." |

## Checks (15 Dec)
- `verify.py`: 0 mismatches (premiere/READBACK.md). Flash/hole: none. Sound sync film/KIIS/HOT: 0.0 ms.
- Mix from readback: -17.06 LUFS, peak -1.80 dBFS. Per source after the bake: KIIS -17.00 (+2.2 dB), HOT -17.02
  (+10.0 dB), film speech -17.00 (+20.3 dB). Rows: 2a plays hot (-12.8, the co-host's own delivery); Fa is ambience only (-28.5).
- Source share (`source_share.py`): Hotboxin 43.6 % (23.3 + 20.3), KIIS 42.2 %, film 14.2 %.
- Re-transcribed timeline sound (`asr/readback.txt`): the brief's words. The whole-mix pass heard row 2's opening as
  "You really love monkeys"; the isolated pass (`asr/row2_open.txt`) heard "I mean, your dad really loved monkeys, huh?".
  Row 2 starts 13 ms before the first sound.
- Framing sheet `proof/framing_full.jpg`: faces in every row; no child in the film shots (family = adult actors).

## Film lip sync inside the upload: NOT settled (copies match their sources at 0.0 ms; this is about the upload itself)
- Cuts against sound: copy 1's picture cuts sit ~0.15 s later than the cinema recording's (14 cuts, 81-125 s, -130 to
  -186 ms). `lipsync.py`: -200 ms on the naming line (corr 0.53), +80 ms on "...testing on animals" (corr 0.17, weak).
- By eye (`proof/film_mouth_bubbles.jpg`): the lip closures on "Bubbles" fit no offset. A cinema recording can carry
  its own offset, so neither copy is ground truth. Told Affan to watch that word once; no change made.
- 83.87 and 84.37 flagged by the low-threshold scene pass are movement, not cuts (`proof/film_mid_checks.jpg`,
  `proof/film_cut_261_262.jpg`).

## Differences from the brief
- **Film copy fails the gate** (all three did): "Spidey's film vault" watermark, partly in frame on the family and Michael
  shots, inside the bottom 300 px band; face softer than the interviews. No clean copy exists among the three.
- Row F opens on Michael hugging Bubbles (81.07), so the line starts 2.4 s into the row; marker TRIM OPTION at 9.63 s
  (start on the family shot instead). Film row split in three on the film's own cuts (position only).
- No music under the film line (measured on copy 1 only). Film sound raised 20.3 dB.
- Row 1 out 662.35, not ~661.8 (which cuts "food."). Row 2 keeps the source's "I mean,". Row 3 source cuts covered on V2.
- Film is 14 % of source share (brief ~12 %); length 34.0 s (brief 34-37).
- In frame on Hotboxin: TYSONPRO bar and "HOTBOXIN' PODCAST" watermark. On KIIS: mic-arm text and shirt logos, partly.

## EAR CHECK spots (all marked on the timeline)
Row 1 start and end · row 2 start ("I mean,") and end ("rats.") · row 3 start and end · row 4 start and end.

## Film line (copy 1), lines after it (not built; marker at 13.05 s)
"I rescued him from this awful place, you know, where they do testing on animals." 88.30-92.18; "Welcome to the family."
93.30-94.16; "they either hide or they attack" 117.3-118.8.

## Files
`analysis/film_row.json` (film row) -> `make_cutjson.py` -> `level.py` -> `plan_cut.py` -> `premiere/run_window.py --run`.
`premiere/plan.json` = what was placed; `premiere/plan.noF.json` = the plan without the film row. Film copies in `src/`.

## Log
- 15 Dec: read the rules, brief, SESSION-START, SOP, lab-notes (12-11 on) and the kit `projects/speed-teacher-worst-student/`. Cost quote ~1.5 % of the week.
- 05:46 I wrote `youtube.BLOCKED` BY MISTAKE (my grep matched yt-dlp's "Confirm you are on the latest version" warning). Told the hub; it was cleared. Regex fixed in `dl/`.
- ~06:15 stopped at the film gate (A crop / B interviews only / C another copy); format 270 = 137 frame for frame.
- HOT offset: my own word pass lands on the brief's times, so offset 0.
- A/V check: KIIS and Hotboxin carry a stray first audio pts (0.0227, dts 0), but mezzanines and level-baked files are
  0.0 ms against a sample-counted decode. No rebuild needed.
- 07:52 placed (window 10 s of bridge work; commit 8.1 GB, free RAM 8.3 GB). Dialog watch started and stopped by the script.
