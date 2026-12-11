# RUN: The Night Michael Jackson Swore (AW Short, Paris Jackson: Zane Lowe + Call Her Daddy)

## ▶ STATUS: resume here (10 Dec 2026, 20:21: FULL EDIT v2 DELIVERED; waiting for the hub's gate and his review)
- **File:** `X:\Claude Projects\Exports\The Night Michael Jackson Swore v2.mov` (= `outputs/`), sha256 `0169125768330455c1c1da0deabecc3c7e30079e0cf1a830826833100f25efb1`, 47.633 s, 1080x1920 60 fps, -14.1 LUFS, -1.6 dBTP. v1 is superseded (kept; red clipping on her forehead).
- **Checks:** QA PASS (`proof/qa2/`), his 10 notes row by row (`proof/NOTES_CHECK.md`). Not watched with sound by anyone.
- **Rebuild chain:** `build/make_timeline.py` -> `win/finish_chunks.sh` -> `build/export_cta.py renders/finish.mp4 renders/mix.wav outputs/<name>.mov` -> `build/qa.py` -> `win/deliver.sh`.
- **Defaults taken without him:** captions stay coloured on the grey line; Michael is a shadowed silhouette in the lantern shot; SHHH caption kept; voice levels evened; Zane's two shots without Iris (mic logo garbled); lantern shot as a developing print; road still re-cropped, push-in eased to 0.92; face-shot input trim 0.93; beeps 44.000-44.760 and 45.395-45.700; ends where his cut ends; no music, no end screen; 2 subscribe pills at 16.1 and 35.4.
- **SOP notes:** all speech is one interview (his re-cut dropped Call Her Daddy); AI moving stills and an old blurred home video, both asked for in his walkthrough. AI pictures: tick YouTube "altered or synthetic content".
- **Premiere:** read only since the raw cut; nothing written to his sequence, nothing saved.

