# Affan Afterhours: video ideas from a Velio-led sweep (18 Dec 2026, draft 5: with the early layer)

> **Pass 2 (push), 18 Dec ~06:40 PKT, is appended at the end (`## Pass 2: push`) and supersedes the ranking below.** Pass 2 changes four things:
> - gate B is done for cards 1 and 2;
> - card 4 is dead (his Niko video already opens on the 2012 line);
> - there are two new cards, Mandy (V+, LATE) and the Vice City compare (V, LATE);
> - every card now has a locked point against his last-10 median of 647, with its odds.
>
> Card 2's CNN premise is still unchecked. No banger came out of it.
>
> **Pass 2b (18 Dec ~06:40 PKT), at the very end:** Affan asked for a story-theory video to record now. **The pick is "Why Is Valentina Still Alive In GTA 6?"** (point 3,000). Two things are still open: his save check, and the API topic gate, which opens at 13:00 PKT.

**NOT max effort yet. Don't forward this to Affan as a finished pitch until the hub decides on these items:**
- **B (Instagram):** 1 search done, 0 reels with numbers.
- **E (three premise checks):**
  - card 2's CNN premise comes from news headlines, not the clip;
  - card 4 depends on what his own Niko video already said;
  - slot 5's early lead: its Epic quotes come from a search summary, not the articles.
- **The EDITOR.md topic check:** done with Velio and the YouTube search page instead of the API and the watcher. It must re-run before he records.
- **A YouTube block flag:** another session wrote `youtube.BLOCKED` at 05:12:42 PKT (00:12:42 UTC). Two of this sweep's searches loaded after it, because the flag wasn't checked before each load: Q18 at 00:12:53 UTC (11 seconds later) and Q-Online at 00:19:48 UTC, plus 5 watch-page fetches at 00:19:58. Details are in the method disclosure; times are in `raw/session-times.md`.

What's here: 2 pitches (cards 1 and 2), 2 bank cards (card 3, and card 4, which is conditional), and **slot 5: no pick under the channel's bar**. Attached to slot 5 is the early layer's one lead, the Epic Games AI story. It does not clear the bar (one ordinary proof, his weakest lane, gate C unmet), and it expires within days, so the hub takes it or drops it fast. Only the two pitches are pitched ideas.

**Velio source tags (the hub's trial rule, strict):**
- **Both pitches are V+, and so are cards 3 and 4.** Card 2 moved from V to V+ after the re-check. The concept text typed into call 031 already named the "Tetris effect", a thread our 9 Dec topic check had logged (`GTA 6/research/topic-check-2026-12-09/answer-patch.md`, line 24). This week's triggers (CNN, Dhruv Rathee) came from YouTube and the web.
- **The run's only V is the slot-5 early lead, and narrowly.** His database's 3-day scan sorted by views per hour (054) surfaced the story, and our files had nothing on it. But the AI-and-GTA-6 lane is already his (the 10 Nov AI Ports Short, the 30 Nov Claude Short). It is a news catch from a 2.4M channel's upload, not a format catch. The case for V+ is written in the lead.
- The month-long sweeps of the same database surfaced no V (kill log C41-C50).

## What was done, and what was not
- **Velio, the main source.** Every raw answer is saved, one file per call, under `raw/velio/` (001-067):
  - 001-032: 29 `search_research_database` calls (global database, long-form only, 7/14/30 days, by outlier score, relevance and date) and 3 `resolve_youtube_video_link` calls.
  - 033-050: 18 `query_saved_channels_videos` calls on his database "GTA News, Theories & Commentary" (247 channels), long-form only:
    - 7, 14 and 30 days, each by multiplier and by views;
    - then title filters: Mystery, Gliding, Radio, Lucia, Niko, Profile, Blame, Point, Finish, Banned, Violen, CNN.
  - 051-053: the three allowed help calls, on finalists only (list under "What Velio added").
  - 054-067, the early layer: 14 `query_saved_channels_videos` calls on his database. First 3 and 7 days, each by views per hour and by multiplier (054-057). Then title filters: Tier, Mod, Types, Wrong About and PC over 14 days (058-062); Tipped, Snitch and Cops over 30 days (063-065); Epic and " AI" over 7 days (066-067).
  - Flattened into `velio-videos.csv`: 651 unique videos. The first file to return a video sets its row, except that a row carrying Velio's own median replaces an implied one. `median_kind` says where each median comes from:
    - **given**: Velio's own field (the global database and the help-tool rows);
    - **implied**: views ÷ multiplier (the saved-database rows have no median field). Subs there are views ÷ views-per-sub.
- **Three Velio caveats.**
  - **20-row cap:** every saved-database query returned at most 20 rows, even when `rowCount` said 24, 30 or 50. Nothing here claims an absence from those lists; absence claims rest on the title filters that returned fewer than 20 rows (Gliding 9, Profile 13, Banned 6, Violen 1, Blame 1, CNN 0; in the early layer Wrong About 7, Tipped 2, Epic 1, " AI" 6, Types 1, Tier 0, Snitch 0). The early layer's Mod (35) and PC (50) filters were capped, so their channel counts are lower bounds.
  - **The view floors differ:** 033, 034, 037 and 050 had none, 035 had 5,000 and 036 had 10,000. In the early layer, 055 had 5,000 and 057 had 10,000; the rest had none.
  - **Medians are unstable.** The same channel can carry different medians: latro-me 321-16,084 in the global database; gamgamfruit implied 383 and 6,117 on two rows. Only sane medians are used.
- **His own channel.**
  - The Videos tab was read once in his Chrome, muted (`raw/youtube/channel-videos-2026-12-18.md`), plus the exact hit-run figures in `ERAS.md`.
  - These are the winners and losers every prediction is measured against.
- **Freshness.** The global database stops at 13 Dec, and his saved database has rows to 17 Dec.
  - 19 YouTube searches (Q0-Q18) plus one Online search, read-only in his Chrome, muted, each tab closed afterwards (`raw/youtube/searches-2026-12-18.md`). Descriptions and channel sizes came from page data, and nothing was played.
  - Two web searches: the CNN story (`raw/web/cnn-urban-2026-12-18.md`) and, in the early layer, the Epic Games AI story (`raw/web/epic-ai-2026-12-18.md`). Only result titles and the search tool's summary were read; the pages themselves were not opened.
- **The Velio app (early layer).** His database's Formats and Trending tabs were read once in his Chrome (app.velio.co, loaded 00:35 and 00:36 UTC), muted, read-only, nothing clicked, tab closed: `raw/velio-app/formats-2026-12-18.md` and `raw/velio-app/trending-2026-12-18.md`.
- **Method disclosure.**
  - The YouTube loads ran in short bursts without `pace.sh youtube`.
  - **A `youtube.BLOCKED` flag was written at 05:12 PKT (00:12 UTC) by another session** ("neverland-long-form pull R28 ... HTTP error 403 Forbidden").
    - The flag was not checked before each load, so Q18 (00:12:53 UTC) and Q-Online (00:19:48 UTC, plus 5 watch-page fetches at 00:19:58) loaded after it. Times are from this session's log, extracted to `raw/session-times.md`.
    - Those loads showed no error, bot page or challenge.
    - No YouTube page was loaded once the flag was found, and this session did not touch the flag.
  - Two attempts to read his Niko video's transcript failed.
- **Repeat check.** Checked against:
  - `JOBS.md` rows 22-54, T1, T2 and S-faceless;
  - the `X:/Claude Projects/GTA 6/research/` folders (Grep on `*.md`);
  - `FEEDBACK.md` and `launch-top-20-longforms-2026-11-10.md`;
  - his posted titles.

  JOBS.md doesn't record the posted titles of 50 and 54. "This GTA 6 Rumor Is Breaking The Internet...." and "GTA 6 Is Dying QUICK...." match them by title and date only.
- **No YouTube API key was used.** The AW research key is banned for this task. The GTA watcher key is per-job, and the watcher has been stopped since 12 Dec. **The API + watcher topic check (`feedback-live-research-until-recording`) still has to run before he records any of these.**
- **Gate B (Instagram) is open on purpose.**
  - One keyword grid was read. It shows no captions and no views.
  - Reading 40 reels means about 40 paced loads on his signed-in account: a big cost and a block risk for a weak signal on a long-form commentary channel.
  - The hub decides whether to order it.
- **Gate items that don't fit this channel:**
  - The Prince-ABC anchor, `PITCH-CHECKLIST.md`, the ≤60 s length and SOP.md are Abundance Wisdom Shorts rules.
  - The 5K/5M pre-mortem scale is a Shorts scale. Here it is adapted: **low = under 500 views (his flop line), high = 50K+ (above anything since September).**
- **His format rule (from his database description, via the hub):** sit-down news and theory videos that need no gameplay of his own. Every card's footage below is Rockstar's material, press, credited clips and cards. No card needs new gameplay of his own. Cards 3 and 4 reuse a clip of one of his earlier uploads; whether his 21 Nov Niko video shows his own play was not checked.
- **Prediction lock.** Every prediction below is my estimate. Each is locked on 18 Dec 2026 and measured from the public view count 30 days after he posts.
- **Research time:** about 1 h 33 min of wall clock, by this session's own log. It runs from 04:28 PKT (23:28 UTC on 17 Dec, the log's first entry) to this draft's last save at 06:01 PKT (this line is the file's last edit, so the file's own save time matches it). Draft 4 was saved at 05:34 PKT; the early layer ran from 05:35 (the Formats tab, 00:35 UTC) to about 05:50, and its two checks ran until this save. Whether Velio shortened it is answered at the end.

