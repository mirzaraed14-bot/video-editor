# RUN: video 51, "$40 GTA 6 Online leak" (C1540, Affan Afterhours long-form)

## ▶ STATUS: resume here (8 Dec ~18:25): BUILD DELIVERED, step 7 (his review) STARTED. HOLD: no Premiere write without his go
- HE IS EDITING "GTA 51 - The $40 Online Leak" (seen 18:14: V1 252 of 254, end 11.1 s shorter, A3/A5 in 13 pieces, playhead 200.65 s;
  unchanged at 18:22). damage_r3.txt's "removed" list over-counts (a head-trimmed piece reads as removed): never use its expected list to verify.
- INCIDENT 18:14:43: drive51 items (F016 ROG F028 F037 _v3) waited 20 min for idle, got a 25 s gap while HIS active sequence was ours,
  and overwrote V6 at PLAN times on his shifted timeline. Damage, reconstructed exactly (premiere/damage_r3.txt, his state snapshot
  premiere/readback_his_r3_181518.tsv):
  - 203.019-207.441: F016_v3 over his F016 tail and S4's first 2.72 s.
  - 231.932-249.883: ROG_v3 over 15.2 s of his ROG and S5's first 2.72 s.
  - 360.060-366.099: F028_v3; his F029 (361.595-363.680) is gone.
  - 445.829-452.986: F037_v3 over CY2's tail (from in 1.919) and F038's first 0.217 s.
  V1/A1/A3/A5 were not touched. At 18:20 nothing had changed since (read-only state check).
- Repair options are in DELIVERY.md § "First". On his go to repair (only then delete premiere/HOLD-51, run with --his-go):
  - re-read first; abort if anything differs from premiere/readback_his_r3_181518.tsv;
  - remove the 4 misplaced _v3 clips (203.019 / 231.932 / 360.060 / 445.829);
  - lay WHOLE clips over his remnants (no new cut points): F016_v3 @200.300 + S4_v2 @204.721; ROG_v3 @229.212 + S5_v2 @247.164;
    F028_v3 @352.819 (over F028_v2) + F029 @361.594 (plan 368.835-370.921 minus 7.241, checked); F037_v3 @435.168 (over F037_v2)
    + F038 @452.769; CY2_v3 @444.377 in 0.467 to its own end (448.715);
  - pass = every V6 row outside those spans identical to the snapshot, V1/A1/A3/A5 identical, V6 80.
- Guards added (drive51.py.preHOLD kept): HOLD-51 stops every write; his_review_guard refuses a write when his active sequence is GTA 51.
- Review: 3 rounds done (cap). Round 3: 4 defects fixed in source (F037 exit, ROG header exit, F028 chips on the cut, the
  "GTA V ROLEPLAY SERVERS" sub-line removed: no saved source) + the FIVEM in-point on the source frame grid (ss 59.626). Proof: v2 vs v3
  frame md5 differ only on the intended frames; facesync 16/16; shotcheck 0/20; graphics-qa 0 FAIL 19 warn 14 waived. Waived +
  measured (DELIVERY § Review): PRT tabs 66 px from the bottom, top headers 71-75 px, face labels 63-73 px (= 49 v2's y940/950).
- A3 stays full_sfx_v2.wav (source rebuild differs < 0.1 ms on 2 cues; work/audio/spare/R3-NOTE.md). Renders: out/*_v3.mov live.
- NEXT: his answer on the repair; then his notes -> diff HIS timeline (read-only, new file), fix only what he names, LESSONS.md.
- Earlier status notes: work/RUN.1755.md (and RUN.1633.md).

## Facts
| | | |
|---|---|---|
| format | long-form 16:9 (probed 1920x1080 59.94, 1250.249 s, pcm_s16be stereo 48 kHz) | |
| lane | Premiere, his ABW11 (open from `E:\Premiere Pro Exports\Adobe Premiere Pro Auto-Save\...(x6)\ABW11.prproj`) | build on a NEW sequence; never save/export |
| preset | presets/youtube/affan-afterhours/ (+ -facecam); baseline = his 49 v2 / 50 / 48 timelines | |
| lane gaps | step 4 grade SKIPPED (Afterhours: no grade, LED room is the look); step 8 export SKIPPED (he exports himself) | |
| his sequences (read-only) | GTA 49 - Rockstar Never Forgot v2 0e4bc3bf-...; GTA 50 - More Story 80254b83-...; GTA 48 - PC Didn't Wait cefb54b5-... | read from work/his/ABW11.copy.prproj (disk save of 8 Dec 01:14) |
| his active seq at 14:50 | "Dumbledore Saved Draco - raw cut" 92e6d2eb-... (an AW job, not ours) | restore after every write |
| backup | premiere/backup/ABW11_read_20261208-145036.prproj (copy of the saved file; a fresh one right before the first write) | |
| constraints | Sonnet + advisor, no Fable agents; silent; nothing on C: (except tool caches/transcribe.sh's /tmp json); no commits; one ASR (gpu.lock); never kill others' jobs; never ask to lift blocks; leak beats "reportedly"; numbers on screen only from research/sources; censor swears/drug words (audio + screen) | |

## His 49 v2 changes before upload (phase D, read 8 Dec)
- Trimmed 4 scraps (~3.2 s): "from", "make sure that", "and then you go out", "and then" (abandoned connectives / restarts). No zoom added, no V6 scene removed, no A3/A5 level change.
- So: 49 v2's bed level and SFX levels are the accepted ones; cut connective restarts too.

## Steps
| # | step | state | produced / why |
|---|---|---|---|
| 1 | intake | done | raw/C1540.MP4 |
| 2 | rough cut | done (locked, then tightened) | 164 pieces 536.3 s (RETAKES.md) -> tighten51: 254 pieces 507.9 s at 49 v2 pacing |
| 3 | audio polish | done | raw/C1540_clean.mov; A1 chain 254/254 (re-applied after the re-lay) DeReverb 0.40 -> Amplify +7 (measured) -> Hard Limiter -6; verify51 0 misses |
| 4 | grade | SKIPPED | channel rule: no grade |
| 5 | graphics | done (3 review rounds, cap) | 78 scenes; 4 re-rendered _v3 after round 3; graphics-qa 0 FAIL 19 warn 14 waived; facesync exact; shotcheck 0/20. V6 in HIS edit: 4 _v3 misplaced 18:14 (see STATUS) |
| 6 | SFX | placed | A3: work/audio/full_sfx_v2.wav (131 cues); A5 full_bed.wav. His edit cut both into 13 pieces |
| - | music | placed (A5) | work/audio/full_bed.wav: 9 sections, one of his tracks each, 49 v2 level, out under every zoom, 2 s tail |
| 7 | review | STARTED by him (~18:00-18:14, editing GTA 51) | HOLD: no write without his go |
| 8 | export | SKIPPED | he exports himself |

## Request coverage
- his ask: edit C1540 into a full build, 1-2 % better than the last upload (49 v2), from his own Premiere timelines -> BRIEF.md § better + this RUN.
- brief: cut (last take, asides, never mid-phrase) · zooms ~10/min 1.30/1.50 measured windows · music 3 dB under 48 (= 49 v2 level), out under zooms, own track per section · voice: offline echo removal then A1 chain · bleep swears kept in a line · captions never turn a riff into a fact · read-aloud posts = full-screen exact text card · clips he mentions shown · SFX on every graphic · facts from saved files, leak "reportedly" · censor swears + drug words.
