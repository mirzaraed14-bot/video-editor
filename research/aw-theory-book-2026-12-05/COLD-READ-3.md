# COLD-READ-3 of PITCH-2026-12-05.md (version 2) and THEORY-BOOK.md (version 3), 5 Dec 2026

Read-only. I opened the file named next to each number. Counts over .tsv files, word times, medians and odds were recomputed in Python. No web, no media played.
Patch checked: `scratchpad/patch_book_4.py` (every old/new pair found in the book).

## 1. Counts

| | Pitch | Book (patched lines only) |
|---|---|---|
| Checked (numbers, quotes, times, file refs) | about 190 | about 80 |
| Confirmed | about 172 | about 71 |
| Wrong | 3 | 2 |
| Unsupported or only partly supported | 9 | 4 |

Recomputed and confirmed: all 8 word-time rows (no cut inside a word; sums 30.28 / 30.58 / 34.64 / 28.72 s; single-word stretches 2.74 / 2.2 / 1.24 / 1.64 s); AW MJ Oct-28 Nov = 20 Shorts, 5 at 500K, 2 at 1M, median 126,791, 31-59 s, median 37.5 s, none under 30 s; block1 pool 62 rows, 48 at 1M+ (35 + 13); Chris Story 49 / Wendy 13; 21 IG searches, 32 post pages; Shark Tank four (86,538 / 46,136 / 39,274 / 20,016, 10 Aug - 23 Oct 2025); predictions 12 inside / 16 under; sad 10 of 55 against 4 of 57; MJ 3 of 31 against 2 of 39; 30-39 s median 126,791 and 3 of 32; 40-49 s 2 of 20; odds 1 in 12.8, 1 in 14.2, both 1 in 35.7, 2-or-fewer 52.6% at 25% and 1 in 18 at 50%; $15,000 / $0.30-0.40 = 37.5-50 M; no leftover placeholders in the book; the only one in the pitch is `RESULT_OF_SECOND_READ` (as you said).

## 2. WRONG or UNSUPPORTED (numbered)

