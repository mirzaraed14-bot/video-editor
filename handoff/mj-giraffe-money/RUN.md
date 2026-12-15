# RUN: mj-giraffe-money (AW Short, "Michael Had Giraffe Money")

## ▶ STATUS: resume here (15 Dec ~18:50, side session started by `local_89f30302-227c-48e2-8716-427390df0e6f`; the code-built full edit is BUILT HERE in `build/`, `captions/`, `win/` = a no-clobber fork of speed-teacher-worst-student, which is untouched)
- **Done so far (19:25):** fork cleaned; `build/make_timeline.py` (17 shots, 2168 frames, 4 transitions, 10 zoom layers, S13 `track_hold`, covers appended as sfx cues); `renders/dialogue.wav`; captions re-checked after the advisor read (a4 split `but`/`I`, `and my` dropped, `to buy a` split, `know my` leads the grandma line, short chunks re-cut) -> `captions/words_mjg.py` -> `make_plan.py` (54 captions) -> `renders/caps_code.mov` (2168 frames, re-rendered 19:05); covers built (`renders/covers/slot2.mov`, `slot3.mov`); `renders/mix.wav` (-14.10 LUFS, -1.60 dBTP); **stage A tracked** (`build/track.json`, 15 shots, S13 held) and **RENDERED** (`renders/stageA.mov`, 2168 frames, cut-adjacent frames 52-55 / 138-141 / 753-756 / 767-770 checked: each shot holds its own camera); `build/zoom_layers.json` written.
- **Running now:** `build/topaz.py` (background, per-shot gpu.lock, temp on X: `proof/tmp/tvai`), log `logs/topaz.log`.
- **Next, in order:** `renders/stageT.mov` check (2168 frames) -> `captions/capcut_pass.py renders/caps_code.mov renders/caps_capcut.mov` (gpu.lock) -> `finish.py stills` one frame per cover (grade check) -> `win/finish_chunks.sh` (under `win/gpu_lock_run.sh`) -> `build/export_cta.py renders/finish.mp4 renders/mix.wav outputs/michael-had-giraffe-money.mov` -> `build/qa.py outputs/michael-had-giraffe-money.mov proof/qa` -> `win/deliver.sh`; then `DELIVERY.md`.
- **Gate:** `outputs/michael-had-giraffe-money.mov` must read 2168 frames; review copy only to `X:\Claude Projects\Exports\`; ABW12 Premiere never touched; no commits.
- **Higgsfield:** slot 2 job acaade5c-fab3-4bf1-ae3c-9fc09ecd4684 -> `higgsfield/slot2_havenhurst_giraffe.mp4`; slot 3 job 7a891e48-4a2b-4c10-a7fc-9d6ba1ea2997 -> `higgsfield/slot3_giraffe_fence.mp4` (1080x1920, 24 fps, 5.04 s, silent; contact sheets next to them). No more credits without his yes.
- **Route (hub, BRIEF § 8):** code-built .mov, review copy to `X:\Claude Projects\Exports\` only, no Premiere sequence, ABW12 read-only.
- **Read `BRIEF.md` first** (§ 2 his notes resolved, § 3 his live cut as words, § 4 the text sequence, § 6 the credits ask + defaults).
- **Settled at the review (BRIEF § 2):** slot 1 = his marked slot, cover 0.000-0.900 from Prince shot KIIS 341.40-342.30 (the only closed-mouth footage verified on 0.05 s close-ups, `fe/kiis_mouth_sheet.jpg`; a full-file search for 1.2 s found none, BRIEF § 2); V1 left alone ("cut this up" was him narrating his own trim); slot 3 photo: only one image candidate, labelled "Made with Google AI" by Google (not used); real photo NOT confirmed; his one answer (both slots 72 credits / slot 2 only 36) settles slot 3.
- **Open on the machine, not on him:** build gated by `gpu.lock` (held by another session's job, now `stw8216` stage A) and by the RAM floor; a queued large-v3 pass on `fe/live/live_a1.wav` + `fe/live/tella_185_200.wav` (`analysis/asr_run.py`, started 13:45, log `fe/live/asr_live.log`) will write `fe/live/live_a1.words.json` and `fe/live/tella_185_200.words.json` when it gets the lock. Until then BRIEF § 3 words are "mapped, not heard" and "can / can't" (Tella 190 s) is unverified.
- Channel / preset: **Abundance Wisdom Shorts**, `presets/youtube-shorts/abundance-wisdom/` (house style); full-edit route = `projects/aj-near-and-dear/fe/`.
- **His live cut is the base: 36.133 s** (V1 13 / V2 3 slots / A1 16), not the 48 s raw cut. Read-back `fe/live/readback_live.tsv`, decoded `fe/live/live_edl.txt`
  (readback `outPoint` is a constant 0.25 s long on every clip: use in + duration). His three V2 slots: 0.000-1.167 (Prince-listening cover), 4.017-5.150 (Higgsfield Havenhurst + giraffe), 14.917-17.283 (photo / fallback).
- Tella: `tella/` (guide.mp4, tella_words.json, frame sheets, timecode strips). Laugh spans measured: Eddie 24.40-26.70, Steve 30.60-31.70 (`fe/laugh.py`).
- Premiere: one READ-ONLY window (14:0x), released. His active sequence at the read: `Michael's Estate Still Feeds Bubbles - raw cut` (not ours). Nothing written. The full edit goes in a NEW sequence cloned from his live cut, never over his.
- Blockers: Higgsfield credits need his yes (video 35, still 1; balance 1,057; ~36 for slot 2, ~72 with the slot 3 fallback shot). Nothing else waits on him.
- Staging folder `projects/_tella-intake-aa7v8ebo/` is a duplicate of `tella/`: delete by hand.

