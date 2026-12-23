# Chat-only lane: lab notes

- **2026-10-06: yt-dlp section downloads start the audio after the video (0.05–4.9 s).** The rough-cut tools read audio from
  time 0 of the stream while `splice.sh` trims on container time, so every cut landed early by the offset. Workaround (and
  rule): normalise at intake with `aresample=async=1:first_pts=0` (details: `.claude/skills/rough-cut/SKILL.md` § Gotchas).
  Found on batch 1 of the Onyx samples (`projects/mindsetmentor-23k-call`, 52 ms; `pomp-blockfi-ftx`, 4.86 s).

## 2026-12-16 · Demucs (htdemucs) crashes on this PC unless threads are capped (written by the AW hub)

- `demucs` 4.1.0 on torch 2.3.1+cpu (venv `~/.cache/video-editor/demucs-venv`) dies with a Windows access violation (segfault, exit 139) inside `nn.MultiheadAttention`'s native fast path at the default 20 threads, at 0 % of the first chunk. Basic ops (matmul, SDPA, a small MHA) run fine at 1 thread. Workaround: `OMP_NUM_THREADS=4`, `torch.set_num_threads(4)` and `torch.backends.mha.set_fastpath_enabled(False)`; it then separates ~1 s of audio per s of CPU. Always go through `workflows/vocal-stem.py`, which applies the fix, keeps the input rate and exact length, and was checked at lag 0. The model is the Hugging Face copy `adefossez/HTDemucs` (81 MB), fetched on first `get_model`.
- Same day: for ROOM ECHO and noise (not music) use `workflows/speech-clean.py` (DeepFilterNet3, `deepfilternet` 0.5.6 in the same demucs venv; the model was already cached in %LOCALAPPDATA%/DeepFilterNet). Importing it prints a torchaudio `backend.common` deprecation warning, which is harmless on torchaudio 2.3.1. The install downgraded `packaging` to 23.2 in that venv; demucs still runs. **Correction (Speed v3c):** the speech-level drop is NOT even across pieces (-0.5 to -10.6 dB, worst on the most reverberant pieces). Re-level each piece with its own static clip gain to its pre-clean speech level, then one overall gain (v3c-bal). One overall gain leaves 6 dB jumps.
- Same day, Lucius build: it still segfaulted ONCE under heavy memory pressure (commit-starved PC), and an identical retry ran clean. Treat a silent exit 139 as "retry once". numpy-heavy check scripts on this PC also need `OPENBLAS_NUM_THREADS=1` (OpenBLAS alloc failures otherwise).
- 2026-12-18, Neverland v4 (nvlf-edit): **a demucs vocal stem is not a voice-only file.** On 6 crowd/music-under-speech clips it dulled 4-8 kHz by ~7 dB and ate words on 2 (crowd shouting counts as voice; DeepFilterNet3 dropped 23 % and 11 % of words on the worst two). Keep a stem only where it measures better per band AND per word (nvlf `work/stem_eval.py`, `word_check.py`); a safe blend is the stem below 2.5 kHz and the fixed-profile clean above it, so consonants never come from the stem. **A cleaned clip next to an uncleaned sibling makes a background step at the cut** (9.9 dB on R13_0 → R13_1): measure the whole-piece floors of neighbours (`join_check.py`) and clean or match them as a pair.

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
- **2026-12-17: the same deno n-challenge error is back (player fa0822aa), but `-F` still LISTS the DASH formats this time** (299/303/399 at 1080p60, next to HLS 312/617). A DASH pull may fail or crawl without the n answer; if it does, take the HLS id per the 2026-11-26 note above. A failed n-challenge is not a bot page: only 'Sign in to confirm' / 429 / 403 writes the flag. Never update yt-dlp or deno for it.
- **2026-12-17 (b): a passed `-F` probe on one video did not carry to the next.** CiRaFAUJomU listed cleanly at 00:17 PKT, then IFqiYjXP-84 hit 'Sign in to confirm' at 00:22 at the same player-API stage. Probe with the FIRST video you will actually pull, and after a clear release one pull before the rest.
- **2026-12-18: with "n challenge solving failed" in the log, yt-dlp still PICKED a DASH id (399) and the googlevideo URL answered 403** (qmlkXuJ9sBg, player 32ecd6ef; no sign-in page, no 429). The 403 still wrote the flag. When the n-challenge fails, select HLS ids only (video from the m3u8 rows, e.g. 270/232/614/616; HLS audio with its language suffix per the 12-03 note), never a bare `bestvideo`.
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

