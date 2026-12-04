# RUN — Michael Jackson's LAST Tour 💔 (Abundance Wisdom Short) · STOP 1 raw cut

## ▶ STATUS: resume here
- **4 Dec ~09:20: Paris picture re-done on their note; new file in all three places (SHA-256 02a0f9f0…, previous at `renders/export_v1_blocky_paris.mov`). Details: BRIEF ▶ STATUS, DELIVERY-NOTE top. Nothing committed.**
- 4 Dec ~04:30: DELIVERY-NOTE.md final (adds: close-up sharpness, label/caption carry-overs, checks, cost). Lessons sent to the AW hub session; do not resend. Nothing committed.
**4 Dec 2026 ~04:20: STOP 2 DELIVERED, waiting for their review. Report = [`DELIVERY-NOTE.md`](DELIVERY-NOTE.md); build state = [`BRIEF.md`](BRIEF.md).**
- **File:** `outputs/Michael Jackson's LAST Tour.mov` (301 MB, 2205 frames, 60 fps, -14.0 LUFS, TP -1.6, QA: audio lag 0, no luma spikes); SHA-256 fe087a43… identical in both export folders.
- **Rebuild:** `stop2/compose.py stagea` → `STAGE=renders/stageA.mp4 CHUNKS=renders/chunks_final OUT=renders/finish.mp4 bash build/render_chunks.sh` (fresh chunk folder after any grade or picture change) → `build/export_cta.py renders/finish.mp4 renders/mix.wav <out>` → `build/qa.py <out> proof/qa`; sync proof `build/sync_check.py`.
- **Next:** their review (CNN host, title, by-ear list in `DELIVERY-NOTE.md`).
- **PC memory is tight:** heavy steps via `bash build/when_mem.sh <ramMB> <commitMB> cmd...`. A stopped background task can leave its python/ffmpeg children running: check and stop only your own.

