# BUILD BRIEF: "Bomb Dog's Last Pup Cup 💔" (AW Short, raw cut only)

Written 14 Dec 2026 ~20:20 PKT by the research session (aw-dog14). Self-contained: build from THIS file.
Background only (not needed to build): `research/aw-dog-2026-12-14/BRIEF.md` (the pitch), `NOTES.md`, `transcripts/`.

## Affan's go (14 Dec 2026, his words)
- ~20:00 PKT, on the pitch: "at the end can we add a video where someone is saying dorka passsed away december 11 2026 or if not
  atleast some text at the end". No video where anyone says it exists, so row 9 is the end text.
- ~20:15 PKT: "build it in premire".

## Rules for this build
- **Read first:** `presets/youtube-shorts/abundance-wisdom/SESSION-START.md`, `SOP.md`, PLAYBOOK § 0 (sequencing). Quote the
  cost first.
- **Job folder:** `projects/dorka-last-pup-cup/`, with `raw/` and a `RUN.md` that has a "▶ STATUS: resume here" block.
- **Premiere:**
  - Take `projects/_onyx-batch2-2026-10/.locks/premiere.lock` for every Premiere window.
  - Build a NEW sequence, 1080x1920, named "Dorka last Pup Cup - raw cut", in his open AW project (check which one is open).
  - Never save his project. Never export. Never move his playhead in his own sequences, and never write to a sequence he is
    working in.
- **Silence:** never play anything out loud. Check with ffmpeg / earshot only. Mute every browser page with media on load.
- **Stop at the raw cut** and report to the session that started you. No captions, grade, Topaz, head lock, SFX, music or CTA in
  this pass. Labels go in as sequence markers. **Exception:** the end text (row 9) goes in as a real layer, because Affan asked
  for it.
- **Never touch** HUB.md, LESSONS.md, RESULTS.md, CLAIMS or memory: the hub writes those.

## Downloads (YouTube was cleared 14 Dec 13:40 UTC by the hub; same rules)
- Every call goes through `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...` (180 s FIFO). One stream at a time,
  short section pulls (`--download-sections`).
- **NO captions:** never `--write-subs` / `--write-auto-subs`.
- Only HLS formats work right now (a deno n-challenge warning).
- **Stop at the first bot page, 429 or 403**, write `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED` (date, session, what
  you saw), and report.
- **pw8AGnc1ulk is auto-dubbed.** Run `-F` first and take the ORIGINAL English audio track, never a dub. Check the pulled audio's
  language/track title with ffprobe.

