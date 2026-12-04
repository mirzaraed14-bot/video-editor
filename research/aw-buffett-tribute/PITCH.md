**NOT max effort yet: Instagram is partial (4 keyword searches + 5 posts read: 1-2 phrasings per beat, not 3), and the anchor
test on beat 2's wide shot was not run.** Every other gate item is done (below).

# PITCH: Warren Buffett tribute Short (AW, 2 Dec 2026)

**2 Dec, after delivery: Affan pasted beats 1-6 as his order and changed the ending: "at the end we break the news with a news
clip ... to end it hard".** Done in `SEQ-A-charlie.md` beat 8: CNBC's live break-in (Becky Quick, 1 Dec, BREAKING NEWS banner),
heard: "Warren Buffett, the chairman emeritus of Berkshire Hathaway, passed away peacefully today at the age of 96." The May 2025
ovation is out. Prediction held (90K, 9 %): the ending changes the last 5 s, not the proof or the base rates.

**Pick: SEQ-A "Buffett Still Called For Charlie 💔"** (`SEQ-A-charlie.md`). Runner-up: SEQ-B "His Last Message Wasn't
Money 🥹" (`SEQ-B-last-message.md`). Third: SEQ-C "Buffett's Last Standing Ovation 🥹" (`SEQ-C-goodbye.md`). Killed:
SEQ-D "love" (`SEQ-D-love-killed.md`).

## Max-effort statement (MAX-EFFORT-GATE items 1-7)
- **YouTube searched:** Data API 21 of 25 searches + 57 one-unit calls (23 `videos`, 34 `commentThreads` incl. 1 from cache, some
  of them timestamp hunts inside the full-meeting uploads), per `research/deep-research-2026-11-14/yt_api_log.jsonl`; answers in `meta/`.
  Per beat (dedicated queries + shared ones): the slip 3 (all broad: "...charlie munger", "...emotional", "...final goodbye annual
  meeting"; none names the slip, because the API can't search a moment), one more day 3 ("...one more day with charlie", "...last day
  of your life", "...emotional"), the ovation 3 ("...standing ovation", "...steps down greg abel ceo", "...final goodbye annual
  meeting"), the love line 3; the kindness clip only 1 (SEQ-B, not the pick); creator tributes 2 (since 1 Dec).
- **Instagram (his signed-in Chrome, pace.sh before every load, 9 loads, tab closed; logged in the shared `IG-SEARCH-LOG.md`):**
  keyword "warren buffett charlie munger" → the slip: **4.8M likes / 6.6K shares** (`DGN4tXAoT73`, welfclub, Feb 2025) and
  **2.1M / 5.6K shares** (`C_0xJ3oOsT1`, historyphotographed, Sep 2024); "buffett one more day with charlie" → no results;
  "warren buffett last day of your life" → the lesson line quoted, 1.7K / 772 shares (`DJR4gCJzSFt`, May 2025); "warren buffett
  standing ovation" → 12.7K / 2.5K shares (`DJTPPWQO7Cp`, May 2025); a death-day Buffett + Munger post, 3 h old: 221 likes.
  (The flag `instagram.BLOCKED`, set at 06:34 by another session, was cleared by the hub after its 07:05 probe.)
- **Other tellings / other voices searched:** the 2024 meeting in 3 copies (CNBC's YouTube morning upload `j3qiDOL5V4M`, CNBC's
  7:16:10 livestream `X3wLdzddRtI`, CNBC's own archive); Howard Buffett, Greg Abel, Bill Gates, Tim Cook, Jamie Dimon, Melinda French
  Gates, Michael Burry (all WRITTEN statements, no on-camera tribute yet); CNBC's anchor on camera (Becky Quick per CNBC's clip
  description; SEQ-B); his three children (CNBC special `JG3uvOlCo50`, Jan 2026, not pulled); Susie Buffett (CNN 2013, SEQ-D);
  Munger's final interview (not used).
- **YouTubers (his ask):** at 07:05 PKT (~3 h after the first news uploads at 23:18 UTC) the creator uploads were news reads
  (Aaron Parnas 36,641, Morbid Facts 33,519 at the 07:13 re-read) with no emotional line of their own. So the "bits from YouTube"
  here are Buffett's own: the Charlie moments are the biggest Buffett GRIEF bits found (7.95M, 559K, 250K on YouTube; 4.8M and 2.1M
  likes on Instagram). Bigger Buffett bits exist but aren't grief ("Arriving Home" 5.88M, the hearing joke 3.26M). SEQ-A draws on
  two CNBC events (2024 and 2025 meetings); SEQ-B is the multi-voice option. Re-check creator tributes at build.
