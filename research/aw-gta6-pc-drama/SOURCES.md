# SOURCES: the pull plan (nothing pulled; YouTube blocked since 2 Dec 07:23)

**Rules for the build session:** only `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...`, 180 s apart, one stream at a
time, sections of 2 min or less, H.264 (`-f "bv*[vcodec^=avc1]+ba[ext=m4a]/b[vcodec^=avc1]"`), and stop at the first bot page / 429
/ 403. Never write a flag because pace.sh refused you. Media into `projects/<job>/src/` on X:, never C:. Work in silence
(`ffmpeg -f null`, no playback).
**Step 1 for each source = the listen:** pull the whole Short (≤ 60 s) or a 2 min section around the moment, transcribe with
WhisperX, read the words around the line, and only then fix the in/out. Every SEQ slot says UNHEARD until this step.

| # | for | creator / video | id | length | section to pull | why |
|---|---|---|---|---|---|---|
| 1 | SEQ-A b2, SEQ-B b2 | CarterPCs: "He got GTA 6 running on PC in under a week with Claude code" | 5fALfyX7tno | 0:27 | whole | the climbing bit |
| 2 | SEQ-A b4, SEQ-B b3 | Asmongold Clips: "Rockstar never stood a chance.." | krMCDmf-OtE | 3:37 | 0:00-2:00, then 2:00-3:37 | the verdict + "make no mistakes" moment |
| 3 | SEQ-A b2 swap | Asmongold Clips: "Rockstar is freaking out now.." | sAr0M87A6ZE | 2:34 | 0:00-2:00, then 2:00-2:34 | port-boot reaction |
| 4 | SEQ-A b3 SWAP ONLY (v2 beat 3 has no voice; pull only if the card alone is thin) | DarkViperAU: "GTA 6 Is On PC Already... And Rockstar Is Not Happy" | hpnq6Oh6DYE | long | 2 min around the takedown part (find it from the description's chapters first: API `videos` part=snippet, 1 unit) | takedown voice |
| 5 | SEQ-A b3 SWAP ONLY (as row 4) | LegacyKillaHD: "Rockstar Goes DEFCON 1, Shuts Down GTA 6 PC Ports..." | ZShXZhkRmKM | long | 2 min, the same way | takedown voice |
| 6 | SEQ-A b2 swap | JtheSlopFrog: "we are getting a GTA 6 PC port early" | aaXwi5P6GLQ | 2:03 | 0:00-2:00 | the "one piece missing" narration |
| 7 | SEQ-A b4 alt | Ben Esherick: "GTA 6 MULTIPLAYER 60FPS ON PC 😭" | gORC5EL-6q4 | 0:26 | whole | multiplayer reaction (never his "60FPS") |
| 8 | SEQ-B b4 | Dolan Darkest: "This Is An Absolute Disaster" | GytZyKUlKEc | 2:26 | 0:00-2:00 | the AI joke voice |
| 9 | SEQ-C b1 | Scales: "GTA 6 120 FPS. PC PORT?" | qOFHrI6QnaI | 0:22 | whole | the 120 FPS claim |
| 10 | SEQ-C b2 | Linus Tech Tips: "I Played GTA VI at 60 FPS" | f0KK_4AaqLQ | long | 2 min opening | Linus on camera |

**Not on YouTube, to locate before the build:**
- The 26 Nov two-player multiplayer clip from its ORIGINAL poster (the developer's own post, platform to confirm, 38 s; KeenGamer / Notebookcheck
  27 Nov describe it). Never a re-cut from a competitor's Short. If it can't be pulled, the build asks the hub.
- The public GitHub DMCA notice page (a screenshot of the hosted notice, project names blurred).
- Asmongold's own Twitch moments: the hub OK'd a Twitch route (2 Dec ~09:28: plain yt-dlp, no cookies, ≤2 min sections, 180 s
  apart, never sub-only, stop at the first error). Listed: 10 public VODs of 7.5-8.7 h, 260 clips (none of these moments), 0
  highlights (`twitch/`). Not needed if YouTube clears: Asmongold Clips is his own channel. If YouTube stays blocked, the build
  finds the timestamp first (e.g. from a later source) and pulls at most 1-3 sections.

**Quality gate at pull (PITCH-CHECKLIST § 2):** ffprobe ≥ 720p (1080p wanted), frames at every beat window, the Prince ABC anchor
test on the faces (Asmongold, CarterPCs), LUFS + noise floor per beat, no music under the voice, no minors, the first-party
upload (not a competitor's re-cut).
