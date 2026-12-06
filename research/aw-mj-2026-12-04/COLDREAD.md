# Cold read: SEQ-hospitals.md (read-only check, 4 Dec 2026)

Checked: all proof-table numbers vs `api/*.json`; every § 5 and backup word window vs the ASR JSONs; the PHM and HB proof sheets; the gate table vs PITCH-CHECKLIST.

Clean: every proof-table number matches its file. All 10 § 5 audio in/outs sit on word edges and match the words. Hook 2 matches. Sum of beat lengths is 37.9 s, plus 0.6 s hold = 38.4 s. The prediction's ranges and P(≥500K) are internally consistent.

## Defects, most severe first

1. **§ 5 beats 5-7 and § 7, Prince is not verified on frame from 17 s.** The plan, the pre-mortem ("Prince appears at 17 s") and the "two people" claim rest on a 6 s+ Prince close-up with a closed mouth over 17.3-25.5 s (8.2 s needed). The proof sheet `proof/hb_2340-2351_1fps.jpg` shows Prince close only at HB 2341-2344 (about 4 s). The words at 2342.1-2344.1 come from another speaker, so even that stretch is unconfirmed. The report itself says "only 2341.0-2341.7 verified". Fix: do the head-track scan now and write the verified HB spans into § 5. Until then write "Prince from 25.5 s, unverified split" and drop "on screen from 17 s" from the pre-mortem.

2. **§ 4 G5 Facts = PASS is overstated.** The checklist § 1 requires primary-source claims, a counter-evidence search, a last-12-months news check, and quotes heard by ear. The table cites a narrated channel (Sugar Shortz) and an uploader's description (Danny Farkas) as support, and shows no counter-evidence or recent-news search. The AP newsreel (`s09_v.json`, `9b4Q9r2_hV4`) says only that Jackson "is to pay all the medical expenses". It does not say he "paid for the search and the transplant". The label "HIS CHARITY: HEAL LOS ANGELES" rests on a GMB 2021 page that is not on disk or in any file cited. Fix: set G5 to PARTIAL. State that the transplant payment rests on the AP wording plus Michael's own words. Mark the charity label OPEN, or drop it and keep only the cap logo.

3. **§ 4 G1 quotes lines that are not in the sequence.** "bags of toys" (PHM 3184.6) and "a liver for him" (PHM 3230.3-3230.7) appear in no § 5 beat. The checklist says G1 quotes must come from the source of this cut. Fix: cite only lines that are in the cut ("hospitals as I do concerts", "He needs a liver", "he has his life", "read books to them"), or add a beat for the missing ones.

4. **§ 5 beat 4 picture, "Lisa Marie at the bed" vs the crop.** At PHM 3229 the wide frame (`proof/phm_3223-3256_1fps.jpg`, tile 7) shows the boy at the left and Lisa Marie at the far right. A 608 px crop at x540 (37.5-79.7 %) would clip Lisa and graze the boy's head. `proof/phm_childfree_crops.jpg` tile 7 does show Michael, Lisa and no child face, so the crop box is probably wider than stated. Fix: state the real crop rectangle that matches tile 7. Likewise for beat 6, where Michael's face sits at about 70-100 % of the tile and the boy's head runs to about 65 %, so "x ≥ 880" (61 %) touches the boy's head. Use x ≥ 940 or a punch-in.

5. **§ 9 B1, two backup out points cut mid-word.**
   - Paris CHD out 510.88 is the START of "Disneyland." (it ends at 511.50). Fix: out 511.50.
   - Prince HB out 1910.27 is the start of "this" (it ends at 1910.41), but the quote ends "like this". Fix: out 1910.41.

6. **§ 7 vs § 2, the default prediction sits above its own narrated comparables.** § 2 says the prediction is locked from the narrated comparables, and their ceiling is 83.5K. The default centre is 150K (1.8x the ceiling) with P(≥500K) 14 %, above the stated MJ base rate of 12 %. This is for a sequence the report itself marks WEAK on source quality and judgment, with the picture that carried the big proofs removed. Fix: either drop the centre to about 100K and P to about 10 %, or add one sentence naming the evidence that lifts it (Michael's voice, Prince's line, BEST Dad's 633K as the nearest AW comparable).

7. **§ 5 beats 3 and 5, same picture twice.** PHM 3163.0-3165.4 (the chair, eyes closed) is used in beat 3 and again as the top of beat 5, 11 s apart. Fix: use 3165.4-3167.9 or a freeze at 3150 for beat 5.

8. **§ 4 gate table, checklist rows missing.**
   - the anchor test (§ 2: 2 s test vs the Prince ABC softness reference) for the soft VHS footage;
   - "not a re-cut of a competitor's Short";
   - plays from Pakistan;
   - audience fit (52 % female, 25-44);
   - an Instagram proof row for Prince's line;
   - a named biggest failure.
   The § 2 IG proof is for wordless hospital reels only. `DePeYFuoC05` is the Jackson 5 in 1973 Seattle (`aw-mj-viral-2026-12-02/work2/IG-VIRAL.md` row), not an adult-Michael hospital visit, so "hospital-visit reel" misleads. Fix: add the rows with PASS/OPEN, and relabel DePeYFuoC05 "Jackson 5 1973 hospital visit".

9. **§ 8, title and length.**
   - "His Son Kept Doing This" is 23 characters, not 24.
   - Prince said he "used to go", and the title implies "kept" (ongoing), which is slightly stronger. Alt: "His Son Did It Too 🥹".
   - The default is 38.4 s, above the 27-37 s of AW winners. The report flags this for the stretch only. Add the same flag to the default, or trim 1-2 s (shorten the hold in beat 4).

10. **§ 5 beat 5, "She said..." has no antecedent.** The line begins at "She" (the nurse), and the nurse was cut out. Fix: move the in to 3211.4 ("I asked this nurse…", ends 3214.0) or caption "THE NURSE".

## Pictures, child-free check
No child's face appears in the stated ranges for beats 1-4, as far as the sheets show (PHM 3195-3199 is child-free, 3200 is not). PHM 3223-3225 and 3230-3238 are close-ups of the boy's face, so they are correctly OFF. The HB spans at 2305-2331 match the sheet: Prince close to about 2310, wide 2311-2317, close from about 2320. The cap reads "Heal Los Angeles Foundation".

## Musts
Present: lead plus 2 backups plus B3 card, hook, title, prediction, 2 hooks, 2 orders, pre-mortems, defaults, minors and censor flags, no music, 2 subscribe prompts. Missing: the MAX-EFFORT-GATE opening statement (the two Fable advisor calls and the cold read) is not at the top of the file. The first lines say "NO PICK" but never state what was done.

**VERDICT: FIX-FIRST** (items 1, 2, 4, 5 are factual or picture defects. The rest are small text edits).
