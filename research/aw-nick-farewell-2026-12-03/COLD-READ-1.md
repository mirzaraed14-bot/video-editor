# COLD READ 1: SEQUENCE.md v0.1 (NickEh30 Part 3, "Family Friendly Nick's Final Day")

Reader: independent, files only, nothing heard (silent `-an` decodes and an RMS envelope only). 3 Dec 2026.
Defects only, no taste. "Word ends" from small.en are padded to the next word's start, so word-level verdicts below
rank an out by its distance from the last word's START (`asr/key_words_small.txt`) plus a silent 50 ms RMS envelope
on `asr/vodtail_30300.wav` (speech-level energy after the out = clipped).

Sheets I added (silent, scratchpad only, not in this folder): VOD 32928-32946 at 4 fps (`v32860-33321.mp4` t 68-86);
VOD 31257-31283 at 1 fps (`v31225-31290.mp4`, which is now on disk; the sequence still says "pull queued").

---

## HIGH

### H1. A8 (payoff): timeline arithmetic broken, and the cut jumps inside the roll
- **What:** three windows = 3.65 + 4.40 + 1.75 = **9.80 s** placed in a **8.00 s** slot (22.95-30.95). 3.65 + 4.40 = 8.05,
  so the slot appears sized without A8c ("It ended just like that."). The same 8.00 s slot is reused in B6 and inside C3.
- **Picture:** the gap 32933.30 → 32938.30 drops the first flip of the roll. 4 fps sheet: the truck goes over the edge
  32932.25-32933.0, tumbles front-up 32933.0-32935.75, is wheels-up 32936.75-32937.75, on its side 32938.0+.
  Window 2 resumes mid-tumble, so the payoff becomes a jump cut inside continuous motion. The sequence's own note
  ("Roll on frames ~32930-32945") contradicts its windows.
- **Fix:** either re-time the tl (A8 = 9.80 s, everything after shifts +1.80 s) or drop A8c; and either keep
  32933.30-32938.30 (one window 32929.65 → 32942.x) or state the jump cut as intended.

### H2. Variant A total and downstream times are wrong
- **What:** per-beat source vs tl: A8 +1.80, A9 −0.50 (0.90 + 2.65 = 3.55 s in a 4.05 s slot), A11 −0.01
  (1.04 in 1.05). Source total = **48.14 s**; the table says 46.85 and the header "~45 s".
- **Knock-on:** subscribe prompt 2 "at ~30.9 s, on a cut" sits on the A8→A9 cut only in the broken timeline;
  after the fix that cut is at 32.75 s.
- **Fix:** recompute the tl column from the in/outs (A8 22.95-32.75, A9 32.75-36.30, A10 36.30-37.85,
  A11 37.85-38.89, A12 38.89-43.04, A13 43.04-44.99, A14 44.99-48.14) and move prompt 2.

### H3. A9a clips "night" (and other outs that cut speech)
- **A9a** out 33118.95: "night" starts 33118.82 (0.13 s before the out); envelope stays at speech level (−22/−21 dB)
  for ~0.15 s after the out, then drops to −51 dB. **Hard defect.** Fix: out ≈ 33119.15-33119.25.
- **A5a** out 31898.55: "normal." starts 31898.29; speech-level energy (−24 dB) runs ~0.2 s past the out, drop at
  ~+0.25 s. Fix: out ≈ 31898.80.
- **A10** out 33130.10: "music" starts 33129.82; energy −20/−21 dB to ~+0.25 s, then −49 dB. Fix: out ≈ 33130.35.
- **B3** out 33104.10: "now" starts 33104.04; energy (−19/−22 dB) runs ~0.1 s past. Fix: out ≈ 33104.20.
- **C1b** out 31076.40: "hotel" starts 31076.33 (0.07 s before the out); energy continuous. Fix: out ≈ 31076.65.
- Unresolved, check at build: **A8b** out 32942.70 ("god" starts 32942.22) and **A7b** (32905.20): loud continuous audio
  (−14 to −18 dB) runs through both outs, so the edge cuts into sound either way. **A14** is probably fine (energy dips
  at the out before "All right" rises at ~+0.15 s), but it is 0.22 s into "amazing" by word start: verify with large-v3.
