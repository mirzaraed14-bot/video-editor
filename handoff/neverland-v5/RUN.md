# RUN · Why Michael Jackson ACTUALLY Built Neverland (Abundance Wisdom long-form)

## ▶ HOLD (hub, 19 Dec): no writes to any sequence until Affan's review words come through; the hit_lowhit Epidemic re-pull waits too.

# ▶ STATUS v5 (2026-12-19): Affan's v4 review ("not upload worthy": SFX over-done/cheap, abrupt cuts at ends of bits, the "Myself." opener amateur, Prince too zoomed in/low, I freeze at the ends of my bits)
- **Working folder: `projects/neverland-v5/`** (copy of the job with a junction `raw` to the original raw; v3/v4 media in `neverland-why-mj-built-it/` are never touched). v5 media: `premiere-media/v5/` (picture, stills, lifted audio, SFX), `premiere-media/v5c/audio/` (final clip audio incl. `_y` stems, music, SFX = what Premiere links). Build: `bash work/build_v5.sh [from]` (needs `HFBIN` = the cached hyperframes binary: `npx hyperframes@0.8.16` fails with an npm EEXIST cache collision), then `python work/clean_v5.py`, stems for R22_0/R36_1 (`vocal-stem.py` + `stem_eval.py` + `stem_build.py` + `work/v5_beepfix.py`: the stem DROPS the censor beep, it is put back), `cp premiere-media/v5/audio/music_bed.wav premiere-media/v5c/audio/`, `work/pr_film5.py` -> plan5, swap the 3 `_y` stems -> `work/pr/plan7.json`. Place: `PRMEDIA=premiere-media/v5 PRMEDIA_A=premiere-media/v5c python work/pr_place.py --plan work/pr/plan7.json --name "Why Michael Jackson Built Neverland - full film v5" --wait-idle 120 --backup --setup --place --fix-ends --markers`, then `--resfx --verify`, then `--update --verify`.
- **Abrupt ends:** every third-party clip end re-cut on the word's real end with a longer fade (`work/v5_edges.py` REL table, `work/v5_clips.py`, from `clips.json.v4`); cold open P1 "children." whole, P4 "enough." whole, R5 line ends on live picture; R39 rebuilt (`work/v5_host.py`): "listed for a hundred million dollars" whole (v4 cut inside "million" before "dollars") + one clean retake "it sold for reported 22 million" + 0.12 s tail; R26.1 ends in Tucker's laugh: out +0.25 and a 0.35 s fade. Longer clips ripple everything after them (timeline.py), so the film is ~4.8 s longer than v4.
- **Freezes:** every host row's tail is LIVE footage when the raw audio after the cut is silent (`quiet_after()` in pr_plan.py), a hold only where he keeps talking in the source (none now). Cold-open "Myself." freeze+blur card REMOVED (no replacement invented).
- **Prince (Hotboxin') crop:** `1472:828:x:0` (1.30x, the smallest zoom that clears the TYSONPRO ad bar at source y 846), x per shot from `work/v5prince/crops.json` (44..448); the HOTBOXIN watermark sits under the subtitle band.
- **SFX:** 18 cues (v4: 56). One sound per graphic entrance, Epidemic recordings only (assets/sfx-premium), chapter cards = one thud, r20 = entrance + the door weight, title open = air + NEVERLAND hit. Levels as v4 (whooshes -20..-24 peak, hits -12.5..-16.5).
- **PLACED (final, 3rd lay) 2026-12-19 06:35: seq "Why Michael Jackson Built Neverland - full film v5", id 16e7b2b5-b56c-4f7e-a7ad-409a982527f5, 579.779 s: verify 401/401 exact, 401 clips, V1 65 clips ending frame 34752, no joint gaps, 0 offline.** v3/v4/v2/full cut untouched, his active sequence untouched. Earlier lays (aab67de5…, 951ab57c…) were mine and dropped after FCP XML backups in `premiere-backup/` (v5-before-redo-*.xml). What the 3rd lay changed vs the 2nd: R39 ends after "million" (299.42 raw); R33.1 ends after "bedridden" (no more "and they can't | they can't sit up" repeat; its subtitle too); cold-open P2 +0.07 s (after "Disneyland") and P3 +0.11 s (after "really"); shorter fades on R12.0/R23.1/R25.0/R36.0/R37.3 so the last consonant is not faded away. Files whose content changed under the same name are laid under NEW names (`work/pr/renames.json`: Premiere keeps the old duration for a same-path file; 89 entries incl. sub_151..224 stills, R33_1, p2/p3, music_bed2_x2). Bridge drops when Premiere is busy: `work/place_loop2.sh` resumes. Not saved/exported (his Ctrl+S). Level + ASR checks on every clip tail (all end on a whole word); NOTHING was listened to. Watch first: R12_0 "you," (comma, next word starts at once), R36_0 "movies." / R37_3 "this." / R25_0 "house." / R23_1 "house." (next word starts within 20-40 ms of the cut), R34b host tail (last frame looks like a blink). Provenance: palette files in assets/sfx-premium; `hit_lowhit.wav` is byte-identical to the older assets/sfx-film/lowhit.wav, source not recorded: "Epidemic only" is from v4's notes, not re-proved. Open: R26.1 "God damn" unbleeped (the f-word in R26.1 IS beeped 5.06-5.49), Steve Harvey (R28) in no sequence, voiceprint model yes/no, 5 unrecorded sentences, offline mix meter not run on v5, Prince still ~1.3x (ad bar).
- Scans run on the final files: tail/head words of every clip (ASR on `work/*/*.wav`), stray-frame scan (`work/v5_stray.py`; R16.0 last frame was a glitch frame, now held), last-frame contact sheet of all 65 pieces.

## (older) STATUS v4 (2026-12-18, ~23:35: v4 IS IN PREMIERE (v3 picture + new sound), waiting for Affan's review; NO MORE WRITES to v3 or v4 without his go)
- **v4 (Affan on v3: "too much noise and background stuff in some bits, sound effects cheap, video-gamey, make them premium, refined, expensive"):**
  seq "Why Michael Jackson Built Neverland - full film v4", id 6a5f2f39-be93-4cec-b31c-ac51211998e5 (bin NEVERLAND long-form): **442/442 exact, 0 offline, no SFX tail overlaps, -1.3 dB trim A2/A5, XML premiere-backup/full-film-v4.xml.**
  v3 436/436, v2 408, full cut 339 re-read after; his active sequence (v3) restored every time. Picture, stills, music and his voice = v3 (hard-linked in premiere-media/v4/audio). Not saved: his Ctrl+S.
  - **SFX** (`work/pr_film4.py` -> `work/pr/plan4.json`; baked `premiere-media/v4/audio/s4b_*.wav` (sfx4_* = the first, superseded bake); sources `assets/sfx-premium/`): v3's cheap ones measured by earshot rank: glimmer x3 (tonal 36 dB, "magic sparkle chime", "cheap notification" z+2.6), pure-sine boom (tonal 50 dB),
    filtered-noise "wide" x3, pitch-stepped swishes (7 in 7 s at r20), stamp (reads as a keyboard key) are out. In: Epidemic soft airy / soft clean / breeze whooshes (r20's six items = six different slices, no pitch shift),
    `hit_thudreverb`+`hit_lowhit` layered (phone band) for weight, `hit_basstail`+thud for NEVERLAND. Hits aligned on their ATTACK (0.02 s), not their peak (0.20 s). Overlapping tails faded (4 cuts). Every cue tonal < 17 dB (reject > 20). Body cues ~3 dB under v3: SFX-only -32.5 vs -30.3 LUFS. 56 cues (v3: 50; chapter cards = soft air + thud).
  - **Noise:** `work/noise_scan.py` -> `work/noise_gaps.py` -> `work/clean_clips.py`: fixed-profile denoiser (`work/denoise_voice.py`, lag 0, exact length) once on 19 of the 46 third-party clips. Steady hiss/room (p1 p3 p4 R21_0 R21_1 R17_1 R31_0 R37_0): floor -7 to -10 dB, speech -0.2..-1 dB.
    Moving crowd/music (R13_0 R13_1 R22_0 R12_0 R12_1 R14_1 R17_2 R25_0 R26_2 R36_1 R38_0): only 3-6 dB (R13_0 -21.4 -> -27.6, R22_0 -23.0 -> -28.0, speech -1.6 dB). The stem pass below handled R22_0, R38_0, R36_1; R13_0 and R12_1 are still NOT clean. The music bed is ~10-12 dB under those clips, not the cause.
  - **Stem pass (hub OK, existing demucs-venv, `workflows/vocal-stem.py`; FINAL after the advisor's checks, plan `work/pr/plan6.json`, files `premiere-media/v4/audio/*_y.wav`):** voice separated from crowd/music, then tried on every moving-noise clip with `work/stem_eval.py`, `work/speech_check.py` (bands, dropped words) and `work/word_check.py` (per word). KEPT only where it beat the fixed clean without losing speech:
    R22_0 (floor -28.5 -> -42.3, SNR 11 -> 25.6; highs 4-8 kHz -4.6 dB, ~2.5 dB duller than the fixed clean: a trade), R38_0 (floor -35.8 -> -44.7; 3 words read 6-11 dB low, likely music that sat on them), R36_1 (-36.8 -> -46.0). Built by `work/stem_build.py <clip> 0.126 _y 2500`: stem below 2.5 kHz, the fixed-profile clean above it (consonants never come from the stem), 12.6 % room kept, re-levelled on the 1-6 kHz speech band, v3's lift, a frame-wise fallback where the stem ate a loud frame.
    REVERTED to the fixed clean (stem gave no real gain or a worse cut step): R13_1, R12_0, R26_2. NOT cleaned: R13_0 (stem = original, crowd shouting counts as voice; DeepFilterNet dropped 23 % of its words), R12_1 (DeepFilter dropped 11 %), R14_1 R17_2 R25_0 (DeepFilter only slightly better than the fixed clean: not used). Every file carries v3's 143-sample (3 ms) limiter delay.
    Joins (`work/join_check.py`, whole-piece floors): R13_0 -> R13_1 steps -9.9 dB (R13_0 stays noisy). R38 stretch of the full mix: floor -39.3 vs -34/-38.5 around it: no hole.
    Process: `--resclips` removes before it places; if the bridge dies between the two, run `--place` (happened once, finished). `--update` is refused until the sequence matches the plan (run resclips first, update after).
  - Mix offline (work/mix_ab.py): -16.2 LUFS, -1.4 dBTP, 0 over (v3 -16.1 / -1.4). All measured, nothing heard.
  - Place recipe: `PRMEDIA=premiere-media/v3 PRMEDIA_A=premiere-media/v4 python work/pr_place.py --plan work/pr/plan4.json --name "<v4>" --wait-idle 120 --backup --setup --place --fix-ends --markers`, then `--resfx --verify`, then `--update --verify` (separate runs: update runs before resfx in one call).
  - Harvey is NOT in v4 (unanswered).
- **2026-12-18 v3 (Affan: "build the video ... from scratch to finish"):** seq "Why Michael Jackson Built Neverland - full film v3"
  (9:35) = v2 + R26 Tucker (stand-up, 3 pieces, lit carousel/Ferris wheel cutaway (OPRAH 2422.2-2425.5) over the copy's bad camera move) + R27 Eddie Murphy. R28 Harvey is
  NOT in it (YouTube 403 at 05:12; flag written; hub probes and messages a release). Drone shot not pulled (r39 is a designed screen).
- **v3 IS IN PREMIERE** (ABW12, id 44c8d044-2adc-4d69-949b-cac60aa4386e, bin "NEVERLAND long-form"): 436/436 read back exact,
  0 offline, 12 markers, -1.3 dB trim on A2/A5, XML at premiere-backup/full-film-v3.xml. Offline: -16.1 LUFS, -1.4 dBTP,
  0 stray frames. His active sequence was restored. Not saved: his Ctrl+S. v2 verified unchanged (408/408).
- **v3 build:** `work/pull_cut.py` -> `work/build_v3.sh` (media in premiere-media/v3, never FORCE the graphics renders) -> checks ->
  `PRMEDIA=premiere-media/v3 python work/pr_place.py --plan work/pr/plan2.json --name "<seq>" --wait-idle 90 --setup --place
  --fix-ends --markers --verify`, then the same with `--update --verify` (NO --clone: it would copy the old positions).
  v2's records are in `work/v2bak/`. Checks: pr_qa -> pr_offline -> pr_scan -> pr_flash (outputs/neverland-v3-offline-check.mp4).
- **R28 Harvey PULLED 2026-12-18 06:15** (download only): broll/pull-R28/R28_pp9_rix7zqQ.mp4, 1080p. Line at file 22.4-36.34 s
  (cut "He had 3,000 acres" 25.0-26.2); punch in past the steveharvey.com mark (crop 1728:972:96:0). NOT in any sequence:
  waits for Affan's v4 / v3 / not-at-all answer, relayed by the hub. v3 stays unwritten.
- **If Harvey is released:** add the row to PIECES in pull_cut.py + ORDER in timeline.py, build a v4 the same way.
- **FULL CUT IS IN PREMIERE** (ABW12, seq "Why Michael Jackson Built Neverland - full cut", id 04227933-928e-4b9c-b0e0-e88bcbfd0106,
  bin "NEVERLAND long-form"): 339/339 clips verified, 9:06.5. Handed to him: **NO MORE WRITES to it.** Unsaved until his Ctrl+S.
- **FULL FILM IS IN PREMIERE** (2026-12-17 ~18:05): seq "Why Michael Jackson Built Neverland - full film", id 73299e07-c8e5-40ff-839b-dd85fb17a872,
  408/408 clips verified (graphics V2, subtitles V3, names + end fade V4, his voice A1, clips A2, SFX A3/A4, music A5). The
  full cut (339 clips) is untouched. Unsaved until his Ctrl+S.
- **Rebuild v2:** `hf-graphics/build_film.py` + `render_film.sh` -> `work/pr_film.py` -> `work/pr_place.py --plan
  work/pr/plan2.json --name "<new name>" --wait-idle 90 --setup --clone --place --fix-ends --verify`.
- **QA:** `work/pr_qa.py` (mix, subtitles), `work/pr_comp.py` (composite stills). Hand-over note in the side-session notes folder.
- **Hub gate fixes done 2026-12-17:** `work/pr_fix.py` (stray source frames, V1 `*_f.mp4`), `co-p2-alpha-b.mov` (one subtitle line at a time), A2/A5 -1.3 dB (`trim` in plan2), `pr_place.py --update|--swap`. Checks: `pr_scan.py`, `pr_offline.py`, `pr_flash.py`. Figures in the hand-over note.
- **Rebuild order for the film layout:** `pr_film.py` then `pr_fix.py` (puts the frame fixes, gains and `co-p2-b` back into plan2).
- **Defaults to report:** cold-open look (hub-approved default 17 Dec); only 2 subscribe alerts (R18, R34b, 2.3-2.5 s).
- **Waiting:** pulls R26-R28 + drone shot: only on the hub's "Neverland go" (YouTube cleared, queue order).
- **Rebuild of the cut:** `work/pr_plan.py` -> `work/pr_render.py` -> `work/pr_place.py --backup --setup --place --fix-ends
  --markers --verify` (`--name` for a new sequence). Media in `premiere-media/` (the sequence links to it: never delete).
- **He is working in Premiere:** activate our sequence only to add tracks, switch back only if ours is in front.
- **Open:** pulls R26-R28 (YouTube blocked), voiceprint checks (`work/SPEAKERS.md`; model download waits for his yes).

## Constraints
- Hub: "AW Shorts HUB" (`local_3ae3a4cf-7107-4cdf-a50e-e1b313072860`). No git commits/push. Hub-only files: preset docs, LESSONS,
  PLAYBOOK, memory, lane lab-notes, yt_api.py.
- YouTube: the block was cleared 18 Dec 09:13 (hub), no flag active. Still pull only through pace.sh; no downloads without asking (Epidemic music/SFX is part of the task).
- Premiere: own NEW sequence only, under `premiere.lock` + `lanes/premiere/ACTIVE-WINDOW.lock`; never save/export his project; no writes after hand-off.
- No children on frame (flag to hub first). Allegations out. "asshole" beeped. Silent work only. No C: exports.

## Format / lane
Long-form 16:9 · 1920×1080 · 59.94 fps · lane Premiere · preset `presets/youtube/abundance-wisdom/PLAYBOOK.md` (gist) + LESSONS 1-47.

## Steps
| # | Step | State | Produced / note |
|---|---|---|---|
| 1 | Intake | done | `raw/C1562.MP4` (copy; original untouched) |
| 2 | Rough cut | done | `transcript/cuts.json` (his lines, 73.6 s), `work/clips.json` (44 pieces cut, 43 used), `work/timeline.json` |
| 3 | Audio polish | done in files | static gain + limiter per piece; "asshole" beeped (R36.1); `work/mix/voice.wav` |
| 4 | Color grade | LUT chosen | `grade/host.cube`; applied on the Premiere sequence at placement |
| 5 | Graphics | cold open built, waiting on the look | `BRIEF.md`, `hf-graphics/` |
| 6 | SFX | cold open only | `work/co-sfx.json`, `assets/sfx-raw/` |
| music | Score | laid under the whole film | `work/music.py` -> `work/mix/music.wav` + `work/music.json`; voice + music -15.0 LUFS, -1.4 dBFS, no SFX yet |
| 7 | Review | - | his, in Premiere |
| 8 | Export | - | he exports himself |

## Flags
- Recording lacks R5 sentences 2-3, all of R32, R34b sentences 2-3.
- R39 "listed for $100 million in 2020": the $100M listing was 2015 (FACTS row 5). Default: cut the words "in 2020", show SOLD 2020 on screen.
- R35 last take says "the kids" (an earlier take says "his kids").
- Defaults (not his approval): 60 Minutes in; Bashir option (a); R26-R28 + drone as marked gaps; Katherine voice over word card; Prince's words kept.
- claude-mem signed out since 7 Dec (reported to Affan).
- R33.2: "when I was little" is spoken under Oprah's next words; kept whole, partly talked over.
- R21: the script's "I share it with the kids" is not in the source audio (checked 2434-2480); dropped.
- R21 rides, R12 crowds, R38 driveway, R17 bumper cars have possible children: picture swapped (PICTURE-NOTES), not used.