| Key | Video | Pull | Why |
|---|---|---|---|
| `lastday` | [pw8AGnc1ulk](https://www.youtube.com/watch?v=pw8AGnc1ulk) "A big piece of my heart went with her 💔" (Dorka and Monte, 14 Dec 2026, 2:58, hd1080) | 00:00–01:20 and 01:40–02:58 (two pulls) | rows 1, 2, 6, 7, 8, 9 + same-day cutaways |
| `dodo` | [6AxeLmhfDK0](https://www.youtube.com/watch?v=6AxeLmhfDK0) The Dodo, "German Shepherd Bomb Detection Dog Misses Her Job After Retirement" (2021, 3:39, hd1080) | 00:15–01:10 | rows 3, 4 |
| `tumor` | [xfP-gNw7i48](https://www.youtube.com/watch?v=xfP-gNw7i48) "Dorka had a tumor 🥲" (Dorka and Monte, 6 Sep 2025, 0:33, hd1080) | whole video | row 5 + its bed cutaway |

Then the PLAYBOOK § 0 line: lossless audio per source → `transcribe.sh` (WhisperX) **under
`projects/_onyx-batch2-2026-10/.locks/gpu.lock`**, never two large-v3 runs at once. Measure every edge (10–20 ms RMS) before
cutting. The times below are YouTube-caption word starts, NOT measured: a word ends where the next one starts.

## THE SEQUENCE (approved). All times are SOURCE times; re-measure every edge.
Speaker: him (the owner of @dorka_bel). **Never put his name or "handler" on screen**: he never states his name or job in
anything read.

| # | Words | Sound from | Picture | Notes |
|---|---|---|---|---|
| 1 | "This is going to be one of the hardest videos I've ever made. … We're about to get our last Pup Cup together." | lastday 0.26 → 2.70, then 3.98 → 6.25 (cut "I got Dorka back.") | His face to the joint. **V2 cutaway (muted) from the joint:** Dorka lying in the back seat on her red blanket (lastday, any clean moment in 0–50 s) | Hook: the first frame is inside "This". No label, no text on it |
| 2 | "Turns out she has multiple forms of cancer that have spread throughout her body … and there's nothing more they can do about it. And so they let me take her out for the last hour or so." | lastday 6.46 → 7.45, 8.55 → 12.30, 16.94 → 18.55, 20.50 → ~24.40 (out after "or so."; "hour" starts 23.82) | His face for "Turns out she has multiple forms of cancer" (~3.5 s; the cut inside "has … multiple" is a same-camera jump, flag it for head lock). **V2 cutaway (muted)** from about "spread": he lifts her out of the car (lastday ~53 s), then her walking on the road (lastday ~60 s) under "the last hour or so" | Marker: label "@dorka_bel" from here on. Cuts out the organ list and "bleeding out internally" on purpose |
| 3 | "I got paired up with Dorka because nobody else wanted her. They thought that she was frail and timid, which is ironic, because she has the best nose out of all the dogs." | dodo ~0:24.0 → ~0:33.3 (The Dodo's subtitles show the line from 24.5 s to 32.5 s; the clip before it ends "…certified bomb detection dog"; cut out before "We went to work") | The Dodo's picture: his old phone clips (him in a tan shirt with a holster playing with young Dorka, a selfie in uniform with her, training boxes). They are vertical clips with blue bars at the sides and The Dodo's subtitles in the picture, about y880–960 of 1080, running wider than the clip. **Default crop:** the phone clip ABOVE the subtitle line (softer, reads as old phone video). Check it at native size | Marker: label "How they met · Afghanistan" + a small "The Dodo" credit. **Check and report:** does The Dodo's music run under his voice here? Keep it as it is in this pass |
| 4 | "A few years later she retired and I put in to adopt her." | dodo ~0:39.6 → ~0:43.6 (in after "…we were always together", out before "I brought her home") | The Dodo picture (Dorka at home, him on the couch with her), same crop | |
| 5 | "Dorka just had a vet visit, and unfortunately we got some not so good news. But on the bright side, she is getting a pup cup." | tumor 0.08 → 7.10 (out before "Has a potentially…" at 7.36) | Him with Dorka and a Pup Cup in the car (1080p, no subtitles in the picture). **V2 cutaway (muted)** under "unfortunately we got some not so good news": him in bed with Dorka (tumor ~22–29 s). Back on the Pup Cup for "But on the bright side" | Marker: label "Sep 2025 · a tumour" |
| 6 | "Can I just get two Pup Cups? Cuz it's her last Pup Cup. I know. It's okay. This is our last car ride together. This is our last time together." | lastday 39.58 → ~48.30 (out after "together." at 47.90; the next word is unknown, measure) | Him at the drive-thru. **V2 cutaway (muted)** under "Cuz it's her last Pup Cup. I know. It's okay.": Dorka with the Pup Cup on the grass (lastday ~60–75 s). Back on him for "This is our last car ride together…" | Marker: label "Her last Pup Cup". The barista's line (38.30–39.18) stays OUT |
| 7 | "I love you. I'm sorry." | lastday 112.00 → 113.60 | Same: the grass at sunset, he hugs her | |
| 8 | "Dorka, tell everybody bye. … Look at that pretty face. … Oh, we love you so much." | lastday 163.75 → 166.10, 168.13 → 169.80, 173.19 → 175.00 (pieces 2 and 3 keep ~0.5 s of the silence before them) | Same: the car, then Dorka's close-up (lastday ~170–177 s) | The last spoken word is "much." |
| 9 | (no words) | lastday 175.00 → ~177.4 (picture AND its own sound, whatever it is) | Dorka's close-up to the end of his video. **Check the last frames frame by frame for an end card or promo frame and stop before it** | **END TEXT, a real layer on V3 (Affan's ask):** "Dorka passed away on December 11, 2026 💔". White, centred, in the low band (top ~y1260–1400), soft shadow, a short fade-in as "much." ends, held to the last frame. Render it as a transparent PNG/ProRes 4444 (PIL; this ffmpeg has no drawtext) so it stays movable. If the 💔 glyph won't render, use a font with colour emoji or leave the emoji off and say so |

**Target length:** about 54 s (4.7 + 10.25 + 9.3 + 4.0 + 7.0 + 8.72 + 1.6 + 5.83 + 2.4).

## Checks before you report
- **Rule 1 readback:** `source_share.py` on the read-back. Expected dialogue split about 60 / 26 / 14 % (lastday / dodo / tumor).
  No source at 80 %+.
- **The pulled audio is his ORIGINAL English voice** on every lastday row (no AI dub).
- **Music under his voice:** measure it on lastday and dodo (earshot `describe` / spectral check, silently). Report it; don't
  strip it in this pass.
- **Edges:** no clipped first or last words, no breaths cut mid-way, no stray word from the next line. Re-transcribe the
  read-back audio and compare it with the table's words.
- **Pictures, at native size:** the Dodo crop (sharpness, no subtitle fragments), every cutaway's first and last frame inside one
  shot, no 1-frame flashes at cuts, no promo/end-card frame in row 9.
- **Loudness:** level the three sources' voices to match (voice-first) and report the LUFS per source.
- **Nothing graphic:** the bandage on her leg is fine; flag anything else.
- **Report:** the sequence name, its length, the read-back table, the rule 1 shares, the music finding, and anything that differs
  from this table.
