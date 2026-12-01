# PITCH: GTA 6 drama news Short (AW, GTA 6 lane), 27 Nov 2026

**NO PICK at the 150K bar.** The best sequence is locked at 40K (below). It is attached because Affan asked for this video by name;
building it is his call. Facts: [FACTS.md](FACTS.md). Clips: [SOURCES.md](SOURCES.md).

## Max-effort statement (MAX-EFFORT-GATE items, 27 Nov)
**NOT max effort yet: (1) no line heard by ear (work-in-silence rule; ASR only), (2) no anchor/Topaz test on beat 4's soft window, (3) TikTok
search errored ("Something went wrong"), so TikTok proof is missing, (4) Instagram reel VIEW counts read for 1 reel only (likes and shares for
the rest), (5) Hasan's "truly psychotic" not found first-party, so it is not used, (6) beats 5-7 come from a Hasan FAN channel, not his own upload or VOD.** The idea-run items (a 25-candidate kill log, 5 peer
channels) do not apply: this is one assigned topic, not an idea hunt. Done:
- Searched: YouTube 17 searches (3+ phrasings for the actor, the writer, Asmongold, Hasan, the AI beat) + 9 videos/comment calls; Instagram 16
  searches, ~30 posts read, 1 reel view count (the second target was an image post); X ~16 posts read; news ~15 outlets; the writer's blog: all 13 archived posts read.
- Downloaded and read: 14 clips (`src/`), every one transcribed (`asr/`), frames looked at at every used span (`proof/`), audio measured.
- Other tellings / voices: Hasan's clean VOD vs his captioned Short; Asmongold's lines in his own upload vs Hasan's re-air vs xQc's re-air vs a
  third-party re-cut (the re-cut's "truly psychotic" is NOT used: no first-party spot found); xQc (no usable own line); the writer's own words
  (LOVE) vs the claim; Kotaku/Vulture for the actor's own words since.
- Variants: 5 compared (§ 2), runner-up named.
- Advisor: 2 calls before committing (each changed the sequence: chronology, first-party sources, unproven-beat flag); final call after the cold read.
- Cold read: an independent Sonnet read of the final files; fixes applied (see README).

## 0. What the research changed (read first)
1. **The writer story is mostly false as told.** The viral claim was that her blog "taught women how to manipulate men". All 13 archived
   posts were read (Wayback). The one post the viral video shows is a 2015 listicle, "Do's and Dont's When Meeting His Friends":
   "DON'T get too drunk!", "DO be yourself!", "If his friends are anything like him, they will love you too." Her credit (seen later in the game's opening
   credits) is one of four "Written By" names; "lead writer" is unsupported. She left X,
   and abuse meant for her hit an unrelated woman with her name (FACTS B1-B7). **"What she actually wrote" IS the stronger telling of
   this half, but it has no picture (text cards only), no on-camera voice of hers, and gaming Shorts on it top out at 2.3K.**
2. **Mandy's actor's words are real and on camera.** Lexie Shoaibi (voice + mocap of Mandy) said "I want the male loneliness epidemic to be
   real…" in an old video (her Instagram post of June 3, 2025, as shown in Asmongold's stream; outlets call the clips TikToks). She agreed she is "super woke" on Hasan's stream. Asmongold's reaction did 4.04M. **"Misandrist" is
   Asmongold's word, attributed, never ours.**
3. **The streamer fight is the news, and it is the only telling that is not a pile-on.** Closing a rant about her "openly anti-man… woke opinions",
   Asmongold said "AI will remove these people's influence from society… already happening with a lot of voice actors… motion
   capture actors as well". Hasan answered on his stream (as uploaded by a Hasan FAN channel; his own VOD is the build's pull): "We should eradicate voice actors… and replace them with… AI so that they don't hurt my feelings with their personal politics. It has nothing to do with the game, by the way." (His "That is truly psychotic… Just enjoy the game" exists too, but only in a third-party re-cut, `gXxoV8CzQ1Y`; its first-party spot is not located, so it is not used.) With the streamers as the subject, her
   own words appear once. **Hub flag (as asked):** the PROVEN beat (4.04M, a 22K-share IG reel) is Asmongold on her old clips, which
   is the pile-on beat. The AI-vs-Hasan beat that makes this a news story and not a pile-on is UNPROVEN on Shorts (3.8K, 2.0K, 704).
4. **The backlash is huge on long-form and X, small as a Short.** 17 YouTube searches found no Short about the BACKLASH above 15.9K. Shorts
   about her as a person do well when warm: her own reveal 196K; Hasan's own Short of her on his stream, `MidvNswUJ5A`, 1.02M (before the
   backlash, on a big channel). Mandy-the-character Shorts do 2.8-5.0M. Peak was 23-25 Nov, so a post on 28 Nov is 4-5 days late.

