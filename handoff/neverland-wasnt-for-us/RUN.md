# RUN: Neverland Wasn't For Us (AW Short, Paris Jackson × Michael Jackson)

## ▶ STATUS: resume here (8 Dec 2026, 01:25)
**Revamped sound delivered (MP3).** His note (8 Dec, chat): "sound effects are cheap sounding give me a revamped mp3 file".
- `X:\Claude Projects\Exports\Neverland Wasn't For Us - revamped sound.mp3` = `outputs/Neverland Wasn't For Us - revamped sound.mp3`, sha256 `42f705cf…606cd` at both:
  the WHOLE soundtrack (voice + new SFX + CTA cues, 34.833 s), meant to replace the .mov's audio. Report: `DELIVERY-SOUND-V4.md`.
- Build: `python build/sfx_v4/sound_v4.py` -> `renders/mix_v4.wav` (+ `sfx_v4_stem.wav`, `sfx_v4/*.wav`). Gates: `proof/sound_v4/`.
  Same events as v3, new takes (cd2-whoosh-airy-short x4, mg-zoom-airy, pi-short-wide-dry, mg-whoosh-dry x2), crest ON each
  event, phone-band levels (cuts -21, graphics -23, peak cap -14 vs the local voice peak); the NEVERLAND label shares the leak cue.
- The .mov finals are UNCHANGED (v3 audio). Re-mux the new mix into them only on his word.
- Title + tags for YouTube (8 Dec): `TITLE-AND-TAGS.md`. Pick "Neverland Wasn't For His Kids 🥹", 5 alternates, 18 tags.

### v3 FINAL (8 Dec 00:00)
**FINAL delivered (v3).** His review (7 Dec, chat): "pull paris's face down a lil in the shots thats it just give it to me after that".
- Final: `outputs/Neverland Wasn't For Us.mov` = `X:\Claude Projects\Exports\Neverland Wasn't For Us.mov` =
  `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\Neverland Wasn't For Us.mov`, sha256 `7c38a575…020e4` at all 3 (291,294,433 B).
  QA PASS (`proof/qa_v3/qa.log`). Report: `DELIVERY-FINAL.md`.
- v3 = v2 + ONE change: Paris's picture dropped 130 px on her setups PJ / PJL (`make_timeline.py` EXPOSE_TOP, the exposed top
  = `stage_a.soft_fill_top`). Follow-ons: E05 eyes re-measured (`renders/fx_work/eyes.json`, Paris y 383 -> 544), the E17b face
  guard moved to her MEASURED face (`nwf_e17.FACE` (625, 530)), Topaz S01 tail-cloned 127 -> 128 (`topaz.py --clone-tail S01`).
  Only frames 0-131, 175-275, 429-563, 684-772 changed (v2 vs v3 finish diff); audio, captions and mix untouched.
- "thats it" read as: keep the spider ride, keep the hard end; the two Premiere marker-comment fixes stay unapplied.
- **Re-run chain:** `build/make_timeline.py`, then **`build/finish.py centers`** (zoom layers: never skip it, see
  HUB-NOTES bug 7), then `stage_a.py track/render`, `topaz.py [--only ..] [--clone-tail S01]` and the captions
  (`captions/render_caps.py` + `capcut_pass.py`). Then `render_nwf.py taps` + `measure_eyes.py` (E05), `win/finish_chunks.sh`
  (entry `build/fx/render_nwf.py`). Then `render_nwf.py sfx <static dB>` and `build/mix.py`. Then `build/export_cta.py` and `build/qa.py`.
- v2 inputs kept for rollback: `renders/{stageA,stageT,finish}.v2.*`, `renders/topaz_v2/`, `renders/timeline.v2-before-paris-drop.json`.

### STOP 2 (delivered 7 Dec 21:40): `DELIVERY-STOP2.md`, review copy `Exports\Neverland Wasnt For Us - STOP2 review v2.mov`.

