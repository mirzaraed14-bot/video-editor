# BUILD BRIEF: "Movie Ginny Wasn't Her Fault", AW Short, STOP 1 (raw sequence in Affan's Premiere)

Approved by Affan directly in session aw-hp-day2 on 27 Nov 2026. His words, after the v2 sequence: "build raw in premiere" (before that, on v1: "might be good but need one more bit 22sec is too short").
Gates still open (told to him): no Instagram pass, no final Fable advisor call, no cold read; the locked prediction is 70K (below the 150K bar). He chose to build anyway.

- **Job folder:** `projects/bonnie-ginny-not-her-fault/` (new).
- **Research (read-only for the build):** `research/aw-hp-2026-11-26/`. The sequence is `PITCH-bonnie.md` § **v2** (the last table).
- **Method to copy:** `projects/radcliffe-cant-watch-himself/` (RUN.md § STOP 1, `premiere/`), which copies `projects/mj-fired-his-father/premiere/`: mezzanines, plan.json, create/place/readback, `premiere.lock`, `quietgate.py`, his active sequence and playhead restored by id.

## The cut (6 beats, ~34 s). One source: Inside of You with Michael Rosenbaum, `KqOW45wD2a8` (29 Aug 2023)
Times are episode seconds. On disk: `research/aw-hp-2026-11-26/src/KqOW45wD2a8_inyo_bonnie_3050.mp4` = episode 1850-1970 (file time = episode − 1850). Word edges: `research/aw-hp-2026-11-26/transcript/bonnie3050.words.json` (a list of `[start, end, word]`).

| # | Words (verbatim) | Episode span | Picture |
|---|---|---|---|
| 1 hook | "Maybe my anxiety was about, like, oh, I'm going to be seen as, like, badly portraying this character…" | 1898.14-1903.78 | Bonnie. **Host cutaway ~1903.4-1906**: cover it with a Ginny film shot |
| 2 | "…rather than later realizing, well, I wasn't really given the opportunity to do that. So it wasn't really my… fault, exactly." (close the 0.9 s gap before "fault") | 1903.98-1911.29 | Bonnie; **host cutaway ~1910.7-1912** → Ginny film shot |
| 3 | "Did you have conversations with the producers about it?" | 1878.15-1880.23 | **the host, on camera, ON PURPOSE** (the second voice). Label him |
| 4 | "I mean, not really. … There was just no room for much change in those scripts. … There was a million executives, like, going through them all." | 1880.99-1881.91 + 1883.13-1885.87 + 1887.01-1890.71 (drop "I just don't think you", "Do you know what I mean? It's like" and the 1 s gap after "like") | Bonnie (checked on camera ~1881.5-1890.7, `research/aw-hp-2026-11-26/proof/sheet_bonnie_extra.png`) |
| 5 payoff | "When fans do share that kind of disappointment, they do it in a way that's like: we know it wasn't you, we just wanted more of you." | 1912.33-1921.75 | Bonnie, then **host cutaway ~1919.6-1922** → Ginny film shot |
| 6 END | "That's the same with every character. I mean, if only they could have been five-hour-long movies." (close the 1.2 s gap before "movies") | 1922.57-1927.22 | Bonnie (on camera 1922.5-1927.2); hard cut on "movies" |

- **Edges:** WhisperX medium.en + wav2vec2. Re-measure each joint on the waveform and its energy, never by listening (silence rule). No clipped first or last phoneme. Re-check every host-cutaway boundary at 5 fps (`proof/sheet_bonnie_cuts.png` is the 5 fps read of 1903-1922).
- **Placeholder labels on V3** (MJ method): "BONNIE WRIGHT · GINNY WEASLEY" (beat 1), "MICHAEL ROSENBAUM · INSIDE OF YOU" (beat 3).
- **Title (5 words):** "Movie Ginny Wasn't Her Fault".
- **Censor:** none expected (no drug, self-harm or suicide words in these spans).

## Quality: every source span checked at FULL SIZE before it goes in
1. **The podcast (all beats).** On disk: H.264 1920x1072 (avc1). Re-fetch 1872-1932 as the best stream (VP9/AV1 1080p, or higher if the upload has it), through `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...`, one at a time, into a NEW empty dir, `-f "bv*[height<=2160]+ba[ext=m4a]/b"`, a section of 2 min or less. Compare the same frame from both files on a face crop (eye + Laplacian variance / blocking), keep the winner, note it in RUN.md with the proof image. Note the 1072-line height: pad or scale cleanly, no stretched aspect.
2. **Ginny film shots (3 covers, ~2-3 s each).** Nothing on disk. Find an OFFICIAL or real-4K/clean-1080p scene upload with close-ups of Ginny (Half-Blood Prince first; Deathly Hallows is fine). Film cast as teens is OK (the HP film-cast ruling). Check it is not an upscale (no halos, no plastic skin). One or two fetches, as in item 1. Prefer shots where Ginny is silent or the film audio is muted under Bonnie's voice.
3. **Mezzanines exactly as the MJ method** (`make_mezz.py`: H.264 crf 12 + PCM 48 kHz, CFR at the sequence's rate, a source-frame boundary), so Premiere never meets a yt-dlp file.
4. **Framing:** 9:16 face-centred, one static Motion per clip (YuNet centres), as in the MJ STOP 1. Report the blow-up factor per clip. **Lanczos only. NO Topaz / Iris / Higgsfield on any real face.** If a clip looks soft at full size after the best stream, say so with the image; do not "fix" it with AI.
5. **Audio:** one source, so one level: static gain plus a look-ahead limiter, as in the MJ method. Never dynamic loudnorm. Film covers play muted (her voice runs under them).

## Safety and limits (from the hub's rules; all still in force)
- **Premiere:** only inside `projects/_onyx-batch2-2026-10/.locks/premiere.lock`, after `quietgate.py` says he is idle; a NEW sequence only in ABW11 (a clone of "Sequence 02"; name "Movie Ginny Wasn't Her Fault - raw cut"); restore his active sequence and playhead by id and compare before and after; **no save, no export, no playback**; never move his playhead.
- **Silence:** never play audio or video; ffmpeg `-f null` only.
- **Downloads:** pace.sh only; never cookies, proxies, `--extractor-args`, captions/timedtext, `ytsearch` or batches. A bot page, 429 or 403 means stop, write the flag in `projects/_onyx-batch2-2026-10/.locks/`, and tell the hub. Never remove another session's lock.
- **YouTube searches** (only if you need one for the film shot): `python -I research/deep-research-2026-11-14/yt_api.py hp-short search ...`; never print or copy the key.
- **GPU:** one ASR job at a time under `.asr-lock` / `gpu.lock`, never a parallel large-v3.
- **Files:** media on X:.
- **Hub files:** do not edit `HUB.md`, `LESSONS.md`, `RESULTS.md`, `IDEAS.md`, `RESULTS-TRACKER.md` or memory; the hub merges.
- **Stop point:** **STOP after the sequence is placed and READ BACK (PASS).** No STOP 2 work (captions, SFX, grade, head lock, CTA) before his OK.

## Report (RUN.md ▶ STATUS + the final message)
The sequence name and id, the clip count and the runtime; the quality table (stream kept per span, blow-up factor, proof images); what was NOT checked (no listening); the downloads used; the weekly meter.