## 2026-12-15 · AW code-built full edits under memory pressure (from the Mackie full edit, written by the AW hub)
- **A piped render hid a failed render.** `render.sh` ran `finish.py | grep | tail` without `set -o pipefail`, so a render that died at 536 of 2367 frames exited 0 and looked done. Rule: every render script sets `set -o pipefail` and checks the output's frame count (ffprobe `nb_frames`) against the cut before it reports. The hub gate checks nb_frames against his cut length.
- **Topaz `tvai_fi` "Unable to parse option value 0 as video rate" and OpenCV "Insufficient memory"** appear intermittently when free commit is low (8 Shorts building at once, Premiere 10-12 GB, Chrome ~20 GB). Same cause killed `build.py` twice (ENOMEM). Workaround: retry the Topaz step (4 x 20 s), make the build resumable per segment, and start heavy steps only at 8 GB+ free commit.
- **`ffmpeg -ss` on a mezzanine with no timeout hung 47 min** under the same memory pressure. Every gate subprocess gets a timeout.
- **Never hand-edit `.locks/gpu.lock`'s owner file** to keep the lock across steps: release and re-take it through `lock.sh`.

## 2026-12-15 (b) · AW code-built full edits: from the Speed teacher full edit (written by the AW hub)
- **This ffmpeg's `delogo` has no `band` option** (x, y, w, h only). A burned-in stream logo (YouTube mark + channel name) survives a clock/chat clean: take it out of the PLATE (`projects/speed-teacher-worst-student/build/clean_ac.sh`).
- **A cleaned, picture-only plate breaks any audio lookup that reads the source path** (dialogue.py RAW, qa.py piece-sync). Map the audio back to the original stream.
- **`fx/e05_match_cut.py` is copied job to job with LITERAL frame numbers** (`n < 452`, `tap(451)`, `tap(452)` in hook()/main), so changing `CUT` alone does not move the cut. On reuse, derive every frame from CUT, N0/N1 and the eye lists. The patched copy: `projects/speed-teacher-worst-student/build/fx/e05_match_cut.py`. E05's eye taps need `build/zoom_layers.json` (`finish.py centers`, CPU) first; YuNet needs opencv: run `detect` via `uv --with opencv-python-headless`.
- **topaz.py: a failed `tvai` call leaves a partial segment with no moov atom**, and the next run crashes in the probe (KeyError 'streams'). Check each segment is valid before reuse and retry (4x).
- **gpu.lock waits**: multi-stage holds of 20-35 min by other sessions cost this job ~1.5 h. Rule sent to all builds: one GPU step per hold. A FIFO ticket in lock.sh is the hub's TO DO (only when no job runs inside it).
- **Memory**: commit sat at 82-90 of 91 GB, mostly ~40 idle earshot MCP python servers (~0.25 GB each). Renders died with MemoryError until in-place retries were added (stage_a.py, render_caps.py, topaz.py). Pagefile or stale earshot servers: Affan's call.

## 2026-12-15 (c) · AW code-built full edits: from the Lucius full edit (written by the AW hub)
- **Topaz `tvai_fi` duplicate-frame removal (`rdt`) must be 0 on slow dark film and near-static shots.** With rdt=0.01 the Snape plate came out 59 frames instead of 72 (and AP 96 instead of 101): the timeline shortened and the lips drifted. `plates.py` defaults rdt=0.0 now (`projects/lucius-caught-stealing/full/plates.py`).
- **A 23.976 or 50 fps clip on the 60 fps timeline: map native frames the way the 60 fps mezzanine's `fps=60:round=near` does.** For output frame time t: mm = round(t*60); native frame = ceil((mm+0.5)/(60/fps)) - 1. Plain floor put 3 frames at a cutaway start where his cut had 2.
- **Premiere readback.tsv: the `out` column (and end=0 on some rows) is unreliable;** read start/end from the first two numeric columns (same family as the ~0.233-0.25 s outPoint over-read).
- **OOM looks like data errors on this box** (numpy 'Unable to allocate', x264 malloc, OpenCV, Topaz 'Unable to parse option value 0 as video rate'): retry the step (`full/retry.sh <n> <cmd>`), never kill another session's process.

## 2026-12-15 (d) · from the Toy Stores full edit (projects/mj-shut-down-toy-stores/full/)
- **A transcript word can be stretched over the pause before it.** large-v3 + wav2vec2 put THEY at 12.324 s; the voice stem is silent
  12.40-12.48 and the real onset is 12.506. The energy-rise measure catches it (FAIL on both measures). Fix it in the job's words FIX
  list and re-render the captions; never shift the caption layer downstream.
