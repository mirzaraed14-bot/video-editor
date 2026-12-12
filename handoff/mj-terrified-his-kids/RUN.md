# RUN: Michael Jackson TERRIFIED His Kids 🐺 (Abundance Wisdom Short)

## ▶ STATUS: resume here (12 Dec 2026)
- **RAW CUT PLACED AND READ BACK (PASS), 16:35. STOP: wait for Affan's go.** Write nothing to it without his go.
- ABW12, sequence and bin `Michael Jackson TERRIFIED His Kids - raw cut`, 1080x1920 60 fps, 29.567 s. 14 voice pieces V1/A1,
  7 V2 covers, 23 markers. NOT saved, nothing exported. His active sequence (the Paris raw cut) and playhead restored, ticks identical.
- Proof: `premiere/READBACK.md`, `proof/rows_first_last.jpg`, `proof/timeline.jpg`, `proof/sharpness.jpg`.
- **Affan, 12 Dec: "Use the moon". DONE, 16:51, read-back PASS** (6 V2 covers, 22 markers): `seq_src/cov_c5_moon_v1.mov` on V2
  18.35-22.92 (McEwan 19.27-21.03, then its last frame held from about 20.12). Picture share now McEwan 41 % (moon 15), film 43 %, Fox 16 %.
- The swap's first pass cut 0.25 s off the C7 cover (its overwrite tail ran past the moon); repaired by `premiere/fix_c7.jsx`.
  Lesson: swapping a V2 clip that has a neighbour, set the in/out to the exact length, no +0.25 s tail.
- The table and "Changes" below still say black for rows 5-6: the moon is there now.

## Raw cut record
| row | timeline s | voice source | on screen |
|---|---|---|---|
| 1 HOOK "He said, you can't be around me when the full moon comes up, because that's real." | 0.00-3.53 | Fox Soul 91.83-92.08 + 93.30-96.58 | film stare, 40 % speed |
| 2 "I'm not like other guys. No, I mean I'm different." | 3.53-6.18 | PHM 986.60-987.95 + 992.20-993.50 | Michael on camera |
| 3 "The first time I saw Thriller was at the theater in Neverland." | 6.18-9.92 | McEwan 5.55-6.55 + 7.55-10.28 | cinema sign, then red seat |
| 4 "The moment when he goes, he's like, get away. The teeth and the eyes, it just terrified me." | 9.92-15.53 | Fox Soul 80.80-81.88 + 85.07-89.60 | webcam; monster from 14.68 |
| 5 "For some reason my dad thought it'd be funny... when the full moon comes out." | 15.53-21.02 | McEwan 16.45-19.53 + 20.27-22.67 | Prince; black from 18.35 |
| 6 "And it happened to be a full moon that night." | 21.02-22.92 | Sunrise 122.77-124.10 + 124.37-124.93 | black |
| 7 "So he started acting like his stomach was hurting." | 22.92-24.72 | Sunrise 125.07-126.87 | film doubling over, 83 % |
| 8 END "Ah! Ah!... we're not doing this." | 24.72-29.57 | McEwan 28.58-33.43 | Prince acting it out |

- Voice share: McEwan 47.6 %, Fox Soul 30.9 %, Sunrise 12.5 %, film 9.0 %. Picture share: film/PHM 43 %, McEwan 26 %, Fox 16 %, black 15 %.
- Music under voice (word-gap estimate, not separated): row 3 15 dB, row 5 16 dB, row 6 4 dB, row 7 7 dB, row 8 7 dB.
- Lip sync: film and McEwan match by eye; Fox webcam picture led sound ~90 ms, held back 2 frames; Sunrise picture is never on screen.
- Sharpness (face crops): Fox webcam 16, McEwan 31-40, film 31.

## Changes against the brief (all measured)
- Row 1 pieces video 91.83-92.08 + 93.30-96.58. Row 2 second piece starts 992.20 (991.95 flashes the girl). Stare 985.2-986.6 (985.0 is the girl).
- Row 3 first piece ends 6.55 (6.45 clips "saw"). Row 4 second piece starts video 85.07 (85.05 carries the end of "transformation").
- Row 5 first piece ends 19.53 (19.49 clips "story"). Row 6 "that was" cut out. Row 7 starts 125.07 (125.12 clips "So").
- Row 8 ends 33.43 (33.60 takes in the interviewer's "Wow").
- Fox webcam box is narrow: the claw hand is partly out of frame at moments.
- No full-moon shot in PHM's Thriller chapter: black slug + MOON SHOT NEEDED markers.

## Notes
- Row 3 red-seat shot is a much later-era Michael than the 1983 film. The seated figure behind Prince (rows 5, 8) is a zombie prop.
- ABW12.prproj sits several `Adobe Premiere Pro Auto-Save` folders deep on E: (his own setup, not changed).

## Rebuild from scratch (only if seq_src/ is lost)
`analysis/make_mezz.sh`, `make_covers.py`, `assembled.py`, `music.py`, `plan_cut.py`, then `premiere/build_place.py`,
`premiere/run_window.py --run-new` (never over an existing sequence), `verify_readback.py`, `analysis/sheets.py`.
