# COLD READ of SEQUENCES.md v1.0 (28 Nov 2026). Files only: no download, no audio, no API, no IG, no Premiere.

**VERDICT: SEND AFTER FIXES.** The doc is honest up front (NOT max effort, "no line was heard", every sequence UNDER the bar, Culkin
first). The wording of the on-disk lines is right and almost every number matches. But one on-disk time range is wrong for the file
it names, the Culkin sequence over-claims its form and cherry-picks its comment proof, the replica runs ~5 s longer than stated, and
the doc is unfinished (§ IG is cited three times and does not exist). Nothing here needs re-pricing except Katherine (finding 9).

## Verified (matches the source), 30+ checks
- Oprah 1167.04-1171.9 "Did he ever beat you? / Yes, he did. Yes." (`oprah_full.json`: 1167.04, 1170.06, 1171.42-1171.86). Oprah "perfection"
  1106.75-1109.07. "Were you scared of him" 1197.84 (used by BEST Dad, correctly excluded).
- Part 2 542.82-554.34 belt passage: verbatim (`BASH_p2.txt`). Part 3 vow wording verbatim.
- Sunrise 88.04-97.82 and 154.93-166.03: verbatim (`.fw.txt`). Hotboxin `words.json`: 2434.302 "I had the benefit...", 3644.311 "she was
  actually in my dad's will", 3603.9 Culkin godfather. Katherine 2010 1265.5-1275.5 verbatim. CHD 475-500 verbatim. Osbourne ~2224.5 verbatim.
- Exclusions all true: BEST Dad `captions.txt` + `BUILD-SPEC.md` use Were you scared / regurgitate / ironing cords / scream / Walters "I love it" /
  Sunrise "Awesome" / CHD "best friend" / home video. Daughter Said THIS uses princess, stare, birth story, memorial. abw10-comp07 has "I want to go with you Daddy".
  The Oprah "Did he ever beat you", Part 2 belt, Part 3 vow-as-beat, Sunrise 88-98 / 155-166, Hotboxin "raised 12 years", Katherine "adored" are in none of the six caption files.
- `videos.tsv`: 607,003 / 28,635 / 50,383 / 651,288 (19,451 likes) / 2,018,990 / 107,918 / 217,589; dates give 12, 9, 4 and 9-day gaps; 0.05x holds.
- API summaries: 711,905 (7,842) / 1,659,300 (43,194) / 25,921 (736) / 5,978,913 (55,401) / 1,342,568 (47,515) / 121,849 (3,412) / 48,447 (680) /
  4,229,280 / 771,037 / 572,951 / 658,966 / 166,791 / 4.27M. Comments: 4,205, 3,305, 3,450, 3,413, 2,573, 915, 827, 61, 46, 49, 604 all exact.
- Title word counts (except finding 11). Paris 25 on 2 Dec 2023. Joe-denial rule kept (replica uses Michael's words only; Piers 308.9, KIIS 1046.6, Walters "pass it on" correctly parked per FATHERHOOD-BITS).

## Findings (severity, exact text, fix)

**1. HIGH: wrong time range for the file named.** Culkin beat 3 and replica beat 3: "ASR 151.53-168.77 (`BASH_p3.json`)". 151.53-168.77 is the
IG-scan file `bashir_part3.txt`, a different timebase. In `BASH_p3.json` (the UPSCALE PART 3 file) "When he was beating you" starts 155.58, "hate" 158.1,
"Ever." 171.36-171.88. BUILD-SPEC cuts the next line ("He didn't allow us...") at src 173.1477 in the same file. Cutting 151.53-168.77 would clip "about me. Ever."
Fix: use 155.58-171.88 (BASH_p3.txt) for the on-disk file; state which file each time belongs to.

**2. HIGH: the Culkin "viewers state the join" proof is cherry-picked.** "(their top comments on the 5.98M)" and "(4,205 and 3,305 likes) say the join".
They are not the top comments. `c_D6BIhGnoNTg.json` top five: 17,096 ("nothing to gain by falsely accusing Michael"), 8,579, 8,355, 5,729, 5,427 (all allegation defence).
4,205 and 3,305 are the first two join-ish comments, and a video about their friendship will always draw "friendship" comments, which is no evidence for a *vow* join.
The only vow-join Short (25.9K) has four threads, one remotely on point (6 likes). Fix: say "top five are allegation defence (17.1K/8.6K/8.4K/5.7K/5.4K); the join comments sit at 4.2K/3.3K";
add the allegations lane to Gate 4 as a likely comment takeover for the whole sequence, not just the 1.66M hook.

**3. HIGH: Culkin's form claim and the "beaten" fact are not supported.** "Culkin was beaten by his father and swore he'd never be that dad" and "Why this is BEST Dad's form:
the victim breaks the cycle... and the next generation testifies". Nothing quoted says Culkin was beaten (the word comes only from a viewer comment, 3,305). Michael's line is a present-tense
practice, not a vow. And no beat has anyone testifying that either vow was kept: Paris says the friendship is "family", about Culkin, not about a father keeping a promise.
BEST Dad's payoff was the children testifying to the father who broke the cycle. Fix: cut "beaten" or source it (the 3.16M "called the cops on his own dad" interview, `zYwfaDqja6A`, is
in the search results and unread); rewrite "Why this is BEST Dad's form" as "a cousin: two wounds, one godfather payoff" (LEADS already called it a cousin).

