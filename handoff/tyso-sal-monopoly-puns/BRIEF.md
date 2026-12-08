# BRIEF: tyso-sal-monopoly-puns (Onyx sample, a YES)

## ▶ STATUS: resume here (2026-12-08, build session)
- **v5 DONE, NOT SENT** (the SOUND layer rebuilt after Affan's "sfx are still cheap sounding", via the Onyx hub; picture = v4's, byte
  for byte). Sample `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.yt.v5.final.mp4` (md5 771c886456eea293635e8ee73d01c95b) and
  review `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.review-ba.v5.mp4` (md5 a2c851a7f41ee38bb64bc13bd451984a). v5 replaces
  v4's 22 foley/hit cues with 16 crisp swishes from a fresh Epidemic set (`work/plan/sound-v5.md`; RUN.md BUILD LOG v5).
### v4 (2026-12-07)
- **v4 DONE, NOT SENT** (the graphics layer rebuilt after Affan's "watered down" note, via the Onyx hub). Sample
  `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.yt.v4.final.mp4` (43.18 s, md5 d030bec22fb10b7d4343d925bb932a20) and review
  `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.review-ba.v4.mp4` (72.17 s). v3a (`...yt.final.mp4`, `...review-ba.mp4`) kept, untouched.
- v4 = the same cut, voice and captions + 2 full-screen MG scenes, 9 overlay props, the booking-photo VFX and 22 SFX cues (v4's sound, replaced in v5)
  (`work/plan/graphics-v4.md`; RUN.md ▶ STATUS and BUILD LOG v4 V1-V8 have every step).
- Open for Affan: Sal's laughing echo "the other day, yeah" (33.99-34.9 s) uncaptioned; "OR WAS THAT" vs "OR IS THAT"
  undecided (kept as built); Instagram vs YouTube look (YouTube by default).
- Everything on screen is typeset or drawn in code (capture lock); card wording = the classic US cards. Nothing sent, nothing on Drive.
- History: 2026-12-05 sequence APPROVED by Affan; 2026-12-07 Phase A, Phase B (v3a), then v4 on the hub's relay of Affan's note.

## Who and what
- **Show:** Take Your Shoes Off with Rick Glassman, episode #377 with Sal Vulcano (`-pn-smAzC2A`, 84:29). The host said YES to
  using their Short.
- **Their Short (permitted):** `ltaJj17NCuc`, "Straight to jail. Do not pass GO." (1:30). Views, from SEQUENCE.md: 155,020 on
  YouTube; the same cut as an Instagram collab reel did 419K.
- **Ours:** the SAME moment restructured around the room's measured laughs, about 42 s.
  - It runs from the Impractical Jokers cold open, through the pun battle and the beauty-contest card, to "Yeah, it's a monopoly."
  - **SEQUENCE.md = section 1-R2, MAIN table only.**
  - The U insert (the hoe line + "utility sense") is NOT approved. Section 1 (v3) was rejected.

## Look
- **The YouTube look (default):** `presets/youtube-shorts/onyx-samples-youtube/`. Read its README, PLAYBOOK and
  CLIENT-SHORT-RECIPE, and the docstrings in `kit/yt_*.py`.
- **Why it's the default:** PLAYBOOK § 0 rule 1 (the permission email named a YouTube Short), and every recent yes was built in it.
- **Open with Affan:** Rick's Instagram reels median is 195K against about 22K on YouTube Shorts. If he says "Instagram" for this one,
  switch the look before the graphics plan. Phase A steps 1-4 don't depend on the look, so do those first.

## Inputs (copied from `research/onyx-samples-1204/rick-glassman/`)
- `source/-pn-smAzC2A.mkv`: the whole episode, audio only (opus).
- `source/words.json`: WhisperX large-v3 over the whole episode.
- `proxy/-pn-smAzC2A.3448.mp4`: 854x480 at 29.97, from episode 3448 s; sync to the episode audio checked, offset 0.0005 s.
  Speaker frame sheets: `research/onyx-samples-1204/rick-glassman/-pn-smAzC2A/pic/spk/`.
- `reference/ltaJj17NCuc.mp4`: their Short, 608x1080 AV1 at 30 fps. Its transcript is `reference/ltaJj17NCuc.words.json`.
- **Final footage, from the hub:** episode 57:36-1:00:50 (`final-sections.tsv`).

## Job-specific checks (all from SEQUENCE.md; verify each on the audio)
- **Speakers:** RICK and SAL, as SEQUENCE.md's speaker column says. Every line was frame-checked. Name tags go on proven speakers
  only.
- **Beat 1:**
  - The 2.8 s silent gap is digital silence (an edit in their episode). Cut it to 0.3 s.
  - The out valley was measured: "All" starts at 59:28.88.
- **Beat 2:** tighten the holes at 57:43.30-43.88 and 57:44.00-44.84.
- **Beat 3:** cut the 3.2 s gap to 0.8 s, KEEPING the laugh at 58:04.5-05.3.
- **Beat 4:** cut the 1.9 s gap to 0.5 s.
- **Beat 5:**
  - It starts on "What" at 58:29.48 (3509.48 s), with a 10-20 ms fade-in over the faint breath.
  - Hold the laugh 1.0 s.
  - Card: the real Monopoly card, SECOND PRIZE IN A BEAUTY CONTEST: COLLECT $10.
- **Beat 6:**
  - Caption "BALTIC AVENUE" (the ASR heard "Bolduc").
  - Hold the laugh 0.8 s.
- **Beat 7:** hard out, before "I" starts at 60:44.19.
- **Hook card:** A WHOLE CONVERSATION IN MONOPOLY PUNS.
- **Language:** no profanity in the main table.
- **Picture:** a multi-camera studio (two-shot, Sal close-up, Rick angle). Whips only where the camera changes.

## Outputs
- `outputs/tyso-sal-monopoly-puns.sample-yt.final.mp4`
- `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.yt.final.mp4`
- the BEFORE/AFTER review: `X:\Claude Projects\Exports\tyso-sal-monopoly-puns.review-ba.mp4`

## Catalog pass (v4)
Written 2026-12-07, AFTER the v4 build, at the pre-done check: the pass should have come first and did not. Read
`research/effects-catalog/CATALOG.md` and looked at all 137 stills in `research/effects-catalog/shots/` as three contact sheets
(`work/qa/v4/catalog_sheet_1..3.jpg`). **Result: it confirms the v4 choices and changes nothing in the build.**
- **In v4 (the catalog move each graphic is closest to):**
  - FX-55 Red Pen Underline: the strike on the $200 (G9), one mark only.
  - FX-63 Tilted Board Title: the G4 board tilting flat into the scene.
  - FX-65 Team Banner Bars: the G11 colour plates that slam in and merge.
  - FX-11 Rival Colour Split: the orange CHANCE deck vs the yellow COMMUNITY CHEST deck (G6/G7).
  - FX-24 Red Dash Map: the G5 street map with the pin on the named place.
  - FX-33 Dust Void Drop: the $200 bill isolated on the felt.
  - FX-76 Freeze & Talk: the booking-photo freeze under Sal's first words.
  - FX-54 (rebuilt, never screenshotted): the GO TO JAIL card and the TITLE DEED are typeset in code.
  - FX-58 Speaker-Coded Subs and FX-23 / FX-42 name tags: the kit's captions (Rick white, Sal yellow) and tags.
- **Not used, and why:** FX-13 Depth-Sandwich Type (needs a per-shot matte, and it was killed on a close talking head in the Scott
  ledger, `presets/youtube-shorts/scott-clary/UPGRADES.md` § Killed); FX-81 stepped low fps (an AW long-form lock); FX-15 Red Ink Bleed
  and FX-71 Funnel Count (no beat in this sequence fits them).
- **Density** (BUILD-COMMON § Graphics density, re-read): overlays run through the whole Short; the longest bare face stretch is 3.3 s.
- **What v4 adds over v3a:** the two full-screen MG scenes (board, bill), 9 overlay props, the booking-photo VFX and 22 SFX cues.
