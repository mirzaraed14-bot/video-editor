# RUN: Michael Jackson TERRIFIED His Kids 🐺 (Abundance Wisdom Short)

## ▶ STATUS: resume here (13 Dec 2026)

### LOCKED by Affan (13 Dec, ~03:47): "stop rendering btw its locked"
- **Upload file:** `Michael Jackson TERRIFIED His Kids v3.mov`, sha256 f29addc22b480846…, identical in `outputs/`, `X:\Claude Projects\Exports\` and `E:\Shorts\...\Final Renders\`. The plain-named file is v1: not for upload.
- Title (his wording), description and tags: `TITLE-AND-TAGS.md`.
- Do not render again without his say-so. A re-render was stopped before it wrote any deliverable. The sources carry two changes that are NOT in the locked file: monster + wolf plates re-smoothed with Apollo (`full/smooth.py`), marquee pan eased out (`full/build.py`). `full/stageA.mp4` includes them; `full/finish.mp4` is partial. `full/v3_render.sh` now writes v4.
- Known in the locked file: soft in-between frames in the monster shot (Chronos smear), a few in the wolf shot; the marquee pan is linear.
- **v3 DELIVERED 13 Dec ~03:45 after the hub's delivery gate** (v2 had already been reported to him). The gate found v2 short of the
  house kit: smoothing on the webcam only, pushes shallower than README § 3. Changes over v2: every other take through Topaz Chronos
  (`full/smooth.py` -> `full/plates/`); webcam head lock (`full/prince.py` wider crop -> topaz-iris -> `full/lock.py`); README § 3 zoom
  depths with the centres re-aimed (THRILLER stays whole, lips above the second stare's caption, both bars on the wolf, whose band is
  now y175-1345); `line_2` crop aligned with `line_1`; "NO I MEAN" moved to the cut at 4.567. Audio is bit-identical to v1.
- Files: `outputs/Michael Jackson TERRIFIED His Kids v3.mov`, sha256 f29addc22b480846…, 211,892,633 bytes, same hash in
  `E:/…/Final Renders` and `X:/Claude Projects/Exports`. v1 (c1cda853…) and v2 (1c44c8ae…) are left beside it in all three places.
- Rebuild order: `prince.py`, `topaz-iris.py`, `lock.py`, `smooth.py`, `words.py`, `captions/` (make_plan, render_caps, capcut_pass),
  `build.py`, `finish.py render`, mux (`full/v3_render.sh`), then `gate.py <final> <v1>`. Sync evidence: `full/sync_table.md`.
  v2's scripts and caption files are in `full/v2keep/`.
- Gate: 1 kit ✓, 2 sync ✓, 3 his notes ✓ (contact sheet `full/_sheet/final_grid.png`), 4 tech ✓, 5 ours = camera shake, wolf howl,
  heartbeat, marquee groove drop, 6 source_share 49.4 % top source (McEwan), title file has the Description. Next: his review.

### v2 (superseded by v3)
- **v2 after his review of v1 (13 Dec).** His notes: first stare in colour, second one black and white; Prince's webcam soft,
  jittery, too far back, and the zoom "snaps back"; laughing shot washed out; no caption morph. Changes:
  - black and white moved to the second stare (2.35 s), colour back by 3.83 s;
  - webcam: `full/prince.py` (one framing for both broadcast layouts, so no size jump at 12.48 s) then
    `workflows/topaz-iris.py full/prince_in.mov full/prince_up.mov --out-scale 2 --fps-mult 2 --no-stab --segments 0,39,58,78,107`
    (repeated frames 42 % -> 5 %); 1.67x bigger, band y430-1370; magenta/red cast taken down, pre_sharp .15, sat .84;
  - laughing shot: richer curve + saturation 1.40 (pre_sharp .2 kept);
  - captions: `full/captions/capcut_pass.py` -> `full/caps_capcut.mov` (CapCut morph; DELAY 0 here, the template lags 6 frames);
  - name label moved to y1440 and the subscribe clip shifted down 110 px, both below the taller band.
  - v1 build scripts kept as `full/build_v1.py`, `full/timeline_v1.json`.
- **v2 DELIVERED 13 Dec:** `outputs/Michael Jackson TERRIFIED His Kids v2.mov`, 1080x1920 60 fps, 1621 frames, -14.1 LUFS,
  -1.6 dBTP, decode clean; hash-verified copies in both delivery folders. v1 kept beside it. Next: his review.
- v2 checks: webcam takes `prince_b` to `prince_e` match their sound within 1/60 s (`full/sync_prince.py`, frame match);
  `prince_a` and `prince_e2` registered on too few points to count and rest on the plate arithmetic. `qa.py`'s motion
  correlation reads +-3 on two takes (noise). Size jump at 12.48 s gone (scale 1.001). Morphed captions 0 frames off the plain
  layer, 0.03 s worst from their words (`full/caps_lag.py`). No held frame on any Prince span of the delivered file
  (`full/holds.py`). Premiere not touched.
- **Open (offered, not done):** the other shots still hold frames (24/30 fps into 60): film stare 61-89 %, seat 70 %, moon 61 %,
  laugh and outdoor Prince about 50 %, wolf 38 %. A Topaz Chronos pass on them is the next step if he wants it.

### v1 (delivered 13 Dec, superseded by v2)
- **FULL EDIT, built in code on HIS tightened cut (27.02 s).** His go and notes came as a Tella recording: `BRIEF.md`.
  Deliverable `outputs/Michael Jackson TERRIFIED His Kids.mov`. Rebuild, in order: `full/his_cut.py`, `full/captions/`
  (make_plan, render_caps), `full/build.py`, `full/mix.py`, `full/finish.py render`, the CTA+audio mux, `full/qa.py <mov>`.
- Premiere was only READ for this (no write, save or export). His sequence also holds an unrelated clip at 51.4-79.4 s
  (`scottclary-herjavec-abc-celebrities.final_3.mp4`): left alone, told to him.
- **Next: his review.** Creative calls he can flip: groove drop on the marquee, wolf letterboxed (mouth clears the caption),
  moon and marquee lifted, camera shake on "get away" and the wolf, howl on the moon, heartbeat on "stomach".
- QA fixes already in: one push-in per camera (no zoom resets), hook stare from the line shot's silent half (first half at 40 %),
  seat and laugh toned down before the grade (faces), white "pink" flash at 10.70 swapped for the gentle green lift.
- Lip sync (`full/qa.py`): Prince 0 frames vs the clips on his timeline; the hook webcam line is held 4 frames on purpose
  (same webcam lead the raw cut held on the other segment). Film line matches Private Home Movies to a frame.
- **DELIVERED 13 Dec:** 1080x1920 60 fps, 27.02 s, -14.1 LUFS, -1.6 dBTP, decode clean; hash-verified copies in
  `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\` and `X:\Claude Projects\Exports\`.
- Downloads: `dl/thriller4k_s55.mkv` (249.5 MB, youtube sOnqjkJTMaA, 55-335 s), `dl/mjlaugh_s1deiMn2jwU.mp4` (5.9 MB,
  youtube.com/shorts/s1deiMn2jwU, carries a small watermark), `full/sfx/wolf_howl_es.wav` (23.9 MB, Epidemic Sound).
- Re-delivered after one more fix: the laughing shot had a grey forehead patch (my gain/gamma before the grade); now gain .95 +
  pre_sharp .2, and the channel logo at its left edge is cropped out. QA rerun on the delivered file.
- By ear (not heard by anyone yet, levels measured only): 18.7-22.4 s (the Sunrise voice already carries show music, the Thriller bed sits on top); the groove at 5.75 s.

### Raw cut (12 Dec, done)
- **RAW CUT PLACED AND READ BACK (PASS), 16:35.** His go followed.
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