## 1. The sequence (Variant A2, recommended if built): "the streamer war over Mandy", about 46 s (tightest ≈ 44 s)
Arc: **setup** one of GTA 6's most viral side characters turns out to be played by a real actor, and fans love her → **turn** her old clips
and a "super woke" clip surface; Asmongold says AI should replace actors like her → **ending** Hasan: "It has nothing to do with the game, by the way."
The viewer gets: the whole GTA 6 Mandy drama in 40 s, and the question it ends on: should an actor's politics cost them the job?
Order follows the real chronology (reveal 19 Nov → stream 22 Nov → old clips + Asmongold 23 Nov → Hasan's answer 24 Nov).

Slots are computed from the word times in `asr/*.json` (pauses inside a beat closed; the build re-measures on full decode).

| # | t (s) | Picture | Words (verbatim; file @ s) | Source |
|---|---|---|---|---|
| 1 | 0.0-4.3 | Mandy in game at her door (Pipework), 9:16 crop of the 4K mezzanine (D0) | Mandy (her voice, in character): "Don't worry, I'm not gonna jump you… unless… you want me to?" (two inner pauses closed) + hook card (claim only): **ASMONGOLD VS HASAN OVER MANDY** | `src/pipework_mandy_4k_mezz_gyGEkYIcpYY.mov` (= `gyGEkYIcpYY` ~2:31-2:37; words at 4.97-10.83 in the ASR of the first 2:26 pull; the mezzanine starts at an earlier keyframe, so find the line by its in-game subtitle, ~5-12 s in) |
| 2 | 4.3-9.6 | Her own reveal video, 9:16 native 1080x1920 | "I'm in it. I play Mandy. I do her voiceover and I do her motion capture." | `src/lexie_reveal_own_JSJwQthWrZs.mp4` 4.71-9.99 (her Short, 196K), D1 |
| 3 | 9.6-13.9 | Hasan's stream: the two of them at the desk | Hasan: "…and you're like super woke." Lexie: "Super woke. Was already following you." | `src/hasan_vod_clean_88TNr9C8oEE.mp4` 91.07-95.39 (Hasan's own VOD upload, no burned captions), D2 |
| 4 | 13.9-21.5 | Her old video as aired (an Instagram post page dated June 3, 2025), cropped to the video, in a box on blurred fill; Asmongold's cam beside it | "Oh, I want the male loneliness epidemic to be real. What do you mean it's not real? How amazing does that sound? That sounds like justice to me." | `src/asmon_mandy_b_j2TinDauTEI.mp4` 25.59-33.19 (`j2TinDauTEI` 2:25.6-2:33.2), D3. NOTE: her post runs to 52.13; this 7.6 s cut drops its second half (FACTS D3). If built, decide with Affan: the full 17.4-52.1 run (~35 s, too long) or flag the cut on screen as an excerpt |
| 5 | 21.5-34.3 | Asmongold on Hasan's screen (Hasan's cam inset, labelled) | Asmongold: "One of the reasons why I'm a very big fan of AI is because AI will remove these people's influence from society." Hasan: "What?" Asmongold: "And that's already happening with a lot of voice actors. And it's going to happen with motion capture actors as well." | `src/hasan_ai_answer_Ze1zg4zjHIc.mp4` 35.78-42.31 + 46.25-52.52 (`Ze1zg4zjHIc` 5:05.8-5:22.5, Hasanabi Productions = a self-described FAN channel, 351K subs, not Hasan's own; "What?" is Hasan: the picture cuts to his cam at 46.4, `proof/who_speaks.jpg`; "It will make these people effectively invalid" 43.51-45.67 is an optional extra 2.2 s), D9 |
| 6 | 34.3-43.4 | Hasan's cam (crop off the chat and the tiles) | (mocking Asmongold) "It's great, man. … We should eradicate voice actors from this industry … so that they don't hurt my feelings with their personal politics." | same file 59.68-60.44 + 63.12-67.64 + 71.53-75.31 (Hasan on screen at 59.5-61.0, `proof/who_speaks.jpg`; ear-check that "It's great, man" is his voice, else drop it and run 63.12-75.31 whole, the muted clause included), D12 |
| 7 | 43.4-46.0 | Hasan's cam, then a cut to Mandy in game on "game" | "It has nothing to do with the game, by the way." | same file 75.57-77.13, D11 |

**About 46 s**, including two deliberate holds: ~1.0 s of the hook card before Mandy speaks in beat 1 (her words are 3.3 s), and ~1.0 s on
Mandy in game after "game" in beat 7 (his words are 1.6 s). Tightest honest cut ≈ 44 s (beat 2 from "I play Mandy" 5.85, no holds). Beat 4
keeps the fuller line through "justice to me" (FACTS D3); it is never cut to "…it's not real?". **Beat 6 is SARCASM:** Hasan is
mocking Asmongold's position, not stating his own. The build keeps "It's great, man" in front so it reads that way, and the caption carries the
mocking tone (italic). Context check: the AI line ends Asmongold's rant about her "openly anti-man… woke opinions" (`hasan_ai_answer`
0.1-10.9), i.e. about what beats 3-4 show, and Hasan's answer follows it directly in that upload. Dropped from the first draft: Asmongold's
"imagine the people who hired her and did a background check" (it targets her employer: pile-on risk).