- The other outs land at a measured drop or inside the stated ±0.3 s band (A1, A2, A4, A6, A8c, A12, A13).

### H4. B5: the "500,000 kills" window misses the quoted words
- **What:** "People on Twitter saying I got 500,000 kills." is given as stats 20.71 → ~23.4. Word times
  (`asr/stats.wav.small.en.json`): "What the heck? Yo, that's crazy" 20.71-22.31, "people" 22.31, "got" 23.53,
  "500,000" 23.75-24.47, "kills" 24.47-24.61. The window plays the wrong words and stops before "got 500,000 kills".
  The first window (14.17 → ~16.0) also runs into the next "civilians" (15.83).
- **Fix:** 14.17 → 15.83 and 22.31 → 24.61 (1.66 + 2.30 = 3.96 s).

### H5. A11: Kai's line is credited to Kai with no mic proof and no word-time file
- **What:** A11 prints **KAI CENAT:** "Nick, what the hell?" while its own note says "whose mic: unverified".
  No transcript of the Kai clip exists in this folder; 24.52-25.56 rests on burned captions only.
  `frames/kai_318016835_1s.jpg` frames 24-26 show "Nick what the / hell / hell". The same caption track also captions
  Nick's own audio inside the TikTok edit ("always family friendly", "to help strangers", frames 13-14), so the
  captions do not identify the speaker.
- **Also:** the clip and its "24 Nov" date live in `../aw30-gta6/`, so neither can be verified from this folder.
- **Fix:** no speaker credit until whose-mic is proven, with a word-time file for 24.52-25.56. Otherwise drop A11.

### H6. Item (6): §0 is honest in its prose, but the labels and the search basis are not
- **§0 cutoff "None after 1 Dec 05:58 UTC is about Nick":** the 05:58 hit is `iron snicker`
  (`tw/clips7d_kaicenat.txt` line 177, a substring match on "snicker"). The last real Nick-titled reactor clip is
  29 Nov 17:21 UTC ("kai cenat reacts to nick getting wild in gta 6"). Title search also misses known reactions:
  `clips7d_lacy.txt` has no Nick title, yet IG-LOG logs Lacy reacting (lacy.himself, 30 Nov).
  **Fix:** say title search cannot support "none found".
- **Coverage gap not disclosed:** `clips7d_jasontheween.txt` ends 30 Nov 20:21 UTC, before the Final Day started.
  §0 names only xQc and CaseOh as unchecked.
- **Post-farewell streamer uploads on file, content unchecked, not listed in §0.** Write these as "published after
  the farewell, content unchecked", not as reactions:
  - Nogla & Terroriser "Nick Eh 30 GTA 6 Drama…" (`_xI-AkEEhFc`, 3 Dec 00:01, 73,924, `api/v04_1.json`);
  - Typical Gamer "I Became Nick Eh 30 in GTA 6..." (`8jdUtLm5oPM`, 2 Dec 18:53, 51,423, `v04_1.json`; pull failed,
    `clips/yt/pull_8jdUtLm5oPM.log`);
  - Nogla "Playing GTA 6 Like Nick Eh 30!" (`2E1eh9IrIKA`, 2 Dec 19:00, 30,140, `v04_1.json`);
  - Joe Bart Files "…Terrible GTA VI Ending" (`kTnh0xZ2oUA`, 2 Dec 12:59, 26,481, `v01_1.json`; pull failed; it may be
    the same reaction as `dGlkFgwdCCk`);
  - YourRage reacting to the "stats of chaos" (IG-LOG, X @yohomieallen_, 3 Dec).
- **Mislabels:**
  - B4(b) is headed "JOE BART on his ENDING", and §5 says "Joe/xQc on his ending: closest to the ask". Joe's first
    words are "I didn't watch Nick A-30's ending" (`asr/joe_dGlkFgwdCCk.wav.small.en.json` 0.00-1.18).
  - Both uploads predate the Final Day: `dGlkFgwdCCk` 1 Dec 02:09 UTC, `YoHV-7HrcfY` 1 Dec 02:40 UTC. The Final Day
    clips were created 1 Dec 21:06-23:49 UTC (`clips/nick_tw_*.info.json`).
  - These clips react to him finishing the STORY, not to him ending the marathon. Relabel them, and drop
    "closest to the ask".
