# BRIEF: gypsytales-jalin-secret-is-love (Onyx sample, a YES)

## ▶ STATUS: resume here (2026-12-08, build session): v5 DONE (sound only), NOT SENT
- **v5 (Affan's "sfx are still cheap sounding", via the Onyx hub):** `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.yt.v5.mp4`
  (md5 0b2d6d6f…), next to the untouched v4 (`...yt.v4.mp4`) and v3 final. Only the sound changed: v4's 18 library cues (impacts, booms,
  thuds, swells, a reverse cymbal, foley) became 10 crisp swishes from a fresh Epidemic pull (Affan approved the downloads in chat),
  one per graphic entrance, 19-21 dB under the voice beside it. Gates: RUN.md ▶ STATUS and § B9. The BEFORE/AFTER review still shows v3.
- **Open for Affan (the first blocks SENDING):** every graphic is their Short's footage, which needs his yes (the beat-2 yes/no is still open); an HQ poster (no network
  here, so the card is built from their tale-of-the-tape); "UFC 234" kept off the card (SEQUENCE: no event number); whether the HE WALKED
  AWAY label keeps its cloth swish (the hub's silent list names "stamps").
- What v5 does better than v4: one sound family instead of eight kinds, 8 fewer cues, every cue measured (attack <= 0.14 s, gone
  <= 0.16 s after its crest, tonal p90 <= 12.6) and set against the voice beside it, not the global peak.
- Nothing sent, nothing committed.

## Catalog pass and what v4 does better (2026-12-07)
- Catalog pass: `work/v4/GRAPHICS-PLAN-v4.md` (research/effects-catalog, 137/137 stills viewed; the moves chosen per beat).
- Better than v3: v3 had 2 labels and a hook over a talking head. v4 opens on the fight card (Jalin on the card with Adesanya vs Silva
  on frame 1), has a graphic in every beat (13 groups: cutaways, a trading card, a quote card, a "love" montage of his own fights and
  training, the quote echo, his walk-off and his return), and an SFX on every entrance (18 cues).

## Who and what
- **Show:** Gypsy Tales, Chapter 427, "Jalin Turner QUIT the UFC... Here's Why He's Coming BACK!" (`j6e7umYbh80`). The host
  said YES.
- **Their Short (permitted):** `nVjeT0iZt9M`, "Anderson Silva Told Jalin Turner the SECRET to Fighting!" (1:29, 1,699 views on 4 Dec, info.json). It is
  2:09:38-2:12:25 of the episode: produced, with green captions, fight footage and a tale-of-the-tape card. It ends flat.
- **Ours:** the same Silva story, plus the loop the episode closes 32 minutes later. He walked away because the love was gone, and now
  it's back. Planned at about 40 s (37.3 s of speech plus about 3 s of fight hold). Built at 38.46 s: no inset exists at beat 2,
  so there is no hold (see ▶ STATUS).
  - **SEQUENCE.md = section 4, MAIN table only.** H2/O2 and L1+ are NOT approved.

## Look
- **The YouTube look (default):** `presets/youtube-shorts/onyx-samples-youtube/`. Read its README, PLAYBOOK and
  CLIENT-SHORT-RECIPE, and the docstrings in `kit/yt_*.py`.
- **Why:** PLAYBOOK § 0 rule 1. Their Instagram reels median is 35.0K. Affan can override with one word.

## Inputs (copied from `research/onyx-samples-1204/gypsy-tales/`)
- `source/j6e7umYbh80.mkv`: the whole episode, audio only.
- `source/words.json`: WhisperX large-v3, 4 MB.
- `proxy/j6e7umYbh80.7830.mp4`: 854x480 at **23.976**, episode 2:10:30-2:12:00. Measure its offset by xcorr.
- `proxy/j6e7umYbh80.9830.mp4`: 854x480 at 23.976, episode 2:43:50-2:44:40.
- **NO proxy picture exists for beat 2** (2:09:42.51-43.95, the fight inset).
  - Their Short covers it (`reference/nVjeT0iZt9M.mp4`, 608x1080 at 23.976, transcript `reference/nVjeT0iZt9M.words.json`).
  - Plan the inset from their Short's frames. The final pull covers it.
- **Final footage, from the hub:** three short sections: 2:09:38-2:09:50, 2:10:56-2:11:56 and 2:43:56-2:44:29.
- **Three raw files, so three T0s** (BUILD-COMMON § 3.2): one T0 per file, or one concatenated raw with a written time map.
  Check `splice.sh`'s header before you pick. In Phase A the audio comes straight from `source/` (episode time).

## Job-specific checks
- **Speakers:** JALIN (Monster cap, glasses, headphones) and the HOST (long hair, beard).
  - The host's lines are beat 3 "Who else was on that card?" and beat 4 "Bro, Anderson Silva tells you the secret is love. You
    listen."
  - His mouth was seen moving in 4 frames, 2:11:38.0-2:11:40.2.
- **Beat 2 (the fight inset):**
  - The episode's own fight inset, made big, with about a 3 s hold.
  - Measure the inset's real size in the 4K/1080 raw. If scaling it up would make it soft, play it at native size or under, as a
    sharp panel over a blurred copy (Affan: no upscaling of faces).
  - Check its edge frames for UFC promo graphics.
  - Third-party rule: no silence over 2 s inside it.
- **Beat 3:** four pieces, joined at the word edges SEQUENCE.md gives. Caption "Anderson Silva" (the ASR heard "at silver").
- **Graphics:**
  - label **ADESANYA VS SILVA**;
  - hook card **ANDERSON SILVA TOLD HIM ONE THING**;
  - caption key **LOVE**;
  - tag **HE WALKED AWAY** on beat 7.
  - Names only on screen: no year and no event number.
- **The button:**
  - "back" ends at 2:44:26.55 and the next word starts at 2:44:26.93. Cut inside that 0.38 s gap.
  - **Fallback**, only if his pitch measurably runs on: end on "So then I had to step away." with NOW THE LOVE IS BACK as type on
    the last hold.
- **Frame rate:** the final is native 23.976 (probe `raw/`).

## Outputs
- `outputs/gypsytales-jalin-secret-is-love.sample-yt.final.mp4`
- `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.yt.final.mp4`
- the BEFORE/AFTER review: `X:\Claude Projects\Exports\gypsytales-jalin-secret-is-love.review-ba.mp4`
