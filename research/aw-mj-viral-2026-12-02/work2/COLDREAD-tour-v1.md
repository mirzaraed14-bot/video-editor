# Cold read: SEQ-last-tour v1.0 (3 Dec 2026, text only, nothing heard)

**Verdict: SEND AFTER FIXES.** The arc, the rule compliance and the beat 5/6 choices hold. The defects are a length that does not add up, a few cut-time questions, and two caption traps.

## Previous fix list (COLDREAD-tour.md): status
| # | fix | status in v1.0 |
|---|---|---|
| 1 | open on "I go through hell", drop the mid-sentence beat 1 | resolved |
| 2 | real 38-44 s | **partly**: the table total is 46 s, and the trimmed 40.8 s only works on a beat 5 that can't hold its lines (Fix 1) |
| 3 | no ship without beat 5 | resolved, on disk. It hears "see you again", not "July" (confirm by ear, Fix 7) |
| 4 | retitle to "His LAST Tour Never Happened" | not applied; "Michael Jackson's LAST Tour" leads (his title). It passes the rules, so not a defect |
| 5 | strip "years later / finally / HATED" | resolved |
| 6 | Paris cut after "excited for him" | resolved on paper, but see Fix 4 |
| 7 | full-size check of Paris and Katherine | resolved (Iris vs Prince test; 4:5 window; crop above row 784) |
| 8 | hard cut, no sting | resolved |
| 4b placement after Paris | resolved |

## Arithmetic and time errors
- **Beat 5 length.** Listed spans: (19.74 - 18.44) + (44.62 - 34.48) + (48.70 - 46.72) = 1.30 + 10.14 + 1.98 = **13.42 s**. Add the wide arms-up picture 49-51 s (+2) = 15.4 s. The file says "about 8".
- **Total.** 9.74 + 8.84 + 4.94 + 5.76 + 5.06 + 13.42 + 3.26 = **51.0 s** (about 53 with the wide). The "≈ 46 s" holds only if beat 5 is cut to ~8 s.
- **The 40.8 s plan fails on beat 5.** 9.74 + 5 + 4.94 + 5.76 + 5.06 + 7 + 3.26 = 40.8 s needs beat 5 at 7 s. But "I'll be performing the songs … final curtain call" alone is 10.14 s, so 7 s forces a mid-phrase cut or dropping the sentence. A 10.2 s beat 5 gives 9.74 + 5 + 4.94 + 5.76 + 5.06 + 10.2 + 3.26 = 43.96 s, which fits ≤ 44.
- **Beats 1-2.** 9.74 + 5 = 14.74 s, under the 15 s rule. OK.
- **Paris vs the earlier ASR** (COLDREAD-tour § 4 and § 6). The earlier read gave Paris's line as 496.44-503.72 (7.28 s) and her audience line as 558.36-567.46. v1.0 uses 497.40-502.34 (in 0.96 s later, out 1.38 s earlier) and 560.52-566.28 (in 2.16 s later). Either the first word(s) and "for him" are clipped, or the models disagree. Check against words.json.
- **Katherine offsets are right.** 32.92 - 7.974 = 24.946; 36.42 - 7.974 = 28.446; 48.04 - 7.974 = 40.066; 49.60 - 7.974 = 41.626. Span: 3.50 + 1.56 = 5.06 s. The pull is 8-92 s of the video = 84.06 s. OK.
- **Alt line B and the runner-up ending are not on disk.** The pull covers KAT 7.97-92.03. B is KAT 138.82-149.20 (10.38 s, not "~9") and the ending is KAT 191.68-232.90 (41.2 s, not "~15"). Both lie past 92.03, so "every beat on disk" is true for line A only.
- **Beat 6:** 119.08 - 115.82 = 3.26 s. OK. **Beat 4:** 566.28 < 567.23 frame limit. OK.
- **Title length.** "Michael Jackson's LAST Tour" = 27 chars (29 with space and emoji), 4 words. OK. The alternative = 28 chars, 5 words. OK.

## Fix list
1. **Beat 5 (table row 5, Length line).** The "about 8" is wrong (13.4 s). Put sentence-edge in/out times in the table, budget ≤ 10.2 s so the total is ≤ 44 s. Keep "This is really the final curtain call." and "And see you again", and drop either "This is it" (18.44-19.74) or the "I'll be performing the songs my fans want to hear." sentence. Never trim inside a sentence. State the final total as a number, not "≈ 46".
2. **Captions of Katherine's numbers (G1 row, "Mother, I don't want to **50 shows**").** The bold in G1 reads as a coloured key word. Do not colour "50" or "10". Colour "Mother" or nothing. Hold the label KATHERINE · HIS MOTHER across both spans, so the numbers stay in her voice.
3. **Fallback B and the runner-up ending (Beat 4b section).** Mark both "NEEDS PULL (KAT 138.82+ is outside the 8-92 s pull)". Correct the durations to 10.4 s and 41.2 s, or drop the "~" figures.
4. **Beats 3 and 4 in/out.** Before the build, snap in/out to the word edges from words.json. If 497.40 clips "He finally told us" or 502.34 clips "for him", extend by up to ~1.4 s and re-run the total.
5. **Beat 4b join.** The join skips 48.04 - 36.42 = 11.62 s of one locked-off talking head. Add a head-lock (head_track) on the join, or cover it with O2 stage-wide 22-23 s under her audio. Do not leave a visible jump on her face.
6. **Subscribe prompts vs "no card, no tail".** The Sound and His-rules lines say "two subtle subscribe prompts" and "ends on the last word". Place them: none after beat 5 and none on the anchor. Put at most one before beat 5, or drop both for a 44 s Short.
7. **Beat 5 words and bed.** The caption must follow the final-mix words ("again" or "July"). The crowd bed is 0.4-2.4 dB under speech (gaps -24 to -26 against -23.6, and those are RMS, not LUFS). That breaks the voice-first mix if it is not crowd. Measure it, and duck or denoise it if needed.
8. **Beat 6 label.** The Labels list has no anchor label (the table shows "FOX NEWS, 25 JUNE 2009"). Add it, low, with no wording about how he died. The tight cut starts on "Michael" with no pre-roll, so check the breath by ear.
9. **Hook, 298.92-308.66.** The earlier read found a producer line ("can we do it again without the negative thing") near 299.92-308.66. Confirm by ear that no second voice sits inside the span, or trim around it.
10. **Beat 2 limit.** The earlier read gave the end of the laugh as 332.96, v1.0 says "never past ~323.9". Fine, but name which one is the "no, no, no" start.

## Rule check (v1.0 itself)
- Cause: none. No caption, label or title says the tour killed him or that he did it for the kids. The mother's quote sits ~14 s before "has died": noted and mitigated in the file. A residual risk, not a defect.
- "Last public appearance": not claimed. The label is LONDON, MARCH 2009.
- Hook: claim only, HELL coloured, no label. OK.
- Drug words: none. Music bed: none. Minors: Paris at 14 only; the O2 child is covered. OK.
- Title: passes.

## Price
**Centre 120K views, range 30K-650K, P(≥500K) ≈ 10 %.** It matches the file's 12 %-base rate (2 of 17 since 25 Oct, median 108K). The added anchor ending and the red-curtain O2 proof lift the tail, but the first 15 s is a 14.9M clip and Paris's lines are warm, not a wound.
