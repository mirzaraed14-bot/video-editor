# hyperfixated-harvey-letting-you-in: RUN (build log)

## ▶ STATUS: resume here
- **2026-12-11: Affan's song (goldenhour) is on.** Exports `hyperfixated-harvey-letting-you-in.*.music.mp4` (samples) + `hyperfixated-harvey-letting-you-in.review-ba.music.mp4`; stems + table in `work/music/`; S7 review email drafted, not sent. Re-run: `kit/song_bed.py projects/_onyx-songs-2026-12-11/plan.json hyperfixated-harvey-letting-you-in/<look> --apply`, then `bash projects/_onyx-songs-2026-12-11/reviews.sh hyperfixated-harvey-letting-you-in <look>`.
- 2026-12-09 night, Sonnet 5.5 build session. Both looks + the BEFORE/AFTER review are BUILT; Opus cold read and one fix round: see the last section. NOT SENT, no commits.
- Finals (outputs/): `hyperfixated-harvey-letting-you-in.sample-ig.final.mp4` (Instagram look), `...sample-yt.final.mp4` (YouTube look); review: `review-ba/hyperfixated-harvey-letting-you-in.review-ba.mp4`. Copies (md5 equal): `X:\Claude Projects\Exports\hyperfixated-harvey-letting-you-in.{ig.final,yt.final,review-ba}.mp4` = c6d3b8e2a5e55725f3f2d9eabe7d7087 / 0609ec5321783395c4b5231cc86c4542 / 9e6be8a734d0893e0faa292f023462f9.
- Rebuild from source (main checkout root, plain `uv run`):
  1. `work/cache/base_rgb24.raw` (25.5 GB decode cache: `ffmpeg -i outputs/<job>.mp4 -f rawvideo -pix_fmt rgb24`; deleted at cleanup, regenerate before any re-render)
  2. `uv run build/render.py --look ig` -> `work/ig/picture.mp4`; `uv run build/render.py --look yt --stage pic|whip|ovl` -> `work/yt/picture.final.mp4`
  3. `uv run build/mix.py ig|yt --mux <picture>` -> `outputs/...sample-<look>.final.mp4`; `uv run build/qa.py ig|yt <export>` must print RESULT: ALL PASS
  4. review: `python presets/youtube-shorts/onyx-samples/kit/before-after/build_ba.py projects/<job>/review-ba/ba.json --no-copy`, then `qc_ba.py` + `sheet_ba.py`

