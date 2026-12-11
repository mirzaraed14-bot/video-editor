VERDICT: FIX THEN SEND

Cold read of `VERDICT.md` draft v0.2 (files only, 10 Dec 2026). No media played, no network.

## What checks out
- Every quoted word and every time in THE SEQUENCE matches the transcripts. `python -I tools/seq_words.py` reproduces all six rows. I also re-read the raw words in `asr/jp_moon.wav.en.json` (file 34.14-39.48, 86.42-87.56, 89.66-92.70, 99.10-103.02) and `words.json` clip `paris_chd.mp4` (3793.57-3797.65; 3770.76-3771.54, 3775.30-3782.05, 3783.44-3785.80).
- YouTube time is right: JP = 3610 + file time; CHD file time = YouTube time (4313.455 s file vs PT1H11M54S).
- Durations are right: JP 5.34 + 1.14 + 3.04 + 3.92 = 13.44 s; CHD 4.08 + 9.89 = 13.97 s; total 27.41 s; 49.0 % / 51.0 %.
- Camera claims match the 19 scene cuts and `proof/jp_moon_sheet.jpg`:
  - Beat 1 sits inside Paris's close-up (file 32.30-47.58).
  - Beat 2 sits inside the wide two-shot (59.03-88.15).
  - Beat 3 is Paris close-up to 92.23, then Josh's cutaway (92.23-93.86), and "here for." (92.30-92.70) falls in it.
  - Beat 4 sits inside Paris's close-up (93.86-103.14).
  - CHD 3766-3800 is one continuous medium shot (`proof/chd_3766_sheet.jpg`).
- Numbers match `api/`: JP 46,457 views (30 Nov, PT1H4M57S); CHD 2,052,065-2,052,096 views (12 Aug); fan clip `X8EySpOdRro` 722,606 / 12,511 likes / 20 s (25 Jul); `bz52PRfgtH4` 5,061,161; `A5REKjLFD8A` 2,193,318; `3sjL76JuLGk` 634,041; `VpFNXZfaCYc` 629,538. No `regionRestriction` on JP or CHD.
- Comment likes match `api/c_X8EySpOdRro.json`: 582, 367, 359, 198 (Billie Jean jacket), 94 (TikTok credit), 81, 67, 50.
- CALIBRATION line 61 (50 %, 5/7), the 7 members, line 79 and the scoring rule are quoted correctly. BANNED 5 Sep 6,060,678 and MOM 12 Sep 636,947 are correct. Swore really is all Zane Lowe after Affan's cut.
- Title: 4 words, 34 characters. Both alternatives are 5 words and 25 / 29 characters. SOP rule 1 (two source videos) is met. No swear, drug or self-harm word. Paris is an adult in both sittings. No music.
- Probe: JP 1920x1080 h264, 29.97 fps, 1.94 Mbps, -17.5 LUFS, LRA 3.0 (`proof/jp_moon_probe.txt`).

## Findings (most severe first)

1. **BLOCKER. The payoff has no Michael in it, and the picture that supplies him is unchosen and may be a banned still.**
   - Proof: beat 6 words are "if you're going to ... turn someone into something that is one of a kind when no one else has been able to hold a light to that ... make yourself miserable doing that." Paris never says Michael, dad or father in beats 5-6. In beats 1-4 she says "my dad" once (beat 1).
   - The referent "one of a kind" is supplied only by the cover ("an HD Michael picture over 'one of a kind ... hold a light to that'", table row 6). Rows 2 and 3 also use "an HD picture of Michael" and "an HD Michael moonwalk", all "not chosen" (§ 5, last bullets).
   - Three rules break:
     - SOP rule 3 bans static image overlays and still photos. Rows 2 and 6 say "picture".
     - SOP rule 7 and PITCH-CHECKLIST § 6 say zero placeholders and an exact HD link for every beat.
     - PITCH-CHECKLIST § 4 says the link must be in the speakers' own words, not one we supply.
   - Fix: choose and link the covers now. They must be HD video, not stills. Name each one by YouTube id and in/out. If none exists, the payoff must carry the referent in her words. Add "Michael" to a label that is on screen for the whole of beat 6, or end on a line where she says it herself.

