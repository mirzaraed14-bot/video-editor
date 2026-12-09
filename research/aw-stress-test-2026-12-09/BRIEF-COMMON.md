# Stress test vs Gemini: the brief every research session shares (AW hub, 9 Dec 2026)

**Affan, 9 Dec 2026 (typed in the AW hub chat, verbatim):**
"OK so I'm running a stress test basically right now with with neon which is Gemini's AI and with you opus So these are the three
sequences for different video ideas that it has given me based on my channel winners losers all that good stuff it has analyzed all
the things now what I want from you is that you analyze these and see if you can come up with better sequences than this which
technically make more sense and have more viral potential than these bits or if you fail to do so say to me that I have failed so
that we can just continue with these sequences and also with the third sequence the I show speed one you need to actually find the
actual moments because it has given me a summary not exact word for words like it has done with the first sequence and the second
sequence so if you find better topics tell me if you don't we are pretty much going to log these in and you're going to have to find
the actual word for word for the 3rd sequence and maybe we can double dabble a little bit more research into the 1st and 2nd sequence
just to make sure that we have everything on point with the with the bits that we are going to stitch for these shorts So let's see
what you cook Deploy three sessions for research and let's get to work and then report back into this main session once you're done"

The hub started one Opus research session per sequence:
- Heath × Caine → `research/aw-heath-caine-2026-12-09/`
- Rickman × Rowling → `research/aw-rickman-rowling-2026-12-09/`
- IShowSpeed Mandarin → `research/aw-speed-mandarin-2026-12-09/`

Gemini's sequence is in each folder as `GEMINI-SEQUENCE.md`.

## Your two jobs, in this order
1. **Verify Gemini's sequence line by line, word for word.** Every quote must be heard in a real, HD, on-camera YouTube source.
   For each cut, write down:
   - the exact URL (with video id), the channel, the upload date and the resolution;
   - the in and out timestamps;
   - the words **as heard**.

   Then give each cut one verdict:
   - **VERBATIM**: the words match.
   - **CLOSE**: give the real words.
   - **PARAPHRASED / STITCHED**: Gemini merged lines; give the real pieces.
   - **WRONG SPEAKER OR SOURCE**.
   - **NOT FOUND**: name every place you searched.

   Gemini writes confidently, so assume nothing. A quote that only shows up in an article or a quote site does not count.
   It must be heard from the speaker's own mouth, on camera.
2. **Try to beat it.** Look for a better sequence in the same lane, either a better telling of the same topic or a better topic for the
   same slot (see your own brief for the lane). It must make more sense and have more viral potential, and every line must come
   from verified sources. **If you can't beat it, say "I failed to beat Gemini on this one" in the first line,** then hand over
   Gemini's sequence fixed to the real words. Affan asked for that honesty: never dress up a weaker idea to win, and never hide a
   fault in Gemini's.

## Rules (all binding)
- **The SOP:** `presets/youtube-shorts/abundance-wisdom/SOP.md` (Affan, 9 Dec, 7 mandatory rules), checked through the SOP section that
  opens `presets/youtube-shorts/abundance-wisdom/PITCH-CHECKLIST.md`.
  - **Rule 1:** no single source video at 80 % or more of the dialogue, and 2 or more people speak on camera.
  - **Rule 3:** every spoken line comes from HD video of that speaker on camera.
  - **Rule 5:** 5 of every 7 Shorts are HP, MJ or IShowSpeed; the other 2 are test slots close to that audience.
  - **Rule 6:** a cold spoken hook, and the Short ends on the spoken payoff.
  - **Rule 7 (the format):** title, one-line premise, the exact HD YouTube link for every beat, and a timed cut-by-cut spoken
    sequence. No placeholders.
- **Max effort first:** do every item in `MAX-EFFORT-GATE.md`.
  - Instagram proof for every beat, in several phrasings.
  - Other tellings and other voices.
  - Variants compared.
  - Call the **advisor** tool (Fable) before you commit to a recommendation, and again on the final.
  - A cold read of the final.
  - If you have no advisor tool, say so in the report. Spawn no Fable agents.
  - The report opens with what was done.
