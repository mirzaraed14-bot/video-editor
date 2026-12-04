# PITCH: Sir Michael Caine tribute Short (AW, 2 Dec 2026)

**Recommendation: build SEQ-A "He Saw Her On TV 💔"** (`SEQ-A-coffee-ad.md`). Runner-up: SEQ-B Alfred (`SEQ-B-alfred.md`).

## Locked predictions (base rate: AW median of the newest 30 Shorts = 50,000, per `research/deep-research-2026-11-14/AW-SHORTS-NOW.md`; winners = 500K+)
| Seq | Centre (locked) | P(≥500K) | Biggest failure (named) |
|---|---|---|---|
| **A, coffee advert → "never left each other since" → a news line: he has died, aged 93 → died at home with Shakira and their family around him** | **150K** | **~15 %** | "Seen it": this exact story already has 10 Shorts over 1M (32.8M top; README § 3), so a viewer who knows it swipes in the first 3 s |
| B, Alfred's wish (films only) | 60K | ~5 % | The studios that own the footage (DC, Movieclips) are already posting Alfred tributes; there is no real person and no first-party voice |

- **A, 5K pre-mortem:** it posts on day 3 or later, when the news traffic is gone. The story reads as a re-upload of the 32.8M Short, and the card at the end comes too late to change that.
- **A, 5M pre-mortem:** the death gives the old story a wound. Caine content is pushed for days after a death, and the last words heard, "we've never left each other since", meet a card saying he died at home with Shakira and their family around him. Comments fill with "53 years" and the post gets shared like the Juggernaut reel (53.1K likes and 5.6K shares in 6 h on Instagram).
- **What makes A 500K-capable:** post fast, while "Michael Caine" is still searched; open on the advert picture itself in the first second (if the pull confirms it); put the claim on screen at 0 s (the hook card) with "I fell in love" heard by ~8.6 s; keep it ~48 s (with the news sentence); end on the family's own words, quoted and attributed.
- **Extra seen-it risk, named:** the WIRED telling itself has a 1.7M re-cut (`DOsxprRrIKM`).
- **Affan's addition (2 Dec ~09:00): a news sentence before the closing card** (SEQ-A row 4b; planned BBC News `USnpKzC9tN0`, 780,818 views, then Sky, then ITV). The locked 150K / ~15 % are **unchanged**. The runtime goes from ~44 s to ~48 s, about 3 s over the 45 s ceiling. Caine's take is not trimmed; the only offer is a shorter card hold (~46.5 s). The sentence is **unheard and unseen**: YouTube has been blocked since 07:26.

