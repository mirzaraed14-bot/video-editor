# Chat-only lane: lab notes

- **2026-10-06: yt-dlp section downloads start the audio after the video (0.05–4.9 s).** The rough-cut tools read audio from
  time 0 of the stream while `splice.sh` trims on container time, so every cut landed early by the offset. Workaround (and
  rule): normalise at intake with `aresample=async=1:first_pts=0` (details: `.claude/skills/rough-cut/SKILL.md` § Gotchas).
  Found on batch 1 of the Onyx samples (`projects/mindsetmentor-23k-call`, 52 ms; `pomp-blockfi-ftx`, 4.86 s).

## 2026-10-06 — finalize.sh promotes a `--preview` render
`./finalize.sh <job>` picks the NEWEST render in `outputs/`, and the Onyx kits (`ig_build.py`/`yt_build.py --preview`) write the 720p
`*.preview.mp4` a moment after the full file, so the dry run said `PROMOTE <job>.sample-ig.v6.preview.mp4 -> <job>.final.mp4` and would have
DELETED the full-quality v6. Workaround until fixed: promote by hand (`cp outputs/<job>.sample-ig.vN.mp4 outputs/<job>.final.mp4`, then the
Downloads copy) and skip `--apply`. Fix to make: exclude `*.preview.mp4` from the promote candidates.

## 2026-10-06 — on Windows, Python's `/tmp` is NOT Git Bash's `/tmp`
A native-Windows Python resolves `/tmp/video-editor/<job>/cuts.json` against the CURRENT DRIVE (`X:\tmp\...`), while `splice.sh`
(Git Bash) reads `C:\Users\<you>\AppData\Local\Temp\video-editor\...`. A re-cut written from Python silently left splice
replaying the stale EDL. Workaround: write the EDL from bash, or resolve the path with `cygpath -w /tmp/video-editor/<job>` first.
(A stray `X:\tmp\video-editor\rationalmale-hacked\cuts.json` from this mistake is safe to delete.)

## 2026-10-28 · YT Shorts kit: head tracking lags a fast head at jump cuts (CA-009 Short)
- **Symptom:** `head_track` (track_eye, sigma 12, linear edge blend) left the eyes 100-140 px off at three in-shot joints of a
  fast-moving speaker (short takes, a hand gesture). An offline replay at sigma 3 still gave 132 px.
- **Workaround:** `head_track: false` (the chained eye lock) plus the new opt-in spec key `head_chain_n: 2` (default 4) in
  kit/yt_picture.py `eye_track`.
- **Gate:** step the eye midpoint across each in-A joint on the delivered frames. Script:
  `projects/iphone-duo-clip-angle/clips/reupload-wont-go-viral/work/head_snap_gate.py`.

## 2026-11-06 · YT Shorts kit, Afterhours mic (`projects/gta6-head-start`)
- **WhisperX collapses restarts on this mic, and an RMS read does not show them.** The first sequencing said "one clean pass"; four lines had
  restarts and the lengths were 3 s out. Workaround: per-burst faster-whisper (`work/cut/bursts.json`), force-aligned burst by burst
  (`work/cut/align_bursts.py`), `FW_DEVICE=cpu` while the GPU lock is held. Rule: no takes or lengths quoted before the burst pass.
- **A doubled word in a verbatim read can be a Whisper window seam.** "obviously obviously" read once on a re-read of the slice, both passes;
  "don't - don't" appeared only with the filler prompt. Test: a stumble counts only if it reads the same with and without that prompt.
- **`workflows/grade-picture.py` only knows whole shots.** A SPLIT is graded whole, so its drawn bottom panel shifts (channel pink 235,39,152 ->
  253,58,185) while every other card is excluded, and every non-A shot gets the DOC look, so a split's face does too. Workaround: set
  `grade_look` for DOC as well as A; `work/hook_panel.py` puts the panel back from `picture.whip.ungraded.mp4` after sharpen and keeps sharpen's
  fingerprint. Fix to make: a per-region exclusion in the grade.
- **POP defaults crush a low-key room** (mic and shirt to black, face dark orange). Set `grade_look` per job and test on stills before a full
  render; the approved numbers are in the channel's `LESSONS.md` 2026-11-06.
- **In a worktree session the Write/Edit hook blocked the main checkout even after a folder grant.** Writing from the shell needs his OK, and
  the OK covers only the paths he named.
