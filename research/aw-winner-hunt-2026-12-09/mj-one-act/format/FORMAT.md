# Peers' MJ one-act Shorts: what FORMAT are they? (9 Dec 2026, hp-speed session, for the hub)

**Answer: all 35 are 3D animation, by one mid-video frame each plus both channels' own descriptions. Real footage: n = 0 on these two channels.**

| Format | Chris Story, 1 Sep-29 Nov | Wholesome Wendy, Jul-Oct (see dates below) |
|---|---|---|
| 3D animation | **16/22 hit** (73 %) | **13/13 hit** |
| Real footage | 0 Shorts | 0 Shorts |
| Stills + voice-over | 0 Shorts | 0 Shorts |

The two windows differ, so the two rates are not pooled.

**Wendy's dates:** 12 of the 13 were posted Jul-Sep and 1 on 23 Oct. **None was posted in Nov.** So "13/13, Jul-28 Nov" is a Jul-Oct result, not a current one. TEARDOWN.md line 356 has Wendy's whole-channel rate falling from 82 % to 19 % in Nov.

So the 73 % and the 13/13 were measured on a **3D-animation format**. Neither channel tried the real-footage one-act Short.

## Two readings on file, for the hub to weigh against each other
**1. "The format is different, so the rate may not transfer."** That is this file's finding.

**2. "Packaging didn't matter, the story did"** (`../../teardown/PEERS.md` § 2, lines 52-61). Where Chris Story (3D) and AW (real footage) told a similar story, views were alike. These are the only same-story, cross-format pairs on file:

| Story | Chris Story (3D) | AW (real footage) |
|---|---|---|
| "saw him again" (the biopic) | IShowSpeed Saw MJ Again: 192K | Siblings Saw Him AGAIN: 218K; Son Saw His Dad AGAIN: 573K |
| the best dad | Michael Was the Best Dad, 28 Aug: 936K | Became The BEST Dad, 16 Nov: 647K |
| birthday | Gave Her a Birthday Party, Aug: 265K; Birthday Surprise, Jun: 8.66M | BANNED His Own Birthdays: 6.06M; HATED His Own Birthday: 144K |
| Neverland | Why Michael Created Neverland, Aug: 159K | Built Neverland, 8 Dec: 65K (young) |

Caveats on reading 2:
- The pairs share a theme, not the same act.
- They are few, and most of them are under 500K.
- None of them is a kind act for a fan, stranger or animal.

**Real-footage single-scene MJ Shorts do exist in our saved files, but they give no rate.** They come from view-sorted searches, so they are survivors only. Examples:
- Film Cafe's Tucker Shorts: `dRmxJUFswls` 4,898,708; `dXPm4ezRurw` 747,916; `4B7c17u__S0` 620,939.
- SLY: `-uafjYJHfFo` 38,423,864 and `WY2Gnd9qGH4` 8,620,166.
- Pocket Otter Jazz: `y7z1VbQoxH8` 1,527,440.
- RapMarathon: `23QeT0xEeAQ` 65,782,798.

Files: `../api/v_*.json` and `../scenes/api/v04_checks.json`. The nearest real-footage RATES on file:
- MJ channels without the one-act frame: **21 %** (`PEERS.md` line 124);
- AW's MJ Shorts: **24 %**, 7/29 (`../../CALIBRATION.md` § Peers).

Neither is a one-act rate.

## The channels say it themselves (channel descriptions, `aw-theory-book-2026-12-05/api/*/channel.json`, pulled 5 Dec)
- **Chris Story:** "stories are inspired by real events and brought to life through original 3D animation", and "Disclaimer: all videos are dramatized for entertainment."
- **Wholesome Wendy:** "The Most Wholesome Animations On The Internet."
- **Both were created three days apart:** Chris Story on 24 Apr 2025, Wendy on 27 Apr 2025.

## Watermarks: are the two channels independent?
- Chris Story's frames carry other brand names, read by eye from 480 px auto-frames (`watermarks.jpg`):
  - **"PIXIE'S GARDEN"** on 7 of its first 10 (Sep), with 3 not readable;
  - **"WHOLESOME PIXIE"** on all 12 from 10 Oct onward.
- Wendy's frames carry **"WHOLESOME WENDY"**.
- **Plainest reading:** the "Pixie" names are Chris Story's own earlier channel names or brand. Neither name is in our cache.
- **Other reading:** the matching "Wholesome ___" names, the same 3D look and caption style, and creation dates 3 days apart suggest one studio, or one playbook. Then Wendy is weaker support than an independent channel.
- **Against one owner:** the contact e-mail domains in the two channel descriptions do NOT match (compared by script).
- **Not proven either way.**

## How this was done, and what was NOT done
- **Ids:** Chris Story's 22 come from `../../teardown/work/peers_tables.md` § 8, mapped to ids through `teardown/work/peers/chrisstory_sep_dec.tsv` (`ids.json`).
- **Wendy's 13 were rebuilt by me.** I found no file that lists them. From `aw-theory-book-2026-12-05/tables/wendy.tsv` (pulled 5 Dec), 1 Jul-28 Nov, I took the 12 titles that name Michael, plus "The Story Behind Neverland" = 13, all 500K+.
  - Left out: "He Moonwalked At a Funeral" (10.65M; unclear whether it is MJ) and "The Brave Hero Of Paris" (a balcony rescue in Paris, not MJ).
  - If the hub's 13 differ, the format answer does not change: all 15 frames are 3D.