## Gate statement (PITCH-CHECKLIST § 0), SEQ-A
| Gate | Result | Evidence |
|---|---|---|
| **Instagram proof (first filter)** | PASS | Death-day reels on this exact join, all read on 2 Dec in his signed-in Chrome: `_thejuggernaut` DgayNdjBowS 53.1K likes / 5.6K shares in 6 h; `eviemagazine` Dgaix_PhImD 25.4K / 3.5K in 8 h; `cineatomy` DgagRl_OfTC 10.4K / 3.1K in 8 h. Older: `popculturebreak` DQrynuHDGH7 113K likes (Nov 2025). Every number is logged in `research/deep-research-2026-11-14/IG-SEARCH-LOG.md`, rows "aw-caine", 2 Dec |
| Proof on YouTube | PASS | Kepzl6xLIeY 32,763,523; Z-hgArS_wrI 14,302,310; E5h3kLlAAbg 12,615,646; jxjTqhDq_Zw 8,685,631; 3d3IpXZwrvE 7,614,506; _HxxSuzWVWM 7,027,764 (README § 3) |
| G1 Quotable image | PASS | "There was a commercial for Maxwell House came on… She was extraordinary and I fell in love" / "She lives in the Fulham Road in London" |
| G2 What's on screen | **OPEN** | The plan is the 1971 advert itself (`b44PDdtW0xY`) under the hook, and Caine telling it. The advert is **unpulled and unseen** (YouTube block, 07:26). Not confirmed: that it is the "Brazil" advert he describes, that Shakira is in it, and its resolution. Without it, the hook runs on Caine alone. **Also open:** the news sentence's picture (row 4b). Its auto frames show package footage under the strap, so whether a presenter is on camera at the kept line is unseen |
| G3 Tone | PASS (by frames + ASR) | a quiet seated interview with no audience or laugh track. Freeman listens in frame. Only Caine speaks inside the kept span (ASR). His face, read from the frames in `proof_shotmap.jpg`, is relaxed and smiling. The tone was not judged by ear (we work in silence) |
| G4 Freshness | WEAK, named | The story is everywhere (10 Shorts over 1M). **Our join (the story + his death at home with Shakira) exists only small on YouTube:** The Juggernaut `f-Gfogy1lGM` 7,529, Kenny `s_7QoHuVd6A` 6,785, Eugene Ojirigho `3lhOXr-POVU` 6,293 (re-read ~07:20, `meta/v_velocity_0720.json`). The prior virality is proof, not a kill |
| G5 Facts | PASS | Death: family statement + AP + Reuters (the wire copies via search summaries; the statement read in full in 4 places). Age 93 from Deadline / AP / Euronews. Advert 1971; married 8 Jan 1973. Every quoted word of Caine's heard by ASR (`src/wired_b.wav.words.json`, `src/wired_c.wav.words.json`). **The news sentence (row 4b) is NOT heard:** it is picked at build by the row's selection test |
| Judgment | PASS | Comments hold it: "He married her too...great story" (12,939 likes); "Saved him a trip to Brazil" (9,845); "They married when he was 39 and she was 25… remained married for just over 52 years" (152,663 likes on the 32.8M Short). Chastain's and Bullock's tributes both single out this story |
| Shape | PASS | one arc: saw her → she lived in London → 10 days of no → "never left each other since" → died at home with Shakira and their family around him. One topic, two people. Every story line is his own, in one unbroken take. One news sentence (Affan's addition, unheard) announces the death before the card |
| Source quality | PASS on the crop test; the anchor test is OPEN (at build) | the official WIRED upload, 1920x1080 at the source, studio audio −23.1 LUFS, no music. The research copies are ~1.5 Mbps re-encodes, so the build re-pulls clean. The 9:16 crop test (`proof_crop_test.jpg`) shows a clean medium shot. The PITCH-CHECKLIST § 2 anchor test (vs the Prince ABC panel) runs at build |
| His rules | PASS for Caine's text; the news sentence is checked at build | no music bed (his job); the 2 subscribe prompts are placed by the build (house kit); labels low; no time words in Caine's span (the news sentence's are unchecked, and its on-screen strap is named open in SEQ-A § Checks); no minors (the news span is checked frame by frame); nothing to censor |
| **Why it's interesting enough** | — | The most famous love story in film, from the man himself, and now its ending. |

## Runner-up notes
- SEQ-B fails first-party (films only) and is crowded by the studios. Its beats 1-2 are unheard.
- SEQ-A3 (the Jonathan Ross 2016 telling) has the best-proven words, but there is no clean source: only competitor re-cuts with burned captions. It is buildable only if Affan has the ITV episode.

## Cost
This research: about 4 % of the week at Opus rates (estimate; the meter wasn't read). Calls:
- 2 Fable advisor calls;
- 1 Sonnet cold read;
- 2 web-fetch subagents;
- 23 of 25 API searches, plus ~12 one-unit calls.
- The news addition (2 Dec ~09:00): 1 more search (BBC News channel, 24 of 25), 1 advisor call, thumbnails only, nothing downloaded.

**SEQ-A is one source for the story** (WIRED 2017), plus one news sentence (planned BBC), the advert and the family's words. Affan asked for "bits from all youtubers". The other voices exist only as text (Bullock, Chastain, Nolan, Freeman) or as competitor re-cuts (Jonathan Ross 2016), so they are not used.

The build is a Sonnet session, priced at its brief.
