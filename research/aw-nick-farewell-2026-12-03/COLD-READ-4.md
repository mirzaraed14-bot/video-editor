# COLD-READ-4: cold read of SEQUENCE.md v0.7 (3 Dec)

Scope: objective defects only, never taste. Nothing in SEQUENCE.md or any existing file was edited.

Done silently:
- Word times came from `asr/lv3/*.words.json`, and `tools/timeline.py` was compared with `asr/timeline.txt`.
- Edges came from `asr/edge_rms.txt` and `asr/vp_ownvod_edges.txt`, loudness from `asr/beat_lufs.txt`.
- Dates, IDs and views came from `tw/*meta*.txt`, `tw/nick_vods_refresh.txt`, `tw/clips7d_*.txt`, `api/v0*.json` and `clips/**/*.info.json`.
- Frames: I looked at the `frames/` sheets, plus a few exact-time decodes made with `ffmpeg -an` into my own scratch folder: Typical Gamer at 2.90-9.62 s, TNN `_s1390` at 25.0 s and Joe's Short at 13.5-17.5 s.
- No audio was played, and no ASR, GPU or network was used.

**What checks out (no finding):**
- Every tl range in A, B and C matches `asr/timeline.txt`, and so do the totals: 52.56, 50.56 and 46.42.
- Every add-back length matches.
- All fallback arithmetic matches: 49.72, 48.36, 44.09, 46.09 and 50.29.
- The prompt percentages are right: A 40 % / 76 %, B 52 % / 79 %, C 35 % / 83 %.
- The edge-move totals are right: A +1.26 and B +0.98.
- Every Nick word edge and "ends/starts" neighbour quoted in the tables matches the lv3 words. So do the Vp own-VOD words and floor edges, V (24.294-29.515, picture cut 26.06), TG, Joe, Jason, ART, both Noglas, the podcast line and the penthouse words.
- The Valkyrae VOD start is right: 29 Nov 21:44:26 UTC (epoch 1795988666), and 1532 s in falls at ~22:10 UTC. `LuuxVeP1vR4` links `?t=0h25m31s`.
- The 14 GTA 6 VODs sum to 535,848 s = 148.8 h.
- Every upload time and view count I traced matches its cited file: TG 18:53:45, Nogla 19:00:34, Joe 01:24:22, TNN 00:01:47, the Kai clip 24 Nov 17:48:57, and 17.9 h / 22.5 min / 23 h after the farewell. The views checked: 53,157, 31,006, 70,247, 27,274, 574,543, 770,555, 333,998, 1,501,818, 3,503,037, 367, 16,185, 240,015, 18,590 and 1,149,225.
- The painting post numbers match its frame: 1M views, 6.8K reposts, 120K likes, 7K bookmarks, Nov 28.
- Vp's crop geometry fits the full-size frame: the face centre is at x ≈ 1090, the chat sits at x 0-500, and the crop x 786-1393 is 608 px wide.
- TG's glitch: the exact decode at 9.58 s is clean and 9.62 s already glitches, as stated.
- The TNN box is ~1220 px wide with two TNN cams, as stated.
- The HUB.md lines cited (492, 518, 585, 965) and README § 12 say what is quoted.

---

## Findings

### 1. (H) Vp breaks the face-cam ≤ ~4 s rule in the default beats of A and B
- **Lines:** 163 (A Vp notes), 260 (B Vp), 335 (§ 6 "His rules" claims it is met). The same reasoning is behind the § 8 alternative at 380-381 ("V on her face only … 5.22 s … carried by her label and a push-in").
- **Evidence:** Vp is 5.03 s of one face, one take, with no cut (`asr/timeline.txt` A 15.81-20.84, B 21.40-26.43). The plan says "her label and a slow push-in carry it". The rule's own file (`memory/feedback-face-cam-max-4s.md`) says:
  - the face is never on screen more than ~4 s "without an overlay or motion graphic";
  - "split any over 4 s with a B shot, card or MG";
  - a slow drift zoom is what he called "very low intensity"; push-ins should be ~10-20 % and land within about a second.
- The name label is the mandatory label every streamer beat carries. It does not split the stretch. The plan's own layout default (line 147) and V's row (line 162, "memory: face cam ≤ ~4 s: met" by the painting cutaway) treat a cutaway as what meets the rule.
- **Fix:** break Vp with a non-face visual of ≥ 1 s:
  - Keep her face for "I did talk to Nick [Eh 30]." (1532.27 → ~1535.0; the gap is 1534.585-1535.085).
  - Cut to a card or B shot over "Of course, he's so chill and cool." (1535.085-1537.107). This could be a card of her 29 Nov stream title, or a still of Nick with no moving lips. Optionally return to her face for "cool.".
  - Alternatively, a real 10-20 % punch-in plus an MG over the second sentence.
  - Then change line 335 to name the cutaway. Apply the same fix to the § 8 "V on her face only" alternative.

