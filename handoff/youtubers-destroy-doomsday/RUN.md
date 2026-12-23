# YouTubers DESTROY Avengers Doomsday (AW Short)

## ▶ STATUS: resume here (23 Dec 2026)
**v4 is the finished full edit (23 Dec), sent to Affan.** **In Final Renders on his word (23 Dec, "Put it in final renders, please"), sha256 e7dacc0f24eacee3..., matches Exports. The three stand-ins are still in it; build v5 only if he asks for the swap.** `outputs/YouTubers DESTROY Avengers Doomsday v4.mov` + `- review.mp4`, same in `X:\Claude Projects\Exports\`. Any change = v5. v3 was never sent (caption on Kermode's mouth 20.5-21.1 s). OPEN: three stand-ins (X-Men balcony, the Russos' Doomsday press tour, Reed screaming) wait for the clips; see build_v3/proof/NOTES_CHECK.md.
- Lesson from v4: sweep EVERY speaking shot for captions on the mouth (`build_v3/build/sweep.py <file>`), not only the ones someone named.
- Lessons from v3: a full-frame talking head that drops cannot be lifted off the caption (the picture runs out at the bottom) -> letterbox that shot. Topaz `chr-2` pulses soft/sharp on lightning -> `apo-8` for those shots (`build/fi_test.py`). `mouthcheck.py` ignores the cover clamp -> check stills. A bright source needs a lower exposure hit (`peak` on the transition).
Full edit built in `build_v3/` (code only, house engine; Premiere stays read-only). Brief: `BRIEF-FULL-EDIT.md`. Next delivery = **v5**, never overwrite v1-v4 or anything in Exports.
- His cut: 24 pieces, 44.4167 s, 2665 frames, `build_v3/build/cut.py` (checked against `premiere/readback.tsv`).
- Build order: `build/mt.sh` -> `build/dialogue.py` -> captions (`captions/words_dd.py`, `make_plan.py`, `render_caps.py`, `capcut_pass.py`) -> `build/run_stage.sh` -> `topaz_real.py` -> jitter check on the plate -> `finish.py` -> `mix.py` -> `export_cta.py`.
- Creative layer: `build/dd_fx.py` (handle tags, $17 strip, cast cards, Frost and Thaw). Loop = one zoom through the join (`loop_curve` in finish.py).
- Slots 1 + 2 come from the official Final Trailer 4K on disk (same shots he showed).
- **OVERLAY SLOTS (23 Dec 10:20):** 1-2 = the shots he named (official trailer, same shots). **5 Thanos = 4K, from his own Thor scenepack ("whatever shot just show Thanos cleanly").** STAND-INS until YouTube unblocks: **3** = whole team, official 4K trailer (he named the X-Men balcony, sx3Qt1RgL8A 2:28); **4** = the Russos at the 2019 Endgame premiere, his own file (he asked for the Doomsday press tour); **6** = Reed on the battlefield, 4K trailer (he named Reed screaming "Answer me, Victor!", 2:08-2:10). Sources: `src/SOURCES-overlays.md`.
- To swap: `analysis/wait_and_pull_overlays.py` pulls the real ones when the block ends -> edit `build/late_sources.json` + `build/late_slots.json` -> `bash build/mt.sh`, `build/run_stage.sh`, `build/run_topaz.sh <list> S16,S18,S23`, `build/run_finish.sh finish`, `mix.py`, `export_cta.py` -> next version number. Never say the stand-ins are what he asked for.
# RUN: youtubers-destroy-doomsday (AW Short, "YouTubers DESTROY Avengers Doomsday")

Brief: `research/aw-doom-verdict-2026-12-21/BUILD-BRIEF.md` + `BRIEF.md` §1, §7, §8 (nine rows approved by Affan 22 Dec: "approved start the build", "raw build in premiere").
Hub: `local_3ae3a4cf-7107-4cdf-a50e-e1b313072860`. Started by `local_7e02fd5a-03dd-428f-9819-60c09fa2d87d`.
**RAW CUT ONLY:** framing, one static crop per camera shot; no tracking, zooms, captions, labels, graphics, music, grade, upscale. Never save or export his project, never move his playhead, never write to his sequences. No commits.

## ▶ STATUS: resume here (23 Dec 00:40) RAW CUT DONE, waiting for Affan's creative direction
- **File:** `outputs/YouTubers DESTROY Avengers Doomsday - raw cut v1.mp4` (54.15 s, 1080x1920, 60 fps, 26.2 MiB). Sent to the hub 23 Dec.
- **Version names (hub, 23 Dec):** Affan knows this cut as **raw cut v2** (`outputs/... raw cut v2.mp4`, same bytes as the v1 file on disk; the first 00:29 render he was sent as v1 lost "poop" and was overwritten). Leave both files. Any change, even one frame, is v3 next; never reuse a name.
- **Premiere:** sequence and bin "YouTubers DESTROY Avengers Doomsday - raw cut" in the open ABW13.prproj (the Auto-Save copy on E:). Read back, 0 mismatches (`premiere/READBACK.md`). His Sequence 04 and playhead restored. NOT saved by us: it lives only in the open project until Affan saves.
- **Sources:** Affan's own IDM downloads in `E:/Bullshit Folder/Henry/` (read only) for P, C, S, K, R. Windows cut with `cut_local.py`. Greg (Q7sl_67yKSU) is missing; `wait_and_pull.py` still waits on the YouTube block for him alone.
- **Changes from the approved text:** row 1 has a hidden swear ("That shit was poop"), beeped; row 3 = the Snarky Jay swap; row 7 is "the what-the-fuck moment", not a stumble, beeped. The rest is word for word.
- **Row 7** is the wide three-person shot for the whole line: static 2.6x crop on Jay, softest picture in the cut.
- **To put Greg in:** pull G1, `make_mezz.py G1`, measure row 3, replace piece '3' in `analysis/pieces.py`, re-run gen_cut -> level -> plan_cut -> render_cut. Later rows move by themselves. The baked `src/*_v1.mov` are in his project now: never overwrite them. If Affan has worked in the sequence, build a v2 sequence.
- Chain: `pieces.py` -> `gen_cut.py` -> `level.py` -> `plan_cut.py` -> `render_cut.py` / `premiere/run_window.py --run` -> `verify.py`.
- Levels: -17.1 LUFS overall, peak -2.0 dBFS (`proof/LOUDNESS.md`). Not listened to by ear.
- Lesson: Whisper put the end of "poop" 0.3 s early and the first render lost the word. Transcribe each row alone from the finished file before calling it done.

## Checks from brief step 4: closed 23 Dec, except row 3
- Row 3 with Greg: what his "this" points at is still unread (video not here). Rows 6, 7, 9, 4 and 8 checked: see STATUS. Row 9 ends 30:43.55, just before the picture cut at 30:43.57.

## Sources looked for elsewhere (one pass, 22 Dec ~02:50): NONE usable
- TikTok, plain yt-dlp, no login: Reel Rejects 15 Dec review (7719675917001297165), Kermode and Mayo 18 Dec (7720713599349427478), RedLetterMedia 19/20 Dec: all 720p or less with captions burned on. Contact sheets `proof/alt_*.jpg`. @moistcr1tikal, @penguinz0, @snarkyjay, @kermodeandmayostake: uploads not listable.
- Dailymotion public search: no upload by any of the five.
- X and Facebook: not listable without a sign-in; not checked.
- The Kermode and Reel Rejects TikToks are transcribed only as an early ear check (`asr/alt_*.fw.json`), never as sources.

## Early ear check from the TikTok copies (22 Dec ~02:59, faster-whisper large-v3; the YouTube pulls still decide)
- Row 4: heard word for word as approved ("nobody nobody not one person in this car crash of a movie is doing this because they think it's a good idea everyone is here to pick up the paycheck"). He carries straight on: "and and i'm going to say this...", so hear the out point.
- Row 3: not in Greg's short version. There he says of Downey "He did a good job, I just didn't find the Doom all that compelling": read the YouTube context with that in mind.
- Row 8: "Please don't go and see it" is not in the Kermode TikTok (it ends on another line, "until you stop paying for it").

## Deviations from the brief
- Pull windows for the nine primary lines are widened so each has 20 s either side (brief step 4); swap windows as §7. Dan Murrell (row 1 swap) is not pulled unless row 1 fails.

## 22 Dec 06:17
- Affan asked to see the sequence: none exists yet. Block still on (auto check 06:06). Searched X:\Claude Projects, X:\ClaudeData, E:\Bullshit Folder, Downloads: none of the six videos is on disk.
- Offered: if he saves the videos himself into src/from-affan/, build from those at once (cut the BRIEF section-7 windows from them). Background wait-and-pull still running.

## 22 Dec 08:07, read-only Premiere check
- Open project: ABW13.prproj, from an Auto-Save folder on E: (nested six deep). Sequence 02 is there to clone; no sequence or bin of ours yet. His view: "Lexis Star - Full Episode v2". Tell him about the Auto-Save path.
