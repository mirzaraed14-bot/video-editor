SEND AFTER FIXES (text-only cold read of SEQ-last-tour v1.2, 3 Dec 2026; nothing played)

Arithmetic, word files and house rules hold. Defects: one false picture claim that leaves the O2 child uncovered, word-edge claims the saved files do not support, a ~4 s silent gap in beat 2, and a few unresolved or stale lines.

## 1. Arithmetic (all checked, all correct)
- Beats: 308.66-298.92 = 9.74 · 316.66-308.66 = 8.00 · 502.34-497.40 = 4.94 · 566.28-560.52 = 5.76 · 4b (36.68-32.92) 3.76 + (49.60-48.04) 1.56 = 5.32 · O2 1.78 + 4.82 + 1.98 = 8.58 · CNN 118.88-113.84 = 5.04.
- Total 9.74 + 8.00 + 4.94 + 5.76 + 5.32 + 8.58 + 5.04 = 47.38. Paris arrives at 9.74 + 8.00 = 17.74. Both correct.
- Optional O2 line: 39.10-34.48 = 4.62, so 52.00. AJ line: 113.84-111.86 = 1.98, so 49.36. Both correct.
- Long CNN: 118.88-104.50 = 14.38; 14.38-5.04 = 9.34; 47.38 + 9.34 = 56.72; minus "This is it." 1.78 = 54.94. Correct.
- Katherine pull offsets: 32.92-7.974 = 24.95 · 36.68-7.974 = 28.71 · 48.04-7.974 = 40.07 · 49.60-7.974 = 41.63. Runner-up ending 232.90-191.68 = 41.22 (pull 52.94-11.72). Correct.
- Title "Michael Jackson's LAST Tour" = 27 chars, 4 words (about 29 with the emoji): passes 21-40 and 5 words.

## 2. Word-file match (cnn_0017, detail_0600, plus the others I could open)
- CNN: "CNN" 113.84, "dead." 118.46-118.88, "AJ." 113.66-113.84, "I have to stop you" from 111.86, Hammer 104.50-111.40 ("London." 111.04-111.40). All match.
- The 10 fps sheet `proof/cnn_1134-1166_10fps.jpg` matches the claims: Hammer's panel to 114.1, hers from 114.2, wipe from ~114.7, "REPORTS: MICHAEL JACKSON DIES" complete ~116.0, Farrah ticker from ~116.1.
- Fox (detail_0600): 110.44-119.08, "reporting" ends 115.82, "Michael" starts 115.82, next words "Fox News cannot". Match.
- Paris (CAI0), O2 and Katherine all match their saved word files. "do" 36.42-36.68, "shows." ends 49.58, O2 18.44-20.22 / 40.60-45.42 / 46.72-48.70.
- DOES NOT MATCH: the PHM edges. The only saved PHM word file (`asr/phm_296_336.words.json`, +296) gives "just" 298.78-299.02, "I" from 299.02, "you" 308.04-308.74, "tour" 315.34-315.74. The SEQ uses 298.92, 308.66 and 315.66 from the no-VAD pass, whose output is not on disk (grep finds the numbers only in SEQ and cold-read files).