- **Camera switches land one frame AFTER the cut frame in the plate** (source lag + the one-frame timeline shift). Zoom shots started on
  the cut frames make the last frame before each camera cut pop back to zoom 1.0: a one-frame twitch that YAVG does not see. Build the
  zoom shot list from the PLATE's switch frames (here 412/457/662/752, not 411/456/661/751). In gate_lips, a small diff at the cut and a
  big one on the next frame = off by one.
- **Head lock on a large head:** the "smallest scale that covers the plate, nose pinned" solver can push the hair into the top band. Use
  a fixed scale per speaker (Prince 0.8889 x 1.04, host x 1.15) and clamp the offset to what the plate covers (0 mirrored px, hair top
  stays inside y200+); for a large head, a lower nose target (y815) and the zoom pivot on the lips line.
- **Topaz under a shared gpu.lock: queue, then run ONE hold.** Per-take lock waits starved for 95 min because the 8 GB free-commit window
  lasts only seconds. Set VE_TOPAZ_DEFER=1 to queue jobs, then run them all in one glock hold with `full/topaz_batch.py` (13 jobs, 515 s).
- **Whole GPU finish in one hold:** caption pass + finish render as `full/gpu_steps.sh` through glock.sh; render.sh checks nb_frames and
  stops on a short file (pipefail rule).
- **gpu.lock is for GPU work only.** A CPU int8 ASR step held under gpu.lock (seen from another job) blocks every GPU build for nothing.

## 2026-12-15 (e) · from the Lucius v2 full edit (projects/lucius-caught-stealing/full/)
- **aw_layers.isolate on a coloured backdrop:** the matte edge leaves a pink rim at 100 % (ears/jaw): erode 3 px and steepen the matte
  ((m-.45)/.30) in the wrapper (`isolate_layer` in `full/finish.py`). That alone is not enough on HAIR: the backdrop's colour spills into
  the hair strands inside the matte, so once the wall goes grey the hair reads as a magenta outline, with a thin dark cut-out halo from
  the erode. Despill the backdrop hue in an inner band of the matte and soften the halo; check a 1x head crop, not the contact sheet.
  The matte must also be zoomed with the picture when the isolate runs before the push-ins.
  **The fix that passed (Lucius v3, `_iso_edge` in `full/finish.py`):** erode 1 px (not 3) with a (m-.40)/.35 ramp; despill the wall hue
  (about -35..+12 deg) 0-32 px inside the edge and 0-8 px outside, rotated toward the hair's own hue (16 deg), sat -30 %, val -25 %, full
  strength; ease the luma 0-6 px outside the edge 85 % toward a wall-only blur; scale all three by the layer's per-pixel drain factor so
  they fade when the colour floods back. Tune on a CPU preview first, then one GPU hold for the window only.
- **E05 outside the Speed + MJ engine** needs per-frame YuNet eye pairs (`full/e05_eyes.py`) and the outgoing frame taken from its
  UNZOOMED version, or the zoom edge smears.
- **A tile contact sheet of a whole Short at once (1944 frames) can segfault** on this memory-starved box: select every 60th frame first.

## 2026-12-15 (f) · AW head lock = the cause of "jittery / motion sick" (Mackie diagnosis, Affan's review of four full edits)
- **The shared kit pins the NOSE at x540 on every frame.** Every head sway then moves the whole background: Mackie measured rms
  400-990 px/s sideways on most takes. Affan: "the camera tracking is so aggressive that it makes me motion sick". The fix is a heavily
  smoothed camera path on the face-box centre with a capped head excursion (small in y so captions stay under the lips), with the
  head-to-camera offset continuous across same-camera jump cuts.
- **The face pick is x-only, so it can lock onto a false face** (a face on a jacket for 0.3 s at Mackie 1.3-1.6 s yanked the picture
  340 px). Follow ONE face by continuity (IoU / distance to the previous box), never the best detection per frame.
- A tiny face magnified a lot by Topaz (~100 px source face, 3.9x) reads "moved in in a bad way": prefer less magnification there.

## 2026-12-15 (g) · from the Dorka v3 diagnosis
- **A source can carry its own camera cut a few frames after your in-point** (Dorka 28.93 s: 3 frames of an empty back seat before the
  real shot). Start the shot on the first frame after that cut (`floor_src`); a 60 fps strip at every cut finds it, a contact sheet does not.
- **The flow cut-guard can miss a low-contrast source cut** (Dorka 30.65 s: diff 23.5 at that frame, yet the > 22 guard did not fire there) and blend a
  ghost across it: mark `cut_after` on that source frame.
