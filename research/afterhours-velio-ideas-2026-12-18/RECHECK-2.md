Sonnet re-check of IDEAS.md draft 4 (18 Dec 2026)

Read-only. Checked the IDEAS.md saved 05:34:48 PKT (the hub was still editing while I read: tags, flag times and the codevice/howleonidovich rows changed mid-check, and `velio-videos.csv` was rebuilt at 05:34:14; all figures below were re-run against that rebuilt CSV).
Sources: velio-videos.csv, raw/velio/001-053 (+051 full.txt), raw/youtube/*, raw/web/cnn-urban, CLAIMS/CANDIDATES/RECHECK/COLD-READ, ERAS.md, JOBS.md, GTA 6/research greps.

## What checks out (no defect)
- Every cited video id in IDEAS.md tables (41 ids in the CSV) matches views, subs, median, multiplier and date; checked by script against the rebuilt CSV.
- 052 titles (5 adopted, 1 rejected) and the 053 hook (direction 1) are word for word; the 051 quotes and "investigation-led, not mainly a recap format" are exact; "Radio Riddle missing" is exact.
- WantedGator mapping is right: Radio Riddle 82,944 (30.9x, 16 Dec); Gliding Man 60,481 / 56,896 / 17,800 (title "Secret Cult", later changed) / 11,785; implied medians 2,612-2,923; ~2,740 subs; Jetroy 357,455.
- Velio call counts (29 + 3 + 18 + 3), windows (7/14/30 x multiplier/views = 033-037 + 050), floors, 20-row cap and the rowCounts 9/13/6/1/1/0 all match raw/velio.
- C41-C50 rows (every figure), kill log covers C1-C50, "five takes on five channels" counts 5, "three channels answered Niko" counts 3, Gate C counts follow from the call lists.
- RECHECK a-j and the small fixes are applied (see item 9 for k). Flag times 05:12:42 PKT = 00:12:42 UTC match the flag file.

## MUST-FIX defects
| # | IDEAS.md text | What the source says | Where |
|---|---|---|---|
| 1 | Card 2: "V (narrowly)... Nothing in our files had the topic before." Also line 11-14 and "What Velio added" | `GTA 6/research/topic-check-2026-12-09/answer-patch.md:24` already logs the r/GTA6 "Tetris Effect" thread (what GTA 6 does to players), and CANDIDATES.md C3 (line 23) cites that very file. The pitched idea (blame, CNN, Dhruv) came from YouTube/web, not Velio. The 4-term grep misses the file. Tag is V+ (or "V lead only"), and the card's own "weakest English proof" line fits V+ | IDEAS card 2 header; CANDIDATES.md:23 |
| 2 | Slot 5: "Why it fails his format... The winners sell first-hand in-game evidence"; "What Velio added: 051 settled the Gliding Man question" | 051 also says: "A sit-down Gliding Man recap is a viable adaptation, but these examples do not prove that recap-only production performs equally well... Replace that honestly with credited community evidence". IDEAS keeps only the half that supports the kill. "Settled" overstates | 051 full.txt ("For your channel" paragraph) |
| 3 | Slot 5: "It is the biggest cluster in his database this month" | Title-filter rowCounts: Gliding 9 (039), Radio 21 (040), Niko 24 (042), Mystery 30 (038), Lucia 30 (041). Gliding is the smallest of these. No source for "biggest" | raw/velio/038-042 rowCount |
| 4 | New minute-level times: Q18 00:12:53, Q-Online 00:19:48 (+5 fetches 00:19:58), call 031 23:46, psychosis 23:47, violence 23:52, blamed 23:58, "Q12 ~23:30 UTC" | Not in any F file ("this session's log" is not in F). The searches file says Q-Online was "read 18 Dec (~00:05 UTC)", which is BEFORE the 00:12:42 flag, so the file contradicts the disclosure. Order conflict: "violence 23:52" (Q14, second batch, searches:130) precedes "blamed 23:58" (Q10, first batch, searches:75). "~23:30 UTC" for Q12 (second batch) is earlier than first-batch Q3 at 23:47. Fix the searches file or drop the times | searches-2026-12-18.md:203, :75, :112-130; IDEAS lines 11, 35-37, card 2 tag, card 4 row, small-fix table |
| 5 | "Research time: about 1 hour 15 minutes... this draft at about 05:40 PKT" | IDEAS.md was last saved 05:34:48 PKT (clock now ~05:37). 04:28 to 05:34 is 1 h 06 min. A future save time is stated as fact. Write the real save time and re-compute | file mtime; IDEAS line 62 |
| 6 | Card 1 tag and "What Velio added": "three small-channel Lucia winners (codevice, constantgta)" | Names two. The third is not identified (howleonidovich is listed separately as the look-alike). Call 041 also returns non-argument small rows (gemzygta 886,923 fight moves, renzigta6, gtavicesnapped), so "three" cannot be matched | IDEAS card 1 source tag; "Added" bullet 2 |
| 7 | Header: "Every card's footage below is Rockstar's material, credited clips and cards. None of it is his own play." | Card 3 footage "a clip of his September video" and card 4 "a clip of his first Niko video" are his own uploads. The Niko video is 21 Nov, post-launch, when he plays on PS5 (JOBS rows 40, 46); its picture source was never checked (transcript unreadable). So the absolute claim is unproven for card 4 | IDEAS line 60; card 3 and 4 Footage; channel-videos:37 |
| 8 | Gate C counts "Card 1: 7 run, 5 productive. Card 2: 10 run, 4-5. Card 3: 7 run, 4. Card 4: 5 run, 4" | CLAIMS.md cites the searches file "Phrasing tally" for these, but that block (lines 177-181) still reads 6/4, 6/4-5, 6/3, 4/3 and omits calls 041, 042, 043, 044, 047-049. My recount reaches IDEAS' numbers, but the cited source does not show them | searches-2026-12-18.md:177-181 |
| 9 | Card 2 angle: "what the game itself rewards and punishes (the criminal profile)" | RECHECK k said the "criminal profile, the police response" overlaps card 3 and C30: "Drop or mark it". Only the police response was dropped; the criminal profile (card 3's whole topic) is still in card 2's angle, unmarked | IDEAS card 2 His angle; RECHECK.md k |
| 10 | Card 1 footage "Rockstar's trailers (trailer 1 opens on her prison interview)"; card 2 table "weak so far for a 3.47M channel" (Colion Noir) | No file in F, and no grep hit in GTA 6/research, supports the trailer-1 claim. Colion's median is "n/a", and the same draft says "what is ordinary... is unknown" for HealthyGamerGG, so "weak" has no baseline | IDEAS card 1 Footage; card 2 table |

## Item 3 result (footage needs no gameplay he records)
Cards 1-4: no footage line needs his own capture or play. Card 3 weak point 2 and the footage list rely on others' guide footage, cards and his own old upload. Only item 7 above (own-upload picture source) is open.

## Item 4 result (source tags)
- Card 1 V+: defensible (T2 row names Lucia 15 Dec; 015/029/041 add the villain angle and proof).
- Card 2 V: not defensible as written (item 1); V+ fits the files.
- Card 3 V+: defensible (launch slate #15/N7 and 53's claim sheet are cited).
- Card 4 V+: defensible (his own video; THEORY-IDEAS.md:63 idea #12 "What Niko Became").
- Slot 5 Gliding V+: defensible (eggs-lore CARDS.md row 13, pitched 19 Nov).

## NITS
- Card 4 header "(T2 lore)": JOBS T2 row lists Raul, Valentina, Jason, Lucia, not Niko (it cites his Niko video only as evidence).
- Card 2 title "GTA 6 Is Getting Blamed" is one word from elninoen's "GTA 6 Is Getting BANNED" (22 Nov, 43,559), which his own Banned filter returned (047).
- "AFGuidesHD 34K-136K": the same search also lists 33K (Z50HIYJUB7E, 3d) and 65K; range should start at 33K.
- Floors bullet omits call 050 (also no floor). "Flattened... first-seen values" is no longer exact: 6 saved-database rows now carry "given" medians (e.g. codevice 1,200 / 464) because the CSV merges global rows.
- C40 "TGG 618K" (search Q13) and C44 "616,676" (database) are the same video from two sources; label the source.
- Searches file line 156 "19 searches in all" is ambiguous against IDEAS "19 (Q0-Q18) plus one Online".
- Card 1 counts itstedbrooks among "five takes" while its own note says it is about the relationship as a whole.

## Verdict
Numbers, quotes and RECHECK items are clean; 10 must-fix defects remain, all in claims, tags, timestamps and counts, not in table figures.
