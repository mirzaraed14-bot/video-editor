# COLD READ 3: SEQUENCE.md v0.5 (NickEh30 Part 3, "Family Friendly Nick's Final Day")

Reader: independent, files only, nothing heard. 3 Dec 2026. Objective defects only, no taste.
Method: `python -I tools/timeline.py` re-run and diffed against `asr/timeline.txt`; large-v3 `asr/lv3/*.words.json` read word by
word at every new edge; 20 ms / 50 ms RMS envelopes of the 16 kHz WAVs in Python (`wave` + numpy); frames decoded silently from
`clips/yt/_xI-AkEEhFc_s1390/1510/1630.mp4` with `ffmpeg -an` at exact times (106.5-114.0 in `_s1630`, 112.5-119.95 in `_s1390`,
0.0-30.4 in `_s1510`, plus 10 fps and 20 fps mouth crops at 109.5-112.5 in `_s1630`); loudness with `ebur128 -f null`. Frame sheets
in `frames/` viewed. No playback, no ASR run, no GPU, no network.

---

## HIGH

### H1. ART: "TERRORISER" is not supported by the frames, and the frame evidence the doc cites is wrong
- **What (A ART row, B ART row, § 0 line 58, § 5, § 6 Judgment, Queue 6 note):** "TNN's edit cuts to the white-headphones cam
  alone at 108.850 and holds it to 112.033 ... so this is Terroriser"; picture plan "BOTTOM = Terroriser's own cam ... alone in
  frame from TNN's cut at 108.850"; Queue 6 note "from 112 the next clip".
- **Evidence:**
  - Exact-time decodes of `clips/yt/_xI-AkEEhFc_s1630.mp4`: 106.5-107.0 the X post; 107.5-108.8 the **glasses-and-beard cam
    (Nogla) alone**; **108.9 → 112.0 the two-cam SPLIT (Nogla left, white headphones right)**; 112.05-113.0 the white-headphones cam
    alone; 114.0 the next clip (club scene). The scene cuts at 108.850 and 112.033 are real, but the shot between them is the
    split, not Terroriser alone.
  - The cited sheet says the same: `frames/yt_xI-AkEEhFc_s1630_100-116_1fps.jpg` row 2 (frames 108-115) = 108 Nogla alone,
    **109, 110, 111 split**, 112-113 white headphones alone, 114-115 the club clip. The doc's "frames 110-113" misreads it.
  - "His arc is insane." = 110.189-112.092 (`asr/lv3/nogterr1630.wav.words.json`): every word falls inside the split.
  - Mouth crops at 20 fps, 110.00-112.00: both men are smiling with lips apart throughout; no articulation clearly tracks
    "His / arc / is / insane" on either face.
  - A silent pitch estimate does not separate them either: Nogla 167 Hz (solo "pivot" 107.16-108.95) and 208 Hz (`_s1510`
    solo 26.54-28.47), Terroriser 162 Hz (solo 112.15-113.96), the ART line 157 Hz.
  - The editing pattern points the other way for the next line only: TNN's cut to Terroriser alone (112.033) is for "Now here's
    a real f*cking gamer." (112.152), and the cut to Nogla alone (~107.1-108.85) is for "What a f*cking awesome pivot.".
