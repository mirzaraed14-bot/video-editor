# COLDREAD v4 on SEQ-hospitals.md (defects only)

Clean (checked against the word files):
- Every audio in/out sits on a word edge. Beat 5's out-point touches "So" at 3230.86, which the file already notes.
- Every quote is verbatim, including the Sawyer lead-in and the variant A, D, E and H spans.
- All durations and totals add up: 44.0 s, B TIGHT 36.7 s, I 40.8 s, H 48.5 s. Stills = 8.0 s.
- The posted-mj length stats reproduce: 8 of 16 at 44-65 s, 19 of 61 under 44 s, 2 of 17 since 25 Oct, median 108,105.
- Resolutions and fps match ffprobe. The YouTube numbers in api/ match.

1. **Header and card (MAX-EFFORT item 7, card format).**
   - Four items are open (B, E, I, J), but the file never opens with "NOT max effort yet: <items>". v3 did.
   - The card has no closest AW winner AND loser with why. § 6 names only Skin and Burnt Hair as comparables. The proof table has no followers or ratio column, and the card has no flags line.
   - Fix: add the first line and the missing card fields.

2. **§ 2, § 4 Proof, § 6 "Why" (overstated proof).**
   - "Very probably this whole speech" contradicts `work/IG-BEATS.md` ("NOT DETERMINED", "only weakly consistent").
   - `work/IG.md` line 48 says the 874k reel has "Heal the World" playing under it. Not mentioned.
   - Dc4P4-zTrID: IG-BEATS says voice NOT DETERMINED and the burned subtitle "suggests a narrator". § 2 says it "matches Michael's own words".
   - § 6 says "the proof is in his own voice plus the real hospital picture". Neither reel's voice is confirmed.
   - Fix: state both reels as proof of the story, not of his voice. Lower the "PASS" on the Proof row.

3. **§ 4 Anchor test row "PASS by precedent".**
   - The header lists E as open.
   - Skin's precedent covers PHM and HB. It does not cover the new PT 9:16 crops of a 1440x1080 "4K UPSCALE", nor the 1980s stage VHS (named as the weakest shot).
   - PITCH-CHECKLIST § 2 wants a 2 s 1:1 test against the Prince ABC panel.
   - Fix: mark it OPEN. Give the PT and stage VHS crops their own test.

4. **§ 3 beats 2 and 4, § 7 (burned-in watermark).**
   - `proof/pt_couple_crops_1429-1438.jpg` shows "HWI-TV" bottom-right in every Michael X=832 tile. That crop covers about 7.5 s of beat 4 and the first 0.56 s of beat 2.
   - Taylor's tiles carry it too. § 7 lists only the Hotboxin banner.
   - "Not a competitor re-cut: PASS" also ignores that PT is a third-party "4K UPSCALE" upload.
   - Fix: add an HWI-TV row to § 7 and push the crop past it (zoom or X). Re-sheet it.

5. **§ 4 audio row.**
   - Prince is called "quiet but clean". `proof/audio-levels-v4.txt` has an integrated level for HB (-31.5 LUFS) but no gap or noise-floor measure.
   - -31.5 LUFS needs about +14 dB of static gain.
   - Fix: measure two HB word gaps (2321.80-2322.54 and 2323.06-2323.40), or drop "clean".

6. **§ 3 beat 7, § 4 Shape (the link).**
   - "After he died" follows "he has his life" (Farkas). The antecedent is ambiguous until the label is read.
   - v3 used Prince's own link line (BEATS P2, HB 2306.15-2310.97, "My father used to go to children's hospitals"). v4 drops it without saying so.
   - PITCH-CHECKLIST § 4 wants the link between speakers in their own words.
   - Fix: say the drop was deliberate, or add P2 (+4.8 s). Add the ambiguity to the 5K pre-mortem.

7. **§ 3 picture spans vs slots.**
   - Beat 1: 3.0 s of picture in a 3.12 s slot.
   - Beat 2: 0.56 + 6.6 = 7.16 s in a 7.26 s slot.
   - Beat 7: 4.6 s in a 4.70 s slot.
   - Picture total is 43.58 s against 43.96 s. v3 item 3 was the same defect.
   - Fix: state exact durations, or say which shot absorbs the gaps.

8. **§ 3 beats 1 and 2 (picture edges).**
   - In `proof/pt_1438-1464_0.5s.jpg` the 1446.50 tile is already a dissolve into Taylor. "Studio wide to 1446.90" cannot be assumed pure.
   - In the stage sheet, 3107.00 starts a whiteout flash and 3103.75 is a whiteout. 3104.00-3107.00 ends on the flash.
   - Fix: re-sheet at 0.04 s around 1446.3-1447.0 and 3106.75-3107.25. Set the in and out inside clean frames.

9. **§ 3 beat 8 end hold.**
   - Prince says "and stuff like that" at HB 2330.68-2331.46.
   - Audio ends at 2330.62, so the 0.6 s hold on his face (HB 2330.62-2331.22) shows him speaking with no sound. The tile at 2331.00 shows it.
   - Fix: freeze a frame, or end the picture at 2330.62.

10. **§ 4 G2 "PASS".**
    - Beats 4 and 5 are 14.5 s of nurse/liver audio over a 1995 TV-studio sofa and stills. Only beat 3 (4.4 s) shows the Budapest event.
    - G2 asks for footage of the thing itself.
    - Fix: mark it PARTIAL and say so.

11. **§ 4 G5.**
    - The file drops HB 2332.08 "I only did that for like three times". "I used to go... we would just go" then reads as regular volunteering.
    - § 7 bans it only for the title.
    - Fix: add a G5 note and keep the title and captions free of "kept going".

12. **Header counts and the IG source citation.**
    - "35 posts read": v3 (18) + IG-BEATS (16) = 34, and DRM-tzzDELB is in both (33 unique).
    - § 2's "Taylor's line... none on IG" cites IG-BEATS, which has no Taylor search.
    - The Taylor search is in IG-SEARCH-LOG row 1454. It returned DX-mu-JRomv, "Taylor defends MJ" after the 1993 allegations, 36.1K likes / 4,650 shares. That is omitted and bears on the allegation flag.
    - Fix: recount and cite correctly.

13. **§ 2 and § 6 "narrated tellings top out at 83,550".**
    - `api/s09_v.json` has 309,024 (eWQp1E6ImY0, 1:27), 120,188 and 89,768 above it.
    - Only 1_E93kxMeXI is a Short. The 43,533 and 26,035 figures were not located in the same search.
    - Fix: say "narrated Shorts".

14. **§ 3 subscribe prompt at ~25 s.**
    - That is "does that mean he's going to die?" (25.5-26.7 s in the cut), the drop, not a quiet spot.
    - Fix: move it to about 21 s, or to the Lisa Marie cut-in on "She said that he needs a liver".

**FIX-FIRST:** 2 (proof overstated), 4 (HWI-TV watermark in the default), 3 (anchor test shown as PASS), 1 (missing "NOT max effort yet" line and card fields), 6 (the Prince link), 9 (mouth moves over the silent hold).
