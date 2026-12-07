# BRIEF: megynkelly-harry-whiskey (Onyx sample, a YES)

## ▶ STATUS: resume here (2026-12-07, build session) — v5 (GRAPHICS v2) DONE, NOT SENT; v4 kept next to it
- After the "watered down" note: v5 = the same cut with the graphics layer rebuilt (§ "Catalog pass + graphics v2" below).
  Sample `X:\Claude Projects\Exports\megynkelly-harry-whiskey.yt.v5.mp4`, review `...review-ba.v5.mp4`; the v4 files keep their names.
  Every gate PASS, one Opus cold read + one fix round. Record, credits and open items: `RUN.md` ▶ STATUS + § B6.

## Who and what
- **Show:** The Megyn Kelly Show, the 11-24 Meghan & Harry segment (`dydcv6O1bKM`). The host said YES.
- **Their Short (permitted):** `JDN5VZVJYIg`, "Megyn Kelly LAUGHS at Viral Clip of Prince Harry Taking a Shot of Whiskey" (1:08,
  187,511 views). It is 11:16-12:23 of the segment, in a white branded template with the ITV clip as a small inset.
- **Ours:** the ITV clip made BIG, and the payoff she tells right after their Short ends: the dog bowl from Spare. About 54 s, close
  to the 55 s cap.
  - **SEQUENCE.md = section 3, MAIN table only.** H2/O2 and L2 are NOT approved.

## Look
- **The YouTube look (default):** `presets/youtube-shorts/onyx-samples-youtube/`. Read its README, PLAYBOOK and
  CLIENT-SHORT-RECIPE, and the docstrings in `kit/yt_*.py`.
- **Open with Affan:** her Instagram reels median is 238K. If he says "Instagram", switch the look before the graphics plan.

## Inputs (copied from `research/onyx-samples-1204/megyn-kelly/`)
- `source/dydcv6O1bKM.mkv`: the whole segment, audio only.
- `source/words.json`: WhisperX large-v3.
- `proxy/dydcv6O1bKM.660.mp4`: 854x480 at 29.97, from about 660 s. Measure its offset by xcorr.
- `reference/JDN5VZVJYIg.mp4`: their Short, 608x1080 AV1. Its transcript is `reference/JDN5VZVJYIg.words.json`.
- **Final footage, from the hub:** 11:14-13:03.

## Job-specific checks
- **Beat 2:**
  - The valley after "tough." is at 11:29.10-11:29.26.
  - The 1.08 s pause before "Couldn't" may be tightened, never a word.
- **Beat 3 (THE CLIP)**, the ITV clip:
  - cropped BIG on Harry;
  - the ITV lower third and the QR code cropped OUT;
  - two pieces: 11:38.44-11:43.0, then 11:55.5-11:58.3; the cake talk between them is skipped.
  - 11:55.5-11:58.3 has no words (the chef leans in). Measure the RMS. If it's silent for more than 2 s, trim it to ≤ 2 s (the
    third-party clip rule).
  - Check the clip's edge frames for station graphics.
- **Beat 4:**
  - In-point 12:03.75 (valley 12:03.74). KEEP the burst at 12:03.80 that the transcript missed.
  - Out valley 12:10.86-12:11.04.
- **Beat 5:**
  - Out valley 12:27.40-12:27.46: 60 ms at -50 dB, tight.
  - If the joint into beat 6 clicks or reads wrong, use the fallback exactly as SEQUENCE.md gives it: end beat 5 on "He's such a
    tough guy.", put up the card IN HIS BOOK, SPARE:, and start beat 6 at "William came over," (12:39.50).
- **Beat 6:** one continuous run. Hard out on "horror." (valley 13:00.26).
- **Cards:**
  - hook card **PRINCE HARRY VS ONE SHOT OF WHISKEY**;
  - book card **SPARE (2023)**.

  No date on screen. "Says he's going to fight in Ukraine" is spoken only, never typed.
- **Length:** at about 54 s, tighten pauses only if it lands over 55 s.