## (superseded above) STATUS 15 Dec 06:18 PKT, DONE: raw cut placed, all checks run, reported. STOPPED: waiting for Affan's creative direction
- Sequence "Michael Had Giraffe Money - raw cut" (bin of the same name) in ABW12.prproj: 1080x1920 60 fps, 48.000 s, V1 7 clips / A1 7 clips,
  15 markers. Placed 06:16 (8 s window); his active sequence + playhead restored and proven; "Sequence 02" untouched; nothing saved or exported.
- Checks: read-back mismatches none (`premiere/READBACK.md`); source share KIIS 46.1 % / Steve 28.1 % / Eddie 25.7 %; flash 0; rows -17.3 / -16.75 /
  -17.0 / -17.0 LUFS, peaks <= -1.8 dBFS; re-transcription matches, nothing leaked ("Any" at 0.00 is only heard by ASR with a silent lead-in,
  `asr/head_pad.txt`); lip sync + anchor test pass. Proof of the placed framing: `proof/framing_placed.jpg`.
- Do NOT write to the sequence again without Affan's go.

## Measured edges (source seconds)
- 1a KIIS 342.4333-344.7667 (host), 1b 344.7667-353.75 (Prince). Row 1 = 11.32 s.
- 2a 364.1833-368.0333 (Prince), 2b 368.0333-369.70 (host on screen, the upload's own cut), 2c 369.70-375.0167. Row 2 = 10.83 s.
- 3 Eddie (upload time) 313.55-325.90, 12.35 s. Ends on the upload's cut to the wide shot; his stand-up stays.
- 4 Steve (upload time) 148.20-161.70, 13.50 s. Enters at "This" after the upload's whoosh transition ("Really smart guy." left out);
  ends after "number". Three baked 1000 Hz bleeps at file 30.346 / 34.756 / 39.226 s (the fourth, 42.686, is the next line, outside).

## Source files
- Steve: ONE section, upload 120-218 s (hub, 15 Dec 05:49: sections of 2 min or less, not the whole 3:37 clip), 1920x1080 29.97,
  `raw/stv.mp4`; file t=0 = upload 120.0 s. The first whole-clip pull was stopped before it called YouTube.

## Log
- 05:30 brief and rules read. KIIS on disk (1920x1080, 23.976). The KIIS file's first audio packet has a stray pts 0.0227
  (dts 0): decode with `asetpts=N/SR/TB`, not `first_pts=0`, or the sound lands 22.7 ms late.
- 05:40 Eddie section 1280x720 59.94 (612+234), no bot page. Lip sync checked on mouth strips (m/b closures on the audio).
  Anchor test PASS (`proof/anchor_edd.jpg`). Levels measured: KIIS +1.7 dB, Eddie +4.8 dB, every row within 0.3 LU of -17.
- 05:46 Steve pull refused by the block flag.
- 05:48 the hub cleared the block (false positive). 05:5x Steve's section pulled.
- ~06:00 row 4 measured; picture test PASS (`proof/anchor_stv.jpg`), lip sync PASS (`proof/stv_mouth.jpg`), levels stv +3.6 dB.