- **Effect:** a named label on a real person may be wrong in both A and B, and if Nogla says it, the planned Terroriser crop
  puts one man's face under the other man's voice (the doc's own rule: "voice over another picture = cam cropped out").
  "the bottom holds Terroriser's last frame for 0.07 s" is also wrong: the last frame before 112.033 is the split.
- **Fix:** rewrite the who-says-it with the evidence above (split 108.850-112.033). Until the build has matched the voice against
  the two solo references (Nogla 107.16-108.95 on his solo shot; Terroriser 112.152-113.955 on his solo shot), either label the
  beat `NOGLA & TERRORISER` over the split (both cams, as TNN framed it), or keep ART out of the default. Drop the bold
  "Terroriser" in § 0, § 5 and § 6 until then. In the Queue 6 note write "112.03-~113.9 Terroriser alone ('Now here's a real
  f*cking gamer.'), the next clip from ~114".

---

## MEDIUM

### M1. Vp: both word edges clip speech, by more than the ±0.05 s envelope snap
- **In 116.518 (`_s1390`):** 20 ms RMS 116.30 = 80 / 116.32 = 37 (room floor), then **116.36 = 726, 116.38 = 4535,
  116.40-116.50 = 4281-5460**, dip 116.62 = 366, then "did" from 116.66.
  - large-v3 puts "i" at 116.518-116.618, on the tail of the burst, so the in lands mid-burst (116.52 = 3115).
  - Measured, not heard: the burst is most likely the "I" (ASR places "i" on its tail, and "did" follows the dip). The build
    confirms that, then moves the in to ≈ 116.33 (−0.19 s).
- **Out 1.112 (`_s1510`):** 1.11 = 6880, 1.13 = 5514, 1.15 = 4170, 1.17 = 1688, 1.19 = 1146, 1.21 = 1028, 1.23 = 624,
  **1.25 = 240, 1.27 = 117**; the next speech starts 1.40 ("I just"). The aligned "I" (1.132-1.152) sits inside the tail of
  "cool". Fix: out ≈ 1.27 (+0.16 s).
- **Knock-on:** Vp 3.44 → ~3.79 s; A 53.40 → ~53.75 s, B 51.39 → ~51.74 s. Update `tools/timeline.py` (WVP), re-run it, and
  re-derive every tl after Vp, the prompts, the shorter-cut numbers and the no-Valkyrae fallback.

### M2. Vp: the "1.41 s pause" after "he's" is not a pause
- **What:** "the 1.41 s pause after 'he's' (ends 118.643; 'so' starts 120.051) is cut to 0.25 s of room tone".
- **Evidence:** the kept 0.25 s is real room tone (118.69-119.03: 263 → 19). But **119.05-119.95 carries speech-level sound**:
  50 ms RMS 119.05 = 2543, 119.10 = 6580, 119.35 = 7411, 119.40 = 7717, 119.55 = 6585, 119.85 = 4028, 119.90 = 5644 (her speech
  median in `_s1510` 0-12 s = 3221; floor ≈ 23). No ASR run transcribed it: the `_s1390` run's last word is "he's" (118.643),
  and the `_s1510` run starts at "so" (0.051). `_s1510` 0.00-0.05 is ~850, not floor, so the "so" in lands right after that sound.
  Frames 119.5 and 119.95 show her smiling: it may be laughter, or words that fell at the end of one ASR file and the start of
  the next.
- **Effect:** § 0's quote "Of course he's so chill and cool" and the Vp caption assume nothing is said there.
- **Join check (no defect):** the two section WAVs do not overlap (the first 0.5 s of `_s1510` has no match in the last 4 s of
  `_s1390`, best normalised correlation 0.26), and the levels meet at the seam (871 / 841). That is consistent with
  "`_s1510` t = `_s1390` t − 120.0", but it is not a sample-exact proof.
- **Fix:** run large-v3 (or hear it at the build) on one joined window, `_s1390` 115-120 + `_s1510` 0-3. Quote any words found;
  if it is laughter, say "her laugh is cut" in the Vp row.

### M3. §§ 1 and 2 say every streamer beat plays before the finale; Typical Gamer plays after the farewell
- **What:** § 1 (line 112): "in A and B their beats play before the finale, so none reads as a reaction to it"; § 2 Defaults
  (line 153): "and the streamer beats play before the finale". Line 122 itself counts TG as a streamer beat.
- **Evidence:** A: TG 47.32-50.09, after beat 12 "What a run..." (42.31) and beat 13. B: TG 45.31-48.08, straight after
  beat 12 (42.25-45.31). § 5 is right ("all before the finale except Typical Gamer"), so the doc contradicts itself.
- **Also:** "The day after he ended it, a 16.4M-subscriber YouTuber renamed himself after him" (A TG row) and "the next day a
  16.4M-subscriber YouTuber was playing GTA 6 as him" (§ 1). The files date the upload only (2 Dec 18:53:45 UTC,
  `clips/yt/8jdUtLm5oPM.info.json`), not when he played it. The description ("free roam (no spoilers)") does not mention the
  farewell. Straight after "What a run", the beat can read as a response to the ending.
