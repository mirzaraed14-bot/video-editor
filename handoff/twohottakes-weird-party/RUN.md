# RUN: twohottakes-weird-party (Onyx sample, Two Hot Takes / Morgan Absher)

## ▶ STATUS 2026-12-11: MUSIC VERSION DONE (his song: Le Monde, from 10.2 s (the beat drops on "squeezed them")), NOT SENT. `outputs/twohottakes-weird-party.sample-yt.music.mp4`, bed 13.14 / 12.09 LU under the voice (median / tightest), picture untouched, copy in Exports (`twohottakes-weird-party.yt.music.mp4`, md5 79938f86) and in the private Drive folder "Onyx Review Batch 11 Dec". The host approved the review; the U2 email is drafted.

## ▶ STATUS 2026-11-27 ~05:40 PKT: TIGHTENED to v3 ("Pauses only", Affan's call), main QC done, READY for the email session. Nothing sent.
- Final: `outputs/twohottakes-weird-party.sample-yt.final.mp4` = v3 = `X:\Claude Projects\Exports\twohottakes-weird-party.yt.final.mp4` (byte-identical). 65.90 s, 1080x1920, 1975 frames, 29.97 fps, -12.1 LUFS, TP -1.8 dBFS (re-measured by main). v2 (68.23 s, 2045 frames) kept as `outputs/...sample-yt.v2.mp4`.
- How: pauses over 0.28 s cut to 0.20 s (0.10 s kept beside each word); the 0.30 s hold before "for about two months" and the 8-frame dip kept. Edge padding was already 0.02-0.06 s and the splits have no handover pauses, so nothing else could give. No beat dropped (the red ring on "squeezed" stays). Reaching ~63.5 s would have meant dropping "He grabbed her hips and squeezed them" (~63.7 s); Affan chose pauses only.
- Main QC of v3: file facts and export identity, loudness/peak, the proof sheet (all 16 shots, every graphic present), swear window 41.203-41.458 = digital silence with speech either side. Builder's checks: whole-cut slice-ASR clean, cue_check PASS (12 cues), word anchors re-verified, joint_eyes max 15 px at the 4 locked joints. Not checked by main: lip sync frame by frame, every joint; no joint_sync script ran (frame n = base frame n by construction); s10b joint reads x2.9 on a frame-difference proxy but the head moves ~9 px; one mild ASR variant "wanted to break up" on unchanged audio.
- Flags for Affan (same as v2 except the length): 65.9 s vs the ~63.5 s approved (2.4 s over, content intact); SEX not S*X; no music bed; Morgan's OK needed for the update; tag @TwoHotTakes on every platform, credit Ashby; "What?" = Ashby (medium confidence); drawn B-roll; SPLIT share ~34 %; the source's own 80 ms silence inside "update".
- Rebuild: `bash projects/twohottakes-weird-party/yt/run_all.sh v4 overlay` (overlay only) from the repo root.

## (superseded by v3) STATUS 2026-11-26 ~10:50 PKT: BUILT (YouTube look), main QC done, READY for the email session. Nothing sent.
- Final: `outputs/twohottakes-weird-party.sample-yt.final.mp4` = `X:\Claude Projects\Exports\twohottakes-weird-party.yt.final.mp4` (byte-identical). 68.23 s, 1080x1920, 2045 frames, 29.97 fps, -12.1 LUFS, TP -1.7 dBFS (re-measured by main). Proof sheet in outputs/.
- Main QC (frames at full size, loudness, export identity): hook card, Ashby/Morgan labels, split seams with captions on the white line, cyan quote, drawn crouch + dossier + final panel (HIM white / HER red, 2 MONTHS) all correct; the swear window 42.706-42.961 is digital silence with speech either side. Captions settle clean after the entrance blur.
- NOT checked by main: lip sync frame by frame, every joint, the cue levels beyond the builder's cue_check PASS; the QC pass ran on a Sonnet-model session after the user switched the model.
- Flags for Affan: 68.2 s vs the ~63.5 s he approved (real speech edges + kept pauses add ~4.5 s; the spec comment saying he approved 68 s is wrong); SEX not S*X; no music bed; Morgan's OK needed for the update; tag @TwoHotTakes on every platform, credit Ashby; "What?" = Ashby (medium confidence); drawn B-roll (no real footage); SPLIT share 34 %; source has its own 80 ms silence inside "update".
- Next: REACTIONS-LEAN prep waits for Affan's recording (their Short at 1080p is in reference/). The locked prediction goes to RESULTS.md only when the email session sends it.