Labels (low band): "LEXIE SHOAIBI · MANDY (VOICE + MOCAP)", "HASAN PIKER · TWITCH", "ASMONGOLD", "HER OLD POST · JUNE 2025" (platform and date are on screen in the source page). Face cams stay in and
are labelled; chat and viewer counts are blurred. CTA: two subtle SUBSCRIBE prompts (house kit). No music (AW).
Censor: Hasan's upload already mutes the swear in beat 6, and the cut skips it; no drug or self-harm words. "Misandrist" never appears on screen. Never used: FACTS § D "Never used" list.

## 2. Variants compared
| Variant | Hook | Order / beats | For | Against | Lock |
|---|---|---|---|---|---|
| **A2 (pick)** | Mandy in game ("unless you want me to?") + "ASMONGOLD VS HASAN OVER MANDY" | as above | One arc; streamers are the subject; her words once; ends on the game; real chronology | AI beat unproven on Shorts; 4-5 days late; ~20 s of talking-head cams; Hasan's sarcasm must read as sarcasm | **40K** |
| A1 | Asmongold cold open: "AI will remove these people's influence from society." | 5 → 1 → 2 → 3 → 4 → 6 → 7 | Strongest loop ("who are 'these people'?") | Opens on the outrage line out of order; her old post then plays after his conclusion, out of chronology | 35K |
| A3 | Her old clip first: "I want the male loneliness epidemic to be real" | 4 → 1 → 2 → 3 → 5 → 6 → 7 | Proven beat (1.0M on X, 22K-share IG reel) up front | She is the target in the first 3 s = the pile-on shape the brief warns about | 50K, and highest removal/harassment risk |
| B | Asmongold reads the claim: "a blog where she wrote advice for women on manipulating… men" | claim → X posts (707K, 2.1M) → rebuilt title "Do's and Dont's When Meeting His Friends" → "DON'T get too drunk / DO be yourself / they will love you too" → she left X; abuse hit another woman with her name | Clean reversal of a belief viewers hold (VIRAL-BAR A); factually strongest; defends, not piles on | No picture of the thing (G2 fail); no first-party voice; writer Shorts ≤ 2.3K; gamer audience sides with the claim | 15K |
| C | Asmongold's join: "people that are writing the story that have a latent resentment towards men" | writer claim → correction → Mandy actor → AI → Hasan | Covers both stories, as Affan asked | Two topics joined by a pundit's claim (Shape fail); airs an unsupported claim and must spend 8 s correcting it; ~55 s | 20K |