| Gate item | State |
|---|---|
| A winners and losers | done: his 30 videos (below) |
| B Instagram ≥20 searches / ≥40 reels | **OPEN: 1 search, 0 reels with numbers (reason above)** |
| C ≥5 peer channels + 3 phrasings per finalist | Phrasings counted across Velio keyword calls, his database's title filters and YouTube searches; "productive" = returned on-topic rows. Card 1: 8 run, 6 productive (the early layer added 061). Card 2: 10 run, 4-5 productive. Card 3: 7 run, 4 productive. Card 4: 5 run, 4 productive. Cards 1-4 each name 5+ channels. **Slot 5's early lead: 3 run, 3 productive, but only 1 GTA channel exists on it yet. That is what early means, and it can't meet the 5-channel rule.** The tally is in the searches file's "Phrasing tally". **Card 2: still only 1 of its channels is confirmed a GTA channel (The GTA Assassin); his database's Blame/Banned/Violen/CNN filters found no other** |
| D ≥25 candidates + kill log | done: 56 candidates (`CANDIDATES.md` C1-C56), kill log below |
| E depth on finalists | **open on card 2 (premise from headlines, not the clip), card 4 (his own video's content) and slot 5's early lead (quotes from a search summary)** |
| F shape | adapted: each card is checked against his format rule (sit-down, his take, no gameplay of his own) |
| G variants | done: 3+ titles per card, Velio-tool titles marked |
| H locked prediction + pre-mortems | done (adapted scale; lock and measuring point above) |
| I advisor | done six times: before finalists, on draft 1, before draft 4's rework, on draft 4, and twice on draft 5 (its eight points are applied, list at the end) |
| J independent cold read | Sonnet cold read of draft 1 (`COLD-READ.md`, 20 must-fix items, all applied). Sonnet re-check of draft 3 (`RECHECK.md`: all 20 resolved; its 11 new items are applied here, list at the end). Sonnet re-check of draft 4 (`RECHECK-2.md`: 10 must-fix items and 7 nits, all applied, list at the end). Sonnet re-check of draft 5's early layer (`RECHECK-3.md`: 10 must-fix items and 6 nits, all applied, list at the end) |
| K claims ledger | done: `CLAIMS.md` (rebuilt for this draft) |

## His own numbers, the base rate (gate A)
All from `raw/youtube/channel-videos-2026-12-18.md` (YouTube's rounded figures); exact hit-run figures from `ERAS.md`. His recent sit-downs run 8:19-11:40 (the PC video 5:37).

**Winners:**

| Video | Views | When |
|---|---|---|
| RISKIEST | 34.8k | 5 Sep |
| CAN'T (GTA 5 vs 6) | 17.7k | 12 Sep |
| DIRTIEST | 13.6k | 10 Sep |
| GTA 6 Mandy Drama Is Insane | 12K | 2 weeks |
| The Most COMPLEX Crime System Ever Made (REVEALED) | 10.7k | 3 Sep, pre-launch |
| Why Niko Bellic Is In GTA 6.. | 9,949 | 21 Nov |
| GTA 6 Is Dying QUICK.... | 5.6K | 23 h |

**Middle:**

| Video | Views | When |
|---|---|---|
| 14 Mistakes You'll Make On Day 1 | 3.7K | |
| How Manni L Perez Got Picked To Play Lucia | 1.8K | 5 days |
| GTA 6 PC Situation | 1K | |

**Losers:**

| Video | Views |
|---|---|
| 11 BIGGEST Easter Eggs | 56 |
| Everything NEW Streamers Found | 99 |
| Complete Guide | 121 |
| All Levels Of Cars | 157 |
| All Levels Of Robberies | 225 |
| FUNNIEST NPC Moments | 261 |
| 8 Easter Eggs With INSANE Lore | 262 |
| This GTA 6 Rumor | 294 |

**The pattern, with its exceptions:**
- Since launch, his three best videos are each a person or a controversy with his take (Mandy, Niko, Is Dying).
- Eggs, level videos and guides sit at 56-262, with one list in the middle (14 Mistakes, 3.7K).
- A take isn't safe either: the rumor video got 294 and the Manni casting video 1.8K.

## The early layer (the hub's 18 Dec order: catch formats before they go viral)
**Rule:** the hub's rule is that a topic or format is RISING when 3+ GTA channels use it inside 14 days. "EARLY" is my own label for 1-2 channels with a sign it moves; the hub's rule doesn't define it. Real medians only: the Trending tab's medians, or implied medians that aren't tiny-baseline noise. A row only a day or two old is too fresh for its multiplier to mean much.

**1. The Formats tab** ("Trending formats from outside this database", 18 cards, `raw/velio-app/formats-2026-12-18.md`):
- 17 of the 18 templates' proof videos come from outside GTA: Putin, GPT-6.3, therapist reacts, true crime, NFL and so on.
- The one GTA proof is "Ultimate GTA 6 Activity Tier List" (@samtheashen, 2.3k subs, 166x, 113.9k views, 4 days old).
- His database has **0** "Tier" titles in 14 days (058), so the format isn't rising in his niche.
- His own "All Levels Of" Cars and Robberies got 157 and 225 (C5).
- **Nothing taken.** The cards' suggested uses are machine-written and partly out of date.

**2. The Trending tab** (147 videos plus 8 topics; the newest 87 rows are copied to `raw/velio-app/trending-2026-12-18.md`, and rows 88-147, 2-6 months old, were not copied):
- **It isn't early.** Its newest row is 6 days old, and its 8 topics' top videos are 8 days to a month old: Vice City locations, why money matters, overlooked mechanics, after the story, Mandy encounters, update fixes, the naked-Lucia glitch, launch walkthroughs.
- Four of the 8 topics are in our kill log: money (C45), after the story (C49), Mandy (C11, C50) and mechanics (C29). Three of the other four need his own play (Vice City locations, the naked-Lucia glitch, launch walkthroughs), and the update topic's top video (TGG) is 17 days old.
- **What it does give is real medians,** e.g. Berserker's 2.2k, renzigta6's 1.8k, roddy_game's 18.1k and jasonpixelgta's 30k.

**3. His database over the last 3-7 days** (054-057), then title filters on what moved (058-067):

| Topic or format | Started (first video found) | GTA channels, last 14 days | Biggest so far | Status | Where it went |
|---|---|---|---|---|---|
| Epic Games: "AI could build GTA 6 in months" | ~15 Dec (press) | **1** (DarkViperAU 117,869, under 2 days old when 054 ran; 066-067) | 117,869; 8+ gaming-press pieces (one search summary) | EARLY (my label) | **slot 5's early lead (V, narrowly)** |
| "We were WRONG about [character]" | 27 Nov, the first found (Jason Pixel, Raul, 702,234) | on characters: 2 (Craszy x3, Jason Pixel), plus TGG's "Missed the Point" variant; the wording on any subject: 4 (061) | Craszy Raul 202,567 (199.7x on a small implied median) in 14 days | EARLY as a character format (my label: 2 channels); the wording alone reaches 3+ | card 1's format and a title variant |
| The blame wave (Dhruv, CNN) | 15 Dec (Dhruv) | 1 (The GTA Assassin: 164,934 on the watch page, about its usual) | Dhruv 5,863,906 (not a GTA channel) | early on GTA YouTube, big outside it | card 2 |
| In-game mystery hunts (Gliding Man, radio, clone, phone tap, TVs) | 29 Nov (Jetroy 357,455) | 7+ (WantedGator, gta6sol, DarkViperAU's egg hunt and codevice's clone video in his database; Robbin Rams, WhizL and CoconitoVI in YouTube search Q18) | WantedGator radio 82,944 (30.9x); gta6sol 13.6-26.6x this week | RISING | nearest miss (investigation format) |
| PC port and mods ("mod era", "Online servers", "the #1 build taken down") | 6 Dec in our log (heyitscameron); his own video 48 on 30 Nov | 18 by a written title rule (`raw/velio/pc-mod-channels-2026-12-18.md`: 17 from the capped Mod and PC lists 059 and 062, plus miko from the 7-day scans), e.g. leonidafiles23, zevicttt, gtainfinity, boyking767 | miko 343,298 (326.3x, 13 Dec) | RISING, already big | killed: a repeat of 48 (1K) |
| "Who tipped off the cops" (a story question) | 4 Dec (Jason Pixel 796,341, 26.6x; Trending median 30k) | 2 (063: the one copy, apexfilmshq, got 454) | 796,341 | one outlier, not rising; its copy flopped | killed (C52) |
| "12 Types Of GTA 6 Players" | 11 Dec (Berserker 24,961, 11.3x) | 1 (060) | 24,961 | one channel | killed (C54) |
| Investment guides | 3 Dec (harmnone, Trending) | 1 in 14 days (hazardoushdtv 300,535, 4.3x, 15 Dec) | 653.9k (harmnone) | not rising | killed (C56): the money lane is 44's, and $/min needs his own play |

**Read:**
- The month sweep found what was already big. The early layer found one news story only one channel in his niche had covered: slot 5's lead. It does not clear the channel's bar.
- The scans also re-dated the other cards (each card's Timing block). Card 1's character format is early (2 channels), card 2 is early on GTA YouTube, and cards 3 and 4 are mainstream and past their peaks.

---

### 1. Is Lucia The Real Villain? | sit-down commentary (the T2 Lucia slot) | PITCH | **V+**
**Source tag, V+:** Lucia was already on his T2 list (15 Dec, his idea). Velio's keyword calls (015, 029) found the "villain" argument and its first proof (Gypsy, itstedbrooks); his database (041) added two small-channel Lucia winners (codevice, constantgta) and the strongest look-alike (howleonidovich). The early layer (061) found the character-reappraisal format around it (Timing below). The biggest take (HealthyGamerGG) came from a YouTube search.

**The question:** is Lucia the hero of GTA 6, or the person who wrecked Jason's life? The argument has run on several channels since late November. The biggest and newest video in it is HealthyGamerGG's 587K-view one, shown in search as "Lucia From GTA 6 Is ACTUALLY A Psychopath".

**Proof it's hot** (Velio rows from `velio-videos.csv`; 14-18 Dec rows and channel sizes from `raw/youtube/searches-2026-12-18.md`):

| Video | Channel (subs; median) | Views | Date | Note |
|---|---|---|---|---|
| [Why Psychopathy Gets Missed In Women (Lucia From GTA6)](https://www.youtube.com/watch?v=n12o7dL2TAA) | HealthyGamerGG (3.6 million; n/a) | 587,527 | 12 Dec | watch page; what is ordinary for a 3.6M channel is unknown |
| [Lucia is the REAL Villain of GTA 6](https://www.youtube.com/watch?v=v2ne7XzuQt4) | @gypsyx (186K; 23,858) | 207,282 (Velio) / 209,085 (watch page) | 6-7 Dec | 3,068 comments; 8.7x |
| [GTA 6 Players Are Leaving Lucia in Prison… And Rockstar Saw It Coming](https://www.youtube.com/watch?v=0XfaqKma2IQ) | @codevice-e7v (1,200; 464) | 176,235 | 28 Nov | **379.8x**; about players leaving her in prison |
| [What Happens If You Don't Pick Up Lucia From Prison In GTA 6](https://www.youtube.com/watch?v=23J_r4BJwq4) | @constantgta (1,460; 489) | 90,920 | 27 Nov | **185.9x**; a what-if on the same moment |
| [Lucia's Deserved And Satisfying Fall In GTA 6](https://www.youtube.com/watch?v=lWX8GR5_vjE) | @howleonidovich (2,250; 11,501) | 78,995 | 29 Nov | 6.9x; **already the case-against / defence / verdict shape** (transcript via Velio 053) |
| [Why Everyone Is Wrong About GTA 6's Relationship](https://www.youtube.com/watch?v=rwa1LTzqj7o) | @itstedbrooks (5,000; 1,195) | 46,437 | 1 Dec | 38.9x; about the relationship as a whole |
| [Was Lucia The Worst Character in GTA 6?](https://www.youtube.com/watch?v=dvtOjVLf71A) | @latro-me (2,010; median suspect) | 10,170 | 12 Dec | 228 comments |
| [GTA 6 - Lucia Breaks Up With Jason Scene](https://www.youtube.com/watch?v=s74R7LD41eA) | @danallengaming (557K; 89,894) | 1,771,133 | 4 Dec | a scene upload, not a take; 19.7x |
| [Jason & Lucia's Relationship Levels](https://www.youtube.com/watch?v=ldr6EDxN4zM) | @kyojo_v5 (117K; 11,300) | 245,632 | 9 Dec | 21.7x |
| [GTA 6 – Lucia Actress Manni L. Perez WINS Best Performance!](https://www.youtube.com/watch?v=3CbNSH_SBO8) | @champsnetwork (737K; 43,769) | 2,233,695 | 11 Dec | her Game Awards win |

This week's searches also show the scenes people argue over still pulling views a few days after upload:
- RedsDeadBaby, "The Only Time In The Story Lucia CROSSES THE LINE With Jason": 127K at 6 days.
- AFGuidesHD's breakup and argument scenes: 33K-136K at 3-4 days.

**Read:**
- Four Lucia takes ran from 29 Nov to 12 Dec (howleonidovich, Gypsy, latro-me, HealthyGamerGG), plus itstedbrooks on the relationship as a whole.
- The small-channel outliers sit around her: codevice at 379.8x on 1,200 subs and constantgta at 185.9x on 1,460, both about leaving her in prison, and itstedbrooks at 38.9x on 5,000. Gypsy is a 186K channel at 8.7x, with 3,068 comments.
- The scenes they argue over pull 19-22x on bigger channels.
- On his own channel, the nearest topic is the Manni casting video: 1.8K in 5 days.

**Timing (early layer):**
- **Started:** 27 Nov (constantgta's prison what-if). The first "villain" take was howleonidovich's, 29 Nov.
- **Channels:** 7 takes and what-ifs in the table since 27 Nov, counting itstedbrooks on the relationship. In the last 14 days, 3 takes: Gypsy (6-7 Dec), latro-me and HealthyGamerGG (12 Dec), and HealthyGamerGG isn't a GTA channel. No newer take turned up (Q4, Q17).
- **Size:** 587,527 at the top (HealthyGamerGG); the GTA-channel high is Gypsy's 207,282.
- **The format around it: "We were WRONG about [character]".** The first one found is Jason Pixel's Raul, 27 Nov (702,234, per `GTA 6/research/theory-2026-12-15/LANDSCAPE.md` line 7). In the last 14 days 4 GTA channels used the "wrong about" wording (call 061), but only 2 on characters, plus TGG's "Missed the Point" variant. That is EARLY by my label, not RISING. Only Craszy's rows beat their channel's usual, and those sit on small implied medians:
  - Craszy: Nate 50,345 (5 Dec), Raul 202,567 (7 Dec), Cal 28,684 (13 Dec). These are 58.7x, 199.7x and 6.7x on unstable implied medians (858 to 4,291).
  - Jason Pixel: Valentina, 40,505 (11 Dec, 0.7x).
  - TGG: "You Missed the Point of Mattia", 303,128 (15 Dec, 0.4x).
  - None of 061's 7 rows is about Lucia.
- **Verdict:** the Lucia topic is past its spike (12 Dec). The character-reappraisal format is still active (Craszy made three in 8 days), which is a reason to make it, not proof it will work.

**His angle:** his verdict, built on what Rockstar wrote rather than on vibes:
- what the game makes you watch her do;
- what the relationship meter and the breakup scene say about who Rockstar blames;
- what Manni L Perez's award-winning performance adds.

He finished the game with the best ending (`JOBS.md` row 53), so he can speak to how it lands. His T2 list already names Lucia (15 Dec). This is that slot, with the angle the market is arguing over.

**Format:** sit-down, 8-12 min like his recent takes. No gameplay of his own.
**Footage:**
- Rockstar's trailers;
- short, credited clips of the argued scenes from scene uploads (the breakup, the prison pickup);
- the Game Awards moment (short, credited);
- comment cards rebuilt as graphics.

**Weak points (first):**
1. **Howleonidovich already made this exact video shape** on 29 Nov (78,995): the case against her, then the defence, then a verdict. Its verdict is that she "fell because of the order people met her in". HealthyGamerGG owns the psychology reading and Gypsy owns the "villain" title. He needs a verdict none of the three gave.
2. Spoilers: the best arguments sit in the ending. His spoken spoiler warning stays (`feedback-spoiler-warning-stays`).
3. A gendered "is she a villain" title can draw a comment war he doesn't want. The angle stays on the writing.
4. Timing: the last big take is 12 Dec. Two searches this week (Q4, Q17) found no newer take, so he'd arrive about a week after the argument's last spike.
5. It overlaps his casting video (43) on Manni L Perez. He should use that, not repeat it.
6. His own Lucia-adjacent video is mid-pack (Manni 1.8K at 5 days).

**Titles (variants):**
- "Is Lucia The Real Villain?"
- "Lucia Ruined Jason's Life"
- "Rockstar Wrote Lucia On Purpose"
- "Is Lucia Really the Villain of GTA 6?" (**Velio title tool, 052**)
- "GTA 6 Fans Blame Lucia. Are They Right?" (**Velio title tool, 052**)
- "Everyone Is WRONG About Lucia" (the format's wording, from Velio call 061: Craszy's Raul ran at 199.7x, Jason Pixel's Valentina at 0.7x)

**Hook option (Velio hook tool, 053, its direction 1, word for word):** "Some players say they'd rather leave Lucia in prison and go fishing. That tells us they don't want her company. Does it make her GTA 6's real villain? I'm weighing the accusations, the defence, and giving my own verdict." The tool adapted it from codevice's opening ("Lucia calls, Lucia texts, Lucia offers to take the bus, and a lot of players just go fishing"), so the fishing line is said as reported. Its other two directions ("put the accusation on trial", "question the downfall narrative") are in `raw/velio/053-get_hook_writing_help.json`.

**Locked prediction (30 days after posting):** most likely **2,000-6,000, point 3,500**.
- Basis: his post-launch character videos made Mandy 12K and Niko 9,949, while the Manni casting video (same character) has 1.8K. This one rides a bigger argument than casting news, but arrives late, behind a look-alike.
- **Low pre-mortem (<500):** it reads like a story recap or a copy of howleonidovich's trial, or the title promises a take he doesn't deliver.
- **High pre-mortem (50K+):** his verdict cuts against all three takes (e.g. "she's the only adult in the story"), and the comment war does the work.

---

### 2. GTA 6 Is Getting Blamed | sit-down commentary | PITCH (time-sensitive; premise check first) | **V+**
**Source tag, V+ (changed from V after the re-check):**
- **Velio's concept search found the run.** Call 031 (23:46:09 UTC) found the November "what GTA 6 does to people" run. Our searches followed, per `raw/session-times.md`:
  - YouTube: psychosis at 23:47, real-life effect at 23:48, violence and Dhruv Rathee at 23:52, "GTA 6 blamed" at 23:58;
  - the CNN web search, also at 23:58.
- **But the topic was already ours.** The concept typed into 031 named the "Tetris effect". Our 9 Dec topic check had already logged that thread (`GTA 6/research/topic-check-2026-12-09/answer-patch.md`, line 24).
- **And this week's triggers came from elsewhere.** CNN and Dhruv came from YouTube and the web, not Velio, whose global data ends 13 Dec. His database's Blame / Banned / Violen / CNN filters (044, 047-049) found nothing on either.
- So Velio added proof and the lead to the blame angle, not the topic.

**The question:** does GTA 6 make people violent? Two separate stories raised it this week:
- **A CNN commentator, David Urban, reportedly blamed GTA 6 for the Milwaukee mosque shooting.**
  - Five outlets' headlines name GTA 6: TheWrap, Yahoo, AOL, rockstarreport and American Wire News. Alternet, The Express Gazette and a Substack say "video games" (`raw/web/`).
  - Colion Noir's video description says the same.
  - Urban's exact words have not been read first-hand.
  - The date of the remarks isn't confirmed. The search summary says the 11 Dec NewsNight, which conflicts with its own "Friday's shooting" wording. Colion Noir's video about it is dated 16 Dec.
- **Dhruv Rathee's "GTA-6 is WORSE Than I Thought!" (5.86M).** Per its description, it asks why some people copy what they see on a screen, covering GTA 6 and violent games. Nothing ties it to the shooting.

He answers as a GTA 6 commentator: the audience the blame is aimed at.

**Proof the argument is live:**

| Video / source | Channel (subs; median) | Views | Date | Note |
|---|---|---|---|---|
| News coverage of Urban's remarks | TheWrap, Yahoo, AOL, Alternet, rockstarreport, American Wire News, Express Gazette, a Substack | - | date unconfirmed (see above) | headlines only; the search summary says police and reporting tied nothing to the game |
| [GTA-6 is WORSE Than I Thought!](https://www.youtube.com/watch?v=B7kigyLp7dg) | Dhruv Rathee (33.4 million; n/a) | 5,863,906 | 15 Dec | Hindi audio; likely an ordinary number for a 33.4M channel |
| [GTA 6 EXPOSED By Dhruv Rathee...My HONEST Reaction](https://www.youtube.com/watch?v=WF6GyeH6MeQ) | The GTA Assassin (355 thousand; n/a) | 164,934 | 16 Dec | a GTA channel answering it; 164,934 when read on 17-18 Dec; Hindi. Against its implied median in his database (169,937) that is about its usual. Velio's count (054: 140,297 at 0.8x) is lower than the watch page read about 47 minutes before it, so it trails by an unknown amount. Using Velio's posting time (14:27 UTC, 16 Dec; the watch page gives 06:27 with no zone), the video was about 33 hours old at the watch-page read (23:52 UTC, `raw/session-times.md`) |
| [CNN Guest Blames GTA 6 for the Milwaukee Mosque Attack… Seriously?](https://www.youtube.com/watch?v=mFBpXfLNXEk) | Colion Noir (3.47 million; n/a) | 51,397 | 16 Dec | an English commentary video (528 s); its channel's usual is unknown |
| [GTA 6 Is Destroying Relationships](https://www.youtube.com/watch?v=qHZmZnk3QlY) | @st5sh (6,800; 8,133) | 334,982 | 5 Dec | **41.2x**; a reaction to TikTok users (real-life effects, not violence) |
| [Apparently, Playing GTA 6 Means You're a "Beta Male"...](https://www.youtube.com/watch?v=NC4Lzzc96oQ) | @thedonwebb (11.8K; 2,026) | 66,211 | 18 Nov | **32.7x**; the same channel's "Psychological Effects" video got 58,369 (13.0x) |
| [GTA 6 Psychosis Is TAKING LIVES...](https://www.youtube.com/watch?v=B2qhsJhmI8w) · [MASS Psychosis… (It's Getting BAD)](https://www.youtube.com/watch?v=RT9SS_InF-4) · ["Breaking Up Families..."](https://www.youtube.com/watch?v=iYLwtDBVhmk) · [Real People Are Trapped](https://www.youtube.com/watch?v=numPOqkVs1g) · [Programming YOU](https://www.youtube.com/watch?v=z79jB8grv-4) | nitristv, sagethis, jackmorgan_rlp, blakkballoons, 21cdpodcast | 108,827-310,898 | 19-30 Nov | ordinary for those channels (2.1-5.3x their medians); mostly general commentary channels, not GTA ones |

**Read:**
- From 18 Nov to 5 Dec, 6 channels made a "what GTA 6 does to people" video, plus one TikTok reaction. Their language was checked only from titles. Only two are clear small-channel outliers (@st5sh, @thedonwebb), and both predate this week.
- This week the debate went mainstream on two separate fronts (CNN, Dhruv). One GTA channel's answer had 164,934 views when read, in Hindi: about that channel's usual.
- One search this week (Q3) found small new "psychosis" uploads (0 to 7.4K views). That is too little to call a trend either way.
- **The heat is real but thinner than card 1's, and its English proof is the weakest of the four cards.**

**Timing (early layer):**
- **Started:** the "what GTA 6 does to people" run on 18 Nov (thedonwebb). The blame wave started on 15 Dec with Dhruv Rathee; the CNN remarks' date is unconfirmed.
- **GTA channels on the blame wave:** 1 in his database (The GTA Assassin, 16 Dec, about its usual).
- **Outside GTA YouTube it is big:** Dhruv's 5,863,906 and the CNN headlines. Colion Noir's 51,397 (16 Dec) has no baseline to judge it by.
- **Verdict:** early on GTA YouTube and mainstream outside it. The one GTA channel that answered did about its usual: neither a warning nor proof.

**His angle:** he isn't a psychologist and doesn't play one. He speaks for the people the blame is aimed at. His take covers:
- what was actually said, in their own words, once checked;
- what the research they lean on says, read honestly;
- what the game itself rewards and punishes (only touched here: the criminal profile is card 3's topic);
- why "games cause violence" comes back with every GTA, said "reportedly" where unverified.

The six-star manhunt and the police system stay with the waiting six-stars job (C13, C30). Rockstar's intent ties in (LESSONS 12-03).

**Handling rules for this card (a real, deadly attack; police called it "a targeted attack on the Muslim community", as reported):**
- The attack is never the hook. It stays out of the title and the thumbnail.
- No suspect named, no attack footage, no jokes near it, no graphic detail. Facts come from news reports only, said as reported.
- The video is about the blame and the "games cause violence" argument, not the attack. If he'd rather leave the shooting out entirely, the Dhruv half and the older run carry the video. His call.
- YouTube may limit ads on a video that discusses a recent tragedy (unverified; check before posting).
- Any CNN or Dhruv clip is short, credited and commented on.

**Format:** sit-down, 8-12 min, no gameplay of his own. If he wants game picture under the talk (`feedback-gta6-gameplay-first`), it comes from Rockstar's trailers or credited clips. His call.
**Footage:**
- Rockstar's trailers;
- the CNN segment (from CNN's own upload or a news write-up);
- a few seconds of Dhruv's video, credited;
- study headlines rebuilt as cards.

**Weak points (first):**
1. **The premise is not checked first-hand.** Urban's exact words and the date must come from the CNN clip or a transcript before any script. That is the 9 Dec broken-premise lock (`EDITOR.md`).
2. **The subject is a real attack** (see the handling rules above). Done badly, it hurts him.
3. **The biggest trigger is Hindi,** and Dhruv's audience may not be his. The English trigger so far is a 51,397-view commentary plus news headlines.
4. **The outlier proof is thin:** two small-channel videos from November. Most of the run is general commentary at ordinary numbers. His database's title filters Blame, Banned, Violen and CNN found no GTA channel's video on the CNN story. No Dhruv or Milwaukee filter was run. The early layer's 3-day scan (054) did surface The GTA Assassin's Dhruv reaction, which did about its channel's usual. The same channel's "BANNED?" recap names neither story in its description.
5. **News half-life:** the debate is this week's. Waiting a week likely costs most of the pull. The live-research gate still runs first.

**Titles (variants):** no Velio help call was spent on this card, given the handling rules.
- "GTA 6 Is Getting Blamed" (one word away from elninoen's "GTA 6 Is Getting BANNED", 22 Nov, 43,559, which his database's Banned filter returned in 047)
- "They're Blaming GTA 6 Now"
- "Does GTA 6 Make You Violent?"

**Locked prediction (30 days after posting):** most likely **1,500-8,000, point 3,000** (unchanged from draft 4).
- Basis: Is Dying, a this-week take on his own audience's topic, passed 5.6K in 23 hours and will end higher. This card's English proof is thinner than that topic's, so the point sits below it. The wide range is the news risk.
- **Low pre-mortem (<500):** the story dies within days, he records late, or it reads as a reply to a Hindi video his audience never saw.
- **High pre-mortem (50K+):** the CNN remarks become a US-wide "games cause violence" argument again, and his answer is the one people share.

---

### 3. GTA 6 Is Judging You | sit-down commentary | CARD (repeat risk with 53; the weakest fit for his no-gameplay rule) | **V+**
**Source tag, V+:** the criminal profile was already in our launch slate (#15 / N7) and in 53's claim sheet. Velio (028, 043) added the proof, including the one take that won without gameplay (Berserker).

**The question:** GTA 6 keeps a running grade on you: the criminal profile (Professional to Irredeemable), the relationship meter and Family Savings. What is the game really rewarding, and why did Rockstar build it that way? Video 53's claim sheet links these to the best ending (`why-jason-didnt-jump-2026-12-15/CLAIM-SHEET.md`):
- the "$2M to get it, $2.5M paid after" sub-claim is GREEN in C17's note;
- C17's heading and C18 ("Hot Together" plus both profiles Professional) are AMBER.

**Proof it's hot:**

| Video | Channel (subs; median) | Views | Date | Note |
|---|---|---|---|---|
| [GTA 6: What Actually Happens At IRREDEEMABLE?](https://www.youtube.com/watch?v=OkbcDIqppKE) | @unknownplayer03 (797K; 49,610) | 2,530,600 | 22 Nov | 51.0x; 7,445 comments |
| [The FASTEST Way to Fix Your Criminal Profile](https://www.youtube.com/watch?v=W8vaHc28ALQ) | @firegamergta (1,430; 4,688) | 628,455 | 27 Nov | 134.1x; a guide |
| [You Are Playing GTA 6 Wrong - How The Criminal Profile System Actually Works](https://www.youtube.com/watch?v=JYtdVslQxww) | @tagbacktv (1.15M; 21,939) | 607,279 | 23 Nov | 27.7x |
| [What Would Every GTA Protagonists Criminal Profile Be?](https://www.youtube.com/watch?v=eDpzwLc9ljk) | @berserker-- (47.5K; 2,230) | 266,626 | 10 Dec | **a take, not a how-to, with no gameplay needed**; 119.6x. The same channel's RDR version did 33,434 (13.8x, 13 Dec) |
| [The EASIEST Method To Lower Your Criminal Profile](https://www.youtube.com/watch?v=zI0dbaS3BeQ) | @doesntxist (26.6K; 409) | 186,084 | 4 Dec | a guide; median too small for its multiplier to mean anything |
| [GTA 6 Criminal Profiles Explained](https://www.youtube.com/watch?v=b5rM71CpWa0) | @itshubz (2,460; 2,621) | 153,197 | 18 Nov | 58.4x |
| [GTA 6's Criminal Hierarchy Fully Explained](https://www.youtube.com/watch?v=xAqmTjEcunc) | @luhhaitigta (5,490; 2,434) | 102,376 | 6 Dec | 42.1x |
| [You DON'T Understand The Criminal Profile System In GTA 6!](https://www.youtube.com/watch?v=8oY7zQtcc84) | Zak X | 95K | ~7 Dec | a take, judged by title only; Q16 |
| [Rockstar North Explains This HORRIFIC Criminal Profile System](https://www.youtube.com/watch?v=Q2fMdIEZXwA) | FATE - Fight All Thy Enemies | 32K | ~2 weeks | a take on Rockstar's intent, judged by title only; Q16 |
| [GTA 6's Criminal Profile Isn't Tracking What You Think](https://www.youtube.com/watch?v=S6EUo-VNx2A) | @dillymingo (3,170 implied) | 18,112 | 27 Nov | a take that ran under its channel's usual (0.4x) |
| [GTA 6's Criminal Profile Doesn't Make Any Sense... Here's Why](https://www.youtube.com/watch?v=8hyaD0ym-tg) | Weeknight Wanted | 5.4K | ~6 days | a take, judged by title only; Q1 |

This week's searches also show criminal-profile glitch guides at 13K-23K, 1-5 days old. On his own channel, his pre-launch "The Most COMPLEX Crime System Ever Made (REVEALED)" did 10.7k (`ERAS.md`; 6:06 there, 6:07 on the channel tab; 3 Sep).

**Timing (early layer):**
- **Started:** 18 Nov (itshubz's explainer). The biggest video, 2,530,600, is from 22 Nov.
- **Channels in the last 14 days:** 5 with takes or guides: Berserker (10 and 13 Dec), luhhaitigta (6 Dec), doesntxist (4 Dec), Zak X (~7 Dec) and Weeknight Wanted (~12 Dec). Glitch guides came on top of those this week.
- **Verdict:** RISING by the rule, but mainstream and past its peak: the wave was 18-27 Nov. The only early part is Berserker's no-gameplay thought experiment, and that is one channel.

**His angle:** not another "how to fix your profile".
- His take on why Rockstar grades you at all, what the grade says about the player Rockstar wants you to be, and whether it's fair.
- A callback to his September video works, since its title called this the most complex crime system ever made. What he actually said in it was not checked.
- The launch slate's #15 / N7 asked the same question as a play test that was never made. This is the sit-down version.

**Format:** sit-down, 8-12 min, no gameplay of his own.
**Footage:**
- short, credited clips of the profile screen and meter from guide videos (e.g. zwillyx's profile guide in his database, 65,969 views);
- profile tiers and savings rebuilt as cards;
- a clip of his September video for the callback.

**Weak points (first):**
1. **Repeat risk with 53.**
   - 53's current sequence (`SEQUENCE-V.md` v3.2, theory first) doesn't mention savings or profiles, but its claim sheet does (C17, C18).
   - The 54 rant says there's "no reason to grind".
   - This is the same kind of overlap that killed C9 and C20. It survives only as a take on the system rather than an endings guide, and only if 53 stays theory-first. His call.
2. **His no-gameplay rule hurts this card most.** Without his own menus, the picture is other people's guide footage, which is what this take is trying not to be. Berserker's winner got around it with no menus at all (a "what would each protagonist be" thought experiment), but that is one channel, not a cluster.
3. The biggest guides came 18-27 Nov, and most proof is how-to guides. The takes are smaller: Berserker 266,626, Zak X 95K, FATE 32K, dillymingo 18,112, Weeknight Wanted 5.4K.
4. His post-launch "systems" videos flopped (All Levels Of Cars 157, Robberies 225), though those were list formats.
5. The 10.7k was a pre-launch "REVEALED" video, so its audience isn't comparable.
6. Spoiler risk where the grade meets the ending.

**Titles (variants):**
- "GTA 6 Is Judging You"
- "GTA 6's Report Card On You"
- "What GTA 6 Really Rewards"
- "What Kind of Criminal Does GTA 6 Think You Are?" (**Velio title tool, 052**)
- "Professional or Hardened? GTA 6 Is Judging You" (**Velio title tool, 052**)

**Locked prediction (30 days after posting):** most likely **1,000-4,000, point 2,000**.
- Basis: post-launch takes on his channel range from 294 (rumor) to 12K (Mandy), and guides and lists sit at 121-225. This topic's biggest wave was three weeks ago.
- **Low pre-mortem:** it reads as a late guide in a crowded guide space, made of other people's menus.
- **High pre-mortem:** the "report card" framing travels beyond guide-seekers, and the September callback brings his hit-run audience back.

---

### 4. What Happened To Niko? | sit-down (lore) | CONDITIONAL: not a filled slot until he answers one question | **V+**
**Source tag, V+:** his own Niko video and theory-lane idea #12 ("What Niko Became") came first. Velio (010, 042) added the proof and showed the question is now answered three times.

**The question:** Niko says in GTA 6 that he hasn't killed anybody since 2012, but GTA 4 ends in 2008. What happened to Niko in between?

**The condition:** did his own "Why Niko Bellic Is In GTA 6.." already cover the 2012 line? Its description has no chapters, and the transcript could not be read without playing it. If it did, this card is dead.

**Proof:**

| Video | Channel (subs; median) | Views | Date | Note |
|---|---|---|---|---|
| [Niko Bellic Wasn't The Only One](https://www.youtube.com/watch?v=YH8jTHUGP7Q) | @gamgamfruit (741 implied; unstable) | 594,208 | 23 Nov | the channel's two rows imply medians of 383 and 6,117, so no multiplier is used |
| [Niko Bellic Became Everything He Hated](https://www.youtube.com/watch?v=pU5uu2bmW8o) | @gamgamfruit | 409,012 | 20 Nov | |
| [Who Did Niko Bellic Kill in 2012? (GTA 6 Lore)](https://www.youtube.com/watch?v=eYMUDOTANWs) | @gtaunvaulted (6,020; 298) | 139,876 | 8 Dec | the same question; median too small for its multiplier to mean anything |
| [Niko in GTA 6 makes perfect sense](https://www.youtube.com/watch?v=aYA9iYC3PFY) | @chosen_tarnished (7,450; median suspect) | 167,142 | 29 Nov | Velio gives the same 16,084 median as one latro-me row, so it is not used |
| [The MOST DISTURBING Truth About Niko Bellic in GTA 6](https://www.youtube.com/watch?v=U30sp8uiSYI) | @gameaffairsxt (25.2K; 22,576) | 116,348 | 29 Nov | 5.2x |
| [What Really Happened To Niko Bellic Since GTA 4](https://www.youtube.com/watch?v=qBNkF6BrhTI) | @jasonpixelgta (1,580 implied) | 56,706 | 8 Dec | **the same question**; 1.9x, 12 views an hour when queried |
| [The Strange Case of Niko Bellic in GTA 6](https://www.youtube.com/watch?v=ljt3j4nqeSE) | @canaldocgg (9,400; 5,026) | 54,199 | 10 Dec | 10.8x |
| [GTA 6 showed us the SAD FATE of Niko Bellic](https://www.youtube.com/watch?v=i1xCwriq_gY) | killersam | 35K | ~15 Dec | |
| [NIKO, WHAT HAVE THEY DONE TO YOU](https://www.youtube.com/watch?v=E6Io1rm9IAk) | @gaminginvestigators (108K implied) | 27,249 | 10 Dec | 0.7x |
| [GTA 4 Explains What Niko Bellic Does in GTA 6 (The 2008 Theory)](https://www.youtube.com/watch?v=R8RZusv9Tg8) | SECTION VI (11.5 thousand) | 22,695 | **17 Dec** | **the same question**; about 6.4 hours old when the Niko searches loaded (23:47-23:52 UTC 17 Dec, `raw/session-times.md`), 3,503 views an hour in his database. Its 0.2x is a fresh-row artefact |
| [Why Niko Bellic Is In GTA 6..](https://www.youtube.com/watch?v=dZYF4JauJ6A) | **his own** (2,030; 1,534) | 9,949 (watch page) / 9,947 (Velio) | 21 Nov | his best character video after Mandy |

This week also brought The FIB Files (6.7K), Live Leonida HQ (6.4K) and Mr STUD SUJEET (28K) on Niko.

**Timing (early layer):**
- **Started:** 20 Nov (gamgamfruit, 409,012), the week Niko's cutscene went up.
- **Channels in the last 14 days:** at least 9 on Niko: GTAUnvaulted and Jason Pixel (8 Dec), canaldocgg and Gaming Investigators (10 Dec), killersam (~15 Dec) and SECTION VI (17 Dec), plus The FIB Files, Live Leonida HQ and Mr STUD SUJEET this week. Three of the six in the table took the exact 2012 question.
- **Verdict:** rising again on the 2012 question, but three answers already exist. One December take ran under its channel's usual (Gaming Investigators, 0.7x), and Jason Pixel's was only 1.9x.

**His angle:** part two of his Niko video, if the condition holds.
**Format:** sit-down, 8-12 min, no gameplay of his own.
**Footage:**
- short, credited clips of the Giorgio Gallo scene;
- GTA 4's ending (credited clip or Rockstar's own trailer);
- a clip of his first Niko video.

**Weak points (first):**
1. **Three channels have answered the same question:** GTAUnvaulted and Jason Pixel (both 8 Dec), and SECTION VI (17 Dec). The December Niko takes look cooled (Jason Pixel 1.9x, 12 views an hour; Gaming Investigators 0.7x). SECTION VI's is the fresh exception.
2. His first Niko video may already answer it.
3. Niko's peak was 20-23 Nov (the cutscene uploads at 1-2.9M; gamgamfruit 409K-594K).
4. It sits close to theory-lane idea #12, "What Niko Became".

**Titles (variants):**
- "What Happened To Niko?"
- "What Did Niko Do In 2012?"
- "Niko's Missing Years"
- "Did Niko Bellic Ever Escape His Old Life?" (**Velio title tool, 052**)
- Not used: the tool's "What Happened to Niko Bellic After GTA 4?" is nearly Jason Pixel's title.

**Locked prediction (30 days after posting, if made):** **1,000-4,000, point 2,000** (lowered from draft 3's 1,500-5,000 after the database showed the third answer and the cooled December takes).
- Basis: a sequel to his 9,949 video, arriving after three other channels answered it.
- **Low pre-mortem:** SECTION VI's or Jason Pixel's video becomes the answer people find.
- **High pre-mortem:** he finds a GTA 4 detail nobody has used, and the Niko audience returns.

---

### 5. No pick under the bar. Attached: the early layer's one lead, "Could AI Have Made GTA 6?" | sit-down news | NOT A CARD: take it or drop it within days | **V, narrowly**
**Why it isn't a pick:** one ordinary YouTube proof, his weakest lane (PC and AI news) and gate C unmet. It is attached because it is the only thing the early layer caught that nobody in his niche had copied, and it expires within days.

**Source tag, V (narrowly):**
- **The story came from Velio.** His database's 3-day scan, sorted by views per hour (call 054), surfaced DarkViperAU's "Epic Games Thinks AI Can Build GTA 6? Rockstar Disagrees."
- **Our files didn't have the story.** A Grep of `X:/Claude Projects/GTA 6/research/**/*.md` for "Sweeney" and "Epic Games" finds only Game Awards store links and a creator code.
- **The case for V+:** the AI-and-GTA-6 lane is already his. `JOBS.md` has the 10 Nov AI Ports Short (posted as "GTA 6 PC Won't Take A Year!!") and the 30 Nov "Claude Had A Rule Already" Short script, and the angle below leans on that research.
- **And this is a news catch, not a format catch.** It is a 2.4M channel's upload. Whether a YouTube search would also have shown it was not checked (the block flag).

**The question:** Epic Games' COO says AI could build a GTA 6-sized game in months, with humans only checking that it's fun, and Epic's CEO Tim Sweeney backed him. Could AI really have made GTA 6? (All of this is per the web search summary in `raw/web/epic-ai-2026-12-18.md`. The quotes haven't been read on the outlets' pages yet.)

**Proof and timing (early layer):**

| Source | Channel / outlet | Views | Date | Note |
|---|---|---|---|---|
| [Epic Games Thinks AI Can Build GTA 6? Rockstar Disagrees.](https://www.youtube.com/watch?v=x_LiC3BT7FY) | @darkviperau (2.4M implied) | 117,869 | 16 Dec | posted 04:00 UTC 16 Dec, so under 2 days old when 054 ran (00:39 UTC 18 Dec, `raw/session-times.md`); 2,026 views an hour per Velio's field. Its 1.5x rests on an implied median of 79,868, but the Trending tab's real medians for this channel run 79.9k-180.1k: about its usual, too fresh to call. The only GTA channel on it in his database (066, 067) |
| Press coverage | PC Gamer, Dexerto, Notebookcheck (two pieces), TweakTown, ESPN (URL only), GameRiv, Power Up Gaming (dated 15 Dec) | - | mid-Dec | headlines only, from one search summary |
| "AI slop" rants | @scrubing (two videos), @geauxburns | 961, 597, 482 | 15-17 Dec | titles only: scrubing's two are about fan modders, geauxburns' is a general "GTA VI vs AI Slop" rant; none names Epic; 0.3x, 0.3x, 1.1x |

- **Started:** about 15 Dec (the earliest dated piece found).
- **GTA channels on it:** 1 in his database in 7 days (DarkViperAU), not counting the "AI slop" rants.
- **Size so far:** 117,869 on YouTube, plus 8+ gaming-press pieces (from one search summary that warned some results were low quality).
- **Verdict: EARLY (my label).** It isn't rising on GTA YouTube (1 channel, not 3), and the one big channel that covered it is too fresh to read.

**His angle:** he has already covered the other half of this story.
- Our 30 Nov research found fans built unofficial PC ports of GTA 6 after the leak (C43, his video 48).
- Two of those ports' own credits say "much of this fork's code was written with Claude Code" (`GTA 6/research/pc-news-short-2026-11-30/CLAUDE-FACTS.md`).
- So AI has already touched GTA 6 once: it helped fans move a finished game, not make one.

His take covers three things:
- what Epic actually claimed, read first-hand;
- the gap between porting a game and making one;
- Take-Two's own line that generative AI had "zero part" in GTA 6. That comes from a wccftech headline, and its date still needs checking.

**Format:** sit-down news, 8-10 min, no gameplay of his own.
**Footage:**
- Epic's and Take-Two's words as cards, from the articles once read;
- Rockstar's trailers;
- press headlines rebuilt as cards;
- the port footage his video 48 already used, if he wants it. It is a leaked build; his call.

**Weak points (first):**
1. **His own PC and AI news is weak.** "GTA 6 PC Situation Is Getting Out Of Hand..." has 1K (channel tab). Our 30 Nov notes say the last PC Short sat around 2.5K (CLAUDE-FACTS). This lane hasn't paid on his channel.
2. **One YouTube proof, and it's an ordinary one:** DarkViperAU at about its usual. Being early means no outlier yet, and also no proof the topic travels.
3. **Shelf life:** the story dates from about 15 Dec. If he can't record by about 21 Dec, drop it.
4. **The quotes aren't read first-hand.** Vogel's and Sweeney's words, and the date of Zelnick's "zero part" line, come from a search summary. They get read on PC Gamer or Dexerto before any script (the broken-premise lock).
5. **Not checked:** YouTube search (the block flag), Reddit and Instagram. The channel count rests on his database alone: 247 channels, rows to 17 Dec.
6. **It's about a tech executive, not the game.** Whether his audience cares is untested.

**Titles (variants):** no Velio help call was left (all three were used).
- "Could AI Have Made GTA 6?"
- "AI Can't Make GTA 6"
- "Epic Says AI Could Make GTA 6"

**Locked prediction (30 days after posting, if he takes it and posts by ~21 Dec):** most likely **500-4,000, point 1,500**.
- Basis: his news takes range from 294 (rumor) to 5.6K at 23 hours (Is Dying), and his PC video sits at 1K. Being early on a fresh story, with an angle from his own port coverage, lifts it above the PC video. The weak lane holds it down.
- **Low pre-mortem (<500):** he posts after the story has died, or it reads as tech news to a gaming audience.
- **High pre-mortem (50K+):** "AI vs Rockstar" becomes the week's argument, and his "AI already ported it, it couldn't make it" line is the one people share.

---

## Other near misses
- **The Gliding Man / Mount Kalaga mystery (V+; C41).**
  - **Heat:** it is RISING. 7 channels posted on it in 6 days (Q18). His database's Gliding filter returned 9 rows (039), fewer than Mystery 30, Lucia 30, Niko 24 and Radio 21.
  - **WantedGator:** a channel of about 2,740 subs (implied), with implied medians of 2,612-2,923. Four Gliding Man videos from 11 to 17 Dec got 60,481 (22.5x), 56,896 (19.6x), 17,800 (6.1x, a day old) and 11,785 (4.1x). Its Radio Riddle video (16 Dec), which ties into the same mystery, got 82,944 (30.9x).
  - **Others:** Jetroy got 357,455 on 29 Nov. This week gta6sol's phone and TV mysteries ran at 13.6-26.6x.
  - **The format question:** Velio's structure tool (051) read three of WantedGator's transcripts (the Radio Riddle one was missing).
    - It called them "investigation-led, not mainly a recap format", quoting "I went back up to Mont Kalaga, read through the log books again and drove every road between the towers" and "Of course, I had to test this."
    - The same answer says a sit-down recap is "a viable **adaptation**". But "these examples do not prove that recap-only production performs equally well", and it would have to use credited community evidence and his own analysis.
    - So a recap is possible but unproven. It would make him the 8th channel on it in a week.
  - **Why it's not new:** it has been in our bank since 19 Nov (`eggs-lore-2026-12-02/CARDS.md` row 13: pitched, never made).
  - **His own numbers:** his egg and lore uploads got 262 and 56.
- **The "hidden Chapter 2 ending":** Rifle Gaming 446,476 (10 Dec), Chosen Tarnished 149,232 (15 Dec), Jaac 42K, and Rifle's Chapter 1 version 26K. But Rifle's own description says it is a missed scene, not an update. It is also a secrets reveal, and his secrets and eggs videos got 56-262.
- **"Jason & Lucia are dating in real life":** Etalk 56K and Reacting 24K this week. It is thin, and it is gossip about real people.

---

## Kill log (all 56 candidates; full rows with numbers in `CANDIDATES.md`)
| # | Candidate | Where it went / why it's out |
|---|---|---|
| C1/C4 | Criminal profile / hidden scores | merged into card 3 |
| C2 | The relationship meter and the breakup | split: the Lucia argument became card 1; the meter as a graded system folded into card 3 |
| C3 | GTA 6 and real life (psychosis, relationships, fame) | became card 2 after the checks. The "relationships" video is a TikTok reaction. The "psychosis" and "famous" rows Velio showed in English are Brazilian (Portuguese originals). The live question this week is the blame |
| C5 | Activity/vehicle tier list | his own "All Levels Of" Cars 157 and Robberies 225 |
| C6 | What GTA 6 tells us about Online | the same subject as video 51 (unlisted) |
| C7 | Niko part 2 | became card 4 (conditional) |
| C8 | Chapter 4 freezes your money | the money lane is video 44's; a guide genre, peak 21 Nov-5 Dec |
| C9 | Club VIP: every outcome | one channel; a choices guide overlapping 53/T1 |
| C10 | Lucia prison what-ifs | its scenes feed card 1's footage, and codevice / constantgta are card 1's proof; single-action what-ifs were ruled out on 10 Nov |
| C11 | Mandy what-ifs | a repeat of video 45 |
| C12 | Rockstar expanding the map | a repeat: video 50's SCRIPT covers the map (Donkin quote, Liberty City report), and the matching upload has 294 views. The lead proof (felipeperigo2) is Portuguese |
| C13 | Six stars / who decided you can't escape | not posted, but already a job: `six-stars-2026-11-20` has been waiting on his OK since 20 Nov. Velio says the topic still draws ("You Can't Escape 6 Stars In GTA 6...WHO DECIDED THAT!?", pEsiu_Lnj7Y, @imanimcnorton., 344,925 on 2,830 subs, 26 Nov). **Worth reviving that job** rather than pitching it again. Card 2 leaves the six-star beat to it |
| C14 | Feeding NPCs to alligators | a stunt/play format; challenges were dropped on 5 Dec |
| C15-C19 | Dying / refunds / money glitch / bad story / not a GTA game | repeats of 52 and 54 |
| C20-C21 | Every ending / Valentina | repeats of 53 and T1 |
| C22 | GTA 5 vs 6 | his 17.7k CAN'T video owns it, and video 28 was shelved as a repeat (FEEDBACK 14 Nov). DarkViperAU's "Why GTA 6 Feels Nothing Like GTA 5" (921K, 4 days) shows it's alive, but it would be his repeat |
| C23 | Best/secret cars | a repeat of 42 |
| C24-C25 | Hunting vs banks / robbery methods | beats for 44 ($/min), not videos |
| C26 | Working out | a repeat of 39 |
| C27 | Following NPCs | a repeat of 41; a play format |
| C28 | Secret locations / quests | repeats of 40, 49 and the side-quests talk |
| C29 | 30 secret mechanics listicle | owned by Glooby / MrRoflWaffles (1.9M, 2.5M this week); his own tips/guide videos: 14 Mistakes 3.7K and Complete Guide 121 on the channel tab (JOBS logged 3,767 and 105 earlier) |
| C30 | Police system | covered by the six-stars job |
| C31 | Lucia actress at the Game Awards | news done by big channels; casting is video 43. Used inside card 1 |
| C32 | What happens after the story | a repeat of 54 |
| C33 | PC port | a repeat of 48 |
| C34 | "5 separate games" / skits | a skit format |
| C35 | Speedruns | a play format |
| C36 | Hidden Chapter 2 ending | see "Other near misses" |
| C37 | Jason & Lucia dating IRL | see "Other near misses" |
| C38 | "Perfectly balanced game with no exploits" (Spiffing Brit 3.4M) | exploit comedy; the money-glitch angle is 52's |
| C39 | Hidden garbage empire (Sonny Evans 649K) | one channel; a realism-detail video, close to his flopped detail lists |
| C40 | GTA 6 Online release date leak (TGG 618K in YouTube search Q13) | the Online lane is 51's |
| C41 | Gliding Man / Mount Kalaga mystery (V+) | see "Other near misses": the winners are in-game investigations, and a credited recap is unproven; in our bank since 19 Nov; his egg videos 262 and 56 |
| C42 | The rest of the mystery cluster: radio riddle, hidden photos, clone, meteorite, Four Horsemen, phone tap (WantedGator 82,944 radio; gta6sol 241,080 meteorite on an implied median of 265; codevice 24,113 clone) | all in our files (THEORY-IDEAS #7 radio, eggs-lore and egg-recheck); the same investigation format |
| C43 | PC port race (miko 343,298; heyitscameron 219,292; Techquickie 528,432 from a YouTube search; leonidafiles23 several, including 24/7 live trackers) | a repeat of 48; his PC video 1K |
| C44 | GTA 6 Online delay (DarkViperAU 230,578 in search, 228,649 in his database; TGG 616,676 in his database, the same video as C40's; InkTV 47,164) | the Kotaku "summer 2027" report is beat D16 in 54's claim sheet; the Online lane is 51's (unlisted) |
| C45 | "What's the point of making money" (Hyxx 1,851,495, 25 Nov; maxsettings 19,534; brogan2k 7,527) | already used: `missing-2026-12-09` research and 54's D11 |
| C46 | "Dying / disaster / quitting" (Spazzo 740,754; brogan2k 89,512, a 1,517.2x that is noise on a median of 59; Craszy 111,412) | a repeat of 54 (his Is Dying 5.6K at 23 h) |
| C47 | Story-meaning takes: Mattia (TGG 303,128), Raul and Valentina (Craszy 202,567 and 208,246), "written by 10 year olds" (latro-me 142,913), the hard-drive theory parts 2-3 | the T1/T2 theory lanes and 53 |
| C48 | Rockstar's NDA (eufalla 845,555, 4 Dec) | one channel at 5.0x; NDA material already sits in the casting research (43) |
| C49 | "After the story doesn't work" (roddy_game 758,278, 9 Dec) | a repeat of 54 / C32 |
| C50 | Lucia meets Mandy what-ifs (renzigta6 309,617; mrbossftw 402,868) | a play-test what-if; the Mandy lane is 45's (C11) |
| C51 | Epic Games: "AI could build GTA 6 in months" (DarkViperAU 117,869, 16 Dec) | **slot 5's early lead (V, narrowly)**: not a pick; take or drop within days |
| C52 | "Who tipped off the cops in GTA 6" (Jason Pixel 796,341, 26.6x, 4 Dec) | one outlier, 14 days old, titled "MYSTERY SOLVED"; its one copy (apexfilmshq, 8 Dec) got 454, and his database has no newer video on it (063, 30 days) |
| C53 | "We were WRONG about [character]" (Craszy Raul 202,567, 199.7x; Jason Pixel; TGG's Mattia variant) | folded into card 1 as its format and a title variant; Raul and Valentina are T1/T2 theory material (C47) |
| C54 | "12 Types Of GTA 6 Players" (Berserker 24,961, 11.3x, 11 Dec) | one channel; a list format like his flops |
| C55 | "Ultimate GTA 6 Activity Tier List" (Formats tab: samtheashen 113.9k, 166x) | 0 "Tier" titles in his database in 14 days; his "All Levels Of" videos got 157 and 225 (C5) |
| C56 | Investment guides (hazardoushdtv 300,535, 4.3x, 15 Dec; harmnone 653.9k on the Trending tab) | the money lane is 44's, and $/min needs his own HUD play, against his no-gameplay ask |

## What Velio added (and didn't)
**Source tags, strictly:**
- **The slot-5 early lead is V, narrowly:** a news catch by his database's 3-day scan sorted by views per hour (054), in a lane that is already his. It is not a pick.
- **Cards 1, 2, 3 and 4 are V+, so both pitches are V+.** Card 2 was V in draft 4. The re-check found its topic (the "Tetris effect" thread) in our 9 Dec topic check, and the concept text typed into 031 named it.
- **The month-long sweeps of his database produced no V.** Every cluster they surfaced was already in our files or already made (C41-C50).

**Added:**
- one place to see a month of GTA 6 long-forms with each channel's median beside them;
- the criminal-profile and Lucia-relationship clusters, and in his database two small-channel Lucia winners (codevice, constantgta) plus card 1's closest look-alike (howleonidovich);
- the "what GTA 6 does to people" run, through a concept search (call 031) that keyword search missed. It led to card 2's blame angle; the topic itself was already in our files;
- **the early layer's one lead (slot 5):** a 3-day scan by views per hour (054) showed a fresh news story only one GTA channel had covered, 2-3 days after it broke. The same scans re-dated every other card;
- **real medians on the app's Trending tab** (e.g. Berserker 2.2k, jasonpixelgta 30k), which the connector's saved-database rows don't carry;
- quick repeat checks (map expansion, six stars, the Niko question answered three times);
- **his database is fresher than the global one** (rows to 17 Dec, against 13 Dec), and its `views_per_hour` shows which fresh rows are moving (SECTION VI 3,503 an hour at 0.2x);
- **the help tools earned their calls:**
  - 051, structure breakdown: answered the Gliding Man format question in one call by reading transcripts, which the browser route had failed at twice. The winners are investigation-led; a credited sit-down recap is "viable" but unproven;
  - 052, titles: five titles adopted as marked variants and one rejected;
  - 053, hooks: card 1's hook option.

**Didn't:**
- **A new topic from the month-long sweeps of his database.** Their clusters all matched our bank, so over a month the database worked as a confirmation tool more than a discovery tool. The one new story (slot 5's lead) came from the 3-day scan.
- **Early formats from the app tabs.** The Trending tab ranks proven videos: its newest row was 6 days old, its 8 topics' top videos were 8 days to a month old, and 4 of the 8 are in our kill log. 17 of the Formats tab's 18 templates have proof from outside GTA. Its one GTA proof is a tier list, a format his channel flopped on and that no channel in his database used in 14 days.
- **Fresh data from the global database.** Its newest crawled upload is 13 Dec, so Dhruv Rathee (15 Dec) and the CNN remarks came only from YouTube and a web search. `resolve_youtube_video_link` returns the same database numbers, not fresher ones (checked on 3 videos).
- **Reliable medians.** They are per-row snapshots and sometimes unstable: latro-me ranges from 321 to 16,084, and gamgamfruit's two rows imply 383 and 6,117. The top of every multiplier list is tiny-baseline noise: apexfilmshq 6,481.9x on an implied median of 293, gta6sol 3,726.1x on 27, mcxvi03 495.9x on 50, brogan2k 1,517.2x on 59.
- **Full lists.** Saved-database queries stop at 20 rows whatever `rowCount` says.
- **Language flags.** It shows Portuguese and Turkish titles translated into English without saying so.

**Did Velio shorten the research?** About even on the month sweep. The early layer (about 15 minutes, 05:35-05:50 PKT: two app tabs, 14 scans, one web search) produced the run's only V, an unpitched lead. One keyword call returns a month of peer long-forms with medians, so discovery was faster than YouTube search. But its freshness gap, the translation and median checks, and repeat-checking every database cluster against our files used that time back. The structure tool saved the most time, on the one question the browser couldn't answer.

## Cold-read fixes (gate J)
`COLD-READ.md` (Sonnet, on draft 1) listed 20 must-fix items, all applied in draft 3. `RECHECK.md` (Sonnet, on draft 3) confirmed all 20 resolved, found no wrong number, and raised 11 new items. All 11 are applied here:

| RECHECK item | Fix in this draft |
|---|---|
| a | Card 2's proof heading is "Proof the argument is live" |
| b | "Hate-motivated" cut; the police wording is quoted as reported |
| c | "Livestream" cut |
| d | Five named outlets vs three that say "video games"; the remarks' date marked unconfirmed |
| e | "Plays GTA 6 every day" and "a young guy" cut |
| f | The GTA Assassin's figure is "when read on 17-18 Dec" |
| g | Card 1's outlier line corrected (Gypsy is 186K at 8.7x), with the new small-channel rows |
| h | Zak X, FATE and Weeknight Wanted marked "judged by title only" |
| i | "Little competition" cut |
| j | Card 3 states which part of C17 is GREEN and which is AMBER |
| k | "The police response" dropped from card 2's angle (it stays with the six-stars job) |
| small | the searches file's "16 searches" updated; C29's two sets of figures reconciled; the Crime System runtime given as 6:06-6:07; the flag check redone and the block flag disclosed; "6 hours old" anchored to ~23:30 UTC 17 Dec; "peak 18-27 Nov" now says the biggest guides |

The earlier draft-1 fixes stand as listed in draft 3 (see `COLD-READ.md`).

`RECHECK-2.md` (Sonnet, on draft 4) found every table figure, quote and the WantedGator mapping correct, and listed 10 must-fix items and 7 nits. All are applied in this draft:

| RECHECK-2 item | Fix in this draft |
|---|---|
| 1 | Card 2 re-tagged V+ (the Tetris-effect thread was in our 9 Dec file, and 031's concept text named it) |
| 2 | 051's verdict is now quoted in full: investigation-led, and a credited sit-down recap "viable" but unproven. "Settled" is cut |
| 3 | "Biggest cluster in his database" is cut; the title-filter counts are given (Gliding 9 against Mystery 30, Lucia 30, Niko 24, Radio 21) |
| 4 | Every minute-level time now has a source: `raw/session-times.md`, extracted from the session log. Card 2's order follows the log, and SECTION VI's age is anchored to the 23:47-23:52 UTC Niko searches. The searches file's Q-Online line already gave 00:19:48 UTC |
| 5 | The research time is taken from the file's real save time |
| 6 | "Three small-channel Lucia winners" is now "two" (codevice, constantgta) |
| 7 | The header no longer says "none of it is his own play": cards 3 and 4 reuse his earlier uploads, and the Niko video's picture source is unchecked |
| 8 | The searches file's "Phrasing tally" now lists the database title filters and the early-layer calls, matching gate C |
| 9 | Card 2's angle marks the criminal profile as card 3's topic |
| 10 | "Trailer 1 opens on her prison interview" is cut, and Colion Noir's "weak so far" is now "its channel's usual is unknown" |
| nits | Card 4's header is "(lore)". Card 2's first title notes elninoen's "GTA 6 Is Getting BANNED". AFGuidesHD is 33K-136K. The floors bullet includes 050 and the flatten rule is described exactly. C40 and C44 name their sources (one TGG video). The searches file says "19 searches plus the Online search". Card 1 counts four Lucia takes plus itstedbrooks on the relationship |

`RECHECK-3.md` (Sonnet, on draft 5's new parts) found every early-layer number correct and listed 10 must-fix items and 6 nits. The advisor's last call found four more. All are applied:

| Item | Fix in this draft |
|---|---|
| R3-1 | The research time is set from the file's save time after the last edit |
| R3-2 | Trending: "8 topics 2-4 weeks old" is now "their top videos are 8 days to a month old", read off the tab's own rows |
| R3-3 | Only 4 of the 8 Trending topics are in the kill log; the other four are named for what they are |
| R3-4 | "18 PC and mod channels" now rests on a written title rule, with the counted and left-out channels listed in `raw/velio/pc-mod-channels-2026-12-18.md` |
| R3-5 | The "WRONG about [character]" format is EARLY (2 channels on characters), not RISING; TGG's title is a variant, not the wording |
| R3-6 | Jason Pixel's 702,234 on 27 Nov is cited to `LANDSCAPE.md` line 7, and is "the first found", not "started it" |
| R3-7 | Card 4 counts at least 9 Niko channels in 14 days, not 6 |
| R3-8 | Colion Noir's 51,397 is no longer called "big" |
| R3-9 | The "AI slop" rows are described from their titles, and only two are about modders |
| R3-10 | "All 18 templates come from outside GTA" is now 17 of 18 |
| R3 nits | The raw tab files' read times now match the session log (00:35 and 00:36 UTC); the early layer took about 15 minutes; ESPN is marked URL only; C52's reason is sourced to 063; "wide in the gaming press" is now "8+ pieces from one search summary". "Weakest of the four cards" stays correct, because slot 5 is no longer a card |
| Advisor 1 | Fresh-row multipliers are no longer read as verdicts. The GTA Assassin's answer did about its usual (164,934 on the watch page against an implied median of 169,937), so card 2's point goes back to 3,000. Snapshot ages are no longer worked out from Velio's views-an-hour field, which doesn't fit a lifetime average (DarkViperAU's 117,869 ÷ 2,026 would put the video's age past the query time); ages now come from posting time and query time. DarkViperAU's 1.5x sits on an implied median, while the Trending tab's real medians for that channel run 79.9k-180.1k, so it reads "about its usual, too fresh to call" |
| Advisor 2 | The Epic lead's V got the same test as card 2: our files have the AI-and-GTA-6 lane (the 10 Nov AI Ports Short, the 30 Nov Claude Short). V holds only narrowly, for the story. It is a news catch, not a format catch |
| Advisor 3 | Slot 5 is "no pick under the bar" again, with the Epic story attached as an early lead, not a card |
| Advisor 4 | EARLY is marked as my own label; the hub's rule defines only RISING. The Trending file's 87 copied rows of 147 are stated |



---

## Pass 2: push (18 Dec, the hub's "push Velio harder" order)

**What was done for this pass.**
- **Velio:**
  - 13 more database scans of his list, 068-080, all over the last 7 or 14 days. One was a 7-day sort by views per hour with a 3x floor; the rest were title filters (Michael, Rockstar, Point of, Problem, Cult, Vice City, Killer, Dying, Mandy, Online, Update, Dead).
  - The hub's saved copy of every app tab (`research/velio-trial-2026-12/raw/velio-app-tabs-2026-12-18.md`) was read; the app itself wasn't reopened.
  - 2 help calls on finalist card 2: titles (081) and hook (082). Help calls used: **5 of 8** (051-053 and 081-082). Pass 2b used the other 3 (086 titles, 088 hook, 089 structure), so all **8 of 8** are spent.
- **YouTube Data API**, label `afterhours-velio18` (`raw/api/`, the numbers in `raw/api/API-NUMBERS.md`):
  - 2 `videos` reads of his last 30 uploads;
  - 3 searches, which is this Pacific day's whole cap: Mandy serial killer, GTA 6 vs Vice City, GTA 6 blamed;
  - 3 `videos` reads of those results.
  - That is 305 units. The original brief banned the AW research key. The hub's 18 Dec message granted this label in the same script, so the ban is lifted for this label only.
- **Web:** 3 searches (`raw/web/pass2-searches-2026-12-18.md`): the PC-port takedowns, the Mandy theory and the December patches. Only result titles and the search tool's summary were read.
- **Gate B, Instagram, cards 1 and 2** (`raw/instagram/pass2-gate-b-2026-12-18.md`): 10 loads in his Chrome, pace.sh before each, muted, tab closed, no block flag.
- **One more Velio read:** a transcript snippet of his own Niko video (083), to settle card 4's condition. It is not a help tool and not a full-transcript analysis.
- **Kill-log recheck:** every Pass 1 kill that said "the lane is video N's" was rechecked against `JOBS.md`.
- **Advisor:** one call before ranking and one before the report.
- **Not done:**
  - (the Sonnet cold read ran and found 7 defects, all fixed in place);
  - card 2's CNN premise is still unread first-hand;
  - the Mandy clues come from search summaries, not the articles.

### The bar, in numbers: his own base rate (gate A, redone from exact API counts)
The source is `raw/api/his-last-10-2026-12-18.json` plus `his-uploads-11-30-2026-12-18.json`, his last 30 uploads, read 18 Dec.
- **Median of his last 10 uploads: 647.** Every locked number below is given as a multiple of it.
- **Sit-down takes on GTA 6 news, people or controversy: 20 uploads.**
  - 14 of 20 passed 647 (70%).
  - 7 of 20 passed 5,000 (35%): RISKIEST 34,798; CAN'T 17,723; DIRTIEST 13,591; Mandy Drama 12,479; Crime System 10,758; Niko 9,949; Is Dying QUICK 5,651. That last one was about 25 hours old when read (posted 16 Dec 23:56 UTC, read 18 Dec 01:03 UTC).
  - The 6 below 647: NPC AI 357, Travis Scott 594, Collector's Box 568, Game Informer 305, Map Bigger 138, the Rumor video 294.
  - Since launch: 5 of 6 passed 647 and 3 of 6 passed 5,000.
- **Lists, guides, egg videos and clip compilations: 8 uploads.** Only 1 of 8 passed 647 (14 Mistakes, 3,781). The other 7 got 56-262.
- Wolverine (158) and Cyberleek (194) are left out as off-topic or unclear.
- **What the three post-launch winners share:** each is a person or a controversy, posted while the outside conversation was at its peak, with his take on it:
  - Niko: launch week;
  - Mandy: the streamer drama;
  - Is Dying: about 7 days after Spazz's 740,754.
- **What the losers share:**
  - news that bigger channels had already finished (Manni 1,859);
  - a crowded race (PC 1,000);
  - a rumour (294).

**How each probability below is built:** it starts from the sit-down base (70% to pass 647, 35% to pass 5,000) and moves only for a reason that's written down.

**Velio's freshness, measured:** the same morning, Velio showed his Is Dying at **2,570** (075). The API said **5,651** for the same video at 06:03 PKT (the API log). Velio's count is behind by about half on a day-old video, so a multiplier on a fresh row reads low. Velio also shows his channel median as 167 (082), while my last-10 median from the API is 647, so its "15.4x" for Is Dying is not his scale. Older rows match within 2%: RENZI 309,617 in Velio against 315,342 from the API.

### The ranked list (Pass 1's cards merged in; highest probability of views first)
EARLY means he can still be among the first three GTA long-form channels on it, or the wave's newest videos still beat their channel's usual. LATE means 3+ GTA channels have already done it and the newest ones run at or under their usual.

| Rank | Idea | Tag | Timing | Locked point (30 days) | × median | Passes 647 | Passes 5,000 |
|---|---|---|---|---|---|---|---|
| 1 | Card 1: Is Lucia The Real Villain? | V+ | EARLY | 3,500 (range 2,000-6,000) | 5.4x | about 75% | about 35% |
| 2 | Card 2: GTA 6 Is Getting Blamed (post within ~3 days; premise check first) | V+ | EARLY | 3,000 (range 1,500-8,000) | 4.6x | about 70% | about 30% |
| 3 | **NEW P2-1: Is Mandy A Serial Killer?** | V+ | LATE | 2,000 (range 1,000-4,000) | 3.1x | about 65% | about 20% |
| 4 | Card 3: GTA 6 Is Judging You | V+ | LATE | 2,000 | 3.1x | about 60% | about 15% |
| 5 | **NEW P2-2: What's Left Of Vice City? (faceless VO compare)** | V | LATE | 1,500 (range 500-4,000) | 2.3x | about 55% | about 15% |
| 6 | Slot 5 lead: Could AI Have Made GTA 6? (lapses ~21 Dec) | V, narrowly | EARLY | 1,500 | 2.3x | about 55% | about 10% |

**Plainly:**
- The bar is cleared, so there is a pick: card 1 first, or card 2 if he can post it within about three days.
- **Nothing here is likely to be a "banger."** Even the best has about a 1-in-3 chance of 5,000+, and his history makes beating his Mandy Drama's 12,479 unlikely for any of them.
- The two new cards are real, but both are LATE and sit below Pass 1's top two.

**What changed for Pass 1's cards:**
- **Card 4 (What Happened To Niko?) is dead by its own condition.** Its condition was whether his "Why Niko Bellic Is In GTA 6.." already covered the 2012 line. Velio's transcript snippet of that video (083) opens on it, his words: "I haven't killed anybody since 2012. Since 2012, crazy. So what has Niko been doing since GTA 4?" Michael De Santa (C61), its planned alternative, stays a near miss.
- The other cards' points are **unchanged**. They are restated as multiples, with probabilities added.
- **Card 1, gate B done, and negative:**
  - Instagram had no results for "gta 6 lucia villain" or "lucia prison gta 6".
  - "lucia gta 6" (48 posts) and #luciagta6 (24) are clips and news. Sampled: 12 likes; 436 likes for "Manni L. Perez wins Best Performance".
  - The argument lives on YouTube (Gypsy 207K, codevice 176K, howleonidovich 79K, per card 1), not on Instagram.
  - That's a note, not a kill. The point stays.
- **Card 2, gate B done:**
  - The Dhruv-vs-GTA 6 violence argument has run on Indian Instagram since launch day: thebasedindian, 19 Nov, 909 likes ("Dhruv Rathee is now opposing GTA 6 over its violence"). So on Instagram it's a month old.
  - "gta 6 violence" returns nothing there, so the CNN remark couldn't be checked on Instagram.
- **Card 2 on YouTube, from the API on 18 Dec:**
  - Colion Noir's [CNN Guest Blames GTA 6 for the Milwaukee Mosque Attack… Seriously?](https://www.youtube.com/watch?v=mFBpXfLNXEk) is at 52,640, up from 51,397. It was posted 17 Dec 01:29 UTC.
  - Several Shorts joined on 17 Dec, about 1,000-1,500 each: GG Talk "The News Is Blaming GTA 6 and Gamers Love It"; Slickingyt "Florida Man Blames GTA 6 for His Crimes"; GTAHOLIC "Michael Jai White Blamed GTA".
  - On GTA long-form it's still one channel (The GTA Assassin). Still EARLY; wider on Shorts.
- **Card 2's titles and hook from Velio:**
  - Velio title tool 081:
    - "Why Is GTA 6 Getting Blamed?"
    - "Does GTA 6 Make People Violent?"
    - "The Problem With Blaming GTA 6..."
    - "GTA 6 Is Dangerous... Apparently"
  - The tool grounded "...Apparently" in brogan2k's "GTA 6 Is a 'Disaster'... Apparently" at 1,517x. That ratio is noise on a median of 59 (C46).
  - **Hook option (Velio hook tool 082, its direction 3, word for word):** "Dhruv Rathee asks why people copy what they see on screen. A CNN guest reportedly blamed GTA 6 for the Milwaukee mosque attack. Those aren't the same claim. I cover GTA 6, and I want to separate a question about influence from an allegation about a specific attack."
  - The tool's read of his own Is Dying opening: it states the live backlash at once and then qualifies it ("Now, I don't know if this is real"). It suggests naming the specific allegation sooner.

### NEW P2-1. Is Mandy A Serial Killer? | sit-down theory take | CARD | **V+** | LATE
**The question:** players found a severed finger in Mandy's sink and a cleaver in her car; one guide adds bleach, duct tape and wire. Rockstar hasn't commented, and the press calls it unconfirmed. Is she a killer, a red herring, or a Rockstar joke? (Sources: web search summaries in `raw/web/pass2-searches-2026-12-18.md`. The articles were not opened.)

**Why him:** his "GTA 6 Mandy Drama Is Insane" (12,479) is his best upload since launch. The video 45 kill (C11/C50, "the Mandy lane is 45's") is reopened, because 45 was posted and won, and it was about the actor drama, not in-game Mandy.

**Proof, read honestly:**
- **Long-form theory takes (Velio 077, 14 days):**
  - only one clearly beat its channel's usual: perfectenrager, [The DISTURBING Lore Behind Jason Avoiding Mandy](https://www.youtube.com/watch?v=9Rx9U873QSk), 11,662, 5.8x;
  - lancentraltv's 2,797 (1.27x) and gta6sol's 775 (1.11x) ran about at par;
  - the rest ran under: gtaunlockedpremium 6,573 (0.52x), lancentraltv's other one 1,655 (0.71x), and apexfilmshq's four at 0.11-0.69x.
- **The big long-form Mandy numbers are play tests, not takes:**
  - RENZI, [What Happens If LUCIA Meets MANDY in GTA 6?](https://www.youtube.com/watch?v=OrbCJ3Dsik0), 315,342 (API);
  - mrbossftw's "What Happens If Lucia Meets Mandy" video, 402,868 (C50).
- **The biggest Mandy numbers of all are Shorts** (API search): ObbersGTA, [Lucia's Perfect Revenge on Mandy](https://www.youtube.com/watch?v=bgze4XxzbUQ), 11,827,409; Fora Do Lobby (Portuguese), 3,446,159; Kyno (Portuguese), 1,510,775; Kuza's Moves, "Mandy's Darkest Secret Finally Exposed", 331,187. All four run 30-64 seconds (API durations). Velio's database is long-form only, so it can't see these (C68).
- **Serial-killer context (Velio 074):** 8 videos from 7 channels in 14 days, mostly at or under their usual. T5G's "I Found GTA 6's Most Dangerous Serial Killer..." has 461,857 (API, 7 Dec).

**Timing, LATE:**
- The theory dates from launch week: the Kotaku live blog on 18 Nov, per our egg-recheck `WEB-SWEEP.md` B10.
- His database shows **6 GTA channels** and 10 videos with "Mandy" in the title in 14 days (077), and the newest takes run at or under their channel's usual. The wave's peak was launch day: apexfilmshq's "Can You Romance Mandy in GTA 6? (And the Creepy Secret Ins..." got 1,899,204 on 19 Nov on a channel whose median is 293 (6,481.9x, files 036-037).

**Source tag, V+:**
- **Our files already had the theory:** `egg-recheck-2026-11-19/WEB-SWEEP.md` B10, and `side-quests-talk-2026-11-23/TALK-LIST.md`, which kept it out as a Chapter 1 spoiler.
- **Velio added the second wave:** the channel count and each channel's ratio against its usual. Those ratios kept this number down. A plain YouTube search shows 11.8M and 3.4M Mandy videos (both Shorts) and would have inflated it.

**Risks:**
- It's a Chapter 1 spoiler; his spoken spoiler warning stays.
- It's unconfirmed, so it's framed as "players found", never as fact.
- It's the same format as card 1, so pick one first.
- His Mandy winner drew on streamer drama, a different crowd.
- Shorts may already have fed the curiosity.

**Locked prediction:** 1,000-4,000, point **2,000** (3.1x his median). About 65% to pass 647, about 20% to pass 5,000.
- **Why:** the sit-down base (70% and 35%), plus his own Mandy title; minus LATE, minus the at-par results of other channels' Mandy takes.
- **Pre-mortem:** if it flops, it's because the people curious about Mandy got the clues from a 30-second Short, or because the title reads as a second drama video.

### NEW P2-2. What's Left Of Vice City? (GTA 6 vs 2002's Vice City) | research-led faceless VO compare | CARD | **V** | LATE
**The question:** is the Malibu Club still there? Tommy's mansion? Little Haiti? maxsettings' opening says viewers "keep asking the same things" (its transcript, returned by Velio 081).

**Why him:** his GTA 5 vs 6 compare, "CAN'T", got 17,723, his second-best ever (12 Sep). Pass 1's C22 kill rested on that video owning the GTA 5 vs 6 lane (kill log line 546). A Vice City compare is a new question in a lane he won.

**Proof (Velio 073 and the Trending tab):**
- maxsettingsyt, [GTA 6 vs Vice City: What's Left of Tommy's City?](https://www.youtube.com/watch?v=OsZHHIfqDI0): 1,308,766, 240.5x, 3,150 subs, median 5,442, 28 Nov. A small channel won big on the topic alone.
- Its Part 2: 110,013 (20.6x, 6 Dec).
- The GTA Assassin, [Vercetti Estate & Malibu Club Removed from GTA 6?](https://www.youtube.com/watch?v=V8Fy1upeb7I): 376,812 (1.67x, 10 Dec).
- zaccoxtv, "40 Vice City Characters HIDDEN in GTA 6!": 461,435 (5.6x, 12 Dec).

**Timing, LATE:**
- 5 GTA channels on the compare topic in 14 days. The 073 filter returns 8 channels, but 3 are unrelated: a jewelry heist, a free car and Vice City Nextgen walkthroughs.
- The outlier is 20 days old.
- The newest, craszygta's (5,296, 0.85x, 14 Dec), ran under its usual. 12 Dec was split: zaccoxtv at 5.6x, mrbossftw at 0.29x.
- The API search "GTA 6 vs Vice City" over 14 days found no newer compare.

**Source tag, V:**
- Velio's Trending tab surfaced it. Pass 1 set it aside as "needs his own play".
- Our files had no Vice City compare: "Tommy's City" and maxsettings appear nowhere in `GTA 6/research`.

**Risks:**
- It needs GTA 6 footage at each spot (his PS5) plus 2002 footage, against his "don't touch the game" preference.
- The eggs-lore video that carried the Tommy portal egg got 262.
- CAN'T was a pre-launch hype video.

**Locked prediction:** 500-4,000, point **1,500** (2.3x). About 55% to pass 647, about 15% to pass 5,000.
- **Why:** a proven compare lane and a 1.3M on a 3,150-sub channel; minus LATE, minus his faceless-VO lane being unproven since launch, minus the footage cost.
- **Pre-mortem:** it arrives a month after the wave, and the people who wanted the tour already watched the 1.3M.

### The hub's four examples, by name
| Example | Verdict |
|---|---|
| hyxx "What's the Point of Making Money" (1.9M, 118x) | out: C45; the money point is already beat D11 of 54, posted |
| maxsettings "GTA 6 vs Vice City" (1.3M, 240x) | **in: card P2-2** (V, LATE) |
| roddy "After the Story Just DOESN'T WORK" (758K) | out: C49; that is 54's subject, and a 54 sequel needs a new fact (C59 found none) |
| Jason Pixel "Who Tipped Off the Cops (MYSTERY SOLVED)" (806,282 by API) | out: C52; one outlier, and its one copy got 454 |

### "The lane is N's" kills, rechecked against JOBS.md
| Kill | Lane | N's state | Verdict |
|---|---|---|---|
| C6, C40, C44 (Online) | 51 | unlisted by him 9 Dec; his "more story" rumor (50) got 294 | stands, for that reason (C62) |
| C8, C24-25, C56 (money) | 44 | no edit job yet | stands: $/min needs his HUD play, and his own 54 calls money useless once you have the cars |
| C11, C50 (Mandy) | 45 | posted, won (12,479) | **reopened: P2-1** (in-game Mandy, a new question) |
| C12 (map) | 50 | 294 | stands |
| C15-C19, C32, C46, C49 (dying / after the story) | 54 | posted 16 Dec, 5,651 in under 2 days | a sequel needs a new fact; C59 found none |
| C22 (GTA 5 vs 6) | CAN'T; video 28 shelved | won (17,723) | stands for GTA 5 vs 6; P2-2 is a different compare (2002 Vice City vs 6) |
| C33, C43 (PC) | 48 | 1,000 | stands; C60 is a near miss |
| C20-C21, C47 (story theories) | 53, T1, T2 | not posted (53 waiting on his OK) | stands as repeats of open jobs |
| Card 4 (Niko 2012) | his Niko video | posted 21 Nov, 9,949 | **dead**: that video opens on the 2012 line (083) |

### Pass 2 candidates C57-C68 (rows also in `CANDIDATES.md`)
| # | Candidate | Where it went |
|---|---|---|
| C57 | GTA 6 vs Vice City compare (maxsettings 1,308,766, 240.5x) | **card P2-2** |
| C58 | In-game Mandy: "is she a serial killer?" (6 channels, 10 videos, 077) | **card P2-1** |
| C59 | A sequel to 54: "Rockstar's answer" (the Rockstar-plans cluster, 069: Spazz 740,754; slancity "Rockstar Just Revealed What They Changed" 63,975, 5.6x; lcloaded three at 7.4-9.1x; plus, from 078, hazardoushdtv's "GTA 6 Online is About to Be INSANE... Rockstar Has BIG Pla..." 193,111) | out: no new fact. The December patches fix bugs (three mission blockers, autosave). The Online delay is beat D16 of 54. Spazz's "shocking announcement" is the 20 Nov $3.79B first-day sales news, per its own transcript (Velio 082). Vague "Rockstar plans" titles are the kind of rumour that got him 294 |
| C60 | Take-Two vs the PC ports (DMCA on Leonida 24 Nov and VIctory 1 Dec, thousands of repositories; "biggest hammer yet"; leonidafiles23 "#1 Build Just Got Taken Down" 21,259, 14.4x) | near miss, **U**: 48 already covered the takedown (`pc-drama-longform-2026-11-30/READ-ALOUD.md` line 122); his PC videos got 1,000 and 1,097; point if made ~1,000 (1.5x) |
| C61 | Michael De Santa's return (SECTION VI 249,813, 2.3x; 5 channels in 14 days, 068) | near miss, **U**: already in `theory-2026-12-15/THEORY-IDEAS.md` and `why-jason-didnt-jump-2026-12-15/EVIDENCE-V3.md`; a theory video's premise; the other 4 channels' Michael videos are small (068); card 4, which it was going to back up, is dead |
| C62 | GTA 6 Online, "everything we know" (078: 20 rows from 18 channels in 7 days, the cap; berserker 17,810 at 8.0x; DarkViperAU 228,649 at 0.89x) | out: crowded, and his Online (51) and future-content (50) attempts failed |
| C63 | Serial killers in GTA 6 (074: 8 videos from 7 channels, mostly at or under their usual; trex10nyson 1,691,316, 23 days old) | context for P2-1; LATE |
| C64 | Cult / Gliding Man, latest (072: ytgrid 429,269, 6.5x; WantedGator 17,800 in under a day) | out: still C41/C42, in-game investigations |
| C65 | "The Map of GTA VI Before and After The Story" (v_falls_v 682,738, 22.9x) | out: play footage; after the story is 54's |
| C66 | "Rockstar Keeps Making Us Rob the Same Jewelry Store" (codenamereddragon 6,236, 11.9x) | out: one small channel; the jewelry-store money is 44's lane |
| C67 | "The Problem With GTA 6's Police Cars" (ishotz 72,338, 358x) | out: one channel, built on its host's job as a police-car outfitter |
| C68 | Mandy "dark secret" Shorts (ObbersGTA 11,827,409; Fora Do Lobby 3,446,159; Kyno 1,510,775; Kuza's Moves 331,187) | not this brief (long-form); a lead for the Afterhours faceless Shorts log, the hub's call |

### What Velio did in Pass 2 that our usual research would not have
1. **It found the one new topic:** the Vice City compare, from the Trending tab, with a channel median that shows a 3,150-sub channel getting 1.3M (240.5x). Our files had nothing on it.
2. **It stopped an inflated pick.** Its ratios against each channel's usual showed that other channels' Mandy takes mostly did their usual (0.11-1.27x, one at 5.8x). A YouTube search shows 11.8M and 3.4M Mandy Shorts, which would have pushed Mandy to the top.
3. **It counted the waves fast.** The 14-day title filters gave channel counts for EARLY and LATE in minutes: Mandy 6, Vice City 5 on the topic (8 in the filter), serial killers 7 (8 videos), cult 5, Michael 5, and Online 18 channels in 7 days, which hit the 20-row cap.
4. **It closed two leads.** Card 4 died on his own Niko transcript (083), which Velio returned for his video. And the hook tool's transcript showed that the 740K "Rockstar CEO" video's announcement is the 20 Nov sales news, which closed the 54-sequel idea (C59).
5. **It gave card 2 titles and a hook** (081, 082).

**What it didn't do:**
- Its counts trail: about 45% of the true count on his 1-2-day-old video.
- It's long-form only, so it can't see Mandy's Shorts.
- Card 2's blame wave came from YouTube and the web, not Velio.
- Pass 2's only V (Vice City) is LATE.
- **No banger came out of it.**

---

## Pass 2b: his ask (18 Dec ~06:50 PKT, Affan typed it here): "a theory tinfoil hat video related to the plot story... such as the valentina explained video i had in mind or a mattia tauro character explained video", then "I need to record asap so give me the best shot idea using your research and velio combined"

### THE PICK: "Why Is Valentina Still Alive In GTA 6?" | sit-down story theory | **U** (Velio refreshed it) | the fate angle is EARLY, the character is LATE
**The question players still ask:**
- Valentina sold Raul out, then vanished after Chapter 4.
- The game never gives you a mission to go after her.
- So where is she, what is her tie to Fuentes, and why did Rockstar keep her alive? The tinfoil part: what that means for where the story goes next.

**What the research shows** (our 15 Dec theory lane, `GTA 6/research/theory-2026-12-15/`, plus today's Velio):
- **The demand is measured, from viewer comments under GTA 6 story videos** (`TOPIC-TALLY.md` lines 140-143):
  - "All the endings are bad, Valentina is still alive." (2,486 likes)
  - "We havent killed valentina yet. This story isnt over till she is gone." (2,267 likes)
  - "She snitched on Raul and vanished after Chapter 4, and we never even got a mission to go after her. What happened to her?" (232 likes)
  - Under Craszy's video: "I want a dlc with Jason and Lucia to take down Valentina" (152).
- **The motive is taken. The fate is open.**
  - Craszy's [The REAL Reason Valentina Betrayed Raul in GTA 6](https://www.youtube.com/watch?v=a2XtEZuvIio) owns the motive: 208,246, 149.4x its usual, 10 Dec (Velio 084). It was 150,424 on 15 Dec, so it's still climbing.
  - Velio's 30-day "Valentina" filter over his 247 channels (084) has no fate video. The rest are Jason Pixel's [Everyone Is WRONG About Valentina](https://www.youtube.com/watch?v=P7BCDlwjkhE) at 40,505 (0.74x, 11 Dec), apexfilmshq at 350 and 165, and stoicgta's DLC rumour at 66.
- **This was already our #2 theory pick on 15 Dec**, behind the ending, which is now video 53 (`STRESS-TEST.md` § 2: "Where Is Valentina?").

**Velio's title options** (086; Velio's own pick is the first one here, its #2):
1. "Why Is Valentina Still Alive in GTA 6?"
2. "What Happened to Valentina in GTA 6?"
3. "GTA 6: Valentina's Story Might Not Be Over"

No Valentina-fate title exists to copy. Velio built these from the 186x-380x "Lucia in prison" character-consequence titles.

**Talking points** (theory points are attributed, never stated as fact):
1. **What the game shows.** Raul, tortured on his houseboat: "It was Valentina" (`VIDEO-TEARDOWN.md` line 60, quoting the Jason Pixel Raul video). After that, she's gone.
2. **The Fuentes tie.** One guide says Andrea's post-game call links her to Fuentes (`LORE-GPT.md` line 15). A 158-like comment says it's a text with a photo of Valentina and Camila before the last mission (`STRESS-TEST.md` § 2). **Check which it is in your own save before you say it.**
3. **The theory comment** (249 likes): "Who moves you to a 5 star hotel - Valentina. Who cleans your money - Valentina. Who freezes your bank accounts - Valentina. Who throws you under the bus" (`TOPIC-TALLY.md` line 142).
4. **Where she goes next, tinfoil:**
   - SECTION VI's hard-drive video says Valentina appeared in GTA Online first (Mr. Faber) and points her toward Online (`VIDEO-TEARDOWN.md` line 41). Say "reportedly", or "SECTION VI says".
   - A small Reddit thread, read second-hand and not first-hand, asks whether her voice actress is teasing DLC.
5. **His take:** why leaving her alive is deliberate. Then hand the viewer the job: "Where do you think she is?"

**Before he records** (each is quick):
- **His own save:** does any ending let you deal with her? Is the Fuentes reveal a call or a text?
- **The hard gate is NOT passed.** The live-research rule wants an API + watcher topic check before recording, and this label's API searches open again at 13:00 PKT. Velio 084 only covers titles with "Valentina" across his 247 channels in 30 days (no fate video there), so it is not the gate. Recording before 13:00 is his call.
- His spoken spoiler warning stays at the open.

**The title rests on a save check.** "Still alive in every ending" and "no mission to get her" come from viewer comments, plus LORE-GPT's "her later fate is not shown". Nobody here has checked them first-hand. If his save shows any way to deal with her, the title is "What Happened To Valentina In GTA 6?", which survives either answer.

**Locked prediction:** 1,200-7,000, point **3,000** (4.6x his last-10 median of 647). No fate video exists yet, so the demand is comment likes, not a proven video. About 75% to pass 647, about 30% to pass 5,000.
- **Why it's up:**
  - an open question with measured demand (2,486 and 2,267 likes);
  - the character's one deep take ran at 149.4x;
  - his best format since launch is a character question (Niko 9,949).
- **Why it's held down:**
  - Jason Pixel's Valentina take ran under its usual (0.74x), so her name alone doesn't carry;
  - Valentina was thin on Reddit (`STRESS-TEST.md`: the biggest dedicated thread was 12 upvotes, second-hand);
  - his rumour video got 294, so it must stay on in-game evidence and not drift into DLC news.
- **Pre-mortem:** it flops if the title reads as another "why she betrayed Raul" (Craszy owns that), or if the video spends its middle on DLC speculation.

**Against the Pass 2 list:**
- Card 1, Lucia villain (3,500), keeps the higher point, but it's a character-judgement take, and its exact shape exists (howleonidovich, Gypsy 207,282).
- For the tinfoil plot-theory lane he asked for, this is the best shot.

### Mattia: not the pick
- **The biggest Mattia videos:**
  - TGG's [You Missed the Point of Mattia in GTA 6](https://www.youtube.com/watch?v=3IDlLhmNQcM): 303,128, 0.43x, 15 Dec (Velio 085).
  - Dan Allen Gaming's "Raul Reveals the Truth About Mattia Scene" is a scene clip, not a take: 227,929 on 563,000 subs (`LANDSCAPE.md` line 24).
- The small channels' Mattia videos got 23-348 views (085), and "Kat" titles 23-104 (087).
- The open question, how Kat and Mattia knew the drive was being watched (`LORE-GPT.md` line 38), has no measured comment demand behind it.
- The top related comment is a joke: "All the problems could have been avoided if we just kept doing coke with Donnie in the bathroom instead of messing with Mattia" (4,590 likes, `VIDEO-TEARDOWN.md` line 80).
- Point if made: ~1,200 (1.9x).

Velio calls: 084 (Valentina, 30 d), 085 (Mattia, 30 d), 086 (title help, Valentina), 087 (Kat, 30 d). Help calls used: **6 of 8**.


### Pass 2b, the script (18 Dec ~06:50 PKT)
- **The title is his pick: "Where Is Valentina?"** His brief was a short recap, then theory on two questions: where she is now, and why she's still alive.
- **Script:** `X:/Claude Projects/GTA 6/research/why-jason-didnt-jump-2026-12-15/SCRIPT-WHERE-IS-VALENTINA.txt`, copied to `X:/Claude Projects/Exports/GTA-53-WHERE-IS-VALENTINA-RECORDING-SCRIPT.txt` and sent to his phone.
  - About 1,385 of his words plus 19 clips or texts, roughly 8:30-9:00 (an estimate).
  - It reuses the video 53 evidence: the dossier, EVIDENCE-V3 and CLAIM-SHEET-RV.
- **Checks:**
  - A Sonnet cold read found 15 defects, all fixed.
  - The advisor found 5 more in the changed lines, all fixed. No second cold read ran on those changes.
- **What Velio did for the script:**
  - 088 (hook help) cut the comment's setup and put "where" first. That change went in.
  - 089 (structure) said the only Valentina breakout is Craszy's (208,246, 149.4x), so there is no shared winning formula. It advised an order of exit route, then destination, then the competing theory, then who protects her. The script already had that order, so nothing changed. Its suggestion to show the spoiler warning on screen was not taken (his rule: the warning is spoken, whole, at the open).
- **Not done:** the API + watcher topic gate (the label reopens at 13:00 PKT), Instagram on Valentina, and his save checks (listed in the script).

---

## Pass 3: the 19 Dec re-check (Main Brain: "is Valentina still the best shot?")

**Asked by:** the Main Brain hub, relaying Affan: re-check Valentina against what works on GTA 6 YouTube now, using Velio and vidIQ. Give 3 ranked titles, each marked evergreen or dated. He records 3 only if all 3 are safe from going stale, otherwise the top 2. Then stop and wait for his pick.

**Sources used today (19 Dec):**
- **Velio:** free queries only. `raw/velio/093-100` covers his 246-channel database, searched by title for Valentina, Expansion, DLC, Lucia, Mandy and Theory (090-092 were rejected calls). Velio's newest row is dated 18 Dec 11:00 UTC, so its data is about a day behind. No Velio help calls were used: the 8 the hub allowed were all spent on 18 Dec (051-053, then 081-089). Velio itself refused none.
- **vidIQ:** 4 outlier searches and 1 transcript, 25 credits in all (`raw/vidiq/003-007`; 002 was a rejected call).
  - The account now shows 15 credits left: 0 renewable and 15 add-on, renewing 17 Jan (`raw/vidiq/008`).
  - vidIQ's credit log (`raw/vidiq/009`) lists 10 charges on 19 Dec, 50 credits in all: 25 are this session's, and the other 25 (five searches at 18:26 UTC) came from another caller on the same account. 65 at the start minus 50 = the 15 shown now.
- **YouTube API**, label `afterhours-velio18`:
  - 3 searches: map expansion, "where is valentina", hollow earth;
  - 7 reads of 1 unit each.
  - The numbers read are copied into `raw/api/API-NUMBERS.md` (19 Dec section), and the vidIQ rows into `raw/vidiq/VIDIQ-NUMBERS.md`.
  - Today's searches are used up for Pacific 19 Dec. Files are in `raw/api/*-2026-12-19.json`.
- **Not done:**
  - no Instagram pass on the new finds;
  - the claims in the DLC wave are not checked first-hand;
  - Spazz's "Rockstar Just Responded to the Lucia Hate" (1,416 views) is not checked.

**His base rate is unchanged:** the median of his last 10 uploads is 647 (`raw/api`, 18 Dec). His newest uploads: "GTA 6 Is Dying QUICK...." has 5,803 (16 Dec), and the Manni casting video has 1,887 (`raw/api/his-last-12-2026-12-19.json`).

### Verdict: Valentina holds #1, and nothing I found beats it for his channel
- **The biggest rising wave is "what comes after GTA 6"** (DLC and map expansion).
  - IGN has 443,621 views (17 Dec), InkTV 164,486 in under a day (18 Dec), Hazard 104,713 (18 Dec).
  - But it's tied to rumours and dates, at least 21 channels in his database are already on it since 30 Nov (each query returns at most 20 rows), and his own rumour video got 294.
- **The hottest evergreen lane is story theory, and Valentina sits inside it.**
  - SECTION VI's named theories:
    - [Hard Drive Theory](https://www.youtube.com/watch?v=Y69EcYCD7ps): 3,667,902;
    - [Pt. 2](https://www.youtube.com/watch?v=q4WCIIBGDdM): 288,549;
    - [Pt. 3](https://www.youtube.com/watch?v=BwpVtUISZwM): 275,557 (API, 19 Dec);
    - [Raul's Son Theory](https://www.youtube.com/watch?v=3rKZ7QBuQaY): 230,343 (API, 19 Dec);
    - [Niko 2008 Theory](https://www.youtube.com/watch?v=R8RZusv9Tg8): 35,784 in about a day (Velio 100).
  - Mingo Atlas, [GTA 6 KILLED the Wrong Couple](https://www.youtube.com/watch?v=vZoi2GKe9Pk): 210,477 on a 2.6K-subscriber channel (vidIQ 003, API).
  - perfectenrager, [Why Lester CAN'T Hack The Hard Drive](https://www.youtube.com/watch?v=Z4oxJ_lj3Fk): 12,570, 10x (17 Dec, Velio 100).
- **Hollow Earth is not ranked.** It's still producing: press x to doubt has 160,348 at 84x (17 Dec; API and vidIQ 003). But it's a dated discovery wave built on in-game exploration (my read of the titles), and he records sit-downs. Mandy theory is late too, and this week's Mandy takes ran under their usual: gtaunlockedpremium 6,573 at 0.52x (Velio 099).

### The 3 ranked titles

**1. Where Is Valentina?** | EVERGREEN | not a wave: a steady character lane where this title is still open | **script ready** | found by the YouTube API topic check, vidIQ and Velio queries
- **Locked number unchanged:** 3,000 (range 1,200-7,000), 4.6x the 647 median.
- **Demand is still rising.** Craszy's [The REAL Reason Valentina Betrayed Raul](https://www.youtube.com/watch?v=a2XtEZuvIio) (10 Dec):
  - 208,246 on 18 Dec (Velio);
  - 221,697 on 19 Dec (`raw/api/videos-valentina-2026-12-19.json`).
- **Correction to Pass 2b:** "no fate video exists yet" is now out of date.
  - Vice Radio's [Valentina Has To Return In GTA 6 Story DLC](https://www.youtube.com/watch?v=aSvEHNLEV7I) (16 Dec) is a fate video. It has 2,725 views on 631 subscribers, 3.8x, and it is framed around DLC.
  - Sokker Gaming's [The Text That Changes Valentina's Story](https://www.youtube.com/watch?v=amUp2hTD8nE) (27 Nov, 76,061 views, 87x) ends on a "Where Did Valentina Go?" chapter (09:38 in its description, API read) and says where she went "is still open" (transcript: vidIQ 005).
- **Sokker is not a premise conflict, but it flags one script line.**
  - It shows the same photo text our script uses ("political connection", taken two months ago), so the Camila clue is no longer new to its 76K viewers. Our new part is where she is now and why she's still alive.
  - Sokker gives "helping her hide money" to Jason and Lucia talking it over, not to Andrea on a call. It also asks viewers when the text arrived for them, so the timing may vary.
  - Our script says Andrea, on a call, after the credits (lines 23-26 and 35; source: `VALENTINA-DOSSIER.md` line 37). Save check 6 is now added to the script and to the phone copy in `X:/Claude Projects/Exports/`.
- **No "where is she" title found as of 19 Dec, about 18:30 UTC.**
  - API search: 50 results since 1 Dec, and Craszy's is the only Valentina title.
  - vidIQ "Valentina GTA 6" this week (006): only Vice Radio is about Valentina.
  - vidIQ lists only breakouts, so a small new upload wouldn't show up there. The pre-record check (API plus the watcher topic check) still has to run on the day he records.
- **Optional title shape** (Velio 100): SECTION VI's "(The ___ Theory)" tag, e.g. "Where Is Valentina? (The Senator Theory)". Use it only if he likes it.

**2. Is Lucia The Real Villain?** | EVERGREEN | EARLY by the 18 Dec tag (the character format) | needs a script | card 1 from Pass 2, Instagram pass already done
- **Locked number unchanged:** 3,500 (range 2,000-6,000), 5.4x.
- **Order:** this is a near tie with #1 (3,500 against 3,000, with overlapping ranges). Valentina goes first because its script is ready to record now. That's a reason about recording order, not a claim that it will get more views.
- **New this week:**
  - AFGuidesHD, [Lucia Can Actually Betray Raul and Jason](https://www.youtube.com/watch?v=Dk_ghhNQigU) (15 Dec): 112,593, 3.6x. This is a fresh in-game hook: in a mission she can abandon them.
  - ZelexFPS, [Lucia & Bret's Secret Dialogue](https://www.youtube.com/watch?v=2tKyGF1pe0w): 134.5K in 20 hours, 8.9x (vidIQ 007).
  - hafugogaming, [Jason and Lucia's Messed Up Love Story](https://www.youtube.com/watch?v=zLTTaL69kDw): 7,806, 28.9x (Velio 098).
- **19 Dec note:** no new "villain" take since 12 Dec among the newest 20 Lucia titles in his database (Velio 098).
- **Against it:** the exact shape already exists (howleonidovich 78,995; Gypsy 207,282).

**3. Is Mandy A Serial Killer?** | EVERGREEN | LATE | needs a script | card P2-1 from Pass 2
- **Locked number unchanged:** 2,000 (range 1,000-4,000), 3.1x. About 65% to pass 647, about 20% to pass 5,000.
- **Why it's third:**
  - His own "GTA 6 Mandy Drama Is Insane" has 12,481 (API, 19 Dec), his best long-form since launch. But that video was about the actor drama, not the in-game character.
  - The big in-game Mandy numbers are play tests, not takes: renzigta6 317,882 at 179x; mrbossftw 394,893 (Velio 099).
- **Against it:**
  - This week's Mandy takes ran under their channels' usual: gtaunlockedpremium "Mandy Is Hiding a DARK Secret" got 6,573 at 0.52x (12 Dec); apexfilmshq got 59 (17 Dec).
  - The question is already asked by lancentraltv ("SECRET EVIL SERIAL KILLER", 2,808) and gta6sol ("Serial Killers: Top 5 Ranked (Mandy Has Zero)", 775).
  - It's the weakest of the three.

**Dated extra, not ranked: What Comes After GTA 6?** (DLC and map expansion) | DATED (rumours and news) | the biggest wave, still rising, but crowded
- **New lock, set 19 Dec:** 1,500 (range 400-5,000), 2.3x. About 55% to pass 647, about 15% to pass 5,000.
  - Basis: his news-type sit-downs got 294 (rumour), 1,000 (PC) and 5,803 ("Is Dying"), and the wave is crowded.
  - That's under Mandy's 2,000, which is why it's not third.
- **Proof:**
  - TGG, [Rockstar Discusses Cut Content & Hints at GTA 6's Future](https://www.youtube.com/watch?v=QvcOqyhkXg8) (30 Nov): 1,134,366.
  - TmarTn2, [Rockstar's Singleplayer Expansion DLC Plans](https://www.youtube.com/watch?v=3m5VwWMXhfA) (3 Dec): 1,275,530.
  - Slurm, [20 Year Plan](https://www.youtube.com/watch?v=W3TMGR9f02g): 350,431, 95x.
  - IGN, [What To Expect in 2027](https://www.youtube.com/watch?v=HOR_xO1lbws): 443,621.
  - InkTV, [Players Just Found A Map Expansion!?](https://www.youtube.com/watch?v=HjkyriN_b1Y): 164,486.
  - Hazard, [Rockstar Just Revealed What Comes After GTA 6](https://www.youtube.com/watch?v=iiC7BmPkGVQ): 104,713. This is almost the same title, from 18 Dec.
- **Against it:**
  - at least 21 channels in his database are already on it (Velio 096-097);
  - its claims are rumours (InkTV's description: "None of this is confirmed");
  - a Rockstar announcement or a quiet month makes it stale;
  - his own rumour video got 294.

**How many to record:** none of the three ranked titles is tied to a date, so by the hub's rule ("safe from going stale") he can record 3. Mandy's LATE tag means its wave already peaked, not that it goes stale, but it's also why Mandy is the weakest. #3 (Mandy) is clearly the weakest, so if he'd rather record 2, it's Valentina and then Lucia. The DLC idea is for a quick news upload this week only, and only if he wants one.

_Cold read (Sonnet, 19 Dec): 6 defects and 2 minor items found, all fixed above: credit count, the SECTION VI numbers re-read on 19 Dec, the DLC lock's basis, LATE vs stale, Hollow Earth, the Sokker chapter source, Mandy 12,481, and the Velio file range._

---

## Pass 4: tinfoil theories with proof (19 Dec ~20:20-21:00 UTC; Affan typed it here)

His words: "I don't mind making these type of tinfoil hat videos in fact I think these have the most potential right now ... the more crazy the theory is the more outlandish and potentially even with proof or like semi proof it can definitely work out ... make complete tin foil hat videos but with good proof like so that people don't say that he's just yapping". Memory: feedback-gta-tinfoil-theories-with-proof.md.

**Cut rule (advisor):** a finalist must change how you read the main story or its characters. World mysteries (Hollow Earth, Gliding Man, Four Horsemen, meteorite) pass only if they implicate the protagonists. His "8 GTA 6 Easter Eggs With INSANE Lore" (262, raw/api/his-last-12-2026-12-19.json) was an egg LIST, so it says nothing against a single-theory video.

**Sources this pass:** Velio saved list (raw/velio 101-120: titles Secret, Mystery, Hollow, Cult, Cal, Conspiracy, Connect, Clone, Immortal, Burg, Meteor, Theory, President, Fuentes, Real Jason, Mattia, Zanda, Dead, Ending; "Every Mystery", "Zanda" = 0 rows); Velio global search (raw/velio 121-124: Kat, clone, Mattia, theory); vidIQ outliers "GTA 6 theory" thisWeek (raw/vidiq/010, a refresh of 003; its one new find is Road VI); YouTube API videos reads x4 + 1 commentThreads (raw/api/*tinfoil*, *mattia*, *finalists*, comments-tgg-mattia; API-NUMBERS.md "Pass 4" section); Instagram (raw/instagram/IG-2026-12-19.md). API searches: none run; the label's 3 searches for Pacific day 2026-12-19 were already used (research/deep-research-2026-11-14/yt_api_log.jsonl: map expansion, where is valentina, hollow earth).

### Ranked

**1. Where Is Valentina? — stays #1, script ready.** Already the tinfoil lane (where she is + why alive + the Secret Service / president beat at script lines 75-81). SECTION VI's Faber video (BwpVtUISZwM, 276,239, API) is already folded in at script line 68 ("A popular theory is that Faber is her boss"). Lock unchanged: 3,000 (1,200-7,000).

**2. "Are You Playing The Real Jason And Lucia?" (the clone theory).** The tinfoil: every time you use the chamber, the original stays behind, so the Jason and Lucia you finish the game with may be copies.
- Proof, graded (all REPORTED by players/creators, none checked in our own footage yet):
  - The chamber under the sewage plant: you step in and wake up outside your house, stronger (GTA Vice Snapped description, KhbxJA4Q5h0).
  - The Frampton Islands bunker, code 3612: "a bunker full of bodies" (Code Vice mo4HvR5GMzc); "bodies that look exactly like Jason and Lucia" (GTA Vice Snapped KhbxJA4Q5h0); "Jason's body is in the tank, even when you show up as Lucia" (Trex10nyson bsF_6Th5yfQ); against it, "bodies nobody can agree on" (MCX NHgPkkh84Xo).
  - A repeat test: clone Jason → his body at the spot; clone Lucia → a second body (MCX 1WU6eAovjyM description).
  - Dr. Merle, flushed, walks into the club a week later with no memory (Instagram @jayify5 caption; comment 197 likes).
  - Andrew Node's garage computer, spreadsheet "Source Status" (Code Vice description links).
- SAVE CHECKS before scripting (he plays on PS): film the chamber and the bunker in his own save; does one body appear per use; is Jason's body there when he arrives as Lucia; read the spreadsheet on screen; is the chamber optional (if it is, the "canon" Jason may never have used it, and the video must face that hole).
- Heat (YouTube): Shirrako "Jason Discovers Lucia Is Actually a Clone" 339,970 (26 Nov, 2.63M subs, Velio global 121-124); Trex10nyson 166,260 (28 Nov); GTA Vice Snapped 71,289 (27 Nov; Velio multiplier 154); WantedGator 30,848 (16 Dec; vidIQ 4.9x, Velio 0.50: the two disagree); Code Vice 24,460 (8 Dec; Velio global 54x on 1,190 subs, median 449).
- Heat (Instagram): @jayify5 reel (23 Nov), first of four unlabelled counters 4,849 (likely likes); its theory comment 564 likes.
- Other tellings: at least 7 (above + MCX x2 + SECTION VI "Aliens, Clones, CIA" 75,337). From their descriptions they ask the question ("originals or clones?"); our angle is the STORY consequence: what it means for the Jason and Lucia in the ending.
- Not tied to a date or a news event. Tellings run 26 Nov to 16 Dec; the latest (WantedGator, 16 Dec) is 30,848 (vidIQ 4.9x, Velio 0.50).
- Lock: 2,000 (700-5,000). A guess: proven topic, crowded, his first mystery-theory video.

**DEMOTED (was #3 before the final advisor check): "Kat Knew" (Kat and Mattia's setup; his original Mattia ask).** The game appears to settle it: Craszy's video opens on Mattia's "It was you or us" and says plainly that Mattia knew (Velio transcript snippet, raw/velio/125); the disguise point ("look exactly like him and his girlfriend") is in that same opening; TGG's chapters already ask "Did Mattia Know?" (433,034). Not outlandish, already told. The kept notes: The tinfoil: Kat knew the pickup was a police trap, and her crying on the yacht was guilt. A wilder variant: Kat and Mattia were Giorgio's captives, as Jason and Lucia are in chapter 5.
- Proof (PLAYER'S WORD from comments; check each in a cutscene capture):
  - Kat cries on the yacht and blames "hormones": one comment reads it as "she knew it would be one of the last times she would see Lucia" (1,993 likes); another as guilt, "He knew. Thats why Katarina cries on the yacht cuz she has a guilty conscience" (806).
  - Mattia: "They are expecting me and Kat, so you have to look like us" (comment, 106 likes).
  - "50 Undercover Cops" (TGG chapter title).
  - The captive reading (comment, 133 likes).
  - About Mattia, not Kat: Apex Films, "Whether he knew about the police is never proven" (zXXHHadUJX0). The open question is LORE-GPT line 38 (X:/Claude Projects/GTA 6/research/theory-2026-12-15/LORE-GPT.md).
- Heat: TGG "You Missed the Point of Mattia" 433,034, 1,408 comments (15 Dec, API 19 Dec; Velio 2,628 views/hr on 18 Dec); Craszy "The REAL Reason Mattia Betrayed" 9,433 in ~28 h; luhhaitigta Mattia outcome videos 79,379 / 59,853 (Velio global).
- Gap: no THEORY title leads on Kat. Velio saved "Mattia" (9 rows, raw/velio/117) names Kat only in 3 LanCentralTV clip/guide titles; Velio global "GTA 6 Kat" (30 days) returned 0, which is weak evidence (it used a concept string).
- Instagram: weak; the top post of a "gta 6 kat mattia" search has 1 like (only that post was opened).
- Risk: TGG's chapters already ask "Did Mattia Know?" and "What Did Mattia Actually Know?".
- Lock: 1,200 (500-3,500).

**3 (new). Is Mandy A Serial Killer? (Pass 2 card P2-1, back in).** The tinfoil: the character Jason keeps avoiding is a killer.
- Proof (REPORTED, from web search summaries only, raw/web/pass2-searches-2026-12-18.md; articles not opened): a severed finger in Mandy's sink, a cleaver in her car; one guide adds bleach, duct tape and wire. Rockstar hasn't commented.
- SAVE CHECKS: film the sink and the car in his own save; confirm each object before it goes in a script.
- Why him: his "GTA 6 Mandy Drama Is Insane" (12,481, raw/api/his-last-12-2026-12-19.json) is his best long upload since launch (it was the actor drama, not in-game Mandy).
- Heat: perfectenrager "The DISTURBING Lore Behind Jason Avoiding Mandy" 11,662 (5.8x, Velio 077); Mandy Shorts in the millions (ObbersGTA 11,827,409, API); play tests RENZI 315,342 and mrbossftw 402,868. Long-form Mandy takes mostly ran at or under their channels' usual (Velio 077: gtaunlockedpremium 0.52x and others), so it is LATE.
- Why it was off Pass 4's first draft: I cut it on that Velio 0.52x, the metric that disagrees with vidIQ elsewhere. That is not a reason to drop it.
- Lock unchanged from Pass 2: 2,000 (1,000-4,000).

**On #2 (clones), say in the pitch:**
- The reports conflict. GTA Vice Snapped's opening (raw/velio/125) says the bunker holds three bodies: "a man you just met" (Merle), "one nobody can identify" and "you". MCX says one body appears per chamber use, and another MCX video says "bodies nobody can agree on". His own save decides.
- It costs capture time: he films the chamber and the bunker himself, or uses credited clips. Pass 2 killed C42 for that format; the difference here is that the theory is about the protagonists.
- Not read: Code Vice's "SOLVED" answer and GTA Vice Snapped's "biggest reason it might not be true". Read both (vidIQ transcript, 5 credits each, or watch muted) before scripting.

**Also checked:** Jason Pixel's "Who Tipped Off the Cops in GTA 6 (MYSTERY SOLVED)" 827,518 (4 Dec, Velio 27.4x, raw/velio/127) is the 708K video THEORY-IDEAS cited. It is done at scale, so no pitch. A bare-keyword retry of Velio global "GTA 6 Kat" also returned 0 (raw/velio/126).

**Not done:** the cold read ran before the Kat→Mandy swap and the clone notes (the advisor checked the swap); only one Kat Instagram post was opened; no Instagram pass for Mandy this pass; no API title search for any finalist (searches reopen 08:00 UTC 20 Dec).

### Near misses and drops
- **Mind control theory** (Road VI Q9ttgxVhTpQ, 9,891 in ~22 h on 169 subs; vidIQ 3.4x). It is the freshest theory outlier and links to the Hard Drive Theory. Its clues are described (a page 11 magazine photo, a garage wall note, two bunkers); its link to Jason and Lucia is not. Watch it.
- **Hollow Earth** (press x to doubt GvtHpN2wpmA, 168,627, vidIQ 84x). The hottest single mystery. Jason can visit the Hollow Earth guy (bHKL5J9MJps, raw/velio/103), but it is a side mystery that doesn't change how you read the main story, and at least 6 tellings exist. Cut by the rule.
- **"One billionaire behind every mystery"** (Zanda Burg / Andrew Node threads). The one unified Burg video underperformed: GTA Vice Snapped 1,412 (Velio 0.11). SECTION VI's Elite Theory (35,764) is low next to its Hard Drive series (227,750-3,729,362, Velio). gta6sol's "Who Killed the President Twice?" (9,488, Velio 3.3) beat its median, but it is a conspiracy roundup, not a one-man theory. Not story. Cut.
- **Who's behind Fuentes / the president.** Already inside the Valentina script, and an existing video picks the president (EVIDENCE-V3 line 56). Dropped as a standalone.
- **Done by others:** Mingo Atlas "Killed the Wrong Couple" 211,143; m4actual "Canon Ending Theory" 87,385 (Velio global, 152x); SECTION VI Hard Drive series.
- **Lucia villain** (opinion, not a theory; replaced), Mandy, DLC (dated).

**Cold read (Sonnet):** 11 defects found and fixed (MCX attribution, the 1,993-like comment's reading, the Kat absence claim, the API-closed source, the "optional mission" fact moved to a save check, the unified-theory evidence, the script line 68 quote, the clone-key guides removed, the Hollow Earth reason, the Instagram counters, the Apex/LORE sourcing).

**Credits:** vidIQ 1 outliers call (5) → 10 left (renews 17 Jan). API videos/comment reads: 5 units. Velio help tools: none.

---

## Pass 5: "what exceeded expectations and what didn't" (his idea, 20 Dec PKT) | **V+** | LATE

**HIS CALL (20 Dec PKT, verbatim): "fold it in and script so valentina and gta 6 missing is locked".** Option (a): video 52 is folded in. The script is `X:/Claude Projects/GTA 6/research/missing-2026-12-09/SCRIPT-FOLD-OVERHYPED.md` (status in that folder's README.md). The lineup is now Valentina (53) + this one (52, folded).

**His words:** "things that exceeded our expectations in GTA6 and things that didn't exceed expectation ... either we can make a versus video or we can just make the video about things that did exceed in a separate video of things that didn't ... so 1 tinfoil hat lore type video the best one out of it and then this video or these videos".

**Source tag, V+:** his idea. Velio gave the title searches and six transcript openings (raw/velio/128-147); the YouTube API (1 videos read, 99 comment threads on TGG's video), Instagram and one web search filled in the rest.

**Multipliers below** are Velio's `multiplier` field (views ÷ the channel's median), quoted with the view count Velio computed them on. Small channels inflate them (GTA6 SOL's median is 124), so compare within a channel where possible.

### Answer: ONE video, the debate inside it, with a verdict title. Not two.
- **Pure praise has a ceiling.** The biggest praise-only take found after launch is MrGTA "GTA 6 Is Way Better Than We Expected" at 47,060 (API; Velio 0.61x). DarkViperAU "The Hype for GTA 6 Is Entirely Justified!" 27,394 (API; 0.36x). Two smaller ones did beat their medians: GTA Gossip "GTA 6 Haters Were WRONG About Everything…" 9,872 (API; 2.06x) and Spaces "How GTA 6 Surpassed IMPOSSIBLE Expectations" 1,525 (1.55x). OobaNem's 10,822 (79.6x) is a 2.5-hour upload, like TheDezembro's 2-hour one below; both are quoted with that note. (Before launch, dotc's "GTA 6 details are beyond my expectations" had 67,094, 7 Nov.)
- **On the same channel, the debate beats the praise:** DarkViperAU "GTA 6 Is Apparently the Worst Game Ever Made" 477,311 (API; 5.81x) vs his "Entirely Justified" 27,394 (0.36x). Weak pair: "Apparently" suggests it reacts to the hate rather than joining it (unread), and "Entirely Justified" is a Viper Rambles episode; another Rambles episode ran 0.25x ("This Is My Most Underrated Video"). Spaces "Things Rockstar Got WRONG With GTA 6" 4,939 (4.09x) vs his "Surpassed" 1,525 (1.55x).
- **The verdict question is the biggest title in the lane:** TGG "I Finished GTA 6. Did it Live Up to the Hype? (Spoiler Free)" 1,479,516 (API; 2.77x, 25 Nov). Its opening is a plain finished-the-game review; the two sides show up in its comments. GTA6 SOL "The Worst GTA 6 Takes (From Both Sides)" 10,511 (84.7x on a 124 median, 1 Dec).
- **Instagram:** "gta 6 lived up to the hype" returns no results. "gta 6 overhyped": 24 posts; the 2 opened are a joke reel (@tharealjamore, first counter 7,495) and a bait reel (@paulylong, 1,403); counters unlabelled (raw/instagram/IG-2026-12-19.md). Thin either way.
- So the "exceeded" half rides inside the debate; on its own it would likely be the weaker upload. The stronger reason for one video is in his own files: the "didn't" half already exists twice on his channel (next section).

### Timing: LATE (honest)
- The big expectations rows are all 18 Nov to 4 Dec: NOT Eight Thoughts "GTA 6 is OVERHYPED TRASH (Do NOT Buy)" 956,784 (unread; another channel posted the same title about 6.6 hours later, 12,662); Hyxx "My Biggest Problem With GTA 6…" 318,437 (23.7x); TheDezembro "GTA 6: Overhyped & Underdelivered" 185,765 (2.49x; a 2-hour video); Desplar "We Waited 13 Years for Disappointment" 37,653 (22x).
- December comparables for a 647-median channel: WannabeYT "The WORST Things In GTA 6" 13.6x on 7,281 (Velio; API now 7,584, 13 Dec); Spaces "Things Rockstar Got WRONG" 4.09x on 4,939 (8 Dec). The only "1 month later" title found, GTA VI O'Clock's 65-minute podcast, was 0.66x on 2,867 (Velio; API now 3,367, 18 Dec).
- Nosalgio "GTA 6... I'm Disappointed." 77,970 and Hog Leonidovich "Why GTA 6 DISAPPOINTED Everyone Who Played It" 14,953 are quoted as views only: their Velio multipliers (0.197, 0.025) contradict their views per subscriber (9.18, 6.64).

### The collision with his own videos (the main risk)
- **54 "GTA 6 Is Dying QUICK...."** (posted 17 Dec ~05:00 PKT = 16 Dec 23:56 UTC; 5,804) already said: honeymoon over, story done, no reason to grind, money useless once you have the cars and clothes, waiting for Online (JOBS.md row 54).
- **52 "What GTA 6 is missing"** (scripted; his OK 9 Dec "Yes, with confession"; waiting on his PS5 tests 1, 4, 5 and recording) owns "nothing to buy" and the video 12 confession ("stop that at the root") (X:/Claude Projects/GTA 6/research/missing-2026-12-09/README.md).
- Our kill log already has C45 (money) and C49 (after the story) as repeats of 54.
- TGG's audience puts exactly those two complaints on top: "cant believe they forgot to add the ability to grind so you can buy cars and houses" (1,121 likes) and "once you beat it you feel empty" (1,058) (raw/api/API-NUMBERS.md, Pass 5; 99 threads, relevance order, one video).
- **Two ways out (his call):** (a) fold 52 into this video: 52's nothing-to-buy part and its confession become the "didn't" half, the confession is the receipt no other telling has, and 52 stops waiting as a separate upload; or (b) keep 52 separate, and this video's "didn't" half uses only complaints 52 and 54 don't cover.

### The crowd's lists, to react to (his verdicts, not ours; from TGG's comments and the openings Velio returned)
**"Lived up":**
- The world's detail: "some of the most impressive attention to detail I've ever seen in an open world game" (Spaces opening, raw/velio/147); "the first game in decades that has given me the feeling of astonishment" (55 likes).
- Driving: "feels better than it ever has", said by a critic of the game (Hyxx opening, raw/velio/147).
- Story moments: the restaurant hold-up as "Money for Nothing" kicks in (562 likes); the Chapter 4 workout montage (118).
- The regions: each one feels like "a completely different game because of the vibe", moving "from the Keys to PG to now Vice City" (698).

**"Didn't" (beyond 52/54's ground):**
- Weather: "60 hours in and still haven't seen a drop of rain or a storm", even after the first update (991 likes; player's word, check in his save).
- No hotel or motel to sleep in away from home (241, 210, 130).
- The story: "10/10 game with a 6/10 story and a 4/10 endgame" (37); "the story is unfinished, no closure" (68).
- Professional mode: shooting people in the arms and legs (115).

**Argued both ways:**
- 30 fps: GTA6 SOL frames it as "unplayable, invisible, or something you get used to"; IGN's reviewer "did not care in the slightest" (raw/velio/147).
- Critics vs players: critics 99, tied with Ocarina of Time (many headlines; Metacritic not opened). The user score is lower (5.4 or 5.6 in late-November reports, "about six" per GTA6 SOL), and one outlet calls it review-bombed (raw/web/pass5-metacritic-2026-12-19.md). **Neither score goes in a script until Metacritic itself is read on script day.**

### Title shape and lock
- His long takes since launch: 294 (rumour) to 12,481 (Mandy Drama), with Is Dying 5,804, Manni 1,887, PC 1,000. His long lists: 157 and 262 (raw/api/his-last-12-2026-12-19.json; the Shorts are left out). So this is a TAKE with a verdict, not a ranked list. The versus runs inside (a running score on screen); the title asks the question.
- Title candidates (unscored; no Velio help calls left): "Was GTA 6 Overhyped?" · "GTA 6 One Month Later: Was It Overhyped?" (the only "1 month later" title found ran 0.66x) · if 52 is folded in: "I Was Wrong About GTA 6" / "I Was Half Right About GTA 6" (decided by his PS5 tests, as in 52).
- **Locked guess: 2,000 at 30 days (range 800-5,000).** Basis: Is Dying 5,804 is his closest take; this one is later in the wave and partly repeats 54, which holds it below that.

### Recording plan he asked for
- Tinfoil: **Where Is Valentina?** (script ready). The file in `X:/Claude Projects/Exports/` has save check 6 (updated 19 Dec 23:39); the copy sent to his phone before that does not, so the updated file was re-sent to his phone (20 Dec).
- Plus this one video. The clone-or-Mandy pick is parked.

**Cold read (Sonnet):** 13 defects found and fixed; the final advisor then caught 3 more (the 47,060 "biggest" needed "after launch", the DarkViperAU pair is weak, a December sentence had no support), fixed; the fixes got no second fresh read. The claims ledger's 73 ids predate Pass 5, so it checked nothing here. Fixes listed (the praise-only claim overstated, two Velio multipliers paired with newer API counts, his takes range included a Short, the 698 comment misread as pacing, 30 fps moved to "argued both ways", the "every big row" claim, the save-check-6 contradiction, Metacritic 99 moved out of the players' list, video 54's date, 99 not 100 comment threads, the Instagram caveat, multipliers now labelled).

**Credits this pass:** YouTube API 2 units (1 videos read, 1 commentThreads; no searches); Velio 20 free calls (128-147), no help calls; vidIQ 0 (10 left); Instagram 4 loads (the grid, 2 posts, the "lived up" search; pace.sh before each, no block); 1 standard web search.
