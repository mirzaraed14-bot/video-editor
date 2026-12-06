# What changed in PITCH-REDO-2026-12-05.md after the second fact check (5 Dec 2026, 20:05 to 20:15 PKT)

The file as the second checker read it is saved as `PITCH-REDO-2026-12-05.before-fact-check-2.md`. Its findings are in
`COLD-READ-redo-facts-2.md` (5 wrong, 2 unsupported, 8 unclear). Paths below are under
`research/aw-theory-book-2026-12-05/` unless longer.

## A. The checker's 5 wrong and 2 unsupported lines
| # | Was | Now | Source |
|---|---|---|---|
| 1 | "26 other channels' uploads on file" | "25 other channels' uploads on file, plus our own" | `tables/*.tsv` (25 other channels and `aw.tsv`) |
| 2 | Speed repeats "everybody else" at "P4 107.92 to 110.08" | "P4 107.92 to 110.27" | `research/aw-speed-2026-12-04/yt/P4.wav.words.json` (last word 110.08 to 110.27) |
| 3 | "On 28 Nov you turned down a two-person sequence" and "every finding of the first is fixed here" | His real words about the "Did The Opposite" sequence, then "build raw in premiere": "a doubt, not a no". The fact-check line now says both sets of findings are applied and points here | `presets/youtube-shorts/abundance-wisdom/HUB.md:831-832` |
| 4 | "31 Shorts of it in three days and the best two stand at 92,790 and 27,666" | "31 Shorts of it in about two days, and the best two stand at 27,666 and 12,657. One more upload, outside that search, is at 92,790." | `redo/api/refresh_1939_searches.json`, `redo/api/refresh_1845.json` (`DANTvdVdSgI`) |
| 5 | The gate row said Michael "says himself" the line about the music; another cell called it the film's voice-over | "The film has the line ... (the files do not mark who says it)" | `redo/WORDS-mall.md:11` |
| 6 | Instagram "1 search with results, 4 with none" cited to one file | Both files and the count row are named | `redo/IG-SPEED-MJ.md`, `research/aw30-mjspeed/IG.md:22-23`, `redo/PROOF-mall.md` B.0 row T3 |
| 7 | "This morning's Speed Short is that outcome so far" | "Our own Speed Short this morning stood at 5,723 after about 7 and a half hours; no file says why." | `redo/api/refresh_1845.json` |

## B. The checker's unclear points that were acted on
- "Speed: 4K, clean audio, clearly sharper than the Prince shots" is now "a 4K file of a studio interview (not put through the sharpness test)".
- "nobody has made the join" (call 1) is now "no search I ran found anyone making the join".
- Point 4 now names the two July Shorts ("Loneliness That Ended Michael Jackson" 81,854; "Tragic Prison of Michael Jackson" 75,190, `tables/aw.tsv`), says other Michael Shorts that month passed 1M, says the 74K is probably the 75,190 Short, and adds Chris Story's toy-store Short (1,503,213 on 1 Nov, `tables/mj_three_ways.md:113`).
- The runner-up's "against" line now gives Chris Story's three "Michael Jackson Closed a ..." Shorts (7,523,239; 5,976,228; 1,503,213; `tables/mj_three_ways.md:111-113`).
- "A repeat of 5.7 s" is now "about 5 s": 5.7 s of the old Short's own time, about 4.8 s of the film inside beat 2 (1299.8 to 1303.4 plus 1304.7 to 1305.9, from `redo/WORDS-mall.md` summary 7).
- The Proof row says what its table covers; sound is in the row above it.
- Beat 1's two inner pauses (P4 19.09 to 20.03 and 20.69 to 21.75) are named under the tight cut.
- Minors check, PHM 1495 to 1498: "four young men in white polos" is now a group, with what the frame at 1496.5 shows (`redo/proof/check_PHM_1496.5.jpg`).
- Minors check, PHM 1396 to 1406: rewritten after a closer look (`redo/proof/minors_PHM_1403.5_1405.5_4fps.jpg`, `redo/proof/check_PHM_1397.0.jpg`). New flag: from about 1404.9 one person stands at the far end of the aisle, so beat 5's cart picture now ends at 1404.9 (the beat 5 row in the sequence table says so too).

