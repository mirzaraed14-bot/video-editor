Counts: about 230 items checked, 9 wrong, 11 unsupported, 13 unclear (checker: independent, files only; no media, no web, no API).

Paths below are under research/aw-theory-book-2026-12-05/ unless a longer path is given. "Draft" = redo/PITCH-REDO-2026-12-05.md (line numbers refer to it).

## 1. Wrong or unsupported items

| # | Class | Draft text (line) | What the files say | File : line / key |
|---|---|---|---|---|
| 1 | WRONG | "Speed lonely 4 phrasings" (l.27-28) | The log has 5 distinct queries with lonely/alone: `ishowspeed feels alone` (17 Nov), `ishowspeed lonely akon car` (17 Nov), `ishowspeed singing lonely paris car` (17 Nov), `ishowspeed feel alone lonely therapy` (30 Nov), `ishowspeed lonely` (4 Dec). redo/PROOF-mall.md counts "strict 3, loose 7". Nothing gives 4. The two Akon-song searches are about a song joke, not fame. | research/deep-research-2026-11-14/yt_api_log.jsonl lines 1299, 1526, 1537, 3058, 3829; redo/PROOF-mall.md:3 and A.5 |
| 2 | WRONG (inside the draft) | "lost three times, 74K, 81K and 89K" (l.95-96, l.164-165) vs "Closest losers ... (81,854) and ... (75,191)" (l.114) | The same draft gives 75,191 and 81,854 for two of those losers, and 74K for the first. aw.tsv has 75,190 and 81,854. The third loser (89K) is not named or found. BANK-mj.md:198 itself carries two versions: POOL "74K / 81K / 89K", CLUSTERS "69-81K x3". 75,191 comes from refresh_1845.json (18:39), 75,190 from aw.tsv (15:53); no file is named next to it. | tables/aw.tsv:95 and :98; redo/api/refresh_1845.json (no4eGGzRwVM); redo/BANK-mj.md:198 |
| 3 | WRONG | "Shorts since 1 Sep that name the mall stayed under 200,000" and "The big tellings on other channels are from May and June" (l.165-166) | The cited file says the best ENGLISH one is 194,693, and lists a Korean telling at 7,229,266 posted 25 Sep ("had to rent the whole mart") as an exception. The draft drops "English" and the exception. A 25 Sep upload also breaks "May and June". | PITCH-2026-12-05.md:180; tables/pitch_mj_store_recent.tsv row 3 (MDEtTmBgnzY, 7229266, 2026-09-25) |
| 4 | WRONG | "You rejected 'Two Sons, One Vow' for this on 28 Nov." (l.160) | His 28 Nov line "its 2 people ith 2 stories colliding" does not name which sequence. VERDICTS says it "does not name which sequence it is about; it may be the Culkin one. Not resolved here." Row 31: Culkin not built, no verdict. | redo/VERDICTS.md:201 and row 31 (line 66); HUB.md:831-832 |
| 5 | WRONG | Orders table, rows 1-3: early readers "one idea" (l.123-125) | All three early readers said two stories: A "two stories stitched into one"; B "two stories, one theme"; C "two stories, stitched into one idea". Only the Darren text said "one story, but it jumps around". So "early reader: one idea" reverses what A, B and C wrote. | redo/COLD-READS-orders.md rows A, B, C (column "One story?") |
| 6 | WRONG | "Speed ends his answer with the same two words" (l.39-40) | In the P4 words file he says "I feel regular emotions just like everybody else." right after (I 107.92, everybody 109.58 to else 110.08). Beat 6 ends at the FIRST "everybody else" (107.36); his answer goes on. | research/aw-speed-2026-12-04/yt/P4.wav.words.json words[]; redo/WORDS-mall.md summary 1 (109.59-110.27) |
| 7 | WRONG | Parked: "5,000 faints ... PHM 277.16 to 281.90" (l.211-212; same in CANDIDATES row 39) | In asr_PHM.json "paramedics" runs 281.70 to 282.52. Out 281.90 cuts the last word in half; the line ends at 282.52. The second reading file starts at 1270, so it cannot check this. | projects/katherine-never-got-over-him/win/asr_PHM.json words[] ("paramedics"); redo/CANDIDATES.md:50 |
| 8 | WRONG (citation) | "two machine readings for each man (`redo/WORDS-mall.md`, `redo/asr/phm_1270_1506.med.words.json`)" (l.30) | WORDS-mall.md says for Michael: "no second WORD-level reading exists" and "30 years: ONE reading only". The second Michael reading is the later med.words.json file, which WORDS-mall never mentions. The draft's "'30 years' is in both readings" is true only against the new file; WORDS-mall still says the opposite (and flags "in" vs "on", which the new file does not have: it reads "in"). | redo/WORDS-mall.md summary 3, 4, 12; grep for "phm_1270" finds only the draft |
| 9 | WRONG | "The six places where the two machine readings differ are listed" (l.13-14) and "Words to hear" (l.77-84) | Item 6 (beat 6 edge) is not a difference between readings. Real differences NOT listed: beat 2 second reading is 0.54 s later at the start (1300.24 vs 1299.70); beat 4 is 0.16 s later in, 0.30 s later out; beat 5 first reading has an extra "but" (1398.10-1398.18) just before the in point and the second reading's "It" is 0.20 s later; beat 3 pauses differ: second reading has NO 0.90 s gap before "pretending" (knew ends 1346.50, pretending starts 1346.50), so the "Tight cut" pause times come from the first reading only. | asr_PHM.json vs redo/asr/phm_1270_1506.med.words.json (see section 2) |
| 10 | UNSUPPORTED | "the kind of Short you called not clever on 5 Dec" (l.206) | No file records him calling a single-source Short "not clever" on 5 Dec. His 5 Dec words in WORKING.md are the ask for "something really clever". Only CANDIDATES.md:14 asserts it, with no source line. | redo/WORKING.md:4; redo/CANDIDATES.md:14 |
| 11 | UNSUPPORTED | "25 searches and tag or reels-tab loads, 30 reels with numbers" (l.26) | The B.0 table adds up to 27 loads (T1 4+2, T2 5+2, T3 1+3, T4 0+2+4+4 = 6+7+4+10). It is 25 only if two repeated phrases (`ishowspeed emma grede`, `ishowspeed michael jackson`) are counted once. No file states 25. 30 reels is right (7+12+2+9). | redo/PROOF-mall.md B.0 (lines 337-346) |
| 12 | UNSUPPORTED | "Instagram read in your Chrome today (about 36 loads, no block)" (l.25) | No file says 36. IG-SPEED-MJ.md lists 10 searches + 11 posts (21); IG-GAPS.md says "9 searches, 13 post pages" but its tables hold 3 searches + 11 posts. Sums are 35 or 43. | redo/IG-SPEED-MJ.md; redo/IG-GAPS.md:3 |
| 13 | UNSUPPORTED | "this morning's [Short] from the same interview at 5,723" (l.158-159, l.115) and "This morning's Speed Short is that outcome so far" (l.180) | Tying this Short to the Aspire interview is unconfirmed: "No file maps this id to the 4 Dec build"; "title differs, unclear". 5,723 is right (refresh_1845.json); 7 h 22 min after posting, so "about 7 and a half" is fine. | redo/BANK-speed.md:14; redo/VERDICTS.md:172; redo/WORDS-mall.md part 3c |
| 14 | UNSUPPORTED | "All three are crowd and dance comparisons on Speed-fan channels. None uses either line." (l.149-150) | PROOF-mall says the on-topic lists were "judged from the titles only (nothing played)". Nobody checked the content of these three Shorts for the two lines. | redo/PROOF-mall.md A.0 |
| 15 | UNSUPPORTED | "About 38 s" for "Millions Know Speed, Not Darren" v4 (l.221) | No file holds a length for v4. Only a text description of the v4 beats is in COLD-READS-orders.md. v3 is "~46 s, ~39 s without the Sep 2025 tour stream". | redo/COLD-READS-orders.md row "Darren v4"; redo/VERDICTS.md row 13c |
| 16 | UNSUPPORTED | "The Fable advisor ... called three times so far, the last on whether to change the lead" (l.8-9) | No file in the folder records any advisor call. Session claim, cannot be checked from files. | grep "advisor" in redo/*.md: nothing except VERDICTS.md rows 11 and 42 (a Nov rule) |
| 17 | UNSUPPORTED | "the two most-mobbed men of their time" (l.44); "Two men mobbed everywhere they go" (l.111) | No file ranks them as the two most-mobbed men. Superlative, no source. | none |
| 18 | UNSUPPORTED / contradicts | "The film's own music sits under his voice on beat 4 ... and beat 5 (lower); a low bed sits under beat 3" (l.103, l.169) | The text report says the opposite: "Music versus store or room ambience: cannot tell." and "Whether that sound is music, store ambience or both: CANNOT TELL from these numbers." Only a spectrogram image (beats_exact_stack.png) and a line in PROPOSALS-FOR-HUB-redo.md:50 say music. In the image, beat 4 (row 4) shows steady horizontal bands, which fits sustained tones; it does not prove music. | redo/PICTURE-mall.md:17, :118; redo/proof/spec/beats_exact_stack.png |
| 19 | UNSUPPORTED (overclaim) | "40 candidates logged with the reason each one lost" (l.24) | Rows 1 (LEAD), 2 (SECOND), 18-19 (WAITING), 38 (RUNNER-UP), 39-40 (PARKED) did not lose. | redo/CANDIDATES.md status column |
| 20 | UNSUPPORTED (no file named) | Our own numbers in the gate block: "(566,356 ...)", "(81,854)", "(75,191)" (l.113-114); "1 in 9 ... (3 of 27)" (l.178); "Mindstance's clip ... 27,417 after two days" (l.147) | No file is named next to these. Values themselves match aw.tsv, except 75,191 (aw.tsv has 75,190) and "after two days" (the clip was posted 4 Dec 02:50 UTC and read 5 Dec about 13:39 UTC: about 1.4 days). | tables/aw.tsv:75, :98, :95; redo/api/refresh_1845.json (t6LeDcCKWW4) |

Numbers that CHECKED OUT (no finding): bank rows 228 / 45 / 37; CANDIDATES 40 numbered rows; rows 38-40 text; VERDICTS "53" (Table 1 has 53 rows); IG DggoVCkNdjG 754k / 47.3K / 164.4K / 7.1K; DgfS2_eOT5f 732.2K / 54.6K; DdzHMk0H1ob 380.1K; DakEl-btN1H 1.3m / 78.2K / 18.3K; CwWgV-yoixS 141.2K; Munich 104m / 6.5M / 446.3K / 52,463,907; all YouTube view counts in the Proof table (27,982,368; 15,934,514; 15,688,368; 12,663,225; 30,242,669; 24,220,530; 19,864,241 up from 18,296,157; 926,590; 920,755; 27,417; 92,790 up from 6,867; 793,236; 13,846,175; 24,381,358; 2,791,960); the 20-id refresh; "12 searches today" (log: 12 by aw-theory-book on 5 Dec); the 60-90K price in COMPARE.md:55; the 80 MB Demucs file (lab-notes.md:1263); SEQUENCES.md:233 offset 1236.59; face 668 / 772 / 883 px; all cold-read scores in the draft table; "5 of 14 one story, 9 two" (scores table adds up: 1+0+2+1+1 = 5 one, 1+3+1+2+2 = 9 two); "all six", "4 of 4", "nobody scored send above 6" (max send is 6, MF version 1); every quoted reader phrase in the draft appears in COLD-READS-final.md.

## 2. Beat-by-beat word comparison (first reading = asr_PHM.json / P4 words; second = phm_1270_1506.med.words.json)

Length arithmetic: 9.75 + 6.24 + 17.84 + 2.70 + 7.08 + 5.03 = 48.64 (draft right). Speed 9.75 + 5.03 = 14.78 (14.8). Michael 6.24 + 17.84 + 2.70 + 7.08 = 33.86 (33.9). Runner-up 2.70 + 6.24 + 4.72 + 17.84 + 7.08 = 38.58 (draft right). Every in time equals the start of the first kept word and every out equals the end of the last kept word in the first reading, except where noted.

| Beat | Draft in-out, length | In = first word start? Out = last word end? | Quote vs first reading | Quote vs second reading |
|---|---|---|---|---|
| 1 Speed | P4 12.58-22.33, 9.75 | "You" starts 12.58; "myself." ends 22.33. Both exact. | Draft has "Like I can't even go". P4 words file has NO "Like" (stuff. 14.08, I 14.24). Draft says so itself. Otherwise word for word. | (P4 has one word file; WORDS-mall A and B have "Like"). Two internal gaps of about 1 s: "just" ends 19.09, "spend" starts 20.03; "time" ends 20.69, "for" starts 21.75. Not mentioned in the draft. |
| 2 Michael | PHM 1299.70-1305.94, 6.24 | "it's" 1299.70; "basket" ends 1305.94. Exact. | Draft omits the stray "market" (1301.90-1302.14), as it says. Rest word for word. | Second reading: no "market"; "it's" starts 1300.24 (0.54 later); "basket," ends 1306.06. Same words. |
| 3 Michael | PHM 1333.38-1351.22, 17.84 | "So" 1333.38; "environment." ends 1351.22. Exact. | Word for word ("close the whole shopping mall, and he had people ... real environment."). Pauses: "he" 1342.18-1343.60, "had" ends 1343.98 (slow); 0.90 s gap between "knew" (ends 1346.22) and "pretending" (1347.12). Both as the draft says. | "close a whole shopping mall"; 1333.74-1351.70 (start +0.36, end +0.48, "up to 0.5 s" is right). Second reading has no gap before "pretending" and different "he had" timing. |
| 4 Michael | PHM 1487.42-1490.12, 2.70 | "This" 1487.42; "years." ends 1490.12. Exact. | Word for word. ("my" is a zero-length word, 1487.84-1487.84.) | "It was my first shopping experience in 30 years." 1487.58-1490.42. "30 years" in both. |
| 5 Michael | PHM 1398.18-1405.26, 7.08 | "it" starts 1398.18 but that "it" is only 0.06 s long and the word "but" ends exactly at 1398.18 ("fun. but it gave me"). "thing." ends 1405.26. | Word for word. "wasn't the real thing" in first reading. | "It gave me a chance to see, in my way, ..." "wasn't a real thing". No "but". "It" starts 1398.38, end 1405.48. |
| 6 Speed | P4 102.33-107.36, 5.03 | "I'm" starts 102.33; "else." ends 107.36. Exact. | Word for word. 0.06 s after "mean," (ends 102.27): true. Alternate start 101.44 = start of "I" in "I mean, yeah, I mean,": true; 107.36-101.44 = 5.92: true. | n/a. Note he says it again at 107.92-110.08 (see item 6). |
| Runner-up 1 | 1487.42-1490.12, 2.70 | as beat 4 | as beat 4 | as beat 4 |
| Runner-up 2 | 1299.70-1305.94, 6.24 | as beat 2 | as beat 2 | as beat 2 |
| Runner-up 3 | 1322.68-1327.40, 4.72 | "but" starts 1322.68 (first reading, 0.80 s long, to 1323.48). "thing" ends 1327.42, so out is 0.02 s short. | First reading is "but when when they see"; draft quote has one "when" and says "every word kept". | Second reading: "about." ENDS at 1322.88 and "But" starts 1323.44. The in time sits inside "about." in the second reading: a 0.76 s lead before the first clear word. |
| Runner-up 4 | 1333.38-1351.22, 17.84 | as beat 3 | as beat 3 | as beat 3 |
| Runner-up 5 | 1398.18-1405.26, 7.08 | as beat 5 | as beat 5 | as beat 5 |

Left out on purpose (first reading unless noted):
- Emma's question P4 6.40-8.50: "Do you think that the famous cost you anything?" 6.40 and 8.50 exact. WORDS-mall: A "famous cost", B "fame has cost": "machines disagree" is true.
- "I can't go to a restaurant with my family and just relax" P4 22.47-26.53: exact ("relax." 25.17-26.53).
- Hotel and mirror line P4 95.38-99.80: exact.
- "because I can't do it" PHM 1305.94-1307.30: exact. The 15 Aug Short carries it (WORDS-mall 3a).
- "I had my cousins ... it was great." 1356.78-1363.24: exact. (Second reading says "Had my cousins ... shopping. It was great." and ends 1363.38.)
- "They planned everything right down to the music." 1366.08-1370.06: exact.
- "It was just like being at Disneyland, in my opinion." 1494.10-1496.26: exact ("opinion." ends 1496.26). Second reading: "It's just like", ends 1496.48.
- "5,000 faints ..." 277.16-281.90: start exact, out WRONG (see item 7).
- Tight cut: "I" in "I can't even go" starts 14.24: true. Gap 1341.84 to 1343.98 and 0.90 s before "pretending": true in the first reading only. Arithmetic: 48.64 - 1.66 (14.24 start) = 46.98; the two beat-3 trims must remove about 2 to 3 s to reach "44 to 45": the draft's own numbers give about 2.3 s, so "about 44 to 45" holds only roughly.

Date note: the two Speed + Michael searches have "t" 2026-11-30 07:59:53 and 08:01:25 (draft: "both run on 30 Nov", correct on "t"), but their "day" key and PROOF-mall.md say 29 Nov.

YouTube search counts from yt_api_log.jsonl (distinct queries, "t" local date):
- (a) Michael shopping / supermarket / mall / store: 3 queries. `michael jackson shut down toy store for his kids` (23 Nov), `michael jackson supermarket shopping` (5 Dec), `michael jackson supermarket` (5 Dec). Draft "2 plus 1 near (toy store)": holds. No query with mall or closed.
- (b) Speed lonely / alone: 5 queries (17 Nov x3, 30 Nov, 4 Dec). Draft says 4: does not hold (see item 1).
- (c) Speed with Michael Jackson: 2 (`ishowspeed michael jackson`, `ishowspeed driver drove michael jackson`; both 30 Nov by "t"). Draft "2": holds.
- (d) Speed on Aspire / Emma Grede: 2 (`ishowspeed emma grede`, `ishowspeed aspire podcast`; both 4 Dec). Draft "2": holds.
- Draft pattern "4 / 2 plus 1 near / 2 / 2" does not hold for the first number (5, or 3 strict).

Channel numbers from aw.tsv (pulled 5 Dec 15:53), recomputed:
- 27 Shorts since 1 Nov: true. Middle 40,292: true. Three over 500K: 572,659 (10 Nov), 635,890 (16 Nov), 1,120,744 (17 Nov), all true (UTC dates). 10 Shorts 18 Nov to 3 Dec, highest 369,771, none over 500K: true. 32, 35, 37 s: true. 3 of 27: true.
- Titles with Michael, MJ or Jackson since 1 Nov: 13, middle 54,035, two over 500K: true by the stated rule, but one of the 13 is "How Michael Caine Found His Wife" (40,292). Michael Jackson only: 12, middle 72,146, still two over 500K.
- Speed titles: 5 ever, values 950,126 (29 Dec 2024), 368,160, 44,110, 73,389, and 3,253 in aw.tsv (the draft uses 5,723 from refresh_1845.json, which it names): true.

## 3. Reading the draft as the person who decides

Overclaims
- l.44 "the two most-mobbed men of their time" and l.111: no source (item 17).
- l.44-45 "Michael's one normal day had to be acted out around him": the file calls it a friend's kindness, and the cold reads found "staged" and "pretending" read as scandal to all 6 readers who saw them (COLD-READS-final.md point 6). The draft does not pass that on.
- l.49 first-frame text "Speed can't go to the mall.": 6 of the 8 readers who saw it found it a stretch, since he says he can't go "and just spend time for myself" (COLD-READS-final.md point 6). Missing from the draft, and it is on screen from frame 1.
- l.113 "Closest winner ... it holds the dream line": true, but its dream line was cut without "be like everybody else" (WORDS-mall 3a), so the claim "repeat of 5.7 s" is the only mention; see below.
- l.158-159 and l.180 "same interview" (item 13).
- l.149-150 "None uses either line" (item 14).
- l.103 "The film's own music sits under his voice" stated flat (item 18).

Unclear
- "Michael titles ... 13 posted, middle 54,035" (l.157): includes a Michael Caine Short; reads as Michael Jackson titles. Say 12 and 72,146, or say "Michael" openly.
- "A repeat of 5.7 s" (l.167): WORDS-mall summary 7 says "about 7.7 s of film" while its three pieces add to 5.6 s and the Short span 22.8-28.5 is 5.7 s. The file contradicts itself; the draft's 5.7 matches the arithmetic.
- "YouTube: no new search (cap)" (l.27) while the same bullet counts "Michael's closed mall 2": both of those were run today (log 4425 and 4427, 16:53 and 17:09). True only if it means "none in this redo pass". Say so.
- "Mindstance's clip of this line 27,417 after two days": about 1.4 days.
- "Beat 1 slow" fix: only the start is trimmed (to 14.24); two gaps of about 1 s inside the line are left, and readers called the opening slow. Not discussed.
- Beat 5 in point 1398.18 sits on a 0.06 s word right after "but" (first reading). Whether "but" bleeds in is not in the "Words to hear" list.
- The Orders table row 1 says "(this order, without the shoppers line)" but early order A also has the hotel-room line and no "gum" ending; it is not the same order as version 1 of today.
- COLD-READS-final.md heading says "The six versions read today" but lists five (file problem, draft count of 5 and 14 is right).
- Row "Speed first with his 'everybody else' second" (6/3, "one idea"): reader C wrote "two stories, stitched into one idea" (item 5).
- Runner-up scores: "scored the same" (l.141): version 3 scored 7/5, 6/4, 6/4 against version 1 at 6/4 and 8/6; not the same, small differences, and the file says the readers cannot rank staging.
- Date conflict 29 or 30 Nov for the join searches between the draft (30, by "t") and PROOF-mall.md (29).
- "Words to hear" says six places; five are real differences, and four more exist (item 9).

Decisions or numbers missing
- "Your calls" 1, 3, 4, 5 carry no recommendation. Only call 2 (title) has one. He is told "here for your call" and gets five questions. A line like "I would pick X because Y" is missing for the main choice (Speed + Michael or Michael alone), even though the draft holds evidence both ways (4 of 4 fan readers prefer Michael alone; the Speed version is the lead).
- No time or cost for the build is given, only for Demucs (80 MB).
- No count of how many people (Michael fans against Speed fans) the Short is aimed at, although the 5K / 5M paragraph depends on it.

Jargon and terms that a video editor reading in plain English will stumble on
- "Gate statement (PITCH-CHECKLIST § 0)", "Shape", "Judgment", "Source quality", "G4 Freshness", "G5 Facts", "G1 Quotable image", "G2", "G3" (never explained in the draft).
- "Demucs", "Iris, then Proteus", "sharpness test with the build recipe", "anchor", "1:1 crops", "spectrograms", "machine readings", "kill log", "bank rows", "reels-tab loads", "tag loads", "cold reads", "PKT", "P4", "PHM", "WORKING".
- File paths inside running sentences (l.25-34) and many "(file:line)" inserts make the Proof table hard to read.

Em dashes: none found (0 em dash, 0 en dash characters). A literal "→" and "x" are not used either.

Contradictions between parts of the draft
- l.95-96 and l.164-165 (74K) against l.114 (75,191) for the same loser (item 2).
- l.13-14 "six places the two machine readings differ" against the list, where item 6 is not a reading difference.
- l.8-9 "Fable advisor called three times" against the heading of the draft as a pitch with no advisor record anywhere (item 16).
- STATUS items 1 to 4 (all open) are not contradicted later: G4 OPEN, recipe test not run, no line heard by ear, 12 searches used. One soft tension: "What was done" lists "Frames looked at ... loudness measured" as done work, and the Source quality gate states music as a fact while the loudness report says it cannot tell (item 18).
- l.160 "You rejected 'Two Sons, One Vow'" against l.101, which quotes the same 28 Nov line without naming a sequence.