## Outputs
- `outputs/megynkelly-harry-whiskey.sample-yt.final.mp4`
- `X:\Claude Projects\Exports\megynkelly-harry-whiskey.yt.final.mp4`
- the BEFORE/AFTER review: `X:\Claude Projects\Exports\megynkelly-harry-whiskey.review-ba.mp4`

## Catalog pass + graphics v2 (2026-12-07, Affan via the Onyx hub: "these shorts all look so watered down ... no cool overlays or motion graphics or creative visual effects, how we do it for Scott Clary")
He named the STYLE: the approved cut (lines, order, length, 54.25 s) stays; only the graphics layer is rebuilt. Read: scott-clary ENGINE + UPGRADES,
BUILD-COMMON (new "Graphics density" paragraph), CLIENT-SHORT-RECIPE, and every still + strip of `research/effects-catalog/shots/` (137 images, as
contact sheets `work/fx2/`). v4 had ONE face cam run of 14.9 s and one of 32.8 s: the face-cam rule (<= ~4 s without an overlay) failed by miles.
- **Moves that fit:** FX-56 CRT witness TV (the This Morning set on a TV), FX-29 float frame (real photos never fill the screen), FX-41 year ghost
  (2019, a SEQUENCE fact), FX-23 pointer tags (names she says), FX-11 rival colour split (William vs Harry, the shove), FX-33 dust-void drop (the
  dog bowl drops and SHATTERS), FX-69 lone bar (a no-number bar chart: everyone listening vs Harry), FX-37 ghost dissolve (the uniform into the
  head-down frame), FX-73 reprise (the shatter replays on "the dog bowl broke"), FX-22 colour as story (B&W on "Oh, the horror"), DOC card (the real
  Spare book, CC0 photo) + the SPARE (2023) stamp, kit prop (Harry's photo card whips in on "this guy"), split frame 1 (Megyn over the ITV still).
- **Not yet used on this channel set (Onyx YT samples):** the CRT TV, the year ghost, the rival split + shove, the shatter + its reprise, the
  no-number bar chart.
- **What the last sample leaned on:** captions + one hook card + one stamp (this job's v4). This version beats it on density (an overlay or a new
  scene at least every ~3 s), real photos of every person she names, and two bespoke motion pieces (the shove, the shatter).
- **Sources:** Wikimedia via en.wikipedia (licences + authors in `work/stills2/SOURCES.tsv`; CC BY / BY-SA need credit in the description). The
  Mixkit toast clip was NOT fetched (the download was refused by the permission check); that beat is drawn instead.
- **Plan (output frames, 29.97 fps; edges on word starts - 4 or on the base cut's own jump cuts 218 / 371 / 860):**
  s01 SPLIT 0-99 Megyn over the ITV still of Harry raising the glass (hook card on it) | s02 B 99-218 CRT TV: the This Morning set, THIS MORNING chip
  on "This Morning" | s03 A 218-302 + prop: Harry photo card PRINCE HARRY on "guy" | s04 B 302-371 Harry in army kit (float frame) | s05 A 371-447 |
  s06-s09 the ITV clip (unchanged) + an ITV / THIS MORNING source tag | s10 SPLIT 642-860 Megyn over: REPLAY of his head-down moment, then the
  bar chart EVERYONE LISTENING vs PRINCE HARRY | s11 B 860-919 Harry in uniform -> ghost into the head-down frame | s12 A 919-947 | s13 DOC
  947-998 the Spare book + SPARE (2023) | s14 B 998-1059 William + 2019 | s15 B 1059-1228 the board: William, Meghan, Kate, Harry land on their names
  | s16 B 1228-1374 rival split, the shove, Harry falls backward | s17 B 1374-1444 the dog bowl drops and shatters on "broke" | s18 SPLIT 1444-1590
  Megyn over the shove reprise, then the shatter replay on "broke" | s19 A 1590-1626 B&W on "Oh, the horror."
- **As built:** s14 is ONE drawn story clip (998-1444: 2019, the board, the rival split + shove, the bowl), then the s15 SPLIT reprise and
  s16 A. The shot list and everything else are in `RUN.md` § B6.

