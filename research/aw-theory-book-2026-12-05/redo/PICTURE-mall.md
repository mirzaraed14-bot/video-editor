# PICTURE-mall: picture, audio and anchor test for PHM (Private Home Movies) and P4 (Speed on Aspire)

Measured and looked at on 5 Dec 2026. Nothing was played. No web, no GPU, no ASR. One ffmpeg at a time, `-threads 2`, `-an` or null output.

## Summary (12 lines)

1. PHM 1299.70-1305.94: USABLE picture. Interview seat, close shot, Michael's face and lips clear, no text, no other people. Soft but clean (face 668 px in the 9:16 anchor window).
2. PHM 1333.38-1341.04: NOT USABLE for lips or a face. Archive 2003 store footage, Michael seen only from behind, burned-in "2003" label from about 1334 to 1337.5, SD softness with jagged shelf edges.
3. PHM 1356.78-1363.24: NOT USABLE for lips or a face. Store footage, Michael from behind talking to a shop worker (age unsure), no text, soft.
4. PHM 1487.42-1490.12 and 1494.10-1499.76: face and lips visible, but soft SD home video, and YOUNG-LOOKING, AGE-UNSURE people are on frame (a curly-haired young man in a white polo with a camera strap, then a group of 3 to 4 young staff). Minors check needed before use. Black frame at about 1500, then a title card ("MAKING ... FAMILY ... HOME MOVIES", bottom right) at about 1501.
5. Burned-in text in PHM: "2003" (about 1334-1337.5) and a subtitle "That's what I'm talking about..." (about 1428-1430). Title card about 1501. Crowd montage at 1330-1332 shows a crowd of young people (young-looking, age unsure).
6. P4 5-27 and 86-109: sharp 4K, clean, no subtitle, year or logo except the small ASPIRE mic cube and the host's ASPIRE card. Speed's face and lips clear in medium and tight shots. Host (Emma Grede, adult-looking) is on screen at about 6-12 and 97-98, so Speed's lines there sit over her face.
7. P4 6.32-8.55 looks like the HOST on screen (about 6-12), not Speed. Check whose voice it is before use.
8. Loudness PHM: -14.5 to -14.8 LUFS integrated on four spans, -12.6 on 1487.42-1490.12. LRA 0.0 to 1.9 LU. True peak -0.1 to -4.0 dBFS. Loud and tightly limited.
9. Loudness P4: -15.7 to -18.2 LUFS, LRA 0.0 to 4.6 LU, true peak -5.6 to -6.0 dBFS.
10. Noise floor PHM: quietest 0.3 s windows in the spans are -18 to -31 dBFS (one -44). P4: pauses are DIGITAL SILENCE (about -105 dBFS) in 3 spans, so no room floor can be measured there.
11. Bed under PHM voice: the film's own silent stretches are -64 dBFS (about 8.7 s) and -60 dBFS (last second), so the 20 to 40 dB higher pauses in the beats mean continuous sound under the voice. Music versus store or room ambience: cannot tell.
12. Anchor test (anchor_1to1.py, Lanczos only, no Topaz): Prince ABC reference face 772 px and 883 px. PHM 1302.0 face 668 px, looks at about the Prince softness, PASS by eye. PHM 1400.0: no face (back view), test not applicable. P4 17.0: face 378 px, sharper than Prince, PASS by eye, face about half the width.

## Part 1: frames

Files are in `redo/proof/`. Sheet cell k (row, column, left to right, top to bottom, counting from 0) is about in+k seconds, give or take 1 s. Two caveats: the 1392-1412 sheet and the two P4 sheets came out with 24 filled cells although 20 to 23 seconds were asked, so the last cells may run 1 to 3 s past the nominal out. The 1330-1366 mapping was checked against a half-second sheet (`mall_check_PHM_1336_1344_halfsec.jpg`) and held.

