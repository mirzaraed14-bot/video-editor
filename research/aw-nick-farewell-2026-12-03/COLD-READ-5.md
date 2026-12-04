# COLD-READ-5: fresh Sonnet cold read of v0.8 changed rows (3 Dec 2026)

Scope: SEQUENCE.md v0.8, only the changed parts listed in the brief. Read-only checks against `asr/timeline.txt`, the word files, `tw/*`, `clips/yt/*`, `api/*` and the frame images. Nothing edited.

**Clean (checked, no defect):**
- Every timeline number in the changed rows matches `asr/timeline.txt`: A / B / C / fallback totals, the V cutaway splits (face 1.77 s, kills 3.45 s, buggy 2.115 s, penthouse 1.34 s), the B shifts, the fallback arithmetic (52.56 - 5.22 - 5.03 + 1.78 + 3.15 = 47.24) and the +2.00 / +4.20 add-back totals.
- All prompt percentages in A, the shortened cuts, the fallback cuts and B (40.2, 76.2, 42.5, 80.5, 82.8, 39.3, 73.5, 39.2, 74.6, 41.2, 76.6, 52.5, 79.1) recompute, and each prompt 2 ends before beat 13.
- V words and edges (`nogterr1390`: "ever" ends 26.014, "and" 26.114, "insane" ends 28.015, "shit" 28.335, section 24.294 to 29.515; the cuts at 26.06 and 28.175 are right).
- Vp words (her VOD 1532.424 to 1537.107; the 1532.27 to 1537.30 window), the 22:10 UTC date, the penthouse words (16.816 to 19.637), kill-clip creation times and offsets (27926 s and 19207 s), the Joe `kTnh0xZ2oUA` title / channel / 980 / 27,183 / 2 Dec 12:59:39 / 37 s / VP9 1080x1920, the xQc 517 and CaseOh 329 counts and end dates, the PITCH.md line 129 quote, and the painting numbers (1M / 6.8K / 120K / 7K on screen).
- Native-size frames: both kills are as described, adults only, no blood, cam and bar left of x 585, wanted stars right of the crop; "sun hat" and "bucket hat" match the frames.
- § 5 rows, § 7 bullet, the § 8 edge-move arithmetic (11 moves + 2 blocked = 13; +1.26 s A, +0.98 s B).

## Findings

### H1. `kTnh0xZ2oUA` "no audio" reason is not what the file shows (§ 0, last-lead sub-bullets; § 0a Joe row; § 8 "Closed")
Quote: "Only a video stream was served ... Its audio formats are DASH, which the n-challenge hides, so nothing was transcribed."
Wrong: `clips/yt/kTnh0xZ2oUA_s0000.info.json` lists HLS (m3u8_native) audio formats `233-6` and `234-6` labelled "American English - original (original)", plus `233-0..5` / `234-0..5` dubs. So original English audio was available over HLS. `tools/pull_yt_queue9.sh` asked for `270+234` / `614+234` / `614+233`, but the plain ids `234` / `233` match nothing (the ids are `234-6` etc.), so yt-dlp fell back to video-only `614` (`pull_kTnh0xZ2oUA_hls.log`: "Downloading 1 format(s): 614"). The stated cause (DASH hidden) is wrong, and the lead was "closed" on it.
Fix: replace the sentence with the true cause ("the format selector `234` matched no id; HLS original-English audio `234-6` exists and was not pulled") and either re-pull with `-f 614+234-6` and transcribe, or keep the lead "closed by frames only, audio not heard".

### M1. Stale "last Nick-titled reactor clip" (§ 0, Twitch sub-bullet)
Quote: "The last Nick-titled reactor clip is 29 Nov 17:21 UTC ('kai cenat reacts to nick getting wild in gta 6')."
Contradicts the same bullet two sentences later: xQc's "xQc Defends Nickeh30" is 30 Nov 11:55:00 UTC (`tw/clips7d_xqc_retry.txt`, recomputed from the epoch), which is later. The sentence predates the v0.8 retry.
Fix: "The last Nick-titled reactor clip is 30 Nov 11:55 UTC (xQc, 8 views); the last by Kai is 29 Nov 17:21."

### M2. Lead called "the STORY ending, not the marathon" rests on a frame reading the frames do not clearly support (§ 0 and § 0a, `kTnh0xZ2oUA`)
Quote: "Joe's cam over B&W story cutscenes ... The STORY ending, not the marathon. The lead is closed."
`frames/yt_kTnh0xZ2oUA_1s.jpg`: the black-and-white tiles carry Nick's round cam inset over people falling off a bridge and a woman flying through the air, which reads as marathon gameplay in a B&W filter, not cutscenes. Only the last rows are story cutscenes (game subtitles "Lucia: ...", "Jason: It is what it is."). The burned captions in the last rows include "SPREES". With no audio (H1) the classification is an inference and is stated as fact.
Fix: soften to "by frames, mostly the relationship/story ending (opening words match `dGlkFgwdCCk`); the B&W tiles with Nick's cam inset show kill footage, so a marathon mention cannot be excluded without audio", and tie it to the H1 re-pull.