- **Downloaded, transcribed, read around the line, frames looked at, audio measured:** every SEQ-A source (the slip twice: YouTube
  2 min + CNBC archive 1 min; one more day 4 min; the lesson 3 min; the 2025 ovation 5 min), plus the CNBC kindness clip for SEQ-B.
  Contact sheets in `projects/aw-buffett-tribute/src/sheets/`. Disputed words got a second model (faster-whisper medium vs medium.en).
  Not pulled: the optional 2023 Warren + Charlie two-shot for beat 3 (a cover the build sources if he wants it).
- **Variants:** 2 hooks and 2 orders for SEQ-A, 4 beat sets (A-D), compared below.
- **Fable advisor:** called before the approach, before committing, and on the final (§ Advisor and cold read).
- **Cold read:** a fresh Sonnet reader judged the files only: 16 defects, 15 fixed, 1 rejected (§ Advisor and cold read).
- **The pull rules:** YouTube went BLOCKED on my 3rd pull (bot page at 07:23:00 on `j3qiDOL5V4M`; flag written 07:26:01, hub told);
  the 4th was refused by the flag. Nothing pulled from YouTube after it. The rest came from CNBC's own archive stream
  (cnbc-hls.akamaized.net), plain ffmpeg, no cookies.

## The death (step 1): CONFIRMED
Berkshire Hathaway release, 1 Dec 2026 (`sources/berkshire-release-dec0126.pdf`): "passed away peacefully today at the age of
96". AP (via KSAT) and Reuters (Manya Saini) the same evening. Cause and place: not stated. Details: `README.md` § 1.

## Gate statement (PITCH-CHECKLIST § 0), SEQ-A

| Gate | Result | Evidence |
|---|---|---|
| G1 Quotable image | PASS | "Charlie?" ... "I had actually checked myself a couple times already, but I'll slip again." (heard twice: YouTube pull 58.1-76.8 s, archive pull 7.8-26.4 s) |
| G2 What's on screen | PASS | the slip happens on camera; Abel's laughing close-up + the applause are the reaction; the answer and the lesson are a Buffett single; the ending is the arena on its feet |
| G3 Tone | PASS | laughter and applause, then the tender answer; on the 7.95M Short, "You can hear the tears in his voice at the end" (8,336 likes; the top comment is "Charlie is definitely there, always." 15,017) |
| G4 Freshness | PASS, with entry tax | the slip has been seen widely (7,953,256 `Ig4mmrcYLyE`; 558,894 `XK6BXc0BvZs`; 221,205 `Hdqwo-tUnFI`, re-read 07:13). OUR join (death → slip → one more day → "start meeting them tomorrow" → ovation) had no Short above 2K at 07:05 (only ~3 h after the news). The tax: viewers who saw the slip in 2024-25 |
| G5 Facts | PASS | release + AP + Reuters for the death; every quoted line heard on our pulls; Munger's death date from Berkshire's 2023 release; labels dated |
| Judgment (in real comments) | PASS | "Charlie is definitely there, always." **15,017 likes** (`Ig4mmrcYLyE`); "First Charlie, now Warren." (CNBC obituary `vO7ed_rcWZ8`, 1 Dec); "Charlie M was waiting with open arms to welcome him home." The Short never says it; the comments will |
| Shape | PASS | one topic (Warren + Charlie), two people, wound → warmth → lesson → goodbye picture. Kindness stays in SEQ-B |
| Source quality | PARTIAL | CNBC archive 1920x1080 H.264 4.5 Mbps; voice -23.9 to -26.5 LUFS, floors -55.7 to -58.1 dB, no music. Beats 4-7 are a Buffett single (face ~300 px). **Beat 2 is a wide two-shot (face ~110 px): anchor test OPEN**; the stacked split with Abel's close-up carries the reaction |
| Proof | YouTube PASS; Instagram PASS on the slip, PARTIAL overall | `PROOF.md`; Instagram: the slip 4.8M and 2.1M likes, the lesson line 1.7K / 772 shares, the ovation 12.7K / 2.5K shares |
| His rules | PASS | no music bed; 2 subtle subscribe prompts; no end screen; labels low (MAY 2024 / MAY 2025); captions under the lips; title ≤ 5 words with emoji; no censor words; the child asker never on screen (a card) |
| Why it's interesting enough | | The richest man in the world still called for his dead best friend, and when a boy asked what he'd do with one more day, his answer was advice for all of us. Posted the week the whole feed is talking about his death |