### STOP 1 (delivered 7 Dec 14:10, passed by the hub)
- Built "Neverland Wasn't For Us - raw cut" in ABW11.prproj, read-back PASS (`premiere/READBACK.md`), report `DELIVERY.md`.
- Marker-comment fixes still pending his go ("NOTE B5 IN": six of eight re-reads; "B5 HARD END": the "you know" at
  18.70-18.95, drop the music-tail offer).
- **Never re-run** `premiere/run_window.py --run`. Read-only re-check: `python -I premiere/run_window.py --readback`, then
  `python -I premiere/verify_readback.py`.

## Job
- Brief: `BUILD-BRIEF.md`. Locked words: `SEQUENCE-LOCKED.md` (5 beats, order kept).
- Lane: Premiere (ABW11). Preset: AW Shorts (`presets/youtube-shorts/abundance-wisdom/SESSION-START.md`).
- Sources (on disk, nothing downloaded):
  - CHD = Call Her Daddy, 1920x1080, 23.976 fps.
  - OPR = Oprah 1993, a 1440x1080 50 fps upscale.

## Constraints in force
- `premiere.lock` for every Premiere call. Never save, export or `app.open`, and never move his playhead or active sequence.
- Work in silence. No Topaz or clean-up at STOP 1. No downloads, YouTube or Instagram.
- Write only inside this folder. Hub-owned files (HUB, LESSONS, RESULTS, memory, lab-notes) go through the hub.

## What was made (durable)
| step | output | notes |
|---|---|---|
| mezzanines | `seq_src/nwf_chd_w420_v1.mov` (CHD frame 10070 on), `seq_src/nwf_oprah_w2535_v1.mov` (OPR 2535.0 on) | `analysis/make_mezz.sh`; lag CHD -1.25 ms, OPR 0. **Imported by Premiere: never overwrite (a re-make is `_v2`).** |
| picture-fix files | `seq_src/nwf_oprah_b4p2_jcut_v1.mov` (B4 J-cut hold, 0.12 s), `seq_src/nwf_chd_b1_hold_v1.mov` (B1 tail hold) | `analysis/make_special.sh`; verified frame for frame (`analysis/verify_special.out`). Imported: never overwrite. |
| word readings | `asr/*.medium.en.*` (mezzanines, gapped edge variants, whole cut, join test) | medium.en, CPU int8, one at a time under `.asr-lock` |
| edges | `analysis/edges_*.out`, `analysis/variants*.out`, `proof/spectro/*.png` | Test (a) RMS within 3 dB of a pause; test (b) the re-read |
| plan | `premiere/plan.json` (`analysis/plan_cut.py`, run with `B4_OUT=66.9667 B5_OUT=18.6333`) | 8 rows, total 40.550 s |
| levels | `proof/LOUDNESS.md`, `analysis/gains.json` | -17 LUFS per beat, peaks -2.1 to -3.7 dBFS |
| framing | `analysis/geometry.py`, `proof/FIRST_LAST_frames_9x16.jpg` | Faces measured centred within 30 source px |
| gap 1 | `proof/gap1/`, `analysis/gap1_sharp.json` | vs the Prince ABC anchor |
| gap 2 | `proof/minors/B*_EVERY_frame.jpg`, `analysis/minors_placed.json` | 1,316 placed frames, no child |
| B-roll | `proof/broll/` | No aerial on disk |
| Premiere | `premiere/` (forked from the Speed kit, plus a pixel-aspect guard and read-back column) | Window 14:04:25-14:04:33, `premiere/run_window.log` |

## Log
- 7 Dec: intake read → mezzanines + lag → word readings → edges and variants → plan + loudness → whole-cut re-read →
  join test (B4→B5 "Like", mixed) → proof frames → kit fork → advisor review (pixel-aspect guard, every-frame minors,
  frame 3324) → Premiere window (8 s) → read-back PASS → report.