### M3. G2 sentence is stale after the V and Vp cutaways (§ 6 G2)
Quote: "each streamer on their own cam".
In A, V is 1.77 s of her cam then 3.45 s of Nick's kills with no streamer on screen; Vp is 2.73 s of her cam then 2.30 s of a Nick still. The gate row still describes the pre-cutaway picture.
Fix: "each streamer on their own cam for the first part of their beat, then a B picture (V: his kills; Vp: a Nick still) under their voice".

### L1. Crop numbers differ between the text and the check image (§ 2, V row)
Quote: "a 1600x1422 crop at x 610-2210" and "the crop box on full frames is in `frames/kills_cropbox_check.jpg`".
The brief and the image's yellow box are x 580-2200 (1620 wide); the text says 610-2210 (1600). The 610 / 2210 edges are safe (cam bar ends about x 578-585), but the "check" image does not draw the crop that ships.
Fix: redraw the box at 610-2210 or say the box is a 580-2200 margin check.

### L2. Truncated cell (§ 3, row 10h)
Quote: "...and `nick_tw_execMethod` ~4 |" - the sentence ends at "~4" (no unit or end).
Fix: complete it ("~4 s") or drop the clause.

### L3. "0 hits" grep claim is literally false (§ 2 V row; § 5 "Fresh vs Parts 1-2" uses the painting grep, which is fine)
Quote: `grep "execMethod", "nickCrazy", "penthouse", "MaDRmGyoPTw": 0 hits`.
"penthouse" has 3 hits in Part 1 / Part 2 research (`projects/nickeh30-family-friendly-gta6/research/screen_asr2.txt:154`, `research/aw30-gta6/nick/api/tw_lacy.txt`, `research/aw30-gta6/nick/list_nickeh30.txt:84` "Failed Penthouse Ending"). None is this clip, but the count is not 0.
Fix: drop "penthouse" from the grep list or say "no hit names these clips (3 unrelated 'penthouse' mentions)".

### L4. Retry time (header note 4, § 0 Twitch sub-bullet)
Quote: "One paced retry at ~13:06 PKT".
xQc finished 13:06:49 and CaseOh 13:09:59 PKT (file times of the two retry files).
Fix: "13:06-13:10 PKT".

### L5. "The day after" versus the document's own UTC times (§ 0 "Also"/clause table, § 2 TG row)
Quote: "The day after he ended it ... posted"; the farewell ended 2 Dec 01:01:52 UTC and TG was posted 2 Dec 18:53:45 UTC (same UTC date, 17.9 h later, as the row itself says).
"Day after" holds only against the 1 Dec stream date (or Eastern time).
Fix: "17.9 h after he ended it" or "on 2 Dec, the day after the Final Day began".

### L6. Prompt 2 of the TG-out cut sits above the band (§ 2 Defaults, shorter cuts)
Quote: "TG out, both unchanged (42.5 % / 80.5 %)".
80.5 % is above the ~70-80 % band; only the 8d-out case (82.8 %) is flagged as past the band.
Fix: say "80.5 %, at the top edge of the band".

### L7. Joe's face run in B is over 4 s (§ 6 His rules; § 3 Joe row)
Quote: "Joe in B is ~4.3 s, with the Short's own layout change at ~16.3".
Joe row is 4.26 s (17.13-21.40), and a layout change inside the Short is not a B shot, card or MG, so the rule is only met by "about 4 s".
Fix: put a card or B cut inside Joe, or flag it as a known tolerance.

### L8. Vp label behaviour differs between A and B with "as A" (§ 2 Vp row vs § 3 Vp row)
A: "the label `VALKYRAE · 29 NOV` holds across the whole beat, over the still too" (exits 20.84). B (row says "as A"): "exits as 'cool.' ends (26.24, 0.19 s before the cut)".
Fix: say in B's row that it deliberately differs, or use one rule in both.

### L9. PT edge levels live only in a code comment (§ 2 fallback "Edges")
Quote: "in and out sit on 20 ms RMS dips (-39.0 / -38.0 dBFS). 19.64 itself reads -14.5 dBFS".
The only source is the comment in `tools/timeline.py` line 12; no data file (unlike `asr/vp_ownvod_edges.txt`) holds them.
Fix: write the measurement to `asr/` or cite it as unmeasured in a file.

### L10. PT's last frames show the helicopter at the pool (§ 2 fallback "Picture"; add-back "Words in order")
Text: "the fall past the tower to 19.75"; add-back says "the helicopter pool 21-22".
`frames/nickCrazy_17-19p7_fullcrop.jpg` (last tile, about 19.7) already shows a helicopter with its rotor near the pool, inside PT's range (ends 19.75). The "no caption claims the blades" note is right, but the helicopter timing (21-22) is earlier than the frame shows.
Fix: say the helicopter is visible by ~19.7 and keep the "no blade claim" rule.

### L11. ART out sits before the aligned end of the word (§ 2 ART add-back)
Quote: "110.06 -> 112.06 ... (110.189 ... 112.09)".
`nogterr1630` word "insane." is 111.19-112.092, so the out at 112.06 is 0.03 s inside the aligned word end (the aligner stretches the word over a pause, and the cut was RMS-checked, so this is cosmetic).
Fix: note "out is 0.03 s before the aligned end of 'insane.' (tail), on the RMS dip".

## Counts
H 1, M 3, L 11
