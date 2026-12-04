# COLD READ: SEQ-balcony-berlin.md vs WINNERS.md and the files they cite (3 Dec 2026)

**VERDICT: SEND AFTER FIXES.** The quotes, times, view counts and the § 3 table all check out. The problems are story logic (beats 4-6), one picture-timing error, the price, and a few claims said flatter than the files support.

## What checked clean
- Bashir pt 11 (`lw11.words.json`): 152.29-156.80, 157.61-163.81, 182.48-186.32 match to the frame. ASR reads "let them fall" (the pitch says so). "Final night in Berlin" is at 276.14-277.8.
- ET (`snMguJ8UuyI.fw.txt`): 51.68-54.16 "24-year-old B.G. and Prince, who's 29" matches.
- KIIS (offset 1544): 9.74-10.68 gives 1553.74-1554.68; 20.46 gives 1564.46; 32.08-39.08 gives 1576.08-1583.08; 39.34 gives 1583.34. All match.
- Sunrise 248.69-262.43 matches the beat 5 words (see defect 4 on "that fact").
- API numbers (all matched): BANNED 6,059,827 · NO Idea 566,346 · MOM 635,343 · Son Saw 572,457 · BEST Dad 629,612 · Daughter Said THIS 42,421 · Broke Cycle 28,172 · TGqCXiYAVLo 18,276,757 · R23sIa1AzgA 7,821,568 · nfdU_Yimy1A 1,883,669 · MtnQ7ZYC6tU 3,579,345 · BrxtxAt2tSw 380,107 · arPcduE3FDw 7,741,040 · XHD5Oc4kzfQ 4,032,198 · NAZV-ucmf1A 125,502,812.
- Comment likes (all matched): 5,501 · 1,819 · 738 · 2,073 · 4,455 · 11,909 · 17,393.
- IG: 769K likes / 49.5K shares; 27.7K and 3,915; 425.9K / 81.4K; 393.3K / 48.1K all match `work/IG.md`.
- Base rates: 2 of 17 since 25 Oct, median 108,105, checked by hand.
- § 3 recount from the table as written: F 5 of 12; U 3 of 17; F plus child 5 of 7; F with no child 0 of 5; U plus child 1 of 4; U with no child 2 of 13. All six rates follow.
- Titles: lead 5 words, alternate title 5 words, Backup 1 is 4 words.
- Frames: no child in the Bashir 148-194 s strip. Prince and Bigi both wear red armbands in the ET crop. A boy in a red velvet tuxedo stands at frame right in the wide shot.

## Defects (fix before sending)

1. **Beats 5-6: "That armband" has no setup, and "his brother" is ambiguous.**
   - Where: beat 4 to beat 6, and the label "PRINCE · HIS BROTHER".
   - Problem: no earlier beat mentions an armband. Beat 5 opens "That armband was actually...", so a cold viewer asks "what armband?". Beat 6 ("This is my brother's idea") then arrives 14 s after the armband is named, and after the emotional peak (the hug line). "His brother" can read as Michael's brother.
   - Evidence: the beat 4 card says only "THAT BABY IS 24 NOW". The armband first appears in beat 5's picture note. KIIS gives the question ("You had an armband made from your dad's shirt", 1.72) but the cut drops it.
   - Fix:
     - Add a card at the start of beat 5, "BIGI'S RED ARMBAND".
     - Change the label to "PRINCE · BIGI'S BROTHER".
     - Preferably put "This is my brother's idea" (1553.74) right before the Sunrise line, so the hug line is the peak and "carry a piece of him" is the last beat.
     - Make the card name which brother is the baby, for example "BIGI (24) = THE BABY". The reporter line names two men and the viewer must guess which one.

2. **Beat 4 picture timing does not match the audio span.**
   - Claim: line-up 50.0-53.0 cropped to Prince and Bigi, then "Bigi's close-up 53.3-54.3".
   - Evidence: `proof/et_berlin_47-55_half-s.jpg` is 16 frames, 47.0 to 54.5 in 0.5 s steps. The wide line-up is at about 49.5-51.0, dissolving at 51.5. Bigi's close-up is at about 51.7-53.0, matching "24-year-old B.G.". Prince's close-up is at about 53.3-54.2, matching "Prince, who's 29". The line-up is already gone by 51.68, the first frame of the audio span.
   - Fix:
     - Use the line-up crop as a freeze or hold, or use ET 49.5-51.5 as picture only. State it as a hold, not as the original picture.
     - Correct the text: 53.3-54.3 is Prince, not Bigi.
     - Say the ET "EXCLUSIVE" bug sits bottom-left in every frame. It is in the crop and needs a decision.