2. **MAJOR. "Why nobody can be Michael" is the verdict's gloss, not her words.**
   - Proof: CHD words 3764-3785. The sentence before the cut is "when you place expectations on other people, you're just going to end up sour about it." Then "And also if you're going to ... turn someone into something that is one of a kind ... you're going to make yourself miserable." The "you" is whoever places expectations on her.
   - She does not say nobody can be Michael. She does not say "not even she" (§ 0 "What the viewer gets"). She says people who expect it make themselves miserable.
   - Also in the Short, the dropped "And also" makes "someone" read as a bare pronoun.
   - The overclaim is repeated in the description ("why nobody can be Michael"), the alt title "Nobody Can Be Michael Jackson", the premise line and the "Why it's interesting" row.
   - Fix: restate the premise as "people keep expecting her to be him, and she says that only makes them miserable". Reword the description. Drop the "Nobody Can Be" title.

3. **MAJOR. The title, the tone and the ending disagree, and the reorder is avoidable.**
   - Proof: JP beats 1-4 are light ("sweet", "funny", "lighthearted"; G3 in the verdict says "JP light and smiling"). The title says "REFUSED 😳", which promises a rebuke. The refusal itself is beat 3 (about 3 s). The Short ends on "miserable doing that.", a different idea.
   - The V-A order also puts CHD beat 6 before beat 5, but in the source the "wrong show" line comes after (3793-3797 vs 3770-3785). The verdict admits the reorder (§ 0 "Order note").
   - V-B keeps the source order and ends on the laugh. With "Don't Ask Her To Moonwalk 😳" (5 words, 25 characters) it would match the tone and need no reorder.
   - Fix: pick title and order as a pair. Either V-B with "Don't Ask Her To Moonwalk", or keep V-A and retitle to the miserable payoff. Do not keep "REFUSED" with a "miserable" ending.

4. **MAJOR. "Paris on camera for every word" is false for three beats, and beat 2 has no crisp Paris at all.**
   - Proof: the verdict's own picture column.
     - Beat 2 (file 86.42-87.56) is inside the wide two-shot 59.03-88.15, where Paris is small. It is covered by a Michael image.
     - The last 0.47 s of beat 3 ("here for.") is in Josh's cutaway (92.23-93.86), covered by a Michael clip.
     - Beat 6 is partly covered.
   - SOP rule 3 reading: every line from HD video where that speaker is on camera. Cutaways are allowed, but not a wide shot as the only picture of her.
   - Fix: drop beat 2 (1.14 s). Beats 1 to 3 then read "...front row and center. And I just looked at him and I was like, I'm not going to moonwalk..." and stay in her close-ups. Remove the header claim, or say which lines are covered.

5. **MAJOR. SOP 3 is marked PASS but the evidence row says the test is not done and the look is below the bar.**
   - Proof: § 4 row "SOP 3": "below the finished Prince tile ... The 2 s Iris + Proteus test is a build step". PITCH-CHECKLIST § 2: at or above Prince passes; just below means test a zoom-out; clearly below is a kill. I looked at `anchor/jp_face_delivery_pair.png`. It is soft at a 520 px face crop.
   - CHD's quality claim is by eye only. The CHD LUFS (-16.3 / -15.0, peaks) and the F0 values (180-188 Hz) have no file in `proof/`. Only `jp_moon_probe.txt` and two sheets exist.
   - Fix: mark SOP 3 OPEN until the 2 s test is run on JP and CHD. Save the CHD loudness and F0 output to `proof/`.

6. **MAJOR. "No AW upload title has 'moonwalk'" is false.**
   - Proof: `aw_uploads_2026-12-09.json`, 25 Apr 2026, "Jaafar Jackson On Perfecting His Uncle's Moonwalk", 2,629,018 views. The § 2 first-telling bullet cites this file for the claim.
   - It does not make the story a repeat (it is Jaafar, not Paris). But the evidence sentence is wrong, and it is a 2.6M moonwalk Short on our own channel that belongs in G4 and in the audience-fit note.
   - Also the title word "REFUSED" overlaps "Mother Refused To See His Body" (2,020,800, 20 Oct). That is a pattern point in its favour.
   - Fix: correct the sentence, add the Jaafar Short to the freshness row.