- **Fix:** write "every streamer beat except TG plays before the finale; TG is the day-after epilogue, labelled with its upload
  date". Re-word the TG note to "uploaded the day after he ended it" and § 1 to "the next day a 16.4M-subscriber YouTuber posted
  a video playing GTA 6 as him".

### M4. "During the run" is unproven for Vp and for TNN's own lines (ART, Nogla-on-TNN)
- **What:** § 0 lists Vp, the painting reaction and Nogla's TNN line under "to him **during the run**". § 0 says "Later on her
  stream". § 1 says "a fan painted his 'signature move' in oil (120K likes), and then Valkyrae talked to him". § 2 says "every
  streamer line was said during the run or the day after".
- **Evidence:**
  - The Vp row says it itself: "no file dates it".
  - The only bound is TNN's upload, 3 Dec 00:01:47 UTC (`clips/yt/_xI-AkEEhFc.info.json` timestamp 1796256107). That is
    **23.0 h after the Final Day ended** (2 Dec 01:01:52 UTC, CR2 M5). So Vp, "His arc is insane." and Nogla's "loving this sh*t"
    may all have been recorded after the farewell.
  - V and Vp come from different streams (V: hair down, white top, `frames/yt_xI-AkEEhFc_s1390_14-32_1fps.jpg`; Vp: NY cap,
    black top). No file orders them, so "Later" is unproven. The painting is dated (28 Nov), but "and then" after it is not.
  - This is the same class of defect as CR2 M5 (Joe).
- **Effect on the cut:** none on screen (no card dates them, and they play before the finale). The defect is in the text.
- **Fix:** list them under "said at an unknown time, before 3 Dec 00:01 UTC (TNN's upload)". Drop "Later" and "and then" in §§ 0,
  1 and 6. In § 2, "during the run or the day after" holds only as "before TNN's upload, ~23 h after the farewell".

### M5. G4 / § 7: "drama Shorts ≤ 26K" is contradicted by the folder's own API files
- **What:** § 6 G4: "The Valkyrae drama: ... drama Shorts ≤ 26K (`../aw30-gta6/PITCH.md` § 6)". The doc quotes its source
  correctly (`../aw30-gta6/PITCH.md` line 130: "the drama Shorts themselves are ≤ 26K", written 30 Nov from that pitch's own
  search), but the source is outrun by newer data. § 7 says only that the drama "was covered 25-30 Nov".
- **Evidence:**
  - `api/v05_1.json`: `1avoQNOJLf4`, Tamir's Verse, "She Called Out Nick Eh 30… It BACKFIRED?!?", **1,501,818 views**, 57 s,
    29 Nov 16:56 UTC.
  - Its words (`asr/lv3/yt1avo.wav.words.json`): "this streamer is going viral because she just tried to call out Nick A30 ... we
    all know Valkyrie ... on her podcast with Cutie Cinderella...".
  - A silent frame sheet of `clips/yt/1avoQNOJLf4_full.mp4` shows Valkyrae at ~8 s, captioned "VALKYRAE", in the same white-top
    stream look as beat V, and the B&W Nick meme at ~36 s.
  - The same search (`api/s13_valkyrae.json`) also returns `GX8TVCHzABM` "Nick Eh 30 is EVIL 😭😭", 3,503,037 views
    (`v05_1.json`; content not checked).
  - These files are stamped 11:39-11:44, after SEQUENCE.md (11:38:53), so v0.5 could not cite them.
- **Fix:** set G4 to ENTRY TAX for the Valkyrae beats (a 1.5M narrator Short covers the call-out). Check whether `1avoQNOJLf4`
  uses the V clip itself (its 8 s frame is her white-top stream). Add it to § 6 Proof and to § 7's "Why not higher".

---

## LOW

- **L1. ART's pre-roll and out:**
  - "carries 0.59 s of room tone before 'His'": 109.85-110.00 is a speech-level burst (50 ms RMS 4078 / 7378 / 6945; pitch ≈
    222 Hz; what it is and who makes it are unknown).
  - The in (109.60) is 0.02 s after another loud burst ends (109.56 = 5494, 109.58 = 2865, 109.60 = 972).
  - Out 112.10: the onset of "Now" is already rising there (112.08 = 1376, 112.10 = 3932, 112.12 = 5991); the dip is at
    112.04-112.06 (983-1021).
  - Fix: in ≈ 110.06 (ART 2.04 s, −0.46) or state that the burst is kept; out ≈ 112.06.