**STOP 1 (history): the raw cut was PLACED for Affan's review** (3 Dec 2026, 16:34). Sequence **"Michael Jackson's LAST Tour - raw cut"** in ABW11, 48.0 s. **Not saved, not exported:** it exists only in the open project until he saves.
- **Placed:** V1/A1 9 clips, V2 2, V3 2 placeholders, 18 markers; read-back PASS; his Sequence 35 and playhead restored (§ Premiere).
- **Review first:** by-ear item 0 below (two stretches of talk inside the hook that the brief's words do not have).
- **Nothing was heard by ear** (silence rule). **By-ear list:** § NOT HEARD. **Deviations:** § Deviations from the brief. **His calls:** § Open calls.
- **⚠ Memory, measured ~16:45 on 3 Dec:** Premiere held 28.8 GB, free commit 2.1 GB of this 32 GB PC, with the project unsaved.
- **Cost:** about 1 % of the week (account-wide meter 52 % → 53 %).
- **Next, only after his OK:** captions, labels, SUBSCRIBE art, SFX and the rest of the AW finish.

## Job card
- **Channel / format:** Abundance Wisdom Short, 1080×1920, 60 fps, 48.0 s (2880 frames).
- **Finish lane:** Premiere (his open project, ABW11). **Look:** `presets/youtube-shorts/abundance-wisdom/`.
- **Spec:** `BUILD-BRIEF.md` (this folder) · sequence v1.2 `research/aw-mj-viral-2026-12-02/SEQ-last-tour.md`.
- **Go:** Affan, 3 Dec 2026, "build it raw" (research chat).
- **Constraints kept:** new sequence only · no save · no export · no `app.open` · no music bed · nothing on C: · no git commit or push · nothing played (silent decode only).

## Cut (source seconds on the container clock)
| beat | clip | source span | timeline |
|---|---|---|---|
| 1+2 hook + "I love to tour" | s1 | PHM 299.05–316.78 | 0.000–17.733 |
| 3 Paris | s3 | CAI0 497.47–502.40 | 17.733–22.667 |
| 4 Paris | s4 | CAI0 560.55–566.28 | 22.667–28.400 |
| 4b Katherine "only ten shows" | s4ka | KAT 24.89–28.93 | 28.400–32.433 |
| 4b Katherine "I don't want to do 50 shows" | s4kb | KAT 40.13–41.84 | 32.433–34.150 |
| 5 "This is it." | s5a | O2 18.44–20.22 | 34.150–35.933 |
| 5 "final curtain call" | s5b | O2 40.60–45.42 | 35.933–40.750 |
| 5 "Thanks, and see you again." | s5c | O2 46.72–48.90 | 40.750–42.933 |
| 6 CNN | s6 | CNN 113.955–119.02 | 42.933–48.000 |

- **V2 (picture only, the two J-cuts):** h1 Katherine runs on 10 frames (34.150–34.317) while the London crowd sound starts · h2 O2 arms-up podium 16 frames (42.933–43.200) while the anchor says "CNN" (Hammer is never on screen).
- **V3:** two SUBSCRIBE placeholders (README § 12): 20.80–23.60 (y1392) and 31.35–34.15 (y1582). No end screen.
- Numbers live in `premiere/beats.py`; the clips are `premiere/mezz/` (framing, gain and limiter baked in, 0.3 s handles; s5b has no head handle).

## Words as measured (large-v3 + wav2vec2 CTC; `asr/`)
1. Michael: "I don't like it, though. I know, but... I go through hell. **[extra talk A]** I go through hell touring. **[extra talk B]** Okay, I'll make it positive for you."
2. "You know the truth..." [off camera: "and action, Michael"] "I love to tour." (laugh)
3. Paris: "…he finally told us. He's like, okay, so I'm going on my last tour. And like, we were really excited for him"
4. Paris: "…he told us that we were going to sometimes be able to go into the audience and actually watch [it/him] perform"
5. Katherine: "And it was only ten shows that he had told them that he would do." / "He said, [mother/well] I don't want to do fifty shows."
6. London: "This is it." / "This is really, this is the final curtain call." / "Thanks, and see you again."
7. CNN: "CNN can now confirm from the L.A. coroner that Michael Jackson is dead."

**⚠ The hook holds two stretches of talk that the brief's word list does not have.** Both sit inside the specced span (PHM 299.02–308.74), so they were kept.
- **A, tl 2.7–3.9:** short window hears "What was he setting up though, I don't know" (`asr/phm8.json`); the whole-cut pass hears "What are you setting up, though? I don't understand." Speaker unclear.
- **B, tl 5.9–7.5:** "The main thing I love about touring is that" (`asr/phm9.json`; whole-cut: "The whole behind thing I love about touring is that…"). Michael's mouth holds a near-still smile through it (`proof/lips/lips_phm_gap2.jpg`), so it is likely someone off camera feeding him the line.
- After B the passes also disagree: "Okay, I'll make it positive for you" / "Okay, then I'll make it positive then".

**Whole-cut check** (large-v3 on the joined A1, `asr/joined.json`): every beat's line is there, with two mis-hearings: Paris's last word as "watch it **more**" (soft "perform", see by-ear 3) and London 5c (below). It also hears "This is really it. This is the final curtain call." (short window: "This is really, this is the final curtain call"). It mis-hears 5c as nonsense ("It's studio dinner time"); three short windows (`asr/o2c`, `o2d`, `o2e`) hear "(Thanks,) and see you again".

## Picture
- **PHM flashes:** three source flashes (the brief's two plus one on the source's own camera change at ~311.2) covered with neighbour frames; audio untouched. Proof `proof/s1_flash_covers.png`, `proof/s1_flash_luma.json` (no frame jumps more than 3.6 luma over its ±0.5 s median).
- **Paris:** 4:5 window on blurred fill, JACKSONOLOGY bug cropped out, Topaz Iris ×4, picture stops before the white flash (~567.27). Same window both sides of the 3→4 cut.
- **Katherine:** 250 % window above the subtitle bar (bottom row 776), Topaz Iris ×4, same window both sides of her mid-sentence cut (second half shifted 6 source px sideways).
- **London:** Topaz Chronos to 60 fps. The child in red (40.582–42.417) is never shown: adult crowd from 34.201 covers it, holding its last frame. Proof `proof/s5b_child_cover.jpg`. One head in the cover shot is partly hidden behind a black object (adult-sized).
- **CNN:** full width, source rows 0–250 of 360 on blurred fill; never face-cropped. The source fades itself down from ~118.45.
- **Joins:** measured on the delivered clips. Paris 3→4: face scale −0.9 %, shift 5 px sideways, 1 px vertical. Katherine mid-sentence: −0.2 %, 1 px, 4 px (SIFT, `premiere/match.py`; eye landmarks agree within 9 px, `proof/head_joins_eyes.jpg`). The first Katherine "head lock" was steered by the face box, which misreads a tight close-up, and made a ~65 px jump; it was replaced before placement.
- **Frame sheets (silent), one per beat:** `proof/beat_1-2.jpg`, `beat_3`, `beat_4`, `beat_4b`, `beat_5`, `beat_6`. Lip-check strips `proof/lips/`: PHM, Katherine, CNN good; Paris within ~0–2 frames; London mouth is mostly behind the mic (the close on "again" matches).

## Audio
- Static per-beat gain into the AW limiter, baked in: hook/Michael +1.2 dB, Paris A +9.8, Paris B +12.6, Katherine A +4.6, Katherine B +8.2, London +5.5, CNN +3.6. No music bed. 4 ms de-click ramps at every kept clip edge.
- Measured on the joined A1: whole cut −14.6 LUFS, true peak −1.6 dBFS; speech per beat −14.0 / −14.1 (Katherine B −14.5). No sample step at any of the 8 joins. `proof/joined_a1.wav`, `proof/joined_a1.json`.

## Sync
Pre-import proof on all 9 V1/A1 clips (`premiere/verify_mezz.py`, `verify_mezz.json`): audio lag 0 samples on every clip (correlation ≥ 0.999); picture within half a source frame of the source clock (worst 13.9 ms).

## Premiere
- New sequence id `89aaf03e-9763-4c7d-b7f1-eb857c5537e7`, bin "MJ LAST Tour", cloned from "Sequence 02" (1080×1920, 60 fps; its 26 clips unchanged). Sequences 92 → 93.
- Placed in one 14 s window under `premiere.lock`, with him idle 9.5 min. 13 files imported. No effects: framing, gain and limiter are in the clips.
- **Read-back by id: PASS** (`premiere/READBACK.md`): V1 9, A1 9, V2 2, V3 2, 18 markers, 48.0001 s; every start, end and in-point within 1 frame; V1 and A1 identical; V1–V3 visible, no clip disabled, no audio track muted.
- **His view:** "Sequence 35" restored, playhead ticks identical (27370224000000).
- **Unsaved:** `ABW11.prproj` was last written at 15:52:58, before the window. It is open from a six-deep `E:\Premiere Pro Exports\Adobe Premiere Pro Auto-Save\…` path, so Ctrl+S writes there.
- If the project is closed unsaved, the sequence is gone; the clips are on disk, so `run_window.py --run` rebuilds it. `--redo` replaces it only while it is still untouched.

## Deviations from the brief
- Edges moved to the measured word ends: Paris A 497.47–502.40; Paris B 560.55–566.28; Katherine A out **28.93** (28.71 clipped "do"); Katherine B 40.13–**41.84** (41.63 clipped "shows"); London 5c out **48.90** (48.70 clipped "again"); CNN **113.955**–**119.02** (113.84 caught the end of Hammer's "AJ"; 118.88 clipped the d of "dead").
- Hook runs 299.05–316.78. Total 48.0 s (brief ~47.4).
- Second CTA placeholder sits at y1582, not y1392: on Katherine's close-up y1392 is her chin.
- Third PHM flash covered (not in the brief).
- Paris and Katherine windows are nudged a few source px sideways on the second half of each cut so the face does not step.
- 4 ms fades at every kept audio edge (butt-joined clips clicked at one join). Rolling an edge into a handle brings that dip with it: re-render instead.

## NOT HEARD — by-ear list (nobody listened: silence rule)
0. **Check first:** hook extra talk A (tl 2.7–3.9) and B (tl 5.9–7.5): whose voice, and do they stay? To drop them: razor and ripple on V1/A1.
1. Hook: the producer's "just" at the head; whose "I know" it is (Michael's lips stay closed through "I know, but", tl 0.9–1.4); "though"; "hell touring"; one "you" or two, tl ~8.7–9.6.
2. Off camera "and roll it / action, Michael", tl ~12.0–14.6, before "I love to tour".
3. Paris "watch it" or "watch him", and **is her soft last word "perform" whole?** Cut out 566.28. Word ends disagree: 566.04 (faster-whisper), 566.37 (aligner). The level is back at the noise floor by ~566.24 and the "s" of her next word "so" starts ~566.32, so by measurement it is not clipped. A re-transcription of the line exactly as cut could not run (PC short of memory). If it sounds short, s4 is re-rendered with out 566.30.
4. Katherine "mother" or "well".
5. London: "This is really, this is…" or "This is really it. This is…", and does it stand alone; "see you again" (or "see you in July").
6. CNN: the onset of "CNN" right after Hammer's last word; "L.A. coroner".
7. The two short blips under the covered flashes, tl ~1.8 and ~5.9.
8. Every cut edge for clicks or clipped letters.

## Open calls for Affan
1. Have you used the "I love to tour" clip before?
2. Topaz Iris on Paris and Katherine is sharper but smoother-skinned than a plain upscale (`proof/topaz_iris_AB.jpg`). Keep it?
3. CNN: full width (current) or keep the "BREAKING NEWS / REPORTS: MICHAEL JACKSON DIES" lower third (complete from ~116.0).
4. Title (later): "Michael Jackson's LAST Tour 💔" or "His LAST Tour Never Happened 💔".
5. The quiet stretch before "I love to tour" is kept (someone off camera is cueing him). Trim it to ~2 s?

## Gates to say again at delivery
- Nothing was heard by ear.
- The cold read covered v1.2 **before** its last 9 fixes.
- The middle beats (Paris "last tour", Katherine 10→50) are unproven on Instagram.
- Lock: centre 115K, range 30K–650K, P(≥500K) ≈ 9 %.

## Not done at STOP 1 (by design)
Captions (HELL red, no number coloured) · beat labels (PARIS · HIS DAUGHTER, 2012 · KATHERINE · HIS MOTHER · LONDON, MARCH 2009 · CNN · 25 JUNE 2009; none in 0–3 s) · real SUBSCRIBE art · SFX · zooms, edge lines and the rest of the AW finish · export. Keep the Paris label ≤ 3.0 s and Katherine's ≤ 2.9 s, or move the CTAs.

## Rebuild
`premiere/render.py inputs | topaz | mezz <id>` (one id per process) → `levels.py` → `build_place.py` → `python -I premiere/run_window.py --run` (or `wait_window.py`) → `python -I premiere/verify_readback.py`. Proofs: `sheets.py`, `verify_mezz.py`, `eyes.py`, `match.py`, `joined.py`. Topaz intermediates are disposable cache in `X:/Caches/mjlt`.

## Cost
Weekly all-models meter 52 % at the start of this build session → **53 %** at placement (3 Dec; read from the app's usage card). It is account-wide, in whole percents, and other sessions share it, so read it as "about 1 % of the week". Fable weekly: 0 %.