7. **MAJOR. Cited evidence is missing from the folder.**
   - Proof: `api/` holds s01-s09 and s11-s13, with no s10. The verdict cites s10 three times:
     - "s06-s10" (G4 and § 3a row 12);
     - the beat-1-4 search "…why didn't you moonwalk" (§ 5);
     - "Neither CHD line is clipped (`api/s08`, `api/s10`)".
   - § 5 says "13 searches (s01-s13)", but 12 files exist. The `src/` and `web/` folders are empty.
   - Fix: re-run s10 and save it, or remove the claim and the count. The "no Short joins these" and "CHD lines not clipped" statements rest on s10.

8. **MAJOR. The verdict is stale on Instagram.** Pass 2 has finished.
   - Proof: `ig/IG-LOG.md` "Pass 2": 8 of 8 loads, no block. The best match is `DbRxlK9AF6K`, 1,869 likes / 62 comments / 188 reposts / 394 shares (the verdict gives 1,809 / 62 / 385 from 17 Nov). Three phrasings returned "No results". No post of the podcast retelling exists. 4 of the 5 "paris jackson moonwalk" results were not opened. The caption says "if that's what you were hoping for", not "came here for".
   - The verdict still says PENDING in § 0, § 3a row 4, § 4 (Proof) and § 5. IG proof is about 1.9K likes, the weakest first-filter evidence of any pick.
   - Fix: fold in the pass 2 numbers and counts. State plainly that Instagram proof is small. The hub decides with that stated, not with "pending".

9. **MINOR. The cell-fit caveat is unsupported and partly backwards.**
   - Proof: § 2 says "Michael is the subject in 5 of the cell's 7 members". No file says this. CALIBRATION's list shows three members that are the children's own stories (Kids Didn't Know Their MOM, FORCED To Mask, Daughter Attempted S**CIDE).
   - So "Paris's own story" does fit the cell, and the "no measured cell, 15 % floor" fallback is overstated. The real thin spots are n = 7, no member since 10 Nov (CALIBRATION), and Paris's last follow-up at 51K on 25 Nov.
   - Fix: delete the 5-of-7 claim. State the caveats that the files support.

10. **MINOR. G5 "Facts" is PASS on evidence that was not viewed.**
   - Proof: § 5 says the fan clip pull is "queued (fact check only)". The outfit ("Billie Jean jacket and a Dangerous album T-shirt") comes from one 198-like comment that says "I believe she was talking to the guy". The verdict states it as the fan's outfit and plans a cover picture of it (beat 2).
   - Fix: mark G5 OPEN until the clip is viewed. Do not show an outfit on screen that is not confirmed.

11. **MINOR. The hook has dead air, and "speech 27.41 s" is span length, not speech.**
   - Proof: `jp_moon_probe.txt` silences inside beat 1 (file 34.14-39.48): 35.49-35.91 (0.42 s) and 36.89-37.74 (0.86 s). The words "and" (36.62-37.78) and "was" (37.78-38.58) are stretched.
   - Fix: tighten the beat-1 joint around "dad ... and was like", or accept it knowingly. Say "kept span 27.41 s".

12. **MINOR. Beat 5 loses its setup, and the spacing advice leans on a pick that now fails SOP.**
   - Proof: the source runs "I'm doing a rock show. I'm screaming into a microphone and someone's like, why didn't you moonwalk on stage?" (3791.40-3793.55). The Short starts at "someone's". "Wrong show" in her mouth is a genre joke. In the Short a stranger will read it as "not a Michael show". That fits, but it is a different meaning, so the 17 Nov finding 2 is "reframed", not "fixed".
   - Separately, § 3(b) says post Swore first. `projects/mj-paris-night-he-swore/BRIEF.md` line 49 says "SOP rule 1 fails: one source (Zane Lowe) now that he cut Call Her Daddy".
   - Fix: consider starting beat 5 at "I'm doing a rock show" if length allows. Say that Swore itself is not yet SOP-clean.

13. **MINOR. CHD is 51 % of the Short and the verdict's own risk 1 says Affan cut a CHD beat from the last two Paris Shorts.**
   - Proof: `SEQUENCE-daughter.md` line 3 ("alex cooper bit is not good") and Swore's BRIEF line 9. If CHD goes, SOP rule 1 fails.
   - Fix: put this in the first lines of the pitch as his call, with the fallback (none exists on disk per s06-s10).
