# RUN: Michael Jackson's Daughter REFUSED (AW Short, Paris Jackson: Josh Peck + Call Her Daddy)

## ▶ STATUS: resume here (11 Dec 2026 19:13: raw cut PLACED and checked; WAITING FOR HIS GO)
- **Do nothing to Premiere without his go.** No full edit yet, no save, no export, no music.
- **Where:** `ABW12.prproj` -> bin + sequence **Michael Jackson's Daughter Refused - raw cut** (id a5220d8c-3fc8-404c-90cb-40db3c262841). ABW12 was the hub's call (11 Dec), not Affan's own words. **Not saved** (at 19:15 the file was last written 14:56 and the title still showed `*`, so his own work in ABW12 was unsaved too).
- **Next, only on his go:** the full edit (captions, labels, head lock at the marked cuts, push-in on beat 5, subscribe prompts, grade; never music).

## Raw cut record
- **Length 26.983 s** (1619 frames at 60 fps), 10 clips on V1/A1, 22 markers, V2+/A2+ empty. 1080x1920, 60.000 fps, non-drop, 48 kHz, square pixels, V3/A3.
- **Read-back:** PASS (`premiere/READBACK.md`): in-points as planned, no gaps, A1 in step with V1, Motion and Level as planned. Position HOLD on beat 2's three keys was written (not re-sampled).
- **Source share:** Call Her Daddy 15.58 s (57.8 %), Josh Peck 11.40 s (42.2 %). **One person speaks (Paris)**: `source_share.py` / SOP rule 1 also ask for 2+ voices; the five lines are the ones he approved.
- **His view:** he had made "Sequence 01" in ABW12 and was in it; restored, playhead ticks identical (23229763200000). Window 10 s. Dialog watch stopped, lock released.
- **How the sequence was made:** from our blank helper clip `seq_src/mjd_helper_1080x1920_60.mov` (no "Sequence 02" in ABW12; no setSettings, nothing imported from ABW11); the helper and its temp bin were removed again.
- **Not checked:** the picture inside Premiere (his timeline was not opened); nothing was listened to.
- **For his eye:** lip sync on beats 1-3 (picture shifted 2 frames in the mezzanine); beat 2 framing sits still on her, then jumps to Josh at 6.83 s.
- **Re-read only:** `python -I premiere/run_window.py --readback`, then `python -I premiere/verify_readback.py`. Never `--run` / `--run-new` again.

| Beat | Timeline | Source |
|---|---|---|
| 1 | 0.00-4.45 | Josh Peck |
| 2 | 4.45-7.47 (Josh on screen from 6.83) | Josh Peck |
| 3 | 7.47-11.40 | Josh Peck |
| 4 | 11.40-17.25 | Call Her Daddy |
| 5 | 17.25-26.98 | Call Her Daddy |

## The cut as planned (26.983 s, 10 clips; plan = `premiere/plan.json`, built by `analysis/plan_cut.py`)
| Beat | Source | YouTube seconds placed | Words (second reading of the placed audio matches) |
|---|---|---|---|
| 1 | Josh Peck | 3644.23-3645.55, 3645.87-3646.93, 3647.70-3649.77 | someone came to my show dressed like my dad and was like front row and center. |
| 2 | Josh Peck | 3699.92-3702.93 | And I just looked at him and I was like, I'm not going to moonwalk if that's what you came here for. |
| 3 | Josh Peck | 3709.28-3713.22 | I think he thought it was funny and I think he understood that it was, it was lighthearted and stuff. |
| 4 | Call Her Daddy | 3791.41-3795.93, 3796.38-3797.71 | I'm doing a rock show. I'm screaming into a microphone and someone's like, why didn't you moonwalk on stage? And it's like, that's the wrong show. |
| 5 | Call Her Daddy | 3770.73-3771.71, 3775.18-3782.08, 3783.31-3785.16 | if you're going to try and turn someone into something that is one of a kind when no one else has been able to hold a light to that. You're going to make yourself miserable doing that. |

## Where this differs from the brief's times (all measured on the audio)
- Beat 1 in 3644.14 would include "But"; moved to 3644.233 (cut inside running sound, 10 ms fade in). Out 3649.48 would clip "center" -> 3649.767.
- The first trimmed pause sits between "show" and "dressed" (not after "dressed"); the second pause (before "and was like") is trimmed too.
- Beat 2 in 3699.66 was inside the previous word -> 3699.917. Out 3702.70 would clip "for" -> 3702.933 (15 ms fade).
- Beat 3 in 3709.10 would include the end of "um" -> 3709.283. Out 3713.02 would clip "stuff" -> 3713.217 (only the faintest end of the "ff" goes).
- Beat 4 in 3791.408 (test readings never heard "show"). Fallback if he hears it: 3790.24 (+1.17 s, "yeah, I'm doing a grunge show.").
- Beat 5 out 3785.80 would end on a stray "um" after "that" -> 3785.158. Inside edges moved so "to", "try" and "You're" stay whole.
- Length 26.98 s (brief 27.69).

## Checks done offline
- **Words:** WhisperX large-v3 on the placed spans (`asr/p_*.txt`): all five beats match.
- **Lip sync:** the Josh Peck section download had the picture ~2 frames AHEAD of the sound. Fixed in the mezzanine `seq_src/mjd_jp_v2.mov` (picture delayed 2 frames, audio untouched). Call Her Daddy in sync.
- **Time base:** both mezzanines match their sources (cross-correlation 0.99+).
- **Loudness:** each beat -17 LUFS, none peak-capped (`proof/LOUDNESS.md`). JP pauses are gated near silence, CHD has very faint room noise.
- **Picture:** `proof/crops_first_last.jpg` (Paris centred; beat 2 ends on Josh as the source cuts, last 0.63 s; brief said 0.47), `proof/second_faces.jpg` (extra detections are hands, props, an adult wedding photo; no child), `proof/sharpness_faces.png` (JP a bit softer than CHD; full-height crop kept, no upscale).
- In every CHD frame: the show's own "CALL HER DADDY" mic cube; part of an adult wedding photo at the left edge of some frames.
- **Markers (22):** beats, 2 label slots, 2 subscribe slots, 7 head-lock, 1 push-in, 4 ear checks, END.

## Kit
Forked from `projects/mj-paris-night-he-swore/` (`analysis/`, `premiere/`). Changes: per-source frame rates; `run_window.py` also waits for the project to be in front; `verify_readback.py` without that job's beat-6 checks; `place.tmpl.js` sets HOLD on beat 2's framing keys (eyeball: framing sits still on her, then jumps to Josh on the source cut).