## Raw cut record (10 Dec 02:16, before his re-cut)
- **Placed:** sequence "The Night Michael Jackson Swore - raw cut" (id 7a69a844-b45b-4483-877e-95e54378b62b), bin "The Night Michael Jackson Swore", in ABW11.prproj. 6 clips on V1 + A1, 23 markers, 1080x1920 60 fps (cloned from Sequence 02 with no setSettings; Sequence 02 unchanged, 26 clips).
- **Read-back PASS** (`premiere/READBACK.md`, `premiere/readback.tsv`): in-points as planned, no gaps, V2+/A2+ empty, 30.650 s (1839 frames), PAR 1, Levels and Level keys (B4 15 ms, B6 10 ms) as planned, 18 Position keys on beat 6. `source_share.py`: Zane Lowe 24.783 s = 80.9 %, Call Her Daddy 5.867 s = 19.1 % (2 sources; the 80 % line is a note, not trimmed).
- **A/V sync:** V1 and A1 share start, end, in-point and file on every clip; the mezzanines' audio/picture lag is 0.000 ms. Not watched or heard by anyone yet.
- **His view:** Sequence 39 (id 741e765d-a975-486f-b68f-8699838924d4), playhead ticks 647740800000 before and after, identical. Project NOT saved, nothing exported. Premiere window 02:15:48-02:16:02 under `premiere.lock`.
- **Beat 6 framing between keys is unverified in Premiere:** the key times and values read back exactly; how Premiere moves between them was not rendered or watched (linear is the documented default).
- **Next:** he reviews. On his go, the full edit (briefed in full then). **Write nothing more to this sequence without his go.**
- **Loudness:** beats 2-6 at about -17 LUFS; beat 1 (the hook) at -19.1 LUFS, peak-limited. Joint at 4.983 s steps up about 21 dB into the CHD room and "Like" tail.
- **Not saved:** ABW11.prproj on disk last written 00:10:20, before our window; `premiere.lock` released.
- **Not done:** no captions, labels, cards, grade, zoom, transitions, SFX, beeps, CTA, music, Topaz or head lock (by design).
- **Plan:** `premiere/plan.json` (written by `analysis/plan_cut.py`), placement files from `premiere/build_place.py`.
  - Mezzanines `seq_src/mjp_zl_w2178_v1.mov`, `seq_src/mjp_chd_w517_v1.mov` (x264 CRF 12, native 23.976, PCM 48k): frame identity proved, A/V lag 0.000 ms (`analysis/lag.json`). Each is a window wider than the placed spans.
  - Placed length **30.650 s (1839 frames at 60 fps)** against the brief's 30.31 s: +0.34 s from pre-rolls and tails at the edges (B3 in 73 ms early, B5 in 23 ms early / out 73 ms late, B6 in 97 ms early, the rest within 27 ms). Not trimmed to hit 30.31.
  - Source share: ZL 24.783 s = 80.9 %, CHD 5.867 s = 19.1 % (same on the read-back).
  - Word re-read (large-v3, int8_float16): every beat reads as the brief's line EXCEPT two stutters it did not write: "I know" once (brief: "I know, I know") and "your" once (brief: "your, your"); the research reading has both repeats inside the continuous placed spans, not re-read here. It returned no "Like" at beat 2's start and no "that" after beat 4, BUT beat 2's in sits in the tail of the dropped "Like": 18 ms of it (-38 dB) is in the clip. Ask him to listen at 4.98 s.
  - **The two readings of the swear disagree.** Gapped beat-6 reading: "hear" 2311.03-2311.29, "shit" 2311.31-2311.41. Assembled-cut reading: "hear" 2311.05-2311.33, "Shit," 2312.98-2313.61, which is inside ear check 1's "unidentified sound" window. Neither picked; both are in the marker comments. Possibly the unidentified sound IS the swear.
  - Edges (`proof/LOUDNESS.md`, next-to-the-cut 25 ms vs the nearest real pause): 9 of 12 clean (within 3 dB). B2 in and B4 out have no pause (speech continues; B4 out has a 15 ms Level fade). B6 out is +15 dB (last 10 ms of "up", speech still decaying; 10 ms Level fade, my addition, a deviation: the plan before was a hard cut). On the centred reading B5 out (+6.2 dB) and B6 in (+4.1 dB) are also over 3 dB.
  - Proofs in `proof/`: `LOUDNESS.md`, `crop_ZL_CHD_placed.jpg`, `crop_CHD_vs_letterbox.jpg`, `minors_B1-6.jpg` (+ `minors_flag_*`, `minors_extra_*`: no child in any placed frame; the flags are hands and the mic), `B6_out_frames.jpg` (last frame shown = source frame 55517, Paris; Zane starts 55518, not shown).
  - CHD crop window x 692-1300 contains the right ~70 px of the gold-framed adult wedding photo on the shelf (a bride, no child). Default stays crop (letterbox sheet beside it).
  - The ZL mezzanine window runs 2178.84-about 2326.07, so it holds the baby-photo wide shot (after 2321.57) as an UNPLACED handle. Say so in the delivery note.
- **Never re-run `--run` over an existing sequence** (`--place` if ours exists and is EMPTY).
- **Cost:** the usage meter is account-wide (weekly all models 65 % at 00:45, 67 % at 02:23 on 10 Dec, other sessions ran in between; no baseline at the start of this job), so this job's own share cannot be separated.
- **Research record:** `research/aw-winner-hunt-2026-12-09/mj-kids/VERDICT-R2.md`.

## Builder log
- 10 Dec 00:30 (machine clock): `run_window.py --check`: ABW11.prproj open, he is in Sequence 39, idle 0 s (at the keyboard), no lock held, our sequence does not exist yet.
- 10 Dec 00:41: `--run` launched in the background (PID 47640). Waiting for him to step away.
- Tool notes for the hub (not written to lab-notes by me): `asr_read.py` must loop over pairs (the first version crashed on an undefined `wav`); float16 large-v3 would not load at 5 GB commit headroom, int8_float16 did; the two readings of a swear can place the word 1.7 s apart (gapped vs assembled).
- 10 Dec 01:53: machine and Premiere restarted (all earlier processes gone, commit headroom 37 GB). Premiere is up with no project open. New watcher `premiere/wait_then_run.sh` started 01:56.
- 10 Dec 01:58: ABW11 opened (hub: he said "Opened it"). 02:15:48-02:16:02: placement window (14 s), after the HP raw cut's sequence had been added (108 -> 109 before ours).
- 10 Dec, after delivery: the hub passed on the HP build's in-point flooring finding (source frame grid first, then 60 fps). Checked from premiere/readback.tsv: already modelled here, all 6 edges within 0.03 ms of plan; no Premiere write.