### 2. (M) TG's picture is misdescribed and its 9:16 framing is unspecified
- **Lines:** 171 (A TG picture and notes), 263 (B "as A"), 333 (§ 6: "Typical Gamer's cam is a small inset until ~9.0 s").
- **Evidence (exact decodes of `clips/yt/8jdUtLm5oPM.mp4`, 1920x1080):**
  - **From ~9.0 s the cam is not "full height".** At 9.00-9.58 s the cam is an enlarged box at x ≈ 25-1045, y ≈ 230-870 (1020 x 640 px, 59 % of frame height) over the game.
  - **First window (2.88 → 4.563):** the cam is a small top-left inset, ~420 x 270 px in source terms. "COMING UP..." is still burned in at 2.90 and gone by 3.50.
  - **8.475-9.0:** the box is still animating its zoom (motion-blurred game).
  - A builder following line 147 ("Streamer beats: their own cam, full height") would upscale a ~150 x 270 slice ~7x in window 1 and a ~360 x 640 slice 3x in window 2. The join at 4.563 → 8.475 also jumps from the small inset to the zooming box.
- **Fix:** replace "his cam zoomed full height from ~9.0 s" with the measured box: "his cam enlarges to a 1020x640 box at x 25-1045, y 230-870 by ~9.0 s; small ~420x270 inset before".
  - State the 9:16 treatment for each window. For example: game crop on top and his cam box below, or the cam box scaled to 1080 wide over a blurred fill.
  - Say that the 4.563 → 8.475 join is a visible layout jump, or that it is covered by a hard cut.

### 3. (M) Joe's beat in B does not say the Short has burned captions and a mid-beat layout change
- **Lines:** 259 (B Joe row). The same applies to the Jason add-back at 203-210.
- **Evidence (`clips/yt/9oT33G3dUB0.mp4` is 1080x1920; exact decodes, `frames/yt_9oT33G3dUB0_1s.jpg`):**
  - **About 13.3-16.3 s:** the frame is split. Joe's cam fills the top half, and the bottom half is a blurred panel. The clipper's word-by-word captions are burned on the seam ("NOT", "IT'S CRAZY", "A GAME", "PEOPLE", "K*LLING").
  - **Between 16.0 and 17.5 s:** the Short switches to full-frame Joe.
  - The row says only "Joe's own cam" and gives no plate or crop instruction. Our captions would sit on top of the clipper's, and the builder is not told to crop the top half for the first ~3 s.
  - Jason's Short has the same burned captions on his half at 40-43 s (line 206 mentions them only as speaker evidence).
- **Fix:**
  - Add to the Joe row: "the Short burns its own captions on the half-seam 13-16 s and over his chest later: plate or crop them. 13.27-~16.3 is a split (Joe top half, blurred panel below): crop to his half and scale, then the full-frame shot from ~16.3".
  - Add "plate the clipper's captions" to 11b.

### 4. (M) § 1's guarantee about the streamer beats is false for B
- **Lines:** 139-141 (§ 1: "in A and B the lines about his run play before the finale, so none reads as a reaction to it"); also 317-318 (§ 5, B column).
- **Evidence:** § 2 lines 151-153 define the finale as beat 7 onward ("so they play BEFORE the finale … the truck roll or the goodbye").
  - In B, beat 7 ("The Vice City Reaper ends his spree... now.") is the cold open at 0.00-5.64.
  - 10h (his farewell-talk line, VOD 33099.92, "…14 days in a row now") plays at 7.59-11.91.
  - V, Joe and Vp follow at 11.91-26.43.
  - Joe's Short was posted 22.5 min after the Final Day ended (`9oT33G3dUB0.info.json` 1796174662).
  - So in B the streamer beats come after the ending is announced. The rule "nothing implies a streamer reacted to the ENDING" rests only on their words, not on the order § 1 claims.
- **Fix:**
  - Reword § 1 to "in A, the lines about his run play before the finale; in B they follow the cold open (beat 7 and 10h) but come before the roll, and none of their words mentions an ending".
  - Add a B note that this order is the pile-on and reaction-to-the-ending risk Affan should judge.

### 5. (L) The leftover "Used: B" on Nogla's 2 Dec upload
- **Line:** 116 (§ 0a, Nogla row: "**Used: B**").
- **Evidence:** Nogla is not in B's default table (lines 254-264). He is only the B add-back "Nogla, the day after" (line 273). "Used: B" is left over from v0.4, where `Nog` was a B default beat (`SEQUENCE.v0.4.md` line 171).
- **Fix:** change it to "**B add-back only**".

### 6. (L) The edge-move description miscounts the quieter dips
- **Lines:** 32-33 and 386-387 ("13 of the 30 sit 0.09-0.20 s from a quieter dip").
- **Evidence:** `asr/edge_rms.txt` shows 19 of the 30 edges with a quieter dip 0.09-0.20 s away. Six are not flagged MOVE: 1 out +0.17 (1956 → 1320), 4 in −0.15, 7 out2 +0.20, 8b out +0.15, 14 in2 −0.10 and C-Q in −0.15. The 13 that move are the ones whose dip is about half the edge RMS or less.
- **Fix:** write "13 of the 30 sit 0.09-0.20 s from a dip at ≤ ~half the edge's RMS (flag MOVE)".

