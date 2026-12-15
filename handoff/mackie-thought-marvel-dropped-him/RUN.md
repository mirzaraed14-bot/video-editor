# RUN: Mackie Thought Marvel DROPPED Him (Abundance Wisdom Short, Hook B)

## ▶ STATUS: resume here
- **14 Dec 2026, 19:41: the raw cut is placed. STOPPED: wait for Affan's go.** Sequence `Mackie Thought Marvel DROPPED Him - raw cut` (bin of the same name) in `ABW12.prproj`, **not saved, nothing exported**.
- Read-back PASS (`premiere/READBACK.md`): 14 clips on V1/A1, 4 covers on V2, 27 markers, 41.333 s. His sequence "Michael Jackson's Daughter Refused - raw cut" and his playhead restored (ticks identical). His "Sequence 02" untouched.
- Nothing more is written to that sequence without his go. Not started: captions, labels, SFX, grade, zooms, head lock, the full edit.
- If Premiere closed without a save, the sequence is gone: rebuild with `python -I premiere/run_window.py --run` (inputs below; nothing needs redoing).

## Affan's go
"Go with Hook B, build the Mackie raw cut" (14 Dec, typed in the aw-doom14 session).

## The raw cut as placed
| Row | Timeline | Source | Words |
|---|---|---|---|
| 1 | 0.00-3.82 | Fandango | Damn. Like, they're getting rid of me, man. I don't even cause no trouble. |
| 2 | 3.82-9.75 | Fallon | Mackie was the first one to show up. And I said, hey, man, you know, isn't that scene fantastic? And he said, what scene? |
| 3 | 9.75-12.98 | Fallon | So I ran to my room, and I got the scene, and I gave it to him. |
| 4 | 12.98-23.38 | Fandango | So me, thinking they killed me off... I'm reading the scene between us and he goes, he hands him the shield. I'm like, so why did you give me the shield? He's like, because you're Captain America. Like, what? So literally, we hug, we jump up and down. |
| 5 | 23.38-27.88 | Norton | I was so surprised how excited he was, cuz I'm like, you're about to be unemployed. |
| 6 | 27.88-30.62 | Fallon | He was so happy and, you know, so deserving. |
| 7 | 30.62-36.13 | IMDb | And then they cut, and I cried, and Chris cried, and the Russos cried, and everybody cried. |
| 8 | 36.13-41.33 | IMDb | It means a lot for my sons to be able to see Captain America as a black dude. |

V2 covers: shield handover 15.03-17.23 · Evans listening 26.72-27.88 · film shield shot 30.62-31.50 · Doomsday two-shot 40.63-41.33.
Source shares (A1): Fandango 34.4 %, Fallon 28.8 %, IMDb 25.9 %, Norton 10.9 %. Levels: -17 LUFS per row (rows 2 and 6: -18.4 and -17.6, peak-limited), peaks ≤ -1.8 dBFS.

## Decisions while building (vs the brief)
- Source mezzanines are 1920x1080 at 60.000 fps (not 1080x1920 as the brief's line says): the brief's picture rule is Scale 177.78 with keyed Position, which only works on a 16:9 file. Covers (film shots, two-shot) are baked 1080x1920.
- The sequence is a clone of his empty "Sequence 02" (1080x1920, 60 fps, V4/A4).
- **Lip sync.** The IMDb upload (rows 7, 8) runs its picture about 0.11 s ahead of its sound: lips part before the "m"/"b" releases of "means", "my", "everybody". Its mezzanine delays the picture 0.1 s (checked after: `proof/strip_cry2_*.png`); sound and edges unchanged. Fandango reads about 0.06 s ahead ("me", "Captain", "trouble"; less certain), inside broadcast tolerance, left alone. Fallon and Norton read in sync. The automatic mouth/loudness correlation (`proof/lipcheck.txt`) was too weak to use.
- Row 4 film cover (Marvel's clip `ESdg6lXNJA4`): Steve opens the shield case up to "and he goes,"; Sam holding the shield on "he hands him the shield." It also hides Fandango's own burned-in "AVENGERS: ENDGAME (2019)" insert.
- Row 7 film cover: Sam looks up from the shield, silent, over "And then they cut" (same film set-up as the end of row 4's cover).
- Row 5 cutaway: Evans grinning, not talking (Fallon pull 1, file 15.75 s), from "you're".
- Row 8 end: the two-shot ("The Return" from 49.33 s: that clip fades up before it and cuts at 50.05, so 0.7 s), 4:5 box over a blurred copy, over "black dude". It sits over the tail of the line, so the length does not grow, and it hides the source's cut to the interviewer.
- Row 1: Scale 177.78 as briefed, so Mackie's face in the four-person wide is small (about 190 px tall on screen).
- Row 3: the source is a wide two-shot there, not a close-up; the crop follows Evans (face about 380 px against 680 in rows 2 and 6).
- My transcription of the cut reads "he goes, he hands him the shield" as "I go see Hands on the Shield": mumbled in the source. Times agree with the research words.
- Extra EAR CHECK markers beyond the brief: row 3 end, row 5 start, row 6 start and end (no quiet gap in the source).

## For the full edit (not done)
- Head lock on the same-camera joins: 5.28 (row 2), 18.38, 20.18, 20.83 (row 4), 36.13 (row 7 into 8). The joins at 15.03 and 17.23 are under the V2 cover.
- Film shots are a raw fill crop of the letterboxed picture: redo with blur. Check the two-shot's 4:5 box.

## Files
`analysis/` (pieces, track, levels, plan_cut, make_mezz, make_covers, proof_sheets) · `seq_src/` · `premiere/` (run_window, place, READBACK.md) · `asr/a1_plan.txt` · `proof/rows_first_last.jpg`, `handover.jpg`, `row1_wide.jpg` (rendered from the plan, which the read-back matches; Premiere exported nothing).
