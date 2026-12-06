# COLD READ 2 of PITCH-2026-12-05.md (5 Dec 2026)

Fresh-eyes check. Read-only. No web, no playback. Frames were looked at as images. Word times were printed from `projects/katherine-never-got-over-him/win/asr_PHM.json` and compared with the second machine reading in `notes/asr_extract.txt`. Sums and medians were recomputed from `tables/aw.tsv`, `tables/chrisstory.tsv` and `tables/block1_pool.md`. Placeholders (`INSTAGRAM_OPEN`, `COLDREAD_OPEN`, `INSTAGRAM_TODAY_DIANA`) skipped. `notes/IG-LOG.md` was checked only for the rows the pitch cites.

## Counts
- Items checked: about 160 (numbers, dates, quotes, 39 in/out times, file:line references, on-screen statements).
- Confirmed: about 142.
- Wrong (a named file says something else): 9.
- Unsupported (no file shows it, or the evidence is not what the pitch says): 9.
- Recomputed and confirmed: 20 AW MJ Shorts, 31-59 s, median 37.5 s, none under 30 s; 5 of 20 at 500K+ (25%), median 126,791; Chris Story 47 of 49 under 30 s; 48 of 62 at 1M+ (35 + 13); 7 of 12 (58%) in Oct - 28 Nov.
- All in/out times: no row cuts a word. Every row starts on a word start and ends on a word end (no pad, cuts are tight). Differences between quoted words and the file are listed below.

## WRONG or UNSUPPORTED (numbered)

### Wrong
1. **V2 length.** Pitch line 59: "~34 s", "10 s longer". File: V2 adds the 6.50 s hook (3080.92 → 3087.42) to the four rows. Row spans sum to 21.80 s, so V2 spans sum to 28.30 s (+6.5 s, not +10). Even with the 2.2 s the pitch adds to V1, V2 is about 30.5 s. The pitch never says what else V2 contains. Correction: "about 28-31 s, 6.5 s longer", or list the extra beat. As written V2 looks outside the 18-29 s band when it is at the edge.
2. **V1 length.** Pitch lines 40 and 58: "about 24 s". Row spans: 4.36 + 3.78 + 1.58 + 12.08 = 21.80 s. The 2.2 s gap is not explained. Correction: "about 22 s of speech". (Mall: 2.70 + 6.24 + 7.66 + 6.46 + 5.66 = 28.72 s, so "about 29 s" holds, but it sits on the top edge of 18-29 s with no room for joints.)
3. **"Two names and the song title in the first 4 s"** (line 58, V1 For). The pitch's own table puts "PRINCESS DIANA · LONDON 1988" on row 1 (0 - 4.4 s) and "MICHAEL JACKSON · 2003" on row 2, which starts at 4.4 s. Only one name is on screen in the first 4 s. The feed title is not on the video. Correction: one name and the song title.
4. **V3 start time** (line 60: "3014.6 →", "his face in the first second"). First word "Lady" is at 3019.7. The sheet `phm_B_3012_3140_2s_01.jpg` shows the title card "THE PRIVATE PRINCESS" at 3016-3018 and his face from 3020. At 3014.6 the first second is blue panels, not his face. Correction: in-point about 3019.7, or drop the claim.
5. **Venue "Wimbledon Stadium" (PHM 3060-3071)** (line 67 d). The word file the pitch itself names (`asr_PHM.json`) reads "concert at Wembley Stadium in London" (Wembley 3065.8). Only the older segment ASR (`notes/asr_extract.txt:65`) reads "Wimbledon". Two machine readings disagree. The pitch states one as fact. Correction: "the two machine readings disagree (Wembley / Wimbledon); hear it". This matters: the pitch's G5 fix ("label says only LONDON 1988") is right either way.
6. **"Brand names on every shelf"** (mall, His rules). `notes/SOURCE-QUALITY.md` § 3 marks brands "none readable" in most rows. A "V8"-like label and "LARG..." are marked unsure; a "2.18" price tag, a Union Jack and a sign are the rest. Correction: "some brand labels, mostly unreadable".
7. **"Chris Story's 'Closed a ...' run fell from 15,688,369 ... to 1,503,213"** (mall, Liveness). The numbers are right (`tables/chrisstory.tsv`). The run is not a fall: Store 15.69M (28 Jun), Cinema 7.52M (17 Jul), Restaurant 8.98M (7 Aug), Gym 11.30M (31 Aug), McDonald's 5.98M (22 Sep), Toy Store 1.50M (1 Nov). Only the last is low. Correction: "the latest in the run, the toy store, did 1.5M; the four before it did 6-11M".
8. **"At least 15 Shorts over 1M on this story"** (G4). `coldread-diana.md` finding 6 says "on the same beat or its neighbours". Correction: add "or its neighbours".
9. **"The book finds the one-act winners do not use a reversal (THEORY-BOOK.md ch. 1)"** (Judgment row). Chapter 1 says nothing about reversal. Chapter 1 "Against it" says no Chris Story or Wendy Short was watched. The nearest text is Part 4 (the rule table: our score asks for a belief reversed, so plain acts score low). Correction: cite Part 4 and say "the book has not watched them".

