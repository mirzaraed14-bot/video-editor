# RUN: kai-confused-avengers (AW Short, "Kai Cenat Confused The Avengers")

Brief: `research/aw-ten-2026-12-19/aw-doom-more19/BRIEF.md` (version A, 9 rows, ~49 s; rows are the lane's final). Build rules:
`research/aw-ten-2026-12-19/BUILD-GO.md` + `research/aw-mj-2026-12-14/BUILD-COMMON.md`. Hub: `local_3ae3a4cf-7107-4cdf-a50e-e1b313072860`.
Kit forked from `projects/hp-literally-the-trio` (`analysis/fork_kit.py`). Raw cut only: framing, no tracking, no zoom, no graphics.

## ▶ STATUS: resume here (21 Dec) REVISION v_next in `build_v2/` (v1 rejected by Affan: "not my style", not even the base style)
Hub message 21 Dec: read `../../research/aw-ten-2026-12-19/REVISION-BRIEF.md` (ALL, incl. "What the first three taught"). Code only (no Premiere/AE). Fork the house engine
`projects/hp-literally-the-trio/{build,captions}` into `build_v2/` like `projects/doomsday-cast-thor/build_v2/` (read its RUN.md Gotchas), `damon-cruise-safety-guy/build_v2`,
`mj-kids-stayed-humble/build_v2`. His Tella notes `DIRECTION-TELLA-1220.md` win over the kit. Send hub the creative list (>= 3 catalog FX moves NOT in CREATIVE-LEDGER.md:
taken = FX-43/47/48/23/70/13/80 (Thor), 29/55/15/14/71 (Damon), 22/49/41/37/27 (Humble)) BEFORE rendering the creative layer. No FX-15.
GPU via `lanes/chat-only/gpuq.sh <label> ...` only, one heavy step at a time; Humble v3, Thor v3, Damon v3 first in the queue. YouTube blocked: keep the stand-in slot
marked (Pop Base Short burned captions = the source for now; hub swaps the long-form later). Deliver `<name> v2` (next free) to `X:\Claude Projects\Exports\` + review copy < 30 MiB,
nothing to Final Renders; one report to hub (paths, gates, full-size side-by-sides vs Hermione Final YT, creative list, usage). Usage at start of revision: 1 % (week reset); stop cleanly at 97 %.
Hub = SendMessage to local_3ae3a4cf-7107-4cdf-a50e-e1b313072860. Base cut = his trimmed raw-cut readback (`premiere/readback.tsv`, spans = in + (end-start)); v1 segment table in `fe/build.py` SEGS.

## ▶ STATUS (20 Dec 08:07): full edit v2 = hub's 2 defect fixes done, master overwritten, Premiere clip relinked
v2 changes: (1) zooms: 6 transition punches only at real camera/source changes (B, F1, G, H, J1, K1), now outgoing push-in speeding into the cut + incoming shot starts at 1.00 and pushes IN (no pull-out); I1+I2 = one camera -> one slow push-in over both, no punch; Kai portrait overlay = 6-frame dissolve in/out (same camera as Pop's shot), no punch. (2) deburn rewritten: banner = fixed rect, caption boxes = detected rect, filled by Coons-patch interpolation from the surrounding rows/columns + grain + feathered edge (was a padded rect + heavy blur); logo = Telea. Faint softness still possible under the banner (first ~8 s) on the shirt print. Master now 115 MB (grain). Relink: `premiere/fe_relink.py` (temp copy -> changeMediaPath -> swap -> `fe_relink2.py`), Premiere holds the master locked, so never overwrite it directly. Old build kept as `fe/build_v1.py`.

(v1 notes below)
## ▶ STATUS: FULL EDIT DONE and placed (20 Dec ~07:40 machine time), waiting for his review
**Delivered:** master `X:\Claude Projects\Exports\Kai Cenat Confused The Avengers.mov` (H.264 crf12 + PCM 24-bit 48k, 1080x1920 60 fps, 38.93 s, -14.0 LUFS, TP -1.6 dBTP) + review copy `...\Kai Cenat Confused The Avengers - review.mp4` (H.264/AAC, 19.8 MB). New sequence **"Kai Cenat Confused The Avengers - full edit"** in ABW12 (1 clip V1 = the master; his playhead and active sequence "Tucker Internet Dog Gone - raw cut" verified unchanged; the raw-cut sequence was not touched; nothing saved or exported). Not in Final Renders (needs his OK). Title/tags: `TITLE-AND-TAGS.md`.
**Rebuild:** `fe/build.py` (docstring has the commands; `UV_CACHE_DIR=<job>/.uvcache`; video render ~16 min CPU, audio 4 s). Master mux: `ffmpeg -i fe/out/video.mp4 -i fe/out/mix.wav -map 0:v -map 1:a -c:v copy -c:a pcm_s24le`.
**Built on his notes:** letterbox at the open + at "What up with this whole setup"; Pop's burned captions/banner/logo blurred (clean long-form NOT used: YouTube was blocked by the 429 flag, pace.sh refused the single try); Kai 4K portrait cut-away over "Kai. But my nephew was like" (chat blurred); saturation fade on Pop's split screen at "dude, you're on Kai's stream"; Mackie spotlight overlay (ring + "ANTHONY MACKIE") over "because I didn't know what the hell was going on"; zoom punches at 7 speaker changes; captions at y1015 (y1235 during the Mackie overlay); 2 SUBSCRIBE pills (17.97 s, 33.27 s), no end screen; SFX per punch/overlay/pill; no music; Kai's swear still beeped (1 kHz at 0.9-1.1 s verified).
**NOT done as he described (reason):** (1) "keep the camera on the speaker and fade the saturation (nephew)" needs the clean long-form; fade is on Pop's own split screen instead. (2) No clean 4K Kai picture over "I didn't know Kai" as a still: it is a moving clip. (3) Pop's own watermark-free banner area is inpainted, so faint soft patches show under the captions on face shots (cost of the blur route).
**Decisions:** row 3 wording "THE MOST UNIQUE STOP OF MY LIFE"; row 1 ends 11.667 (before the 2nd "Shut"); stray "And I"/"And"/"Yeah," trimmed; Pop cherry logo blurred too.
**Usage:** 83 % at start, 84 % at the end (get_usage 07:2x; re-checked at wrap-up).
**If he reviews:** his notes -> LESSONS (channel preset) -> change `fe/build.py` (SEGS/CAPS/overlay times are tables), re-render only the changed frame range (`video a:b` -> video_part.mp4).

(older status below)

## ▶ STATUS: resume here (20 Dec ~00:00 PKT) RAW CUT PLACED AND VERIFIED; reported to the hub; waiting for Affan's creative direction
**Sequence "Kai Cenat Confused The Avengers - raw cut"** (ABW12, bin of the same name, 46.783 s = 2807 f, V1/A1 12 clips, 19 markers), UNSAVED, no export.
His active sequence ("Sequence 05") and playhead restored, ticks identical. `analysis/verify.py`: 0 mismatches (`premiere/READBACK.md`). Do not re-run `run_window.py --run`.
Hub go (20 Dec): build A with the REAL words; nephew line whole through "I never even heard of him"; Mackie END as spoken (stutter kept); row 7 speakers by the frames; Pop's picture as published (splits in).
Share (A1 seconds): POP 36.567 s 78.2 %, KAI 10.216 s 21.8 % (kai2 7.233 + kai1 2.983). Voices: Kai, host Dani Apples, Wyatt Russell, Letitia Wright, Anthony Mackie, RDJ, Sebastian Stan.
Placed audio re-transcribed (`asr/readback.txt`), whole timeline -20.3 LUFS integrated, peak -1.84 dBFS (per-row table `proof/LOUDNESS.md`).

| Row | Source as laid (SOURCE clock) | Words as laid |
|---|---|---|
| 1 | KAI 2:38:08.22-2:38:11.20 | Kai: "Everybody shut the [BEEP] up!" + cast screaming (beep = 1 kHz tone over file 9.13-9.36, checked at 1000 Hz) |
| 2 | POP 0:00.00-0:02.78 + 0:04.50-0:07.80 | host: "I saw you all on Kai Cenat's stream." / "Was that the most unique stop on your press tour so far?" |
| 3 | POP 0:07.80-0:09.58 (same take as 2b) | Wyatt: "That was the most unique stop of my life." |
| 4 | POP 1:29.31-1:39.27 | Wyatt: "My nephew texted me afterwards, 'cause I didn't know Kai. But my nephew was like, dude, you were on Kai's stream? And I was like, yeah, but I guess it's weird. I never even heard of him." |
| 5 | POP 1:43.80-1:46.88 + 1:54.93-1:57.40 | Letitia: "My little brothers and sisters grew up on him" / "And he got my number after, and we chopped it up." |
| 6 | POP 0:50.45-0:56.55 | Mackie: "(Yeah,) I didn't understand it. So when I don't understand something, I try to get out the way and observe, 'cause I didn't know what the hell was going on." |
| 7 | KAI 2:43:36.42-2:43:38.50 + 2:43:47.77-2:43:52.92 | 7a RDJ (seated left of Kai, red glasses): "What up with this whole setup? How does this work?" / 7b KAI (frames: Kai shouting, mouth wide open; RDJ reaching toward the desk): "Wait, why did you, why did you just click? Why? No, no, stop." |
| 8 | POP 1:15.44-1:18.52 | Stan: "It was like being at a party or a funeral." |
| 9 | POP 1:07.44-1:11.45 | Mackie: "This is how you know, like, your, your, your future is behind you." |

### Differences from the BRIEF (all logged to the hub)
1. Row 3 words: "That was the most unique stop of my life" (BRIEF "It was the biggest stop of my life"). 2 ASR passes + Pop's burned caption.
2. Row 4: ends "...it's weird. I never even heard of him." (BRIEF "...it's huge."), kept whole (hub). Length 9.95 s (BRIEF ~6.5). From "you were on Kai's stream" (~93.3) Pop's own split screen: small group shot top, stream B-roll bottom, so no full-frame Wyatt there.
3. Row 5 second line is the same split screen (B-roll below, no full-frame Letitia). First line ends on "him" (cut before a 1.5 s pause + "watching his stuff"); the BRIEF's ellipsis fits that.
4. Row 9: no leading "Like,"; the repeat "like, your your your" is Mackie's, kept whole.
5. Row 2: host on camera only from "unique stop"; the first half plays over Wyatt laughing; "yesterday. That was fun." removed.
6. Row 7: the "click" line is Kai (frames), not RDJ; BRIEF left it open. RDJ's first part is the question.
7. Length 46.78 s (BRIEF ~49): rows 5/6/9 are shorter than the BRIEF's estimates, row 4 longer.
8. Shares POP 78.2 % / KAI 21.8 % (BRIEF 76/24). Under 80 %, but close: do not shorten the Kai rows in the full edit.
9. `end.webm` of the 13 Dec job is unusable (audio ends at 43.7 s of 122.98 s); Kai rows 1 and 7 were pulled fresh at 2160p60.

### Notes for the full edit / EAR CHECKS (markers on the timeline)
- flash_check flags 2: row 4 opens with 5 frames and row 5a with 8 frames of the PREVIOUS speaker's picture because Pop's picture cut lags its audio by about 3 frames (4a: cut 89.400, "My" at 89.35; 5a: cut 103.933, "My" at ~103.88). Cutting on the picture would clip the first sound of "My". Left as measured; cover or offset in the full edit.
- Pop's burned word captions (purple box, mid frame) and banner ("The cast of AVENGERS: DOOMSDAY reacts...", first ~5 s) plus a cherry logo top right are in the picture; Kai's chat overlay and viewer counter are partly in frame (top right of rows 1 and 7).
- Row 7 picture: RDJ and Kai are 1950 px apart in the 4K frame and a 9:16 window is 1215 px: 7a is centred on RDJ (Kai's face partly out), 7b on Kai (RDJ's face partly cut, his reaching arm in).
- Ear checks: row 2b "Was" starts 20-30 ms after the cut; row 4 end ("him" then the host's "You guys..." within 10-30 ms); row 5b "chopped" (ASR heard "chucked"; Pop's caption says "AND WE CHOPPED IT UP"); row 6 first words (Pop caption "I DON'T UNDERSTAND IT"; BRIEF "Yeah, I didn't"; placed-audio ASR "I understand it"); row 8 start after Stan's false start "It would have been"; row 9 stutter; row 1 ends inside the scream.
- Mackie "hell" (row 6) left in. No drug words. No minors seen. HD: Pop 1080p (vertical), Kai 2160p; Pop is 30 fps duplicated to 60.
