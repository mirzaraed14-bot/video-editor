# Tone check: is the sound under Michael's voice music or a hum? (5 Dec 2026, 20:08 to 20:25 PKT, aw-theory-book)

My own measurement, made in silence. Nothing was played and nobody has heard these stretches. Source:
`E:\Bullshit Folder\Henry\Michael Jackson - Private Home Movies (Full Version).mp4` (PHM). Each stretch was cut to a
16 kHz mono WAV with ffmpeg and read with numpy only.

## The method (scripts in this folder)
- `tone_check.py`: finds narrow peaks in the spectrum (a peak 15 dB above its neighbours within 47 Hz), then follows each
  peak in time. A "held tone" is a peak that stays within one frequency step (3.9 Hz) for at least 0.4 s and then ends.
  It then measures how closely the held tones sit on ONE musical tuning: each tone's distance from the nearest semitone
  is taken, and the "grid score" runs from near 0 (scattered, as a speaking voice is) to 1 (all on one tuning, as music is).
  With only a handful of tones the score means nothing. It also lists any line present in more than 45 % of frames and
  checks it against multiples of 50 and 60 Hz.
- `tone_check_10db.py`, `tone_check_beat3_10db.py`: the same with a 10 dB bar. `tone_check_beat3_15db.py`: the 15 dB bar
  on the beat 3 halves and the exact beat 2 span.
- `ltas_check.py`, `ltas_check_beat3.py`: narrow lines in the average spectrum from 45 to 1000 Hz (a hum shows as fixed lines).

## Results (copied from the JSON files in this folder)
| Stretch (PHM seconds) | What is in it | Held tones | Grid score | Tones found | Lines in the average spectrum |
|---|---|---|---|---|---|
| 1371.2 to 1378.2 (`tone_check.json`) | store footage, no speech | 20 in 7.0 s | 0.97 | two pitches, F#4 and A4, taking turns about every half second, with their overtones (F#5, F#6, C#6; A5, A6, E6); from 1 hundredth of a semitone flat to 14 sharp | 120.1 Hz (13.8 dB over its neighbours), and the tones themselves |
| 1394 to 1407 (`tone_check.json`) | beat 5 and the seconds around it | 16 in 13.0 s | 0.70 | B5, F#4, F#5, F#6, C#5, C#6, A5, A6 on the grid, plus low tones from 130 to 165 Hz (his voice) | 59.6 Hz (8.3 dB) |
| 1398.1 to 1405.4, 10 dB bar (`tone_check_10db_exact.json`) | beat 5 exactly | 22 in 7.3 s | 0.54 | nine on-grid tones in the first 2.3 s (C#6 twice, E7 twice, G#6, A6, A5, E6, F#6, each 0 to 10 hundredths sharp), ten if a C7 at 13 hundredths flat is counted; the rest are from 94 to 260 Hz (his voice) and one at 838.9 Hz | not run |
| 1484 to 1492 (`tone_check.json`) | beat 4 and the seconds around it | 2 in 8.0 s | means nothing (two tones) | both at about 120.7 Hz | 59.6 Hz (9.9 dB) and 120.1 Hz (16.4 dB) |
| 1487.3 to 1490.2, 10 dB bar (`tone_check_10db_exact.json`) | beat 4 exactly | 6 in 2.9 s | 0.30 | three at 120.7 to 121.1 Hz, one at 460.9 Hz, C#6 (1117.2 Hz) and B5 (992.8 Hz); a 121.1 Hz line in 89 % of frames | not run |
| 1296 to 1307 (`tone_check.json`) | the seat interview around beat 2 | 8 in 11.0 s | 0.15 | 135 to 157 Hz, 290.7 Hz and 437.5 Hz: his voice and its overtones | only his voice (132.8 to 156.2 Hz); nothing at 50, 60 or 120 Hz |
| 1299.6 to 1306.0 (`tone_check_beat3_*.json`, `ltas_check_beat3.json`) | beat 2 exactly | 4 at 15 dB; 9 at 10 dB | 0.21 at 10 dB | none above 330 Hz at either bar | only his voice (129.9 to 159.2 Hz, 323.2 Hz) |
| 1333.3 to 1342.5 (same files) | beat 3, first half: his voice over the film's own picture | 2 at 15 dB; 9 at 10 dB | 0.27 at 10 dB | one above 330 Hz: 987.2 Hz (B5), 0.70 s long, at PHM 1341.3, the pitch of one tone in the store music (987.3 Hz) | 48.8 Hz (14.1 dB) |
| 1342.5 to 1351.3 (same files) | beat 3, second half: the seat | 4 at 15 dB; 10 at 10 dB | 0.33 at 10 dB | above 330 Hz only 437.1 and 726.6 Hz at one moment (overtones of one voice tone) | 48.8 Hz (14.5 dB), and his voice |
| 1331 to 1352 (`tone_check.json`) | all of beat 3, 15 dB bar | 12 in 21.0 s | 0.16 | 139 to 154 Hz, 276 to 300 Hz, one at 1301 Hz | see the two halves above |
| 600 to 612 (`tone_check.json`) | another stretch of the film, as a check | 42 in 12.0 s | 0.76 | many, across four octaves | not run |

## What I take from it
- **Beat 5 (PHM 1398.18 to 1405.26): music under his voice.** The store footage carries held tones on one tuning, and
  tones on the same tuning with the same small sharp offset sit under the first 2.3 s of beat 5.
- **Beat 4 (PHM 1487.42 to 1490.12): a mains hum** (a steady 120 Hz line and a 60 Hz line). The same hum is in the rest
  of the store sound (120.1 Hz in the no-speech stretch, 59.6 Hz around beat 5). Two short tones match the store music,
  so faint music is likely there too. This is the weakest of the conclusions: it rests on two tones.
- **Beat 2 (the seat interview): neither.** The only held tones are in his voice range and do not sit on a tuning grid.
- **Beat 3: no music at the 15 dB bar.** At the 10 dB bar its first half has one faint tone at the pitch of a store-music
  tone, so a faint bed under the film's own picture is possible. Both halves carry a narrow line at 48.8 Hz; I do not
  know what it is. It is below what a phone speaker plays and a voice chain's low cut removes it.

## What it cannot say
- Whether the music is the store's own or the film's score. Either way it is under his voice.
- How loud any of it sounds to a listener. That needs ears, in the build.
- It is a simple test with fixed bars (15 dB, 10 dB, 0.4 s). It was not checked against a labelled set. The no-speech
  stretch and the seat interview are the two controls, and they come out far apart (0.97 against 0.15).
- The held-tone rule drops a tone that lasts more than 80 % of a clip, so a hum is found by the steady-line rule and the
  average spectrum, not by the held-tone count.
