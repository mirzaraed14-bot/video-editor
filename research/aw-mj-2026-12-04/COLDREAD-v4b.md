# COLDREAD v4b on SEQ-hospitals.md (defects only)

Affan, the second read is below.

Arithmetic, word edges, quotes, variant lengths (49.1 / 39.5 / 43.6 / 51.3 / 46.7), stills 8.0 s, moving 38.1 s, 0.6 s freeze, audio-level numbers and the 21.4 s / 25.5 s subscribe and drop times all reproduce from the word files.

## COLDREAD-v4 items
- Fixed: 2, 3, 4 (except the citation in new item 1), 5, 6, 7, 8, 9, 10, 11, 12, 14.
- Partly fixed:
  - Item 1: the first line and the card fields are in, but § 2 has no followers or views/followers column. The 874k reel's 2,139 followers (`work/IG-BEATS.md`) are missing, and that is the number that matters.
  - Item 13: "top out at 83,550, then 43,533 and 26,035" skips 43,945 (`ca_WAYwnyK8`, 7 s) and 28,361 (`-o2rQC4syYw`, 59 s), both in `api/s09_v.json` and both above 26,035.

## New defects
1. **§ 3 beat 4.** `pt_couple_crops_1429-1438.jpg` is cited for "both crops clean", but its Michael row is X832 and shows "HWI-TV" in every tile. The clean Michael crop is `beat4_michael_112pct_x897.jpg`. Fix: cite that sheet for Michael and keep the couple sheet for Lisa Marie only.
2. **§ 5 G.** "A famous face from frame 1" is false. Beat 2 opens on 0.26 s of the studio wide plus a dissolve, and Taylor is first clear at 1446.88 (0.54 s in). Fix: "from 0.54 s".
3. **§ 5 E.** +1.24 s (3253.36 → 3254.60) gives 47.98 s, so it should read 48.0 s, not 47.9 s.
4. **§ 3 beat 3, "clean on every 0.25 s tile".** The 3197.50 X416 tile in `v3_default_labelled.jpg` is an overexposed pink flash frame inside the used span 3195.46-3199.90. It is child-free but is a stray frame. Fix: note it, or trim or avoid it.
5. **Status contradiction.**
   - SEQ header line 25 says "A final advisor read follows". The header also says "Everything else is done" while only B and E are listed as open.
   - README milestone 7 says "advisor: called before committing and on the near-final, both applied".
   - Fix: state one status in both files.
6. **§ 4 Length / § 6 base rate.** `work/posted-mj-2026.txt` (cited as the source) gives 18 Shorts since 25 Oct, 2 of 18 at 500K+, median 104,613. The text says 2 of 17, median 108,105, which comes from RESULTS.md 2 Dec. Fix: cite RESULTS.md for that figure, not the file.
7. **§ 7 Levels.** `audio-levels-v4.txt` measures HB only over 2319.90-2330.62, which includes the unused 2324.60-2327.84. Beat 7 (HB 2306.15-2308.93) is not measured. "HB -31.5" is applied to all Prince audio. Fix: measure beat 7 or say it is unmeasured.
8. **§ 3 beats 8 → 9.** Beat 8's "no same-camera jump" holds only inside beat 8. Beat 9 is the same close camera after a 3.2 s source gap, and the head moves (sheet 2324.5 vs 2328.0). Head lock is stated only for beat 7. Fix: say beat 8 → 9 gets head lock.

## Checked, no defect
Every cited sheet opens and shows what it claims, except items 1 and 4 above:
- the stage sheet (dissolve ends 3104.14, flash from 3106.86);
- the Taylor crop and the 0.04 s sheet;
- the HB close/wide structure (close 2305.5-2311.0, wide to 2320.34, close from 2320.36);
- the 2330.4-2331.6 sheet.

README milestone 7 matches §§ 1-7 on length, split, prediction and the Prince link, apart from item 5.

**FIX-FIRST:** 1 (wrong sheet cited for the watermark claim), 2 (Taylor "frame 1"), 5 (advisor status contradiction), 4 (flash frame), item 13's missing 43,945 and 28,361.