### Unsupported
10. **G3 Tone PASS** (Diana). Evidence given: "frames at 52:16-52:18". That is PHM 3136-3138, after "that was that story", outside the cut (the cut ends at 3132.70). Nobody has heard the audio. A frame cannot show how it is said. Should be OPEN until heard.
11. **"Chris Story's 'Michael Jackson Met The Real Queen' 2,791,470" as Diana proof** (Proof). Number and date are right. No file says it is the Diana story. `PULL-QUEUE.md:22` calls it "the nearest live neighbour". "Real Queen" may be Queen Elizabeth. Unwatched. Remove or label "royal-meeting neighbour, unwatched".
12. **"Shorts on this same 1988 meeting did 9,908,478 / 6,935,970 / 6,573,656"** (lines 30-32, 73). Titles: "Broke Royal Protocol by Touching Princess Diana", "La Princesa Diana Conoció A Michael Jackson", "Rare footage of Michael and Diana". No file shows they tell the 1988 meeting. The pitch half-hedges ("not all the song question"). The 17 Nov cold read (finding 14) confirms the 9.13M wave only by title. Label "titles only, unwatched".
13. **"That sweep missed 27,982,368 ... 15,688,368 ... 12,663,225"** (line 94). Book Part 4 says "I do not know their counts on 5 Sep." The sweep may have seen them small. "Missed" is a reading. Say "today they stand at".
14. **Mall row 4 "I had my cousins dressed like they were bag boys".** `asr_PHM.json` reads "I had my cousins dressed"; `asr_extract.txt:16` reads "And my cousins dressed". "I had" says he arranged it. The two readings disagree. Hear it before the row is locked.
15. **Mall arc line (line 98): friend "fills it with people pretending to shop".** The sequence rows do not carry those words (the span 1341.8-1350.8, "he had people in there that I knew pretending as if they were shopping", is cut). A viewer of the five rows never hears it. The "Why interesting" line then says "filled with actors": "actors" is not his word.
16. **Diana row 4 picture "Charles walking over".** Frames at 3126-3134: 3126 Michael with others, 3130-3132 Diana and Charles standing close, 3134 crowd. No walking shot at 2 s steps. Also PHM 3120-3126 (while he says "So, I remember Prince Charles leaving the line") is the audience stand with the child-sized figure the pitch says not to use. The picture for the first half of row 4 is not on that source span.
17. **Diana Instagram proof is for a different beat, not labelled.** `2026-11-17-mj.md:69-71` and `IG-LOG.md` rows 16-18: friendship post (Dacbv, 690.4K), "meeting / protocol" (DNa82, 518.1K, audio Dirty Diana), "handshake" (Cie8u, 231K). None is the "Dirty Diana question" story. `coldread-diana.md` finding 15 said "label it meeting only". The pitch marks Proof PASS and does not say this. (The numbers themselves match.)
18. **Mall row 1 picture "him with the cart in the store"** at PHM 1487-1490. Frames at 00:24:46-24:50 show Michael at the freezers with a bag on his hat and a young man, no cart. The cart is at 1400-1406. Fine as an edit plan, but the sheet does not show the hook picture at those times.