## Variants compared
| | Arc | Proof | Two people | Risk | P(>=500K) | Centre (LOCKED for A only; B-D are estimates) |
|---|---|---|---|---|---|---|
| **SEQ-A (pick)** | slip → one more day → lesson → ovation | 7.95M / 559K / 250K / 426K on its beats | Warren + Charlie | entry tax on the slip; small face in the wide shot | **9 %** | **90K** |
| SEQ-B | his last message: kindness → the CNBC anchor (Becky Quick per CNBC) → ovation | none yet (CNBC clip 2,892 views at 07:13) | Warren + the anchor | no wound; its only pull is CNBC's vertical cut with burned captions + chyron, the clean 16:9 source is not located | 5 % | 55K |
| SEQ-C | hand-over → standing ovation → kindness | 426K on the ovation | weak (Buffett + crowd) | a goodbye with no wound and no answer | 3 % | 40K |
| SEQ-D (killed) | success = love → Susie → kindness | 579K on the love line | Warren + Susie | 2001 SD source; the Susie clip draws a pile-on about his later relationship | n/a | n/a |

## Locked prediction, SEQ-A: centre 90K (range 20K-600K), P(>=500K) 9 %
**Re-checked 2 Dec ~08:00 PKT after the Instagram reads: HOLD.** The slip's 4.8M and 2.1M likes are more proof of the bit AND more
entry tax (more people have seen it); the base-rate rows below did not change.
Base rates, from the files:
- Channel median, newest 30 Shorts: 50,000 (`research/deep-research-2026-11-14/AW-SHORTS-NOW.md` line 7).
- The one news-death Short on the channel: "Charlie Kirk's Tragic ASSASSINATION Aftermath" 453,000 (same file, line 214).
- Off-lane Shorts this autumn: Owen Hart 11,870; Patrick Stewart 12,696; Harry Kane 19,991; Kanye tribute 22,045
  (`X:\Claude Projects\Abundance Wisdom\RESULTS.md` lines 35, 40, 41, 58). RESULTS line 79: "The news-leverage niche tests are 0 for 2 since Nick Walker."
- The 7.95M proves the BIT on another channel's audience (a motivation page), not our reach.

Above the off-lane rows: the biggest business-world death in years, the week the feed is searching his name, with the most-liked
emotional Buffett moment on YouTube and an ending line people share. Far below the MJ winners: Buffett is off our current lane,
and every tribute page will cut the same slip this week.
- **5K pre-mortem:** posted on 4 Dec or later, after a hundred pages have used the slip; the first 3 s read as a finance Short to an MJ/HP audience; "Charlie" means nothing without the label.
- **5M pre-mortem:** posted within ~24 h; the feed pushes Buffett tributes; "start meeting them tomorrow" gets shared, and the comments fill with "Charlie was waiting".