### PHM 1296-1308 (`mall_PHM_1296_1308.jpg`, 4 columns, 12 cells)
Interview seat for all 12 seconds. Michael alone, black velvet jacket, white shirt, dark red cinema seats behind. Close to medium close shot, face and lips clearly seen every second (cell 1 at about 1297 is a half blink, cell 5 a pause). Hands move in and out of frame in most cells (rubbing, steepling). No text, no logo, no other people. Soft, smooth, clean picture, not blocky. Not archive footage.

### PHM 1330-1366 (`mall_PHM_1330_1366.jpg`, 6 columns, 36 cells)
- 1330-1332 (cells 0-2): graphic montage. A small framed archive clip of a crowd (many young people, one in a NY cap: young-looking, age unsure) top left, coloured blocks, and a small Michael interview inset bottom right. Wide, busy, low-res inside the frame.
- 1333 (cell 3): archive store footage, wide, Michael from behind with a cart. No text.
- 1334-1337.5 (cells 4-7): same shot with a burned-in white "2003" label bottom centre. Label fades about 1337.5. Michael back to camera, no face.
- 1338-1342 (cells 8-12): same aisle, Michael walks away pushing the cart, back view, motion blur at the end. Staff far down the aisle (small, not judgeable).
- 1343-1351 (cells 13-21): back to the interview seat. Michael close shot, face and lips clear, speaking, hands in frame at 1348-1351 (blurred). Picture is the interview seat, not archive.
- 1352-1353 (cells 22-23): archive aisle, Michael from behind with a cart, a worker in white far left (age unsure).
- 1354-1359 (cells 24-29): archive aisle, wide, a shop worker in white shirt and grey jeans next to Michael (back view), worker adult-sized, face not visible, age unsure.
- 1360-1365 (cells 30-35): same aisle, closer, worker facing the shelf with his back or side to camera, Michael in a cap beside the cart. Faces not clearly seen.
Archive footage is soft SD, strong shelf aliasing (jagged lines), motion blur, yellow-green colour cast. The only text is "2003".

### PHM 1392-1412 (`mall_PHM_1392_1412.jpg`, 6 columns, 24 cells, see caveat)
- 1392-1397 (cells 0-5): archive home video, Michael in a white cap and round dark sunglasses and a red shirt, medium close, smiling, a yellow rubber glove in cells 4-5. Face partly seen (sunglasses hide the eyes), lips visible in cells 1, 3, 4. Heavy motion blur in cell 2. Store counter behind him.
- 1398 (cell 6): medium close, glove, side on.
- 1399-1409 (cells 7-17): wide aisle shot, Michael far away pushing a cart, back to camera or tiny, no face. Soft and blurred.
- 1410-1411 (cells 18-19): Michael low in frame by the fruit (oranges, pineapples), cap, profile and half face.
- cells 20-23: close shots at the magazine rack (arm and cap), then Michael in a cap next to an older woman in a teal coat and hat (adult-looking), medium wide. No burned-in text. All archive, soft.