- **The Horn-Schunck 30->60 in-between garbles camera whips** (warped headrest, double dog; median flow 13-42 half-res px at bad pairs vs
  1.4-5.4 at clean ones). Guard in `interp_frame`: median flow > 9 or p90 > 40 -> use the nearest real frame.
- **"Jittery face" can be the SOURCE cadence**: an upload at ~20 fps with every 3rd frame duplicated (dup share 33 % per 5 s window)
  makes the head move 2-on-1-held even under a calm lock. Measure the dup share per window at intake; dedup + interpolate, then check
  the mouth at 1:1.

## 2026-12-15 (h) · measuring camera motion: textured gear only (Toy Stores v3 host shots)
- **Never measure motion on flat panels.** On a smooth purple wall, +-1-2 grey-level noise after Topaz reads as 160-400 px/s (d2 up to 9.5)
  in phase correlation and LK, while the frame difference is near black. Measure on TEXTURED static objects (gear, poles, consoles, racks),
  several tiles, and check they agree (Pearson r of the wobble): rigid camera shake moves every tile together; uncorrelated tiles = noise.
- **Control first:** run the same estimator on a known-static plate; if it reads motion there, the number is noise.
- **A cumulative shift across a camera cut is garbage:** split native ranges at every cut before correlating position series.
- Odd crop widths in yuv420 change the frame size; use even crops.
- The hub's quick side-strip jitter script has the flat-wall flaw: use it only as a coarse flag, never as a PASS.

## 2026-12-15 (i) · memory starvation inside a gpu hold (Toy Stores v4 attempt 1)
- A finish render died mid-hold with ffmpeg "Cannot allocate memory" (a 6.2 MB packet alloc) because another session's heavy CPU job
  ate the commit charge while the hold ran (free commit read 7.5 GB, RAM 3.7 GB right after). glock checks memory only at the START of
  a hold. Until the lock gets a fix: heavy CPU jobs (stage A chains, finish renders) run under guard_mem.sh-style checks too, and a
  failed hold is reported, never looped. The hub's lock.sh rework (ticket queue) should re-check commit during long holds.

## 2026-12-15 (j) · gpu.lock is now a QUEUE: `lanes/chat-only/gpuq.sh <label> <command...>`
- lock.sh / per-job glock.sh are an mkdir race: a chain that re-takes gpu.lock straight after releasing it always wins, so Lucius
  waited 45 min and Bubbles over an hour for 3-4 min holds (15 Dec). gpuq.sh takes a numbered ticket in `.locks/gpu.queue/`; only
  the oldest ticket may take `.locks/gpu.lock` (same lock dir, same owner file, so old callers still see it held). Each call = ONE
  GPU step; your next step calls it again and goes to the back. CPU-only steps (stage A, ffmpeg finish) never take gpu.lock.
- Dead waiters' tickets drop after 120 s without a heartbeat; a lock older than 90 min is taken over (as lock.sh). Tested FIFO with
  three callers on a test lock name (GPUQ_NAME).
- ~20:27 PST: old mkdir-loop waiters (glock.sh/gpu_run.sh copies) still jumped the head ticket, because they poll faster than gpuq.sh's 2 s.
  gpuq.sh now polls every 0.2 s while it is head (2 s otherwise). It was swapped in by atomic rename, never edited in place, so running
  instances keep the old copy. Stopping an old waiter can leave a stale gpu.lock if it dies just after taking the lock: remove it ONLY when the
  owner line is yours and its pid is dead (Toy Stores did this right at 20:25).

## 2026-12-15 (k) · the glide camera moves the problem to the JOINTS (Mackie v2)
- Carrying the camera offset across same-camera jump cuts keeps the background steady but lets the HEAD jump at the cut (Mackie 0.850 s about 90 px sideways; Evans 6.100 s eyes about 60 px down, face smaller). Affan's head-steady rule wants the head matched at the cut. So glide between cuts, plus the per-joint correction (half each side, cosine about 45 base frames) at every same-camera joint where the eyes step more than 20 px in y or more than 5 % in size. Gate it on the EYES in the delivered frames, never on the smoothed camera path.
- Size = eye-to-mouth distance or face-box height, NEVER inter-eye distance: a head turn shrinks eye spacing (Toy Stores 504: eyeD -24 % on a yaw, eye-to-mouth -4.9 %, box -1.4 %; no correction). A same-person joint with a full-screen graphic between the two faces (Toy Stores 1847, 122 frames) is not a visible jump cut; don't correct it. Different people either side = the rule doesn't apply.

