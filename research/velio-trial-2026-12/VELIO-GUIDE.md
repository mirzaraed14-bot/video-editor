# Velio over MCP: what it does and how our sessions use it (hub, 18 Dec 2026)

Affan bought Velio (velio.co, $35/month) on 18 Dec 2026 and added its connector to his claude.ai account. It shows in a
session as the connector named **"Velio"**, tools prefixed `mcp__78f49ecd-f3ce-4ecd-a97f-9ea8b3a8bb8d__`. **A session
started before 18 Dec ~05:00 PKT cannot see it**: connectors load at session start. Load the tools with ToolSearch
(`select:mcp__78f49ecd-f3ce-4ecd-a97f-9ea8b3a8bb8d__search_research_database,...`).

## The tools (one line each)

| Tool | What it does | Writes to his account? | Cost |
|---|---|---|---|
| `search_research_database` | Velio's global video database: keywords (title match) or concepts (semantic), `is_short`, `publishedWithinDays`, sort by relevance / outlier / date. Returns views, subs, channel median, multiplier, engagement. | no | none stated |
| `list_saved_content_sources` | His tracked-channel databases and saved-video folders. | no | none stated |
| `query_saved_channels_videos` | Videos inside one tracked database: filters on date, views, multiplier, duration, Shorts/long. | no | none stated |
| `get_saved_channels_channel_statistics` / `_leaderboard_stats` | Per-channel and list-wide stats for a tracked database (7/30/90-day views, uploads, subs). | no | none stated |
| `get_saved_content_transcript_snippets` / `get_saved_videos_transcript_snippets` | Short transcript snippets from a database or folder (hooks, intros). | no | none stated |
| `get_saved_video_folder_context`, `get_video_folder_memberships` | Saved-video folder contents. | no | none stated |
| `resolve_youtube_video_link` | Metadata for one video URL or id. | no | none stated |
| `get_linked_youtube_account` / `get_linked_youtube_channel_analytics` | His linked channel and its 28/90/365-day views, watch time, AVD, subs (no CTR, no impressions). | no | none stated |
| `get_title_writing_help`, `get_hook_writing_help`, `get_video_structure_breakdown_help`, `analyze_saved_content_full_transcripts` | AI help built on full transcripts from a tracked database. | no | **unknown: see the update below (3 calls per session; full-transcript analysis still banned)** |
| `start_database_creation`, `answer_database_creation_question`, `create_database`, `get_database_creation_*` | Builds a new tracked-channel database. `create_database` costs **80 Agent/MCP credits, about 100 per database**. The tool forbids inventing example channels or answering its questions for him. | **yes** | **banned: Affan's call** |

There is no balance tool, so the Agent/MCP credit balance is unknown until Affan reads it in the Velio app.

## What his account holds (18 Dec)

- **Linked channel: Abundance Wisdom only** (@abundancewisdom, 545K subs). The English channel and Afterhours are not linked;
  that only matters for own-channel analytics, never for research.
- **Tracked databases:** "Celebrity Stories & Behind the Scenes" (`a8ea7e48-c13f-4b3c-9e12-bc1501ac2f18`, 21 channels, made by
  Affan; the live ones are BoltMotivation, Music Media and Pop Flix, the other 18 are small or near-dead) and Velio's default
  "Top 100 Most-subscribed YouTubers". **No database for the English channel or Afterhours yet**, so the title, hook and
  structure tools can't serve those two.
- Saved-video folder "General": empty.
- AW analytics, last 28 days (19 Nov – 16 Dec) against the 28 before: views 9,852,360 vs 10,530,737; AVD 35 s vs 39 s;
  net subscribers 2,255 vs 10,130. Data, not a rule.

## Update, 18 Dec later: Affan made one database per channel himself (in the Velio app)

| Channel | Database | Id | Channels |
|---|---|---|---|
| Abundance Wisdom | Celebrity Stories & Behind the Scenes | `a8ea7e48-c13f-4b3c-9e12-bc1501ac2f18` | 21 |
| English channel (AffanWiz) | Short-Form Creator Growth | `eac22146-47cc-4dd9-9936-99dc3296aab7` | 57 |
| Affan Afterhours | GTA News, Theories & Commentary | `c094308e-bf37-44c6-b195-9dc2c04224c6` | 247 |