**4. MEDIUM: replica runs ~44 s, not "~39 s with the pauses closed".** Speech seconds from the ASR: beat 1 ~3.3, beat 2 ~10.2 (slot 8), beat 3 ~10.9 (slot 8), beat 4 ~9.4 (slot 8), beat 5 ~10.6 (slot 10) = ~44.4.
The slot column is a target, not a measurement. That is 8 s over his 36 s and over the ≤40 s flag in LEADS. Fix: state ~44 s, or name the trims (beat 2 to "tear you up... a lot of times", beat 3 drop "Strong hate"
pause only) and re-total; the Culkin hook slot (0-6 s for two sentences, ~9 s of speech) has the same problem.

**5. MEDIUM: Part 3 vow is FATHERHOOD-BITS HARD FLAG 1 ("USED... we may not repeat it") and BEATS C22 ("do not re-cut").** Both Culkin beat 3 and replica beat 3 re-cut it. The doc cites only the hub's new § 3 (3+ months = proof).
That is allowed, but it must say it overrides FB flag 1 and BEATS C22, and that Never Hit's comments on this exact passage were allegation defence (827 "never touch a single child", 1,655 "why ask these questions").

**6. MEDIUM: replica title duplicates our own.** "Michael Never Hit His Kids 🥹" vs the live "Why Michael Jackson Never Hit His Kids" (651K, 19 Jun), the Short whose passage it re-cuts. Its own risk 1 ("AW already did this" in 2 s) is made worse by the title. Fix: drop it; keep "Michael Did The Opposite 🥹".

**7. MEDIUM: Culkin kept at 130K while two LEADS gates were dropped.** LEADS lead 1 carried "ARCS #13: trivia, no wound; Culkin saturated" and "Paris is the payoff, 2 days after Daughter Said THIS (28.6K): same-pair risk".
SEQUENCES drops both, ends on Paris (3 days after the 28.6K), and says "Same as LEADS". Its own new gates (4 of 6 lines unheard, Michael speaks in 1 of 6) are worse than LEADS' on "Michael is the face".
Fix: restore both gates; either hold 130K with a line saying why, or use 120K (the 17 Nov card). Still UNDER the bar, so no pick changes.

**8. MEDIUM: web wording presented as "verbatim".** Beats 2, 4, 5 (LKL 2004/2006) say "CNN transcript, verbatim text". Nothing in the repo holds those words (grep: only SEQUENCES.md). The Status column does say "not heard", which is right; the word "verbatim" claims a check that was
not made. Also the two LKL 2004 clips named are `-uAOwCGjYzc` ("Culkin defends Michael Jackson", 329,853) and `dhgJVmW4OIU`: the allegations-lane context, not just the 1.66M. Fix: "CNN transcript wording (web, unread)".

**9. MEDIUM: Katherine at 70K is above the replica (60K) though weaker on every gate.** It is "bench... I would not research it", warmth only (Daughter 28.6K, Siblings 218K shape), 27 s ("too short"), no child line on disk, Michael an overlay, SD source, lane tiring (CRIES 0.05x).
It also lacks the 5K and 5M pre-mortems, "closest winner/loser", cost to build, and its proof is not the form: s05's 1.36M / 1.92M / 1.60M are a 6 s text clip, a 44 s reunion clip and a 21 s birthday clip by other channels.
Fix: 40-50K, or 60K with the one-line reason; add the missing pieces.