| # | File : line | Text says | Source says | Correction |
|---|---|---|---|---|
| 1 | Pitch L156 (mall row 1) | hook picture "him riding the cart (about 1400-1406)" | `notes/SOURCE-QUALITY.md` row 1398-1406: "person far away with cart; cart rolling alone at 1400-1404", subject tiny | WRONG. Say "the cart rolling in the wide aisle, Michael small" or pick another shot. Nothing in the file says he rides it. |
| 2 | Pitch L146 vs L169 | 15,688,368 in the mall header; 15,688,369 in the Liveness row | `pitch_mj_store.tsv` 15,688,368; `chrisstory.tsv` / `mj_three_ways.md` 15,688,369 (two pulls) | WRONG (inconsistent). Use one number. Same Short. |
| 3 | Pitch L87-88, L90-91 (rows 6-7 pictures; "His face is on screen only in rows 6-7") | "Michael in the red seat" under PHM 3097-3101 | SOURCE-QUALITY shot log: PHM 3084-3100 is the archive two-shot; the interview shot shows only at 3102 and 3110-3112 | UNSUPPORTED for row 6. At those times the source picture is the 1988 two-shot. A red-seat picture would have to come from another time and would not match his lips. Say so, or keep the two-shot for row 6. |
| 4 | Pitch L97 "Left out ... PHM 3102.76 -> 3119.64 ('I couldn't put it back in the show because it was too close to showtime')" | the span is that one line | ASR: the span is 16.9 s. It holds "I said, are you serious? I said, I took it out of respect because Dirty Diana, you're in the audience" (3107.7-3113.7) before "So, at that point, I couldn't put it back" (3114.66-3119.64) | UNSUPPORTED as a description. Quote the whole span or say "the last 5 s of it". The G5 (c) note should also name the "are you serious" line. |
| 5 | Pitch L171 (mall, Our history) | "'Tragic Prison of Michael Jackson' did 75,190 (16 Jul)" listed as our telling of this story | `aw.tsv` 75,190 is right. `research/aw-mj-2026-11-17/disk-pass.md` D3: "no cut sheet, brief, transcript or words.json mentions" it; what it says is unknown | UNSUPPORTED. Delete, or say "content unknown". |
| 6 | Pitch L171 "The dream line is in our 566,356 Short" | dream line | `pass2/BEATS.md` C24 / `IG mining 11-17`: "Michael's supermarket line" | Partly supported. Say "his supermarket line". |
| 7 | Pitch L147 "17 Nov: 'KILLED, OUR-REPEAT' (COLDREAD-ARCS.md:36)" for the mall | the mall was killed | Row 17 is "'I can't go to the store' -> Bashir shopping spree". It names the 6.19M shopping footage but is a different arc | UNSUPPORTED as "the mall". Say "a neighbouring shopping arc". |
| 8 | Pitch L28-30 | "it is our first one-act Short" | no file says this | UNSUPPORTED. Cut or source it. |
| 9 | Pitch L169 (Liveness) | "best English telling is 194,693; the others 146,938, 26,187, 25,830 and 19,899" | `pitch_mj_store_recent.tsv` also holds 37,262 (MJJ_EDITS), 24,002, 17,644 in English; and "Joe Rogan On MJ's Craziest Moment" 4,994,286 (7 Oct), whose story the title does not name | PARTLY UNSUPPORTED. "The others" is a pick. Say "four more", and say the Rogan Short was not checked. |
| 10 | Pitch L169 | Chris Story run "only the last is low" (1,503,213) | book ch. 6 says "Six in a row past 1M" | Wording clash. Say "the last is the lowest". |
| 11 | Pitch L117 (Source quality) | WAL "is SD" | `pass2/coldread-diana.md` finding 8: a broadcaster bug top-left on every frame and an "EXPLOSIV WEEKEND / MICHAEL JACKSON" lower third at about 0:57 (row 3 starts at WAL 61.18) | OMISSION. Add: bug on WAL; check the lower third is gone by 61 s. |
| 12 | Book L807 (Part 6, "What the test is") | "Wendy is about four times bigger" | 2,120,000 / 624,000 = 3.4 | WRONG. "about three and a half times". |
| 13 | Book Page One 8 and Part 4 vs Freshness row and Part 6 | 41,713,033 in two places; 41,710,437 in two others | two pulls (`pitch_mj_diana.tsv` vs `block1_pool.md`) | WRONG (inconsistent). Use one. |
| 14 | Book ch. 8 "9 transcripts, 6 big Shorts and 3 weak ones" | 6 / 3 split | `STORY-FRAMEWORK.md` says 9 downloaded (5 biggest + 4 star Shorts: 2M, 471K, 308K, 192K) and calls only two "the weakest". No 6 / 3 count | UNSUPPORTED split. Say "9 transcripts: the 5 biggest plus 4 star Shorts". |
| 15 | Book Page One 3 "8,986 as a re-upload (2 Nov 2026)" | re-upload of the same clip | `mj_three_ways.md` lists the two SLY Shorts as "the same event"; it never says re-upload | UNSUPPORTED word. Say "a second SLY Short on the same event". |
| 16 | Book Part 4 worked example "English tellings of the mall posted since 1 September have all stayed under 200,000" | all under 200K | same store_recent file: Mindlab 4,994,286 (7 Oct) title does not say which story | Could not settle. Add "of those whose title names the mall". |
| 17 | Book Part 3 ch. 10 `OWNER-INTERVIEWS.md:22` | Bolt "does not watch competitors for ideas" | the line continues: "Finds an existing clip and asks 'How can I make this 10x better?'" | Overstated as a warning against copying. Add the rest of the line. |

## 3. Contradictions