- **Placement in Variant A:** the Kai beat (A10-A11) sits between farewell lines A9 and A12, labelled only
  `KAI CENAT'S STREAM`, in a Short titled "Final Day". That reads as a reaction to the farewell, which §0 promises
  never to imply. **Fix:** add a context label ("DURING THE RUN"; a date only once a file backs it) or move the beat.
- **Verdict on (6):** Variant A, the recommended one, contains no reaction to him ending the marathon, and the
  deliverable's labels overstate what B has.

---

## MEDIUM

### M1. A10: no picture window, and the Kai frames cannot honour "cam cropped"
- **What:** A10 gives Nick's audio in/out but no in/out in the Kai clip.
- **Lip sync:** if A10 is contiguous with A11 (≈23.0-24.5 s), the picture is a full-frame B&W close-up of NICK's face
  (`kai_318016835_1s.jpg` frames 18-26) under Nick's farewell voice. That is a lip-sync risk, and no crop can remove a
  full-frame face.
- **Burned text:** Kai frames 13-17 and 21-26 carry burned-in captions from different audio ("always family friendly",
  "this is kind / of with yo", "Nick what the / hell"). These would sit on screen under Nick's voice-over. Only the TikTok
  watermark is planned to be covered.
- **Promo (item 4):** the meme carries Nick's EH badge (Kai frames 6-9) and the "Code NickEh30" lower third
  (frames 27-29). With no Kai window named, a promo frame can fall inside A10.
- **Fix:** name the Kai window, use frames where Nick's face is an inset or still, and plate the burned captions and
  any promo marks.

### M2. Quoted words that the audio windows do not match
- **A2:** in 31257.90 includes "Because" (31257.96-31258.28), but the caption starts "…I'm gonna". Fix: in ≈ 31258.25.
- **A8a:** the caption has "no" ×5; small.en shows eight (32931.95-32933.25). small.en repetition counts are unreliable,
  so match the caption to the large-v3 count.
- **A9b:** the caption says "I'll just look"; the audio says "I'll just like look" ("like" 33123.20-33123.34).
  Fix: the caption, or cut "like".
- **C1:** the caption starts "When we were…", but the windows skip "when" (31074.01-31074.79). Fix: one window
  31072.05 → 31076.65.
- **C2:** in 31078.30 plays "just" (31078.35), which the caption omits. Fix: in ≈ 31078.47.
- **B4(b) Joe:** the quote drops "like" twice ("Nick A-30's, like, relationship", "He never, like, cared").
- **A-swap description:** the order is reversed against the burned captions in `frames/nickCrazy_1s.jpg`.
  The real order is "I gotta see" (8 s) → "in the wrong direction, Screw it" (9-10 s) → "I'm doing it" (11 s) →
  "It's not throwing" (13-14 s).

### M3. Variant B and C timelines do not add up
- **B4 vs B5:** B4 runs 12.30-21.80 and B5 starts at 20.50, a 1.30 s overlap.
- **B4 content:** (a) 2.59 + (b) ~4.5 + (c) 6.52 (26.80-33.32; 2.92 if trimmed to "You know what?…") is at least
  10.0 s, in a 9.50 s slot.
- **B3:** 4.45 in 4.50. **B6:** 9.80 in 8.00 (H1).
- **C1:** 1.95 + 1.65 = 3.60 in a 4.30 slot.
- **C3:** a 23.8 s slot for A1-A8, which runs 32.75 s (29.35 without A5).
- **C total:** about 45-48.5 s against "~42".
- **Fix:** rebuild both tl columns from the in/outs.

### M4. Pictures or labels that imply what the files do not show
- **C1:** "when we were throwing bodies off the top of the hotel" plays over `nickCrazy`, where the throw fails
  ("It's not throwing", 13-14 s) and Jason goes over the rail himself (17-22 s). That implies a throw that is not shown.
  §2 itself says "say only what is seen".
- **B4(c):** labelled "Nick's answer". It is an insert from Nick's own earlier stream that the clipper placed, not a
  response to Joe. **Fix:** label it as his own stream line, with no answer framing.