### PHM 1420-1432 (`mall_PHM_1420_1432.jpg`, 4 columns, 12 cells)
Archive home video, not the interview seat.
- 1420: Michael in a dark cap and an older woman in a teal coat and hat (adult-looking), medium wide.
- 1421-1423: a woman with long brown hair from behind and a blonde woman with a braid smiling (adult-looking, age not clear), Michael behind them in a white cap.
- 1424-1426: Michael holds up a LIFE magazine (cover "In Hollywood", a woman's portrait), wide then close, face and lips seen.
- 1427: close, smiling, face clear, cap, long hair.
- 1428-1430: close, face and lips seen, burned-in subtitle "That's what I'm talking about..." bottom left. Michael takes the cap off at 1430.
- 1431: motion-blurred close, laughing.
Soft, motion blur, bright overexposed whites.

### PHM 1484-1501 (`mall_PHM_1484_1501.jpg`, 6 columns, 18 cells)
Archive home video.
- 1484-1489: Michael in a cap, smiling and laughing, medium close, face and lips clear. A young man (curly hair, white polo, camera strap round his neck: young-looking, age unsure) reaches over and holds the cap.
- 1490-1494: same two, Michael turns and laughs, motion blur (cells 9-10 very smeared), the young man partly out of frame.
- 1495-1499: group shot in the aisle: Michael in a cap with 3 to 4 young staff in white polos (young-looking, age unsure), posing with arms around each other, medium wide. Faces clear, lips mostly not readable.
- 1500: black frame.
- 1501: a title card, black with graphics: "MAKING M..." "FAMI..." "PR..." and "HOME MOVIES" bottom right, small collage pictures.
Soft SD, colour cast green-yellow.

### P4 5-27 (`mall_P4_5_27.jpg`, 6 columns, 24 cells)
Blurred curtains, shelves, white armchair, ASPIRE mic cube in every Speed shot. No subtitles, no year.
- 5 (cell 0): Speed, medium wide, mouth open, hand out. Face and lips visible.
- 6-12 (cells 1-7): the host (woman with long dark hair, blue fur coat) close shot, talking, face and lips clear. Speed is not on screen.
- 13-17 (cells 8-12): Speed medium shot, 3/4 face, speaking or reacting, lips visible in most cells (cell 10 at about 15 mouth closed).
- 18-25 (cells 13-20): Speed medium, one arm out at cell 15 (about 20) and cell 20, face and lips clear.
- cells 21-23: Speed in a tighter close-up, looking left, speaking, lips visible.
Very sharp 4K, clean, shallow depth, no motion blur except hand gestures. Only people: Speed and the host (adult-looking).

### P4 86-109 (`mall_P4_86_109.jpg`, 6 columns, 24 cells)
- 86-91 (cells 0-5): Speed medium, talking, face and lips visible.
- 92-95 (cells 6-9): Speed medium, big arm swings (cell 6 arm out to the right edge), face turned left, mostly 3/4.
- 96 (cell 10): Speed medium.
- 97-98 (cells 11-12): host wide, smiling, holding a card marked "ASPIRE", Speed off screen.
- 99-102 (cells 13-16): Speed medium, talking, hands open.
- 103-107 (cells 17-21): tight close-up of Speed, face and lips clear, earring visible.
- cells 22-23: back to medium.
Sharp 4K. Only text is the ASPIRE logo on the mic cube and card.

### Full-resolution stills (no scaling, JPEG quality 2), looked at
- `mall_full_PHM_1302.0.jpg` (1440x1080): interview seat, Michael close, mouth open mid-word, hand blurred in front. Soft and smooth with some blocky edges, sequins readable; no text, nobody else.
- `mall_full_PHM_1336.0.jpg`: archive aisle, Michael from behind with a cart, "2003" label bottom centre; very soft, jagged shelf edges, small staff far left (age unsure, not judgeable).
- `mall_full_PHM_1338.5.jpg`: same aisle, label gone (confirmed on a separate pair of grabs, `mall_check_1338.5_ab.jpg`); Michael from behind, soft, shelves aliased. I did not view the full-resolution 1338.5 file itself, only the check grabs.
- `mall_full_PHM_1400.0.jpg`: aisle, Michael from behind pushing a cart, no face. Soft, jagged shelf edges, green cast.
- `mall_full_PHM_1403.0.jpg`: aisle, cart far away, a hunched figure, no face. Very soft.
- `mall_full_PHM_1488.5.jpg`: Michael in a white cap, mouth open laughing, lips and face clear, a young man (young-looking, age unsure) holds the cap, camera strap. No text. Reasonably clear for SD, soft detail, slight blur on the waving hand.
- `mall_full_P4_17.0.jpg` (3840x2160): Speed seated with mic, lips pressed in a smirk, 3/4 face, ASPIRE mic cube (small text "with Emma Grede"). Very sharp, skin and hair texture clear, no subtitle.
- `mall_full_P4_104.0.jpg`: Speed tight close-up, mouth open mid-word, earring, mic edge in the corner. Very sharp, hair and skin detail, no text; background blurred.

## Part 2: audio (measured, nothing played)

Method: `ebur128=peak=true` over each span exactly (integrated I, LRA, true peak). Floor: `asetnsamples=n=13230` (0.3 s windows at 44.1 kHz) into `astats` per-window `Overall.RMS_level`, over the span plus 1 s each side. The three quietest windows are listed. n = number of windows.

| Span | I (LUFS) | LRA (LU) | True peak (dBFS) | Quietest 0.3 s windows (dBFS) | Median window |
|---|---|---|---|---|---|
| PHM 1299.70-1305.94 | -14.8 | 1.9 | -0.6 | -31.0, -26.3, -25.2 | -18.5 |
| PHM 1333.38-1341.04 | -14.5 | 0.6 | -1.4 | -26.1, -22.5, -21.9 | -18.1 |
| PHM 1356.78-1363.24 | -14.7 | 0.9 | -0.1 | -21.5, -21.1, -20.7 | -17.6 |
| PHM 1487.42-1490.12 | -12.6 | 0.0 | -4.0 | -18.4, -17.5, -17.4 | -15.7 |
| PHM 1494.10-1499.76 | -14.7 | 0.8 | -0.3 | -44.3, -24.5, -24.0 | -17.7 |
| P4 6.32-8.55 | -16.9 | 0.0 | -6.0 | -33.4, -29.6, -26.0 | -21.6 |
| P4 12.54-25.74 | -18.2 | 4.6 | -5.6 | -105.9, -105.0, -104.8 | -24.0 |
| P4 89.76-93.41 | -15.7 | 0.7 | -5.7 | -85.8, -23.7, -23.5 | -18.6 |
| P4 95.28-99.96 | -17.2 | 1.6 | -5.8 | -104.6, -104.4, -104.3 | -22.0 |
| P4 101.20-107.42 | -18.1 | 2.6 | -5.8 | -105.5, -104.9, -103.7 | -21.9 |

Notes
- PHM true peaks of -0.1 and -0.3 dBFS in the 1356 and 1494 spans mean the film's mix already touches full scale; a -6 dBFS limiter chain will not hit these hard, but there is no headroom to boost them.
- P4: the -105 dBFS windows are digital silence (a gate or an edit in the source), so there is no measurable room noise there. The real floor in those spans is unknown. The next-quietest windows are -23 to -24 dBFS, which is speech level, not noise.
- 1487.42-1490.12 is only 2.7 s with LRA 0.0 and no gap: the floor of -18 dBFS is just continuous laughing and talking, not a floor.

PHM bed or music under the voice
- The film's own near-silent stretches, from three 240 s scans (start 0-240, store area 1280-1520, last 240 s): -64.1 dBFS at about 8.7 s, -60.0 dBFS at about 4664.7 s (last second), -47 dBFS at about 4596. The film's median window is about -17 dBFS in every scan.
- Inside the beat spans the pauses between words are at -21 to -31 dBFS (store spans -21 to -26). The quietest windows anywhere in 1280-1520 are -39 (1297.4), -36 (1499.9), -34 (1352.0), -32 (1442), so even the deepest word gaps are 20 to 30 dB above the film's quietest stretches.
- So there is continuous sound under the voice in these beats. The interview-seat span (1299.70-1305.94) has the deepest gaps (-31, one at -39 right next to it), so less continuous sound there than in the store spans (floor -21 or higher). Whether that sound is music, store ambience or both: CANNOT TELL from these numbers.

## Part 3: the anchor test

What I found
- Rule: `MAX-EFFORT-GATE.md` section E ("the anchor test against the approved Prince ABC panel") and `presets/youtube-shorts/abundance-wisdom/PITCH-CHECKLIST.md` section 2 ("Sharp enough has a reference").
- Written method (PITCH-CHECKLIST section 2): crop 9:16 to 1080x1920, finish a 2 s test with the build recipe (Iris 1.0 then Proteus 1x), compare 1:1 face crops at delivery scale against the softest approved footage: the Prince ABC panels in `X:\Claude Projects\Exports\Why Michael Jackson's Son Had To Step Outside.mov` (about 25 s and 32.5 s) and Bieber's Oslo phone shot. Pass mark in words only: "At or above Prince = pass. Clearly below = kill. Just below = test a zoom-out on blurred fill." There is no numeric threshold; face width in pixels and Laplacian variance are only printed for information ("never trust a single sharpness number across different crops").
- Scripts on disk: `research/deep-research-2026-11-14/hp-films/tools/anchor_1to1.py` (the Lanczos-only 1:1 sheet, no Iris or Proteus, used for the HP films), `research/aw-pick-2026-11-12/qa/anchor_compare.py`, `research/aw-gta6-news-2026-11-19/tools/anchor.py`. The Topaz recipe script named in the nickeh30 brief (`research/anchor/anchor_test.py`) is not on disk.
- Reference file is on disk (334 MB .mov, dated 9 Nov).
- Earlier recorded reference numbers: Prince face 772 to 883 px (HUB.md line 1472), and prior passes at 331 and 400 px (nickeh30 brief).

What I ran
- `uv run --offline anchor_1to1.py proof/mall_anchor_1to1.jpg ...` with tiles "src" (9:16 window centred on the detected face, scaled to 1080x1920 with Lanczos, then a 480x480 1:1 crop). I fed it the source videos at the same timestamps as the stills, because passing the JPEG stills made the script fail on a stale temp frame. Output: `proof/mall_anchor_1to1.jpg`. The Topaz Iris and Proteus step was NOT run (GPU forbidden), so this is the Lanczos-only variant.

Numbers and calls (my eye, one reviewer)
- Prince ABC 25.0: face 772 px. Prince ABC 32.5: face 883 px. Both smooth, plastic-soft skin, no pore detail.
- PHM 1302.0: face 668 px at delivery. Smooth, soft skin, eyes and lips about as defined as Prince, slightly more edge detail round the eyes. At about the Prince level: PASS by eye (a close call, the face is also smaller than Prince's).
- PHM 1400.0: the face detector found no face (Michael is seen from behind). Test not applicable. No pass or fail.
- P4 17.0: face 378 px at delivery (4K source cropped to a 9:16 window, so the face is about half Prince's width). Clearly sharper than Prince: hair strands, skin texture and eye detail. PASS by eye on sharpness; face size is smaller than Prince's, like the earlier 331 to 400 px passes.
- No PHM store, home-video span was tested because no face is clear enough for the detector except the interview seat; the home-video faces at 1488.5 and 1424-1427 look softer than the interview face in the stills, but I did not run them through the script (not asked).

## Files written
- `redo/PICTURE-mall.md` (this file)
- `redo/proof/mall_PHM_1296_1308.jpg`, `mall_PHM_1330_1366.jpg`, `mall_PHM_1392_1412.jpg`, `mall_PHM_1420_1432.jpg`, `mall_PHM_1484_1501.jpg`, `mall_P4_5_27.jpg`, `mall_P4_86_109.jpg`
- `redo/proof/mall_full_PHM_1302.0.jpg`, `_1336.0`, `_1338.5`, `_1400.0`, `_1403.0`, `_1488.5`, `mall_full_P4_17.0.jpg`, `mall_full_P4_104.0.jpg`
- `redo/proof/mall_anchor_1to1.jpg`, `mall_check_PHM_1336_1344_halfsec.jpg`, `mall_check_1338.5_ab.jpg`
- Scratch scripts (outside the repo): `C:\Users\affan\AppData\Local\Temp\claude\s\615464812080\scratchpad\aud.py` and `aud2.py`.