## C. New work done after the second check (not seen by that checker)
1. **The sound under Michael's voice, measured** (`redo/proof/spec/tone/README.md` and its three JSON files). The gate row
   "Picture and sound" went from "PART OPEN ... sound not settled" to "PART FAIL until fixed: sharpness a close pass; music
   under beat 5, a hum under beat 4". Not-done item 2, point 7 and call 5 were reworded to match.
2. **Emma's line:** two web searches found no article quoting her, and the episode's own comments were read through the
   YouTube API (3 one-unit calls, one of which failed with HTTP 400; no search): 8 comments name Michael Jackson; the top one has 280 likes and 41 replies
   that argue both ways (`redo/WEB-EMMA.md`). A bullet was added to "Found tonight, parked: Emma's line".

## D. Not changed, and why
- The top line stays "MAX EFFORT DONE". The checker wrote that it reads stronger than the four not-done items allow. Items
  A to K of `MAX-EFFORT-GATE.md` are each done; the four items are listed right under the line with the reason for each
  (one is a build step, one is a fix that needs Affan's OK, two need the YouTube download block cleared). The hub's gate
  decides whether that line may stand.
- Jargon in the gate table (Shape, Judgment, G1 to G5): each row already leads with a plain name.
- `redo/WORDS-mall.md` and `redo/COLD-READS-final.md` keep their own small slips (the "7.7 s" and the "six versions"
  heading); the pitch no longer leans on either.

## E. Changes after the third, focused read and the fifth advisor call (5 Dec 2026, 20:20 to 20:30 PKT)
The file as the third checker read it is saved as `PITCH-REDO-2026-12-05.before-fact-check-3.md`. Its findings are in
`COLD-READ-redo-facts-3.md` (4 wrong, 1 unsupported, all small).
| # | Was | Now | Source |
|---|---|---|---|
| 1 | Instagram "1 with results, 4 with none (counted in PROOF-mall B.0 row T3)" | row T3 counts 1 and 3; the fourth is tonight's, in the 19:45 block | `redo/PROOF-mall.md` B.0 row T3; `redo/IG-SPEED-MJ.md` |
| 2 | Beat 5 picture: "rides the cart" from 1398.5 | he pushes the cart, jumps on at about 1400.0 and rides from about 1400.5 | `redo/proof/minors_PHM_1396_1406_2fps.jpg` |
| 3 | Tone README: "each 1 to 14 hundredths sharp" | "from 1 hundredth of a semitone flat to 14 sharp" | `redo/proof/spec/tone/tone_check.json` |
| 4 | "2 one-unit calls" for the comments | 3 calls, 1 failed with HTTP 400 | `research/deep-research-2026-11-14/yt_api_log.jsonl` |
| 5 | The seat interview "(beats 2 and 3)" has "no hum line" (beat 3 was not run through the average-spectrum check) | Beat 3 was run in two halves at both bars and through the average spectrum. Beat 2: clean. Beat 3: no music at the 15 dB bar, one faint 987 Hz tone in its first half at the 10 dB bar, and a narrow 48.8 Hz line in both halves | `redo/proof/spec/tone/tone_check_beat3_15db.json`, `tone_check_beat3_10db.json`, `ltas_check_beat3.json` |

From the fifth advisor call (`redo/ADVISOR-LOG.md`):
- The gate row now says "held tones" and names the two pitches (F sharp and A) with their overtones, not "20 notes".
- The hum is said to run through the store sound, not only beat 4.
- The counts line now shows how the Instagram numbers meet the gate (21 searches; 32 + 35 = 67 posts and reels read with
  numbers) and says the searches are not in the shared `IG-SEARCH-LOG.md`.
- Point 2 now gives the result of the 28 Nov two-person Short: "Michael Jackson Broke His Father's Cycle 🥹", posted
  29 Nov, 31,373 (`tables/aw.tsv`; `projects/mj-did-the-opposite/TITLE-TAGS.md:7`; `HUB.md:826`).
- Counts: 5 advisor calls, 3 files-only fact checks.

**The lines in section E were not read by a fourth checker.** They are text fixes and one more run of the same tone check.

## F. Changes after the hub's gate (5 Dec 2026, about 20:25 to 20:35 PKT)
The file as it went to the gate is saved as `PITCH-REDO-2026-12-05.before-hub-gate.md`.
- Line 1: "MAX EFFORT DONE ..." is now "NOT max effort yet: Emma Grede's line (found, unseen) and Chris Tucker's telling
  (found, not on disk), both behind the YouTube block; your own probe unblocks both." The title says NOT FINAL. The
  not-done list is split into open research (Emma's line, `_mn0FGQHv-Q`, 43 s; Tucker's telling, `Wkm_VABjNi0`, 33 s,
  5,670,014; ids and lengths from `redo/api/refresh_1939_searches.json`) and build items (by ear; the sound).
- Beat 4 cover: PHM 1369.4 to 1372.1 is now 1369.6 to 1372.3 (`redo/proof/beat4_cover_1369.2_1372.8_5fps.jpg`,
  `redo/proof/check_PHM_1369.60.jpg`, `redo/proof/check_PHM_1372.28.jpg`).
- Beat 3: picture from 1333.5; the burned-in "2003" is cropped out with a fixed 1.2x punch-in (top 896 of 1080 lines);
  the minors entry for PHM 1333 to 1352 now describes the people in the background
  (`redo/proof/beat3_start_1333.0_1334.2_10fps.jpg`, `redo/proof/beat3_2003_1333.5_1343_2fps.jpg`,
  `redo/proof/check_PHM_1335.5_2003.jpg`, `redo/proof/beat3_cut_1333.36_25fps.jpg`).
- This session's Instagram searches were appended to the shared `research/deep-research-2026-11-14/IG-SEARCH-LOG.md`
  (the block is also saved as `redo/IG-SEARCH-LOG-append.md`). Checked after: 1,511 lines became 1,612; 36 search, tag
  and reels-tab rows and 59 post rows; the first 1,511 lines hash the same before and after; no line of the committed
  file was removed (`git diff` shows additions only).

## G. Found while checking the append (5 Dec 2026, about 20:35 to 20:45 PKT)
The file before this step is saved as `PITCH-REDO-2026-12-05.before-ig-count-fix.md`.
- The Instagram counts line was wrong and is replaced. Old: "29 search, tag and reels-tab loads and 35 reels" for the
  idea, and "67 posts and reels" with the first pass. The 29 and 35 come from `redo/PROOF-mall.md` B.0, which also counts
  earlier sessions' saved reads (17 Nov to 4 Dec), and 32 + 35 counted the Michael shopping posts twice. New: what this
  session loaded and itemised today, from the shared log: 38 loads and 59 posts and reels (21 and 32 first pass; 3 and
  11 Diana; 14 and 16 Speed, Aspire and the mall). The second fact check had passed the old line as "holds" because it
  checked the sum against B.0, not what B.0 was counting.
- The line now also says what item B's numbers are missing: views read on 7 of the 59 posts, followers on 3 accounts.
- Two reels-tab loads at about 20:38 and 20:40 PKT (`redo/IG-SPEED-MJ.md`, the 20:39 block), both in the shared log:
  the Speed mall reel `DggoVCkNdjG` is at 2.3m views on an account with 385k followers; @insidehistory has 8m followers
  and its 2023 reel's views were not reached. Both are now in the proof table's first and third rows.
- The locked prediction is unchanged: the Instagram number for Speed's line was already known to be big (754k in 9 h),
  and the YouTube side is what holds the number down.
- The status block's Instagram bullet said the same wrong thing in other words (27 loads and 30 reels "for this idea",
  and that the searches were not in the shared log). It now gives today's 38 and 59 and says what B.0 is.
