# RUN: bieber-cried-onstage ("Why Justin Bieber Cried Onstage 💔"), Abundance Wisdom Short

## ▶ STATUS: resume here
- **4 Dec 16:19: STOP 1 REACHED. "Bieber Cried Onstage - raw cut" is in ABW11 (bin "Bieber Cried Onstage"); `premiere/READBACK.md` = PASS.** 13 clips, 10 markers, 50.50 s, 1080x1920 at 60 fps.
- **ABW11 is NOT saved (Affan presses Ctrl+S; the project is open from inside nested "Adobe Premiere Pro Auto-Save" folders on E:\Premiere Pro Exports, so Ctrl+S saves there). Nothing exported.** His active sequence (Sequence 34) was restored with the playhead ticks identical; Sequence 02 unchanged; sequences 96 -> 97; window 8 s.
- **Next: Affan watches it.** STOP 2 (captions, cards for beats 3 and 7, grade/brightness, zoom, transitions, SFX, CTA, music) only on his word.
- `premiere/run_window.py` is one-shot: never re-run it over this sequence.

## The cut (plan: `premiere/plan.json`, **50.50 s**, 3030 frames at 60 fps; 13 clips, 10 markers)
| span | tl in | dur | source (section seconds) |
|---|---|---|---|
| B1 | 0.00 | 6.53 | BBMA_B 30.45-36.98 |
| B2a | 6.53 | 1.07 | BBMA_B 56.60-57.64 |
| B2b1 + B2b2 | 7.60 | 2.57 | BBMA_B 60.55-63.10 (split at the broadcast's shot change) |
| C3 | 10.17 | 2.00 | EMPTY slot "CARD: WHAT HE WAS FEELING" |
| B4 | 12.17 | 8.48 | HL 27.40-35.88 |
| B5a / B5b | 20.65 | 7.80 | HL 40.68-42.82 / 47.23-52.84 |
| B6 | 28.45 | 3.88 | HL 56.98-60.84 |
| C7 | 32.33 | 2.00 | EMPTY slot "CARD: MTV VMAs · AUGUST 2015" |
| B8a / B8b | 34.33 | 6.52 | VMA 34.60-37.30 / 47.45-51.27 (no speech) |
| B9a / B9b / B9c | 40.85 | 9.65 | FAL 49.44-51.79 / 62.36-66.84 / 70.40-73.18 |

## Heard words per beat (small.en CPU; the press quote differences in bold)
| beat | placed words | differs from the press / left out |
|---|---|---|
| 1 | (boos) "I'm 19 years old. I think I'm doing a pretty good job." | small.en sometimes hears "I think I think I'm doing". His earlier attempt "I think it's uh, I'm 19 years old" (≈22-27 s) not used. In at 30.45 = ≈1.3 s of boos first; his natural ~1 s pause kept |
| 2 | "This is not a gimmick." + "I'm an artist and I**, I, I** should be taken seriously." | Heard in full: "This is not a, this is not a gimmick. I'm not, I'm not a, this is not a gimmick. I, I'm a, I'm an artist and I, I, I should be taken seriously and, and, and this, all this other bull should not be, be spoken of." Some reads smooth the stumble. "All this other bull" is OUT |
| 4 | "I didn't want to come off arrogant or conceited**, or** basically how I've been acting the past year, year and a half." | The press has no second "or". Reads vary on the small word before "basically" ("or" / "well" / "that's basically"): **check by ear** before captions |
| 5 | "I'm not who I was pretending to be." + "we pretend to be something we're not as a cover-up of what we're truly feeling inside." | Cut out: false start "And I was," and **"And why I say pretending is often"** (the press "…") |
| 6 | "Just being young and growing up in this business is hard." | He continues ", growing up in general is hard": stops at the first "hard". Later profanity in the apology video is not used |
| 8 | (no speech) he bows in the spotlight, then hands over his face and breaks down | song ends ≈5:20 |
| 9 | "It was just so overwhelming for me**, everything**." / "I **just** wasn't expecting them to support me in the way they did." / "**Or** last time I was at an **award** show, I was booed." | He runs "me" straight into "everything". His ~1 s mid-sentence pause kept. "Last time, I think I was at the VMAs, I think." left out. A whole short syllable before "last" (FAL 70.52-70.66) is inside the clip and the in-point 70.40 sits in 195 ms of room tone (70.325-70.52): nothing is sliced. The full and earlier sub-window reads write it "Or", the assembled and final isolated reads skip it: **check by ear**. A separate ~0.45 s vowel before the cut (69.90-70.34, probably an "uh"; no read wrote it) is left out. Hard cut at the end |
- No drug or self-harm words heard.

## Sources (pulled; `raw/`, section start in `analysis/lib.py` SEC_START)
- BBMA `1bxMsVOlZEA` *0:00-2:00 (`bbma_a`, none of his speech) and *2:00-3:40 (`bbma_b`, 720p).
- **Apology: Hollywood Life `0anNXXrIpxM`** (hub approved), full video, `hl_full`. Also on disk, not placed: TODAY `yoykIaeMKdA` (`apo_a`, `apo_b`), ET `gF1W2luUyhU` (`et_a`), `O6ZglDdrI08` (`comp_a`).
- VMA `xmUwF7y5FxM` *4:50-5:48 (`vma`, 720p). Fallon `q_jckH81UlU` *0:00-2:00 (`fal_a`, 1080p).
- Last 3 pulls: 4 Dec 15:22-15:50 after the hub's clear, HLS only, through `pace.sh youtube` (`analysis/pull5.sh`, `pull5.log`). No bot page, no flag written.
- History: 30 Nov blocked from the start; 2 Dec 07:26 another session hit a bot page and the flag was set again (this job's own pulls never saw one); 4 Dec cleared.

## Decided without Affan
- **Apology picture is weak:** `0anNXXrIpxM` is only 136x240 (scaled 800 %), soft and very dark. Brightness is STOP 2. TODAY's brighter, tighter crop (under NBC's lower-third) could swap in for beat 4 only. An HLS re-pull of the HL video was not among the cleared pulls: not done.
- **VMA beat:** 5:24.6-5:27.3 (bow in the spotlight) + 5:37.4-5:41.3 (close-up, hands over face, breaks down; ends ≈1.3 s past the brief's "≈5:40"). Audience cutaways and the host are out. Alternative: 5:41-5:48 (walks to the crowd, bent over crying), which carries a "Wow… well, okay… wow" that is probably the host (higher pitch than his voice; unconfirmed).
- **B2 pictures:** B2b1 is a back view (no face), B2b2 a wide Milestone Award shot framed on him with others cropped out. No cover used, so lips stay in sync.
- **B1 has 8 Position keyframes** (smooth pan) because he turns as he starts; every other span is static. Deleting the keys gives a static frame.
- BBMA crop window y 4..616 removes the burned-in Portuguese subtitles, the ABC bug and the red uploader bug.
- HL is -42 LUFS and Premiere's Level tops out at +15 dB: **+14 dB is baked into its mezzanine**. Beats 4 and 5 sit at -18.7 / -19.6 LUFS (peak cap -1.8): the finish limiter brings them up.
- Runtime 50.50 s (the sequence estimate was ~44-48 s).
- Observation, nothing done about it: ABW11's open path is inside several nested "Adobe Premiere Pro Auto-Save" folders on E:\Premiere Pro Exports.

## Proofs
The frame sheets and the B1 pan sheet are **offline simulations** (mezzanines + the planned Motion numbers), not Premiere renders. The read-back confirms the 8 key values, not how Premiere moves between them: **watch B1's first 2 s**.
- `proof/frames_first_mid_last.jpg` (unlifted), `proof/preview_framing.jpg` (HL lifted for viewing only), `proof/pan_B1.jpg`
- `proof/LOUDNESS.md`
- `proof/ASR_assembled_small.en.txt` (silent re-read of the audio as assembled)
- `premiere/READBACK.md` = PASS
- `proof/ASR_isolated_B8b_B9a_B9c.small.en.txt` (B8b holds no speech; B9a first words intact)

## Premiere files
`seq_src/` six 60 fps mezzanines (PCM; never overwrite once imported) · `premiere/place.jsx` + `place_rows.json` (`build_place.py`) · `run_window.py` (`--check` / `--run` / `--readback`) · `verify_readback.py`.

## Disclosures
- Downloads: the YouTube sections above only. No paid credits.
- Weekly meter: not read at the start (no usage call made then). 4 Dec 16:20: 65 % weekly, all models (Fable 0 %), resets 7 Dec 07:00 PKT; End of job (4 Dec, after placement): **65 % weekly**.