3. **Hook breaks "claim only, no credit lines under the 0-3 s hook".**
   - Where: beat 1 table row has the label "MARTIN BASHIR · 2003", and H-a adds "Low label: BERLIN · 2002".
   - Rule: `feedback-hook-claim-only`.
   - Fix: no label in 0-3 s. Put one combined label at about 3-4.5 s, or leave only the Berlin label (the news) and drop the Bashir credit. Say so in the pitch.

4. **"Cut from their father's red shirts" is stated flatter than Prince says it.**
   - Where: arc line 3, "What is NEW" point 2, the first line of the README, and Flags ("The armband was Bigi's idea" is fine).
   - Evidence:
     - Sunrise: "made out of the red [corduroy] fabric that all of his red shirts were made out of". That is the same fabric, not the shirts themselves.
     - "Made from your dad's shirt" is the KIIS interviewer's phrase (1.72).
     - Prince's own reply never says the band was cut from a shirt.
     - The `fw.txt` reads "red coteroi fabric" and "it was that fact". "That fabric" is the large-v3 reading.
     - The Flags line on "red corduroy" does not cover "that fabric", the key word of the hug line.
   - Fix: write "made from the same red corduroy his father's shirts were made of" everywhere. Add "listen first: 'that fabric' (the fw.txt reads 'that fact')" to Flags.

5. **The "full circle: the city" is carried only by on-screen text, and two statements are shaky.**
   - In V-A no spoken line says Berlin. Bashir 276.14 and ET 0.00 are not in the cut. The new angle is the two cards.
   - The cited proof for "the 2002 balcony was in Berlin" is the line at 276.14 ("final night in Berlin"). It does not mention the balcony. The lw11 file has no ASR for 203-276 s and nothing in 148-194 s names Berlin. The fact is public record, but the file does not prove it.
   - "24 years later" (arc line 3) is wrong. Nov 2002 to Apr 2026 is 23 years 5 months. The baby is 24 by birthday. The 30 Nov top comment even says "23 yrs old now".
   - Fix:
     - Cite one more source for "Berlin 2002", or say "public record, not in our files".
     - Say "the same baby, now 24".
     - Say that V-A has no spoken Berlin. Make the Spare line (1576.08) standard if the join is the selling point.

6. **The price is back at the number the last cold read cut.**
   - Evidence:
     - `research/aw30-mjspeed/emo/PITCH-balcony.md` line 115: "130K / P(≥500K) 15 % (Was 180K / 25 % before the cold read)".
     - The new lock is 180K / 25 %.
     - That cold read (`COLDREAD-balcony.md` findings 3-4) said the three-factor claim fails and the comments are split. The 7.8M thread top comments are defences.
     - The new SEQ repeats the "MAGIC-FACTOR's three parts" claim (Shape line) and the "judgment already in every viewer's head" line.
     - The payoff is warm (Prince on fabric), not a wound told by the child. The 5-of-7 cell wins were mostly Paris's own pain.
     - Prince-voiced rows in § 3: Son Saw W (572K), SURPRISED L (284K), Skin L (128K), BEST Dad W (630K). That is 2 of 4.
     - `projects/mj-son-red-armband/PITCH.md` § 7 says this exact hug beat was already a Short at 48,403 (`8r7l1HKosgU`), and the earlier armband pitch was priced centre 140K / top 800K, under the bar. The SEQ pre-mortem does not mention the 48,403.
   - Fix: lock 130K / 15 %, or write exactly why the cut earned the raise. Add the 48,403 comparable and the armband pitch's 140K / 800K to the 5K pre-mortem. Delete "three parts" or score it part by part.

7. **Numbers with no file named, or that differ from the files.**
   - "34.4M SLY Short" (Hook H-b) is not in `api/*.json`. It comes from `aw30-mjspeed/emo/PITCH-balcony.md`, a 30 Nov pull (`-oBFYNRN0s4`). Name that file.
   - `UG9goo6j_vI` "111K": the files say 112,418 (today) and 112,274 (30 Nov). Fix to 112K.
   - "11 searches today" (header): `IG.md` says "12 searches run". Fix to 12.
   - "Earth Song injury / gunpoint (125.5M / 4.0M)": the pairing is reversed. Gunpoint is 125.5M and injury is 4.03M.
   - Lisa Marie `Xl3zyoU_-I4` 1,231,533 is the a01 pull. The c01 pull today says 1,231,505. Say which.
   - "he raised them well" (5,501) is in quotes but is not the comment. The text is "The Jackson's are raised well...". Use the real words.
   - ET quote "welcome to Berlin and the world premiere" and "24-year-old Bigi": the file reads "Michelle, welcome to Chile, Berlin," and "B.G.". Mark these as cleaned.
   - "10 Apr 2026" premiere: the only file support is a King of Pop Edits upload on 10 Apr 21:02Z (`b04.json`). Name that or drop the date.