### Checked and held
Every view count and date in the gate tables (41,713,033; 34,914,954; 14,894,227; 30,772,034; 16,740,381; 27,982,368; 12,663,225; 15,688,368/9; 7,229,266; 194,693 and the four others since 1 Sep; 1,503,213; 566,356; 75,190; 30,522; 34,577); both YouTube comments and their likes (95,815; 4,722); `MJ-IDEAS.md:82-83, 86`; `DIANA.md:1`; `CLAIMS.md:81`; `COLDREAD-ARCS.md:36`; `CLUSTERS.md:14`; `IG-VIRAL.md:32` (1.3m / 78.2K / 18.3K, top comment 1,371); IG-LOG 141.2K and 40.6K / 17.1K; SOURCE-QUALITY numbers (1440x1080, 2.67 Mbit/s, 1430 px, 607 px, 1.78x, -13.4 to -13.9 LUFS, "1988" at 3072-3074, "2003" at 1334-1336, subtitle at 1428, minors notes); the frames (red seat, Pepsi wall two-shot 3084-3100, Diana close-up ITN 2:10 with ITN logo, LIFE magazine at 1426, glove 1394-1396, soft waxy faces in `full_phm_1458.jpg`); the five killed rows; the hospitals row (NO PICK, 20% / 7%). Note: the 1.5M Short is a Nov 2021 upload (1,497,583 views), not a 2026 one.

## Part B: COLD READ

### 1. Are failed and open gates named before the passes?
Mostly yes. The header opens with "NOT max effort yet" and six items. The Diana table lists FAIL, FAIL, OPEN, OPEN, then PASS. Problems:
- **Mall: G4 Freshness FAIL is row 7**, after a PASS row ("G1, G2, G3, Shape"). It is named, but it is buried below a pass. It should be first with Liveness.
- **Mall: "G1, G2, G3, Shape" are one PASS row with evidence only for G2.** The checklist says no row without evidence. G1 (a quoted noun-and-picture line) and G3 (tone) have none.
- **Diana G3 Tone PASS should be OPEN** (item 10): nothing was heard.
- **Diana Proof PASS is half open:** the YouTube side is strong; the Instagram side is a placeholder and the posts are the meeting, not this beat (item 17). Needs "PASS (YouTube) / OPEN (Instagram)".
- **Diana Shape PASS:** the checklist wants a named shape (F1-F7) and a judgment a stranger would type. The pitch names no shape, and the Judgment row says no belief is reversed. At best Shape is PARTIAL.
- **Mall "Our history" RISK:** the Book's five-line gate (chapter 10, line 5) says "we have not told it before". Our 566,356 Short contains the dream line. The pitch calls it RISK and cites the 27 Nov proof rule. The five-line gate's own wording would call it a fail. Not named as such.
- **Mall gate (4) "usable footage":** Source quality is FAIL as it stands, so gate (4) of the five-line test is not met. Not said.
- Max-effort list (header) is missing items the gate requires: the Fable advisor (called twice), other tellings of each line, other voices, and counts per platform per beat. These are not named as not done (two other items are placeholders).
- Nothing marked FAIL is hidden. Nothing in the doc claims completeness.

