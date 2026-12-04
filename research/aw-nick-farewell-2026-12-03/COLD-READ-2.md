# COLD READ 2: SEQUENCE.md v0.3 (NickEh30 Part 3, "Family Friendly Nick's Final Day")

Reader: independent, files only, nothing heard. 3 Dec 2026. Objective defects only, no taste.
Method: large-v3 `asr/lv3/*.words.json` read word by word for every in/out; the timeline rebuilt from the in/outs; every number
traced to its file; frame sheets looked at (`kai_318016835_1s`, `yt_Qi_Bn9NitAY_1s`, `yt_9oT33G3dUB0_1s`, `vod_31225_2s`,
`vod_31820_4s`, `vod_32210_4s`, `vod_32925-32965_1s`, `full_roll_stack`, `vod_33260-33321_2fps`, `nickCrazy_1s`, `hikers`,
`execMethod_1s`). Silent checks only: WAV samples compared in Python (`wave` module), ffprobe on video streams. No ffmpeg audio
decode, no playback, no network, no GPU.

**Window mapping (settled, read this first).** The six VOD word windows `w31040 / w31225 / w31820 / w32210 / w32880 / w33090` are
**sample-identical slices of `asr/vodtail_30300.wav`** at their nominal second (max abs sample difference 0 over t = 10-15 s
for all six; cross-correlation offset 0.000 s). So **VOD second = window name + file time, with no 0.015 / 0.963 offset.**
The +0.963 s in `asr/align_sections.txt` applies only when a VOD second is mapped into the VIDEO file
`clips/nickvod_2946220229_v31225-31290.mp4` (file t = VOD − 31225.963). v0.3's VOD numbers already follow this rule; see L2.
The reactor windows start at their Short's t = 0 (`jason.wav` 44.559 s = `Qi_Bn9NitAY.mp4` 44.559 s; `yt9oT.wav` 21.037 s =
`9oT33G3dUB0.mp4`; `kai.wav` 30.0; `stats.wav` 56.09; `nickCrazy.wav` 30.0; `joe.wav` 34.27 = `dGlkFgwdCCk`).

---

## HIGH

### H1. Subscribe prompt 1 sits at ~26 % of the Short; README § 12 says ~35-45 %
- **What:** Defaults (A): prompts "at ~12.55 s (cut 6 → 7) and ~33.50 s (cut 8d → 9), on cuts (README § 12)".
- **Evidence:** `presets/youtube-shorts/abundance-wisdom/README.md` § 12, "When": "~35–45 % and ~70–80 % into the Short …
  never on the payoff line … never over a label card".
  - 12.55 / 48.55 = **25.8 %** on the stated timeline; on the rebuilt timeline (M1) the 6 → 7 cut is at 11.81 / 46.82 = 25.2 %.
  - Prompt 2: 33.50 / 48.55 = 69.0 % (rebuilt 32.37 / 46.82 = 69.1 %), at the edge of the window but acceptable.
