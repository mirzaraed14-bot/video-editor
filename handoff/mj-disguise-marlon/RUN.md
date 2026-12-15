# RUN: mj-disguise-marlon (AW Short, "Michael's Disguise Didn't Fool Marlon", S5)

## ▶ STATUS: resume here (15 Dec 2026 ~13:30 PKT: HIS DIRECTION ARRIVED and is resolved in `BRIEF.md`; the full edit waits for his go + the credit OK)
- 13:12 he sent the Tella `affans-video-bznv0biy` (bare link). Read silently, resolved item by item in **`BRIEF.md`** (slots, shot list, quote).
- **He re-cut our sequence himself: 34.58 s now (we delivered 39.67 s), 7 clips dragged up to V2 = the overlay slots.** His active sequence is now ours.
  Read-only readback 13:13: `premiere/readback.tsv` (his), `premiere/readback_delivered_0616.tsv` (ours). His playhead 34.32 s, unchanged.
- Direction in one line: S1 Paris 3.93-9.17 and S2 Marlon 16.18-19.02 = Higgsfield AI, slow motion, vintage 2000s, close to realistic; S3 walking
  23.33-24.33, S4 laughing/talking while walking 24.33-25.68, S5 paparazzi swarm 31.83-34.58 = REAL footage, best quality; then fade to black; AW house style on top.
- **CORRECTION (advisor catch, 13:40): there are NO doubled words in his edit.** The readback `outPoint` over-reads by ~0.233 s; the true span is `in + (end - start)`. All 127 words are still in clips.
- **13:50 the hub ruled the Tella = the full-edit go** (his words in aw-mj14, 2026-12-15T00:28:42Z, quoted in BRIEF.md). **Higgsfield stays on HOLD** until his own yes (3 clips, 26.25 credits, up to ~53); the two AI slots keep the speaker's picture. Building the full edit in code on his 34.58 s cut; ABW12 read-only; review copy to `X:\Claude Projects\Exports\` only. Cost quote: an AW Short built fully in code is about 4-6 % of the week.
- Still: no write to the sequence, nothing saved or exported, no generation, no download.
- **BUILD STATE 15 Dec ~13:50 (code-built full edit, ABW12 read-only):** kit forked from the RDJ job into `build/ captions/ win/` (RDJ untouched,
  its job data parked in `build/_rdj_data/`). Done: `build/make_timeline.py` -> 19 shots (S01..S19, his 34.58 s cut, 7 slots) + pieces; `stage_a.py track`
  (all 19 shots, fused lock error under 2.3 src px); `renders/dialogue.wav` -17.0 LUFS from the `_m` originals (static gain + his trims);
  `captions/align_dialogue.py` (wav2vec2, 127 words) -> `captions.txt` (50 layers) -> `captions-plan.json`. Reading rule: `readback.tsv` A1 col 8 = Level keys,
  not a position; true source span = in + (t1 - t0). CATALOG-PASS.md is written (no edit started before it).
  Waiting on: gpu.lock (held by the Lucius plates job since 13:22) for the stage A sheet + render, the medium.en ASR cross-check of the caption times,
  Topaz Chronos (+ Iris only after a full-size A/B), then caption layer, finish, mix, export, QA. Footage scout (Sonnet) is searching local files for S3 / S4 / S5.
  AI1 (S04-S05) and AI2 (S09-S10) hold the speaker's picture with the final structure (purple dips at the slot edges, zoom layers split there).

## (older) STATUS at hand-off, 15 Dec 2026 ~06:20 PKT: THE RAW CUT IS DONE
- `Michael's Disguise Didn't Fool Marlon - raw cut` in ABW12.prproj (bin of the same name), 39.67 s, V1/A1 14 clips each,
  18 markers, V2+/A2+ empty, 1080x1920 60 fps. Read-back = plan, no mismatches (`premiere/READBACK.md`).
- His state unchanged: active "Her Worst Student Got Famous - raw cut", playhead 0. NEVER saved, nothing exported:
  the sequence is in the open project only until he saves.
- Paris's clips run on `seq_src/par2_v1.mov` (swapped in 06:16; `par_v1.mov` had the picture one source frame ahead).
- **Stop here.** Nothing past the raw cut, and no write to the sequence, without his go.

## Text sequence, as placed
1. INTERVIEWER: "What do you think is happiest, your dad?" PARIS: "I would probably say he was happiest when he was, like, in
   disguise, and he could, like, we went to Disneyland several times, and he would be in disguise, and he could just act, like, normal."
2. MARLON: "I walked up behind him and said, Michael, what are you doing in this store?"
3. MARLON: "He turned to me and said, Marlon, how did you know it was me?"
4. MARLON: "I told him, you're my brother. I can spot you anywhere, regardless of your makeup. I know your walk, I know your
   body language, and those shoes did not help."
5. MARLON: "Michael wore the same shoes wherever we went. But I guess that was his way of trying to experience what we take for granted."