## BUILD LOG
- Phase A (cut, audio, SFX pull): see BRIEF.md BUILD NOTES. Base = 34.200 s, 1026 frames, 30/1, 3840x2160.
- Engine: ONE per-job engine (`build/render.py` IG look, `build/yt.py` YT look, `build/art.py` drawn scenes, `build/events.py` timeline + caption lines + ASR, `build/mix.py` + `build/levels.py` sound, `build/qa.py` gates, `build/lipsheet.py` lip sheet).
- Head lock: anchor + scale smoothed PER EDL SEGMENT (never across a joint), scale eased to the head's own size within ~14 frames of a joint. Measured on the exports: worst head jump 1.8 % of the face height, worst size step 1.1 % at the 10 same-camera joints (the first build smoothed across joints: up to 12 % / 7.9 %; both looks were re-rendered).
- Camera boundary: a base frame-diff spike at index k means frame k is the FIRST frame of the new camera. CAMS had the wide end at 674; the base's first close-up frame is 674 (wide = 599-673). Found because the IG export showed two big diffs in a row (674 and 675) and qa window lag -1; fixed in render.py CAMS, yt.py CUTS, events.py, qa.py; both looks re-rendered.
- Sound: every cue gain is set on the same 50 ms measure the gate uses (`mix.py measure()`): phone-band >= -19.7 dB, full band <= -18.5 dB under the voice beside it, aim -19.3; a take that cannot meet both is banned for that cue and swapped; <= 3 uses per take, never the same take or source twice in a row, no two crests within 0.25 s. IG 15 cues from 9 takes, YT 21 cues from 11 takes. Master -12.0 LUFS integrated, true peak -1.7 dBTP, AAC ~272-278 kb/s.
- YT pic/ovl stages encode in 130-frame chunks with retries (`yt.py chunked()`): the box ran out of commit headroom mid-render once (Errno 22 on the ffmpeg pipe).
- Gap floor (`qa.py` F): 50 ms windows over the whole export with cue windows removed: quietest 1 % = digital silence (the source's own gate), 5 % = -47.7 (IG) / -42.7 (YT) dBFS. No hiss band to denoise (the earlier fixed-profile test changed speech <= 0.07 dB, so it was not applied; afftdn never used).
- A/V sync: audio xcorr export vs base lag 0.00 ms (corr 0.995); picture frame k = base frame k (1026 = 1026); every visible joint spike sits on its EDL frame; lip sheets `work/qa/frames/lip_ig.jpg`, `lip_yt.jpg` (bilabial onsets: Because, me, boys, my x3, Britney, poster; re-made on the final exports).

## OPUS COLD READ + ONE FIX ROUND (2026-12-10)
- One fresh Opus subagent read both exported finals (frames, audio, qa logs) for DEFECTS only: 9 found. Fixed in source and both looks re-rendered, re-muxed, re-qa'd (ALL PASS), review rebuilt (qc_ba ALL PASS):
  1. IG frame 599 showed the raw wide for one frame: `events.add` rounded E10's start to 3 dp (19.967 > frame 599 = 19.96667). `add(..., exact=True)`.
  2. IG reword (E5) and ruin (E12) full-window scenes collided with the caption line (y1040): scenes zoomed 0.80 / shifted up (`render.py FSCENE`).
  3. YT bubbles (SPLIT panel) broke the 60 px side margins / bottom band: art zoom 1.0, 60 px up.
  4. YT closing caption wipe unfinished on the last frame: last chunk's wipe duration capped at the word's end + 0.3 s (frames 1016-1025 checked: REACT fully accent from 1022).
  5. Type under the 48 px floor: pointer tags, tour chip labels and the THE WORD kicker removed; name label = ONE line Anton 48 (IG: window top, YT: y204 clear of the hair); IG footer = HYPERFIXATED at 48 px.
  6. Review callouts: "Big captions" -> "Cyan captions, 2-4 words at a time"; "FACE ALONE: 1.2 S MAX" -> "BARE FOOTAGE: 2.1 S MAX" (measured, `ba.json` ours.facts).
  7. (advisor pass) YT ruin ink blot squeezed inside the 60 px margin (`art.py ruin`, full-bleed only).
  - Left as a kit-wide note: the review credit line sits in the kit's top margin (qc_ba tests side margins only).
- Re-render recipe after the fix round: IG `uv run build/render.py --look ig` (~12 min); YT delete the chunk `.ok` files in `work/yt/pic_parts/` and ALL of `work/yt/ovl_parts/`, then `--stage pic`, `--stage whip`, `--stage ovl` (the ovl stage depends on the whip output, so its chunks must always be redone).
- Tooling note: `uv run build/*.py` works (inline deps); the kit's `build_ba.py`/`qc_ba.py`/`sheet_ba.py` need `uv run --with numpy --with pillow --with opencv-python-headless python <script> <ba.json>`.
- Power loss (2026-12-10 ~01:00-01:57 PST, relayed by the Onyx Editor): the last render chain had finished at 00:45; after the outage `picture.final.mp4` decoded clean (1026 frames), the cache was byte-exact, and the delivered IG and review copies matched their sources by md5. The YT final was then re-muxed from that picture, qa ALL PASS, and re-copied. Nothing had to be redone.
- Cleanup: `work/cache/base_rgb24.raw` (25.5 GB) deleted at the end; regenerate it before any re-render.
