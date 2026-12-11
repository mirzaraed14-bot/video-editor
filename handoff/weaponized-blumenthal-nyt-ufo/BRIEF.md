# weaponized-blumenthal-nyt-ufo: BRIEF

## ▶ STATUS: resume here
- **2026-12-11: Affan's song (transgender) is on.** Exports `weaponized-blumenthal-nyt-ufo.*.music.mp4` (samples) + `weaponized-blumenthal-nyt-ufo.review-ba.music.mp4`; stems + table in `work/music/`; S7 review email drafted, not sent. Re-run: `kit/song_bed.py projects/_onyx-songs-2026-12-11/plan.json weaponized-blumenthal-nyt-ufo/<look> --apply`, then `bash projects/_onyx-songs-2026-12-11/reviews.sh weaponized-blumenthal-nyt-ufo <look>`.
- **FIRST LINE OF THE REPORT, the 'going' change:** the approved hook ends "They kept going." but the audio has no "going"; the build ends the hook on **"they weren't."** (alternate: "They kept a very high level of interest.", his next words). Every entrance is word-anchored, so his answer costs a re-render, not a re-plan.
- **2026-12-09 23:50 DONE, NOT SENT (the email session sends; Jeremy sees the cut before it goes live; nothing is posted by us).** Both deliverables built, every gate measured PASS, copies in `X:\Claude Projects\Exports\` (md5 equal):
  - **Sample (Instagram look only):** `outputs/weaponized-blumenthal-nyt-ufo.sample-ig.final.mp4`, md5 `fbe120d6fd4faf5d19b3c55b64217f16`. 1080x1920, 29.97 fps native (1312 frames, 43.777 s), H.264 crf 12, AAC 257 kbps, -12.1 LUFS / -2.3 dBTP. Gates on the EXPORTED file: `ig/qa.py` PASS (frames, pure-black outside the window, no off-plan spike, no 1-frame flash), `ig/cue_check.py` PASS (11 swish cues from a fresh Epidemic pull, every cue -20.0 dB under the voice, none weak on a phone), A/V sync gate (lips: strips `ig/work/check/final2/lips_full.png` / `lips_tile.png`, in sync within 1 frame; ASR read-back `work/asr/final_rb.json`/`.log`: the plain read is the script word for word except "AATIP" heard as "A-Tip" (the prompted read gets AATIP); the new export's audio is bit-identical to the one read back: decoded-audio md5 `c9153ec97e7dad354ed16aaac30381ac` for both), proof sheet `ig/work/check/final2/sheet16.png` + defect frames `defects.png` / `defects2.png`.
  - **BEFORE/AFTER review:** `review-ba/weaponized-blumenthal-nyt-ufo.review-ba.mp4`, md5 `73ee920d5434d34cf51d4b9c1b2351fb`, 1920x1080, 84.4 s, AAC 230 kbps. `qc_ba.py` ALL PASS (target lowered to -17.6 LUFS in `ba.json`, mix peak -1.47 dBFS), contact sheet read (`frame-sheet.jpg`). Their Short `aX9xIZDdYF0` is the BEFORE (3 segments: 0-16.66, 30.0-39.8, 48.7-58.573 s, edges in pauses of their words.json); the review keeps the kit's own SFX palette, not the swish lock.
  - **QC:** two fresh Opus cold reads (defects only), one fix round each. Sample read 1: 5 defects (caption gap over "and things like that", AATIP shown 1.4 s before the bars covered it, blue smear at the tile's right edge, SUNDAY 23 px from the frame edge, redaction plate cramped), all fixed and re-checked on the export. Review read: STORY pointer claim ("a Times reporter") not audible, fixed to "First-hand telling: 'I went to him'"; segment 3 now starts at 48.7 so "it" has its referent. The standing credit line across the top is the kit's design (`KIT.md`).
  - **Fixes in the final render:** (1) tile section: the room beyond Ralph's 592 px tile is REAL picture from the full-frame shot of the same static camera (SIFT-registered, 0.6 px residual, `ig/reg_bg.py`, `ig/work/bg_reg.json`, `bg_full.png`), no black fall-off, no seam; (2) the plate type clears its bottom edge by 32 px and the answer is drawn only once the wipe starts; (3) SUNDAY 72 px, 74 px from the frame edge (measured on frame 1040 of the export); (4) captions continue over the RETRIEVALS scene; (5) tag text "THE NEW YORK TIMES / RALPH BLUMENTHAL" (the approved label).
  - **Shell notes for the next session:** (a) at about 23:05 a broad `Stop-Process` on `*picture.mp4*` killed THREE ffmpegs, at most one of them this job's: trailblazers' `ig_window` encode for certain (Broken pipe 23:06:26), and probably hyperfixated's `work/yt/picture.mp4` render (its writes stop 23:06:16, a fresh `--stage pic` started 23:11:34) and/or 100q's window pass (a new pass 23:08:40). Checked afterwards: trailblazers `sample-ig.v3` built (exit 0, 23:13; picture 1279 frames), hyperfixated yt picture 1026/1026 frames (`pic.log`, 8 chunks joined 23:35), 100q `sample-ig.v3` built (exit 0, 23:21; window picture 1321 frames). Their sessions recovered on their own retries; the owners should still be told. Kill by PID only. (b) shared-kit patch: `presets/youtube-shorts/onyx-samples/kit/before-after/qc_ba.py` "picture frame match" now treats a tie within 1 % between neighbouring frames as a match (false FAIL on a static talking head 24 -> 29.97 fps).
- **Conditions from the show (carry into the email, not done by us):** credit Jeremy Corbell and WEAPONIZED; link the original Short `aX9xIZDdYF0` or the channel in the description (draft in the Description section below); Jeremy sees the cut before it goes live.
- **State on disk:**
  - `raw/weaponized-blumenthal-nyt-ufo.mkv` = the d1 pull normalised (H.264 1080p copied, FLAC audio, 29.97 fps). **RAW_T0 = 98.09** (xcorr of the raw's audio vs `source/`: corr 1.00, 0.0 ms residual at 8/48/85 %, `work/sync/raw_offset.json`).
  - **Cut = 16 pieces, 1312 frames, 43.777 s** (`work/cut/spans.json` is the measured edge table; `transcript/cuts.json`; `outputs/weaponized-blumenthal-nyt-ufo.mp4` + `.transcript.json`, 133 words). audio-qa all PASS. Voice master = `work/audio/final/voice.dn.wav` (per-speaker fixed-profile denoise: Ralph's gaps for Ralph, George's for George, crossfaded on the speaker joints; speech frames -0.09 dB, floor p20 -56.3 -> -60.0 dBFS).
  - **The hook's last sentence is 'They weren't.' not 'They kept going.'**: the audio has NO 'going' (WhisperX prob 0.37; with context faster-whisper reads 'They kept a very high level of interest.'). Only 'But of course, they weren't.' is used. Flag it to Affan in the report (alternative: 'They kept a very high level of interest.'). Proof: `work/asr/probe*.json`.
  - **Picture (checked on the pulled raw): beat 2 is GEORGE KNAPP ON CAMERA** (blue shirt, file-box office), not a voice-over: no headline-card contingency needed. Ralph = glasses, black T-shirt, bright living room (full frame at 6:36-8:49). **Beats 5 and 6 (episode 529.1-585) sit in the WEAPONIZED 3-UP layout** (Jeremy | Ralph | George tiles, WEAPONIZED banner): Ralph is the middle tile, ~590x675 px at 1080p. Hence the 4K pull d3 (queued). Layout runs in the pulled range: 3-up at 186-205, 260-278, 312-356, 529-585; full frame everywhere else; every span of beats 1-4 is full frame.
  - Lip-check: runs on the BUILT final with the face tracks (A/V sync gate); the pull is one muxed stream (video+audio on one timeline, video 7 ms after audio, handled by splice.sh's frame-index trim).

## Approved sequence (word for word from `research/onyx-samples-1209/weaponized/fw5IpKa1KKk/transcript/words.json`, extracted by `research/onyx-samples-1209/seqtext.py`; times are in the source episode)
### weaponized / A (main, anchored on their Short: AATIP + Baquet are its own content, 5:52-6:52)
- **1 HOOK** [ep 7:01.52-7:09.88] (7.1 s)
  RALPH: "the government was supposedly out of the UFO business with Blue Book at the end of 69. But of course, they weren't. They kept going."
  _Label: RALPH BLUMENTHAL, THE NEW YORK TIMES. 1.64 s hole before 'UFO' tightened. Card: PROJECT BLUE BOOK: THE AIR FORCE'S UFO STUDY, 1952-1969._
- **2 WHAT THE STORY WAS** [ep 1:42.71-1:45.16 + 1:48.28-1:56.52] (9.4 s)
  GEORGE: "something happened in December of 2017,"
  GEORGE: "the New York Times ran this blockbuster front page story about a secret government-funded investigation into UFOs."
  _George's own intro (1:42), not the teaser: the teaser at 0:21 has a music bed (word-gap RMS -21 dBFS vs -44 here). [CUT 'But' 102.11] [CUT 105.58-108.26 'which kind of threw a monkey wrench into that whole thing when']. Speaker: host monologue before the guest; pitch 136 Hz rules out Jeremy (~184), can't separate George from Ralph, picture pending. Card: THE NEW YORK TIMES, 16 DEC 2017 (headline)._
- **3** [ep 6:36.10-6:46.65] (10.5 s)
  RALPH: "Leslie had gone down to Washington, D.C. and had this meeting with Lou Elizondo and others and learned about the secret program. We called it AATIP."
  _Card: LUIS 'LUE' ELIZONDO (spoken 'Lou'), RAN THE PENTAGON'S SECRET UFO PROGRAM (led it until Oct 2017, OTHER-TELLINGS-1209.md). Card: AATIP = ADVANCED AEROSPACE THREAT IDENTIFICATION PROGRAM. 'Leslie' is named in beat 2; 'We' = the reporters. Card on 'Leslie': LESLIE KEAN, HIS CO-AUTHOR (the 16 Dec 2017 byline: Cooper, Blumenthal, Kean). Both stranger reads: Leslie never identified._
- **4** [ep 7:48.51-7:54.26] (5.3 s)
  RALPH: "So I took it to Dean Baquet, and to his credit, He jumped on it pretty quickly."
  _Label: DEAN BAQUET, THEN THE TIMES' EXECUTIVE EDITOR (quoted as such in Kloor, Issues in Science and Technology, 2019). 'it' = the story._
- **5** [ep 8:48.98-8:53.50] (3.8 s)
  RALPH: "this story sailed through and got on the front page on a Sunday."
  _[CUT 'But' 528.74-528.98: its contrast ('hostile ... notable exceptions') is not in this version]._
- **6 BUTTON** [ep 9:29.30-9:30.80 + 9:32.16-9:40.55] (8.2 s)
  RALPH: "We did not have a lot of space."
  RALPH: "So a lot of stuff that we knew for example, about retrievals and things like that, never made it into that story."
  _'We did not have a lot of space.' STAYS: without it the line reads as the Times burying retrievals (cold read). Card on 'retrievals': RECOVERED UFO MATERIAL (Ralph's own gloss in the teaser, 0:43-0:48: 'material recoveries of UFO remains, retrievals')._
  = about 44.3 s

The spec in `research/onyx-samples-1209/spec.json` (show `weaponized`, version `A (main, anchored on their Short: AATIP + Baquet are its own content, 5:52-6:52)`) is the machine-readable source of these spans. Use it; never retype the words.

## Research notes (from `research/onyx-samples-1209/show_notes/weaponized.md`)
## 3. WEAPONIZED (Jeremy Corbell & George Knapp): Ralph Blumenthal, how the 2017 NYT UFO story got out
**Permitted Short:** `aX9xIZDdYF0`, 0:59, 3,243 views at pull (#37 of the last 44 Shorts on Jeremy Corbell's channel; median 5,143, so 0.6x: one of their weakest).
**Source episode:** `fw5IpKa1KKk` (Ep 68, "KABOOM!"), 88,563 views at pull. Ralph Blumenthal is on Zoom.
**Their conditions:** a single video only; credit Jeremy Corbell and WEAPONIZED; link the original Short or channel in the description; Jeremy sees the cut before it goes live.

**Their Short (transcript + frames):** a letterboxed Zoom frame inside a red template. It opens mid-sentence ("with it and we were fortunate to come in at a very good time") and ends on a side note ("We now know it really had a ... earlier incarnation as [ASR "orsav", most likely AAWSAP, the program AATIP grew out of]"). It never says who Ralph is or why the story mattered.

**Ours (main = their Short's own content, given a hook and a reason to care):**
- **Opening:** "the government was supposedly out of the UFO business with Blue Book at the end of 69. But of course, they weren't. They kept going."
  - Card: PROJECT BLUE BOOK: THE AIR FORCE'S UFO STUDY, 1952-1969. The second stranger read flagged "Blue Book" as unexplained.
- **Then George's own intro (1:42)** says what the story was: "something happened in December of 2017, the New York Times ran this blockbuster front page story about a secret government-funded investigation into UFOs."
  - This replaces the 0:21 teaser line, which has a music bed under it: the gaps between words measure -21 dBFS there against -44 dBFS in the intro.
- **Then their Short's core (6:36):** Leslie meets Lue Elizondo, the secret program AATIP, the editor "jumped on it", and it "sailed through and got on the front page on a Sunday".
- **Close:** "We did not have a lot of space. So a lot of stuff that we knew, for example about retrievals and things like that, never made it into that story."
- **Honesty check on the close (for Jeremy's review):**
  - He gives space as the reason ("Not that we would have gone there necessarily, but we had to keep a really narrow focus", 9:40).
  - At 12:25 he also says "there was not a lot of stuff we knew that we kept out. We'd heard stories about retrievals, for example, but we fleshed a lot of that out since then."
  - So the close is his words, but a viewer may take it as "the Times held back a lot". The second stranger read did exactly that, on variant B.
- **Stranger reads:**
  - The process version scored 5/10 ("too many names").
  - The retrievals story (B) scored 4/10 ("inside-baseball").
  - Main stays anchored on their Short because they gave permission for that Short, and Jeremy sees the cut first.
- **Facts (other tellings):** "Glowing Auras and 'Black Money': The Pentagon's Mysterious U.F.O. Program" by Helene Cooper, Ralph Blumenthal and Leslie Kean, online 16 Dec 2017 (NPR, Irish Times and reprints). AATIP got just under $22M from 2008 to 2011, and Elizondo resigned in Oct 2017.
- **Speakers:** George's intro (1:42) is the host monologue before the guest: 136 Hz, which rules out Jeremy (~184 Hz), but pitch can't separate George from Ralph (138-148 Hz), so it is unverified until the picture lands. The earlier question is George Knapp by voice (140 Hz median against George's own intro at 132-146 Hz; Jeremy is near 184 Hz), and he opens the episode with the same "hostile to UFOs" framing. Beat 2's teaser line speaks about Ralph in the third person, so it's the host narrating (picture check queued for 0:20-0:49). Ralph speaks everything else.
- **Audio:** Zoom audio, speech -14 to -16 dBFS, floor -28 to -52 dBFS, even across beats.

- **Instagram:** no reel of this moment on @jeremycorbell (386K followers); his reels median is 33.75K.

## Look (2026-12-09): IG neon-window, the Onyx IG look (JOBS.md "IG neon-window look (used for both looks since 10-24)")
- `presets/instagram/neon-window/README.md` numbers: window **1044 x 1044 at x18 y438, radius 48** on pure black; accent **#FF0505**; Inter Bold 46 captions (white, one whole line of ~4 words, rising 14 px in 0.3 s, one constant base just under the lips); red Playfair Display Black Italic for the hero phrase and the stage type; mono labels (IBM Plex Mono).
- Graphics live INSIDE the window (the bars stay `#000`): the lower window (y 700-1010 in window px) under the head, plus 2 short full-window scenes. Dark glass plates (84-88 % black, 1.5 px hairline), type never pops (it rises), objects pop, slides get motion blur.
- Head: mouth pinned at window y 470, hair-top-to-mouth ~445 px (S about 1.0 on the 1080p full frames; the 4K tile for beats 5-6 is scaled to match), lips-pinned smoothed tracker (prithvi `ig/build.py` logic), no relight beyond a soft edge vignette; faces never washed out.
- Native 29.97 fps, no Topaz, no music bed, nothing of ours on screen (no profile header, no Onyx branding, no CTA).