- Proof table, "Other tellings of Michael at the mall": "not searched on Instagram" was not quite right; the first pass
  ran one search, "chris tucker michael jackson", with no results (`notes/IG-LOG.md:18`).
- These lines were not read by a fourth checker.

## H. After the fourth files-only check (5 Dec 2026, about 21:30 PKT)
`COLD-READ-redo-facts-4.md` read only the lines changed in sections F and G: 1 wrong, 0 unsupported, 4 unclear, 7 hold.
The file before this step is saved as `PITCH-REDO-2026-12-05.before-fact-check-4.md`.
- Wrong, in the proposals file only: "52 accounts" and "the other 49" are 51 and 48. Fixed.
- Unclear 1, and the one that matters: the beat 3 row said the crop "keeps the people at the far end of the aisle out of
  the 9:16 frame". I cut a new silent sheet (`redo/proof/beat3_walker_1339.4_1341.0_5fps.jpg`): from about 1339.4 to 1341.0
  a man in a white top and dark trousers walks at the far end just left of Michael and is inside a window centred on him.
  The row, the minors entry and the proposals now say so, and flag him for the build.
- Unclear 2: "part of another person at the right edge at 1369.4" was the hub's reading; on my own frame
  (`redo/proof/check_PHM_1369.40.jpg`) it is a yellow blur I cannot name. The line now says whose reading it is. Nothing
  before 1369.6 is used either way.
