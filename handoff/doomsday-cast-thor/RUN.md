# RUN: doomsday-cast-thor (AW Short, "Doomsday Cast Can't Handle THOR 🤣", version A)

Brief: `research/aw-ten-2026-12-19/aw-doom-thor19/BRIEF.md` (▶ STATUS, rows 1-10). Rules: `research/aw-ten-2026-12-19/BUILD-GO.md` § Every build brief carries. Hub: `local_3ae3a4cf-7107-4cdf-a50e-e1b313072860`.
Kit forked from `projects/damon-cruise-safety-guy` (`analysis/fork_kit.py`). Raw cut only: static framing per clip, no tracking/zoom/graphics/captions/music/grade.
**Labelling rule:** Hemsworth answers MACKIE (GMA, 7 Dec), never Pugh. Rows 7-10 are labelled that way (Mackie, then Hemsworth live answering Mackie).

## ▶ STATUS: FULL EDIT DONE and placed (20 Dec ~08:07 machine time), waiting for his review. Usage 84 % at start, 85 % at end.
Master `X:\Claude Projects\Exports\Doomsday Cast Cant Handle THOR.mov` (H.264 crf12 + PCM 24-bit 48k, 1080x1920 60 fps, 33.92 s, -14.0 LUFS, TP -1.6 dBTP) + review `...THOR - review.mp4` (H.264/AAC, 20.3 MiB). New sequence "Doomsday Cast Can't Handle THOR - full edit" in ABW12 (1 clip V1 + A1 = the master; his active sequence "Tucker Internet Dog Gone - raw cut" and playhead restored, ticks identical; the raw-cut sequence untouched; nothing saved or exported by us).
Built on his notes: his trimmed cut kept as is (row 3 + row 6 gone, pause removed); Kirby wide (C) and Hannah wide (E/F) pulled down + zoomed so lips sit at y750 (YuNet-tracked, all speakers normalised to y750, head steady across same-camera jump cuts); slow push-ins on Kirby's reaction; Thor letterbox band (ET's own cutaway, README 4B, arm push-in) over "His biceps have biceps" and the SAME overlay over "His arms the size of all of our bodies"; captions house glow stack just under the lips (y1015, y1480 under the band); zoom-blur punches + SFX on every graphic (swish, whoosh in/out, deep impact on the Thor entrances, CTA cue); two SUBSCRIBE pills (15.3 s, 21.2 s); no music; GMA banner faded out under Mackie.
NOT as he described: (1) Thor overlay is ET's 1080p cutaway, not a fresh 4K arms clip (YouTube BLOCKED; he said reuse "the overlay which is already here"). (2) No fresh-eyes subagent round (budget): self-check on a 20-frame sheet + lips measured on stills. (3) Mackie rows are 720p GMA, zoom 1.1-1.3 so soft; Mackie drifts so lips range y690-860. (4) EAR CHECKS: row 2 after his cut (E/F joint inside "real life": captions LIKE LITERALLY / RIPPLING only); row 9 reads "coconut oil, by the way, not baby oil" in the final-mix ASR, captioned as said. (5) No AE grade/Topaz/head-lock engine (code build like Kai's).
Rebuild: `fe/build.py` (docstring); tables = `fe/cut.py` (cut), RUNS (framing), `fe/mkcaps.py` (captions). Video ~9 min CPU, audio 5 s. Mux: `ffmpeg -i fe/out/video.mp4 -i fe/out/mix.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s24le`. Place: `premiere/fe_place.py <master>` (one lock window, one-shot).