- **Fix:** move prompt 1 to the **7 → 8a cut** (rebuilt 17.45 s = 37 %; stated 18.20 s = 37 %). The 2.8 s pill then runs over
  "Let's wiggle it…" and ends at ~20.25 s, before the 8b roll (the payoff) starts at 21.31 s. Keep prompt 2 on 8d → 9: it ends
  at ~35.2 s, before beat 10's `ON KAI CENAT'S STREAM` label at 35.50 s. Don't use 9 → 10, which would sit on that label.

---

## MEDIUM

### M1. The timeline slots are not built from the in/outs (A, B, C)
- **A:** every slot is 0.01-0.24 s longer than its source, and no pad is stated. The slots chain with no gaps or overlaps, but
  the total is **48.55 s against 46.82 s** from the in/outs (this counts the 0.6 s pause kept in beat 7; see M2).

| beat | source s | slot s | rebuilt tl |
|---|---|---|---|
| 1 | 1.78 | 1.95 | 0.00-1.78 |
| 2 | 2.58 | 2.75 | 1.78-4.36 |
| 3 | 1.22 | 1.35 | 4.36-5.58 |
| 4 | 3.20 | 3.35 | 5.58-8.78 |
| 6 | 3.03 | 3.15 | 8.78-11.81 |
| 7 | 5.64 (4.28 + 0.6 pause + 0.76) | 5.65 | 11.81-17.45 |
| 8a | 3.86 | 3.95 | 17.45-21.31 |
| 8b | 5.08 | 5.10 | 21.31-26.39 |
| 8c | 4.62 (6.89 − 0.77 − 0.90 − 0.60) | 4.65 | 26.39-31.01 |
| 8d | 1.36 | 1.60 | 31.01-32.37 |
| 9 | 3.13 (0.57 + 2.56) | 3.25 | 32.37-35.50 |
| 10 | 1.78 | 1.85 | 35.50-37.28 |
| 11b | 1.43 | 1.55 | 37.28-38.71 |
| 12 | 3.06 | 3.15 | 38.71-41.77 |
| 13 | 1.95 | 2.05 | 41.77-43.72 |
| 14 | 3.10 (0.26 + 2.84) | 3.20 | 43.72-46.82 |

- **B:** slot vs source: B1 5.65 / 5.64, B2 2.10 / 1.95, B3 4.50 / 4.32, B4 11.05 / 10.92 (Kai 1.78 + Joe 7.71 + Jason 1.43),
  B5 4.10 / 3.92, B6 15.30 / 14.92, B7 6.35 / 6.16. Total **49.05 vs 47.83**.
- **C:**
  - C1 9.10 vs 8.90.
  - **C2 31.75 s** for beats 1, 2, 4, 6, 7, 8a-d. The sources sum to 31.15 s, and A's own slots sum to 32.15 s, so it matches
    neither.
  - **C3 7.55 s** for beats 12 + 14. The sources are 6.16 s (A's slots 6.35 s), so C3 is **1.2-1.4 s too long**.
  - C total 48.40 (stated "~48") vs 46.21 from the sources.
- **Fix:** rebuild all three tl columns from the in/outs (A as above), or state a per-beat pad. Then re-derive "Length ~48.5 s",
  the shortening note and the prompt times (H1).

### M2. Beat 7: the windows contradict the "pause cut to ~0.6 s" note
- **What:** the windows are 32897.20 → 32901.48 + 32904.68 → 32905.44. Those join "spree." (ends 32901.48) straight onto
  "Now." (starts 32904.68) with **0 s** of pause, which makes 5.04 s. The note says "the 3.2 s pause before 'now' is cut to
  ~0.6 s", and the 5.65 s slot (B1 likewise) assumes 0.6 s is kept. Built literally, the cut has no pause; built from the note,
  the windows are wrong.
- **Evidence:** `w32880.wav.words.json`: "spree." 21.48 → VOD 32901.48; "Now." 24.68-25.44 → 32904.68-32905.44.
  `asr/beat_lufs.txt` A7 also measures 32897.20 → 32905.44 as one span, with the 3.2 s pause in it.
- **Fix:** write the kept pause into a window, e.g. 32897.20 → 32902.08 + 32904.68 → 32905.44 (or put the 0.6 s before
  "Now."), and say which side carries the room tone.

### M3. Beat 11b "whose mic": the cited measurement cannot tell speakers apart
- **What:** 11b says Jason's "voice measures unlike Nick's (`asr/lv3/voicecmp.txt`: −0.05 to −0.48 against four Nick spans)".
- **Evidence (`voicecmp.txt`):** Nick's own spans score just as low against each other:
  - Nick farewell vs Nick nickCrazy −0.29; Nick farewell vs Nick meme −0.28.
  - JASON vs Nick farewell is −0.05, closer than Nick is to himself. JOE vs Nick farewell is +0.05.
  - F0: Jason 107 Hz vs Nick farewell 117 Hz.
  - The file does not record which spans were measured, and `tools/` has no script for it.
  - "His mouth moves on these words in the frames" cannot be read from a 1 fps sheet.
- **What the file DOES show:** the clipper's word-by-word captions sit on Jason's half (top) at 40-43 s, "YEAH NAH",
  "PURE EVIL", "NESS", "CHECK ON" (`frames/yt_Qi_Bn9NitAY_1s.jpg` row 5). Nick's clip lines are captioned in the bottom half in
  a different style.
- **Fix:** back the credit with the caption placement, drop the voicecmp claim, and keep "confirm by ear at the build". The
  same weakness applies to the Kai paragraph's −0.51, but that beat is dropped, so it has no effect on the cut.

### M4. Beat 11b: the locator Short's audio under "Somebody check on Nick" is a mix, and no fallback is stated
- **What:** at 40-44 s the Short's lower half replays the start of Nick's clip with its burned caption "SUCK MY D*CK MATE"
  (`frames/yt_Qi_Bn9NitAY_1s.jpg` row 5 bottom, the same caption as at 0-2 s). large-v3 found no words at 0-4.37 s, where
  that caption shows, so ASR silence at 42.93-44.36 does not clear that line from under Jason's words.
- **Effect:**
  - `asr/beat_lufs.txt` J11b (−23.0) and the voicecmp JASON row are measured on this mix.
  - 11b says the build cuts from Jason's own VOD, but that VOD is "not located" (§ 8) and no fallback is written.
- **Fix:** state that 11b is OUT unless Jason's own VOD is found, or that the Short's audio is checked by ear for the NPC line
  first. Never use the Short's audio unchecked.

### M5. Variant B / § 0: Joe Bartolozzi labelled "DURING THE RUN" without a file
- **What:** B4 heads every voice "DURING THE RUN", and § 0 lists Joe's defence under "to him during the run".
- **Evidence:**
  - The Peak Bart Short `9oT33G3dUB0` was published **2 Dec 01:24:22 UTC** (`clips/yt/9oT33G3dUB0.info.json` timestamp
    1796174662; `api/v04_1.json` publishedAt 2026-12-02T01:24:22Z).
  - The Final Day VOD ended **2 Dec 01:01:52 UTC** (epoch 1796139991 + 33,321 s, `tw/vod_2946220229_meta.txt`), 22.5 min
    before that upload.
  - When Joe said it is in no file: his VOD is not located, and `tw/joe_vods.txt` has no dates.
- **Fix:** label it `JOE BARTOLOZZI` only (a date once his VOD is found). In § 0, list it as "said at an unknown time, posted
  2 Dec 01:24 UTC". It does not read as a farewell reaction, but "during the run" is unproven.

### M6. § 0: the xQc description is wrong (verdict OUT stands)
- **What:** "his first 2 minutes are his own GTA / Last of Us rant (9 swear words by count), no line about Nick".
- **Evidence:**
  - `asr/lv3/xqc.wav.lines.txt` 39.24-65.36 and 99.21-120.03 are **Nick's own review audio** played on stream. They carry the
    same words as `asr/thoughts128h.wav.small.en.txt` 17.03-59.94: "now story wise, the Last of us part two is better. However,
    GTA 6 as a whole is probably the best game I've played of all time… Tied with Fortnite… everything just comes together so
    well".
  - xQc's rant (65.66-93.16, "the story was shit… you are a cuck") answers Nick's "Last of Us Part II is better" line. So he is
    reacting to Nick's review (to him finishing the story), without naming him.
  - Swear count: 8 by plain match (fucking ×3, shit ×3, bullshit, fuck), 9 only if "cuck" is counted.
- **Fix:** re-word it as "xQc argues with Nick's own review audio (played on his stream); 8-9 swear words; predates the Final
  Day: OUT".

### M7. § 5 freshness row: Part 1 and Part 2 swapped
- **What:** "neither is in Part 1's `NICK-SEQUENCE.md`; check Part 2's timeline at the build".
- **Evidence:** `research/aw30-gta6/nick/NICK-SEQUENCE.md` line 1: "# NickEh30 Part 2, text sequence v1.5". `HUB.md`
  line 492: "Part 2 (`research/aw30-gta6/nick/NICK-SEQUENCE.md` v1.4)". So Part 2's sequence was the one checked (it has Kai
  "not sourced", line 15), and Part 1 (the 26 Nov Short, 82,785) was not checked.
- **Fix:** swap the labels and check Part 1's timeline for Jason, Kai's stream and the dump-truck bits.

### M8. § 0a: the "Checked" column overstates, and the notes it points to are missing
- **What:** three rows point to "the queue-4 / queue-5 note at the end of § 0a", but that section is empty ("Queue notes:
  (filled in below this line when the pulls land)").
- **Evidence:**
  - Typical Gamer `8jdUtLm5oPM`: 0:00-2:00 pulled (`clips/yt/queue4.log` OK), but **large-v3 aborted**
    (`asr/lv3/run_typgam.log`: "ABORT: commit headroom < 10 GB"). No words file exists.
  - Nogla `2E1eh9IrIKA`: pulled, no transcript in `asr/lv3/`.
  - Nogla & Terroriser `_xI-AkEEhFc`: the chapter "GTA got people mad" is 21:10-30:51 (info.json chapters 1270-1851), but
    `tools/pull_yt_queue5.sh` queues only 21:10-23:10 and 23:10-25:10 (4:00 of 9:41). At this read `_xI-AkEEhFc_s1390.mp4` was
    still a `.part`.
  - This upload was published after the farewell (3 Dec 00:01 UTC). It is the likeliest place a streamer reacts to the end,
    and § 0's "none found" leans on it.
- **Fix:** write "pulled, not transcribed" for Typical Gamer and Nogla, queue 25:10-30:51, and fill in the notes or remove the
  pointers.

---

## LOW

- **L1. § 8's edge list is incomplete.** These word edges also touch the neighbouring word within ≤ 0.06 s (large-v3):
  - beat 2 in ("Because" ends 31258.31);
  - beat 3 in ("Yeah," ends 31281.20);
  - 8a in ("it." ends 32929.04);
  - beat 9 second in ("Twitter" ends 33121.88);
  - beat 9 out ("of" starts 33124.50);
  - beat 10 in ("cuts" ends 33128.64);
  - beat 12 out ("I'm" starts 33145.49);
  - B Joe outs 5.96 ("This" 5.98) and 18.97 ("Like," 18.99);
  - stats out 15.96 ("Civilians" 16.02) and in 22.48 ("crazy." ends 22.46);
  - C1 out 31081.32 ("Alright," 31081.34).

  The header's global envelope snap covers them in principle, but § 8 should list them all.
- **L2. The window mapping is not stated.** Nothing in v0.3 says the w-windows are vodtail slices (VOD = name + t). A reader who
  applies `align_sections.txt` to the words, as my own brief suggested, shifts beats 2-3 by 0.963 s. Add one line (see the top
  of this file).
- **L3. Add-back lengths:**
  - beat 5 is "+3.75 s", but 0.92 + 2.58 = **3.50 s**;
  - Jason's whole line is "+2 s", but 40.16 → 42.93 adds **2.77 s**;
  - "Ladies and gentlemen" +2 s is right (1.96 s).
- **L4. Penthouse add-back, "'wasted' 23":** on `frames/nickCrazy_1s.jpg` the "wasted" text first shows at frame 25. Frame 23
  is the red-tinted pool and frame 24 a B&W pool frame.
- **L5.** Stats Shorts `y4-qNXTuiXI` 7,295 and `TEvampIIpNg` 5,706 are cited "per COLD-READ-1 M5". Both are in
  `api/v02_1.json` (both match): cite the file.
- **L6. Beat 10:**
  - The Kai clip file is not named. It is `../aw30-gta6/nick/clips/kaicenat_318016835.mp4`, on disk.
  - Nick's B&W inset face (kai frames 2-3) stays on screen under his farewell voice, against the layout default ("voice over
    another picture = cam cropped out"). CR1 M1 allowed an inset, so state it as the accepted exception.
- **L7.** `asr/beat_lufs.txt` A9 measures only the second window (33121.90-33124.46). A7: see M2.
- **L8. "PST" in the header and § 0:** this machine's clock is UTC+5 (`clips/yt/2E1eh9IrIKA.info.json` epoch 1796277411 =
  3 Dec 05:56 UTC on a file stamped 10:56 local), so "PST" here is Pakistan time. Write PKT or UTC so it isn't read as Pacific.
- **L9. § 0a misses post-farewell clipper Shorts of streamer reactions in `api/s11_after2dec.json`, while it lists one clipper
  (Joe Bart Files):**
  - YoRico "Lacey couldn't believe How evil NickEh30 is" `ScRw83s2-VI`: 2 Dec 12:10 UTC, 17,016 (`v04_1.json`);
  - Scalp_Clips "Jynxzi Realizes Nick Eh 30 Is Barely Progressing" `P1r1p0evJFk`: 2 Dec 18:30, 23,880;
  - BalrightClips "Jynxzi Caught NickEh30 Dangling A Car" `y-TGg2-j86M`: 2 Dec 03:00.

  The titles name gameplay moments, not the farewell. List them as "checked by title". Also, `tw/clips7d_joebart.txt` is empty
  (0 lines), like xQc and CaseOh, though `clips7d_joe_bartolozzi.txt` covers Joe (197 clips).
- **L10. Face-cam rule:** memory `feedback-face-cam-max-4s` ("ALL his Shorts", ≤ ~4 s of face without an overlay).
  - Beats 12-13-14 are ~8.1 s of full-face green screen (rebuilt 38.71-46.82) with three same-camera jump cuts.
  - No overlay or cutaway is planned, and no head lock is noted (`feedback-head-steady-across-cuts`).
  - Plan one, or state the exception.
- **L11. Variant C:** C1 (31072.42-31081.32) is followed by beat 1 (31066.27), 6 s EARLIER in the same continuous highway
  shot, so the picture rewinds across a same-shot cut. State it, or take beat 1's picture from elsewhere.
- **L12. B4(b) "killing" drawn out 16.55-18.49:** the clipper's word captions show "K*LLING" only at frame 16 and nothing at
  17-18 (`frames/yt_9oT33G3dUB0_1s.jpg`). The 1.94 s may be the alignment stretched over a pause rather than a drawn-out
  vowel. Check it on the envelope before trimming "inside the word".

---

## Checked, no defect found
- **Captions = large-v3, word for word**, for A1-A14, 11b, B3, B4(b), B5, C1 and the add-backs. The only differences are
  spelling fixes: "NickA30" → "Nick Eh 30", "tick tock" → "TikTok", "family-friendly" hyphen.
- **Every in/out lands on the large-v3 word edge it names.** All the "outside the window" notes check out: "Because"
  31258.07-31258.31, "Yeah," 31281.08-31281.20, "quick" to 31833.39, "thing." to 33180.96, "All" 33288.24, "I'm not even
  going to lie" 33145.49-33148.17, and the six "no"s. The 8c pauses (1.12 / 1.60 / 1.00 s) and the 1.22 s pause after
  "And I" match the file.
- **8b:** no words in 32932.92-32938.00 in either ASR (small.en "My god" starts 32941.56). The roll frames
  (`full_roll_stack.jpg`, `vod_32925-32965_1s.jpg`) show no body or blood. The time cut to 8c is 11.42 s, as stated.
- **The outro promo starts between VOD 33289.5 and 33290.0** (`vod_33260-33321_2fps.jpg`, frame 60), after the A14 out at
  33288.22.
- **Beat 10's Kai window 1.0-2.8:** B&W shop frames with no burned caption, viewer count 30,474.
- **Pictures:** beats 2, 4 and 6 sit where stated (`vod_31225_2s`, `vod_31820_4s`, `vod_32210_4s`). B3's buggy ramming at
  `execMethod` ~4 s. The penthouse order is rail 18, fall 19-21, pool 21-22.
- **Numbers that match their files:**
  - YouTube views: 574,543, 27,274, 770,555, 78,086, 57,671, 27,445, 1,149,225 and 688,874 (each Short's `info.json`);
    333,998 (`v04_1`); 70,247 and 50,528 (`v01_2`); 30,140 (`v04_1`); 26,481 (`v01_1`); 20,416 and 26,788 (`v02_1`); 1,471
    (`v03_2`); the dump-truck lane max 1,921 (`v03_1`, "under 2K").
  - IG / X counts (`IG-LOG.md`): 6,334,389 / 101,293, 524,806, 3,205,078, 50,513, 74.3K, 69K, 85.3K, 352.7K, 38.7K, 533, the
    comment likes 1,687 / 61,178 / 841, and the #nickeh30gta6 cutoff 2 Dec 04:29 UTC.
  - HUB lines 492 (75K), 518 (82,785) and 585 (368,639).
  - LUFS values: they match `beat_lufs.txt`.
- **Dates:**
  - Epoch 1796139991 = 1 Dec 15:46:31 UTC.
  - Kai clip 1795542537 = 24 Nov 17:48:57 UTC (`../aw30-gta6/nick/api/tw_kaicenat.txt` line 52).
  - `dGlkFgwdCCk` 1 Dec 02:09 UTC and `YoHV-7HrcfY` 1 Dec 02:40 UTC.
  - Jason's Short 29 Nov 00:36 UTC, which is during the run.
  - Last Nick-titled reactor clip: 29 Nov 17:21 UTC. Jason's list ends 30 Nov 20:21 UTC.
  - 14 GTA 6 streams `v2932380541` → `v2946220229` (`tw/nick_vods_refresh.txt`).
- **Resolutions (ffprobe):** `v31225-31290` 1920x1080 at 60 fps; stats, nickCrazy and execMethod 2560x1440 at 60 fps.
- **Rules:**
  - No drug or self-harm word, and no f-word, in any used window of A or B. Joe's f-word 7.36-7.72 is outside both windows,
    and Jason's "Holy sh-" 38.48-39.34 is outside even the add-back (40.16).
  - The hook card is his own stream title; captions start on frame 1.
  - Time words fit a 3-4 Dec post.
  - The hikers are adults at 1 fps (full-size check owed, add-back only).
  - Face cams are labelled, and Kai's chat and viewer count are blurred.
  - No music bed; two prompts (placement: H1).
  - The title is 5 words / 32 characters; the runner-up is 35 characters.

---

## COLD-READ-1 items in v0.3
| CR1 item | Status |
|---|---|
| H1 A8 arithmetic + jump inside the roll | FIXED (8a-8d, one continuous 8b window, the time cut stated) |
| H2 A total / downstream times | NOT FIXED (partly: the A8 error and prompt 2 are fixed, but the tl column is still not built from the in/outs, +1.73 s; see M1, H1) |
| H3 outs that cut speech | FIXED (A9 33119.25, A5 31898.82, A10 33130.44, B3 33104.24, C1 one window, A14 checked on large-v3); A7 "now" stated OPEN for the envelope |
| H4 B5 stats windows | FIXED (14.20 → 15.96, 22.48 → 24.64) |
| H5 Kai credited without proof | FIXED (Kai's voice dropped, Kai = picture only) |
| H6 § 0 labels and search basis | FIXED (cutoff, title-search caveat, Jason's coverage gap, § 0a list, relabels); new label issues in M5, M6 and M8 |
| M1 A10 Kai window, lip sync, burned text, promo | FIXED (window 1.0-2.8, no burned captions, plates stated); inset-face exception in L6 |
| M2 quoted words vs audio | FIXED |
| M3 B / C timelines | NOT FIXED (B overlap gone; C2 and C3 still wrong; see M1) |
| M4 C1 picture implies a throw; B4(c) "answer" | FIXED |
| M5 gate and comparison claims without files | FIXED (LUFS and alignment files saved, HUB lines cited, header date from the VOD meta); two counts still cited to CR1 (L5) |
| M6 Joe's f-words | FIXED (both listed with times; the beat is not used) |
| L1 burned live captions | FIXED (plate stated) |
| L2 Kai chat and viewer counts | FIXED |
| L3 A2-A3 sheet + alignment | FIXED (`vod_31225_2s.jpg`, `align_sections.txt`) |
| L4 in-points keeping a word tail | FIXED (A3, A4, A14 re-timed); A13 stated OPEN for the envelope snap |