- Unclear 3: "young fans' faces" is now "fans' faces; they look young, ages not known".
- Unclear 4: "no other telling searched" is now "no other voice telling it was searched", with the three searches on the
  story itself named.
- Everything else in the changed lines held, the counts line included (38 loads, 59 posts, the splits, 42 / 16 / 1, views
  on 7, followers on 3 accounts, B.0 at 27 and 30).
- After the hub read this (about 21:34 PKT): the man in beat 3 is a build point in the picture column, the same as the
  "2003" text: cover PHM 1339.4 to 1341.0 or use a tighter fixed crop. "Keep him" is no longer offered.

## I. After the two pulls (5 Dec 2026, 23:14 to 23:27 PKT)
The file before this step is saved as `PITCH-REDO-2026-12-05.before-two-pulls.md`. New source file:
`redo/WORDS-emma-tucker.md` (both clips' words in two machine readings, and what each sheet shows).
- Line 1: "NOT max effort yet: Emma Grede's line ... and Chris Tucker's telling ..." is now "NOT max effort yet: two
  points wait on the hub's ruling (Instagram views and followers were read on only a few of the posts; the Chris Tucker
  option has no clean source on disk)", followed by what closed. The guarantee line was not typed.
- The "Open research" list is now "The two gaps the hub named, now closed" (Emma's words; Tucker's words) plus "Waiting
  on the hub" (two points).
- Tucker's telling was described as "another voice on the same story". It is a different trip (an open mall, a Spider-Man
  mask, date not known). Fixed in the list, in the proof table's row (now "Other mall stories about Michael") and in
  `redo/CANDIDATES.md` row 37.
- The Emma section is rewritten with her words and is now "Emma's line, seen: stays out". "It could help" is gone.
- Freshness row: Emma's clip is marked as seen; the other two are still judged from titles.
- "What speaks against it" has a new point 11: Film Cafe's 5,670,014 Short already lays the same store footage over "you
  can't go to the mall".
- "Your calls" has a new call 6: Tucker's line as an option, with its costs; my pick is to leave it out today.
- Counts line: 6 advisor calls.
- The six beats, the bar line and the locked prediction are unchanged.
- These lines were not read by a files-only checker.