**10. MEDIUM: unfinished.** Header says "Instagram: see § IG" and the end says "(IG section and the cold read follow.)": no § IG exists. MAX-EFFORT-GATE item 7 wants counts per platform per beat; PITCH-CHECKLIST § 0 wants a G1-G5 PASS/FAIL/OPEN statement. Neither is here.
Fix: add the IG counts or "IG: NOT DONE" in the opening line, and a one-row gate table per sequence.

**11. LOW: smaller wording and number items.**
- Katherine title "Grandma Raised Michael's Kids 🥹 (5)" is 4 words; the section heading "Grandma Raised The Kids" differs from it.
- "the line the 711K / 1.66M clips travel on" ("worst person"): the 1.66M Short is titled "mean bas*ard", not "worst person". Also the censor note "son of a b**ch" matches no beat in the table.
- Hotboxin: Prince says "So I believe Macaulay Culkin is my sister's godfather" (3603.9). The doc quotes it without "I believe". Osbourne's "my godfather" is unnamed in context; calling it Culkin is an inference.
- "No Short joins his vow to Michael's (search u01 returned nothing)": `u01.json` is `items: []` with `resultsPerPage: 0` and `totalResults: 144,933`, a failed page, not a negative. The 25.9K fan edit is the join, and the doc says so.
- QUBA-89NAn4 "1,536,386 views" appears nowhere else in the folder; TEARDOWN/controls call that Short 1.3M, a "Reels stitch" (Instagram). Source the number or use 1.3M.
- Sunrise bed: SEQUENCES/LEADS say "about 21 dB under"; BEATS B40 says "11-14 dB under"; the 23 Nov cold read said "21 dB spread". Pick one measured value.
- Sunrise beat 5 meaning: the 23 Nov cold read already flagged "those are the moments that I miss" refers to the roof, stars and Snickers; the "..." lead-in hides that.
- Sunrise contact sheet: a toddler photo dissolves in at ~100 s, 2 s after beat 4 ends at 97.82 (BEATS B41 says toddler archive ~95 s). Beat 5's first ~7 s sit over a photo of the children. Mention both with the castle exchange as minors checks.
- Hotboxin beat 2 starts "...she was actually in my dad's will" right after the grandma line; "she" is Diana Ross, so the first sentence reads as Katherine.
- Search s08 lists our own "Michael Jackson's Parents AVOIDED His Casket" 4,816,945 (`GucTAOLPWLo`, 24 May): absent from `videos.tsv` and the teardown tables. It bears on the Katherine/Joe base rate.
- Culkin's own "Looking After His Daughter Is My Way of Remembering Him" (`FXL0OhAVj0I`) is cited as proof only; it is a Culkin-in-his-own-voice beat the sequence lacks (LEADS beat 5).

## Checklist read (4): what each sequence carries
| | Two people | Wound | Warmth | Beats + sources | Proof | Lock vs 150K | 500K line | 2 hooks / 2 orders | Failed gates first |
|---|---|---|---|---|---|---|---|---|---|
| Culkin | yes (3) | yes, but "beaten" unsourced | yes | yes, 4 of 6 unheard | thin on the join (finding 2) | 130K UNDER | ~12 % | yes / yes | yes, 2 gates missing (7) |
| Replica | yes | yes | yes | yes, on disk | topic yes, kids' beat none | 60K UNDER | ~5 % | yes / yes | yes |
| Katherine | yes | none (said so) | yes | 4 beats, 27 s | not the form | 70K UNDER | ~3 % | yes / yes | yes; no 5K/5M, no winner/loser |

## What a reader would misread
- "ASR 151.53-168.77" reads as the on-disk file's time (finding 1).
- "Viewers' own comments say the join" reads as the top comments (finding 2).
- "Culkin was beaten" reads as established (finding 3).
- "~39 s" reads as inside his 36-40 s range (finding 4).
- "Verbatim" on web-only quotes reads as checked (finding 8).

## Fix order before sending
1, 2, 3 (text edits), 4, 6, 7, 9, 10, then the LOW list. Re-price only Katherine. No re-read needed if the fixes are only these edits.