## ▶ BUILDER STATUS (Sonnet, 2026-11-27): v3 "Pauses only" = FINAL (65.90 s, 1975 frames); v2 (68.23 s, 2045 frames) kept as outputs/...sample-yt.v2.mp4
- Affan: "Tighten it" -> "Pauses only": every pause over 0.28 s cut to 0.20 s (0.10 s beside each word); the hold before "for about two months" stays 0.30 s; no beat dropped. Cut 65.63 s + 0.27 s dip. Edge padding was already 0.02-0.06 s (no gain); no handover pauses in the splits.
- Final = outputs/twohottakes-weird-party.sample-yt.final.mp4 (= v3), identical copy in X:\Claude Projects\Exports, new proof sheet. -12.1 LUFS, TP -1.8 dBFS, cue_check PASS (12 cues, phone -19.5 dB). Whole-cut slice ASR (plain + prompted) clean; head steady at the 4 locked joints (max 15 px); wide-split joints diff x1.1-1.3 (s10b one joint x2.9, head box moves 9 px).
- v2 files kept: yt/spec.v2.json, work/cut/cuts.v2.json, outputs/...transcript.v2.json. Rebuild after a re-cut: bash yt/fullrun3.sh <v>; overlay only: bash yt/run_all.sh <v> overlay.

## (superseded) STATUS 2026-11-26 ~07:10 PKT: APPROVED ("Yes, YouTube look" = Option A ~63.5 s). BUILD RUNNING (Sonnet builder, background, started ~07:10).
- Main wrote BRIEF § Catalog pass, `DIRECTION.md` (shot by shot) and `BUILDER-BRIEF.md`. Builder executes; main does Opus QC on the exported final.
- Main is probing YouTube for a sharper episode stream (the 1080p avc1 is ~1.2 Mbps); marker `work/raw-hq/STATUS.txt` (PENDING / READY / NONE).
- Defaults taken without asking (flag in the delivery note): caption reads SEX (not S*X); no music bed (his song later).
- Transcript hole 467-489 s is after the cut's last word (465.46): no re-ASR needed for Option A.
- Earlier: WAITING FOR AFFAN'S OK on SEQUENCE.md v3 (resolved 2026-11-26 ~06:50).
- Next after his OK: his look pick (YouTube recommended) -> the build in a fresh Sonnet builder (catalog pass in BRIEF first) -> Opus QC -> finals to X:\Claude Projects\Exports\ -> REACTIONS-LEAN prep (re-pull their Short at 1080p) -> JOBS.md cost log.
- 04:30-04:50: every ASR try failed (large-v3 GPU fp16 and int8, then medium.en CPU): Windows commit was exhausted (1 GB free of 91 GB) by other sessions' ASR jobs run OUTSIDE the GPU lock (`chunks/c2|c3/work/row_asr_retry.py` x3 at ~7.3 GB each, `research/aw-hp-2026-11-26/asr.py`) plus Premiere 8.3 GB and Photoshop 5.6 GB. The CUDA 'out of memory' was host commit, not VRAM (2.2 GB of 8 used). The waiter starts large-v3 (GPU lock) when >= 8 GB is free and no other ASR runs, or >= 14 GB free.
- Gate (Affan): research incl. Instagram -> the sequence in text -> his OK -> only then the build. Nothing is built.
- Session: one fresh session for this prospect (launched 2026-11-26 ~02:20 PKT). Builders = Sonnet; Opus picks the moment and does QC; no Fable agents.
- Locks: `projects/_onyx-batch2-2026-10/pace.sh youtube|instagram`, `lock.sh gpu` for every ASR job; never two large-v3 at once.
- Never send email (the main Onyx email session sends the sample). Never touch Barbell Logic. Work in silence.
- Condition from the host: tag @TwoHotTakes on every platform it is posted on.

| Step | State | Output |
|---|---|---|
| Platform pick (PLAYBOOK § 0) | measured | YouTube Shorts 14/30 d, median 30,070 (2.9 %). Instagram @twohottakes 483K, 14/30 d, median ~687K (142 %). This story: YT 52K vs IG 1.9M. BRIEF § Platform pick. |
| Pull sources | DONE 04:35 | reference/zB7i3tNVjHQ.mp4 + qDwRNaquIB0.mp4 (480p: my height<=1080 filter caught the vertical Shorts; re-pull 1080p for the reaction), work/raw-orig/gDA2zhH5fhA_s5.mp4 (1080p 29.97, 12:10) -> raw/tht-s5.mkv |
| Transcripts | DONE 05:25 | canonical large-v3 `transcript/words.json` (section; HOLE 467-489 s, re-ASR that slice at build); Shorts large-v3 `work/tx-ref/transcript/words.json`; draft small.en `work/tx-s5/DRAFT-small.txt` |
| Sequence (text) | v3 DONE ~06:10 | `SEQUENCE.md`: Option A ~63.5 s, B ~92 s; YouTube look recommended; camera map; edge check; teardown; cold read (27 items fixed) + re-read; Fable advisor x2 |
| Affan's OK | DONE ~06:50 | "Yes, YouTube look" (Option A). SEX vs S*X unanswered: default SEX |
| Build | RUNNING ~07:10 | Sonnet builder per BUILDER-BRIEF.md + DIRECTION.md |
| Opus QC / export | waiting on the build | |
