---
name: feedback-never-ask-to-lift-blocks
description: "Never ask Affan to \"lift\"/\"clear\" a YouTube or Instagram block; the system handles blocks itself and work never stops at zero"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4f6ff510-e01c-4ae4-a5c4-8388b194173e
  modified: 2026-12-08T08:22:50.762Z
---

Affan, 2026-12-08, after outreach drafted ZERO cold emails on 12-07 because `frames` refused to run while `youtube.BLOCKED` existed:
"you have to figure this out ... we wasted our whole damn day ... when will I say not to lift the block ... I don't even know what
these YouTube blocks are ... You've made this up yourself".

**Why:** he never owned the block flags. The original lock.sh design (2026-10-14) said the MAIN SESSION removes the flag after one
spaced probe answers normally. Over time sessions turned that into "Affan probes, Affan says clear it", which made him a bottleneck
for a mechanism he doesn't know, and a stuck flag silently killed a whole day of outreach.

**How to apply:**
- Never ask Affan to lift, clear or probe a block. Never write "needs your clear it" in a report.
- **When a flag appears:**
  - **YouTube, since 22 Dec 2026: the Windows task "YouTube block check" does it** (`X:\ClaudeData\maintenance\youtube-auto-probe.sh`,
    hourly, asks YouTube once when the last check is 110+ min old, renames the flag to `.cleared-<date>` on a clean answer; log in
    `X:\ClaudeData\maintenance\logs\youtube-probe\`). He asked for it: "run a probe in the command terminal whatever by itself". No session writes its own timed probe any more.
  - Sessions with pulls waiting run `bash /x/ClaudeData/maintenance/youtube-wait.sh` in the background and carry on with everything else.
  - Instagram: the hub still runs one spaced probe itself after about an hour and renames the flag on a normal answer.
  - If a safety check refuses the clear, say so once, plainly, as a permission question.
  - **Ask it AT ONCE (17 Dec 2026):** the 17 Dec 00:23 flag sat ~17 h with the hub's probe refused and three builds piling up behind it. Affan: "it's been more than 12 hours and you're still giving me excuses ... I want the bits inside of Premiere Pro". His plain go ("do your job") let the probe run, and it passed first try. So: if the hub's probe is refused, put the permission question to him in the very next reply, never wait for a build to ask.
- **A block never stops a run at zero.** Do every step that doesn't need the blocked platform.
  - The outreach `frames` check reads i.ytimg.com thumbnails, not the video player.
  - DONE 12-08 on his "yes make the change": `yt_api_screen.py frames` no longer stops on the yt-dlp flag, only on 3 refusals
    from i.ytimg.com. The daily task's SKILL.md step 3 says the same.
- Related: [[feedback-criteria-have-holes]] (API out = keep going in Chrome), [[feedback-build-dont-block-on-questions]].
- **No sign-in, his decision (15 Dec 2026):** he asked whether signing in could end the blocks for good. Told him yt-dlp with cookies ties automated downloads to a Google account (ban risk; his main account owns his channels) and a spare account would be the only option. His answer: "Keep it". So: no cookies, no sign-in, no spare account for yt-dlp. Don't re-offer unless he raises it.