### M5. Gate and comparison claims contradicted by, or missing from, the files
- **§5 "B … plus the stats (fresh)":** contradicted by the files:
  - `VawK_eTTaZA` "Family Friendly Nick's Final GTA 6 Stats" 20,543 (`v04_1.json`);
  - `hh7xI5M4aB4` "…Killed 523 Civilians" 27,083 (`v04_1.json`);
  - `y4-qNXTuiXI` "Twitter said 500,000… REAL GTA 6 stats" 7,295 (`v02_1.json`);
  - `TEvampIIpNg` 5,706 (`v02_1.json`);
  - X @Kick_Champ stats card, 50,513 views (IG-LOG).
- **Source quality row:** "LUFS by window: A1 −18.4 … Joe −23.7" has no measurement file in the folder. The section
  alignment "−0.015 s on all four" has no saved output from `tools/align_sections.py`. "The Twitch max for this VOD" is
  unbacked; ffprobe confirms 1080p60 only.
- **Prediction anchors:** Part 1 82,785 ("the hub's 30 Nov count", no path), Part 2 lock 75K, and "Saying Goodbye To
  GTA 5" 368,639 have no named file in this folder. Only 333,998 (`api/v04_1.json`) and 6.3M (IG-LOG) are backed.
- **Header date:** "1 Dec 2026" is cited to `tw/nick_vods.txt`, whose date fields are `NA`. It is backed instead by the
  `clips/nick_tw_*.info.json` upload_date 20261201. The VOD start "15:46:31 UTC" that "VOD ~19177" and "5:20 into the
  stream" depend on is in no file.
- **Fix:** name a file for each number, or cut it.

### M6. Censoring: Joe's source span has two f-words, and the transcript shows neither
- **What:** burned captions in `frames/yt_dGlkFgwdCCk_1s.jpg` show "FUCKING" at frame 6 and "FU*K" at frame 11.
  small.en reads "such a bad relationship" and "take them off", so the transcript cannot serve as the censor check.
- The second f-word falls in the span the quote's ellipsis already trims (~9.9-11.9 s). The note "carries an f-word"
  under-counts the source.
- **Fix:** censor check from the captions or the audio, with both noted.

---

## LOW

- **L1.** `nickCrazy` and `ggGranny` (B3, C1, A-swap) carry burned-in live captions ("Yes Yes I" … "We did it", "I can't
  believe we just did that"). They are not mentioned and would clash with ours: plate them.
- **L2.** The Kai frames show Kai's chat and viewer counts (30,474 / 31,473). The memory rule says to blur chat and
  viewer counts (the face cam stays labelled). The sequence covers only the TikTok watermark.
- **L3.** A2-A3: there is no contact sheet in `frames/`, and "pull queued" is stale. My silent sheet (VOD 31257-31283)
  shows the dump truck on a mountain road with his cam, which matches. That section was not run through
  `align_sections.py`.
- **L4.** In-points that keep the tail of the previous word: A3 "Yeah," (to 31281.18), A4 "quick" (to 31833.42),
  A13 "thing" (to 33180.94), A14 "And" (to 33285.00). Small, but all are audible fragments: trim 0.05-0.1 s later.

## Checked, no defect found
- Promo frames: the outro promo starts at 33290 (2 fps sheet), after the A14 out at 33288.10. The green-screen windows
  (33118-33288) carry no overlay. The game beats' "Code NickEh30" and EH badge are already flagged "plate or crop".
- Pictures match the sheets for A1, A4, A5 (adult hikers), A6 (very dark at 32306), A7, A9, A12-A14.
- Title: 5 words, 32 characters, no "ends" or "retires" claim. "Final Day" is his stream title.
- Hook: the card is one line with "FINAL DAY" coloured, and captions start on frame 1.
- "Vice City Reaper": A7's phrase is his own words (32897.32-32898.64), and no card or title uses it. The
  `api/s07_reaper.json` titles that credit Jynxzi are clip-channel titles, so "who coined it is unverified" stands.
- His own words back "ends = the marathon" (33040-33063) and "over, for now" (32963-32978).
- No drug or self-harm words in A. No time word clashes with a 3-4 Dec post.
- 523 is backed by `frames/stats_26s_combat.png`. The 333,998, 769,093, 27,228, 35,198, 57,601 and 573,871 views, and
  the IG/X counts, match their files.
