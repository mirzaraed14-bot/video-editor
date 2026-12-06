# COLDREAD v3 on SEQ-hospitals.md (defects only)

Clean: every audio in/out is on a word edge and the quotes match. Voice is 21.78 s, total 34.6 s. The window shot 3195.5-3199.9 is clean. Prediction rows, bar line and gate rows agree (7/20/9 %, base 12 %), with no v2 leftovers (the 9.5M is Vogue views).

1. **§5 beat 1 (minors).** The span 3166.50-3167.25 X620 is not child-free. Tiles 3166.50 and 3166.75 show a head of brown hair at the right edge, at waist height. Fix: start at 3167.00 (0.5 s). The moving total becomes about 6.7 s; update §4, §7 and the header.

2. **§5 beat 1, still on 3190.75 X800 (1.2 s).** A blurred pale-faced figure sits at the left edge by the cot, and it is not confirmed adult. Fix: use 3190.25 or 3190.00.

3. **§5 beat 1, hook length.** The picture sums to 0.75 + 0.9 + 1.2 = 2.85 s against a 3.1 s slot. After fix 1 the gap is about 0.5 s. Fix: lengthen the still, or state the exact durations.

4. **§5 beats 7-9 (Hotboxin).** Spans are "~2310 / ~2311 / ~2320, ±3 s" from a 3 s sheet, so minors are unverified. Beat 7's "wide from ~2311, punch the last 0.5 s" contradicts the audio end (2310.97). Fix: make a 0.25 s labelled sheet of HB 2306-2311, 2319.9-2324.6 and 2327.8-2330.6, then fix the cut points.

5. **§4 and §5 (lines 74, 98).** They cite the v2 `proof/phm_childfree_crops.jpg`, and `proof/crops` still holds c07_3229.5 (the boy). Fix: cite only `v3_default_labelled.jpg`; delete or rename the v2 file.

6. **§4 Anchor row.** The "Skin 127,719" cite points to `mj-skin-son-tyson/RUN.md`, which has neither the figure nor PHM. The figure is in `work/posted-mj-2026.txt` line 57. Fix: re-cite it, and confirm PHM use or drop "PHM and".

7. **§4 audio row.** The -19.0/-19.8/-20.2 dB and -29.4 LUFS figures name no output file. Fix: save the measurement output as `proof/audio-levels.txt` and cite it.

8. **Header line 8 and §10.** "No second read after v2" is stale, and only COLDREAD v1 is listed. Fix: list this v3 read and its items as applied or open.

9. **§7.** The 5M pre-mortem exists only for version C, and PITCH-CHECKLIST §6 wants one for the default. Fix: add a 5M line for the default.

**FIX-FIRST**