## 2026-12-15 (l) · AW letterbox twin scale is per band, not a fixed 198 %
- The blurred twin behind a letterbox band covers ± (bandH/2 × scale) around the band centre cy. At 1.98 a band under ~900 px leaves black above and below (Toy Stores ovB, band y658-1266, black outside y360-1564). Use twin_scale = 2 × max(cy, 1920 − cy) / bandH × 1.04 (ovB 3.30, ovD 2.50), twin_blur 26. Gate: the top and bottom rows of every letterbox frame must not be black.

### (m) gpuq.sh now has a MEMORY GATE (AW hub, 16 Dec 2026 ~03:05 PKT / 15 Dec 22:05 PST)
- **Why:** on 15 Dec ~22:00 PST Windows COMMIT ran out (headroom 0.2-1.2 GB of a 92.6 GB limit = 31.7 GB RAM + 60.9 GB auto pagefile on C:). Bubbles' Topaz chunk died 3x with CUDA OOM while the GPU itself had 6.5 GB free, and git-bash forks failed (0xC000012D). A job that takes gpu.lock into that state crashes, or waits for memory INSIDE the hold and stalls the whole queue.
- **Fix:** the HEAD ticket takes gpu.lock only when commit headroom >= `GPUQ_MIN_COMMIT_MB` (default 6000) and free RAM >= 2000 MB, read every 5 s by `lanes/chat-only/memfree.py` (GlobalMemoryStatusEx). It keeps its head place while it waits and writes `.locks/gpu.memwait` (reading + head label), removed once memory is back. A failed probe (fork failure) counts as no memory, never as a pass.
- **Rules:** a job whose measured peak is higher sets `GPUQ_MIN_COMMIT_MB=<peak + 1500>` on its own gpuq call. NO memory waits inside a hold any more: if a step OOMs inside the hold, exit (releasing the lock) and re-queue. Waiters started before the swap run the old code and are NOT gated: re-queue them.
- **Where the memory was (15 Dec 22:05 PST, private bytes):** Chrome 53 procs 16.5 GB (Affan's own browser, no headless renders; its GPU process had crashed 3x), Premiere 11.5 GB, abw12-seq04 asr_once.py large-v3 7.3 GB (another hub's job, outside gpu.lock), Media Encoder 2.8 GB, 3 earshot MCP servers ~2 GB each (children of the LIVE Dorka, Marlon and Speed-teacher build sessions, so not orphans: never kill), QA pythons (mouth_onset x2, measure_joints, head_excursion) ~4.6 GB, 28 Claude Code sessions ~450 MB each. Sum of private bytes 80.5 GB of 89.5 GB committed; the rest is kernel/driver. Archiving 30 idle sessions barely moved it. The structural fix is a second pagefile on X: (574 GB free), a system setting that needs Affan's OK.
- Tested: probe OK + threshold met = runs and clears the marker; threshold unmet = waits as head, no lock; probe missing = waits (reads as '?'), no lock.

