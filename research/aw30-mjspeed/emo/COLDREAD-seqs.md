VERDICT: SEQ-stevie-michael = SEND AFTER FIXES (F1-F6) · SEQ-bieber-booed = SEND AFTER FIXES (B1-B6). Neither is a kill; both are honest that nothing was heard.

Cold read, 30 Nov 2026. Checked against api/*.json, emo/asr/*.txt, SOURCE-CHECK.md, PITCH-CHECKLIST § 0-3. S = Stevie file, B = Bieber file.

## Numbers and dates (check 1)
- MATCH in the API JSON: 14,293,074 (Ycq0cJVqhGQ, 29 Oct 2025) · 9,478,554 (bXoX_uZvRL4, 13 Aug 2026) · ET 7,561,415 (31 Aug 2015) · 4,164,796 (HKzS0IOsIX0) · 17,229,098 (evwfT2eUKeY). Our own 2,019,547 / 48,296 / 35,891 match emo/api/uploads.json.
- Comment likes match: 3,845 and 30,569 (cm_JyPCD13 / cm_Ycq), 76,301 (cm_bXoX), 1,261 (cm_uiIBB), 1,051 (cm_HKzS).
- NOT in any API file (Chrome page reads only): 10,421,502 (okSc7Sj_npk, "May 2026"), Fallon 9,774,105, BBMA 3,795,768, Rock Hall 2,403,349. The Fallon, BBMA and VMA-fan videos have comments but no stats row. Fix: tag these four "page read, not API", or add them to v30/v31.

## Findings
F1 HIGH (S, beat 1). The claim "ASR caught only the second half of this sentence" is false. ASR 3933.68-3952.32 reads "But as much as I can say that you mean it, I do know that God is good." It contains nothing of "wished I didn't live to see". The line rests on CNN print alone and the 3933-3940 timing is a guess inside a 19 s ASR segment. Fix: write "NOT in ASR, unheard", and do not caption or cut it until it is heard. The hook text HE NEVER SAW MICHAEL'S FACE is safe without the quote.

F2 HIGH (S, title 3). "Stevie Couldn't Finish Michael's Song" is wrong by the file's own evidence. Comments say he recovered (cm_JyPCD13: "he came back STRONG", "so he could finish the song", recovery at 2:04), and variant C ends on it. The arc line "he can't get through it" is the same overstatement. Fix: drop title 3, and write "breaks down mid-song and carries on".

F3 MED (S, beats 2+6). ASR shows beat 2 (3952.3-3971.1) and beat 6 (3971.1-3984.5) are ONE continuous passage: "…God must have needed him far more. Michael, I love you…". The cut puts the song and the breakdown between them, so "I love you" lands as a last word after the breakdown, though he said it months earlier, before the song. Not false, but say so on screen (a "JULY 2009" card on beat 1) or end on the live breakdown. Also beat 2 gets a 7 s slot (5-12) for a ~10 s sentence inside a 19 s ASR segment; re-time it.

F4 MED (S, beat 3). "Michael, why didn't you stay?" is in ASR (4145.62-4153.62, one segment for five words) but unheard, and the claim that he "puts Michael's name into the song" or "changes the song's words" is unchecked against the lyric sheet. Fix: check the lyric. If the original has other words there, say "he sings", not "changes". 4056.6-4062 is the first 5 s of a 26 s ASR segment (fine). The cut jumps 83 s inside the song, so it needs a musical cut.

F5 MED (S, copyright). The Content ID flag covers beats 3 and 5 only. Beats 1, 2, 3 and 6 are a CBS broadcast, a ripped "(4K)" file, with the CBS lower-third; none of this is flagged. The 60 fps is interpolated. Fix: add "CBS broadcast footage: claim possible on beats 1-3, 6" to Flags, and crop above y 820.

F6 LOW (S, facts). The "(1974)" for the Jackson 5 backup is not in the CBS commentary; ASR 4393.56-4402.20 says "early 70s". The date is true but not from the cited source. Beat 5 timing (1:26-1:52 = 26 s into a 12 s slot) comes from low-like timestamp comments (205, 142, 7 likes) only; the SEQ already says "frame-check". "Months later" is right (7 Jul to late Oct 2009), but the date is only in MOMENTS.md, so add it to Flags.

B1 HIGH (B, arc). Fallon says "Last time I was at an awards show, I was booed." He does not name the BBMA. The Short joins BBMA 2013 to that line and calls it "in his own words". The join is ours, as the checklist's "link in their own words" rule says. Fix: add "he doesn't say which show" to Flags, and have the card say "2013: BOOED AT THE BILLBOARD AWARDS" as our fact, not his. Source the BBMA boo from the broadcast, not comments.

B2 HIGH (B, beat 6). "…you can't help but feel judged. … It was authentic. It was real." appears in no evidence file (not in SOURCE-CHECK, not in the Fallon comments). The ellipses would join sentences whose subject is unknown (judged by whom? real = the tears?), so the splice may change meaning. Fix: mark it "UNSOURCED, hear first"; default to ending on "I was booed."

B3 MED (B, quote text). SOURCE-CHECK prints "I just wasn't expecting them to support me"; the SEQ drops "just" and calls it "verbatim". The Fallon comment also lacks "just". Fix: lock one by ear, and delete "verbatim" until then. Beat 2 ("This is not a gimmick. I'm an artist and I should be taken seriously.") joins two printed sources (Latin Times, Salon prints only the first sentence), so it may be a reorder. Beat 1 "I'm 19 years old. I think I'm doing a pretty good job." is printed-source only. All of it is unheard.

B4 MED (B, timestamps). The boo marker "comment 0:40" is "0:40 Goosebumps" (7 likes, cm_1bxMsVOlZEA), which does not mention the boos. The VMA marker "5:33" is a 7-like comment. Both are weak. Another BBMA comment ("1:43 seeing Taylor and Selena smiling") means Selena is on screen in that footage; check the frames if the "Selena is not ours" line must hold.

B5 MED (B, dunk risk). The title promises "Why" and the top ET comment (1,942 likes) says "He wasn't crying over Selena, stop spreading rumours", while a Fallon comment (1,336) says "he was going through a heartbreak". Expect a Selena fight in the comments. Fix: keep his words as the only reason, and prefer "Bieber Was Booed At 19" or the "Finally Cried" title (but see B6). Expect also "he was booed because of how he acted in 2013", so don't claim why they booed.

B6 LOW (B, titles). All three titles are ≤5 words. "The Night Bieber Finally Cried 🥹" is close to a 23,785-view "The Night Justin Bieber Finally Exhaled 💔🎤 | VMAs 2015" (0IUWnOCzNKk). VMA footage is also 720p fan upload / MTV: Content ID is stated, but the checklist's sharpness test against Prince is not done. The bottle variant B uses someone else's Short (find the original), and the teen's crowd must be checked for children.

## Checks that pass
- Minors: S says Stevie-only frames (children in the front rows); B has no minors except the optional bottle clip. Both OK as written.
- Censor words: none in either; "bull" and "knuckleheads" are left out. No defamation: B says "part of the arena", never "everyone".
- Titles all ≤5 words (S 5, 5; B 5, 5, 5). Fine.
- Quote sources are labelled in both files. The comment trims keep the meaning (the 30,569 and 1,261 comments continue past the cut). The Motown and "grew up together" lines are correctly left out.
- Open gates to name when sending: nothing heard by ear (checklist § 1), no source download yet, and Pakistan playback is unchecked.