## Cost to build
A code-built AW Short runs about 4-6 % of the week (`memory/reference-usage-costs.md`: "≈ 4–6 % built fully in code (Katherine)");
an assist pass on his own Premiere/AE edit about 1 %. The raw build (STOP 1) is the cheaper first part of that. Research so far:
this session, about 3-4 % (estimate, not measured).

## Build notes (for the Sonnet build session, after his OK)
- Sources: CNBC archive streams in `SEQ-A-charlie.md` § Source plan. No YouTube needed (YouTube BLOCKED since 07:23).
- Research pulls on disk: `projects/aw-buffett-tribute/src/` (`cnbcsite_slip.mp4`, `cnbcsite_onemoreday.mp4`, `cnbcsite_lastday.mp4`,
  `cnbcsite_ovation25_tail.mp4`, plus `m24_slip.mkv`, `cnbc_kindness.mkv`). The build pulls its own handles from the same streams.
- His calls before the build: the child's voice or a card for the question (card by default); keep or cut beat 5; keep or cut the
  "don't bother with the others" laugh at the end of beat 7.
- Open at build: the anchor test on beat 2; the disputed words by ear on the final mix; a re-check for on-camera tributes
  (Squawk Box on 2 Dec US morning) only if he wants SEQ-B's voices.

## Advisor and cold read
- **Fable advisor x3:** (1) after orientation: make the confirmation durable, settle the ending first, the Charlie pair as the spine,
  find the originals without captions, flag minors / time words / stale counts; (2) before committing: SEQ-A Charlie-only (kindness
  = SEQ-B, else two topics), pull the lesson first, stacked split for the wide shot, the child as a card, fix the timing claims;
  (3) on the final: re-lock after Instagram, clean the residue below, show him beat 2's picture, give the three build calls as
  defaults, correct the CNBC-route wording to the hub.
- **Cold read (Sonnet, files only): 16 defects, 15 fixed, 1 rejected.** Fixed: the top-comment wording, an unsupported superlative,
  the max-effort line not first, the pull count (3rd, not 4th), the hours since the news, the per-beat phrasing claims, the call
  counts, an undisclosed word variance in the lesson ("or tomorrow"), SEQ-B's "last message" and the anchor's identity (now sourced
  to CNBC's own description), two dead cross-references, three facts without a named source (now URL-cited), the missing cost
  line, B-D estimates mislabelled as locked, stale news counts in PROOF, the "Zone 5" wording and an unpulled cover beat.
  Rejected: "nothing in meta is 7 h" (`X3wLdzddRtI` is 7:16:10 in `meta/yt_s3.json`).
- **Added AFTER the cold read (not re-read):** the Instagram block (9 loads) and the cost section.

## 2 Dec ~09:15: his "reunited" ask
Affan: has any speaker said Charlie and Warren are "reunited"? Checked:
- YouTube Data API, "buffett munger reunited" since 1 Dec 20:00 UTC (relevance): 1 result, a 7-view Short, no such line (`meta/yt_s9.json`).
- Web search ("reunited" + Buffett + Munger): nothing.
- CNBC's own death-day coverage, transcribed in full: the 13-min "Remembering the life and legacy" (Becky Quick) and the 6:28
  death report (`projects/aw-buffett-tribute/src/cnbc_tributes/*.txt`): Charlie is named only as his partner; no "reunited", no
  "together again".
- Comments say it: "Charlie is definitely there, always." (15,017 likes); "Charlie M was waiting with open arms to welcome him home."
Proposed instead: SEQ-A beat 9, the two of them side by side at their last meeting together (May 2023, CNBC archive, HD), after the
news line, with the top comment as an optional card. Re-check for a spoken line at build: the US morning shows (Squawk Box, 2 Dec
~16:00-19:00 PKT) are the likeliest place.

**2 Dec ~09:25, Affan: "add it and build the raw now in premier".** Beat 9 (the 2023 two-shot, no comment card) is in. The raw build (STOP 1) is handed to a new Sonnet session: brief `projects/aw-buffett-tribute/BUILD-BRIEF.md`.