- **L2.** ART "Loudness −15.2 LUFS" is not in `asr/beat_lufs.txt` (26 lines, no ART row), though § 6 says these values are "the
  bottom of `asr/beat_lufs.txt`". A silent `ebur128` on `_s1630` 109.60 +2.50 gives −15.2, so the number is right: add the row.
  Nogla-on-TNN (`_s1510` 26.544 +3.861) measures −13.4 LUFS; it is not stated.
- **L3. Other edges the ±0.05 s snap cannot reach:**
  - Vp add-back in 3.595 (onset 3.52: 3.50 = 19 → 3.52 = 1688 → 3.54 = 5066): in ≈ 3.50, so +6.50 s, not +6.41.
  - Nogla-on-TNN in 26.544 (dip 26.44-26.48, onset 26.50): in ≈ 26.47.
  - Nogla-on-TNN out 30.405 sits in unbroken speech (30.37-30.51 all 4768-6776; "And" 30.425). The next dip is ~30.62, after
    "And he's". It is a hard cut either way: say so.
  - TG out 9.635: the energy runs to ~9.72 (9.70 = 5212, 9.71 = 3273, 9.75 = 1351). His video has a bed under the voice
    (~1300-2500 between words), so the tail may not be voice: the build checks by ear.
  - TG's picture in the teaser locator: exact decodes of `clips/yt/8jdUtLm5oPM.mp4` show his own glitch transition starting at
    ~9.6 (9.6 slight, 9.65 / 9.7 heavy). His cam is still the small inset, zooming, at 8.4-8.5, and full height only by 9.0
    (the row says "from ~8.5 s"). So in the teaser, the out cannot clear both the audio tail and the glitch: one more reason
    to take TG from his full video, as the row already plans.
  - TG in 2.952: the onset is at 2.87-2.91, so in ≈ 2.88.
  - TG and the podcast line came in with v0.4, which no cold read covered. The podcast in/out (27.875 / 30.936) and Nogla's
    day-after in/out (12.301 / 16.704) are clean.
- **L4. § 8's edge list misses two ≤ 0.06 s edges:** Nogla-on-TNN out 30.405 ("And" 30.425, 0.020 s) and B's Nogla add-back
  out 16.704 ("I'm" 16.744, 0.040 s).
- **L5.** The Vp add-back (whole peace line) makes 9.85 s of one face (3.44 + 6.41) with a second same-camera jump cut
  (1.112 → 3.595). The row only says "her face throughout". State the face-cam ≤ ~4 s handling (an overlay or a cutaway) and a
  head lock on the second cut.
- **L6.** Prompt 1 starts on the exact frame Vp's `VALKYRAE` label ends (A 21.75, B 27.33). The pill sits in the label band
  (README § 12 "Where": centre y1392, "the label band"). If the label's rise-out runs past the cut, they overlap. Either end the
  label's exit before the cut, or start the pill ~0.3 s later (A 22.05 = 41.3 %).
- **L7.** § 6 Proof: "Typical Gamer's video 53,157 in ~16 h". The count was read **10.98 h** after upload
  (`8jdUtLm5oPM.info.json`: epoch 1796277155 vs timestamp 1796237625). Write "~11 h".
