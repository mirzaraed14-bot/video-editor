# BRIEF: triggernometry-biggar-abolition (Onyx sample, a YES)

## ▶ STATUS: resume here (2026-12-08, build session): v2 DONE, delivered, NOT SENT (v1 below stays delivered)
- **v2:** `X:\Claude Projects\Exports\triggernometry-biggar-abolition.yt.v2.final.mp4` (md5 9cc0d3c9... = build v19, 50.5 s, -12.1 LUFS / -1.7 dBTP,
  AAC 388k) + review `X:\Claude Projects\Exports\triggernometry-biggar-abolition.review-ba.v2.mp4` (md5 59202d2c...; qc_ba: 1 check flagged, a tie, proved in sync by `work/qa/ba_sync_probe_v19.txt`). Archival stills, 3 motion
  graphics, 11 entrances each with one fresh-pull crisp swish. Full record: `RUN.md` ▶ STATUS + § 8.
- **v1:**
- Sample: `X:\Claude Projects\Exports\triggernometry-biggar-abolition.yt.final.mp4` (50.5 s, -12.1 LUFS / -1.7 dBTP; gates PASS except AAC 247,936 b/s vs the >= 256k rule, see RUN.md ▶ STATUS).
  Review: `X:\Claude Projects\Exports\triggernometry-biggar-abolition.review-ba.mp4` (92.1 s, qc_ba ALL PASS). Full record: `RUN.md` ▶ STATUS + § 7.
- One Opus cold read + one fix round (the review's captions callout). Open for Affan's ear: "worth of, mm, enslaving".

## Catalog pass (v2, 2026-12-07, after Affan's "watered down" note)
Read all of `research/effects-catalog/CATALOG.md` (FX-01..81) and looked at the four reference sheets (`_catalog_sheet_1-4.jpg`,
every reference still), plus `presets/youtube-shorts/scott-clary/UPGRADES.md` (the kit effects already built) and ENGINE.md.
- **Fits this Short (a history argument, one seated guest):** FX-29 Float Frame / FX-34 push on real period documents (the Brookes
  plan, the House of Commons 1808 and 1833), FX-14 painted plate push (Wright of Derby's Orrery for "Enlightenment views"), FX-33
  Dust Void Drop (the Wedgwood medallion: `workflows/void-drop.py`), FX-24 / FX-69 a dark map where only the named places light (Brazil,
  Africa, Malaysia), FX-27 Red Word Quote on the button, FX-71 Funnel Count on "200 years".
- **Not used on this channel's samples yet:** all of the above; v1 had only the hook card, the 1807/1833 card and the captions.
- **What v1 leaned on:** a talking head with captions and one card, which is the "watered down" Affan named.
- **Better than the last one:** every beat now carries a real, nameable receipt or a measured motion graphic; no stock, no AI pictures.
- **Rejected:** FX-13 depth type (killed on a close head, UPGRADES), route lines on the map (they read as a voyage he does not claim),
  a Britain-only lit map on "among the first states" (it would claim first/alone), typeset look-alike Acts (no real scan found).
Plan: `work/plan/graphics-v2.md`.

## Who and what
- **Show:** Triggernometry, "The Truth About Colonialism with Nigel Biggar" (`SWQ7uteBFWU`, 2023-03-26, 63:37). The host said YES.
- **Their Short (permitted):** `4t4Cc-4qV2Y`, "The Truth About Slavery - Nigel Biggar" (1:27, 48,955 views). It is 16:19.93-17:49.15
  of the episode, word for word.
- **Ours:** the belief he turns (just BEFORE their Short), their argument, the button "No other state had done that before.", and
  the closer that answers the objection. About 52 s once his long pauses are cut to about 0.4 s.
  - **SEQUENCE.md = section 2, MAIN table only.** H2, O2 and L2 are NOT approved.

## Look
- **The YouTube look (default):** `presets/youtube-shorts/onyx-samples-youtube/`. Read its README, PLAYBOOK and
  CLIENT-SHORT-RECIPE, and the docstrings in `kit/yt_*.py`.
- **Why:** PLAYBOOK § 0 rule 1. Their Instagram reels median is 29.4K. Affan can override with one word.

## Inputs (copied from `research/onyx-samples-1204/triggernometry/`)
- `source/SWQ7uteBFWU.mp4`: the whole episode, audio only (AAC).
- `source/words.json`: WhisperX large-v3.
- `proxy/SWQ7uteBFWU.968.mp4`: 854x480 at 29.97, from about 968 s. Measure its offset by xcorr.
  12-frame sheet: `research/onyx-samples-1204/triggernometry/SWQ7uteBFWU/pic/s_trig.jpg`.
- `reference/4t4Cc-4qV2Y.mp4`: their Short, 608x1080 AV1 at 25 fps. Its transcript is `reference/4t4Cc-4qV2Y.words.json`.
- **Final footage, from the hub:** episode 16:10-18:51.

## Job-specific checks
- **Pauses:** cut them to about 0.4 s:
  - 5 pauses of 0.9-1.5 s in beat 2;
  - 2 of 1.7-2.3 s in beat 3;
  - the 1.6 s one in beat 5.

  Never a word. Target about 52 s, cap 55 s.
- **Beats 3-4** are one continuous run (17:29.81-17:51.33).
- **Cards:**
  - **1807: SLAVE TRADE ACT**, then **1833: SLAVERY ABOLITION ACT**, anchored on "abolish the slave trade" and "abolish slavery";
  - hook card **WHAT WAS ACTUALLY EXCEPTIONAL**;
  - caption keys EXCEPTIONAL and QUESTIONED ON PRINCIPLE.

  Nothing else in type: the cards name the ACTS, not the years they took effect.
- **Beat 4 picture** (17:49.7) is the WIDE three-shot. Taking Biggar out of it is about a 1.8x crop from 1080p, and less from 4K.
  - Measure sharpness on the final raw.
  - Fallback (SEQUENCE.md): a slow push-in over the wide.
- **Picture:**
  - beat 1: Biggar on the brick angle;
  - beat 3: opens on the two hosts listening (17:30), then Biggar;
  - beat 5: Biggar close, on the green-wall angle.
- **Out:** a hard out on "elsewhere."
- **"as I said"** in beat 3 stays: it is approved as spoken.

## Outputs
- `outputs/triggernometry-biggar-abolition.sample-yt.final.mp4`
- `X:\Claude Projects\Exports\triggernometry-biggar-abolition.yt.final.mp4`
- the BEFORE/AFTER review: `X:\Claude Projects\Exports\triggernometry-biggar-abolition.review-ba.mp4`
