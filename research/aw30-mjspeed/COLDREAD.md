# COLDREAD: aw30-mjspeed (PITCH, COMPARE, IG, README), read 30 Nov 2026 against api/*.json, RESULTS.md, the two gate files

**VERDICT: SEND AFTER FIXES.** The numbers are clean (every view/like count I checked matches api JSON or RESULTS.md, and the s01/s02
volume counts re-compute exactly: 46/7/69.4M and 33/3/47.1M). The "no pick" call survives. What fails is source honesty on the
judgment evidence, three self-contradictions, one missing raw file, and an incomplete NOT-max-effort list.

Checked and OK: all AW view counts in COMPARE § 2 (Son 571K is 27 Nov, the rest 30 Nov); MJ non-family median 104.5K; every YouTube id
in PITCH § 3 and COMPARE § 1/3; s15 top-5; comment likes 27,360 / 1,752 / 620 / 5,058; 2024-26 gap races (89.5M, 19.4M).

## Defects
1. **README.md:5 vs PITCH.md:1 vs COMPARE § 4: best lead is ranked BELOW the runner-up.** README: best lead Speed 90K, "Runner-up: MJ Culkin
   120K". COMPARE:64 calls Culkin "MJ's best remaining card" at 120K. A runner-up cannot out-price the lead. Also COMPARE:54 (§ 3 row 1,
   the same Bolt angle) still says centre **~70K**, PITCH:28 says **90K**, COMPARE:64 says ~90K. Fix: one number for the one angle
   (70 or 90, with the reason it moved) and state that Culkin 120K is higher, so the "best lead" is the wrong label or the 90K is wrong.
2. **PITCH.md:27-30, the "judgment" evidence is from the wrong video.** Both "glazing" and "high school runner" comments sit under
   `R8qkdlb-CFA`, the *Fastest WOMAN Alive* Short ("stop trying to play her", "Atleast she asked what's that gentlemen's name"), not the
   Lyles/Bolt story. They have 27 and 143 likes; the counter-comment has 27,360. Nothing in any api file shows "everyone laughed at" him.
   PITCH-CHECKLIST: "a judgment we invent = FAIL". Fix: mark the Judgment gate OPEN/FAIL, say which video the comments are on, and cut
   "the loud kid everyone laughed at" (PITCH:26) or find a comment that says it. Beat 8's "pre-empts the glazing comments" (PITCH:49) rests on the same comments.
3. **Title "They Laughed. Bolt Didn't 🥹" (PITCH:25) contradicts beat 8**, where "Bolt laughs: 'No, no.'". Drop the title or the laugh. Also
   "was half right ... the fastest man in history said so to his face" (PITCH:26) is not what Bolt said: "I think so" is about going pro, and
   "No, no" is the answer to being at his level. "Half right" is our editorial line, shown as his verdict. Reword.
4. **s16 is cited three times (PITCH:10, :61, :63, README) as "came back empty", but `api/s16*` does not exist** (api has s01-s15, s17, s18). README says
   "s01-s16" and "16 of 30 searches"; the folder holds 17 search files. The "no join exists" freshness claim (G4) has no raw answer behind it for the
   7-keyword query. Fix: save the empty answer as s16, or drop the claim; correct the search count (17 saved) in README.
5. **Unsourced or press-only claims stated as fact.**
   - PITCH:17 "lost a 50 m race by inches", "gave it 20 percent", "Let's find somebody faster": press (Sportskeeda, Tribune), not in any api file; the line is
     flagged "press wording" only in the second sentence, the Lyles half reads as fact. Beat 1's "MrBeast race stream, 6 Nov 2024 (Florida, 50 m, $100K)" and
     "Jamal (16-17)" (PITCH:49) have no source in the folder.
   - PITCH:34 "the 2024 clip is vertical SD" is claimed with nothing downloaded or probed (item 1 of the NOT list says no frames). Say "unknown".
   - PITCH:40-47 Beat 2 "Speed: 'It's a tie!'", beat 3, beat 6-8 are all press text; the table labels them "to be heard" in the Words column, fine, but the
     title pick "Usain Bolt Was Genuinely IMPRESSED" (the pick!) is a quote nobody has heard. Name the title as conditional on the ear check (now only the parenthesis).
6. **150K bar is presented as settled; it is not.** HUB.md:133 lists "does the 150K bar stay, or rise toward 500K?" as an open question to Affan, and
   RESULTS.md (27 Nov) has him saying under 500K is not a winner. The verdict "NO PICK at the 150K bar" should say so; at 500K the verdict only gets stronger,
   but the reader should not have to know that. Related: COMPARE:10 says "every retelling since has lost" but Siblings did 218K, above 150K;
   COMPARE:38 "(~2 d)" is placed on all four retellings but only fits Cycle (Daughter is 5 days old, Siblings 16).
7. **"NOT max effort yet" list (PITCH:3-12) omits open gate items:**
   - G5 Facts: counter-evidence and the person's last 12 months (Lyles, Bolt, Speed) not searched (the checklist § 1 says it kills fastest).
   - Other tellings / other voices (Lyles's own account, Bolt's other interviews, Speed's coach "had a prediction", s17 SoggyToast) not searched.
   - Idea-run threshold: 25 candidate beats + kill log (7 angles logged), 5 peer channels, 40 IG reels read (about 5 posts and one 15-tile tab), the
     IG-SEARCH-LOG entries, and the CLAIMS.md check (K) are neither done nor named.
   - The PITCH-CHECKLIST § 0 gate table (G1 quotable image, G2, G3, G5, Judgment, Shape, Source, Proof, His rules, "Why it's interesting enough") does not exist;
     § 7 is prose, no PASS/FAIL/OPEN per gate. The 9-point card header (`### rank. title | lane | PITCH`) is not used.
   - Advisor: the gate needs two calls; one is named, "the final call follows" is fine, but make it a checkbox.
8. **Beat order vs fact guard.** PITCH:47 (correct: the 10.35 is an unofficial solo time, Bolt did not race him) conflicts with the arc "he loses ... two years later he
   runs 10.35" and the hook "lost by inches to ... Lyles" if beat 4 is cut as a pair: a 50 m race and a 100 m solo run read as a rematch. The caveat is in § 7 only; put
   it in the beat table (beat 4 label: "unofficial, solo") so the build cannot skip it.
9. **Confusing labels.** "Variant set B" (PITCH:49) is the ending choice, while § 5 variant B is a different hook/order; call them E-A / E-B. PITCH:59 says "(15 Shorts, s15)": s15 holds 50
   Shorts (15 are above 5K). "13 more at 5-32K" (COMPARE:54) is 15. README still shows the old 6-word title "The Fastest Man Alive Beat Him"; PITCH now says "Fastest Man Alive Beat Him" (5). IG.md:E
   says "15 tiles" but lists 10. COMPARE:3 "top 50 by views" is right only because ys.py forces order=viewCount; add "the API's top 50, one page".
10. **Minors/censor.** Minors is flagged (OK) but "Speed was 19" in Nov 2024 is right only because born Jan 2005; Lyles-race crowd footage unseen, so say "unknown, not checked".
    Censor "nothing known" should be OPEN until the audio is heard. Title lengths now pass 5 words ("Bolt Said He'd Go PRO" = 5; "Usain Bolt Was Genuinely IMPRESSED" = 5, 34 chars).

## Fix order
2, 1, 3, 4 (blocking), then 6, 7, 5, then 8-10. Re-read needed only if item 2 changes the Shape/Judgment gate result.
