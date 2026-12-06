# BRIEF: tyso-sal-monopoly-puns (Onyx sample, a YES)

## ▶ STATUS: resume here (2026-12-05, hub)
- **Sequence APPROVED** by Affan on 2026-12-05. Build chip offered by the hub (not started yet). Phase A (no network) is next.
- Final footage NOT on disk: YouTube is blocked until Affan clears it. The hub pulls it later and writes `raw/PULLED.txt`.
- Read `projects/_onyx-batch-2026-12-05/BUILD-COMMON.md` first (the rules, both phases, the gates), then `SEQUENCE.md`.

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