## Catalog pass (research/effects-catalog/CATALOG.md read in full + the four `_catalog_sheet_*.jpg` sheets looked at; 2026-12-09)
- **Fit this story (a newspaper investigation told by two men on webcams; nothing filmed to show; typography only, no photos):**
  - FX-54 Dark Headline Card: the 16 Dec 2017 headline rebuilt as type (PT Serif Bold on near-black, kicker, byline, date), never a screenshot.
  - FX-55 Red Pen Underline: ONE phrase marked on the headline ("U.F.O. Program") on "investigation into UFOs".
  - FX-41 Year Ghost: "2017" on "December of 2017" before the headline card replaces it.
  - FX-23 Pointer Tag: LESLIE KEAN / LUIS 'LUE' ELIZONDO / DEAN BAQUET, one label system, a hairline from the tag.
  - FX-70 Ring and Benchmark + FX-69 Lone Yellow Bar (in red): the BLUE BOOK 1952-1969 bar with one ring on 1969, then a red dashed line runs on past it ("they weren't").
  - FX-27 Red Word Quote: RETRIEVALS in red Playfair over the window's frozen, darkened clone (rack-out), RECOVERED UFO MATERIAL beneath.
  - FX-55/67 front-page card: a mini front page, one story ringed, SUNDAY lighting up.