- **ffmpeg range-converts every pixel of a rawvideo pipe when only the OUTPUT is tagged (2026-11-09, C1454 speck clean).** `-f rawvideo -pix_fmt yuv420p -i -` with `-colorspace bt709 -color_range tv` on the output shifted every pixel ~3.3 levels, so a "lossless" qp 0 file was not the source. Put the same `-color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709` BEFORE `-i -` too; then the frames outside a patch are bit-identical (`projects/stop-remaking-viral-shorts/work/speck/verify.py`).
- **YT kit captions: never override the "main" voice in `captions.palette` (2026-11-09, AffanWiz Short 4).** A palette entry for "main" turns it into a solid-colour voice, so every caption came out the theme colour. For a theme colour, add ONE new voice (e.g. "green") for the emphasis chunks and leave "main" as the kit's white.
- **A "freeze-frame" beat on his own face = the kit's `fx: freeze` on the A shot, never a B card of a cropped still (2026-11-09).** A card cut against the live face is a same-camera jump (or a whip between same-camera shots) and skips the A grade; the kit freeze holds its own rendered frame, and the dated look goes in `overlay_extra`.
- **PIL card loops: draw on `cache.copy()`, never on a cached base image (2026-11-09).** Drawing onto the cached frame accumulated every earlier frame's sprites (a doubled check mark, trails).
- **Dandruff/speck removal: check the FINISHED Short at full size for MORE than one fleck (2026-11-09).** A second, 4x fainter particle (top-hat ~25-40 vs 100-140) never passed the raw detector and only showed after the 2x face upscale + Topaz + sharpen. An output-level fleck detector does not work (hair highlights at the hair top flag); prove it at the source (bit-exact outside the patch, top-hat at the tracked point) and by eye on the final.
- **A failed `yt_picture` step leaves the PREVIOUS picture in place, and grade, sharpen and the composite then ship the old frames (2026-11-09, AffanWiz Short 4 v6).** The 4K-base picture ran out of commit memory (other sessions' jobs + Premiere/AE/PS/AME held ~120 of 127 GB). `grade-picture.py` re-graded its kept `*.ungraded.*` copy of the OLD render, and the composite "succeeded" with the old cards. Gate the chain:
  1. after a picture build, require `step failed` absent from the log;
  2. require `picture.whip.*.ungraded.*` to be newer than the build start;
  3. only then grade, sharpen and composite.
  On a box near its commit limit, wait for free commit memory or use `--no-hq`; never let it grade blind.
  - **`--no-hq` softens the face shots.** When only CARDS changed, keep the Topaz faces instead:
    - render the picture `--no-hq`;
    - splice it per shot: A frames from the earlier HQ `picture.whip.ungraded.*`, B frames from the new render (`projects/stop-remaking-viral-shorts/work/splice_hq.py`). whip-slide builds every transition frame from ONE shot (shift + mirrored edge + smear), so the splice is exact.
    - Prove it first: per shot, the mean |dY| between the two sources. Untouched B shots read ~0.00, and A shots a steady ~2.7, which is sharpness only.
    - Copy the HQ `*.ungraded.*` away BEFORE grading, because the next grade overwrites it.
  - **A grade that dies mid-run (ArrayMemoryError) is safe to retry.** It leaves `picture.whip.mp4` ungraded and untouched, and refreshes the `*.ungraded.*` backup from it. Retry until its `*.graded.json` fingerprint is newer than the try.
- **AW code-build kit, `build/topaz_v2.py` (2026-11-09, Bieber):** `--redo --only S` silently rewrote every UNtargeted segment as a Topaz-less passthrough. The keep condition ignored `--only` when `--redo` was set. Fixed in `projects/bieber-walked-off-stage/build/` and `projects/mj-showed-his-mother/build/`; `projects/mj-son-step-outside/build/topaz_v2.py` still has the old line. Workaround if you meet it: hash `renders/topaz/*.mov` before any rerun and diff after.

- 2026-11-08 · `.claude/skills/rough-cut/scripts/transcribe.sh` only picks up .mov/.mp4/.mkv/.m4v in `raw/`; an audio-only `.m4a` is ignored ("No clips found"). Workaround: save audio-only pulls as `.mp4` (AAC in MP4). Seen re-transcribing two Scott episodes from the feed HLS (`research/viral2/retx.sh`).

- **2026-11-14 · Scott `pbd-urine-prank` build (a remote 2020 phone call, gated audio):**
  - **WhisperX runs ~0.15 s LATE on this gated source** (median faster-whisper minus WhisperX = -0.15 s in every row of the cut, -0.55 s on the first word after a 0.6 s digital silence). Caption clock = the verbatim faster-whisper PLAIN pass on the spliced cut (edit time) for every word the two agree on (difflib), WhisperX's text; then the RMS onset snap. Script: that job's `work/cut/retime.py`. Two PHANTOM words (the clipped front of a word before an in-point, a word that ends inside the next piece's first 30 ms) are dropped there.
  - **`PIL.ImageFont.font_variant()` RESETS a variable font's axes**: a Montserrat-VF `set_variation_by_axes([800])` font passed through `font_variant(size=...)` renders THIN (the default instance). Build the supersampled font again with the weight, never `font_variant` (job's `cards.py` `mont()` keeps `_wg`).
  - **Git Bash's `/tmp` is C:'s %TEMP% and cannot be remapped with TMP/TEMP**: `transcribe.sh` / `splice.sh` / `polish-boundaries.py` write their scratch to `/tmp/video-editor/<job>/`. To keep every intermediate on X: make that folder a directory junction to a folder in the job BEFORE the first run (`mklink /J C:\Users\<u>\AppData\Local\Temp\video-editor\<job> X:\...\<job>\work\tmp\scratch`; PowerShell, move any file already there).
  - **`npx hyperframes remove-background` loses a clear glass tube** (a urine sample tube came back as a floating cap and a smear of liquid): a photo of a transparent object goes in as a ROUNDED CARD (FX-33's own artifact is a rounded photo card), never a cut-out.
  - **YuNet misses ~30 % of the frames of a huge phone-selfie face** (a head ~540 px of a 1080 px frame, cut at the top): `head_track` interpolates between the detections (Gaussian +-3 sigma), fine; the face scan is `--step 1`.
  - **Wikimedia Commons DNS does not resolve on this machine (`curl: (6)`), but `en.wikipedia.org/w/api.php` returns `prop=imageinfo&iiprop=url|size|extmetadata` (license, author) for any `File:` title and `upload.wikimedia.org` serves the files (use a width from the thumbnail list: 1280 / 1920 / 3840).**

- **2026-11-14 · Scott `pbd-urine-prank` 60 fps final (Chronos + native cards):**
  - **`topaz-iris.py` writes its per-take intermediates to `%TEMP%` (C:, `tvai-*`, ~1 GB for a 41 s Short, deleted when the run ends).** Python's `tempfile` honours `TMP` / `TEMP`: start it as `TMP=<X: folder> TEMP=<X: folder> bash lock.sh gpu python workflows/topaz-iris.py ...` and nothing lands on C: (verified: the `tvai-*` folder appears under that folder).
  - **"Chronos failed on this take -> redone WITHOUT frame interpolation" can be TRANSIENT** (GPU contention with another session): the same take (a 138-frame card) failed twice alone and passed on the third try, a face take passed on the first. Cut the failed takes out of the c3 picture (ffmpeg `select between(n,a,b)`, ProRes), redo each alone through the lock, and put them back with an intra-only copy-concat (`-f concat` with inpoint / outpoint on frame boundaries, `-c copy`): the unchanged frames stay bit-identical.
  - **A card render that dies on a MemoryError leaves a TRUNCATED mp4 that looks fine**: check every clip's `nb_read_frames` against `dur x fps` before `mg60.py` (it dies with "card ran out" otherwise, or worse, holds the last frame).
  - **A call-window job needs no grade / sharpen pass at 60 fps** (they are baked inside the window at 30 fps by the job's picture engine): the Chronos input is the 30 fps picture itself.

- **2026-11-17 · AffanWiz Short 5 `ai-tools-rant` build (a `clips/` job on a joined 2-telling take):**
  - **Job-local scripts copied from a top-level job (`cardkit.py`, `cue_check.py`, `reading_gate.py`) compute `REPO = JOB/../..`, which is wrong for `projects/<parent>/clips/<name>`.** Walk up until a `presets/` folder exists (done in this job's copies). The kit's own scripts are fine (they resolve from their own location).
  - **`voice-gain.py` (called by `splice.sh`) needs the raw file inside `<job>/raw/` even when `cuts.json` names an absolute clip path.** For a clips job whose raw lives in the parent: `os.link(parent_raw, job_raw)` (a hardlink on the same drive; `cmd mklink /H` silently did nothing from Git Bash).
  - **WhisperX word starts ran 90-150 ms LATE on this take** (and one first-telling "weeks" ended 0.2 s after the real silence, so `export-transcript.py` leaked it into the next segment). Fix: read the real onsets off the 5 ms energy (`work/cut/bursts.py`), pin the EDL edges there (`no_refine`), and re-time the segment-first words (and that "weeks") in `transcript/words.json` (keep `words.whisperx.json`), then re-run `export-transcript.py`.
  - **A pause closed on his FACE is a visible jump even with `head_lock`:** a 0.56 s breath closed at 0.88 s of the hook stepped the background ~40 px (frame pair 52/53, `bg_strips.py` readings under 0.5 response are not trustworthy there). The hook's breath is now kept (one span). Check every face joint with a frame pair, not only the strip numbers.
  - **No SVG renderer on this machine (no cairosvg):** `yt/svgraster.py` flattens the path Beziers and fills them with PIL (4x supersample, XOR per subpath); fine for flat brand marks (Claude spark, Premiere Pr).
  - **Red test through the real overlay path:** build the job's overlay HTML (`yt_captions.py` + `yt_overlay.py`), copy `yt/hf-overlay/` per candidate, inject the POP-graded real frame as `#root`'s CSS background, then `npx hyperframes@0.8.16 snapshot . --at <t> --no-end --describe false`. `work/red-test/make_test.py`.
  - **Memory:** other sessions held the box near its commit limit (0.4-5 GB free): numpy needs `OPENBLAS_NUM_THREADS=1`, large-v3 on CPU died with `mkl_malloc` twice, `uv`/spawn failed with `EUNKNOWN`. `work/mem.py <GB>` waits for commit headroom; `work/finish.sh` wraps every heavy step in wait + retry gated on its own output.

- **2026-11-17 · AffanWiz Short 6 `research-agent` build (same take as Short 5):**
  - **WhisperX was 0.14-0.25 s late on single words ("the" 240.86 vs real 240.61), and "so a normal" has no energy valley.** Edges come from `work/cut/runs.py` (voiced runs at -38 dB, 5 ms) + `prof.py` (10 ms dB profile); the line-3 "so" was taken out on the 262.88 dip and the verbatim faster-whisper pass on the cut heard "a normal person" (no "so"). Delete a dropped word from YOUR copy of words.json, otherwise export-transcript keeps a 10 ms sliver of it in the captions.
  - **An end-edge 0.015 s later (332.175 vs 332.16) tripped audio-qa AMBIENCE HOLE at the next joint (-9 dB)**; the earlier edge passed. Re-splice cost 3 min under memory pressure.
  - **A flipped SPLIT (`"flip": true`, B-roll above, speaker below) needs `split.bob_amp: 0` and a panel card of exactly 1080 x (seam+4); the speaker half is NOT head-tracked** (`track=False`): `fy_out` 0.42 / `z0` 1.15 puts the face at y ~1200-1620 under a 0.9 s hook slide-out only if the split starts ~0.5 s after the hold ends. Add SPLIT ranges to `reading_gate.py` (it only looked at kind A).
  - **PIL `ImageDraw.Draw(im, "RGBA")` on an RGBA frame with alpha 0 still leaves the RGB behind once the frame is written as RGB** (a faded gold line stayed visible): stop drawing at alpha 0.

- **2026-11-24 · Afterhours Short `gta6-jasons-house-5k` (C1504, medium.en: no large-v3 while Premiere is open, hub ruling):**
  - **WhisperX medium.en squeezed a spoken number: "$5,000 in my wallet" got 0.60 s (115.39-115.99) while the envelope has speech to 116.80, and it dropped the take's first "I".** The per-burst faster-whisper pass (`work/cut/bursts.medium-en.json`) had both right (`$5` + `,000` = 115.37-116.21, "wallet" to 116.79). Fix used: that take's words from the per-burst pass in `transcript/words.json`, with the envelope's onset for "I". Check every numeral word's duration against the 10 ms envelope before trusting a WhisperX clock.
  - **The verbatim pass's filler prompt invents restarts:** "I just - I just" on the prompt pass only; the plain pass and the envelope (one 0.32 s blob, a dip, then "just") say one "I". The both-ways rule held.
  - **A kit `FIT(...)` helper with a fixed `src_in=0.0` plus `src_in` in **kw raises "multiple values for keyword"**: put `src_in` in the defaults dict instead (this job's `yt/build_spec.py`).
  - **grade-picture.py and sharpen-picture.py skip a B shot only when its src basename starts with `mg-`:** naming the gameplay source `mg-hope.mkv` keeps a game capture out of the room grade and the sharpen; SPLIT bottoms still need `work/panels.py` (the head-start hook_panel.py for every SPLIT).

- **2026-11-26 · Onyx sample `twohottakes-weird-party` (research stage, Two Hot Takes):**
  - **A CUDA "out of memory" from WhisperX can be HOST commit, not VRAM.** Every ASR try failed (large-v3 fp16, int8_float16 + batch 4, then medium.en on CPU with `mkl_malloc` / "not enough memory" for 2 MB) while the GPU sat at 2.2 of 8 GB. Windows commit was at 1 GB free of 91 GB, eaten by other sessions' ASR jobs run outside `lock.sh gpu` (`chunks/c2|c3/work/row_asr_retry.py` x3, ~7.3 GB each; `research/aw-hp-2026-11-26/asr.py`) plus Premiere 8.3 GB and Photoshop 5.6 GB. Check `(Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory` before blaming the GPU; large-v3 loaded fine at >= 11 GB free (the job's `work/tx_s5_retry.sh` waits for that). A read-only draft is still possible meanwhile: faster-whisper `small.en`, CPU int8, segment times (`work/fw_small.py`), never written to `transcript/`.
  - **large-v3 silently dropped 22 s of clear speech (467-489 s of a 12-min podcast section: the end of a read update).** No warning; the small.en draft and the clip's own Short have the words. Diff the canonical transcript's word gaps (> 5 s inside speech) against the envelope before captioning.
  - **yt-dlp `-f "bv*[vcodec^=avc1][height<=1080]..."` fetches a vertical Short at 480p** (1080x1920 and 720x1280 fail the height test). For Shorts use `height<=1920` (or `[width<=1080]`).
  - **The episode file is the edited program, so "the reaction at that moment" exists only where the edit shows that camera.** Map the live camera per kept span (`select='gt(scene,0.25)'` + one frame per segment) before promising a face: here half the story read was on the wide shot only (faces ~95 px tall).
  - **A WhisperX word END can sit 0.02-0.04 s before the other voice's first word** (two hosts on one mix). Check each edge for a 30 ms window under -40 dB between the kept word and its neighbour; 3 of 32 edges here had none and had to move to the next clean pause.
- **2026-11-26 (twohottakes-weird-party): a yt-dlp `--download-sections` MP4 carries an edit-list PRE-ROLL, and a stream COPY of it shifts the clock.**
  The section file's video starts at a keyframe ~2.2 s before the cut point, hidden by an edit list (ffprobe shows start 0; packets from -2.236 with the D flag).
  `ffmpeg -i section.mp4 -c:v copy ... out.mkv` (with or without `-ss`, with `aresample=async=1:first_pts=0`) KEEPS those 67 frames and moves the audio to
  start at 2.236 s, while a plain audio decode of the result (what WhisperX reads) starts at the first sample. Result: every transcript time was 2.236 s
  EARLY against the picture and the camera map measured on the picture was 2.2 s late. Fix: re-encode the video from the section file (the decoder applies
  the edit list): `ffmpeg -i section.mp4 -map 0:v:0 -map 0:a:0 -c:v libx264 -crf 12 -r 30000/1001 -c:a flac raw.mkv`, then check `ffprobe` start_time
  = 0 for BOTH streams. Gate for any raw made from a section pull: `ffprobe -show_entries stream=start_time` must read 0 / 0.
- **2026-11-26: yt-dlp's n-challenge (deno) fails today ("a.addOnDisposeCallback is not a function"), which hides every DASH format (313/401/248 ...):
  "Requested format is not available".** The HLS (m3u8) formats still download: `-f '625/620/614/270'` (625 = VP9 2160p, video only) with
  `--download-sections` worked (855 MB for 7:20). It has no audio; align it to the raw by PICTURE (64x36 grey-thumbnail MSE over a +-6 s search,
  `projects/twohottakes-weird-party/work/hq_align.py`), pad with `tpad=start=K`, re-stamp `setpts=N/(30000/1001)/TB` (its r_frame_rate reads
  29041/969 but it held frame lock at 8 checkpoints over 7 min), and mux the raw's own audio.
- **2026-12-03: the HLS AUDIO ids carry a language suffix** (`233-6` / `234-6` was the original English on `kTnh0xZ2oUA`; `-0`..`-5` were auto-dubs, and which suffix is the original varies by video). A bare `-f ...+234` matches nothing and yt-dlp silently falls back to VIDEO ONLY (no error). Take the audio id from the video's info.json (the format whose language is the original) before the pull, and check the result has an audio stream (`ffprobe`). Found by the aw-nick-farewell session; the hub OK'd one audio-only paced pull (`-f 234-6`) to get its sound.

## 2026-11-26 · Onyx YT kit: one `select=` over an out-of-order EDL plays the segments in SOURCE order
Building the 4K base pair (`base_hq`) for `projects/crewhasit-chappelle-dubai` with ONE `select='between(t,a,b)+between(t,c,d)+...'`
over all EDL segments emitted the frames in source order, not EDL order. The cut moved one line ("This is the day") earlier, so every
segment after it showed the wrong frames: Gianni's slot showed Bach. The 1080p base looked right, so only a frame compare caught it.
Rule: cut the base PER SEGMENT in EDL order (frame-exact) and concatenate (`work/build_inner.py` there), then compare sampled frames of
the 4K base against the 1080p cut (that job: 69 frames, max diff 2.9). The same trap also hits `yt_build.py --skip picture` reruns.
Two related traps from the same job:
- A yt-dlp section whose audio starts at container 1.9 s can be CORRECTLY placed. Check it by cross-correlation against the full
  episode before applying the 2026-10-06 `first_pts=0` rule, which would have shifted that one by 1.9 s.
- Cards that composite REAL camera frames (`mg-*` from the episode) skip the POP grade + sharpen, because the grade pass excludes
  `mg-*`. Grade their real frames inside the card build, or they read flatter than the face shots around them.

## 2026-12-03 · @affancuts C1530 reel (`projects/_onyx-organic-2026-11/generic-topics-wont-go-viral`)
- **polish-boundaries (POLISH_TAIL_MS=20 POLISH_LEAD_MS=15) moved pinned edges badly on a fast take** (`work/cut/cuts.polished.json` vs
  `cuts.final.json`). Seconds, pin -> polished: an in walked back over a 0.1 s blob that was listed as out (19.03 -> 18.90); an out cut off a
  final /z/ (34.25 -> 34.15); an out dropped the /t/ release before a continuous next piece (38.04 -> 37.96); an out kept a whole breath
  (44.96 -> 45.12); an in clipped the first 40 ms of "And" (49.91 -> 49.95); an in held 70 ms of room tone before a word missing from
  words.json (55.97 -> 55.905); an out cut inside "experiences" at the closure in the word (64.40 -> 63.61); an out followed a 2.2 s merged
  word span into the next sentence (66.875 -> 68.245). Fix used: read each such edge on the 5 ms envelope + > 3 kHz band, set it by hand
  after polish (job `work/cut/make_edl.py` EDGE_START / EDGE_END, `no_refine`), give two continuous takes ONE shared boundary, assert the
  pinned limits on the snapped EDL. Gate: always diff the polished EDL against the pins before splicing.
- **wav2vec2 caption check on a final mix:** digits ("3000") are not in the aligner's vocabulary and a soft "so" lands mid-/s/ (both read
  late), vowel-initial words read 0.11-0.13 s late. Judge those on a spectrogram or an energy onset, and write the measured onsets into the
  check's table; never move a caption to satisfy the aligner.
- **A cover time typed as an offset from a cue can land on a blink.** Look at the cover at full size; if the eyes are shut, tile every frame
  of the allowed window (face crop) and pick by eye.
- **`workflows/graphics-qa.py` refuses the code-built 9:16 lane** (needs hf-graphics + a 16:9 frame): use a job-local layer check
  (`ig/work/check/gfx_qa.py`: schedule vs anchor words, zones, contrast, caption holds).
- **`yt_mix.py` dies with "Delay must be non negative number" on a cue that would start before 0:** give that cue a shorter pre-crest or
  a later crest offset.
- **cv2 is not in the system Python or the whisperx venv:** run picture scripts through `uv run --with opencv-python-headless
  --with numpy --with pillow` (the job's `ig/run.sh`).
- **A graphics gate sampled every 3rd frame, or run only on a 30 fps check, does not cover the 60 fps final.** C1530: two frames that exist only
  at 60 (a card mid-fade, 11-12 px inside the window edge) failed the bounds check at 60 after a clean 30. Scan the graphics layer on EVERY
  base frame at the check stage (draw the layer on black, then confirm the candidates on the full render), and run the final's gate with
  `GFX_STEP=1` (about 17 min for 40 s; run it in the background).
- **The head-steady check by face detector (YuNet box centre) jitters 10-20 px inside a continuous take** (its box changes height by 20-35 px).
  Before calling a joint a jump (or clean), measure the pixels: median forward-backward Lucas-Kanade flow on the upper face, frame to frame
  across the cut and the next frames (C1530 `ig/work/check/headflow.py`).

## 2026-12-04 · From nick-final-day STOP 2 (written by the AW hub from `projects/nickeh30-final-day/HUB-NOTES.md`)
- **Topaz Chronos duplicate-frame repair can RE-TIME picture.** `tvai_fi=model=chr-2:slowmo=1:rdt=0.01` on cams with held frames put some NEW frames 1-2 frames late (lips behind the audio) on 7 Nick clips. A whole-clip A/V check on a few sampled frames caught only 4 of them.
  - Measure per frame with `projects/nickeh30-final-day/v1/build/tzlag.py` (`proof/tz_lag.tsv`).
  - Ship a lagging clip without the repair (`topaz.py` NO_FI); it keeps the source's held frames.
  - Chronos also returned the wrong frame count on 5 other clips.
- **A caption sync table anchored on the aligner cannot see a LATE word.** Both measures looked within 0.12 s of the wav2vec2 start, so two captions passed at 0.2 s and 0.35 s late (a skipped vowel, a drawn-out "And").
  - Use `captions/gap_scan.py`: it flags loud audio with no caption and draws a spectrogram at every caption start for a look.
- **A wide-mask head check flips between the head and the background under a follow crop.** SIFT read -1.5 px and -7.9 px on identical frames.
  - Use a glasses/eyes box with a fixed seed and a template cross-check (`v1/build/headface.py`). A template r under ~0.3 means a real head turn, which reframing cannot fix.
- **A whoosh with a long lead-in lands late if only the lead is capped.** "Whoosh Short" peaks 1.37 s into the file and landed ~0.9 s after its cut. Trim the sample's head so the PEAK sits on the cut.
- **make_plan holds each caption until the next one starts**, so lines linger 2-7 frames past picture cuts. Whether captions end on cuts is Affan's call (asked 4 Dec).
- **The AW grade can paint LIPSTICK (cause: the grade, NOT Topaz).** The hub saw it on v4: Nick's lips came out saturated red with a red outline, and the source lips are natural.
  - All 19 face shots failed against the camera, not only the four the hub saw.
  - The cause was a per-channel PRE sharpen plus the look/LUT saturation.
  - The v5 fix makes the PRE sharpen luma-only. Lip saturation went from 1.18-1.95x to 0.95-1.28x of the camera; redness a* from +26.8 to at most +4.7.
  - Numbers: `projects/nickeh30-final-day/v1/proof/camera_aligned_v5.tsv`.
  - Compare lip and skin hue against the mezz frame on every face shot before delivery (memory feedback-faces-never-flashed-out).
  - Sharpen luma only (never per channel) on any face shot.

## 2026-12-04 · From mj-last-tour STOP 2 (written by the AW hub from the build's report)
- **ffmpeg `alimiter` delays the audio by its lookahead** (191 samples = 4 ms through the two-stage AW limiter). Add `latency=1` on BOTH stages.
  - Fixed in `projects/mj-last-tour/build/mix.py`.
  - The hub checked: `projects/caine-saw-her-on-tv/build/mix.py` and `projects/mj-son-step-outside/build/mix.py` (line 108) still lack it, and so do many older mixes.
  - 4 ms is far below visible lip sync, so nothing shipped is re-rendered; add it when you fork a kit.
- **Chronos blends into a white flash at a piece's END**, leaving one ghost frame on the cut. Hold the last clean frame (`LAST_CLEAN` in `stop2/compose.py`); a one-frame soft-frame scan finds it.
- **24p home movies in a 25 fps container:** Chronos shows the picture 1-2 frames late.
  - Fix it with a whole-frame per-span clock offset (`CLOCK` in `stop2/compose.py`), measured with `build/sync_check.py --win`.
  - Never step backwards inside a shot.
  - Same family as the Nick Chronos re-time (above): measure Chronos per frame.
- **`build/glock.sh` keeps the forked job's owner tag in gpu.lock.** Change it when forking.
- **Wait for memory or the GPU OUTSIDE the lock.** TaskStop can leave child processes behind, so check them and the lock before a re-run.

- **(mj-last-tour, 4 Dec) `build/when_mem.sh` calls `build/memfree.py` by a RELATIVE path.** Run it from the job folder; from anywhere else it loops forever, and TaskStop left its bash child alive. Use an absolute path when forking it.

## 2026-12-04 · @affancuts C1531 reel (`projects/_onyx-organic-2026-11/hook-retention-payoff-explained`)
- **The C1530 head tracker's pin sat off his face at jump cuts.** It pins the YuNet face-box centre; on this take his lips stepped up to 45.6 window px at a cut (13 of 21 joints over 10 px; `ig/work/check/pairs_before.log`).
  - **`qa.py`'s face-box head test PASSED the faulty file**: it measures the same box the tracker pins, so it is not proof.
  - Judge joints on pixels: `ig/work/check/headflow.py` (optical flow on the delivered file) and lips + eyes (MediaPipe) on the build's own frames either side of each cut.
  - Fix: `ig/gen/part_pin.py`, a per-joint correction, half to each side, cosine fade over 45 base frames. What is left (up to ~12 px) is his head turning between takes.
- **Where his head sits low, the 1080p frame ends inside the window and `crop()`'s feather takes away the rounded bottom** (this take: 37 base frames, up to 65 px; C1530 had none).
  - Fix: `ig/gen/part_crop.py`. On those runs only, repeat the last row downward, blur and darken it. A run ends where the feather no longer reaches the window, or at a cut, so nothing pops.
  - A mirrored fill ghosted the mic mount; don't mirror. The build log's "BOTTOM edge: N" count still reads the same after the fix.

## 2026-12-05 · @affancuts C1531 reel, 60 fps final
- **A QA pass window counted in FRAMES changes meaning at 60 fps.** The job's `ig/work/check/sync_seen.py` allows 0 to +1 frames (set at 30 fps), so the final printed CHECK on 4-5 captions that were on screen sooner than on the approved 30 fps check. Judge it in milliseconds, and give the 60 fps QA new log names so the check's stay.
- **The Browser pane does not play a local mp4 from `file://`** (a still snapshot only). To play a delivered file here: a small localhost server with byte ranges, started with `preview_start` from a temporary `.claude/launch.json` entry; remove both afterwards.

## 2026-12-08 · Shell heredocs (AW gambon-felton-build and the AW hub, the same day)
- **An unquoted bash heredoc (`<<EOF`) turns a doubled backslash into one before Python sees it,** so `'\\'` arrives as `'\'`; and a path like `Exports\Neverland` inside a Python string is read as the `\N` escape (a unicodeescape SyntaxError; the hub hit it twice on 8 Dec, once in a quoted heredoc, because a single backslash before N is an escape in Python anyway). Quote the delimiter (`<<'EOF'`), build backslashes with `chr(92)`, use forward slashes, or write the .py with the Write tool and run it.

## 2026-12-08 · AW gambon-felton full edit (the Speed + MJ engine fork; logged by the AW hub)
- **Overlay speed below 1 with flow in-betweens needs a source frame AFTER the last one sampled.** At 0.42x over a 28-frame source, stage A died at f843. Rule: speed <= (n_src - 2) / (slot_s * src_fps). Clamp the speed before the render, or pull one more source frame.
- **`build/zoom_layers.json` (the finish.py centres) must exist before the fx taps run,** or they fail with `zoom_layers None`. Order: centers, then taps.
- **The E05 eye-line demo hook hard-coded cut frame 452.** Every job builds its own hook on its own cut frame (here 43.150 s). Never reuse the demo's number.
- **A forked `win/deliver.sh` defaulted to Final Renders.** Fixed in this job: it delivers to `X:\Claude Projects\Exports\` only, refuses to overwrite, and proves the copy with sha256. Fork from `projects/gambon-felton-ferrari/win/`, not older kits.
- **`sfx_transitions` is a hand list and missed a cover entrance (18.017),** so v1 shipped one picture entrance with no sound (memory `feedback-sfx-on-every-graphic`). The QA gate should check that every entrance into a new picture has a cue in `sfx_transitions` or `sfx_extra`.