- **L8.** No-Valkyrae fallback: beat 10's slot is not stated. v0.4 had it "after 9", but beat 9 is now an add-back. Name the slot.
- **L9.** B's default 10h montage takes the penthouse fall from `nick_tw_nickCrazy` 18-23. That range includes the pool frames
  (21-23; a red-tinted body at 23, A's add-back note). § 8 owes the gore check "only if those add-backs are used", but B uses those
  frames by default. Either take the 1.4 s from 18-20.9 (over the rail and the fall), or owe the check for B.
- **L10.** Header line 11: "run 3 Dec 10:25-11:10 PKT". The queue-6 word files are stamped 11:25 / 11:30 / 11:31
  (`nogterr1510/1630/1750.wav.words.json`). Only lines 5-6 say so: widen the range.
- **L11.** Painting freshness: `api/s12_painting.json` (11:39, after v0.5) has two more hits.
  - `7dpTOpIsAi0` "Oil paintings of GTA 6 by Logan Cayde McDonnell (2026) #nickeh30" (76 views, 13 s, `v05_1.json`).
  - Its top hit is `uyeY7F5D-Ys` "Nick Eh 30 situation is crazy 💀", 240,015 views, 16 s, 28 Nov (content not checked).
  - G4's "in `api/` one 38 s Short tags it" is now incomplete. Check `uyeY7F5D-Ys`'s picture for the painting.
- **L12.** V and Vp say "alone in frame". TNN's two inset cams sit beside her box the whole time: Nogla bottom-left, Terroriser
  top-right (decodes 113.3-119.95 and `_s1510` 0.0-14.5). They do not overlap the box, so a crop to the box is clean. Write "alone
  in her box (crop to it)". "Mouth moving" cannot be read at 1 fps (CR2 M3), but the label holds without it (see Checked).

---

## Checked, no defect found

- **Timelines:** `python -I tools/timeline.py` re-run is byte-identical to `asr/timeline.txt`.
  - Every tl range in A (16 rows), B (11 rows) and C (5 rows) equals it.
  - Every in/out in the tables equals the `timeline.py` windows, including Vp `_s1390` 116.518 → 118.893 + `_s1510` 0.051 →
    1.112 = (120.051, 121.112), and Joe's held "killing".
  - Totals: 53.40 / 51.39 / 46.42.
  - Shorter cut: 50.63, then 49.27.
  - No-Valkyrae fallback: 53.40 − 5.22 − 3.44 + 1.78 = 46.52, then +4.20 = 50.72.
  - Add-backs: 11b 1.43, Jason's whole line 4.20, beat 9 3.27 (9 + 12 = 6.33), Vp line 6.41 (from the ASR edges; see L3),
    beat 3 1.22, beat 5 3.50, beat 10 1.78, "Ladies and gentlemen" 1.96, podcast 3.06 (−2.16), Nogla day-after 4.40, Nogla on
    TNN 3.86.
- **Quoted words = large-v3** (spelling fixes only), and no window holds an unquoted ASR word:
  - V; ART ("His arc is insane."); Vp; the Vp add-back; Nogla on TNN; TG; Nogla day-after; the podcast line.
  - ART neighbours: "Oh my god. Dude." 103.016-104.799, "That's horrific." 105.600-106.943, "What a f*cking awesome pivot."
    107.163-108.946, "Dude." ends 109.307, "Now" 112.152.
  - Vp: "he's" ends 118.643, "so" 120.051 (gap 1.408), 0.25 s kept, "cool" 1.112, "I" 1.132.
  - Nogla on TNN: "him." 26.524, "And" 30.425.
- **Who says it, where supported:**
  - Vp = Valkyrae:
    - Her stream box is the main picture from `_s1390` 113.3 through 119.95 and `_s1510` 0.0-14.5. TNN's small insets sit beside
      it, and TNN's split is at 113.0 and from 15.0.
    - What separates this from ART (where two people share the picture) is TNN's own paraphrase straight after, `_s1510`
      17.44-22.86: "So now she's like, he talked to him because she was worried how he was affected by the clips." Then
      22.94-26.52: "I feel like she was affected by the clips and that's why she went to him". Those match her words ("I was
      worried that he was gonna be affected by the clips"), and "she" names a woman.
    - Supported.
  - Nogla = the glasses-and-beard cam: the same lit room, ladder shelf and crosses as his own video
    (`frames/yt_2E1eh9IrIKA_0-18_1fps.jpg`).
  - Nogla-on-TNN: Nogla alone 26.5-28.0 (decodes; `yt_xI-AkEEhFc_s1510_24-32_2fps.jpg` agrees) under "Nick Eh 30's loving this
    sh*t, bro." (26.544-28.465); then the split, with his mouth open, under the second sentence (0.02 s later). Supported.
  - "What a f*cking awesome pivot." is on Nogla's solo shot.
- **The painting:** `frames/yt_xI-AkEEhFc_s1630_104p5_post.png` shows Cayde.wav @caydeplanet, Nov 28, 2026, 1M views, 6.8K, 120K,
  7K, as quoted. `2MHFnAnj_Es` 18,590 tags "Cayde.wav oil painting" (`api/v01_2.json`). IG `DgTAYubpKYG` is in `IG-LOG.md`
  (28 Nov). There are 0 hits for "cayde" / "oil painting" in the Part 1 and Part 2 folders: both
  `../../projects/nickeh30-family-friendly-gta6/` and `../aw30-gta6/nick/` exist, and grep exits 1.
- **Subscribe prompts (README § 12 line 307):**
  - A: 41 % / 77 %, inside the bands. Prompt 1 is over unlabelled beat 7; prompt 2 runs from the end of 8c, ends 43.75 (before
    13's overlay at 45.37), and is not in the last 3 s.
  - B: 53 % (the stated exception; README's Harry Diana 21 s / 35 s = ~50 % / ~84 % matches the doc). Prompt 1 is gone before
    the tip at 30.52 (27.33 + 32932.25 − 32929.06). B's 80 % prompt ends 43.69, before the TG label at 45.31.
  - C: 35 % / 83 %.
  - Nothing is in a 0-5 s hook.
- **Rules:**
  - No f-word in ART, Vp or Nogla-on-TNN: "fucking" 107.624 and 113.194 are outside.
  - "sh*t" is captioned with the asterisk in V and Nogla-on-TNN.
  - Face cams: Vp 3.44 s with a head lock on its jump cut; ART's cam is 2.50 s; V's 5.22 s exception is stated.
  - No chat or viewer count in the V, Vp, ART or TG frames. TG checked on `frames/yt_8jdUtLm5oPM_0-12_2fps.jpg`: game HUD
    and minimap only.
  - No minors in the new beats.
  - Time words fit a 3-4 Dec post.
- **Loudness** V −15.4, Vp −15.5 / −14.4 (re-measured: same), TG, Nog and VPod match `asr/beat_lufs.txt`.
- **Numbers:** TG 53,157 and 16,400,000; Nogla 31,006 and 7,420,000 (info.json); TNN 70,247 (`api/v01_2.json`, publishedAt
  2026-12-03T00:01:47Z). The TNN sections are each 120 s, starting at 0 (ffprobe).
- **No stale references:**
  - none of 52.16, 51.29, "PST", "one of them says" or "voicecmp";
  - beat 9 and 11b appear only as add-backs, and Jason only as an add-back or in the fallback;
  - the prompts are at the v0.5 times.

---

## COLD-READ-2 items in v0.5
| CR2 item | Status |
|---|---|
| H1 prompt 1 at ~26 % | HOLDS (A 41 %; B 53 %, a stated exception; C 35 %); new: L6 |
| M1 tl not built from the in/outs | HOLDS (computed by `tools/timeline.py`, re-run identical); Vp edges change it again (M1 here) |
| M2 beat 7 pause not in the windows | HOLDS (32897.20 → 32902.08 keeps 0.60 s after "spree." 32901.48) |
| M3 voicecmp as speaker proof | HOLDS (0 "voicecmp" in v0.5; 11b credited from caption placement) |
| M4 11b audio under Jason | HOLDS (condition stated; 11b is now an add-back) |
| M5 Joe "during the run" | HOLDS for Joe (no date, "said at an unknown time"); the same defect is now on Vp / TNN (M4 here) |
| M6 xQc description | HOLDS (Nick's review audio, 8 swear words by plain match, 9 with "cuck", OUT) |
| M7 Part 1 / Part 2 swapped | HOLDS (Part 1 = BRIEF.md, Part 2 = NICK-SEQUENCE.md v1.5) |
| M8 § 0a pointers / transcripts | HOLDS (typgam and nogla words files exist, 104 / 324 words; queue 6 pulled and noted) |
| L1 § 8 edge list | HOLDS for the listed edges; two new omissions (L4 here) |
| L2 window mapping | HOLDS (header lines 15-19) |
| L3 add-back lengths | HOLDS (beat 5 3.50, Jason 4.20, "Ladies" 1.96) |
| L4 "wasted" frame | HOLDS ("from 25") |
| L5 stats Shorts file | HOLDS (`api/v02_1.json`) |
| L6 Kai clip named + inset exception | HOLDS |
| L7 A9 / A7 LUFS spans | HOLDS (stated in § 6) |
| L8 "PST" | HOLDS (PKT throughout) |
| L9 clipper Shorts + empty joebart list | HOLDS |
| L10 12-13-14 face run | HOLDS (13 is an overlay) |
| L11 C picture rewind | HOLDS (C1 is voice over the truck climbing) |
| L12 Joe "killing" | HOLDS (envelope check stated) |

---

**Counts: H 1, M 5, L 12.** The one that changes the cut is H1: ART's speaker is unconfirmed (split screen). The ones that change
the numbers: M1 (Vp edges, +0.35 s), M2 (unknown audio inside Vp's cut), L1 / L3 (smaller edge moves). M5 changes G4.

---

## Re-read of v0.6

Scope: whether each COLD-READ-3 fix landed in v0.6 and whether it added a new defect. Done silently: frames and `-an` / `-f null`
loudness only, no ASR.

**What landed and checks out**
- **H1** landed. ART is labelled `NOGLA & TERRORISER`, the bottom is TNN's split, and the window is 110.06 → 112.06.
- **M1 + M2** landed. Vp is one window, `_s1390` 116.33 → `_s1510` 1.27 = 4.94 s.
  - `vpjoin_115.wav` is `_s1390` 115-120 plus `_s1510` 0-3. Correlation at lag 0 is 1.0, so the +115 s offset and the audio seam at 120.0 are exact. This proves the audio join only, not the picture join across the two section files.
  - "Of course, he's" sits at 119.14-120.04. Both Vp edges sit on the room floor.
- **M3** landed in the TG row: in 2.88, the label is `TYPICAL GAMER · POSTED 2 DEC`, and the zoom is from ~9.0 s. Leftovers are R4, R5 and R8 below.
- **M4** landed in the Vp and TNN text. Leftovers are R5 and R6 below.
- **M5** landed. G4 cites `1avoQNOJLf4` at 1,501,818.
  - The "NO painting" claim for `uyeY7F5D-Ys` was checked on `frames/yt_uyeY7F5D-Ys_1s.jpg`. That sheet is 16 frames at 1 fps, which covers the whole Short (15.8 s, ffprobe on `clips/yt/uyeY7F5D-Ys_full.mp4`).
  - Every frame shows in-vehicle gameplay with Nick's cam. None shows a painting.
- **COLD-READ-3 L1-L12**: all twelve landed.

**The numbers all match.**
- `python -I tools/timeline.py` re-run is byte-identical to `asr/timeline.txt`.
- Every tl in A and B matches.
- Totals: A 54.47, B 52.47, C 46.42.
- A's shorter cuts: 51.63 / 50.27.
- Fallback: 54.47 − 5.22 − 4.94 + 1.78 = 46.09, and +4.20 = 50.29.
- Add-backs: beat 9 3.27, Nogla 4.40, Jason 1.43, Vp whole line 6.50, Nogla on TNN 3.94.
- A's prompts: 23.05-25.85 is 42 % and 41.95-44.75 is 77 %.
- B's prompts: 28.64-31.44 is 55 % and ends before the tip at 31.53 (28.34 + 3.19). 41.90-44.70 is 80 %.
- Each prompt 1 starts 0.30 s after the `VALKYRAE` label ends. No prompt is in the hook or the last 3 s.
- Loudness re-measured: ART −15.3 and NogTNN −13.3, both matching `asr/beat_lufs.txt`.

**Stale values.** Searched SEQUENCE.md, `tools/timeline.py`, `asr/timeline.txt` and `asr/beat_lufs.txt` for 53.40, 51.39, 18.31, 21.75, 3.44, 6.41 and 116.518.
- SEQUENCE.md has 0 hits.
- The one hit is `beat_lufs.txt` line 25, "Vp1 (TNN _s1390 116.518-118.893)". That is v0.5's measurement kept in the log, not a value in use (see R3).
- No line names Terroriser as the sole speaker.
- The one stale value in the text is "~8.5 s" (R8).

### Defects (H 0, M 0, L 12), numbered R1-R12 so they don't clash with COLD-READ-3's L1-L12

- **R1 (L). ART's last frames show the wrong shot.** TNN cuts from the split to Terroriser alone at 112.033 (exact-time frames). ART's out at 112.06 therefore shows 1-2 frames of the solo shot at the end of a split-screen bottom, which is a stray frame at the overlay edge.
  - The audio out of 112.06 is right, and it came from my own COLD-READ-3 L1. Keep it: 112.06 sits in the dip at 112.04-112.06, before Terroriser's "Now" rises at 112.08.
  - Fix, picture only: stop ART's picture at 112.033 and let the audio run to 112.06 under the next shot, or hold the last split frame (≤ 112.017) to 112.06.
- **R2 (L). ART's bottom has no fit spec.** TNN's split is 1920x1080 with the two heads at x ≈ 200-1850. A face-centred 1080x960 crop keeps only one of them, which defeats H1's point that both men are on screen.
  - Fix: state the fit in the ART row, either the split scaled to 1080 wide with blur fill, or the two halves stacked.
- **R3 (L). Vp's loudness is not measured on the new window.** The Vp row and § 6 Source quality (line 295) still cite "−15.5 / −14.4", which are v0.5's two pieces (`beat_lufs.txt` Vp1 / Vp2). There is no row for the one window.
  - Measured silently on `_s1390` 116.33-120 + `_s1510` 0-1.27 (concat → ebur128): **−15.0 LUFS**.
  - Fix: add that row to `beat_lufs.txt` and cite it in both places.
- **R4 (L). Line 163 (§ 2 Defaults) is a leftover from M3.** The sentence ends "and the streamer beats play before the finale", with no exception, but TG plays after beat 13.
  - Fix: "every streamer beat except Typical Gamer plays before the finale".
- **R5 (L). Line 298 (§ 6 "Why it's interesting") is a leftover from M3 and M4.**
  - "then he thanked his fans" puts the thank-you after Valkyrae's undated call.
  - "the next day Typical Gamer was playing as him" reads as a live event, not a posted video.
  - Fix: drop "then", and write "and the next day Typical Gamer posted a video playing as him".
- **R6 (L). Line 48 (§ 0) has a wrong heading, a leftover from M4.** The heading "to him **during the run**" still covers the Vp line, which the text now says no file dates. It also covers TNN's lines, which are dated only by the 3 Dec upload, 23 h after the farewell.
  - Fix: move both under "said at an unknown time (before TNN's 3 Dec 00:01 UTC upload)". Keep Valkyrae's stream critique and the X post under "during the run".
- **R7 (L). Line 108 (queue 6 note) is a leftover from H1.** It says "from 112 the next clip (another streamer)", but 112.03-~113.9 is Terroriser alone ("Now here's a real f*cking gamer.").
  - Fix: "112.03-~113.9 Terroriser alone, then the next clip".
- **R8 (L). Line 295 (§ 6 Source quality) is stale.** It says "Typical Gamer's cam is a small inset until ~8.5 s", but the TG row now says ~9.0 s.
  - Fix: ~9.0 s.
- **R9 (L). Line 237 (B, Nogla day-after add-back) has a label that no longer matches.** M3 changed Typical Gamer's label to `TYPICAL GAMER · POSTED 2 DEC`. Nogla's video went up the same day, 7 minutes apart, but its label still reads `NOGLA · 2 DEC`.
  - Fix: `NOGLA · POSTED 2 DEC`.
- **R10 (L). Line 279 (§ 5, A column) uses a different count than the B column.** A says "3 people, 4 beats" while naming Valkyrae, Nogla & Terroriser and Typical Gamer. B counts the same way as "4 voices, 5 beats", with Nogla & Terroriser as one voice.
  - Fix: "3 voices, 4 beats", which matches B's count.
- **R11 (L). Lines 309-311 (§ 7 lock) have broken bullet grammar.** "...(... not this one),\n the dropped Kai voice." lost its "and".
  - Fix: "..., not this one), and the dropped Kai voice."
- **R12 (L). Lines 64 and 326 disagree with the ART row by 0.1 s.** They give "107.16-108.95, Nogla alone", but the ART row (and the frames) put Nogla's solo shot at 107.08-108.85, with the split from 108.9. 108.95 is the end of the word, not of the shot.
  - Fix: "107.16-108.95 (words; Nogla alone on screen to 108.85)".

**Counts for the v0.6 re-read: H 0, M 0, L 12.** None of them changes a tl, a total or a prompt.
- R1 and R2 change how ART is built.
- R3 adds one loudness row.
- The other nine are text leftovers.