- **Descriptions and views** came from free `videos` calls at 17:26:33 PKT, 9 Dec (`yt_api_log.jsonl`; `v_cs22.json`, `v_wendy15.json`).
  - Every description is just the title plus "#shorts", or empty.
  - The API's `containsSyntheticMedia` flag came back empty for all 37.
- **Frames:** YouTube's static mid-video auto-frame (`hq2.jpg`, about 50 % in) for each of the 37.
  - Fetched as a curl batch inside ONE pace.sh youtube slot, 1.5 s apart, not yt-dlp.
  - All 37 returned HTTP 200, with no block and no flag (`fetch.log`, `tools/fetch_frames.sh`).
  - Contact sheets: `sheet_1.jpg`-`sheet_4.jpg`.
- **NOT done:**
  - **Only one frame per Short.** A Short could still cut in a real photo or clip elsewhere, for example at the end.
    - "Funniest Pajama Photo" or "Met The Real Queen" may reveal a real photo.
    - A Replanted-Flowers commenter says "the photo is Ai".
    - So the exact tag is "3D animation at its midpoint". A real-photo ending, if any, is unchecked.
  - No video was pulled, watched or heard.
  - Instagram was not checked.
- **Hit** = 500K+ views as read at 17:26 PKT on 9 Dec.

## What it means for the hunt (for the hub to weigh)
- The one-act cell's high rate was measured on 3D animation, which AW's SOP can't make: there is no on-camera speaker and no HD source video.
- A real-footage one-act Short on AW would be a **first test with no measured one-act rate behind it**. Reading 2 says the story may carry across formats; this file says nobody has measured that for kind acts.
- The Fiddes A1 lead stays benched on this evidence: real footage did not "win", because it was never in the measured cell.