### 2. Does it claim more than the evidence shows? Is "about 1 in 3 / 35%" an estimate?
- Both numbers are labelled "my estimate" (lines 10, 80, 129). They are not presented as measurements. Good.
- But there is no derivation. 35% sits above our own 25% base rate and below Chris Story's 58%. The "Why not higher" list explains why not 58%; nothing explains why above 25%, while the pitch's own gate table has two FAILs for this story (Freshness, Judgment), an OPEN source and a Diana history of 30K. The mall is priced at exactly our base rate (25%) with more fails than Diana.
- Book Part 6 and chapter 10 say "No view prediction, no range" for this test. The pitch prints predictions and ranges. The checklist (§ 6) asks for one. The pitch does not say it is overriding the Book on purpose.
- The header says NO PICK; section 5 says "Build Diana V1 today". The reader gets both. The Book's Part 6 step 0 says "before anything is built: watch six ... without it block 1 is a guess". The pitch names the missing watch in the header (item 1) but still recommends building today and its § 5 lists only "hear the lines, listen for music".
- Overclaims: items 3, 9, 11, 12, 13.

### 3. Contradictions
- **Pitch vs Book Part 6:** (a) no view prediction vs predictions; (b) five-line gate vs the eleven-row gate (fine to use the checklist, but unsaid); (c) step 0 before build vs "build today"; (d) title "who + what he did, 4-6 plain words": "What Princess Diana Asked Michael Jackson" is what she did and a question; mall title 1 "They Closed A Mall For Michael Jackson" is 7 words; (e) "one thing he did": the Diana story is an exchange where she asks and the end is her husband's joke; the pitch's header still calls it "one thing he did"; (f) 18-29 s: Diana ~22 s fits, mall 28.7 s of speech leaves no joint room; V2 is not clearly outside it (item 1).
- **Inside the pitch:** header "NO PICK" vs "build"; "Shape PASS" vs "Judgment FAIL: no held belief" (the checklist puts the judgment inside Shape); arc line (mall) says people pretending, words do not (item 15); "first second picture" claim vs row 1 label timing (item 3).
- No number in the header contradicts Part 6 (25% / 10%, 126,791, 7 of 12 all match).

### 4. As a viewer who knows nothing
**Diana V1.** With only the quoted words: "She said, are you going to do Dirty Diana tonight?" A stranger does not know who "she" or "you" is, or that this is a concert. The label "PRINCESS DIANA · LONDON 1988" names her at 0 s (small, low). "Michael" first appears at 4.4 s. "Dirty Diana" could be read as a person's name. "Out of respect for you" and "that's my favorite song" are clear once "she" is Diana. "Leaving the line" (which line?) is unclear. The joke "oh, nothing" needs the viewer to know Charles is her husband; most will, and the real comments (95,815 likes) show it lands for the people who already know. The ending lands as a laugh on a hard cut; it does not land a lesson. Row 4 has a 1.3 s gap after "remember" and a 2.2 s hold on "what" (3128.42-3130.62): 3.5 s of slow air inside the 12 s ending line. The pitch does not mention it.
**Fact risks a commenter could call false:** "I took it out of the show" versus the official Wembley release listing "Dirty Diana" (`PITCH-FACTS.md` story 1, track 10). The pitch says "the cut says neither". Row 2 does say he took it out, and row 3 implies it stayed out. Expect the DVD comment. The label "LONDON 1988" is safe. The ITN archive title says "First and Only Meeting" (DIANA.md); not used.
**Mall.** Row 1 hook ("first shopping experience in 30 years") then "my dream ... supermarket" then "this mall": a stranger asks whether it was a supermarket or a mall (`PITCH-FACTS.md` story 2: "Closed a whole mall vs closed one supermarket: sources differ", Publix in a strip mall, single source). The dangling "So a good friend of mine" has lost its "it's very difficult" set-up (1305-1333 cut). Row 5 drops "in my opinion" from inside one phrase (1495.78-1496.26), a mid-phrase cut against the "never cut him mid-phrase" rule. The ending ("like Disneyland ... something I usually don't get to do") is warm and lands. "I had my cousins" may be "And my cousins" (item 14). A commenter risk the pitch does not name: the Chris Story toy-store Short's comments say "never happened" because of this mall footage (`research/aw-mj-2026-11-23/README.md:53`). Not mentioned in the mall G5 row.