### 7. (L) B's 10h in-move lands on a word tail and is missing from the close-edge list
- **Line:** 388 ("B's 10h in −0.09").
- **Evidence:** the move puts the in at 33099.83. "plus" ends at 33099.797 (`asr/lv3/w33090.wav.words.json`), so the new in is 0.03 s after a word. It is not in the "≤ 0.06 s of a neighbouring word" list (lines 391-399).
- **Fix:** add "10h in (moved, 33099.83; "plus" ends 33099.80): set by ear" to that list, or keep the in at 33099.92.

### 8. (L) The overlays over Nick's voice do not say what fills the rest of the frame
- **Lines:** 170 (A beat 13: "overlay, not his face" but "the graphic sits in the top two-thirds"); 304 (C beat 12, "as A beat 13").
- **Evidence:** the frame under and below the title stack is not named. If the green-screen face shows below the graphic, A's 12 + 13 is 5.01 s of his face (3.06 + 1.95), against the rule the beat exists to meet.
- **Fix:** name the base, for example "title stack over a dark or blurred fill; his face not visible".

### 9. (L) Subscribe prompts: C treats the overlay differently from A, and two prompts sit outside the bands
- **Lines:** 180 (A: prompt 2 "gone before beat 13's overlay"), 307-308 (C) and 266-269 (B).
- **Evidence:**
  - C's prompt 2 (38.69-41.49) runs over C's beat-12 title-stack overlay from 40.05. A deliberately ends its prompt before the same overlay.
  - B's prompt 1 (52 %) and C's prompt 2 (83 %) are outside README § 12's ~35-45 % / ~70-80 % bands. Both are stated, with Affan's Harry Diana 50 % / 84 % as the precedent, and § 6's "inside the bands" is claimed only for A.
- **Fix:**
  - End C's prompt 2 at 40.05, or state that the overlay is not a low-band graphic and A's gap is optional.
  - Keep the B/C band notes so he sees them.

### 10. (L) The shorter fallbacks give no prompt positions
- **Lines:** 175-176 (TG out → 49.72, then 8d out → 48.36) and 184-187 (no-Valkyrae 44.09 / 46.09 / 50.29).
- **Evidence:**
  - With TG and 8d out, prompt 2 at 40.04 s is 82.8 % of 48.36.
  - In the no-Valkyrae cut, prompt 1's anchor (0.30 s after Vp's label) no longer exists: beat 7 starts at 12.37, and 35-45 % of 44.09 is 15.4-19.8 s.
- **Fix:** one line per fallback giving the prompt times, or "re-place both prompts by README § 12".

### 11. (L) The face-pixel ratio in the Vp row
- **Line:** 163 ("~165 px wide … against ~105 px … so ~1.6× more face pixels").
- **Evidence:** 165 / 105 = 1.57 is the ratio of widths. In pixels (area) it is ~2.5x.
- **Fix:** write "~1.6x the face width (~2.5x the face pixels)".

### 12. (L) "148.8 hours" counts a stream that was partly not GTA 6
- **Lines:** 108-110, 134, 170 (the counter to `148.8 HOURS`), 336.
- **Evidence:** one of the 14 summed streams is "NickEh30 plays GTA 6! (Day 11) And Nex Playground!" (35,328 s, `tw/nick_vods_refresh.txt`). So 148.8 h is stream time across the 14 streams, not GTA 6 time. The on-screen `148.8 HOURS` after "his 14 GTA 6 stream titles" reads as GTA 6 hours.
- **Fix:** label it as live time (for example `148.8 HOURS LIVE`), and say "148.8 hours of streaming" in § 1 and § 6.

### 13. (L) The provenance header leaves out the run behind Vp
- **Lines:** 22-23 (runs "11:25-12:20 PKT for TNN's queue 6, the drama Short and the Vp join").
- **Evidence:** Vp's words now come from `asr/lv3/valkvod1520.wav`, run at 12:16 PKT (`valkvod1520.run.log`). The header does not name that run.
- **Fix:** add "and Valkyrae's own VOD (valkvod1520)".

### 14. (L) B and C give no hold time for the hook card
- **Lines:** 254 (B "Card: …") and 301 (C "Card: …").
- **Evidence:** A gives "held to 2.0 s", "FINAL DAY" coloured and captions from frame 1 (line 158). B and C give none of these.
- **Fix:** add "as A: held to 2.0 s, FINAL DAY coloured, captions from frame 1".

### 15. (L) The podcast add-back "Dated (25 Nov)" has no label, and the date is an upload date
- **Lines:** 233-236.
- **Evidence:** 25 Nov is the IG post time of `DgLWfkYs1KC` (`IG-LOG.md` line 106: 2026-11-25T20:08:15Z), so the line was said on or before 25 Nov. Elsewhere (R6) the plan dates such lines only by the upload. No label text is given for this add-back.
- **Fix:** give the label, for example `VALKYRAE · WINE ABOUT IT`, and if a date is shown, phrase it as posted (`POSTED 25 NOV`), not as when it was said.

---

**Counts: H 1, M 3, L 11.**
