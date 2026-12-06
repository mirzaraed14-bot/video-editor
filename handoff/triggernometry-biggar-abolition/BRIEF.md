# BRIEF: triggernometry-biggar-abolition (Onyx sample, a YES)

## ▶ STATUS: resume here (2026-12-05, hub)
- **Sequence APPROVED** by Affan on 2026-12-05. Build chip offered by the hub (not started yet). Phase A (no network) is next.
- Final footage NOT on disk: YouTube is blocked until Affan clears it. The hub pulls it later and writes `raw/PULLED.txt`.
- Read `projects/_onyx-batch-2026-12-05/BUILD-COMMON.md` first, then `SEQUENCE.md`.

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