### 5. Checklist sections 1-6: boxes not covered or only partly
**§ 1 Facts**
- Counter-evidence searched: Diana yes (DVD, Wembley, "fan"); mall no (nothing on the "never happened" comments, Publix/strip-mall discrepancy). Partial.
- Last 12 months of the person's news: not covered at all, for either story (the checklist's own example is Britney 2026).
- Primary source for every claim: partial. The whole Diana story is his own account (said so); PITCH-FACTS says the supermarket-in-the-special link is single source (not said).
- Quotes heard by ear: open, named.
**§ 2 Source quality**
- Anchor test: not run, named. Music under voice: guess, named.
- Plays from Pakistan: not mentioned (local file, so probably not an issue, but unsaid).
- First-party: Michael is first-party; the ITN pictures are a broadcaster's. Not said.
- Not a re-cut of a competitor: the pitch says "a straight copy of a proven Short, cut tighter" and names the 5K re-upload risk. Covered in words; the checklist box is about the footage and is met (PHM is the original).
**§ 3 Freshness and proof**
- Several phrasings: Diana uses one YouTube query in the table plus the 17 Nov searches; mall uses two. Partial.
- Instagram proof: placeholders. Existing numbers are for other beats (item 17).
- Own history: aw.tsv only; `RESULTS.md` and the Shorts tab not read (not said).
- "Retelling names its payoff witness": not done.
**§ 4 Shape**
- Shape F1-F7 not named.
- The judgment written as a stranger's comment, installable in 5 s: not given.
- Hook / last line / why each beat answers the one before: only the one-line arc.
- Audience fit (52% female, 25-44, US 47%): not mentioned.
- Ending lands "warmth, a wound or a lesson": Diana lands a laugh (the pitch says so).
**§ 5 His rules**
- All five covered (censor none, no music bed, labels low, captions, title style conflict flagged, subscribe prompts flagged).
**§ 6 The pitch itself**
- Prediction with named biggest failure and 5K / 5M: Diana yes. Mall: has 5K and 5M but no line named "biggest way it fails".
- Cost to build: Diana one line; mall none.
- "One recommendation, with the evidence for each section in one line each": the recommendation is two sentences with no per-section evidence line.
**Max-effort opener:** counts per platform per beat, advisor calls, other tellings, other voices: not in the opening statement.

### 6. Three weakest points
1. **It recommends building a Short that fails its own top gates.** Diana's sequence already exists as a 30.7M Short with the same words and pictures (Freshness FAIL, Judgment FAIL, "a straight copy"), and the Book's own step 0 (watch six winners) is not done. The only numbers that say "build" are an underived 35% and the 25% base rate. The pitch says NO PICK, then says build today.
2. **The words are not verified, and the two machine readings already disagree** on two points that matter (Wembley/Wimbledon; "I had my cousins"/"And my cousins"). V2 and V3 timings are wrong, V1 length is off by 2 s, and row 4 has 3.5 s of dead air nobody noted. "I took it out of the show" collides with the official release.
3. **The pictures are weak.** The 1988 footage is soft SD scaled 1.78x, the two people stand far apart, the mall footage is smeared and below anything he approved, the anchor test is not run, and the Instagram proof is a placeholder that, where it exists, is for the meeting and not for this beat.

## Things I could not check
- Anything that needs hearing audio: all quotes, tone, music under the voice.
- Whether the three autumn Diana Shorts (9.9M, 6.9M, 6.6M) tell the 1988 meeting; whether "Met The Real Queen" is Diana. No download or playback allowed.
- The two comment pulls' pull date ("pulled 17 Nov"): the JSON gives comment dates, not the pull date.
- `notes/IG-LOG.md` rows other than the five cited (file still being written).
- Whether the official Wembley release truly lists "Dirty Diana" (read from `PITCH-FACTS.md` only; that file says its sources were page summaries).
- "Seoul 1996 ends with security removing the fan": the facts file says one source says removed, another says pulled off his arm; accepted as written.
- "Our last 20" uses the title filter given; the filter catches titles only (a Short about him with no name would be missed).
