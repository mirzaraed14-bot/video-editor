# RUN: Good Night with Ben Gleib sample, "Same behavior, different reactions?" (job goodnight-same-behavior)

## ▶ STATUS 2026-12-02: DONE, Onyx Editor told. Nothing sent, no email, no commit.
- **Sample (YouTube look, native 30 fps, no Topaz, no bed):** `outputs/goodnight-same-behavior.sample-yt.final.mp4` (= v4, 6 designed graphics), copy `X:\Claude Projects\Exports\goodnight-same-behavior.yt.final.mp4` (md5 equal). 45.7 s, 1371 frames, 1080x1920, -12.2 LUFS, true peak -1.7 dBTP.
- **Review (BEFORE/AFTER):** `review-ba/goodnight-same-behavior.review-ba.mp4`, copy `X:\Claude Projects\Exports\goodnight-same-behavior.review-ba.mp4`. 79.3 s. qc_ba.py ALL PASS (both sections at -22 LUFS: their source is -27 LUFS and cannot go louder without passing -1 dBTP).
- **Post text:** `outputs/POST-DESCRIPTION.txt` (title + description, paste-ready, names the show "the Internet's first late night talk show", credits @goodnight, links https://youtu.be/FOc21hXWxpw). Internal notes: `outputs/POST-NOTES.txt`.
- Ben's two conditions: met and grepped ("podcast" appears in no caption, spec, ba.json, end card, description or on-screen frame; it appears only where BRIEF.md and SEQUENCE.md state the rule, and in the show's own spoken intro / metadata under research/, which no cut uses).

## Log
- 2026-12-01: research (API numbers, their Short, episode audio 10:15-31:15, 4K section 14:50-17:25), SEQUENCE v1 -> advisor -> v2 -> Affan's "OK, build it".
- 2026-12-02: build. Clock proof: audio clock = raw + 271.467 s (a first xcorr said 274.996: wrong). A/V sync proved against the show's own synced Short (audio corr 0.993; picture median offset 0 frames, range -1..+1). EDL by measured envelope valleys (`work/cut/make_edl.py`, `edges.json`), splice with AMPLIFY_DB=8 (+10 pinned the limiter), 4K base + 1080p base, faces, spec (`yt/build_spec.py`), v1 -> v2 (captions "Like,", label position, 2 push-ins) -> Opus cold read -> v3 (mute to 44.80 s) -> v4 (the ANGRY stamp built, quoted, then DROPPED on the advisor's and the Opus read's flag; its hit removed). Review: ba.json, qc_ba ALL PASS; its BEFORE clip plays the sentence its STORY callout praises (their 32.38-39.25 s).
- Transcript patch (`work/patch_tx.py`, re-run it after any splice): removes 3 words WhisperX stamped before the cut end ("It's a mild") and inserts the spoken "Like,".

## Checks on the exported file
- Whole-file large-v3 read of v1's audio (work/asr; v2 and v3 share its voice, and v4's audio is bit-identical to v2 for 0-40 s and differs only in 44.5-45.7 s, the mute widened to 44.53-44.80 and the dropped ANGRY hit, proved numerically): every planned word present; no "It's a mild statement"; the muted word absent; no "podcast". Differences only OK/okay and gonna/going to.
- Audio: audio-qa timeline exact, 9 joints clean, ambience continuous, limiter transparent; export vs cut audio xcorr lag 0.0 ms; ends 0.03 s after the last word's energy.
- Picture: 7 shot changes inspected as 8-frame strips (2 whips, 5 hard cuts): no stray or ghost frames, head steady across same-camera joints (head_lock).
- Opus cold read (1 round): 0 blockers; 2 major + 5 minor, fixed or accepted as listed in SEQUENCE.md's build note. The final was re-proved after v4 and the review rebuild: loudness -12.2 LUFS / -1.7 dBTP, 1371 frames, both md5 pairs equal (outputs vs Exports), qc_ba ALL PASS, podcast grep clean.

## Known and accepted
- The hook card is still sliding in on frame 0 (the look's standard entrance). The cut drops her line that producers understood the stereotypes and "they knew their audience" (+8 s to restore).
- Longest single shot is 15.0 s (their longest unbroken close-up is about 15 s): the graphics break it, not the camera.
- Instagram proof not done (Chrome never connected). No cold read of the sequence text.
- I created a stray folder `X:\tmp\video-editor\goodnight-same-behavior\` (a first cuts.json written by Windows Python before I found Git Bash's /tmp is elsewhere). The safety check blocked my cleanup: it can be deleted by hand, nothing reads it.