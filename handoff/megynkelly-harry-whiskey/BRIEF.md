# BRIEF: megynkelly-harry-whiskey (Onyx sample, a YES)

## ▶ STATUS: resume here (2026-12-05, hub)
- **Sequence APPROVED** by Affan on 2026-12-05. Build chip offered by the hub (not started yet). Phase A (no network) is next.
- Final footage NOT on disk: YouTube is blocked until Affan clears it. The hub pulls it later and writes `raw/PULLED.txt`.
- Read `projects/_onyx-batch-2026-12-05/BUILD-COMMON.md` first, then `SEQUENCE.md`.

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