## Full table
| # | Channel | Posted | Id | Title | Views 9 Dec | Hit (500K+) | Format (one frame at ~50 %) | Watermark in frame |
|---|---|---|---|---|---|---|---|---|
| C01 | Chris Story | 2026-09-05 | `BtuYydbVwrk` | Michael Jackson Protected the Fan 😱 | 7,688,266 | hit | 3D animation | Pixie's Garden |
| C02 | Chris Story | 2026-09-08 | `F_4jTzyLzZw` | Michael Went Back to School 😳❤️ | 1,692,292 | hit | 3D animation | not readable |
| C03 | Chris Story | 2026-09-10 | `r8I4uaV8ELA` | Michael Jackson’s Secret Diving Lesson 🤫 | 4,113,442 | hit | 3D animation | not readable |
| C04 | Chris Story | 2026-09-16 | `e9n4v_S8Blc` | Why Michael Called Him Backstage 🎩 | 584,805 | hit | 3D animation | Pixie's Garden |
| C05 | Chris Story | 2026-09-18 | `qtBmH1YljmY` | Michael Jackson Remembered My Dream ❤️ | 1,434,320 | hit | 3D animation | Pixie's Garden |
| C06 | Chris Story | 2026-09-21 | `_OKhuy1gSiQ` | Michael Jackson Helped Me Save My Sister 🔥❤️ | 2,364,144 | hit | 3D animation | not readable |
| C07 | Chris Story | 2026-09-22 | `lGvjHY6N7xs` | Michael Jackson Closed a McDonald’s 😱 | 6,108,662 | hit | 3D animation | Pixie's Garden |
| C08 | Chris Story | 2026-09-23 | `-gKSy4IPELc` | Michael Jackson’s Secret Riding Lesson 🤫🐎 | 945,348 | hit | 3D animation | Pixie's Garden |
| C09 | Chris Story | 2026-09-25 | `ypAgGgqwC0Q` | Michael Replanted Every Crushed Flower 🌷 | 6,632,602 | hit | 3D animation | Pixie's Garden |
| C10 | Chris Story | 2026-09-26 | `hg6ju0UvdPU` | Michael Taught Him How To Dance 🕺❤️ | 308,904 | miss | 3D animation | Pixie's Garden |
| C11 | Chris Story | 2026-10-10 | `t5ecvg-i0Xg` | Michael Jackson’s Kindest Secret 🕊️❤️ | 2,503,633 | hit | 3D animation | Wholesome Pixie |
| C12 | Chris Story | 2026-10-21 | `PkpUYfQ0crA` | Michael Jackson Outside The Window 😨 | 129,618 | miss | 3D animation | Wholesome Pixie |
| C13 | Chris Story | 2026-10-24 | `sJkIHXsacAs` | Michael Jackson Saved Six Cats 🐈❤️ | 1,343,217 | hit | 3D animation | Wholesome Pixie |
| C14 | Chris Story | 2026-10-26 | `G0YVUhMjJzw` | I Ran Onstage To Hug Michael Jackson ❤️ | 79,504 | miss | 3D animation | Wholesome Pixie |
| C15 | Chris Story | 2026-10-31 | `6qE8AlnYIqI` | Michael Jackson Saved 20,000 Fans ❤️ | 4,959,010 | hit | 3D animation | Wholesome Pixie |
| C16 | Chris Story | 2026-11-01 | `9-xsA7xchrY` | Why Michael Jackson Closed The Toy Store 🧸🤔 | 1,933,948 | hit | 3D animation | Wholesome Pixie |
| C17 | Chris Story | 2026-11-14 | `NBujyiMqiTY` | Why Michael Jackson Removed The Front Row 🤔🎤 | 3,197,056 | hit | 3D animation | Wholesome Pixie |
| C18 | Chris Story | 2026-11-15 | `QxqnqOrlV4c` | Michael Jackson’s Favorite Fan ❤️🎤 | 90,692 | miss | 3D animation | Wholesome Pixie |
| C19 | Chris Story | 2026-11-16 | `hm-356GH-As` | Michael Jackson Saved A Drowning Boy 🎂❤️ | 157,607 | miss | 3D animation | Wholesome Pixie |
| C20 | Chris Story | 2026-11-17 | `Jrj9MgPg9jM` | Michael Jackson Met The Real Queen 👑🎤 | 2,843,772 | hit | 3D animation | Wholesome Pixie |
| C21 | Chris Story | 2026-11-18 | `3gyPUDUrJSQ` | Michael Jackson’s Funniest Pajama Photo 😂📸 | 4,637,689 | hit | 3D animation | Wholesome Pixie |
| C22 | Chris Story | 2026-11-22 | `cwkj40Wg1n0` | IShowSpeed Saw Michael Jackson Again 😭🎤 | 192,401 | miss | 3D animation | Wholesome Pixie |
| W01 | Wholesome Wendy | 2026-10-23 | `odriK5-zlDc` | Michael Jackson’s Sweetest Surprise ❤️ | 1,627,332 | hit | 3D animation | Wholesome Wendy |
| W02 | Wholesome Wendy | 2026-09-12 | `F2AwnEQPqs0` | The Empty Michael Jackson Seat 🪑 | 38,523,733 | hit | 3D animation | Wholesome Wendy |
| W03 | Wholesome Wendy | 2026-09-04 | `ZpHr-iQMi5g` | Why Nobody Recognised Michael Jackson 🤔 | 1,406,397 | hit | 3D animation | Wholesome Wendy |
| W04 | Wholesome Wendy | 2026-08-22 | `ssIqwPqKaGA` | Why Michael Jackson Was The Best Father ❤️ | 23,640,429 | hit | 3D animation | Wholesome Wendy |
| W05 | Wholesome Wendy | 2026-08-20 | `B-veZQM3JZk` | Michael Saw Princess Diana 👸 | 41,965,888 | hit | 3D animation | Wholesome Wendy |
| W06 | Wholesome Wendy | 2026-08-17 | `pSCQ5ywrLmg` | Michael Jackson Surprised A Sick Fan ❤️ | 2,131,804 | hit | 3D animation | Wholesome Wendy |
| W07 | Wholesome Wendy | 2026-08-08 | `WnwUo6dx5mQ` | Michael Invited Her On Stage ❤️‍🩹 | 4,250,658 | hit | 3D animation | Wholesome Wendy |
| W08 | Wholesome Wendy | 2026-08-04 | `8abesXsV1Uo` | Michael Jackson's Hair Caught Fire 😱 | 4,002,419 | hit | 3D animation | Wholesome Wendy |
| W09 | Wholesome Wendy | 2026-08-02 | `JVTe0rekUEM` | Michael Jackson Saved His Fan ❤️ | 8,624,774 | hit | 3D animation | Wholesome Wendy |
| W10 | Wholesome Wendy | 2026-07-13 | `2N4jXPU4Bus` | They Pushed Michael Jackson Into The Pool 😂 | 7,790,406 | hit | 3D animation | Wholesome Wendy |
| W11 | Wholesome Wendy | 2026-07-04 | `Cr24l7LmD90` | Michael Jackson's Hospital Visit ❤️ | 3,189,491 | hit | 3D animation | Wholesome Wendy |
| W12 | Wholesome Wendy | 2026-07-02 | `fIUzWmAw1Xs` | Why Michael Jackson Stopped Security 😱 | 53,612,397 | hit | 3D animation | Wholesome Wendy |
| W13 | Wholesome Wendy | 2026-09-25 | `wXZBy6Mh7G4` | The Story Behind Neverland 🎪 | 3,467,554 | hit | 3D animation | Wholesome Wendy | MJ (Neverland; title has no name) |
| W14 | Wholesome Wendy | 2026-08-29 | `Lll8bx0nMoE` | He Moonwalked At a Funeral😱 | 10,652,370 | hit | 3D animation | Wholesome Wendy | unclear if MJ: left out |
| W15 | Wholesome Wendy | 2026-10-22 | `n2cwI5pUUVo` | The Brave Hero Of Paris 🥹 | 800,719 | hit | 3D animation | Wholesome Wendy | not MJ (Paris balcony rescue): left out |