### (n) Mackie v2b lessons (AW hub, 16 Dec 2026)
- **A far-away 24 fps face (~100 px) is NOT interpolated.** Apollo/Chronos to 60 blend the lip shapes across every frame (mouth region changes on 30 of 30 frames vs 12 of 30 native), which Affan saw as "lips morphing together and in slow motion". Keep the native cadence on the 60 fps grid, with a softer Iris (details .25, compression .4, blur .15).
- **Joint match:** measure the face box plus the eye midpoint (3-frame medians each side), and confirm the APPLIED transform detector-free with ORB. YuNet box height is ±10 % noisy on profile faces and under captions on the beard, so a size 'step' that ORB reads as scale 1.000 is noise.
- **Lock line:** place it from the real head excursion and the exact push-in curve, per shot, not a flat offset. Never change another shot's zoom depth to make room.
- **Letterbox rows: measure darkness, not pure black.** [Corrected same night: a YAVG < 19 threshold on 6 edge rows PASSED Mackie v2b's ovEnd, whose bands are near-black (Y 21.6-24.9 limited, ~89 % of pixels < 12/255 full range).] The working check, per letterbox shot: convert to full range, take the top and bottom 60 rows, report the mean and the % of pixels < 12/255, and look at a still. A twin that covers the frame geometrically (twin_scale >= formula) can still read as black bars when it copies the dark edges of the plate at low opacity under the grade: lift the twin (opacity ~.85, brightness) or move twin_cy so it samples the middle of the picture.

### (o) Bubbles v3 lessons (AW hub, 16 Dec 2026)
- **Native-fps Chronos to 60: rdt=0, not the house 0.01.** On native 23.976/29.97 files, rdt=0.01 drifts the picture up to 1.4 frames late; rdt=0 gave a timing error of 0.00 ± 0.2 frames and 0 % repeats. The root cause of 'jittery' face shots was 3-2-3-2 held frames in the mezzanines under a 60 fps head lock and zoom. Interpolate from the NATIVE file, re-track the head lock on the new unique frames, and never run a second Chronos on already-60 faces.
- **Still photos skip the grade.** The house grade plus sharpen made a sharp 1536 px photo crunchy. A still in the letterbox band goes in ungraded.
- **The chunk render loop waits for commit headroom before EVERY try** (memfree.py), not just the first. The 22:00 commit exhaustion caused fork failures and a CUDA OOM at 0.5 GB of free virtual memory.

### (p) The vignette is what blackens letterbox twins (AW hub, 16 Dec 2026, proven on Mackie v2c)
- The AE S_Vignette mask multiplies the WHOLE frame, twin included: its mean is ~0.19 in the top and bottom 60 rows and 0.04 in the corners, and the AW grade then acts like a ~1.7 gamma on a dimmed twin. So a twin with twin_scale >= the formula still reads as black bars at any sane opacity.
- Fix: grade the twin region (outside the band) WITHOUT the vignette (`twin_novig`), with the band keeping it; twin opacity ~.8, twin_blur 26. Mackie ovEnd went from 77-94 % to 0.0 % of edge-row pixels below 12/255. Toy Stores adds a `twin_floor` lift before the grade for very dark plates.
- Measuring a rendered zoom: an ORB scale fit between two versions of the finished frames needs a mask ABOVE the caption band, or the static captions pull the fit to identity. A YuNet box top is not a safe-line measure on finished frames: model the forehead from the zoom curve, the plate geometry and the real head excursion.
- Gate scripts reusable for any AW build (CPU, VER env): projects/lucius-caught-stealing/analysis/{joints,zoom_table,lb_rows}.py.


- **2026-12-18 (AW code-built engine, HP trio): the stage-A flow in-betweens TEAR white shirts, hands and mouths** (frames 2, 34-38, 256, 1205, 1885 on `hp-literally-the-trio`). Detect with `analysis/tear.py`, look at every flagged frame, and swap each torn frame for its sound neighbour before Chronos rebuilds the span (`build/fix_tears.py`); high scores on fast head or hand motion can be clean, so eyes decide. Also: a source start rounded 0.0001 s under a frame boundary showed ONE frame of the previous camera (26.9 s); put starts just inside the boundary.
- **2026-12-18 (AW code-built engine, Downey):** `build/zoom_layers.json` is written by `finish.py centers` and is NOT regenerated by `run_finish.sh`; after any timeline change that moves shots, rerun it, or every zoom after the change runs on stale times (one jumped on Jimmy at 42.7 s). Topaz Chronos returned a short clip (S16c) one frame short on every retry (30 → 29): mark that shot `topaz False` (passthrough) when the source is clean 4K.
- **2026-12-19 (AW code-built engine, Nobody Compares v5): a cover that REPLACES the picture skips the zoom.** In `finish.py` frame(), `zoom()` runs first and then `x = cover`, so a full-frame cover plate (e.g. the end photo) never gets the push-in layer it sits under; Affan saw the missing blur/zoom at once. Workaround: give every cover its own layer in `make_timeline.py` GROUPS and make the plate builder read that layer from `zoom_layers.json` and apply the same curve and shutter sub-samples (`make_mj_plate.py` in mj-nobody-compares does this).
- **2026-12-19 (AW code-built engine): a one-chunk re-render is not bit-identical right up to the chunk.** `export_cta.py` re-encodes the whole file, so about 15 frames before the re-rendered chunk differ (55 dB or better, encoder look-ahead). Say "identical up to ~15 frames before the change" in proof, never "bit-identical before the change".
- **2026-12-19 (Neverland v5): a demucs vocal-stem pass DROPS the censor beep** (the beep is not voice). Re-apply the beep after every stem pass and check it is there (`projects/neverland-v5/work/v5_beepfix.py`).
- **2026-12-19 (AW code-built engine, Nobody Compares v5): trace an artifact stage by stage before blaming Topaz.** Of Affan's three "Topaz" artifacts, The Weeknd's blocks were in the SOURCE (a 423 kbps download re-encoded three times, visible in stage A); the grade's shadow lift + Sharpen 40 made them show. Usher's denim dots and Fallon's coat/tie lattice WERE Topaz Iris. Compare source plate | stage A | after Topaz | final at 1:1 for every artifact note.
- **Same job: fixing source macroblocks.** `gradfun` alone swaps blocks for a dither that the grade amplifies and that crawls, partly in the chroma planes. The working recipe: deblock + gradfun, then a LUMA-only blur confined to the darks (sigma 2.2) plus a chroma blur (sigma 1.5); a blur on all planes of the dark mask shifts the dark colour. Judge every source-fix candidate THROUGH THE REAL GRADE (stage A, then `finish.py --frames` on ~9 frames, ~3 min each), measuring the dark patch's detail AND its frame-to-frame change; source-level numbers missed the chroma crawl.
- **Same job: Topaz Iris invents a dot grid on denim, tweed and knit.** For those shots use preblur 0.35, noise 0.55, details -0.2, halo 0.25, blur 0.2, compression 1.0 (`topaz.py` reads `IRIS_OVERRIDE`, JSON {shot: recipe}); costs ~5-10 % face/hair softness, so apply it per shot only.
- **Same job: `stage_a.py`'s cut guard misses DARK source cuts.** Its dedup path uses a fixed mean-diff threshold of 22, so in a dark shot the last frame before a source camera cut becomes a flow blend of both shots (a torn double face, Weeknd frame 1136). Per-shot fix: `hold_src` in make_timeline. Real fix (not done): a threshold relative to the shot's own unique-frame diffs. Check every dark shot that ends on a source cut.
- **Same job: `motion_qa.py` needs an ABSOLUTE master path**, and an ffmpeg `select='gte(n,a)'` without `setpts=N/60/TB` and `-fps_mode passthrough` duplicates the first frame and fakes zero motion.

## 2026-12-21 — three house-engine builds at once froze the PC (AW hub)
Three AW Short rebuilds (Thor, Damon, Humble) ran their render steps in parallel: two `build/finish.py` processes held
~10 GB between them and free RAM fell to 5 GB of 32 GB; the PC froze and Affan had to restart it, killing all three runs
and leaving a stale `.locks/gpu.lock` plus queue tickets. Rule from now: EVERY heavy step (Topaz, finish.py render and
stills, chunk renders, big encodes) goes through `lanes/chat-only/gpuq.sh` so only one runs machine-wide (its memory gate
waits for free RAM), and render processes run at below-normal priority. After a restart, move stale locks/tickets aside
(holder pid gone) before resuming.
- 2026-12-21 (AW hub): `gpuq-first.sh` = gpuq.sh with a priority ticket (`0_` prefix sorts ahead of every normal ticket). Same lock + memory gate; never pre-empts a running holder. Use only for the one job the hub names as first. Never edit gpuq.sh in place while waiters run (bash reads scripts by offset; a running waiter can break) — add a new file instead.
- 2026-12-21 (AW hub): a gpuq holder can look "stuck" on Windows: `finish.py` runs under uv's re-exec'd python, so it is NOT a child of the holder bash. Judge by the chunk file's growth (`renders/chunks/f_*.mp4` mtime/size) and the finish.py CPU, never by the process tree. (Dumbledore's session flagged Humble's v3 render as stuck at 09:10; it was at frame 900.)
- 2026-12-21 (Speed teacher v4): the vendored `build/fx/fxh.py` drops `FINISH_TL` from the environment, so a render script that imports it ignores a test timeline while `finish.py stills` still honours it: the stills look right and the full render comes out on the OLD timeline (v4's first full render was full screen instead of letterbox). Fix: `FINISH_TL_KEEP=1` (or put the timeline in place for real) plus a check on the first chunk before rendering the rest. Always sheet the first chunk against the stills.
- 2026-12-21 22:35 (AW hub): **gpuq.sh expired LIVE locks.** Tucker's render ran past 90 min, so the head waiter removed its lock and started Mackie on top (21:45); Tucker's exit trap then removed Mackie's lock and Paris started on top (22:19). Two finish.py runs committed 16.5 GB on the 8 GB card (9.6 GB spilled to system RAM) and Mackie's chunk stopped growing. **Fix (gpuq.sh + gpuq-first.sh, atomic replace; dummy-job tests reproduce the old overlap and pass on the new scripts):** the holder touches the lock every 60 s and only removes a lock whose owner is itself. A force-killed holder still expires after 90 min. To see who really holds the card, read `\GPU Process Memory(*)\Local Usage` or `Total Committed`; `Dedicated Usage` showed 13.6 GB for NVIDIA Overlay when it held 39 MB.

## 22 Dec 2026: AW house engine `finish.py` rendered with autograd ON (16.5 GB asked of an 8 GB card)
- **Symptom:** a full render at 0.4-0.5 fps, `\GPU Process Memory(*)\Total Committed` at 16.5 GB for one python, 11.8 GB of it in shared (system) memory; stills runs died with CUDA out of memory after ~52 frames.
- **Cause:** `grade()` calls the Looks net directly, outside any `@torch.no_grad()`, so every frame carried its autograd graph (~400 MB).
- **Fix (found by the Kai session):** `torch.set_grad_enabled(False)` first thing under `if __name__ == '__main__':`. Checked by the hub on the CPU: frame 78 of Dumbledore is identical with it on or off (max difference 0 on every channel).
- **Measured on Dumbledore, same machine, same night:** 600 frames without it took ~24 min (0.4 fps, 16.5 GB); the next 600 with it took ~2 min (4.5 fps by frame 900, ~1 GB).
- **Applied 22 Dec to:** the kit (`projects/hp-literally-the-trio/build/finish.py`) and the build_v2 of Kai, Dumbledore, Mackie, Tucker, Paris. Older forks don't have it: add the line before re-rendering one.

## 22 Dec 2026: AW engine, invented frames and the pink Iris cast
- `stage_a.py` `dedup` shots call `seq_render.flow_interp` for about every other output frame, and it tears on fast heads, collars and handheld clips. Use `aw-real-frames/stage_a_real.py`, which patches the job's own file in memory.
- Iris through `workflows/topaz-iris.py` at the default quarter size moved a cheek from RGB 199/142/123 to 192/136/122 (Letterman) and 149/79/69 to 142/71/69 (Paris). At 540 px wide with blend 0.35 it stays within 1 level of the source.
- To prove a hold is steady, measure on stage A. The finish's zoom and grain change every frame and hide it.
- A killed gpuq job leaves `gpu.lock` behind. Check that the program is gone and that the owner line is your own before clearing it.
- `finish.py` without `torch.set_grad_enabled(False)` runs at 0.4 fps. It was still missing in Tom Cruise's and Humble's builds; added to both (backups: `finish.before_gradfix.py`).
- **Held frames and motion (22 Dec):** held 24 fps inside 60 fps has 5-8 times the jerk of a smoothed version, and held 30 fps phone footage under a head lock is as bad (Speed teacher: 15.0 against 1.0). Measure with `aw-real-frames/jitter_check.py`.
- **From the Speed teacher session (22 Dec):** a Chronos x4 retime with "nearest sample" puts 88-100 % of the output on invented quarter positions, so almost no mouth frame is real. A held frame must never be taken across a source cut (ad plate tick 1557). With `face_interp` False, key the head-lock anchor on floor(x + 1e-6); round(x) made the head saw 8-100 px on shots starting at xxx.998 ticks. Its checks: `projects/speed-teacher-worst-student/build/v5/pairs_gate.py`.
- **Raw YUV into ProRes shifts the colours (Dumbledore v6, 22 Dec):** a script that pipes `rawvideo yuv422p10le` into ffmpeg and only sets `-colorspace bt709` on the output gets a hidden conversion on every save (Y -10, U +7 of 1023; skin turns pink). Put `-vf setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709` before `-c:v`, then compare `signalstats` before and after. Fixed in Dumbledore's `db_hold.py` and `letters_fix.py`; its `ghost_patch.py` still has it.

## 22 Dec 2026: Topaz in-betweens can stall on a 24 fps shot after a still stretch (Mackie v4 S12)
- **Seen:** `topaz_real.py --smooth` on a 24 fps shot that sits almost still, then moves fast: every 5th frame came out as a near-repeat and the next one jumped double. `jitter_all.py`: 2.4/1.9 (v3) -> 5.7/8.4. Other 24 fps shots of the same job were fine, and the held frames were not the cause (same leftovers, about 0.01, in good shots).
- **Fix:** hand Topaz one frame per hold as 24 fps with repeat detection off (`rdt=-0.01`, `fps=60`). Worked script: `projects/mackie-crashed-simu-set/build_v2/build/topaz_grid24.py` (needs clean holds of 2 and 3; it stops otherwise). Result 3.0/3.3, head 2.1 (v3 2.9). Leaves the last 3 frames before the cut held.
- **Likely cause, not proven:** the repeat detection loses its count in the still stretch.
- Same job, later: S09 was better this way too, S16 (fast head turn) was not. Try it per shot and keep the lower jerk.
- **A larger scale can push the back of a turning head off the SIDE.** headroom.py only checks the top. After any scale change, look at the first and last frames of a head turn. Fix: `X_pan` [x0, x1, u0, u1] in Mackie's build/stage_a_v4.py, read off the source frame so the held frames stay identical.
- `lost_fix_check.py` marks every frame when the captions moved: mask the caption band (Mackie's build/lost_fix_nocaps_v4.py).
