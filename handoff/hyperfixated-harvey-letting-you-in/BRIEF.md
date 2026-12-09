# hyperfixated-harvey-letting-you-in: BRIEF

## ▶ STATUS: resume here
- **2026-12-10 ~01:00 PST, Sonnet 5.5 build session: BUILT, QA'd, Opus cold read + its ONE fix round done. NOT SENT (the email session sends; Affan's call whether Onyx sees it). No commits.** Cost: $33.91 = 1.54 % of the week (session-cost.py, seven sessions incl. research).
- **Deliverables** (copies in `X:\Claude Projects\Exports\`, md5 equal to `outputs/` and `review-ba/`):
  - `hyperfixated-harvey-letting-you-in.ig.final.mp4`: **Instagram look, 34.2 s, 1080x1920 30 fps native, -12.1 LUFS / -1.7 dBTP, AAC 272 kb/s. This is the AFTER in the review (their Reel-first priority).**
  - `hyperfixated-harvey-letting-you-in.yt.final.mp4`: YouTube look (Sean Ryan layout, full-bleed 9:16, whip on every shot change), same 34.2 s, -12.1 / -1.7, AAC 278 kb/s.
  - `hyperfixated-harvey-letting-you-in.review-ba.mp4`: BEFORE/AFTER review, 69.7 s, 1920x1080; BEFORE = their Short `2ghBQbfUBQg` (51.97 s, 4,252 views on 9 Dec = 1.6x the page's median 2,644), AFTER = the Instagram sample. `qc_ba.py` ALL PASS.
- **Measured on the exported files** (`work/qa/qa_ig.txt`, `qa_yt.txt`, `uv run build/qa.py ig|yt <export>` = RESULT: ALL PASS on both): 1026 frames = base 1026; audio xcorr vs base +0.00 ms; picture frame k = base frame k and every visible same-camera joint frame-locked; loudness -12.1 LUFS, TP -1.7; IG 15 SFX cues (9 takes), YT 21 cues (11 takes), none LOUD or WEAK on the 50 ms measure, no two crests within 0.25 s, no neighbour sharing a take; worst head jump 1.8 % of the face height / size step 1.1 % across the ten same-camera joints; gap floor quietest 1 % = digital silence (the source's own gate), 5 % -47.7 (IG) / -42.7 (YT) dBFS; captions 154 words = 154 spoken, in order, punctuation only ! ? " and apostrophes. Lip sheets viewed on both looks (`work/qa/frames/lip_ig.jpg`, `lip_yt.jpg`).
- **What Affan decided (2026-12-09):** sequence approved; ending changed to "end hyperfixated at how you react, no need to go extra" (the cut ends on "so when someone lets you in be very careful how you react"; no Comic-Con story). Label HARVEY GUILLEN / WHAT WE DO IN THE SHADOWS; card COMING OUT -> LETTING YOU IN; no condition from them.
- **Known and accepted (state in the report):** (1) 34.2 s against "about 32 s": no word added, pauses over ~0.4 s tightened to ~0.2 s; (2) IG look has two runs of three L cards (E6-E8 and E13-E15) back to back; (3) YT look pays off fast after the turn (the reword at 10-12 s, the house tour from 12 s); (4) the review's credit line sits in the kit's top margin (kit-wide design; qc tests the 60 px side margins only); (5) the sound palette is 10 of 12 slices from the Tyso v5 pull (Epidemic `61fa6548` may also fit) and Affan has not yet approved that sound; (6) a base spike at index k is the FIRST frame of the new camera (wide = frames 599-673, Harvey close-up from 674).
- **Opus cold read (fresh Opus subagent, defects only):** 9 defects. FIXED: frame-599 one-frame flash (root cause: `events.add` rounded E10's start to 3 dp so frame 599 fell before it; now `exact=True`); IG reword/ruin scenes colliding with the caption line (scenes shifted up); YT bubbles breaking the 60 px side margins and the bottom band (zoom 1.0, 60 px up); YT closing wipe not finished on the last frame (capped at the word's end + 0.3 s, checked frames 1016-1025); type under 48 px (pointer tags, tour chip labels, THE WORD kicker dropped; name label now ONE line Anton 48; footer = the show name at 48 px); review callouts that overstated ("Big captions", "FACE ALONE") now match `their.facts` / measured (BARE FOOTAGE: 2.1 S MAX). LEFT as a kit-wide note: the review credit line in the top margin. Advisor-driven extras: YT ruin blot squeezed inside the 60 px margin; mid-event frames of every changed scene viewed on the exports.
- **If a re-render is ever needed:** `work/cache/base_rgb24.raw` (25.5 GB decode cache) was deleted at cleanup; regenerate it first (RUN.md has the three commands).
- **Nothing is sent. No commits.**

## BUILD NOTES (Sonnet build session, 2026-12-09)

### Audio gates on the cut (measured, `work/cut/`)
- **ASR read-back** (faster-whisper large-v3 under `lock.sh gpu`, whole base + a 2.6 s window around each of the 12 joints; `asr_base_joints.txt`): all 34.2 s read as the approved words, no first or last word clipped, "react." whole (33.76-33.98 s), "girls?" whole, the H3b "It's not coming out" and H4c "This is me" inhales intact. The only odd tokens ("where@9.47", "ouch@18.73") are the first word of a window that starts mid-word.
- **Voice = the transcript's own source:** `work/cut/splice_regression.py` cross-correlates 3 windows per segment of the base against `source/episode-audio.mkv` (the audio `words.json` was transcribed from): 13/13 segments, median lag within +-0.34 ms (one 48 kHz sample = 0.02 ms; a 0.33 ms step is the 3-sample parabola grid), min ncc 0.983 (the dip is a window touching the 15 ms joint crossfade). REGRESSION PASS.
- **Denoise:** a fixed-profile pass changed speech <= 0.07 dB and the gap floor was already digital silence between phrases (source is gated) = a measured no-op, not applied (rule kept: never afftdn). The floor is re-measured on both exports.
- **Ambience holes** flagged by audio-qa at 11.70 s and 20.03 s: the source's own gate (digital silence on both sides of a breath, no click); joints are clean (12 checked).

### Camera inventory on the base (measured on the base by frame index, `work/sync/base_framediff.json`)
Hard camera changes at output frames **100, 124, 599, 674**: 0-99 Harvey close-up, **100-123 Joseph close-up (0.79 s, Harvey speaking off-camera, the H2 opening)**, 124-598 Harvey close-up, **599-673 the wide two-shot**, 674-1025 Harvey close-up (a base spike at index k = the FIRST frame of the new camera). EDL joints: 100, 207, 292, 323, 351, 518, 575, **601**, 692, 744, 785, 859.
- **THE DEFECT TO DESIGN AROUND (frame 601):** the wide begins at frame 599 (end of H4c) and H5a runs on from 601 with 6.5 s of episode removed between them, so 599-600 are two wide frames of Harvey in one pose and 601 is a different pose in the SAME camera = a jump cut, the stray-frame class Affan flags (`work/ref/frames_596_604.jpg`). H4c's out edge cannot move (its last word ends on frame 598; the window floor sits after the camera change). **Fix in the picture:** a drawn full-window scene (the guest walking in, E10) opens ON frame 599 and clears into the wide at ~frame 636 (21.2 s), so the jump is never on screen and the wide then runs 1.2 s unbroken to the cut back to Harvey at frame 675.
- The label HARVEY GUILLEN enters at frame 126 (4.2 s), never over Joseph (frames 100-123).

### Catalog pass (CATALOG.md read whole; all 79 stills in `research/effects-catalog/shots/` looked at on contact sheets `work/ref/catalog_sheet_1..3.jpg`)
- **Moves used (fit this story):** FX-21 Red Silhouette Set (the line-drawn world: every noun drawn in ONE thin-stroke language, the door, mat, poster, TV, couch, guest, vault) · FX-23 Pointer Tag (the guest, the poster) · FX-42 Kin Tag (HARVEY GUILLEN / WHAT WE DO IN THE SHADOWS as a name stack beside the face) · FX-27 Red Word Quote (COMING OUT struck on a racked picture, then the reword card) · FX-47 Eyelid Vignette (the door opening onto warm light; the vault shutting) · FX-44 Halftone Push (the poster portrait as a coarse halftone) · FX-46 CRT Witness (the TV) · FX-37 Ghost Dissolve (the guest scene dissolving into the real wide) · FX-15 Red Ink Bleed (ruin: ink across the inventory) · FX-71 Funnel Count + FX-69 Lone accent bar (the tally of a long time) · FX-55 Red Pen Underline (the hero word REACT) · FX-80 Black-Beat Ident (a one-beat dip as the vault bolts) · FX-38 Hard Push (the YouTube look's whip).
- **Not yet used on any Onyx sample:** FX-21/23 as a whole drawn set, FX-44, FX-47 door/vault, FX-71 tally. **Leaned on by the last four builds (Tyso, Prithvi, Triggernometry, Gypsytales):** PD archival stills, seat/table icon sets, keyed-wall VFX, quote cards. This one uses none of them (no stills exist for this story and nothing is downloaded: drawn B-roll only).

### What is better than the last (every video beats the last)
1. The cut is proved per segment against the transcript's own source audio (13/13, +-0.34 ms), not just spot windows.
2. A **trap in the pull** is found and fixed at the source: the section's video starts 7.879 s after its audio but ffprobe says 0, so `splice.sh` would have run the picture 7.9 s ahead; remuxed so both start at 0 and re-proved (xcorr 6 windows, spread 0.17 ms).
3. **One drawn world, noun by noun** (door, mat, poster, TV, couch, guest, ruin, vault, tally) in the YouTube look's "illustrate every noun" rule and the Instagram look's minimal glass, instead of the stills and icon sets of the last four.
4. **The jump cut in the footage (frame 601) is designed away in the picture**, found by measuring the base by frame index.
5. A human close: the last 1.9 s are Harvey's face on "how you react", the hero word underlined in the accent, no CTA.
6. Head-locked across all ten same-camera joints (one zoom per camera, face-tracked), checked on the exports.

### Look decisions
- **Order:** Instagram first (their Reels median 14,450 vs Shorts 2,644; the same moment already ran as their Reel DfV6jo7g00C at 12.8K), YouTube second.
- **Instagram builder:** a per-job engine (`build/`, per-frame PIL like Prithvi's `build_v2.py` and Tyso's scene builders), NOT the shared kit's v2 default: the kit's `stack` captions land word by word, which breaks Affan's IG rule (one whole ~4-word line with a subtle eased rise), and its cards are template widgets, the look Affan called watered down on 12-07. Kept from the kit's v2 look: window 1044x900 at x18,y510, r64, black bars, Cormorant / Plex Mono / Unbounded fonts, dark-glass cards. Base = the plain 30 fps cut (the kit's Topaz-base input is not used); export gate = 1026 frames.
- **YouTube builder:** the same engine in the Sean Ryan layout (full-bleed 9:16, SPLIT for face + noun, drawn full-bleed B-roll for every noun, Anton caps just under the lips, whip on camera / scene changes only, show-name watermark).
- **Accent** (no show colour exists): warm coral-amber #FF8B4D with cream #FFF1E0, taken from the set's brick and lamp light so the graphics read as native to the room.
- **Which look is the AFTER in the review:** the Instagram sample (their Reel-first priority); the YouTube look is delivered alongside.

### Graphics plan (events, anchored to measured word onsets; output seconds; both looks render the same events in their own layout)
| # | t | words | event |
|---|---|---|---|
| E1 | 0.10-3.0 | "never for yourself / for someone else" | **HOOK, claim only**: COMING OUT IS FOR SOMEONE ELSE (key word coloured); no credit line |
| E2 | 4.2-7.0 | cut back to Harvey | **LABEL** HARVEY GUILLEN / WHAT WE DO IN THE SHADOWS (Kin-Tag name stack; only once Harvey is on screen) |
| E3 | 4.4-6.9 | "nagging / tell me / boys or girls?" | **THE NAGGING**: three drawn "?" speech bubbles pop one by one |
| E4 | 7.6-9.6 | "the word coming out ... reword it" | **COMING OUT** over the racked picture; the strike draws through it on "reword" |
| E5 | 10.4-12.2 | "It's letting you in" | **CARD COMING OUT -> LETTING YOU IN**: struck word, arrow draws, LETTING YOU IN lands on "letting" |
| E6 | 12.2-14.2 | "open the door to my house" | **DOOR** opens onto warm light on "open", the HOUSE outline draws on "house" |
| E7 | 14.4-15.7 | "watch your feet, clean your feet" | **THE MAT**: a doormat, two footprints, a wipe sweep |
| E8 | 15.8-17.2 | "this is my Britney poster" | **POSTER**: a framed halftone portrait, pointer tag BRITNEY POSTER |
| E9 | 17.4-19.8 | "my TV / my couch / this is me" | **THE HOUSE TOUR** chips: TV (CRT), COUCH, then ME lights up |
| E10 | 19.97-21.2 | "oh, you are queer" | **THE GUEST** walks in (pointer tag), warm light; **covers the frame-601 jump**, dissolves into the real wide (FX-37) |
| E11 | 21.2-22.5 | "this is beautiful" | the real wide two-shot, captions only |
| E12 | 23.3-26.0 | "walk into your space and ruin everything" | **RUIN**: muddy prints cross the room, the inventory chips grey out and an ink blot bleeds over them on "ruin" |
| E13 | 26.7-28.9 | "close that door, lock the vault" | **THE VAULT**: door shuts, the wheel spins, bolts slide, a one-beat black dip |
| E14 | 29.0-30.9 | "for a long time" | **THE TALLY**: day marks draw across, grouped in fives |
| E15 | 31.0-32.4 | "when someone lets you in" | the vault wheel turns back, the door opens a crack of light |
| E16 | 33.2-34.2 | "how you react" | Harvey's face; **REACT** gets the accent underline; nothing else |
Density: 15 designed events in 34.2 s (4.4 per 10 s), none more than 3.3 s apart. Face cam never > ~4 s without an overlay: the longest bare-face stretch is 22.5-23.3 (0.8 s) and 33.2-34.2.

### Teardown: their Short `2ghBQbfUBQg` (52 s, 608x1080) vs ours
| | their Short | this sample |
|---|---|---|
| Opening claim | "Coming out is never for yourself. It's with the person." (the claim is garbled) | "coming out is never for yourself, it's for someone else", said cleanly |
| WHY | absent (never says why) | the nagging line: "someone nagging you, tell me, do you like boys or girls?" |
| The reword | said, no card | the **COMING OUT -> LETTING YOU IN** card on the word |
| The house | said over a head crop; the TV and couch are only captions | every noun drawn: door, house, mat, poster, TV, couch, me |
| The ending | runs on to "and what you do after that" + Joseph "I like that a lot." | ends on "how you react" (Affan 12-09), no Comic-Con story |
| Picture | one raw 9:16 crop of Harvey, a wide + Joseph split, no graphics | both looks, head-locked, drawn B-roll |
| Captions | cyan strip, full stops and commas ("YOURSELF.", "THE WINDOW,") | whole lines, only ! ? and quotes, one constant base y just under the lips |
| Sound | voice only | one crisp Epidemic swish per entrance, no music bed |
| Label | none | HARVEY GUILLEN, WHAT WE DO IN THE SHADOWS (from the episode title) |
| Length | 52 s | 34.2 s (Affan's "about 32 s" + 2.2 s: no word added, pauses over ~0.4 s tightened to ~0.2 s) |

## Approved sequence (word for word from `research/onyx-samples-1209/hyperfixated/_DIOxH4muDU/transcript/words.json`, extracted by `research/onyx-samples-1209/seqtext.py`; times are in the source episode)
### hyperfixated / APPROVED (Affan 12-09)
- **1 HOOK** [ep 14:05.73-14:08.90] (3.2 s)
  HARVEY: "i always say that coming out is never for yourself it's for someone else"
  _Label: HARVEY GUILLEN, WHAT WE DO IN THE SHADOWS._
- **2 WHY** [ep 14:10.04-14:13.50] (3.3 s)
  HARVEY: "because coming out is always someone nagging you like tell me do you like boys or girls"
  _[CUT 853.52-859.61 'come on tell me tell me i won't tell anyone / or your parents like dropping hints like, you know, why aren't you going on a date, blah, blah.'] One example is enough; the second ended on a comma._
- **3 THE REWORD** [ep 14:24.01-14:29.21] (4.7 s)
  HARVEY: "So I don't like the word coming out or the phrase coming out. I like to reword it. It's not coming out. It's letting you in."
  _Card: COMING OUT -> LETTING YOU IN_
- **4 THE HOUSE** [ep 14:37.02-14:45.66] (7.8 s)
  HARVEY: "so when i let you in and i open the door to my house and i say watch your feet please clean your feet this is my Britney poster this is my tv this is my couch this is me"
- **5** [ep 14:52.36-14:55.22 + 14:55.58-15:05.08] (10.2 s)
  HARVEY: "and you're like oh you are queer this is beautiful this is great"
  HARVEY: "but some people walk into your space and ruin everything and you close that door and you lock the vault and you don't let anyone into your space for a long time"
  _[CUT 886.02-892.34 'and then you look around like yeah and you see how they live ... who they are as a person'] [CUT 901.78-902.72 'and you look out the window']._
- **6 END (Affan 12-09: end at 'how you react', no Comic-Con story)** [ep 15:05.54-15:08.40] (2.9 s)
  HARVEY: "so when someone lets you in be very careful how you react"
  _Ends on 'how you react' (15:08.40); 'and what you do after that' and the 16:09 story are out._
  = about 32.0 s

The spec in `research/onyx-samples-1209/spec.json` (show `hyperfixated`, version `APPROVED (Affan 12-09)`) is the machine-readable source of these spans. Use it; never retype the words.

## Research notes (from `research/onyx-samples-1209/show_notes/hyperfixated.md`)
## 4. Hyperfixated with Joseph Shepherd: Harvey Guillén, "It's not coming out. It's letting you in."
**Permitted Short:** `2ghBQbfUBQg`, 0:52, 4,252 views at pull (#10 of their last 29 Shorts; their median is 2,644, so 1.6x).
**Source episode:** `_DIOxH4muDU` (#20), 3,762 views at pull.
**Their condition:** none ("Yep that works!").

**Their Short (transcript + frames):** Harvey and Joseph with captions. It opens on "Coming out is never for yourself. It's with the person." and goes straight to the reword, the house and the vault. It ends on "So when someone lets you in, be very careful how you react" / JOSEPH "I like that a lot." It's strong on the idea, but it never says WHY coming out is for someone else, and there's no human payoff.

**Ours:**
- **Opening:** the same thesis line as theirs, said cleanly ("i always say that coming out is never for yourself it's for someone else"; theirs is garbled at "It's with the person"). Then the WHY they skip (people nagging "do you like boys or girls", parents dropping hints), then the reword, the house and the vault.
- **End:** the story two minutes later in the same episode. A married man with kids saw a character Harvey played, came to a Comic-Con and said he'd told his wife of 30 years he thinks he's gay: "and I've never been happier." The idea, then the proof it works.
- **Label source:** the episode's own title, "Harvey Guillén (What We Do in the Shadows)", and the press (Guillermo de la Cruz, 2019-2024).
- **Other tellings:** "let you in" is his own repeated phrase (FanX 2023 headline: "People don't come out, they let you in"; a BuzzFeed interview). The coinage "inviting in" belongs to Sekneh Hammoud (2007), so no card credits him with inventing it.
- **Speakers:** all of A is Harvey (the episode's guest frames); Joseph appears only in variant B.
- **[ASR] checked:** a tight re-read (asr/hyperfixated.txt) confirms "comic con", "my wife of 30 years", "I've never been happier" and "she didn't push him". "brittany" is fixed to Britney.
- **Audio:** speech -17 to -20 dBFS, floor -35 to -50 dBFS, clean.

- **Their Instagram reel of the same moment:** DfV6jo7g00C (11-05), "It's not coming out. It's letting you in.", 12.8K views against a 14,450 Reels median.

## Sources
| What | ID / file | Notes |
|---|---|---|
| Their permitted Short | `2ghBQbfUBQg` → `research/onyx-samples-1209/hyperfixated/2ghBQbfUBQg/raw/` | 608x1080; the BEFORE in the review |
| Source episode | `_DIOxH4muDU` → `research/onyx-samples-1209/hyperfixated/_DIOxH4muDU/raw/` (audio) + `transcript/words.json` | the HQ video sections are still to be pulled |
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

## BUILD LOG: downloads (logged BEFORE each pull; Sonnet build session 2026-12-09)
Affan's build message (12-09) names both: "pull the HQ video sections for the approved spans yourself ... through `pace.sh youtube`, one stream, 180 s apart" and "One refined, crisp Epidemic SFX per entrance". Nothing else is downloaded (no stock footage, no music, no photos).
| # | What | Source | Size / status |
|---|---|---|---|
| v1 | HQ video section 14:00-15:12 (episode 840-912 s) of `_DIOxH4muDU`, best format ≤ 2160p + best audio, mkv, `work/raw-orig/` | yt-dlp via `projects/_onyx-batch2-2026-10/pace.sh youtube` (queued 21:12 PST behind 6 other sessions; log `work/raw-orig/pull.140000_151200.log`) | one section covers every approved span (845.67-908.37 s) with 5 s margins; size pending |
| s1-s14 | Fresh Epidemic SFX set for THIS job, WAV 24-bit/96k, saved in `sfx/` (never the shared `assets/sfx/epidemic/` pool). **6 first-pass takes** (screened by the crisp-cut measure, `work/sfx/sfx_scan.py`; only Soft Short 02 passed whole, Generic Air passes with a forced 0.13 s pre-crest, the other four failed: Soft Airy attack 0.22, Swoosh Light 0.39, Bright Flyby 87 % above 6 kHz, Office Style 02 tonal 14.1 + 38 % hiss): Designed Whoosh Soft Airy `073cf199`; Whoosh Soft Short 02 `e62847da`; Whoosh Designed Generic Air `c406a00b`; Whoosh Designed Swoosh Light `c52cf22f`; Swish Short Bright Fast Flyby `93505bfe`; Swish Short Office Style 02 `6a3cac7d`. **+8 takes re-downloaded by id because they already passed the same measure on the Tyso v5 build** (`projects/tyso-sal-monopoly-puns/sfx/SOURCES.md`): Stick Fast Swipe Through Air 02 `66d23571`; Wood Pole Thin Swing 02 `5ea15380`; Stick Swing Swish 02 `338b7a5b`; Cloth Jacket Sports Gear Fast Single `b4c664b4`; Cloth Trousers Shake `ee145111`; Wind Cool Short 02 `0dd68a32`; Wind Soft Short 01 `7bb9a5be`; Organic Wind Soft Short `808aa0f8`. Not requested (not needed, 12 passing slices cover the cue list): Soft Long 01, Swoosh Wide, Fight Cloth Arm Whoosh x2, Cloth Movement Fast 02. All 12 crisp slices (`sfx/crisp/*.wav`, `sfx/crisp/slices.json`, cut by `work/sfx/sound.py`: HP 150 Hz x2, onset-30 dB to crest + 0.20 s, 0.13 s quarter-sine fade, peak -1 dBFS) measure attack <= 0.14 s, tonal p90 10.3-12.9, > 6 kHz <= 1.9 %. | 14 WAVs, 13575452 bytes (13.6 MB), 21:24-21:30 PST, ids above |