## J. After the hub's rulings on sections 13 and 14 (5 Dec 2026, about 23:28 PKT)
The hub ruled both points NOT blocking and asked for one short files-only check of the lines changed after the pulls.
- Call 6: "Leave it out (my pick for today), or add it." is now "It needs a first-party source before use; leave it out
  today (the hub's ruling). If you want it, finding that source is a new research task."
- The list "Waiting on the hub (the reason for the first line)" is now "Ruled by the hub on 5 Dec (neither blocks)":
  Instagram views and followers (42 of the 59 carry all four numbers; every reel the proof table leans on has its views
  or a stated reason) and the Tucker option (not in the sequence; needs a first-party source before use).
- Line 1 was NOT changed at this step. It changes only if the fifth files-only check
  (`redo/COLD-READ-redo-facts-5.md`) finds 0 wrong and 0 unsupported; that is the hub's condition.
- No pulls and no searches were run after 23:21 PKT.

## K. After the fifth files-only check (5 Dec 2026, 23:34 to 23:41 PKT)
The check (`redo/COLD-READ-redo-facts-5.md`, a Sonnet reader, files only) read only the lines changed after the pulls:
0 wrong, 1 unsupported, 4 unclear, 24 hold. By the hub's ruling, anything unsupported means: fix it and send it back to
the hub first. So line 1 was NOT changed to the guarantee line, and no sequence went to Affan. The file before these
fixes is saved as `PITCH-REDO-2026-12-05.before-fact-check-5-fixes.md`.
- UNSUPPORTED, "a different trip, to an open mall": "open" was my word. Tucker never says it. Now "a mall with other
  people in it", with his words "people figured it out" and the mall "went crazy". Fixed in the top list, the proof row,
  `redo/CANDIDATES.md` row 37, `redo/WORDS-emma-tucker.md` and `redo/PROPOSALS-FOR-HUB-redo.md` section 14. (Section I
  above still shows the old word, as a record of what was written then.)
- UNCLEAR, point 11 and the proof row said Film Cafe lays "the same" store footage "over the line 'Michael, you can't go
  to the mall, man'". I looked at the Tucker sheet beside the two Private Home Movies sheets again. What the sheets show:
  the store pictures LOOK LIKE the same footage; the checkout shots sit at about 4 to 5 s (under "go to the mall" and
  "Michael"), the word "man" has a music video over it, and the cart ride down the aisle sits at about 20 to 21 s (under
  "We go in the mall, and he was getting away with it"). Two of those look like the very shots this sequence uses (beat
  4's cover and beat 5's picture). Point 11 now says exactly that, and says it is judged by eye from one frame a second,
  not matched frame by frame. This makes the point against the idea more exact, not weaker.
- UNCLEAR, 5,670,014 was cited to `redo/BANK-mj.md:97`, which holds an older reading (5,667,511). The cite is now
  `redo/api/refresh_1939_searches.json` in point 11 and call 6; BANK stays the cite for the posting date and 11,603,913.
- UNCLEAR, line 1 still said "two points wait on the hub's ruling" after the hub had ruled. Line 1 now says what is
  true at this step: the fifth check found one unsupported word and four unclear points, they are fixed, and the file
  is back with the hub. The hub's two rulings stay in the list below it.
- UNCLEAR, `redo/WORDS-emma-tucker.md`, Emma table: two times in the last rows were the second reading's. The last
  three rows now give the first reading's times, with the second reading in brackets.
- Also: the ruling's time is now "about 23:28 PKT" (it read "about 23:30"); "She says to Speed, on camera" is now "She
  says on camera, in the clip where Speed answers her"; the counts line says 5 files-only fact checks.
- The six beats, the bar line (NO PICK at 500K) and the locked number (about 100K) are unchanged.
- RE-READ of the fixes by the same reader (about 23:40 PKT, appended to `redo/COLD-READ-redo-facts-5.md`): 0 wrong,
  0 unsupported, 1 unclear, 12 hold. The one unclear was a placeholder line in `redo/PROPOSALS-FOR-HUB-redo.md` section
  15, now filled in.
- Advisor call 7 (about 23:39 PKT): nothing blocks the hand-back; line 1 stays "NOT max effort yet" until the hub
  passes it; point 11 is a sharper "against" point, not a new one, so about 100K and NO PICK stay.
- Changed AFTER the re-read, so not re-read: the counts line now says 7 advisor calls (`redo/ADVISOR-LOG.md` has calls 1
  and 2, 3, 4, 5, 6, 7); the two bullets under "What was done this time" that still gave old counts now name all seven
  advisor calls and all five files-only checks; line 1 carries the re-read's result; in the proposals file the headings
  of sections 13 and 14 say RULED and the Film Cafe bullet in section 14 is reworded like point 11.
- No pulls and no searches were run. Nothing was played. Nothing was committed.