Runner-up: **B** if Affan wants the writer and accepts a card-led Short. A3 is rejected on the pile-on test. C is rejected on Shape.

## 3. Proof (numbers, 27 Nov)
- YouTube Shorts about her, warm: Hasan's Short `MidvNswUJ5A` 1.02M (her on his stream); her reveal `JSJwQthWrZs` 196K.
- YouTube long-form: Asmongold "Rockstar is f*cked.." `j2TinDauTEI` 4.04M (old-clips beat only); "This explains everything" `6MpLA3N8a6Q` 2.45M;
  Hasan's replies `Ze1zg4zjHIc` 308K, `61vjwDKCLk8` 143K, `ZJEt3Ytz6a4` 108K; xQc `mR3d7Z74HcM` 189K.
- YouTube Shorts on the backlash: 15.9K `i3eIjtCIDok`, 7.7K, 7.5K, 3.4K, 3.0K, 2.4K. The AI line: 3.8K `dYRoA7FvYzg`, 704 `qlcKqsVbCJw`.
  Asmongold's "burning the entire thing down": 2.0K `czUB9yMxIzs`. Writer ≤ 2.3K. (Every count: `api/s*.json`, one file per search.) Mandy character: 2.8-5.0M.
- X: her old clips 1.0M views (Viral Videos, 23 Nov); writer-deleted-X 2.1M (Culture Vex) and 674K (Pirat_Nation); first writer-blog post
  707K (Cheetos, 22 Nov); Mandy character post 7.99M.
- Instagram (16 searches over 3 passes, ~30 posts read): her own "Hi I'm Mandy" reel 646K likes / 640K shares; Asmongold reacts to the
  real Mandy actor (gaming_op_vibe) **365K views**, 19.6K likes, 22K shares; writer news (justchillim, an image post) 27.7K likes / 1.6K
  reposts; Hasan content ≤ 1.7K likes. **The AI beat (Asmongold's AI line + Hasan's answer) has NO Instagram post** (3 phrasings: 0
  results / off-topic / 3-9 likes). `noteightthoughts` (21 Nov) is NOT counted: it predates the stream and the clips.
- TikTok: search errored ("Something went wrong"); Mandy clips only, ≤ 13.4K likes.
- Closest AW winner and loser: "Saying Goodbye To GTA 5" 368,639 (an emotional farewell, not news: no shared mechanism) and
  "GTA 6 GOTY Confirmed?!" 26,734 (a streamer-verdict compilation: the same build pattern as A2, cams + one question). A2 is closer to the
  loser. Our 500K+ winners are all celebrity emotion Shorts; none is drama or news.
- Our channel: GTA 6 lane = "Saying Goodbye To GTA 5" 368,639 (emotional); "GTA 6 GOTY Confirmed?!" 26,734 (streamer compilation);
  NickEh30 1,497 at ~7 h. No AW drama Short yet (no repeat).

