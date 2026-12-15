# RUN: dorka-last-pup-cup (AW Short, "Bomb Dog's Last Pup Cup 💔", out-of-niche TEST)

## ▶ STATUS: resume here (15 Dec 2026 ~12:55 machine clock, THE FULL EDIT IS BEING BUILT; his go = the Tella walkthrough + "start the build")
- **His go (typed in the run session):** https://www.tella.com/video/video-editing-walkthrough-760n80k9 + "start the build". Walkthrough read from audio +
  sampled frames only (never opened in a browser): `walkthrough/`, brief resolved in `BRIEF.md` (N1-N12), creative pass in `CATALOG-PASS.md`.
- **His live timeline = the picture lock** (read-only read-back 12:20 and 12:38, identical: `premiere/readback_1220.tsv`, `readback_1238.tsv`).
  His Premiere is NOT touched by this build: code-built render, review copy only, nothing saved or exported there.
- **Built so far:** `build/make_timeline.py` (19 shots, 44.383 s, 2663 frames at 60; the one 1.14 s pause trimmed, his title blurred while it
  shows, head lock on the hook, all Dodo in the AW letterbox, ending 100 -> 50 % ramp + grey + end text + fade), `renders/dialogue.wav` (his clip
  Levels, per-source gain in `build/gain.json`), captions (`captions/captions.txt`, 59, via `captions/words_dorka.py`), `build/fx/render_dorka.py`
  (E17b light leak at 14.033 + the end text), `build/topaz.py` plan (Chronos on every shot, Iris only on his large-face shots).
- **Order from here (GPU steps via `bash build/gpu_run.sh "<what>" <log> <cmd>`):** stage A render (`stage_a.py render renders/stageA.mov`) ->
  Topaz (`build/topaz.py`, check one output for the watermark first) -> caption pass (`captions/capcut_pass.py renders/caps_code.mov
  renders/caps_capcut.mov`) -> `render_dorka.py sfx` + `build/mix.py` (two passes for the static gain) -> `win/finish_chunks.sh` ->
  `build/export_cta.py` -> `build/qa.py` -> `win/deliver.sh` (review copy to `outputs/` and `X:\Claude Projects\Exports\`, NOT Final Renders).
- **Re-read his timeline right before the final render** (`python -I premiere/run_window.py --readback`, diff against `readback_1220.tsv`).
- **Cost:** quoted 3-5 % of the weekly cap (about $65-110), no subagents; advisor called once.

## (superseded) STATUS 14 Dec 2026 19:47 PKT, RAW CUT DONE
- Sequence **"Dorka last Pup Cup - raw cut"** in ABW12, 53.50 s (3210 frames, 60 fps): V1+A1 16 clips (rows 1-9), V2 7 muted
  cutaways, V3 end text, 7 markers. Read-back = plan, no mismatches (`premiere/READBACK.md`). **Project NOT saved, nothing exported.**
- Brief = `research/aw-dog-2026-12-14/BUILD-BRIEF.md`. Not done in this pass: captions, grade, Topaz, head lock, SFX, music, CTA.
- Do not rebuild over it: he may be working in it now.

## Checks (on the read-back)
- Shares: pw8AGnc1ulk 64.3 % (45.4 + 18.9), The Dodo 22.6 %, xfP-gNw7i48 13.0 %.
- Audio: -17.07 LUFS, peak -1.80 dBFS; re-transcribed, every line present. One static gain per source (`proof/LOUDNESS.md`).
  Last-day audio = format 234-19, en-US original.
- Music: soft bed under The Dodo's narration (kept); none on his last-day audio.
- Picture: no subtitle fragments on Dodo crops; `analysis/flash_check.py` 2 flags: C3 at 59.333 (two identical frames) and 3b's
  first frame (hidden under C3b). Row 9 ends on her close-up, no end card.

## Differences from the brief
1. His title "Saying goodbye to my soul dog" is burned into the last-day picture until source 8.35 s: it shows over the hook.
2. Edges: 2a out 7.52 (7.45 clips "has"); 2d out 24.90 (24.40 cuts "or so"); 5 out 7.05, on his own picture cut (7.10 flashes).
3. Row 3 = two clips (3a/3b, shot change), each with a keyframed follow pan (the dog crosses the frame).
4. C3b added: 3b's picture is a blurred camera whip. It shows Dorka sniffing a hillside (same Dodo video).
5. C4 added over row 4: the selfie can't hold his face and Dorka in 9:16. C4 = him on the couch with his guitar, her head on him.
6. Dodo phone clips are about 1296 px wide, not 608. Rows 3a/3b are 2.23x, the two cutaways 1.78x: soft.
7. C3 starts at source 59.30 and C6 holds to 44.80 (on his picture cuts, no slivers).
8. Row 6: he is out of frame for the first 1.8 s before C6 (Dorka in the back), and the source itself cuts to her close-up at
   46.73 under "This is our last time together" (the same shot as C1), not to him.
9. ASR hears "Oh, I love you so much" (8c); the brief says "we love you". For his ear.
10. Row 2d keeps a 1.1 s pause ("for the ... last"): optional tighten.

## Cost
Quoted at the start: about 0.5-1 % of the weekly cap (about $10-22). No advisor calls, no subagents. Actual not measured.

## Sources
| Key | Video | Section pulled (source time) |
|---|---|---|
| lastday_a / lastday_b | pw8AGnc1ulk "A big piece of my heart went with her 💔" (Dorka and Monte), video 270 1080x1920, audio 234-19 | 00:00-01:20 / 01:40-02:58 |
| dodo | 6AxeLmhfDK0 The Dodo (2021), 1920x1080 29.97 | 00:15-01:10 |
| tumor | xfP-gNw7i48 "Dorka had a tumor 🥲" (Dorka and Monte), 1080x1920 60 | whole |

End-text date source (research session): his IG bio "Dorka 12/11/2026 💔"; no spoken source exists.

## Files and lessons
`analysis/cut.json` -> `analysis/plan_cut.py` -> `premiere/plan.json` -> `premiere/build_place.py` -> `premiere/run_window.py`.
WhisperX ran per file (`analysis/asr_read.py`, same large-v3 + wav2vec2 engine as transcribe.sh), under gpu.lock.
Both are in `lanes/premiere/lab-notes.md` (2026-12-14, appended, not committed):
- A 29.97 source in a 60 fps sequence: `setInPoint` floors to the source frame, then to the 1/60 grid, so the in can land one
  sequence frame before a shot cut. `plan_cut.py` `snap_src` models it.
- The "Import Files" box hung at 0 % on the first large PCM .mov of a window; importing that one file alone worked
  (`premiere/import_one.py`, which cancels the box with a posted WM_CLOSE if it stays).