## Rows (source-file seconds; PAR = 9Cnw4Hn6KL0.mp4, MEM = memorial 4K file)
| Row | Timeline | Source in -> out (pieces) |
|---|---|---|
| 1 | 0.00-14.18 | PAR 502.28-505.27 (question) / 507.20-518.40 |
| 2 | 14.18-18.52 | MEM 9308.90-9311.03 / 9311.70-9313.90 |
| 3 | 18.52-21.93 | MEM 9316.68-9318.67 / 9318.93-9320.37 |
| 4 | 21.93-31.87 | MEM 9322.37-9323.38 / 9323.60-9324.77 / 9325.98-9328.83 / 9330.17-9333.03 / 9333.52-9335.55 |
| 5 | 31.87-39.67 | MEM 9337.33-9340.30 / 9342.33-9344.03 / 9345.73-9348.87 |

Crop: Scale 177.78, Position on the tracked face, LINEAR keys (1b 6, 4d 2, 5a 3, 5b 2).
Markers: rows, 12 JUMP CUT, labels (Paris 0.20-2.70, Marlon 14.18-18.52), SUBSCRIBE 6.78-9.58 and 24.12-26.92, CRAWL 34.28,
OPTIONAL record-store setup 14.17, EAR CHECKs.

## Differences from the brief
- 39.67 s, not ~42: every Marlon pause over 0.6 s is closed to about 0.4 s, inside rows and between them (the brief listed three
  splits; also "said, / Michael", "Marlon, / how", "him, / you're", "language, / and those shoes", "his way / of trying").
  Paris's 0.7 s pause in "he ... was happiest" is kept (no jump cut in her hook line).
- Paris's "Um" before "I would probably say" is cut; her next line ("There would be no one") is out.
- The question is heard as "is happiest" (3 ASR passes), brief "was the happiest". Very faint, off mic.
- CBS2 crawl fades in at MEM 9339.75 (timeline 34.28), not ~9341.
- `memorial_end.mov` no longer exists. MEM +8000 s proved by correlating the old word file's speech mask with the MEM audio:
  lag 7999.97-7999.98 s on 5 spans (`proof/OFFSET_MEM.txt`), and my own word pass matches it.
- Mezzanines are 1920x1080 60.000 fps with the crop in Motion (newest kit; editable). Only the helper clip is 1080x1920.
- PAR sync fix: `trim` + `setpts=PTS-STARTPTS` on the 23.976 slice put the picture ~42 ms ahead of the sound. `par2_v1.mov` =
  picture re-cut with `setpts=PTS-495/TB` + the same baked audio (`analysis/make_mezz.sh`). Frame test: offset 0 for both
  `par2_v1.mov` and `mem_v1.mov`.
- Levels: static source gain (PAR +4.2 dB, MEM -1.5 dB, -1.8 dBFS limiter) plus clip trims: the interviewer +12.5 dB, row 3 -1.4 dB.
  The room noise is louder on the 3 s question (denoise at the full edit).

## Checks (on the read-back)
- `verify.py`: no mismatches. Flash check: 0, no picture cut inside any piece. Share: MEM 64.2 %, PAR 35.8 % (`source_share.py`).
- Mix rebuilt from the timeline: -17.17 LUFS, peak -2.07 dBFS; rows -17.8 to -16.1 LUFS (`proof/MIX_READBACK.txt`).
- Re-transcribed row by row (`asr/back/`): matches, except "door" for "store" in row 2 (the /t/ after "this" sounds like /d/;
  the approved word file says "store": use "store" in captions).
- Quality gate: PASS on the raw upscale (`proof/anchor_compare.jpg`): Marlon sharper than the Prince panels, Paris about level,
  slightly soft. No Topaz test run.
- Paris's first word: the "I" of "I would probably say" (~507.31) is inside the clip; the burst cut before it is "um"
  (`analysis/ctc_probe.py`, two ASR engines).
- Picture: no children on camera (brothers and Janet only). In frame: CBS "MICHAEL JACKSON: THE FAREWELL" banner on every
  Marlon clip (below the label zone), the CBS2 weather crawl from 34.28 to the end. Marlon wears one sequined glove, so his
  hand on the mic differs across some joins. Framing: `proof/framing_1.jpg`, `framing_2.jpg`.

## Spots to check by ear
The question (0.0); Paris in, "I would probably say" (2.98); Paris out (14.18); row 2's last word "store" (18.5); the hall laughing after "store?" (18.5) and after "did not help" (31.87), both cut to the
0.4 s gap, each can get about 1 s back; a little laugh under the start of "Michael" (31.87); the "way / of" join (36.53).

## Log
- 05:35 build started; cost quoted about 1.5 % of the week.
- 05:47 placement window (15 s), `premiere/run_window.log`.
- 06:16 swap window (`premiere/swap_window.py`, after waiting for 150 s idle): par_v1 -> par2_v1 in the bin and on the clips.
- 13:12 Tella page saved (`direction/tella_page.html`), word times pulled from it (`direction/tella_words.json`), stream pulled to `direction/guide.mp4`
  (H.264 1080p, 3:10, never played), 26 frames + timecode sheet in `direction/frames/`.
- 13:13 one read-only lock window (`run_window.py --readback`): his active sequence is now ours, playhead unchanged, no lock left.
- 13:25 Higgsfield preflight only (balance 1057, quote 8.75 credits for 5 s Kling 3.0 9:16); nothing generated.