- **Pick bar:** read `presets/youtube-shorts/abundance-wisdom/PITCH-CHECKLIST.md` (gate statement, facts, source quality, freshness, shape)
  and `VIRAL-BAR.md` (if it exists). A winner is 500K+ views.
  - Check AW's own uploads for repeats: `research/aw-mj-viral-2026-12-02/api/uploads.json` (294 uploads, as of 2 Dec) and
    `X:\Claude Projects\Abundance Wisdom\RESULTS.md`.
  - Check the in-flight jobs in `presets/youtube-shorts/abundance-wisdom/HUB.md` too.
- **Titles:** 5 words max, 21-40 characters (memory `feedback-shorts-titles-five-words`). Gemini's titles break this, so propose a
  compliant one. **Description:** 1-2 sentences written for this Short only, plus 3-5 hashtags, and no Fair Use text (SOP rule 4).
- **Numbers come from files only:** every view count, date or figure in your report is copied from a file you saved.
- **Plain words.** Never "STOP 1 / STOP 2": say "the raw cut" and "the full edit".

## The machine's shared limits (other sessions run at the same time)
- **YouTube Data API:** only `python -I research/deep-research-2026-11-14/yt_api.py <your-label> <endpoint> name=value ...`.
  - **Your cap is 25 searches** (the hub set 25 each on 9 Dec ~03:40 PKT; your label is registered in `yt_api.py`).
  - Never print the key, never paste it into chat, a URL, a note or git.
  - Never use the GTA 6 watcher's key.
  - HTTP 403 quotaExceeded means stop API calls for the day.
- **YouTube downloads (to hear the words):** only `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...`.
  - One section at a time, each 2:00 or less (`--download-sections "*m:ss-m:ss"`), HLS formats only, audio is enough for
    checking words.
  - Never use cookies, proxies, `--extractor-args`, captions/timedtext, comments, channel or playlist listings, ytsearch, or
    batches.
  - Never touch the yt-dlp or deno versions. Never kill a pace.sh.
  - On a bot page, 429, 403 or "try again later": stop YouTube, write `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED`
    (see the header of pace.sh), and tell the hub. Only the hub clears a flag. Exit 75 from pace.sh means a flag is already
    set: stop, and don't rewrite it.
- **Instagram:** only through Affan's signed-in Claude in Chrome, read-only, in your own tab.
  - Run `bash projects/_onyx-batch2-2026-10/pace.sh instagram` right before EVERY page load.
  - Never sign in or out, never type a password, never solve a CAPTCHA.
  - On a 429 or challenge, write `instagram.BLOCKED` and stop.
  - Method: `research/instagram-beat-mining/`, plus the memory `reference-instagram-reading-method`.
- **ASR:** one job at a time on this machine, under `projects/_onyx-batch2-2026-10/.locks/gpu.lock` (the pattern is in any
  `asr_run.sh` under `research/`). Never run large-v3 beside another session's large-v3. medium.en or small.en is fine for checking
  words.
- **Work in silence:** play no audio and no video (`ffmpeg -f null` only).
- **Research only:** no Premiere, no build, no export. Write only inside your own research folder.
- **Content rules:** censor drug and self-harm words. Flag any child on frame who isn't HP film cast. Make every time word
  ("today", "this week") true on the post date.

## What done looks like
In your folder:
- `README.md`, with a "▶ STATUS: resume here" block at the top, rewritten at each milestone.
- `VERIFY.md`, Gemini's cuts line by line, as in job 1.
- `VERDICT.md`, which opens with one of these two lines:
  - "Beat Gemini: <why, in one line>", followed by your sequence in SOP rule 7 format.
  - "I failed to beat Gemini on this one", followed by Gemini's sequence fixed to the real, verified words, in SOP rule 7 format.

  It also carries the gate statement table, a locked view prediction with the biggest failure named, and the max-effort
  statement.

Then report to the AW hub with SendMessage to `local_3ae3a4cf-7107-4cdf-a50e-e1b313072860`. Make the first line the verdict.
The hub gates it and relays it to Affan.