1. Pitch L29 and L45: "first one cut in the order of a Short that already won" and "a copy of a proven Short with three things taken out. It is not new." Both are said, one as "better", one as "not new". Say once which it is.
2. Pitch gate tables say "failed gates first". FAILs and OPENs are first in both, but PARTIAL / FLAGS rows come after PASS rows: Diana "Audience fit" and "His rules" sit after G1 and G2 PASS; mall "Shape PARTIAL", "Proof" and "His rules FLAGS" sit after G1 and G2 PASS. Move them up.
3. Pitch L44 "this is a copy ... not new" against L135 prediction "5M: the order does the work". Not a clash of numbers, but the 5M line has no evidence in a file.
4. Book chapter heading grades all agree with the Page One table (ch. 1 B / C, ch. 4 B, ch. 5 B, ch. 6 B-, ch. 10 B). No clash.
5. Header vs recommendation vs prediction in the pitch: "NO PICK" / "build Diana V1 if you say yes to the test" / "base rate" agree.

## 4. PITCH-CHECKLIST items still missing from the pitch

- §2 "Audio measured for every beat: speech level (LUFS) AND noise floor": only LUFS is given; no noise floor, no WAL level.
- §2 "Frames looked at ... nothing burned in": WAL was not frame-checked in the pitch (bug / lower third, item 11).
- §2 "Not a re-cut of a competitor's Short ... 1 Oct 2026 re-upload rule": the pitch says it copies the 30.7M order but never names the rule. It uses PHM and WAL (originals), but ITN is a YouTube upload of ITN footage, and the "find the original broadcast" step is not stated.
- §4 "Shape named (F1-F7)": says "no shape named; I did not open FRAMEWORKS.md". Still open.
- §1 G5 "primary source and counter-evidence": the DVD counter-claim is named, but the primary source for "Diana asked" is only his own account (said). Open and named; fine.
- §1 "last 12 months news": open and named (item 7). Fine.
- §5 "Two subtle subscribe prompts" and "title in AW style": named as a conflict. Fine.
- §6: prediction, 5K / 5M, cost, recommendation are present.

## 5. Sentences a tired reader reads twice, and coined terms

- L20 "no single Short here has a centre above 500K": "centre" is a coined word. Say "no Short here is expected to pass 500K".
- L28 "Better than the last one of its kind": unclear. Say "What is better than our last one".
- L45 "three things taken out (below)": the list is two bullets in the "leave out" block plus the narrator. Count them.
- L90-92 "the machine timing stretches single words to 2.74 s": say "the machine marks one word as lasting 2.74 s, which is really a pause".
- L93 "Rows 4-7 are one unbroken run in the source": say "rows 4-7 are in the same order in the source, with small gaps removed".
- L115 Judgment row, L116 G5 row: seven letters (a)-(g) in one cell. Split.
- L131 "the checklist asks for a number. So this is our base rate, unchanged": "base rate" and "unchanged" need one plain sentence.
- L184 "at or below our base rate (1 in 4 at 500K)".
- Coined or insider terms: "one-act", "seen-it", "entry tax", "anchor test", "Liveness", "cooled", "told", "centre", "base rate", "gate statement", "V1 / V2", "as recorded".
- Book: "block 1", "package", "fading", "lean high" are used without a plain gloss on first use in the patched lines.

## 6. What I could not check

- Whether the pictures named in rows 1-7 are really on screen at the right time (I read the shot log, not the frames).
- The second machine reading's "Wimbledon" at PHM 3065 is in `notes/asr_extract.txt` line 65 (confirmed). The ASR "Wembley" is in `asr_PHM.json` (confirmed).
- "24 s after pauses are tightened": an estimate. My sum of the four stretches cut to about 0.3-0.5 s gives about 24 s, so it is plausible, but no file holds it.
- "Fable advisor called", "four orders and two hooks compared", "12 searches of the day went to the book": nothing in a file to open.
- Whether Mindlab's 4,994,286 Short is the mall story (title only).
- The "(5 Sep)" date on `MJ-IDEAS.md:82-83`: those lines do not carry a date.
- Book lines outside the patch (not re-read).