His own words when he made them (from the databases' descriptions):
- **Afterhours:** news, theories and tin-foil-hat theories, anything GTA; sit-down formats because they are quick to make
  while he runs several channels; "I don't even have to touch the game because right now I'm not that famous so people
  won't really watch me playing the game"; trending topics, maybe reacting to funny moments.
- **English channel:** not step-by-step tutorials on recreating viral Shorts; "very efficient to make something that I can
  pretty much make daily that's why I like sit down videos so much and just talk"; package that talking so people watch,
  on topics people in the niche actually watch.

**The title, hook and structure help tools** (`get_title_writing_help`, `get_hook_writing_help`,
`get_video_structure_breakdown_help`) are now allowed, **at most 3 calls per session, on finalists only**, and each call is
listed in the report. `analyze_saved_content_full_transcripts` and all database-creation tools stay banned.

## THE POINT OF VELIO (Affan, 18 Dec): catch formats BEFORE they go viral

His words: "the whole point of me buying the ... VELIO subscription, was so that we can catch ideas which are about to go
mainstream, and we can catch it when it's not that popular ... Catch formats before they go viral." So every idea run
starts with the EARLY layer, not with long-proven winners:

1. **Each database's Formats tab, in the Velio app** (`https://app.velio.co/databases/<id>/formats`): "Trending formats from
   outside this database: breakout ideas from other niches, filtered for yours". Each card is a title template, a suggested
   use for our channel and a proof video 3-4 days old with its outlier score (e.g. 18 Dec on the AW database: "[EXPERT] Reacts
   to [SUBJECT] being [ACTION] During [EVENT]!", proof 122x, 1.3M views, 4 days old). Also the **Trending** tab (empty on the
   AW database on 18 Dec, before the 7 new channels synced). **The MCP connector does not expose these tabs.** Read them
   read-only through Claude in Chrome (his signed-in browser): mute the page first, use get_page_text, scroll for more, close
   your tab. Never click Track, Save, Generate or anything that changes his account.
2. **MCP early scan:** `search_research_database` and `query_saved_channels_videos` with `publishedWithinDays` 3-7, outlier
   sort, real views and a real channel median (not tiny channels). A format is RISING when 3+ channels use it inside 14 days.
3. Then proof and the channel's own gates, as before. For each idea say when the format started, how many channels have used
   it, and how big it already is: early is the point.

**Correction after a full read (hub, 18 Dec ~05:40, all tabs saved in `raw/velio-app-tabs-2026-12-18.md`):** the
**Formats** tab is cross-niche LONG-FORM title templates, one channel each, mostly the same proof videos on all three
databases, with a machine-written "use" line that changes on every load. Treat it as a title-shape source, not as proof
that a topic is rising. The real early layer is the **Trending** tab: rich on GTA (~100 videos in 2 months), 32 on
English, EMPTY on AW. So AW's early scan is an MCP scan (last 3-14 days, outlier sort, real medians). The Videos tab's
default view is "posted 7+ days ago", which is not an early view. Reddit is empty until subreddits are added.

**PUSH IT (Affan, 18 Dec, later): "Give me banger ideas that are highest in probability to get views really push it with
velio i want to see if this is actually worth it".** So, from now on:
- The title, hook and structure help tools: **up to 8 calls per session** (was 3), on finalists. Full-transcript analysis
  is still banned, and so is every database-creation tool.
- Read ALL the Formats cards (scroll until no more load), plus the **Trending** and **Reddit (beta)** tabs, on your own
  channel's database AND the other two databases: a format breaking out in GTA or creator-growth can fit AW, and the other
  way round.
- Rank by **probability of views**, highest first, with a locked number for each; never by novelty.

The app also has a **Thumbnail generator** (sidebar) that the MCP doesn't expose; untested, and it may use credits.

**AW database, 18 Dec:** the hub added the 7 channels that carried the day's proof at Affan's request (Real Talent Artists,
Foeko, Wealth Hacker, Wholesome Wendy, SLY, Chris Story, Sunflower Studio): 21 → 28 channels.

## How to search (probed 18 Dec)

- **Use `includedKeywords` + `relevance`** for a topic. `includedConcepts` + `outlier-desc` on "Michael Jackson story" (Shorts,
  30 days) returned 2 Michael videos in 20, the rest unrelated.
- **Ignore the multiplier on tiny channels.** Outlier sort puts channels with a median of 10 to 1,400 views on top
  (multiplier 2,500×). Filter on real views first: our winner bar is **500K+** for Shorts; for long-form, compare with the
  channel's own numbers. Read `median_views` before believing any multiplier.
- **Long-form works better than Shorts.** `includedKeywords: "GTA 6"`, long-form, 14 days, outlier sort, returned 20 on-topic
  videos (e.g. 4.67M on a 50K-sub channel).
- Same blind spot as vidIQ (`research/aw-vidiq-test-2026-12-18/RESULT.md`): a famous name returns big videos ABOUT the person,
  not the same story. Use Velio to find candidate stories and proof, then check the same-story telling yourself.

## Rules for every session

1. Read-only. No tool from the two bottom rows of the table without the hub's written OK.
2. Save every raw Velio result as JSON under your own `raw/velio/` folder; every number in a report is copied from those files.
3. Velio is ONE source. Your channel's own research rules (MAX-EFFORT-GATE.md, its preset docs) still apply in full.
4. Report to the hub, never to Affan directly.