## ▶ STATUS: resume here (20 Dec ~00:35 PKT) RAW CUT PLACED AND VERIFIED, reported to the hub, waiting for Affan's creative direction
**Sequence "Doomsday Cast Can't Handle THOR - raw cut"** in ABW12 (own bin of the same name, clone of Sequence 02, 1080x1920 60 fps), **51.817 s** (3109 f), V1/A1 16 clips (10 rows, some split at camera cuts for framing), 15 markers. UNSAVED, no export.
His active sequence ("Cruise Gets Another Safety Guy - raw cut", which Damon's build left active) and playhead restored, ticks identical (`premiere/run_window.log`). `analysis/verify.py`: MISMATCHES none (`premiere/READBACK.md`). Do NOT re-run `run_window.py --run` (use `--replace` before hand-off only).
Source shares (`source_share.py`, A1 seconds): **ET 23.00 s 44.4 %, GMA 16.73 s 32.3 %, MTV 12.08 s 23.3 %.** Speakers on camera/voice: Kirby, Hannah John-Kamen, Pugh, Mackie, Hemsworth (5).
Placed audio: per-source static gain into the −1.8 dBFS limiter (`proof/LOUDNESS.md`): ET +2.2, GMA +2.1, MTV +6.4 dB; row trims in the clip Level. Row 1 (Kirby) is quiet even so: −27 LUFS after the bake, trim capped at +3.8 dB by its peak (still ~6 dB under the other rows): level it in the full edit.

| Row | Source as laid (player time) | Words as laid |
|---|---|---|
| 1 (1a,1b,1c) | MTV UK `zRXe-QoLPbA` 3:20.73-3:27.45 | Kirby: "Thor in his outfit with the cloak and the hammer, it's like just quite... [1.2 s pause kept] the visual. It's a lot," |
| 2 (2a,2b) | MTV 3:31.53-3:36.90 | Hannah John-Kamen: "His biceps have biceps. Like, literally, in real life, it's rippling." |
| 3 | ET `yn2Paoswr9Q` 2:28.90-2:29.57 | Pugh: "Chris Hemsworth." (voice over ET's own Thor film cutaway) |
| 4 (4a,4b) | ET 2:34.67-2:41.60 | Pugh: "I was just imagining him in his suit then, and his arms. His arms the size of all of our bodies collected." (4b = ET Thor cutaway) |
| 5 (5a,5b) | ET 2:56.30-3:07.13 | Pugh: "And he would just stand, he would stand next to you, and his, I couldn't, I couldn't comprehend, I can't even speak. [0.65 s pause kept] The size of, like, it was, I was just like, that is a god." |
| 6 (6a,6b) | ET 3:23.62-3:28.18 | Pugh: "It doesn't make sense. It shouldn't work. It does." |
| 7 | GMA `8qyvPfgYeR8` 2:52.90-3:01.63 | MACKIE: "I feel like when Hemsworth comes in the room, everybody goes, 'Oh, we're here,' because he has the baby oil and they have all this stuff." |
| 8 | GMA 3:05.55-3:07.43 | MACKIE: "And he comes in and he goes, 'Hello.'" |
| 9 | GMA 3:15.85-3:17.78 | HEMSWORTH (live, answering MACKIE): "It's coconut oil, by the way, not baby oil." |
| 10 | GMA 3:22.78-3:26.97 | HEMSWORTH (answering MACKIE): "I sort of thought that was a compliment and then it turned into a terrible impression of me." END |

Sources: all pulled with `pace.sh youtube` (no bot page): ET section 2:10-3:40 (1920x1080 h264, file t = player − 130), MTV section 3:00-3:50 (1920x1080 h264 **25 fps**, file t = player − 180), GMA on disk `research/aw-doom-chrises-2026-12-10/src/8qyvPfgYeR8_gma-0200.mkv` (**1280x720**, file t = player − 120). Mezzanines 60 fps CFR; `src/<K>_v1.mov` = levelled bake that Premiere uses.
Rebuild chain: `analysis/make_mezz.sh E M G` -> `analysis/pieces.py` (THE edge table) -> `gen_cut.py` -> `level.py` (UV_CACHE_DIR=C:/Users/affan/.cache/uv-doomsday: the default uv cache is broken) -> `plan_cut.py` -> `premiere/build_place.py` -> `premiere/run_window.py`.

### Differences from the BRIEF (all in the report)
1. **Row 2 last words:** BRIEF "...in real life, rippling." Heard (fw large-v3 beam 5, narrow window, p 0.87): "...in real life, it's rippling." WhisperX alone read "it's like, jeez"; forced alignment of both texts and YouTube's own transcript favour "rippling". Soft end: EAR CHECK marker at 11.75 s.
2. **Row 3 is only 0.67 s** (BRIEF ~1.5 s) and Pugh's face does NOT hold: ET cuts to its Thor film cutaway at the first frame of "Chris" (file 18.883), so the line plays over the film. EW print confirms Pugh says it. Cutaway over speech is allowed (SOP 3); Pugh is on camera in rows 4-6.
3. **Row 4** words heard: "I was just imagining him in his suit then" (BRIEF "Just imagine him in his suit then"), "bodies collected" (EW print "collectively"). From "His arms the size of..." the picture is ET's Thor film cutaway (small AVENGERS logo top left).
4. **Row 1:** "Thor in his outfit ... quite" then a 1.2 s pause then "the visual" (the BRIEF text runs them together); pause kept whole. Out is on "It's a lot," before "you know what I mean?" (same breath; BRIEF asked for the same cut).
5. **Row 5:** Kirby's "I know / stop it" ends ~45.5; Pugh starts ~46.3; one piece through the natural 0.65 s pause (ET's picture cuts wide -> close two-shot inside it).
6. **Row 6:** Pugh's voice starts 0.52 s before ET's picture shows her (host laughing on screen): ET's own J-cut, kept. EW print: Pugh herself says "let's go to battle with a hammer in his hand", so "It" = Hemsworth.
7. **Rows 7-10 edges:** row 7/10 starts are ~0.1 s earlier than the BRIEF (acoustic onsets); row 9 ends at "oil." (GMA 3:17.78), not ~3:20.5 (the rest is laughter); row 10 ends 3:26.97.
8. **Row 9 words are the weak spot:** passes disagree on the last words ("baby oil" x3 incl. beam 5 p 0.99, "coconut oil" x1, "black oil" x1 on the 10 Dec file). Kept "not baby oil" (Mackie's line and 4 Shorts titles). EAR CHECK marker at 45.7 s.
9. Length 51.82 s (BRIEF ~53.8). Shares ET 44.4 / GMA 32.3 / MTV 23.3 % (BRIEF 42/35/23).

### Picture notes (raw cut leaves them)
- MTV burned subtitle "MTV Producer: On top, on top" over row 2b (~34.0-35.5 in the file), partly inside the 9:16 window (marker at 9.4 s).
- GMA rows 7-8: 720p source (soft at 9:16) and the lower-third banner "ANTHONY MACKIE / AVENGERS: DOOMSDAY" in the picture; Mackie drifts 400-700 px across the clip so a static window clips an ear at the extremes (no tracking in a raw cut).
- ET cutaways (rows 3, 4b) carry a small AVENGERS logo top left; MTV is 25 fps (frames repeat on the 60 fps timeline).
- Rows 1-2 (MTV) and ET: no promo frames seen at the row edges (flash check: every in/out sits after a picture cut, none before).
- Hemsworth is also on GMA with Evans beside him; the window is on Hemsworth only.