8. **Backup 2 title is 6 words in its heading.** "Neverland Wasn't For Michael's Kids 💔" is 6. The Title line says "Neverland Wasn't For His Kids" (5). Make the heading match.

9. **Backup 1: proof overstated and "two people" unclear.**
   - The IG 393.3K row is "probably same first-Christmas footage, NOT CONFIRMED" (`IG.md` row 7). The SEQ lists it as proof of the footage. Mark it unconfirmed.
   - `IG.md` Verdict A mentions "62.1K", which is not in the table. Check that number before using it.
   - It names Elizabeth Taylor as the second person but says "no Taylor narration". She is not in any beat. Beat 2 ("Welcome to your first Christmas") has an unchecked speaker. Nothing in the audio sets up Taylor. Say that, or make the "two people" Michael and the unnamed host.

10. **"Nobody has joined the two" is flatter than two searches support.**
    - Evidence: the basis is `b03` and `b04` (two queries), two comment files and 12 IG searches. `IG.md`: "Nothing yet joins balcony + Bigi in one post".
    - The Bigi Berlin comments do mention "baby" and "Blanket" ("Michael's baby", 738; "Bigi was a baby not too long ago", 22), just not the balcony.
    - Fix: "found none in 2 YouTube searches and 12 IG searches".
    - Strongest outside proof is missing from the pitch: the top comment on the 34.4M balcony Short is "That baby is 23 yrs old now…" with 82,449 likes (30 Nov `PITCH-balcony.md` line 27). Add it. It is the best evidence for the "now" payoff.

11. **The lead is not coded under § 3's own rule.**
    - § 3 codes F / U / child, but the pitch never says whether the lead is F or U.
    - By the WINNERS rule it is F on the balcony wound, but the premiere and Prince story already ran in Son Saw (F), Siblings (U) and the armband lead. The pre-mortem itself calls it "the third premiere-set Short".
    - Fix: add one line, "coded F (?) because...", so the 5-of-7 anchor is not borrowed by assertion.

12. **Backup ranking is only half consistent.**
    - Backup 2 sits in the lead's own winning cell (first telling plus child voice) but is priced the same 10 % as Backup 1 (a follow-up, 2 of 13).
    - Backup 1 has real IG proof but was rejected on 5 Sep and killed on proof on 17 Nov.
    - Fix: if proof outranks cell logic, say so in one line, and say why B2's cell does not lift it. As written the two 10 % prices contradict the pitch's own thesis.

13. **Minor, fix in passing.**
    - The KIIS path uses a straight apostrophe ("Michael Jackson's Legacy"). The real file has a curly one (’). A copy-paste will fail.
    - The pitch says "5-beat" in the brief, but the table has 7 rows. Number them the same way.

## Is the story clear to a cold viewer (about 36 s)?
- Beats 1-3: yes. The accusation, his denial and "I'm not going to let him fall" land with no setup.
- Beat 4: no, not yet. The viewer sees a card plus a reporter naming two men (Bigi, Prince). Which one is the baby is left to inference. See defects 1-2.
- Beat 5: no. "That armband" has no antecedent. The payoff is Prince's own childhood memory (the hug), not the baby speaking, and the viewer has not been told Prince is a different person from the baby.
- Beat 6: "This is my brother's idea" only works if the label says whose brother. Today it does not.
- Beat 7: lands well ("carry a piece of him" echoes the balcony), if beats 5-6 are clear.

## Taste (not defects)
- Hook is Bashir's accusation, not Michael's claim. It works, but WINNERS says an interviewer's question as the hook does not separate winners.
- The long Sunrise beat 5 (14 s) is the slowest stretch. Cutting "And I'm sure people have seen photos of him in those" would keep the hug line and the fabric.
- Order B (reveal first) may beat V-A on a face-first scroll. It breaks "claim only", so it is only worth a test.
- Consider ending on the balcony callback ("carry") instead of black.