## 4. Locked prediction (A2)
**40K at 7 days** (80 % band 8K-150K). P(≥150K) ≈ 12 %. P(≥500K winner) ≈ 3 %.
- Base: our GTA 6 lane's news-type Short ("GTA 6 GOTY Confirmed?!", 26.7K; most likely the "Streamers Rated GTA 6" compilation, whose
  working read was ~100K: the mapping is not written anywhere, so unconfirmed) and every Short about the BACKLASH found (≤ 15.9K).
- Higher numbers that do NOT transfer: Hasan's own Short of her (1.02M) is warm, pre-backlash, and on his 2.06M-subscriber channel; the
  365K-view Instagram reel is the old-clips (pile-on) beat on a meme page, which A2 deliberately does not lead with; the 4.04M is long-form.
- Biggest failure: freshness. The peak was 23-25 Nov, and by 28 Nov the feed has moved to the next GTA 6 story.
- 5K pre-mortem: posted after the cycle ends; the cams-heavy middle swipes; the gaming audience reads Hasan's ending as a lecture.
- 5M pre-mortem: Mandy-character viewers (the 5M audience) get it served; "Asmongold wants AI to replace actors" lands as outrage bait both
  ways; comment war = reach. Would need the Mandy opening to hold like the character Shorts do.

## 5. Gate statement (PITCH-CHECKLIST § 0), A2
| Gate | Result | Evidence |
|---|---|---|
| G1 Quotable image | PASS | "AI will remove these people's influence from society"; "It has nothing to do with the game, by the way" |
| G2 On screen | PARTIAL | Mandy in game (real footage) + on-stream cams; her old clip is a screen re-air inside Asmongold's video |
| G3 Tone | PASS | raw stream talk |
| G4 Freshness | OPEN/RISK | no Short has this join (best AI-beat Short 3.8K); story 4-5 days old at post |
| G5 Facts | PASS pending the ear-check | every line heard in ASR from the first-party or as-aired file (FACTS § D); labels attributed; ear-check by the build |
| **Judgment (FAILED, named first)** | FAIL | Nobody reverses the viewers' judgment of HER in her own voice (she has said nothing on the old clips; FACTS A10, A10b; `61vjwDKCLk8` comments checked: nothing). Hasan reverses ASMONGOLD's position, not hers. The judgments viewers hold, from comments: "lmao at Asmongold thinking that AI will replace people like Lexi but not him" (514 likes, `Ze1zg4zjHIc`); "Mandy went from 100 to 0 real quick" (21K, `j2TinDauTEI`) |
| Shape | PASS (one topic) | setup → turn → ending in § 1; the ending lands a question, not a warm feeling |
| Source quality | OPEN | beats 5-7 come from a FAN-channel upload (the first-party Twitch VOD is not pulled); her reveal Short carries her own burned-in "Surprise! I'm in GTA 6" text + a Mandy inset at 7-10 s;  see SOURCES.md: her old clip is a small window inside a 1080p stream (soft); cams 1080p |
| Proof | WEAK for the AI beat, STRONG for the old-clips beat | § 3 |
| His rules | PASS | labels low; cams labelled, chat blurred; no music; 2 CTAs; no censor words in the chosen lines |
| Why it's interesting enough | "Mandy is one of the most viral characters in GTA 6, and two of the biggest streamers fought over the woman who plays her." |

## 6. Cost to build (if he OKs A2)
On disk: every A2 span (`src/`), transcripts, frames. Build: one Sonnet session, ~1-1.5 % of the week (2-3 h): ear-check, the Hasan
Twitch VOD pull for beats 5-7 (or accept the fan upload), the beat-4 anchor test + blur (handle, commenters, chat), the house kit
(Topaz on cams, head lock, captions, labels, CTA x2, grade), then the HUB DELIVERY GATE. This research cost ≈ 2 % (81 → 83 %).

## 7. Titles (≤ 5 words)
1. **Asmongold vs Hasan Over Mandy 💀** (pick)
2. Mandy Started A Streamer War 💀
3. Asmongold Wants AI Over Actors 💀
4. Hasan vs Asmongold: Mandy 💀
5. GTA 6's Mandy Broke Asmongold 💀
