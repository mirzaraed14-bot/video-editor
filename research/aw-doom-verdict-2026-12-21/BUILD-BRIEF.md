# BUILD BRIEF: raw cut in Premiere, "YouTubers DESTROY Avengers Doomsday" (22 Dec 2026)

## Affan's go (typed in the research session, 22 Dec, verbatim)
- On the harder sequence: "approved start the build", then "raw build in premiere".
- His note that shaped it: "I wanted to hit hard like let it be offensive so that you know the comment section is A complete war zone".
He approved the nine rows in `BRIEF.md` section 1, in that order, plus the title. Exact words, links and times are there; pull windows are in section 7, flags in section 8.

## What to build
A RAW CUT only, as a NEW sequence "YouTubers DESTROY Avengers Doomsday - raw cut" in the project he has open in Premiere (find out which; recent raw cuts went into ABW12). 1080x1920, 60 fps, about 54 s. Job folder: `projects/youtubers-destroy-doomsday/` with a RUN.md ("STATUS: resume here" on top).
Framing only: the speaker large and centred, one static crop per camera shot. No tracking, zooms, captions, labels, graphics, music, grade or face upscale.
Same method as `projects/doomsday-cast-thor/` (RUN.md, `analysis/fork_kit.py`, `premiere/`): fork that kit.

## Order of work
1. Read `presets/youtube-shorts/abundance-wisdom/SESSION-START.md` and `SOP.md`, this file, `BRIEF.md`, and the raw-cut part of the Thor RUN.md.
2. Set up the job folder, kit and row table (needs no clips).
3. **Clips.** YouTube refuses this PC: `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED` exists. While it exists, run no yt-dlp on YouTube. Never write, clear or edit that flag; never use cookies, proxies, a sign-in, CAPTCHA solving or client switching. The AW hub tests YouTube (next test 22 Dec 07:00) and clears the flag itself.
   - Meanwhile, a short look (one pass, no more) for the same moments posted by the same channels elsewhere (their Facebook, TikTok, X, Dailymotion), plain yt-dlp, no login. Use one only if it is the same line, on camera, 720p or better, with no added captions.
   - Then wait with ONE background command that ends when the flag file is gone, and end the turn. Don't poll by hand.
   - When it is gone: every pull goes through `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...`, one at a time, best H.264-friendly quality, only the windows in section 7. A 429 or bot page: stop all pulls and report it.
4. **Hear every line.** All words in the BRIEF come from auto-transcripts. Transcribe each pulled window (`gpu.lock` / `lanes/chat-only/gpuq.sh`, never a second large-v3), compare word for word, read 20 s either side for meaning, find hidden swears, and look at full-size frames of each span.
   - Trims and small word corrections: apply and list them.
   - Row 3: check what Greg's "this" points at. If it is not the film or Downey's part in it, use the row 3 swap.
   - Row 7: if his stumble sounds broken or the total passes 55 s, drop row 7.
   - Any other line that is wrong, off camera or soft: use the swap listed for that row in `BRIEF.md` and say so. No swap listed or it fails too: stop and report before placing.
   - Never cut a line so that it says something the speaker did not mean.
5. **Sound.** Beep the swear in row 6 and any other you hear. Leave "masturbatory" audible. Static level per source, matched between speakers.
6. **Place it** under `premiere.lock`, new bin and new sequence only. Never save or export his project, never move his playhead, never write to a sequence he is in, restore his active sequence. Read the timeline back and compare it with the row table: words, in/out, length, no black or stray frames at the edges.
7. Stop. No full edit until he sends his direction.

## Frame facts already checked (YouTube preview pictures, one per 5-10 s)
- Kermode (rows 4, 8): split screen with Mayo; crop to the right half, Kermode only.
- RedLetterMedia (row 7): the bearded man in the black shirt, solo shot.
- Snarky Jay: logo bottom left; row 9 must end before her tour graphic (up by 30:50).
- Greg is small in frame: report how soft the crop is.

## Working rules
Silence: never play sound; ffmpeg/ffprobe only; mute and pause every web page, close media tabs. No videos on C:. No commits. Touch only your job folder (plus the new Premiere bin and sequence). Other sessions are rendering: take the locks, wait your turn. Plain words to Affan; every reply starts with "Affan,".

## Report
Sequence name and project, length, the rows as laid with source times, every difference from the approved text, share of talk per source, sound level per row, soft pictures, and anything not checked.