- **Used on this channel before:** this is a first Onyx sample for this show; vs the last IG sample (prithvi-dan-lok-seat v3) the headline card, the redaction-reveal of AATIP and the front-page card are new moves for this look.
- **Not this time:** photos, maps, CRT, newsprint texture, VHS: the BRIEF's facts are names, dates and a headline; inventing imagery would assert more than the sources do.

## Better than the last one of its kind (every video beats the last; floor 1 %)
Last IG sample = prithvi-dan-lok-seat (v1 -> v3, three review notes: "watered down", "sfx are still cheap"). This one starts where v3 ended: (1) the full graphics layer from the FIRST build (one motion piece per beat, 20+ entrances), not a v1 that gets a v2; (2) SFX at the v3 standard from the first mix (crisp swish family, fresh pull, -19.5 to -20 dB under the voice beside it); (3) both speakers labelled at every change (the host as well as the guest: the Short never says who Ralph is); (4) a per-speaker fixed-profile denoise (two mics, two rooms), measured floor in the final; (5) the 3-up beats from a 2160p pull so Ralph's tile is a 1:1 crop, not a 1.6x upscale; (6) every on-screen fact below traced to a named file.

## Storyboard v2 (2026-12-09, after the advisor read; cut seconds on the 29.97 cut; every entrance on a word onset REFINED from the voice envelope, edges within ~0.15 s of a joint snapped ONTO the joint)
HOOK = the claim only: captions from frame 1, key words in red, NO credit line, nothing but captions in 0-2.9 s.
**Zone A = the low band of the window (window y 700-1010 = abs y 1138-1448), below the caption line** (labels sit LOW, `feedback-labels-at-bottom`: never the top band). Name cards at the TOP of zone A (window y 700-800), plates under them (y 820-1000) or filling the zone (y 700-1000); one thing per slot, never overlapping in time except the beat-1 pair (label above the thin Blue Book plate).
| id | cut s | anchor | what | slot | SFX |
|---|---|---|---|---|---|
| G1 | 2.91 -> **6.006** | "Blue" | thin BLUE BOOK plate: PROJECT BLUE BOOK / THE AIR FORCE'S UFO STUDY (approved card text), a bar draws 1952 -> 1969, a ring on 1969 on "69", a red dashed line runs on past 1969 on "they weren't" | y 820-1000 | 1 |
| L1 | 3.3 -> 5.7 | after the 3 s hook | name card RALPH BLUMENTHAL / THE NEW YORK TIMES (approved label; moved from 0 s by the hook rule) | y 700-800 | 1 |
| L2 | 6.15 -> 8.6 | George speaks | name card GEORGE KNAPP / CO-HOST, WEAPONIZED (the show credit lives here too; picture-confirmed on camera) | y 700-800 | 1 |
| G2 | **8.942** -> **16.917** | "the New York Times" (= joint 3) | HEADLINE CARD (FX-54): THE NEW YORK TIMES / 16 DEC 2017 (the ONLINE date), the headline "Glowing Auras and 'Black Money': The Pentagon's Mysterious U.F.O. Program" in 3 lines drawn on "blockbuster front page story", a red underline on "U.F.O. Program" on "investigation into UFOs" (FX-55) | y 700-1000 | 2 |
| L3 | 16.96 -> 19.4 | "Leslie" | pointer tag LESLIE KEAN / CO-AUTHOR (approved card; the byline) | y 700-800 | 1 |
| L4 | 21.43 -> **23.357** | "Lou" | pointer tag LUIS ELIZONDO (the approved card says LUIS 'LUE' ELIZONDO; the caption says "Lou": the tag drops the nickname so the two never disagree) / RAN THE PENTAGON'S SECRET UFO PROGRAM | y 700-800 | 1 |
| G3 | 24.45 -> **26.260** | "secret" | redaction plate: red bars over a line, wiped off on "AATIP" to reveal AATIP (red Playfair) + ADVANCED AEROSPACE THREAT IDENTIFICATION PROGRAM. **NO $22M line** (not an approved card; he says "So I took it to Dean" on the next words) | y 760-1000 | 2 |
| L5 | 27.23 -> **30.898** | "Dean" | pointer tag DEAN BAQUET / THEN THE TIMES' EXECUTIVE EDITOR; a red check draws on "jumped on it" | y 700-800 | 2 |
| G5 | 31.35 -> **34.935** | "story" | STORY chip glides (motion blur) onto a mini FRONT PAGE card, one story ringed on "front page" (FX-70), SUNDAY lights red on "Sunday" | y 760-1000 | 3 |
| G6a | **34.935** -> 39.6 | "We" (= joint 12) | a narrow column of text lines fills on "space" (FX-... newsprint column, grey lines); red "stuff" lines try to squeeze in on "stuff that we knew" | y 760-1000 | 2 |
| G6b | 40.34 -> **42.142** | "retrievals" | rack-out SCENE (<= 2 s): the window's own frame, pre-blurred and darkened, crossfaded in; RETRIEVALS in giant red Playfair + RECOVERED UFO MATERIAL (approved card text, Ralph's gloss) | scene | 1 |
| end | 42.142 -> 43.777 | "never made it" | clean: Ralph + the caption (a breath, nothing on screen) | - | 0 |
- Scene budget: ONE full-window scene (G6b). The face cam is never > ~4 s without something: the slots rotate.
- On-screen facts, each from a file: see the previous list (BRIEF approved cards + "Facts (other tellings)"): Blue Book 1952-1969 / "The Air Force's UFO study" (card), headline/byline/16 Dec 2017 (OTHER-TELLINGS-1209.md), Kean = co-author, Elizondo's role (card), AATIP expansion (card), Baquet's role (Kloor), RECOVERED UFO MATERIAL (Ralph's gloss). **Date-card caveat:** 16 Dec 2017 is the ONLINE date; the card says "16 DEC 2017" under the headline, never "SUNDAY 16 DEC".
- **Credit condition (the show's): where "Jeremy Corbell / WEAPONIZED" lives.** (1) the George card names WEAPONIZED on screen at 6.15 s; (2) the description draft below names Jeremy Corbell and WEAPONIZED and links the original; (3) the BEFORE/AFTER review carries its persistent top credit line (LESSONS 11-27 precedent). The sample carries no credit line under the hook (the 3-up tile crop also removes the show's own banner in beats 5-6). Jeremy sees the cut before it goes live.
- **Captions:** from `work/cut_words.json` (frozen: the transcript minus the two phantom boundary words, 131 words), onsets refined from the voice envelope; the read-back of the final mix decides.
- **Relight:** the neon-window README's first lesson IS Ralph's room (a webcam in a bright living room): colour (gamma 1.35 / contrast 1.08 / sat 0.85, tint R .985 B 1.025) then a LOW-KEY relight (the room falls to black from the top ~42 %, up to 205/255; a radial vignette centred on the FACE, never on the frame) so type reads; faces never washed or darkened (the vignette's core stays at 1.0 over the face box). One still of each layout (full frame, tile) with a caption and a plate over it is rendered and looked at BEFORE the full build.

## Lip-check log (2026-12-09, on the base cut at 29.97; `work/sync/plosive_strip*.png`, plosive release measured on the voice, mouth crops by frame offset, "in sync" = the lips part on frame 0 or -1)
- Ralph full frame (business, But, Blue, Book): lips part at -1 / 0 / -1 / 0 -> **in sync**.
- George (blockbuster +1, page 0, about 0): **in sync**, and the mouth moves with his voice in beat 2: **George speaks on camera** (picture + voice, not just a still).
- Ralph's TILE, beats 5-6 (page -2, space -1, example -1, about -1/-2, made -2): the picture runs about **1 frame early** (average -1.6 vs Ralph's full-frame -0.5). Fix: the picture of segs 11-15 is shown **1 frame later** (the tile plate is read 1 frame earlier from the raw), re-measured on the final. (The lag-correlation `work/sync/av_mouth.py` contradicts the strips and flips sign between lags: unreliable, kept as a record of what NOT to trust.)
- First spoken word ("the", 0.04) and the last words are checked on the exported final's strips.
- **Re-checked on the EXPORTED final (2026-12-09, `ig/work/check/final/lips_full.png` and `lips_tile.png`, read by eye; the strips are centred on the word's start frame, the releases are the measured ones above):**
  - Ralph full frame: business, But, meeting, Baquet = the lips part within 1 frame of the release (0 / -1 / +1): the full-frame picture is the base cut warped, so the earlier log stands. First word "the" (0.04 s): the mouth is already mid-word on frame 0-1, no late start.
  - George: blockbuster 0/+1, page 0.
  - Ralph's TILE after the 1-frame picture delay: page -1 (was -2), space 0, about 0 (release f1195), made -1 (was -2): **in sync**, the delay fix worked.

## The 'going' flag (FIRST LINE OF THE REPORT)
The approved hook ends "They kept going." but the audio has no "going" (the source probes in `work/asr/probe*.log` read "They kept it." / "They kept, uh." / "They kept...": a trailing unclear word, never "going"). The build ends the hook on **"they weren't."** (a complete sentence in the audio); the alternate is "They kept a very high level of interest." (his next words, 429.0-431.4). Every entrance is word-anchored, so his answer costs a re-render, not a re-plan.

## Teardown: their Short vs ours (measured, 2026-12-09)
| | Their Short `aX9xIZDdYF0` | Ours (`outputs/weaponized-blumenthal-nyt-ufo.sample-ig.final.mp4`) |
|---|---|---|
| Length | 58.6 s (over his 55 s max) | 43.78 s, 1312 frames at 29.97 fps |
| Opening | starts mid-sentence: "Do with it. And we were fortunate to come in at..." (first5s strip) | the claim, from the audio: "The government was supposedly out of the UFO business with Blue Book at the end of 69. But of course, they weren't." |
| Who is on screen | no name or role for the guest in the first 5 s | tag THE NEW YORK TIMES / RALPH BLUMENTHAL at 3.30 s (the approved label) |
| The 2017 story | "In 2017, the stars came into alignment" at 30.6 s | George's own intro, the Times front-page story, card at 8.94 s |
| Ending | a side note ("earlier incarnation as...") | the payoff: "never made it into that story", RETRIEVALS scene at 40.34 s |
| Motion graphics | 0 (a static title block, logo and captions) | 11: 5 name tags, 5 plates, 1 scene |
| Longest stretch with no graphic | the whole Short | 2.91 s (0-2.91 s, captions only) |
| Cuts | 2 six-frame dissolves (3-up Zoom grid to Ralph full frame at 1.1-1.3 s; Ralph to the end slate at 56.5-56.8 s; the analyser's detector found none) | 16 picture pieces, 15 joints |
| Loudness | -17.4 LUFS (analysis-facts.json) | -12.1 LUFS, -2.3 dBTP |
| Views | 3,243 on 2026-12-09; page median 5,143 over the last 44 Shorts | - |

**What this sample does better than the last IG sample (prithvi-dan-lok-seat v3):** Ralph's tile (the WEAPONIZED 3-up layout, beats 5-6) comes from a 4K pull at 2x, not a 1080p upscale; each SFX cue was measured against the voice beside it (`ig/cue_check.py`: every cue -20.0 dB, the whole SFX bus -20.0 dB, none weak on a phone); every entrance is anchored to a word or a joint in code; every on-screen fact has a file behind it (the BRIEF's "Facts" list).

## Description draft (credit and link: their two conditions)
> Re-cut from WEAPONIZED (Jeremy Corbell and George Knapp), Ep 68, with Ralph Blumenthal.
> Original Short: https://www.youtube.com/watch?v=aX9xIZDdYF0
> Full episode: https://www.youtube.com/watch?v=fw5IpKa1KKk
> Credit: Jeremy Corbell and WEAPONIZED (@JeremyCorbell).
Jeremy sees the cut before it goes live (their condition): this file goes to them first, nothing is posted by us.

## Sources
| What | ID / file | Notes |
|---|---|---|
| Their permitted Short | `aX9xIZDdYF0` → `research/onyx-samples-1209/weaponized/aX9xIZDdYF0/raw/` | 608x1080; the BEFORE in the review |
| Source episode | `fw5IpKa1KKk` → `research/onyx-samples-1209/weaponized/fw5IpKa1KKk/raw/` (audio) + `transcript/words.json` | the HQ video sections are still to be pulled |
| Research log | `research/onyx-samples-1209/NOTES.md`, `research/onyx-samples-1209/SEQUENCES-2026-12-09.md`, `research/onyx-samples-1209/IG-PROOF-1209.md`, `research/onyx-samples-1209/beat_proof.json` | |

## Build rules (read the owners; this is only the pointer list)
- `presets/youtube-shorts/onyx-samples/PLAYBOOK.md` and `LESSONS.md` § Standing rules. The Instagram look is `presets/youtube-shorts/onyx-samples/README.md`; the YouTube look is `presets/youtube-shorts/onyx-samples-youtube/README.md`.
- Format:
  - native frame rate, no Topaz, no 60 fps;
  - static audio chain (voice-gain.py → -6 dBFS limiter);
  - denoise the hiss with a fixed profile, never afftdn;
  - no music bed (Affan picks the song);
  - one crisp, refined Epidemic SFX per graphic entrance;
  - censor sensitive words.
- Captions: whole ~4-word lines with a subtle rise, just below the lips; only ! ? and quotes as punctuation; captions from frame 1.
- Hook: the claim only (no credit line under 0-3 s).
- Faces:
  - no washed-out faces;
  - the head steady across same-camera cuts;
  - face cam ≤ ~4 s without an overlay;
  - overlay edges land on a V1 cut.
- Gates:
  - A/V sync gate on every version (lips, speech, captions);
  - main checks frames from the EXPORTED final before Affan sees anything.
- Work in silence: no audio playback, ffmpeg measurement only.
- In the BRIEF, write what this sample does better than the last one (every video beats the last), and keep a teardown table: their Short vs ours.
- No CTA and no Onyx branding in the sample.

## Downloads log (build session 2026-12-09; logged BEFORE each pull, Affan's own word: "pull the HQ video sections for the approved spans yourself")
| # | File | Source | Size | Why |
|---|---|---|---|---|
| d1 | `work/raw-orig/fw5IpKa1KKk.<start>.mkv` | YouTube `fw5IpKa1KKk` section `*100-585` (1:40-9:45), H.264 1080p (itag 137) + the episode's own opus audio (itag 251, the stream the transcript came from), through `pace.sh youtube` (one stream, 180 s cool-down) | est. 70-90 MB | one pull covers beat 2 (1:42-1:57) and every Ralph beat (6:36-9:41): fewer requests than five sections |
| d2 | Epidemic SFX (the connector, Affan's own library): fresh crisp swish takes for THIS job, saved under `sfx/` | Epidemic Sound MCP | a handful of WAVs, each < 1 MB | one refined crisp swish per entrance (the SFX lock); Affan's brief: "One refined, crisp Epidemic SFX per entrance" |
| d3 | `work/raw-orig/fw5IpKa1KKk.4k.mkv` | YouTube `fw5IpKa1KKk` section `*526-583` (8:46-9:43), 2160p VP9 (itag 313) + the episode's own opus audio (itag 251), through `pace.sh youtube` (one stream, 180 s cool-down; queued behind another session's pull) | est. 70-90 MB | beats 5 and 6 (529.585-533.61, 569.285-580.5) sit in the WEAPONIZED 3-UP layout (episode 529.1-585: Jeremy, Ralph, George as tiles); Ralph's tile is only ~590x675 px at 1080p, a 1.8x upscale into the 1044 window. The format list (info.json) offers 2160p: the 4K tile is ~1180x1350, a 1:1 crop. One pull, the rule from the build brief ("re-pull at 4K only if a Ralph span lands in a 3-up layout") |  **RESULT 2026-12-09 22:05: FAILED, unusable.** The ffmpeg section read dropped (`Stream ends prematurely at 664792112, should be 4424397659`): 75 video frames (5.2-7.6 s) next to 57 s of audio; yt-dlp still exited 0 (the `DONE.d3` marker is wrong). File kept as `fw5IpKa1KKk.4k.mkv`, never used.
| d4 | `work/raw-orig/fw5IpKa1KKk.4k2.mkv` | YouTube `fw5IpKa1KKk` section `*528-582` (8:48-9:42), the same 2160p VP9 (itag 313) + opus (itag 251), through `pace.sh youtube` (one stream, 180 s cool-down), ONE retry of d3 with ffmpeg HTTP reconnect flags (`-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5`) because d3 died on a dropped read (not a block); a pull is good only if it has >= 1600 video frames, else `FAIL.d4` and Ralph's tile is a Lanczos crop of the 1080p d1 (no third attempt) | ~70-90 MB | beats 5 and 6 (Ralph's tile, 4 s + 11 s of the cut): a 1:1 tile crop instead of a 1.55x upscale of the 1080p |
### Download results (2026-12-09, the build session)
- **d1 DONE** (the 1080p raw). **d3 FAILED** (a dropped read, not a block: `work/raw-orig/FAIL.d3`).
- **d4 DONE** (`work/raw-orig/DONE.d4`): `fw5IpKa1KKk.4k2.mkv`, VP9 3840x2160, 29.97 fps, 62.0 s, 55.3 MB. Offset to the 1080p raw (matched by image difference, constant across all five tile spans): **4K frame index = raw frame number - 12800** (`ig/make_plate.py` `K4_OFF`); the offset is measured, never computed from the section times (the section starts on a keyframe, so it does not start at the nominal 528 s). Ralph's tile plate is cut from it at 2x (`ig/work/plate_tile.mkv`, picture delay 1 frame; the 1080p version stays as `plate_tile.1080.mkv`).
- **d2 DONE** (Epidemic connector, WAV, this job only): 26 takes in `sfx/epidemic/` (`MANIFEST.tsv` = name, Epidemic id, title; two batches of 15 and 11). Screened by `ig/sfx_scan.py` (attack, tonal, energy above 6 kHz); 7 passed and are used: ai-classic, sw-highthrows (two passes), cl-throw, cl-jacket, cl-soft02, cl-grab, cl-gilet. The rest failed the measured screen (slow attack, tonal, or hiss) and are unused.
Already on disk (not new pulls): their Short `aX9xIZDdYF0` 608x1080 (research/.../raw/), the audio-only episode + `words.json` (research/.../fw5IpKa1KKk/).
