# SOURCES: aw30-gta6 (30 Nov 2026), for PITCH v2 (lead `"That's NOT My Boat" 😳`, below the bar)

Status words: **ON DISK** (probed here), **TO PULL** (YouTube is blocked, so the pull waits for the flag to clear), **TO SOURCE** (no file picked yet).
No YouTube download was made, and no YouTube page was opened.

## A. The lead's sources (PITCH v2 beat numbers)
| v2 beat | What | ID / path | Status | Known quality | Window |
|---|---|---|---|---|---|
| 1, 4 | *Ned Luke Plays GTA 6* Ep 1 (20 Nov, 1:01:30, 770,630 views) and Ep 2 (21 Nov, 1:12:40, 122,738): at Jason's house Ned points at the boat: "Okay... that's NOT my boat" (per the Wasted Cinema description, which cites "episodes 1 and 2") | `m4IOrViTsAs`, `ipITiQkhpTQ` | TO PULL | unknown until pulled | unknown until pulled |
| 1 (locator only, never in the cut) | Wasted Cinema, "Michael from GTA 5 played GTA 6… \"that's NOT my boat\" 😭", 43 s, 22 Nov, 21,527 views | `eiGFUfLBPZU` | TO PULL (locator) | — | whole |
| 2 | GTA V mission "Father/Son": Michael's boat taken on a trailer | a 1080p60 mission capture | TO SOURCE | — | — |
| 3 | GTA VI Trailer 2 (Rockstar, May 2025): a white-and-blue boat on a trailer at the right edge of the yard shot | `projects/gta6-pc-release/broll/Grand Theft Auto VI Trailer 2.mp4` (copy `E:\Bullshit Folder\KIDS\Grand Theft Auto VI Trailer 2.mp4`) | ON DISK | 1920x1080, 30 fps, 166.79 s, 2.43 Mb/s | enters at **~21.0 s**, still at the edge at 22.5 s (the last frame checked; the window's end is not found yet). Frames: `frames/t2_19-23s.jpg` (2 fps from 19 s), `frames/t2_sheet_01..06.jpg` (1 fps) |
| 3 (card) | Ned's reply to TGG's tweet about the boat: "I'm coming Jason…for my boat." (May 2025) | X post, URL not found yet | TO VERIFY on X; rebuild verbatim as a card | — | — |
| 5-6 | *Ned Luke Plays GTA 6* Ep 4 (27 Nov, 1:23:29, 57,241 views): he climbs aboard an old boat and sees a Los Santos map on its screen | `20GH3xjWuYY` | TO PULL | unknown until pulled (face-cam unknown) | unknown until pulled |
| 5 (locator only) | JamerJame, "Michael Finally Found His Boat In GTA 6", 26 s, posted 29 Nov 16:00 UTC, 482,047 views at ~12 h | `nvlVQNc6K0Q` | TO PULL (locator) | — | whole |
| bench (H3) | *The Final Mission: Finale* (17 Nov, 1:12:54, 486,714 views): "I'm pretty sure my career's already over" (per JamerJame); locator JamerJame `rlW4Mis70GA` (5,315,668) | `bLtAAoJ1YNc` | not needed for v2 | — | — |
| label art | Rockstar GTA V trailer (2011), Michael | `projects/gta5-farewell/sources/rockstar/QkkoHAzjnUs.mp4` | ON DISK | 1280x720, 29.97 fps, 84.2 s | to pick |

**Pull plan (after the flag clears; only `bash projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...`, one stream at a time, stop at the FIRST bot page / 429 / 403 and write the flag):**
1. `eiGFUfLBPZU` and `nvlVQNc6K0Q` in full (43 s and 26 s): locators only.
2. The audio of `m4IOrViTsAs`, `ipITiQkhpTQ` and `20GH3xjWuYY`, in sections of 2 min or less, searched with `projects/nickeh30-family-friendly-gta6/research/xcorr_find.py` against each locator to find the windows. If sections are too many, ask the hub first.
3. The two video windows (≤ 2 min each) at the best format.
4. Then: transcribe and read around each line; check whether the Ep 4 boat is the Ep 1/2 boat; contact sheets; LUFS + noise floor; anchor test against the Prince ABC panel; Ned's son's age on frame; geo-check from Pakistan.

## B. Proof read for the pick (YouTube Data API, 30 Nov ~07:45-09:00 PKT)
| Video | Channel | Views | Date | Why it matters |
|---|---|---|---|---|
| `rlW4Mis70GA` Michael Will Be The Last Person In Los Santos After GTA 6 🥹 | JamerJame | 5,315,668 | 18 Nov | beats 1-2 proven |
| `AoLf2xB4CMU` Michael Is Not Impressed With GTA 6 😭 (Ep 2) | JamerJame | 3,049,478 | 23 Nov | Ned-plays-GTA-6 proven (beat set S2, rejected) |
| `JBZwhHLfxgs` Ned Luke's ONE LAST LINE 😔❤️ | GTA Mastermind | 3,314,071 | 22 Nov | the nostalgia lane |
| `nvlVQNc6K0Q` Michael Finally Found His Boat In GTA 6 | JamerJame | 482,047 | 29 Nov | beat 5 proven |
| `Lyuu36r1XIA` Rockstar Put Michael's Boat in Plain Sight 😭 | Elina | 1,319,310 | 22 Nov | boat lore |
| `aNmqaJzoJS4` マイケルの船 | ピンシー | 969,740 | 20 Nov | boat lore (JP) |
| `s1X-c1dzNck` PERAHUNYA MICHAEL DITEMUKAN DI GTA VI! | RaitoShinigamiID | 830,392 | 21 Nov | boat lore (ID) |
| `A2YBzt1Xetk` Is This Michael's Boat In GTA 6? The GPS Says Yes | play leonida | 741,100 | 24 Nov | the map-screen detail |
| `wWdkXHEXVhw` ¿Jason le robó el bote a Michael en GTA 6? | Fernanhav | 730,693 | 21 Nov | boat lore (ES) |
| `7j3UflHR_Hc` Michael's Boat Then & Now 🛥️ | Bad Boys GTA | 618,426 | 25 Nov | boat lore |
| `coJzoY0TAps` DID JASON STEAL MICHAEL'S BOAT?! 💀 | GTASTIC | 519,351 | 26 Nov | boat lore |
| `npVDIxX5eyo` GTA 6's Jason Has Michael's Boat From GTA 5 | ByteTalkYT | 360,031 | 20 Nov | boat lore |
| `59YG_UFDBL8` Michael Dasanta Boat In Gta 6 | TGamerz Editz | 471,676 | 20 Nov | boat lore |
| `eiGFUfLBPZU` Michael from GTA 5 played GTA 6… "that's NOT my boat" 😭 | Wasted Cinema | 21,527 | 22 Nov | beat 1 locator (the denial) |
| `GkTUtOyTa_U` All I wanted was a day on the lake (Ned, his real boat) | Ned Luke | 223,021 | 21 Nov | Ned's own boat joke |
| `m4IOrViTsAs` Ned Luke Plays GTA 6 Episode 1 | Ned Luke | 770,630 | 20 Nov | his series |
| `ipITiQkhpTQ` / `Ob2IJlMAnd0` Episodes 2 / 3 | Ned Luke | 122,738 / 88,428 | 21 / 23 Nov | his series |
Comment threads read (8, `api/cm_*.json`): `rlW4Mis70GA`, `nvlVQNc6K0Q`, `AoLf2xB4CMU`, `JBZwhHLfxgs`, `GkTUtOyTa_U`, `uhf4qRY5-00`, `eiGFUfLBPZU`, and the runner-up's `xkVqc7-6ZiQ`. Key lines are quoted in PITCH § 3. Boat-lore spread: of 50 results for s18 "Ned Luke boat GTA 6", 42 are under 100K.

**Fact sources (web):**
- RockstarINTEL: Trailer 2's boat is the Marquis model Michael owned; Ned's reply to TGG. https://rockstarintel.com/gta-6-trailer-2-might-feature-gta-v-story-easter-egg/
- Sportskeeda: the theft happens in "Father/Son"; it calls the link a joke and names the model differences. https://www.sportskeeda.com/gta/is-gta-5-s-michael-de-santa-gta-6-possible-easter-egg-explored
- comicbook: Jimmy tries to sell the boat. https://comicbook.com/gaming/news/gta-6-michaels-boat-gta-5-easter-egg
- Jimmy is a minor character in GTA VI (Fandom wiki): https://gta.fandom.com/wiki/Jimmy_De_Santa

## C. Kill log (candidates logged, with the gate each failed)
| # | Candidate | Best numbers | Arc | Killed / parked by |
|---|---|---|---|---|
| 1 | **Ned Luke: "that's NOT my boat" → a week later he claims it (LEAD, below the bar, 110K)** | 482K / 21.5K / boat lore 1.32M | denial → reversal | below the bar; nothing heard |
| 2 | NickEh30 vs Valkyrae/QT "witch hunt" | Asmongold 3.03M, Jynxzi 2.09M, xQc 184K | verdict | runner-up, 70K: sequel 4 d after our 82K; no first-party Nick reply found (79 Twitch clips); pile-on engine; drama Shorts ≤ 26K |
| 3 | NickEh30 rampage humor (Jynxzi reacts) | 4.32M, 4.29M, 4.12M | humor | Freshness: we posted this lane on 26 Nov (82K) |
| 4 | Jerry Fort, the fan who died 21 days before launch | 1.71M (4 Nov), 334K | wound | Freshness: 4 weeks old, nothing new after launch; no warmth payoff (no confirmed tribute) |
| 5 | Kai / Speed / xQc crying at the ending | 190K, 56K | wound | Proof weak (≤ 190K); spoiler; ending details conflict between sources |
| 6 | Metacritic user score vs critics | Asmongold "User Reviews…" 5.11M (20 Nov) | reversal | 10 days old; no face story (G2) |
| 7 | GTA 6 on PC (CyberLeek port, "Claude code" Short 2.39M) | 2.73M | news | TAKEN by Afterhours today |
| 8 | Mandy's actress / the writer drama | 3.11M (Asmongold) | verdict | Done on 27 Nov: NO PICK, went to Afterhours |
| 9 | Jimmy De Santa in GTA 6 | 2.14M, 1.37M | lore | No human face/voice arc; folded into the pick's context |
| 10 | Tracey De Santa in GTA 6 | 1.88M | lore | Same as 9 |
| 11 | Wade's true-crime radio show names Michael/Franklin/Trevor | 1.54M, 1.97M, 4.29M (Trevor radio) | lore | No face; a second topic next to the boat |
| 12 | Niko Bellic returns (CaseOh reacts 753K) | 1.36M | lore | No actor arc found in the time; mid-fame reactor |
| 13 | Shawn Fonteno (Franklin) plays GTA 6 | 133K (his VOD), 71K (his Short) | gratitude | Proof weak; overlaps our 369K's voice |
| 14 | Ned: "GTA 5 yoga mission was better" | 3.05M | humor | A second topic (beat-set variant S2, rejected) |
| 15 | Ned "Calls Out Chuds" (woke debate) | 828K | verdict | Culture-war engine; off-brand |
| 16 | Stash-bag money glitch | PC Gamer | news | Afterhours lane (money guides), no face |
| 17 | Story soft-lock at ~72 % | Screen Rant | humor | No face; complaint only |
| 18 | Viral truck crash theory | 19K upvotes r/GTA6 | humor | No face; small |
| 19 | Day-one sales $3.79B | REPORTED | verdict | A number, no story (VIRAL-BAR E) |
| 20 | Lucia's actress Thanksgiving tribute | REPORTED | warmth | No video found; mid-fame face |
| 21 | Marcus Thuram's Lucia celebration | one outlet | humor | Date unclear; football audience |
| 22 | Carly Rae Jepsen song revival | REPORTED | warmth | Music, not GTA |
| 23 | Guy A. Fortt is in GTA 6 and didn't know (IGN) | 123K | warmth | Unknown face; proof weak |
| 24 | Kai Cenat gives away PS5s + GTA 6 | 89K | warmth | Proof weak; giveaway |
| 25 | Duke Dennis skipping the story | 76K | humor | Proof weak |
| 26 | Speed: Lucia catches Jason cheating | 378K | humor | Speed lane belongs to aw30-mjspeed today; spoiler |
| 27 | LazarBeam "I Tried Every GTA 6 Cheat" | 3.20M | humor | A long-form; no arc |
| 28 | "Michael will be the last person in LS" / "career's already over" | 5.32M | bittersweet | Bench: a second topic next to the boat (cold read); no turn on its own |

## D. Searches run (YouTube Data API, label aw30-gta6, 23 of 25; 2 left for Pacific 29 Nov)
s01 GTA 6 (48 h Shorts) · s02 GTA 6 emotional · s03 GTA 6 streamer reaction · s04 GTA 6 ending reaction · s05 NickEh30 Valkyrae · s06 NickEh30 GTA 6 (Shorts) · s07 NickEh30 GTA 6 (medium) · s08 NickEh30 responds · s09 QTCinderella NickEh30 · s10 Kai Cenat GTA 6 · s11 GTA 6 voice actor · s12 IShowSpeed GTA 6 · s13 GTA 6 fan passed away · s14 GTA 6 tribute fan Rockstar · s15 Jerry Fort GTA 6 · s16 Shawn Fonteno GTA 6 · s17 Ned Luke GTA 6 · s18 Ned Luke boat GTA 6 · s19 Michael Franklin Trevor GTA 6 radio Wade · s20 Michael De Santa GTA 6 · s21 Ned Luke Jimmy GTA 6 · s22 Michael's boat GTA 6 · s23 Ned Luke career over GTA 6 last person Los Santos. Each result is saved as `api/sNN_*.json`.

**Twitch (metadata only, no downloads):**
- `nickeh30` clips over 7 days: 79 clips (`api/nick_twitch_clips_7d.txt`). None is titled as a reply to Valkyrae.
- `nedluke` videos: 1 old VOD, no GTA 6 streams.