## 3. House rules (quoted from the file)
- Cause: PASS. "no caption, label or title says the tour killed him or that he did it for the kids".
- "Last public appearance": PASS. "so **no label claims it**"; label is LONDON, MARCH 2009.
- Katherine's numbers: PASS. "**Never colour or bold "10" or "50".**" The beat 4b row carries no bold, and the label is held across both spans.
- Hook: PASS. "HELL in red; claim only, no label from 0 to 3 s".
- No music bed, no end screen, two prompts "both before beat 5" (over beats 3 and 4b): PASS. Title: PASS.
- Minors: FAIL in effect. The O2 child at 41 s is meant to be covered, but the cover is wrong (fix 1).
- Drug words: none in the used spans (CNN's earlier lines are outside them).

## 4. Fix list
1. **Beat 5 notes, "The child at ~41 s" + "Outside every used span" list + Build notes (O2 line).** The contact sheet `proof/o2press_16-52_1s.jpg` (6 per row from 16 s) shows 36-39 s is Michael at the lectern, not "adult crowd 38-39". Adult crowd is at 28-29 s (outside every span, optional line included) and 34-35 s (inside the optional line). Correction: "cover 40.6-41.9 with the adult crowd at 28-29 s (picture only)". Replace "38-39 adult crowd" with "28-29 and 34-35 adult crowd". Frames 40, 41 (child, red top), 42-44, 45 and 46-51 are as stated.
2. **Header (v1.2 list, first bullet) + beat 1/2 rows.** "beat 2 is now on word edges (316.66...)" is false: 316.66 is "tour." end + 1.00 s, and 308.66 falls inside the saved word "you" (308.04-308.74). Either save the no-VAD output to `work2/asr/phm_novad.txt` (so 298.92 / 315.66 are checkable) or re-snap to the saved file (hook in 299.02, so beat 1 = 9.64 and the total 47.28). Reword the bullet to "1.00 s after 'tour.'".
3. **Beat 2 row.** The saved file puts "truth" ending 309.64 and "love" starting 313.7, so about 4 s with no word (the head shake?). Confirm on the waveform. If it is silent, either state that it is the deliberate beat or trim to 2 s (house rule: clip pauses max 2 s). A 2 s trim makes beat 2 = 6.00 and the total 45.38. Say which.
4. **Beat 5 row ("Hold the wide arms-up picture… 49-51 s is picture only").** The 8.58 s counts audio only. A silent 2 s hold after "again" (48.70) would make the total 49.38. State that the wide runs under the last words / the 0.36 s CNN J-cut with no added length, or add it.
5. **Beat 4b join (build notes).** "Head-lock the 11.36 s join, or cover it with the O2 stage wide" is still two options. Pick one. Cold-read fix 5 is partly resolved.
6. **Variant "Ending (long)".** "the 60 s before it, at 104.50-111.40" should read "the 7 s before it". The span is 6.90 s.
7. **Beat 6 sharpness line.** The fourth panel of `proof/anchor_face_vs_prince_delivery.jpg` is a small face square (about 270 px), not the 1080x422 two-panel strip the SEQ says passes. Copy `scratch_kat/cnn_strip_del.png` into proof/ and cite it, or re-run. The pass is currently unproven in the cited image.
8. **Locked prediction, line "The cold read prices it independently at centre 120K…".** That is the v1.0 read. Update to this price (below).
9. **Beat 1 edge.** The saved file has the producer's "just" ending 299.02, 0.10 s after the SEQ's in-point of 298.92, and "I know" is ambiguous (I 299.88, know 300.08, p 0.48 / 0.81). Keep "cut by ear" but note the possible 0.10 s of producer.

## 5. Status of the 10 fixes from COLDREAD-tour-v1.md
1 beat 5 length: RESOLVED (8.58, sentence edges, 47.38 stated) · 2 Katherine numbers: RESOLVED · 3 fallback B / ending: RESOLVED (NEEDS PULL; ending on disk, 41.2 s) · 4 Paris in/out: RESOLVED (matches words) · 5 4b join: PARTLY (two options, no pick) · 6 subscribe placement: RESOLVED · 7 beat 5 words and bed: RESOLVED as build instruction · 8 beat 6 label: RESOLVED ("CNN · 25 JUNE 2009") · 9 hook producer: PARTLY (still by ear, saved file differs by 0.10 s) · 10 beat 2 limit: RESOLVED (laugh ends ~329.1, "no no no" at 329.12 in the saved file).

## 6. Independent price
Centre 110K, range 25K-600K, P(≥500K) ≈ 9 %. The first 17.7 s is the 14.9M clip plus a warm Paris, so seen-it swipes dominate. The CNN "dead" ending and the red-curtain O2 lift the tail but not the base.
