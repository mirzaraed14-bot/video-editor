# DEMAND: which GTA 6 Short topics are pulling views (measured Thu 10 Dec 2026, ~20:15-21:45 PKT)

Lane: Afterhours faceless Shorts (real on-camera voices stitched together, receipt cards, captions). This file is
measured DEMAND only. The live story list is the other agent's file (`STORIES.md`, same folder).

## What was done

- **12 YouTube Data API searches** (the cap for slug `gta6-faceless`). Each one: order=viewCount, videoDuration=short,
  regionCode=US, relevanceLanguage=en, 50 results. The queries:
  - "gta 6" in three date slices: 30 Nov-5 Dec, 5-7 Dec, and the last 72 h (from 2026-12-07T15:30Z);
  - news / pc / rockstar;
  - glitch / money glitch;
  - update / patch;
  - theory / secret / easter egg;
  - drama / controversy / exposed;
  - five named streamers (IShowSpeed, Kai Cenat, Agent00, NickEh30, Jynxzi);
  - game awards / goty;
  - Taiwan / China flag (since 4 Dec);
  - Manni L. Perez / cast / voice actor.
- **200 more Shorts re-measured today** from the search files the 9 Dec topic check saved
  (`X:/Claude Projects/GTA 6/research/topic-check-2026-12-09/`). Re-measuring cost 1 unit per 50 ids and used no searches.
- **Saved API answers:**
  - views, likes and comments for every id (videos.list): `api/v01-v19.json`;
  - subscriber counts (channels.list): `api/c01-c12.json`;
  - for the rising test, each channel's last Shorts from its Shorts-only uploads playlist: `api/rising/`, 61 channels.
- **The pool:** 698 Shorts of 180 s or less, published since 30 Nov. I dropped 5 off-topic rows, which leaves **693**.
- **Tags:**
  - Topic: `tag.py` regex rules, plus 50 hand-set topics in `overrides.json` (written by `make_overrides.py`; that file
    holds 135 ids in all, 110 of them with a format fix).
  - Format:
    - **101 formats were checked by looking at the cover frame** in Chrome (the thumbnail image only; nothing was played).
    - 4 were checked against the video description (the cast laugh and reaction clips).
    - 135 come from the channel's known format.
    - The rest are a topic-rule default and are **unverified**.
- **Instagram:** 8 keyword searches, 13 post pages and 2 reels tabs: 23 paced page loads, no block. That is short of the
  ~25 posts aimed for; see section (d).
- **Every number below is printed by `stats.py` and `rising.py` from the saved JSON.** `tables.md` holds the raw output.
  The tables between the T comment markers are pasted in by `fill.py`, not typed by hand.
- **Two snapshots of the same video can differ slightly.** The pool tables use the videos.list files (`api/v01-v19.json`,
  written 20:16-20:27 PKT). The PatchedOut table and the rising baselines use `api/rising/` (PatchedOut's file was written
  at 20:22). For example, the first-person Short reads 6,265,494 in the pool and 6,265,850 in the PatchedOut table.

## Bottom line for Afterhours

**1. Most of the views are in formats we don't make.** These are skits, gameplay edits and compare edits, which need
live action or our own gameplay capture.

<!--T:500K+ split-->
- on-topic Shorts at 500K+: 240; stitch-portable clusters: 39; partial: 8; not portable: 193
- format of all on-topic 500K+ rows: gameplay edit 131, skit-animation 62, VO explainer 14, streamer clip 12, face-cam take 11, on-camera clip (actor) 6, IRL clip 3, text card 1
- format source, all 693 rows: seen on the cover frame 101; video description 4; inferred from channel 135; inferred from title 2; topic-rule default (unverified) 451
- format source, the 240 rows at 500K+: seen 86; video description 3; channel 43; topic-rule default (unverified) 108, of which in stitch-portable or partial clusters: 0
<!--/T-->

**2. The top 5 topics our format can carry.** These are the fully stitch-portable topics, ranked by the odds of a 500K+
Short, from the "lane sub-cuts" table in (b): odds = (hits + 0.96) / (n + 4). The title cuts were written after I had
seen the rows, so the odds describe this sample. They are not a test.

**The column that matters most for a channel at about 2K views is wins by channels under 100K subs.** Real-world and news
wins come almost only from channels with 734K-4.27M subs. Cast, streamer and patch wins come from small channels.

| # | Topic | Shorts | Median | Best | 500K+ | 500K+ from channels <100K subs | Odds | What actually pulls |
|---|---|---|---|---|---|---|---|---|
| 1 | **Cast, with the actor on camera** | 11 | 504,681 | 8,680,512 (Cayo, "Lucia Hates Getting Typecast") | 6 | **6** | 0.46 | Her face and voice, not facts about her. Cast trivia without her on camera: 27 Shorts, median 1,491, 0 at 500K+. Instagram agrees: the Manni reel got 2.4m views, 164.9× that account's normal. The laugh beat is spent: a 9 Dec repost got 12 likes. |
| 2 | **Real-world spillover** (crime, the world, repair shops) | 7 | 491,407 | 3,186,473 (CarterPCs, "reducing IRL crime??") | 3 | **0** | 0.36 | Face-cam takes by big channels: CarterPCs (4,270,000 subs), Ben Esherick (1,480,000), BloxKing (734,000). Queen City News "repair shop overwhelmed" (491,407) is real news-reader footage. CarterPCs' crime Short ran at about his normal on Instagram (491k, 1.2×), so it rode his audience as much as the topic. This is F1-A's ground. |
| 3 | **Streamer clips, apart from Speed / Kai** | 33 | 368,793 | 6,884,019 (GTAInsider, a Joe Bartolozzi clip) | 12 | **10** | 0.35 | One specific funny or tragic moment from a named streamer: NickEh30's worst ending (6,055,464), Jynxzi reacting to Nick (5,925,001), Agent00 using every cheat (4,219,101), Joe Bart's money glitch (2,795,126). In this sample the Speed / Kai beat is cold: 40 Shorts, median 15,717, one 500K+ (and that one is an animation). |
| 4 | **Patch drama** | 8 | 195,333 | 6,265,494 (PatchedOut, "Just Deleted GTA 6's First-Person Mode") | 3 | **2** | 0.33 | One concrete Rockstar-vs-players conflict. Since 5 Dec: 3 Shorts, median 7,895, 0 at 500K+. The first-person beat is used up; the next one has to be a new event. |
| 5 | **Industry news** | 18 | 133,116 | 2,897,110 (jacobweeby, an "expansions confirmed" skit) | 5 | **1** | 0.27 | Big face-cam channels again (CarterPCs Samsung TVs 1,929,399; DarkViperAU merch 1,470,976; Makeshift money in one day 1,994,940). The small-channel win is Reforge "GTA 6 Just EXPOSED Call of Duty" (798,473, 77,900 subs): a voiceover number story. |

**Partly portable, with the highest odds of any lane topic: theory / story.** 12 Shorts, median 937,639, best
3,829,223, 8 at 500K+ (5 of them from channels under 100K), odds 0.56. The winners are gameplay edits and Tio Bit's
voiceover explainers: Lucia in prison 2,235,136, Mandy serial killer 949,062, races rigged 926,216. It needs game
picture under the voices.

**3. Rising in the last 72 h.** These are lane-relevant, at ≥ 3× the channel's own median of its last 15 Shorts.
**But 45 of 64 candidates cleared 3×**, so every GTA 6 Short is inflated right now; read the ratio as weak evidence.

| Short | Views | × channel median | Topic |
|---|---|---|---|
| GTAInsider "Jason Forgot How to Eat" (a Joe Bartolozzi clip) | 6,884,019 | 241.7× | streamer |
| Pooper TGA meme | 379,609 | 240.3× | tga |
| Epic_Chip_Gaming "Nogla Broke the Vanoss Crew's GTA 6 Recording" | 150,165 | 125.0× | streamer drama |
| The GTA Insider "Manni L. Perez Reveals Herself As Lucia" | 1,307,046 | 43.3× | cast on camera |
| James Flux "GTA 6 Online will cost you $40" | 179,973 | 14.2× | news |
| BOTÃO CLIPES "Can PS5 Pro winners vote for GOTY?" | 135,467 | 9.9× | tga controversy |
| Makeshift Project "money in one day vs franchises" | 1,994,940 | 6.5× | news |
| PatchedOut "China Wants Rockstar to Fix GTA 6" | 4,504,313 | 5.3× | Taiwan flag |
| JorRaptor "update has secret changes" | 268,311 | 3.4× | update |

Not portable, but they show what's hot:
- money glitch "after patch": Anubis_RD 47.5×, OiAvogadro 10.5×, Mile High 5.6×;
- secret cutscenes if you fail the prologue (Captain Eggcellent): 1,281,776, 39.7×;
- a hidden message in a song (BTwomey): 808,601, 17.8×.

**Normal for their channels:**
- CarterPCs Samsung TVs before PC: 1,929,399, 0.7×;
- the three update Shorts (FlayHQ, SpawnPoiint, The GTA Assassin): 0.8-0.9×;
- Garett "Can anyone beat GTA 6 for GOTY": 303,671, 0.5×.

**4. Dead: lots of uploads, nobody watching.** See (e).
- the Taiwan flag (PatchedOut took it, 4,504,313; the other 45 have a median of 1,655);
- snow in the files;
- the BAFTA longlist (35 Shorts, median 31 views);
- cast trivia;
- the Speed / Kai race (dead in this sample);
- TGA before the show;
- update / patch Shorts since 8 Dec;
- money glitches as a whole (42 Shorts, median 52,357). The exception is "after patch" versions, which are rising on
  small glitch channels, but that is how-to gameplay, not our format.

**5. The peer to beat is PatchedOut** (16,300 subs, faceless voiceover news over gameplay). It's the only faceless news
channel in the pool that wins again and again: **7 of its 12 GTA 6 Shorts older than a day are at 500K+**, with a median
of 946,531 (table in (c)). Its pattern:
- One concrete conflict between Rockstar and the players, around a named object:
  - first-person mode deleted (6,265,850);
  - the China flag (4,505,466);
  - hackers (1,657,935);
  - the $100 edition is a battle pass (1,173,664);
  - NickEh30's money glitch backfired (1,152,688).
- A same-topic follow-up dies: "Rockstar Couldn't Stop GTA 6 First Person" got 56,046 the day after 6,265,850.

**Calibration.** Afterhours' own post-launch Shorts drew 7,843 (Mandy intro), 2,122, 2,110, 1,704 and 1,484
(`../api/ah_uploads_2026-12-09.tsv`). A topic that pulls 500K+ on a 1M-sub face channel is demand, not a forecast for
this channel.

**Timing and overlap.**
- **The Game Awards air Fri 11 Dec 05:30 PKT.** Every TGA number here is from before the show. Before it, the topic is
  crowded and cold (75 Shorts, median 10,951). Its 5 wins are creator takes:
  - AAnana animation, 3,160,171;
  - Agent voting GTA 6 in every category (streamer clip), 2,170,955;
  - jacobweeby face-cam, 1,974,612;
  - Stormfall33 face-cam, 1,209,833;
  - SIGMA edit, 875,819.

  The winner announcement is a new event: re-measure after it. F1-B ("Fans Decide 10% Of GOTY") falls in this window.
- **F1-A (crime calls) is in the real-world cluster.** The topic works for big face-led channels at about their normal
  level:
  - CarterPCs "GTA 6 is reducing IRL crime??", 3,186,473 (7 Dec, 4,270,000 subs; Instagram 491k, 1.2× his normal);
  - Ben Esherick "GTA 6 MAKES THE WORLD SAFER??", 856,892 (3 Dec, 1,480,000 subs).

  No channel under 100K subs reached 500K+ on this topic, so there is no proof yet that it carries a small channel.

## (a) Top 40 GTA 6 Shorts since 30 Nov, by views

Only 3 of the 40 are in a format we can stitch:
- #24, the actress on camera;
- #35, a streamer clip;
- #40, PatchedOut's voiceover news.

Every other row is a skit, a gameplay edit, a compare edit or an IRL clip. Format source: "seen" = the cover frame was
looked at, "inferred" = from the channel or title, "default" = topic rule, unverified.

<!--T:(a) table-->
| # | Views | Title | Channel | Subs | Published (UTC) | Topic | Format (source) | Link |
|---|---|---|---|---|---|---|---|---|
| 1 | 51,320,463 | GTA VI New Character Style 🔥#gta #gta6 #grandtheftauto6 #shorts | CraftVerse Paper | 496,000 | 2026-12-06 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/vr2sUR7CRFk |
| 2 | 27,964,892 | The weirdest GTA 6 copy I've ever seen 🥀😂 #gta #funny #shorts | Anker_eufyMake | 37,500 | 2026-11-30 | skit-lifestyle | IRL clip (seen (thumbnail)) | youtu.be/YJTBtI71vVY |
| 3 | 25,390,331 | Gta To Gta 6 ~ Car Door Vs Train😱🔥#gta #gtavicecity #gta4 #gta5 #gta6 #carvstrai | Nixen Games | 18,700 | 2026-12-01 | compare | gameplay edit (seen (thumbnail)) | youtu.be/adhLnOnI3KY |
| 4 | 23,163,904 | ❤ We Grew Up With GTA 5... Now lt'sTime to Move On! #gta #shorts #gta6 #gta5 | DPEX EDITZ | 69,400 | 2026-12-04 | nostalgia | gameplay edit (seen (thumbnail)) | youtu.be/ZW0F1MIP3a0 |
| 5 | 20,293,248 | What Happens If You Crouch in a Pool in GTA 6? | GTA Verse | 315,000 | 2026-11-30 | gameplay-funny | gameplay edit (seen (thumbnail)) | youtu.be/woIDhjsv4NM |
| 6 | 17,310,460 | #gta6#avengers#shorts | GTA6·罪城超英狂徒 | 17,100 | 2026-12-07 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/bxnfYUMz9bQ |
| 7 | 16,605,195 | Gangnam styleTrend / VICE CITY / GTA 6 GAMEPLAY#shorts #viral | MR KISHAN CARTOONS | 7,590 | 2026-12-04 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/7RaNqRW94x8 |
| 8 | 15,112,204 | Wife Destroyed His GTA 6 Gaming Setup! 😂🎮 #shorts#viral#trending | 𝐕𝐞𝐧𝐮  | 15,600 | 2026-12-05 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/HjasMXU62jk |
| 9 | 13,782,321 | 13 Years of Physics Evolution in Rockstar Games - GTA 6 vs RDR 2 vs GTA 5 | TIMENG | 89,400 | 2026-12-06 | compare | gameplay edit (seen (thumbnail)) | youtu.be/spA69RIgqiI |
| 10 | 12,976,829 | Ranking five funniest GTA 6 gift ever moments 🎯#shorts | ZynexAura | 55,700 | 2026-11-30 | irl-gift-family | IRL clip (seen (thumbnail)) | youtu.be/sNT2PiWoN2k |
| 11 | 12,943,090 | Gangnam styleTrend / VICE CITY / GTA 6 GAMEPLAY#shorts #viral | GoPro Uttam | 297,000 | 2026-12-05 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/jxkDy7NYeWI |
| 12 | 12,372,270 | Pirating With Just Brews 🍺 / Grand Theft Auto 6 | KittyKittyLickLick | 26,600 | 2026-12-06 | gameplay-funny | gameplay edit (seen (thumbnail)) | youtu.be/pY2Wukd-rLo |
| 13 | 12,331,038 | #gta6 | FactoHQ | 2,390,000 | 2026-12-07 | gameplay-funny | gameplay edit (seen (thumbnail), unclear) | youtu.be/ZmPibnsCxk8 |
| 14 | 11,948,521 | Gangnam style Trend / VICE CITY / GTA 6 GAMEPLAY #shorts #viral | SATEESH MAGIC BOY | 42,400 | 2026-12-04 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/lUNHS6e6uio |
| 15 | 10,737,710 | ROCKSTAR COOKED WITH GTA 6... | RENZI | 5,890 | 2026-12-07 | gameplay-funny | gameplay edit (seen (thumbnail)) | youtu.be/GO8Eu2pKO6M |
| 16 | 10,255,225 | I PLAYED THE SHERU BHAI GTA! 😱 | Scalpo | 8,100,000 | 2026-12-01 | skit-lifestyle | gameplay edit (seen (thumbnail)) | youtu.be/9Ec4jdTNxBA |
| 17 | 9,363,672 | #gta6 | FactoHQ | 2,390,000 | 2026-12-08 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/N6fokBGsSic |
| 18 | 9,248,595 | Can Characters Keep Their Balance? - GTA6 | MrJemison | 9,110 | 2026-12-07 | compare | gameplay edit (seen (thumbnail)) | youtu.be/m6xizM6HdQY |
| 19 | 9,018,823 | Sheru bhai agye GTA6 khelne😱 / Sheru bhai / GTA6 #chetanmonga #comedy #gta6 #sho | Cheri's World | 24,200,000 | 2026-12-01 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/ImVFHy910RA |
| 20 | 8,933,134 | un juego del 2018 es más realista que uno de 2026 #gta6 #rdr2 | gta2025 | 4,930,000 | 2026-12-01 | compare | gameplay edit (seen (thumbnail)) | youtu.be/Eye6ZfjJY6E |
| 21 | 8,913,158 | GTA 6 as Lipsticks?! Which Color Would You Dare to Wear? 💚💄 #GTA6 #Shorts | Dilara Glow Lab | 68,200 | 2026-12-06 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/um7jdbKFAnc |
| 22 | 8,875,186 | The Secret to a JACKED Jason in GTA 6 🤫 (I Turned Jason Into a BEAST ) | NyxVice | 3,330 | 2026-11-30 | gameplay-funny | gameplay edit (seen (thumbnail)) | youtu.be/khW986eldUw |
| 23 | 8,773,852 | The GTA 6 Surprise 😭 #gta6 #gta #shorts | Wholesomezei | 901,000 | 2026-12-06 | irl-gift-family | IRL clip (seen (thumbnail)) | youtu.be/FY63mXWO3Pg |
| 24 | 8,680,512 | GTA 6 Lucia Hates Getting Typecast! | Cayo | 16,100 | 2026-12-06 | cast-actors | on-camera clip (actor) (seen (thumbnail) + description) | youtu.be/u6nDxtxO5kg |
| 25 | 8,485,759 | The Bike Glide is in GTA 6 | Drifty | 20,700 | 2026-12-03 | glitch-other | gameplay edit (seen (thumbnail)) | youtu.be/g8C4MlEa6_M |
| 26 | 8,250,177 | EL PROBLEMA DE LUCIA EN GTA 6! | EdgarFtw | 4,300,000 | 2026-12-01 | secrets-eggs | gameplay edit (seen (thumbnail)) | youtu.be/QAd2hMZgJO0 |
| 27 | 8,213,856 | Gangnam style Trend / VICE CITY / GTA 6 GAMEPLAY#shorts #viral | Mr Mandal Magic | 6,730 | 2026-12-08 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/24JY1rEfk78 |
| 28 | 7,809,106 | Cops in GTA 5 vs GTA 6😭 | TheAnimeMen | 4,940,000 | 2026-11-30 | compare | skit-animation (seen (thumbnail)) | youtu.be/18IrLU4QORA |
| 29 | 7,802,054 | Gangnam style Trend / VICH CITY /GTA 6 GAMEPLAY#shorts #viral | vikas magic | 92,100 | 2026-12-04 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/adMx5raFywM |
| 30 | 7,801,687 | I Saved an NPC's Life in GTA 6 / GTA 6 GAMEPLAY / #gta6 #gaming #npc #shorts | Man vs Gamez | 2,840 | 2026-12-04 | gameplay-funny | gameplay edit (seen (thumbnail)) | youtu.be/BN6zXU32q6I |
| 31 | 7,728,985 | GTA 6 Launch Flying across the Map glitch 💀 #gta #gta6 #relishh | Relishh | 230,000 | 2026-12-05 | glitch-other | gameplay edit (seen (thumbnail)) | youtu.be/gDX9FcLVG-Q |
| 32 | 7,527,865 | Having the family together is peace of mind #gta #gta6 #shorts #kpop | Mu Mu Life Diary | 2,650,000 | 2026-12-06 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/NAMMbFbjSyQ |
| 33 | 7,404,734 | Don’t play #gta6 with your parents around | Steven He | 14,500,000 | 2026-12-01 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/4oCAZhs2To8 |
| 34 | 7,281,121 | This GTA 6 Setting Can Make Driving Feel SO Much Better! #gta6 #gaming | dimfected | 218,000 | 2026-12-01 | tips-guide | gameplay edit (seen (thumbnail)) | youtu.be/H7jkf7d_FRs |
| 35 | 6,884,019 | Jason Forgot How to Eat in GTA 6 💀 | GTAInsider | 1,180 | 2026-12-09 | streamer | streamer clip (seen (thumbnail) + description) | youtu.be/oPyrEtVYAL0 |
| 36 | 6,614,759 | Best GAME in The World? GTA 6, Minecraft, Fortnite | GelNox | 1,750,000 | 2026-12-07 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/E7BPj8TaqZo |
| 37 | 6,501,244 | GTA6 hui Kharaab😱😂 #chetanmonga #comedy #shorts | Cheri's World | 24,200,000 | 2026-12-05 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/fQklH2qef4s |
| 38 | 6,466,132 | Turning Barbie into Lucia (GTA 6) | EverythingDolls | 1,850,000 | 2026-11-30 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/2dRHKFFsXtc |
| 39 | 6,336,375 | Cuando Juegas Demasiado GTA 6🤣⚠️#comedia | Rossi | 648,000 | 2026-12-06 | skit-lifestyle | skit-animation (seen (thumbnail)) | youtu.be/cmk-9NcSrVk |
| 40 | 6,265,494 | Just Deleted GTA 6's First-Person Mode | PatchedOut | 16,300 | 2026-12-01 | patch-drama | VO explainer (seen (thumbnail)) | youtu.be/SwKqP43_whU |
<!--/T-->

### (a2) Every lane-relevant Short at 100K+, by cluster

<!--T:lane-relevant-->
**taiwan-flag-china**

- 4,504,313 · 2026-12-08 · China Wants Rockstar to Fix GTA 6 Because Of This · PatchedOut (16,300 subs) · VO explainer · youtu.be/YsAQjzOXhVM · Taiwan flag on an auto shop; China state media (description)
- 289,606 · 2026-12-04 · GTA6見中華民國國旗 陸網友批辱華 群起舉報｜TVBS新聞 @TVBSNEWS01 · TVBS NEWS (3,340,000 subs) · gameplay edit · youtu.be/dhXW8czHgnI

**patch-drama**

- 6,265,494 · 2026-12-01 · Just Deleted GTA 6's First-Person Mode · PatchedOut (16,300 subs) · VO explainer · youtu.be/SwKqP43_whU · patch removed the phone first-person glitch; fans refuse to update (description)
- 3,014,250 · 2026-11-30 · GTA 6 Graphics CONTROVERSY · Ben Esherick (1,480,000 subs) · face-cam take · youtu.be/iaBLIg-VJ3A · graphics after update
- 1,324,393 · 2026-11-30 · This new patch made the game look worse and nobody was told #Popular #GTAVI · Path of Pain (95,900 subs) · text card · youtu.be/-aMlAek0rlQ · patch made it look worse
- 252,892 · 2026-12-01 · 😆!!! El GTA 6 tiene peores graficos despues del parche ?  ¡¡¡😆 #rockstar #g · El Mago De Lore (80,200 subs) · gameplay edit · youtu.be/sjS7SdK4FX0
- 137,775 · 2026-12-08 · GTA 6 New Update REMOVES My Favourite Glitch 🤧 · The GTA Assassin (354,000 subs) · gameplay edit · youtu.be/2839JKWFH7o
- 129,827 · 2026-12-01 · DOWNGRADE DE GTA 6😰 #gta6 #gta #gtavi · Zoy Saul (33,900 subs) · gameplay edit · youtu.be/lYU8QjncN5I

**update-patch**

- 759,077 · 2026-11-30 · Nova Atualização GTA 6 #games #gaming #gta #gta6 · Cloide (107,000 subs) · gameplay edit · youtu.be/38fm4z90Eic
- 722,944 · 2026-12-01 · Everything NEW in Today’s GTA 6 Update! · FlayHQ (24,700 subs) · VO explainer · youtu.be/ZjdsauyWjXA
- 384,440 · 2026-11-30 · GTA 6 - Rockstar Releases the Biggest Patch Yet / Update 1.003 · IGN (20,100,000 subs) · news reader · youtu.be/F6s8a2t7it8
- 307,088 · 2026-11-30 · GTA 6 - ОГРОМНОЕ ОБНОВЛЕНИЕ ВЫШЛО / В НЕМ ИСПРАВИЛИ И ИЗМЕНИЛИ БОЛЬШЕ 130 Д · KolBe (8,890 subs) · VO explainer · youtu.be/RIYegTK9gQo
- 268,311 · 2026-12-08 · New GTA 6 Update Has Some Secret Changes... · JorRaptor (1,070,000 subs) · VO explainer · youtu.be/emFO5oLgEgE
- 265,308 · 2026-11-30 · New GTA 6 Update Incoming... (Grand Theft Auto 6 Update) · JorRaptor (1,070,000 subs) · VO explainer · youtu.be/QxktVW6K_V4
- 197,979 · 2026-11-30 · NOUVEAU PATCH GTA 6 ⚠️ Rockstar partage CE QUI CHANGE DANS LE JEU · Jeux Vidéo Magazine (434,000 subs) · gameplay edit · youtu.be/UBwCS0wCfco
- 193,668 · 2026-11-30 · ALERTE GTA 6 : Un NOUVEAU PATCH se déploie sur PS5 & XBOX Series ⭐ · Jeux Vidéo Magazine (434,000 subs) · gameplay edit · youtu.be/Fa5IDyaHrYQ
- 192,021 · 2026-12-08 · GTA 6 just got an update! · SpawnPoiint (1,320,000 subs) · VO explainer · youtu.be/aVvPH5aeYV8
- 185,290 · 2026-11-30 · The New GTA VI Patch Has HUGE Changes! 🤯 · MrRoflWaffles (2,440,000 subs) · VO explainer · youtu.be/rNv2myuP7zc
- 181,733 · 2026-12-08 · GTA 6 Just Got a HUGE NEW Update! · FlayHQ (24,700 subs) · VO explainer · youtu.be/UHOdPQhHVhA
- 134,892 · 2026-12-01 · GTA6 역대급 패치, 엑박 유저만 울상인 이유 🎮 GTA 6 Update 1.003 · 글로벌무비 (20,300 subs) · gameplay edit · youtu.be/4etIvWI3TVc
- 110,231 · 2026-12-08 · GTA 6 ATUALIZOU RAPAZIADA! #games #jogos #gaming #gta #gta6 #rockstargames  · MuriloCZ (121,000 subs) · gameplay edit · youtu.be/CRiJrpizwYE
- 108,439 · 2026-12-07 · The FINAL Delivery UPDATE In GTA 6‼️#gta6 #gta5 #gta · Brutan (5,850 subs) · gameplay edit · youtu.be/XNB9NzVzFJE

**news-industry**

- 2,897,110 · 2026-12-03 · GTA 6 EXPANSIONS CONFIRMED #shorts · jacobweeby (2,370,000 subs) · skit-animation · youtu.be/mB6MVOYWEoE · skit about "expansions confirmed"
- 1,994,940 · 2026-12-08 · What Made More Money GTA VI In One Day Or These Franchsies? #shorts #money  · Makeshift Project (2,560,000 subs) · face-cam take · youtu.be/RalknyJFbAQ
- 1,929,399 · 2026-12-09 · GTA6 coming to SAMSUNG SMART TVs.. before PC · CarterPCs (4,270,000 subs) · face-cam take · youtu.be/kCUSXIt-JH4
- 1,470,976 · 2026-12-07 · The Best GTA 6 Merch - Rockstar News #gta6 #gtavi #gtaonline · DarkViperAU (2,400,000 subs) · face-cam take · youtu.be/eG8ARDfzKLE
- 798,473 · 2026-11-30 · GTA 6 Just EXPOSED Call of Duty · Reforge Gaming (77,900 subs) · VO explainer · youtu.be/9_KPzrbWLxs · CoD daily players -42% after GTA 6 (Alinea estimate, per description)
- 387,254 · 2026-12-02 · GTA 6 Online Could Be a Completely Different Game · Reforge Gaming (77,900 subs) · VO explainer · youtu.be/u2u91MiY2oc
- 189,571 · 2026-12-04 · Social Media Is Lying To You About GTA 6... · ZoneX (49,400 subs) · VO explainer · youtu.be/Vt5RCU-NDnA
- 179,973 · 2026-12-07 · GTA 6 ONLINE WILL COST YOU $40..! · James Flux (130,000 subs) · VO explainer · youtu.be/CQ3At-vZPYg
- 159,062 · 2026-12-01 · Why Nobody Is Watching GTA 6 Anymore 😰!? #shorts #shortvideo · Reconic (230,000 subs) · VO explainer · youtu.be/eO4mRYaG2Z0
- 107,171 · 2026-12-06 · The Easiest Award For GTA 6 - Rockstar News #gta6 #gtavi #gtaonline · DarkViperAU (2,400,000 subs) · VO explainer · youtu.be/RWJxqg4XwkI

**real-world**

- 3,186,473 · 2026-12-07 · GTA 6 is reducing IRL crime?? · CarterPCs (4,270,000 subs) · face-cam take · youtu.be/DLRL8VgVS78
- 1,256,412 · 2026-12-07 · No way bro lives in GTA 6 IRL · BloxKing (734,000 subs) · face-cam take · youtu.be/gPJfRJfLbwI
- 856,892 · 2026-12-03 · GTA 6 MAKES THE WORLD SAFER?? · Ben Esherick (1,480,000 subs) · face-cam take · youtu.be/ye686pm70oo
- 491,407 · 2026-12-03 · Repair shop overwhelmed with console issues after GTA 6 launch · Queen City News (272,000 subs) · news reader · youtu.be/jC1ectO6j7E
- 271,017 · 2026-12-04 · Wildlife Biologist Reacts To GTA 6 Crocodile Attacks · Forrest Galante (3,140,000 subs) · face-cam take · youtu.be/Z0PHBHCykQo
- 249,273 · 2026-11-30 · GTA 6 Easter Egg – I've Actually Been Here IRL! 🤯🏍️ #bennybagz #gta6 #Easte · Benny_Bagz (497 subs) · gameplay edit · youtu.be/ZDKD2ftnbEo

**cast-actors**

- 8,680,512 · 2026-12-06 · GTA 6 Lucia Hates Getting Typecast! · Cayo (16,100 subs) · on-camera clip (actor) · youtu.be/u6nDxtxO5kg · Manni L. Perez on typecasting (description)
- 2,760,110 · 2026-12-02 · Manni Perez vs Lucia's Laugh in GTA 6 😂 · ShayhUP! (849 subs) · on-camera clip (actor) · youtu.be/DiFSaBH5ASA
- 1,307,046 · 2026-12-08 · The Moment Manni L. Perez Reveals Herself As Lucia In GTA 6 · The GTA Insider (11,900 subs) · on-camera clip (actor) · youtu.be/BMjz5LQSWcE
- 933,742 · 2026-12-03 · GTA 6's Mandy Actress Reacts to Her Character's Dark Side · GTA HeatSide (11,200 subs) · on-camera clip (actor) · youtu.be/mT04BtTTlO8
- 898,543 · 2026-12-02 · Lucia's Voice Actor REVEALS How She Got Cast in GTA 6 🤯 · Wasted HQ (4,860 subs) · on-camera clip (actor) · youtu.be/zoPax-9K4kw
- 504,681 · 2026-12-02 · Lucia’s Real-Life Voice Actress Laughing vs GTA 6! 😭❤️ #GTA6 #shorts · Vice City Vault (183 subs) · on-camera clip (actor) · youtu.be/nh_23ldXxkA
- 396,316 · 2026-12-02 · Meet Manni L. Perez, the Real Lucia From GTA 6 🥹❤️ #gta6 · DanielVI (14,700 subs) · on-camera clip (actor) · youtu.be/MPUq1rLiof0
- 174,284 · 2026-12-01 · Meet the Actors Behind Jason and Lucia in GTA 6 · LeonidaFM (145 subs) · VO explainer · youtu.be/XixzgVP1qa8
- 156,242 · 2026-11-30 · GTA 6’s Lucia Learned to Fight the Same Way Her Actress Did · Dead Frame (9,710 subs) · gameplay edit · youtu.be/9zhPjPrTkE8

**streamer**

- 6,884,019 · 2026-12-09 · Jason Forgot How to Eat in GTA 6 💀 · GTAInsider (1,180 subs) · streamer clip · youtu.be/oPyrEtVYAL0 · Joe Bartolozzi (description)
- 6,055,464 · 2026-11-30 · NickEh30 Unlocks A New Worst GTA6 Ending 💔 · UnrealShortx (32,500 subs) · streamer clip · youtu.be/9ctUWiNnUz8
- 5,925,001 · 2026-11-30 · Jynxzi Reacts to Nick Eh 30's GTA 6 Progress 💀😭#jynxzi #nickeh30 #gta6 #sho · Junko Clipzz (37,900 subs) · streamer clip · youtu.be/ZebmI-S2PQU
- 4,219,101 · 2026-11-30 · Agent00 Used EVERY Cheat in GTA 6! 😭 · ClipMadeHim (74,800 subs) · streamer clip · youtu.be/HlAPoAn0YDU
- 3,740,471 · 2026-12-03 · How Did IShowSpeed Lose 52 Hours of GTA 6 in One Second? 🎮 · StarXplained (18,700 subs) · skit-animation · youtu.be/0muwS2bpfFA
- 2,795,126 · 2026-12-01 · Joe Bart Tries the Unlimited Money Glitch in GTA 6! 💰😭 · JB4Clips (8,720 subs) · streamer clip · youtu.be/N0IKsGjPItQ
- 2,746,012 · 2026-12-02 · GamerFleet's reaction to the GTA 6 ending after 60+ hours 😭#shorts #gta6 · Vice Cut (12,500 subs) · streamer clip · youtu.be/-iFROu-CIcg
- 1,823,557 · 2026-12-01 · Jyada Bak**di Nhi💀#shorts #gamerfleet #gta / MONTAGEM ZORA (Slowed) · MinevidZ (472,000 subs) · streamer clip · youtu.be/AY3fNqP4bYk
- 1,538,501 · 2026-12-01 · CHARLIE MEETS NIKO BELLIC IN GTA 6  #moistcritikal #penguinz0 #gta6 · Cr1tikally Online (11,800 subs) · streamer clip · youtu.be/VYwLRU1W4hU
- 1,391,400 · 2026-12-06 · The Impossible GTA 6 Run Happened Already · Ben Esherick (1,480,000 subs) · face-cam take · youtu.be/dX_gO8IXscM · speedrun feat
- 1,320,060 · 2026-12-02 · Streamers Then vs Now (GTA 5 vs GTA 6) 😎 · horrid (29,400 subs) · gameplay edit · youtu.be/ioLsPdqw1YA
- 1,152,688 · 2026-11-30 · Nick Eh 30's GTA 6 Money Glitch Backfired · PatchedOut (16,300 subs) · VO explainer · youtu.be/D8eZQhfbZlU
- 526,388 · 2026-12-01 · Joe Bart Tries the Unlimited Money Glitch in GTA 6 👀💸 · JBTclips (4,530 subs) · streamer clip · youtu.be/yW96p_fVg_A
- 408,414 · 2026-12-04 · CELLBIT FICOU HORAS NUM JOGO SECRETO DO GTA 6!😲 #gta6 #ps5 #xbox #videogame · LorenCortes (442 subs) · streamer clip · youtu.be/P9R_gYMk_f4
- 397,024 · 2026-12-02 · GTA 6 turned Nick Eh 30 evil.. 💔 #nickeh30 #gta6 #gtaclips · DeltaFN (1,460 subs) · streamer clip · youtu.be/7uf--ycXG9w
- 394,597 · 2026-12-01 · Jynxzi Reacts to NickEh30's Most Evil Moments in GTA 6! 💀😭 · iboclips (288,000 subs) · streamer clip · youtu.be/VseczHVtJE4
- 372,568 · 2026-11-30 · Joe Bart Reacts to NickEh30 Doing the Unlimited Money Glitch in GTA 6 👀💸 · JBTclips (4,530 subs) · streamer clip · youtu.be/NX3Q8WExTDE
- 368,793 · 2026-12-04 · MORALITY SYSTEM IN GTA 6  #moistcritikal #penguinz0 #gta6 · Cr1tikally Online (11,800 subs) · streamer clip · youtu.be/dgVAhRWHdmo
- 368,490 · 2026-12-02 · Joe Bart Said He'd Never Do The GTA 6 Money Glitch 💀... · Not The Real Joe Bart (26,600 subs) · streamer clip · youtu.be/zKBodIS-pNE
- 301,593 · 2026-12-06 · deutsche streamer entdecken geheime Easter Eggs in GTA6 🤫😳 · Talahon Moderator🎤 (179,000 subs) · streamer clip · youtu.be/ZU1yDEBhSv8
- 289,485 · 2026-12-03 · Who ACTUALLY Got The Best Ending In GTA 6? 🏆 #GTA6Ending #IShowSpeed #KaiCe · spamzzz (262 subs) · streamer clip · youtu.be/6PG8FiLP1Qc
- 177,377 · 2026-12-01 · Charlie See's Niko Bellic In GTA 6 #moistcritikal #penguinz0 #shorts #gta # · Moist Charlie Clips (1,340,000 subs) · streamer clip · youtu.be/_GbMy5JDftk
- 162,270 · 2026-12-01 · Travis Scott Just Sent Kai Cenat an Exclusive GTA 6 Gift 👀 · FTPFLAME (314,000 subs) · VO explainer · youtu.be/nDcyHFTn3G0 · Travis Scott gift to Kai Cenat
- 150,165 · 2026-12-07 · Nogla Broke the Vanoss Crew's GTA 6 Recording... and Terroriser Exposed Him · Epic_Chip_Gaming (152 subs) · streamer clip · youtu.be/fx5lvZa6Tj4

**tga-goty**

- 3,160,171 · 2026-12-02 · GAME OF THE YEAR: GTA 6 VS ZELDA · AAnana. (613,000 subs) · skit-animation · youtu.be/ML3sL2o1bns
- 2,170,955 · 2026-12-07 · Agent Voted GTA 6 For EVERY Single Category At The Game Awards 💀😭 · DailyPlug4L (20,900 subs) · streamer clip · youtu.be/Krkyqpn9hmw
- 1,974,612 · 2026-12-07 · OCARINA OF TIME HAS BEATEN GTA 6 #shorts · jacobweeby (2,370,000 subs) · face-cam take · youtu.be/DtLi0DP7JZA
- 1,209,833 · 2026-12-05 · The PROBLEM with The Game Awards 💀 · Stormfall33 (664,000 subs) · face-cam take · youtu.be/KmeoDLP5Kmc
- 875,819 · 2026-12-03 · Game of the Year 2026? 🗿🔥/ MONTAGEM ZORA (Slowed) - #shorts #edit · SIGMA (1,640 subs) · gameplay edit · youtu.be/T7vk1F5-FPo
- 379,609 · 2026-12-07 · The Game Awards if GTAVI wins Game of the Year #tga #thegameawards #gta · Pooper (7,030 subs) · skit-animation · youtu.be/VZuAAXWXeic
- 320,525 · 2026-12-05 · هل هتفوز بلعبة السنة 2026؟ 🏆 / GTA 6 · Zaiin (134,000 subs) · VO explainer · youtu.be/-KEBu7Voc48
- 303,671 · 2026-12-08 · Can ANYONE Beat GTA 6 for GOTY? 🤔 · Garett (894,000 subs) · VO explainer · youtu.be/R6OIs9jC3hY
- 228,876 · 2026-11-30 · Who wanna get some breakfast #gta6 #gamingshorts #gta #gaming #goty · Fluxboys (2,040 subs) · gameplay edit · youtu.be/g3-A3bh4qgY
- 170,405 · 2026-12-04 · Um jogo brasileiro desafiou GTA 6 pro Goty? #goty #thenewyearsschool #jogos · Locomotiva (1,040,000 subs) · gameplay edit · youtu.be/yMblS9mCzJE
- 155,778 · 2026-12-06 · E se o Zelda ganhar o Game Awards? Fã de GTA 6 apostou alto #shorts · Pulei o Tutorial (219 subs) · skit-animation · youtu.be/NzkvBseU-Wg
- 135,467 · 2026-12-08 · QUEM GANHOU O PS5 PRO DO GTA 6 PODE VOTAR NO GOTY? · BOTÃO CLIPES (198 subs) · gameplay edit · youtu.be/FP2ZFCKL52g
- 129,333 · 2026-12-02 · GTA6 Game Of The Decade · More1980sGamer (482,000 subs) · gameplay edit · youtu.be/SX6RqsE7S1s

**controversy**

- 771,686 · 2026-12-02 · Gta 6 Is Woke? · Calvin James (533,000 subs) · face-cam take · youtu.be/YDhkqGRg5uE

**money-glitch**

- 1,598,726 · 2026-12-03 · GTA 6 Unlimited Money Glitch ACTUALLY WORKS! 💰 #gta6 · Lord Maani (441,000 subs) · gameplay edit · youtu.be/DGBxSAzQ16k
- 840,988 · 2026-12-02 · NEW GTA 6 Unlimited Money Glitch - AFTER PATCH🤑 #GTA6 · OiAvogadro (40,700 subs) · gameplay edit · youtu.be/kZ9OWQ2ao_A
- 521,920 · 2026-12-09 · New WORKING GTA 6 Money Glitch - AFTER PATCH🤑 #GTA6 · OiAvogadro (40,700 subs) · gameplay edit · youtu.be/yFIpHxnIMNY
- 397,213 · 2026-12-04 · I Lost $100,000 dollars Because of This Gta 6 secret money Glitch 🤯 #gta · Danish Gamer (279,000 subs) · gameplay edit · youtu.be/qD343utlXKo
- 305,535 · 2026-12-01 · GTA 6 Money Glitch STILL Works After the Latest Update? · Venom Gaming (184,000 subs) · face-cam take · youtu.be/pLZLxjunXrw
- 177,122 · 2026-12-03 · *NEW* GTA 6 UNLIMITED MONEY GLITCH: MAKE $1,000,000 IN MINUTES! #gta6 · XMBWesley (52,400 subs) · gameplay edit · youtu.be/lsrOiLL6TjE
- 150,307 · 2026-12-08 · Gta 6 unlimited ￼Money hidden secret glitch 🤯 #gta · Danish Gamer (279,000 subs) · gameplay edit · youtu.be/a9h6OBYvoUI
- 142,039 · 2026-12-05 · *NEVER SEEN* NEW GTA 6 MONEY GLITCH! 1 MILLION PER MIN! GTA 6 MONEY GLITCH! · Mile High 28 (18,500 subs) · gameplay edit · youtu.be/xLnnR_Fi_3I
- 115,076 · 2026-12-07 · *NEVER SEEN* NEW GTA 6 MONEY GLITCH! 1 MILLION PER MIN! GTA 6 MONEY GLITCH! · Mile High 28 (18,500 subs) · gameplay edit · youtu.be/w09QG903cFs
- 105,204 · 2026-12-09 · GTA 6 NEW GOD MODE MONEY GLITCH AFTER PATCH 1.0.3.1 #gta6 #viralshrotvideo  · Anubis_RD (41,800 subs) · gameplay edit · youtu.be/rIRPws-bQqs
- 104,938 · 2026-12-01 · 업데이트된 GTA6 돈복사버그 막혔을까? · 사포 (5,590 subs) · gameplay edit · youtu.be/Z9YipKrIrys
- 100,901 · 2026-12-03 · Metodo dei Soldi in Loop su Gta 6 · FL4NE (339,000 subs) · gameplay edit · youtu.be/1L9BJTqjQhw

**theory-story**

- 3,829,223 · 2026-12-06 · GTA 6 DESERVES THIS ENDING… 💀🔥 / GTA 6 Cinematic Edit #shorts · OMKAR PLAYS (17,200 subs) · gameplay edit · youtu.be/hDlPxW1vqbo
- 3,642,284 · 2026-12-01 · MY GTA 6 ending (BRO I WANT TO CRY) · ItssMrO (1,100,000 subs) · streamer clip · youtu.be/O8eTHqIIHsg
- 3,474,777 · 2026-12-02 · Will We See Niko Again? 😮🔥 #gta #gta6 #grandtheftauto · NampoGaming (987,000 subs) · gameplay edit · youtu.be/Uk6hoUa9TZc
- 2,235,136 · 2026-11-30 · Why GTA 6 Players Are Leaving Lucia in Prison on Purpose · Tio Bit (35,200 subs) · VO explainer · youtu.be/3zcnh2R8-hI
- 1,269,938 · 2026-12-08 · The Good Ending We Need In Gta 6! #gta #shorts #gta5 #gta6 · EpicVerseX7r (344,000 subs) · gameplay edit · youtu.be/N5oCdujJtxY
- 949,062 · 2026-12-03 · Is Mandy the Serial Killer of GTA 6 · Tio Bit (35,200 subs) · VO explainer · youtu.be/oguQtKlH5xQ
- 926,216 · 2026-12-04 · Are GTA 6 Races Rigged? · Tio Bit (35,200 subs) · VO explainer · youtu.be/oamjF5O9p9k
- 916,196 · 2026-11-30 · What Happens If Jason Stays in the Bunker in GTA 6? · FeastTheEast (148 subs) · gameplay edit · youtu.be/ghYFnoNjcbI
- 370,232 · 2026-12-01 · This NEW GTA 6 Secret Ending Will Break Your Heart! 💔 · NewSeeker (7,330 subs) · gameplay edit · youtu.be/ru01SlIAbuQ
- 171,227 · 2026-11-30 · If Jason brings Lucia to Mandy, this happens.. · Unbra (35,700 subs) · gameplay edit · youtu.be/fhZF0J4geB8

**irl-gift-family**

- 12,976,829 · 2026-11-30 · Ranking five funniest GTA 6 gift ever moments 🎯#shorts · ZynexAura (55,700 subs) · IRL clip · youtu.be/sNT2PiWoN2k
- 8,773,852 · 2026-12-06 · The GTA 6 Surprise 😭 #gta6 #gta #shorts · Wholesomezei (901,000 subs) · IRL clip · youtu.be/FY63mXWO3Pg
<!--/T-->

## (b) Topic clusters, ranked by pull

**How to read the tables.**
- **Each search asks for 50 results in view-count order, but what comes back is a sample, not a strict top 50.**
  - The Agent00 cheat Short (4,219,101) matches the streamer query (s09), yet it only surfaced in s05, while s09's best
    is 1,583,935.
  - s11 (Taiwan) and s12 (cast) run down to rows with 4 and 34 views. YouTube estimates only 376 and 75 matches for those
    queries, so those two searches are close to the whole topic.

  So a cluster median is the median of this sample, not of all uploads. A low median means the sample is cold. It is
  strongest evidence where the search is close to complete (Taiwan, cast) or where several searches agree.
- "Stitch-portable": the winning picture is a real person's on-camera voice (streamer, actor, anchor, dev, official), or
  the story can be told with such voices plus receipt cards. "Partial" needs game picture underneath.

<!--T:(b) clusters-->
| Cluster (since 30 Nov) | Shorts | Median | Best (channel) | 500K+ | of them from channels <100K subs | 1M+ | Formats of the 500K+ rows | Stitch-portable |
|---|---|---|---|---|---|---|---|---|
| gameplay-funny | 103 | 1,184,873 | 20,293,248 (GTA Verse) | 60 | 34 | 53 | gameplay edit 52, skit-animation 5, VO explainer 2, streamer clip 1 | no |
| skit-lifestyle | 56 | 4,974,581 | 51,320,463 (CraftVerse Paper) | 53 | 16 | 52 | skit-animation 51, IRL clip 1, gameplay edit 1 | no |
| secrets-eggs | 95 | 411,125 | 8,250,177 (EdgarFtw) | 42 | 21 | 32 | gameplay edit 37, VO explainer 4, skit-animation 1 | no |
| compare | 19 | 3,742,645 | 25,390,331 (Nixen Games) | 17 | 9 | 17 | gameplay edit 16, skit-animation 1 | no |
| streamer | 73 | 26,015 | 6,884,019 (GTAInsider) | 13 | 11 | 12 | streamer clip 9, skit-animation 1, face-cam take 1, gameplay edit 1, VO explainer 1 | yes |
| theory-story | 12 | 937,639 | 3,829,223 (OMKAR PLAYS) | 8 | 5 | 5 | gameplay edit 4, VO explainer 3, streamer clip 1 | partial |
| nostalgia | 8 | 2,385,839 | 23,163,904 (DPEX EDITZ) | 7 | 5 | 6 | gameplay edit 6, skit-animation 1 | no |
| cast-actors | 38 | 2,554 | 8,680,512 (Cayo) | 6 | 6 | 3 | on-camera clip (actor) 6 | yes |
| glitch-other | 11 | 246,648 | 8,485,759 (Drifty) | 5 | 1 | 4 | gameplay edit 5 | no |
| tga-goty | 75 | 10,951 | 3,160,171 (AAnana.) | 5 | 2 | 4 | face-cam take 2, skit-animation 1, streamer clip 1, gameplay edit 1 | yes |
| news-industry | 18 | 133,116 | 2,897,110 (jacobweeby) | 5 | 1 | 4 | face-cam take 3, skit-animation 1, VO explainer 1 | yes |
| tips-guide | 12 | 232,566 | 7,281,121 (dimfected) | 4 | 2 | 3 | gameplay edit 4 | no |
| patch-drama | 8 | 195,333 | 6,265,494 (PatchedOut) | 3 | 2 | 3 | VO explainer 1, face-cam take 1, text card 1 | yes |
| real-world | 7 | 491,407 | 3,186,473 (CarterPCs) | 3 | 0 | 2 | face-cam take 3 | yes |
| money-glitch | 42 | 52,357 | 1,598,726 (Lord Maani) | 3 | 2 | 1 | gameplay edit 3 | no |
| irl-gift-family | 2 | 10,875,340 | 12,976,829 (ZynexAura) | 2 | 1 | 2 | IRL clip 2 | no |
| update-patch | 39 | 68,638 | 759,077 (Cloide) | 2 | 1 | 0 | gameplay edit 1, VO explainer 1 | yes |
| taiwan-flag-china | 46 | 1,664 | 4,504,313 (PatchedOut) | 1 | 1 | 1 | VO explainer 1 | yes |
| controversy | 1 | 771,686 | 771,686 (Calvin James) | 1 | 0 | 0 | face-cam take 1 | yes |
| snow-winter | 28 | 2,485 | 31,300 (NZK) | 0 | 0 | 0 | - | yes |
<!--/T-->

**Since 5 Dec only:**

<!--T:(b2)-->
| Cluster (since 5 Dec) | Shorts | Median | Best (channel) | 500K+ | of them from channels <100K subs | 1M+ | Formats of the 500K+ rows | Stitch-portable |
|---|---|---|---|---|---|---|---|---|
| skit-lifestyle | 40 | 4,372,622 | 51,320,463 (CraftVerse Paper) | 38 | 11 | 37 | skit-animation 38 | no |
| gameplay-funny | 66 | 1,237,439 | 12,372,270 (KittyKittyLickLick) | 37 | 18 | 35 | gameplay edit 31, skit-animation 3, VO explainer 2, streamer clip 1 | no |
| secrets-eggs | 48 | 431,371 | 4,107,775 (AmarOnly) | 21 | 11 | 17 | gameplay edit 18, VO explainer 3 | no |
| compare | 6 | 3,123,195 | 13,782,321 (TIMENG) | 5 | 4 | 5 | gameplay edit 5 | no |
| nostalgia | 4 | 2,385,839 | 3,505,304 (RMaxxEdits) | 4 | 3 | 4 | gameplay edit 4 | no |
| tga-goty | 56 | 10,365 | 2,170,955 (DailyPlug4L) | 3 | 1 | 3 | face-cam take 2, streamer clip 1 | yes |
| news-industry | 13 | 50,453 | 1,994,940 (Makeshift Project) | 3 | 0 | 3 | face-cam take 3 | yes |
| cast-actors | 11 | 1,430 | 8,680,512 (Cayo) | 2 | 2 | 2 | on-camera clip (actor) 2 | yes |
| streamer | 28 | 18,610 | 6,884,019 (GTAInsider) | 2 | 1 | 2 | streamer clip 1, face-cam take 1 | yes |
| theory-story | 4 | 647,315 | 3,829,223 (OMKAR PLAYS) | 2 | 1 | 2 | gameplay edit 2 | partial |
| real-world | 2 | 2,221,442 | 3,186,473 (CarterPCs) | 2 | 0 | 2 | face-cam take 2 | yes |
| irl-gift-family | 1 | 8,773,852 | 8,773,852 (Wholesomezei) | 1 | 0 | 1 | IRL clip 1 | no |
| glitch-other | 1 | 7,728,985 | 7,728,985 (Relishh) | 1 | 0 | 1 | gameplay edit 1 | no |
| taiwan-flag-china | 40 | 1,554 | 4,504,313 (PatchedOut) | 1 | 1 | 1 | VO explainer 1 | yes |
| tips-guide | 3 | 135,158 | 1,105,892 (Misleading) | 1 | 0 | 1 | gameplay edit 1 | no |
| money-glitch | 29 | 31,785 | 521,920 (OiAvogadro) | 1 | 1 | 0 | gameplay edit 1 | no |
| update-patch | 22 | 45,208 | 268,311 (JorRaptor) | 0 | 0 | 0 | - | yes |
| patch-drama | 3 | 7,895 | 137,775 (The GTA Assassin) | 0 | 0 | 0 | - | yes |
| snow-winter | 28 | 2,485 | 31,300 (NZK) | 0 | 0 | 0 | - | yes |
<!--/T-->

**Lane sub-cuts** (title regex fixed before counting; odds = (hits + 0.96) / (n + 4), hits = 500K+):

<!--T:lane sub-cuts-->
| Cut | Shorts | Median | Best | 500K+ | of them from channels <100K subs | odds of 500K+ |
|---|---|---|---|---|---|---|
| cast: actor on camera (title: laugh/reveal/typecast/reacts/warm-up/spoke/talking) | 11 | 504,681 | 8,680,512 | 6 | 6 | 0.46 |
| cast: trivia / text (the rest of cast-actors) | 27 | 1,491 | 396,316 | 0 | 0 | 0.03 |
| streamer: everyone except Speed / Kai (topic streamer) | 33 | 368,793 | 6,884,019 | 12 | 10 | 0.35 |
| streamer: Speed / Kai (topic streamer, title: speed/kai) | 40 | 15,717 | 3,740,471 | 1 | 1 | 0.04 |
| streamer: all | 73 | 26,015 | 6,884,019 | 13 | 11 | 0.18 |
| theory-story: all | 12 | 937,639 | 3,829,223 | 8 | 5 | 0.56 |
| real-world: all | 7 | 491,407 | 3,186,473 | 3 | 0 | 0.36 |
| patch-drama: all | 8 | 195,333 | 6,265,494 | 3 | 2 | 0.33 |
| patch-drama: since 5 Dec | 3 | 7,895 | 137,775 | 0 | 0 | 0.14 |
| news-industry: all | 18 | 133,116 | 2,897,110 | 5 | 1 | 0.27 |
| taiwan-flag-china: all | 46 | 1,664 | 4,504,313 | 1 | 1 | 0.04 |
| taiwan-flag-china: without PatchedOut | 45 | 1,655 | 289,606 | 0 | 0 | 0.02 |
| tga-goty: all | 75 | 10,951 | 3,160,171 | 5 | 2 | 0.08 |
| tga-goty: since 5 Dec | 56 | 10,365 | 2,170,955 | 3 | 1 | 0.07 |
| money-glitch: all | 42 | 52,357 | 1,598,726 | 3 | 2 | 0.09 |
| money-glitch: "after patch" in title | 23 | 37,473 | 840,988 | 2 | 2 | 0.11 |
| update-patch: all | 39 | 68,638 | 759,077 | 2 | 1 | 0.07 |
| update-patch: since 8 Dec | 19 | 28,110 | 268,311 | 0 | 0 | 0.04 |
| BAFTA longlist (title) | 35 | 31 | 1,534 | 0 | 0 | 0.02 |
| snow-winter: all | 28 | 2,485 | 31,300 | 0 | 0 | 0.03 |
<!--/T-->

**Per search** (the 12 API searches; rows kept = 180 s or less, since 30 Nov, on-topic):

<!--T:per-search-->
| Search | q (file) | totalResults (YouTube estimate) | kept | Median | Best | 500K+ | lowest kept row |
|---|---|---|---|---|---|---|---|
| s01 | gta6_nov30-dec05 | 1,000,000 | 46 | 5,208,307 | 27,964,892 | 45 | 491,407 |
| s02 | gta6_dec05-dec07 | 865,310 | 49 | 4,472,132 | 51,320,463 | 44 | 112,222 |
| s03 | gta6_last72h | 914,474 | 50 | 1,934,948 | 17,310,460 | 45 | 112,222 |
| s04 | news_pc_rockstar | 1,000,000 | 46 | 3,900,108 | 27,964,892 | 44 | 309,312 |
| s05 | glitch | 157,430 | 45 | 135,158 | 4,219,101 | 11 | 44,215 |
| s06 | update_patch | 130,259 | 44 | 222,313 | 6,265,494 | 15 | 52,638 |
| s07 | theory_secret | 256,442 | 45 | 589,934 | 5,925,001 | 25 | 171,227 |
| s08 | drama | 101,012 | 46 | 369,512 | 3,160,171 | 17 | 8,843 |
| s09 | streamers | 85,211 | 49 | 17,941 | 1,583,935 | 2 | 4,028 |
| s10 | tga | 80,091 | 48 | 20,178 | 3,160,171 | 3 | 3,254 |
| s11 | taiwan_china | 376 | 46 | 1,664 | 4,504,313 | 1 | 4 |
| s12 | cast | 75 | 48 | 1,888 | 8,680,512 | 7 | 34 |
<!--/T-->

## (c) Rising: posted in the last 72 h and already well above the channel's normal

**The rule was written down before the fetch** (in `rising.py`):
- A candidate is a pool Short published at or after 2026-12-07T15:15Z with at least 100,000 views.
- It is RISING if its views are at least 3× the median of the channel's previous 15 Shorts (180 s or less, from the
  channel's Shorts-only uploads playlist).
- With fewer than 5 earlier Shorts, the verdict is n/a.

The lane reading is in the bottom line above.

<!--T:rising-->
- candidates (pool Shorts published >= 2026-12-07T15:15Z with >= 100,000 views): 64; RISING: 45, n/a (<5 prior): 1, normal: 18

| Ratio | Verdict | Views | Published (UTC) | Title | Channel | Subs | Prior-15 median | Topic | Portable |
|---|---|---|---|---|---|---|---|---|---|
| 4678.7x | RISING | 10,737,710 | 2026-12-07T16:45 | ROCKSTAR COOKED WITH GTA 6... | RENZI | 5,890 | 2,295 | gameplay-funny | no |
| 613.1x | RISING | 1,478,090 | 2026-12-07T18:45 | #gta6 | KMillion | 5,990 | 2,411 | gameplay-funny | no |
| 241.7x | RISING | 6,884,019 | 2026-12-09T03:00 | Jason Forgot How to Eat in GTA 6 💀 | GTAInsider | 1,180 | 28,484 | streamer | yes |
| 240.3x | RISING | 379,609 | 2026-12-07T15:29 | The Game Awards if GTAVI wins Game of the Year #tga #thegame | Pooper | 7,030 | 1,580 | tga-goty | yes |
| 236.1x | RISING | 3,505,304 | 2026-12-08T13:28 | 13 Years Of Unforgettable Memories 💔🥀#shorts #gta5 #gta #gta | RMaxxEdits | 35,100 | 14,849 | nostalgia | no |
| 178.8x | RISING | 8,213,856 | 2026-12-08T11:00 | Gangnam style Trend / VICE CITY / GTA 6 GAMEPLAY#shorts #vir | Mr Mandal Magic | 6,730 | 45,932 | skit-lifestyle | no |
| 169.7x | RISING | 2,503,746 | 2026-12-09T00:00 | GTA 6 VS ROBLOX: A DIFERENÇA DE GRÁFICOS É ABSURDA! 🤯🐎🔥 #gta | Klebinho | 47,700 | 14,758 | compare | no |
| 146.3x | RISING | 9,248,595 | 2026-12-07T20:43 | Can Characters Keep Their Balance? - GTA6 | MrJemison | 9,110 | 63,210 | compare | no |
| 125.0x | RISING | 150,165 | 2026-12-07T16:38 | Nogla Broke the Vanoss Crew's GTA 6 Recording... and Terrori | Epic_Chip_Gaming | 152 | 1,201 | streamer | yes |
| 123.7x | RISING | 17,310,460 | 2026-12-07T19:00 | #gta6#avengers#shorts | GTA6·罪城超英狂徒 | 17,100 | 139,973 | skit-lifestyle | no |
| 94.8x | RISING | 2,578,125 | 2026-12-08T18:51 | „Hey papi” was all I needed🤪 #gta #gaming #gta6 #gtavi | GjonyBronx | 4,400 | 27,196 | gameplay-funny | no |
| 83.8x | RISING | 2,544,093 | 2026-12-08T10:44 | It's Hard to Say Goodbye to the memories made together!❤️‍🩹😭 | W Razexss | 66,100 | 30,346 | nostalgia | no |
| 82.9x | RISING | 3,742,645 | 2026-12-08T11:27 | GTA 6 vs The Last of Us Part 2 – Sand Physics Comparison 💀 # | GameCompare | 24,000 | 45,121 | compare | no |
| 74.5x | RISING | 4,514,843 | 2026-12-08T09:51 | They Kept This 18 Year Old Meme ALIVE in GTA 6?! #shorts #ga | LOLIK | 144,000 | 60,606 | gameplay-funny | no |
| 72.5x | RISING | 4,001,491 | 2026-12-07T17:25 | Ranking GTA 6 Aura Farming Moments😱 | Rank All 67 | 99,300 | 55,212 | gameplay-funny | no |
| 64.0x | RISING | 1,347,973 | 2026-12-09T03:47 | #gta  #gta6  #shorts | Qatil x 2.0 | 26,800 | 21,069 | gameplay-funny | no |
| 62.6x | RISING | 1,335,068 | 2026-12-09T10:30 | 倒霉的鲁米#gta  #gta6  #shorts #kpop | Mu Mu Life Diary | 2,650,000 | 21,316 | skit-lifestyle | no |
| 60.3x | RISING | 1,269,938 | 2026-12-08T13:38 | The Good Ending We Need In Gta 6! #gta #shorts #gta5 #gta6 | EpicVerseX7r | 344,000 | 21,053 | theory-story | partial |
| 47.5x | RISING | 105,204 | 2026-12-09T05:30 | GTA 6 NEW GOD MODE MONEY GLITCH AFTER PATCH 1.0.3.1 #gta6 #v | Anubis_RD | 41,800 | 2,217 | money-glitch | no |
| 43.3x | RISING | 1,307,046 | 2026-12-08T19:00 | The Moment Manni L. Perez Reveals Herself As Lucia In GTA 6 | The GTA Insider | 11,900 | 30,210 | cast-actors | yes |
| 42.8x | RISING | 3,054,471 | 2026-12-08T14:01 | Choose correct! in GTA 6 Lucia x Jason Duval x giant rock#gt | Easy Crafts | 95,100 | 71,393 | skit-lifestyle | no |
| 39.7x | RISING | 1,281,776 | 2026-12-07T18:30 | GTA 6 Has SECRET Cutscenes If You Fail the Prologue Easter E | Captain Eggcellent But Shorter | 50,700 | 32,262 | secrets-eggs | no |
| 36.7x | RISING | 2,035,663 | 2026-12-08T16:47 | Ranking GTA 6 Aura Farming Moments😱 | Rank All 67 | 99,300 | 55,454 | gameplay-funny | no |
| 29.4x | RISING | 1,184,873 | 2026-12-08T10:00 | Beer is All You Need to Rob the Store in GTA 6 | Kai Inc | 2,210 | 40,334 | gameplay-funny | no |
| 25.3x | RISING | 1,740,956 | 2026-12-09T16:00 | Finally got my forklift certification in GTA 6 🔥 | Leonida Stunts | 327,000 | 68,748 | gameplay-funny | no |
| 18.5x | RISING | 2,600,458 | 2026-12-08T19:00 | Cuando Amas a GTA 6 | KVK Airsoft | 101,000 | 140,899 | skit-lifestyle | no |
| 17.8x | RISING | 808,601 | 2026-12-07T22:46 | THERE IS A HIDDEN MESSAGE IN A SONG ON GTA 6… 👀 #gta6 #easte | BTwomey | 5,260 | 45,326 | secrets-eggs | no |
| 14.2x | RISING | 179,973 | 2026-12-07T22:19 | GTA 6 ONLINE WILL COST YOU $40..! | James Flux | 130,000 | 12,653 | news-industry | yes |
| 10.5x | RISING | 521,920 | 2026-12-09T05:33 | New WORKING GTA 6 Money Glitch - AFTER PATCH🤑 #GTA6 | OiAvogadro | 40,700 | 49,701 | money-glitch | no |
| 9.9x | RISING | 135,467 | 2026-12-08T21:00 | QUEM GANHOU O PS5 PRO DO GTA 6 PODE VOTAR NO GOTY? | BOTÃO CLIPES | 198 | 13,674 | tga-goty | yes |
| 9.8x | RISING | 2,364,101 | 2026-12-07T17:31 | Jason Picked An Easy Fight 😭🔥 / Arthur Morgan / #gta6 #short | swayer | 302,000 | 240,670 | secrets-eggs | no |
| 9.1x | RISING | 1,580,929 | 2026-12-07T19:16 | These Are The 5 Best Legendary Vehicles in GTA 6! | StillWanted | 23,900 | 174,236 | secrets-eggs | no |
| 9.0x | RISING | 6,614,759 | 2026-12-07T17:47 | Best GAME in The World? GTA 6, Minecraft, Fortnite | GelNox | 1,750,000 | 733,122 | skit-lifestyle | no |
| 8.9x | RISING | 5,946,725 | 2026-12-07T20:00 | GTA 6 as Lipsticks?Which Color Would You Dare to Wear? 💚💄#gt | Miss.Khrystya | 13,500 | 664,930 | skit-lifestyle | no |
| 6.7x | RISING | 1,535,738 | 2026-12-07T18:00 | The Mud Girl From the GTA 6 | Tio Bit | 35,200 | 229,766 | gameplay-funny | no |
| 6.5x | RISING | 1,994,940 | 2026-12-08T15:29 | What Made More Money GTA VI In One Day Or These Franchsies?  | Makeshift Project | 2,560,000 | 305,522 | news-industry | yes |
| 5.6x | RISING | 2,908,224 | 2026-12-07T23:05 | EN GTA 6 TODAVIA SIRVE ESTE TRUCO | Cano | 2,940,000 | 515,101 | gameplay-funny | no |
| 5.6x | RISING | 115,076 | 2026-12-07T18:00 | *NEVER SEEN* NEW GTA 6 MONEY GLITCH! 1 MILLION PER MIN! GTA  | Mile High 28 | 18,500 | 20,611 | money-glitch | no |
| 5.5x | n/a (<5 prior) | 5,632,808 | 2026-12-08T09:30 | 露西亚再找什么东西呢#gta  #gta6  #shorts #kpop | Mu Mu Life Diary | 2,650,000 | 1,018,001 | skit-lifestyle | no |
| 5.3x | RISING | 4,504,313 | 2026-12-08T14:00 | China Wants Rockstar to Fix GTA 6 Because Of This | PatchedOut | 16,300 | 849,926 | taiwan-flag-china | yes |
| 4.6x | RISING | 2,679,372 | 2026-12-09T07:46 | Stealing a Different Vehicle Every Level in GTA 6 🚔  @Rockst | Air Run | 3,910,000 | 577,981 | gameplay-funny | no |
| 4.1x | RISING | 125,278 | 2026-12-08T00:56 | Don't Miss Donnie's SECRET Stash in GTA 6! | Ultimate Survival | 13,200 | 30,304 | secrets-eggs | no |
| 3.8x | RISING | 1,731,784 | 2026-12-08T15:28 | Existe um jacaré mutante no GTA 6! | Kyno | 11,400 | 457,449 | secrets-eggs | no |
| 3.6x | RISING | 326,571 | 2026-12-07T18:30 | I Found a Sunken Treasure Ship in GTA 6! | CtrlAltPlay | 161,000 | 90,950 | secrets-eggs | no |
| 3.4x | RISING | 268,311 | 2026-12-08T14:49 | New GTA 6 Update Has Some Secret Changes... | JorRaptor | 1,070,000 | 78,994 | update-patch | yes |
| 3.0x | RISING | 1,147,993 | 2026-12-08T00:26 | GTA6 o UNA DYSON, QUE PREFIEREN?😏🔥#gta #gta6 #humor | MENAESC1 | 1,470,000 | 377,400 | skit-lifestyle | no |
| 2.9x | normal | 1,868,699 | 2026-12-08T00:36 | 🤯📈 GTA 6 & Fortnite can't beat this game | Guestique | 1,370,000 | 650,755 | gameplay-funny | no |
| 1.8x | normal | 1,113,635 | 2026-12-07T17:00 | While playing GTA 6 at Butters' house, Kenny's spirit appear | South Park Studios | 3,270,000 | 616,813 | skit-lifestyle | no |
| 1.6x | normal | 1,469,216 | 2026-12-08T12:11 | GTA 6 Fez O GTA 5 Ser Esquecido | Studio CI | 2,510,000 | 905,595 | gameplay-funny | no |
| 1.4x | normal | 2,227,585 | 2026-12-07T23:00 | GTA 6 nostalgia 🥹 | monium | 2,210,000 | 1,622,368 | nostalgia | no |
| 1.2x | normal | 1,819,588 | 2026-12-07T22:43 | Get The Most Iconic Person In GTA 6 | JayWayyGaming | 146,000 | 1,558,064 | secrets-eggs | no |
| 1.0x | normal | 1,523,518 | 2026-12-09T01:06 | When you Want PLAY GTA 6, but mom..🤣 | MiAnimation🎬 | 7,210,000 | 1,527,286 | skit-lifestyle | no |
| 0.9x | normal | 137,775 | 2026-12-08T15:53 | GTA 6 New Update REMOVES My Favourite Glitch 🤧 | The GTA Assassin | 354,000 | 159,587 | patch-drama | yes |
| 0.8x | normal | 9,363,672 | 2026-12-08T09:30 | #gta6 | FactoHQ | 2,390,000 | 11,126,688 | skit-lifestyle | no |
| 0.8x | normal | 181,733 | 2026-12-08T23:06 | GTA 6 Just Got a HUGE NEW Update! | FlayHQ | 24,700 | 224,361 | update-patch | yes |
| 0.8x | normal | 192,021 | 2026-12-08T18:56 | GTA 6 just got an update! | SpawnPoiint | 1,320,000 | 245,121 | update-patch | yes |
| 0.8x | normal | 1,940,498 | 2026-12-08T16:09 | Tu Madre No te deja Jugar GTA 6😡⚠️#comedia | YERRIKILLERXD | 11,000,000 | 2,489,327 | skit-lifestyle | no |
| 0.7x | normal | 1,929,399 | 2026-12-09T02:42 | GTA6 coming to SAMSUNG SMART TVs.. before PC | CarterPCs | 4,270,000 | 2,819,016 | news-industry | yes |
| 0.6x | normal | 1,583,515 | 2026-12-08T14:00 | Tu hermano no te deja jugar al GTA 6 😂 | Ivan Santonick | 856,000 | 2,500,504 | skit-lifestyle | no |
| 0.6x | normal | 110,231 | 2026-12-08T13:30 | GTA 6 ATUALIZOU RAPAZIADA! #games #jogos #gaming #gta #gta6  | MuriloCZ | 121,000 | 176,110 | update-patch | yes |
| 0.6x | normal | 2,923,955 | 2026-12-09T06:30 | Can My Brother Steal a Supercar from a GTA 6 Dealership to W | Scalpo | 8,100,000 | 4,800,351 | skit-lifestyle | no |
| 0.5x | normal | 303,671 | 2026-12-08T20:18 | Can ANYONE Beat GTA 6 for GOTY? 🤔 | Garett | 894,000 | 606,135 | tga-goty | yes |
| 0.3x | normal | 150,307 | 2026-12-08T15:45 | Gta 6 unlimited ￼Money hidden secret glitch 🤯 #gta | Danish Gamer | 279,000 | 444,964 | money-glitch | no |
| 0.3x | normal | 1,494,915 | 2026-12-08T06:30 | Can GTA 6 Thieves Steal My Expensive Supercar 😱 | Scalpo | 8,100,000 | 5,107,912 | gameplay-funny | no |
<!--/T-->

### The peer: PatchedOut, every GTA 6 Short since launch

<!--T:PatchedOut-->
| Published (UTC) | Views | Title |
|---|---|---|
| 2026-11-19T08:00 | 1,173,664 | GTA 6’s $100 Edition Is A Battle Pass |
| 2026-11-20T08:00 | 45,496 | How GTA 6 Is Stealing Game Of The Year |
| 2026-11-21T20:00 | 75,536 | Rockstar Made Being A Furry Illegal In GTA 6? |
| 2026-11-26T12:00 | 2,202,972 | Rockstar's Worst GTA 6 Nightmare Just Came True |
| 2026-11-29T06:00 | 740,375 | GTA 6 Multiplayer Is Already On PC... |
| 2026-11-30T00:00 | 1,152,688 | Nick Eh 30's GTA 6 Money Glitch Backfired |
| 2026-11-30T11:00 | 1,657,935 | Hackers Gave GTA 6 What Rockstar Wouldn't |
| 2026-12-01T13:00 | 6,265,850 | Just Deleted GTA 6's First-Person Mode |
| 2026-12-02T11:00 | 56,046 | Rockstar Couldn't Stop GTA 6 First Person |
| 2026-12-03T11:00 | 174,223 | Rockstar Cut A Whole City Out Of GTA 6? |
| 2026-12-04T11:00 | 113,724 | How Rockstar Is Secretly Making You Pay For GTA 6 Twice |
| 2026-12-08T14:00 | 4,505,466 | China Wants Rockstar to Fix GTA 6 Because Of This |
| 2026-12-10T14:00 | 2,856 | GTA 6 Fans Got Revenge on Zelda |

- older than a day: 12; at 500K+: 7; median 946,531
<!--/T-->

## (d) Instagram (Chrome, read only, 10 Dec ~21:50-22:30 PKT)

**Method:** `memory/reference-instagram-reading-method.md`.
- The search pages are keyword grids.
- On a post page I read the second `<section>` (likes / comments / reposts / shares) and the first `<time>` (UTC).
- Views appear only on the author's `/reels/` tab.
- `pace.sh instagram` returned 0 before each of the 23 page loads, and no block message appeared.
- The raw reads are in `ig/reads.jsonl`.
- The keyword grid ranks by relevance, not by views, so its top tiles are often tiny accounts. Read the likes, not the rank.
- Shortcode dating was used only to choose which posts to open; every date below comes from the post page.

| Topic | Post | Author | Posted (UTC) | Likes / comments / reposts / shares | Views |
|---|---|---|---|---|---|
| Cast, actress on camera | DgXQhBUOKsX, reel: "the real-life actress behind Lucia is Manni L. Perez" | trendingwhy (213k followers) | 2026-11-30 | 52.8k / 668 / 1,059 / 10.5k | **2.4m**, 164.9× the median of its other 14 visible reels (14,550) |
| Cast trivia | DgfOHOKNutg, image: the Lucia and Jason actors' dogs together | gtavinewsjournal | 2026-12-03 | 11.7k / 110 / 318 | image |
| Cast, the laugh beat reposted late | Dgte8S2B6Cq, reel | filmwelt24 | 2026-12-09 | 12 likes, 0 comments | not read |
| Streamer (NickEh30) | DgtFWXBu61C, reel: "The Vice City Butcher strikes again" | nickeh30gta6 | 2026-12-08 | 88 / 3 / 5 / 16 | not read |
| Streamer (NickEh30) | Dgk9miHNMuU, reel: Nick's relationship meter with Lucia | 9r.clips | 2026-12-05 | 12 / 1 / 3 | not read |
| Taiwan flag | Dgkh4aPNXMs, image | dispropagandainsta | 2026-12-05 | 2,038 / 236 / 61 | image |
| Taiwan flag | Dgr35QOiEz3, image: Global Times criticism | clashreportcr | 2026-12-08 | 194 / 64 / 7 | image |
| Patch (first person) | DgYdLVmDYNm, image: the update kills the first-person glitch | igndotcom | 2026-11-30 | 32k / 675 / 300 | image |
| Patch (first person) | DgoY-fjx7O0, reel: how to get first person after the patch | mongy.himself | 2026-12-07 | 33 / 11 | not read |
| TGA | DgqRvlJEdtC, image: "GTA VI has advanced to the final round of the Players' Voice award ... 100% community voted" | rockstargames | 2026-12-07 | **163k / 2,108 / 3,008** | image |
| TGA (before the window) | Df2eRd7CEm0, reel: "GTA 6 is nominated for so many game awards" | nixstahh | 2026-11-17 | 71.8k / 784 / 3,377 / 15.4k | not read |
| Real-world crime | DgosfTnSKxj, reel: "GTA 6 is reducing IRL crime??" | carterpcs_ (1.3m followers) | 2026-12-07 | 30.5k / 332 / 1,154 / 2,050 | **491k**, 1.2× the median of his other 18 visible reels (420,000) |
| Real-world crime | Dgg2AFrx2Fl, reel: "gta 6 reduces crime?" | benesherick | 2026-12-04 | 14.7k / 115 / 666 / 3,121 | not read |

Two searches, "manni l perez" and "gta 6 news", returned "No results" on the keyword page. Neither showed a block
message.

**What Instagram adds:**
- **Cast with the actress on camera is the strongest signal on both platforms.** trendingwhy's Manni reel got 2.4m
  views, 164.9× that account's normal; on YouTube, Cayo's got 8,680,512. A late repost of the laugh beat (9 Dec) got 12
  likes, so the beat that has already been told is spent: a new on-camera moment is needed.
- **Real-world crime pulls, but it rode CarterPCs' own audience:**
  - Instagram: 491k, 1.2× his normal.
  - YouTube: 3,186,473. His median for the 15 Shorts before 9 Dec was 2,819,016 (rising report).
  - Ben Esherick's crime reel: 14.7k likes.
- **TGA:** the biggest posts are Rockstar's own Players' Voice post (163k likes, 7 Dec) and nominations day (71.8k likes,
  17 Nov). Rockstar's post asking fans to vote is a direct receipt for F1-B ("Fans Decide 10% Of GOTY").
- **Patch, the Taiwan flag and Nick clips belong to news outlets or tiny accounts on Instagram:**
  - IGN got 32k likes on patch day.
  - The Taiwan-flag and Nick posts got 12-2,038 likes.

**Coverage limit.** I read 13 posts, short of the ~25 aimed for, and only the first one or two relevance-ranked tiles
per search. So "the top reels" are established only where a big account surfaced: cast (trendingwhy), TGA (Rockstar,
nixstahh), crime (CarterPCs, Ben Esherick) and patch day (IGN). For streamer clips, the Taiwan flag and theory, the
Instagram read is thin; theory was not searched at all.

## (e) Dead topics: lots of uploads, nobody watching

All numbers come from the lane sub-cuts table in (b). They describe the API sample (see "How to read" in (b)): the
Taiwan and cast searches are close to complete; the others are samples.

| Topic | Shorts | Median | Best | 500K+ | Note |
|---|---|---|---|---|---|
| Taiwan flag, without PatchedOut | 45 | 1,655 | 289,606 (TVBS News) | 0 | Told by news outlets and about 40 small faceless channels between 4 and 9 Dec. PatchedOut's 4,504,313 took the whole topic. |
| BAFTA longlist (title) | 35 | 31 | 1,534 | 0 | The earlier BAFTA dead-form finding still holds. |
| Snow in the files | 28 | 2,485 | 31,300 (NZK) | 0 | |
| Cast trivia without the actor on camera | 27 | 1,491 | 396,316 | 0 | Fees, sacrifices, "was in GTA 5". With her on camera: median 504,681. |
| Speed / Kai streamer Shorts | 40 | 15,717 | 3,740,471 (an animation) | 1 | The $1M race and ending clips. Mostly from s09, which missed at least one big streamer Short (see (b)), so this is dead in this sample. |
| TGA / GOTY, since 5 Dec, before the show | 56 | 10,365 | 2,170,955 | 3 | The wins are creator takes. Re-measure after Fri 05:30 PKT. |
| Update / patch, since 8 Dec | 19 | 28,110 | 268,311 | 0 | The big update channels are running at 0.6-0.9× their normal. |
| Patch drama, since 5 Dec | 3 | 7,895 | 137,775 | 0 | The first-person-deleted beat (6,265,494) is used up. |
| Money glitch, all | 42 | 52,357 | 1,598,726 | 3 | "After patch" versions are rising on small glitch channels, but this is how-to gameplay, not our format. |

## Small-channel outliers (views at least 50× subs, 500K+)

<!--T:small-channel-->
| Views | Subs | x subs | Title | Channel | Topic | Format |
|---|---|---|---|---|---|---|
| 5,172,919 | 593 | 8723 | Lucia got bad play in GTA6...😭 #shorts #gta6 #gta #gta5 | Brasken | gameplay-funny | gameplay edit |
| 916,196 | 148 | 6190 | What Happens If Jason Stays in the Bunker in GTA 6? | FeastTheEast | theory-story | gameplay edit |
| 6,884,019 | 1,180 | 5833 | Jason Forgot How to Eat in GTA 6 💀 | GTAInsider | streamer | streamer clip |
| 3,213,352 | 969 | 3316 | Should You Kill or Spare the Red Hulk in GTA 6? 💪 #gta6 #gtavi #shorts | Shortcut Club | secrets-eggs | gameplay edit |
| 2,760,110 | 849 | 3251 | Manni Perez vs Lucia's Laugh in GTA 6 😂 | ShayhUP! | cast-actors | on-camera clip (actor) |
| 504,681 | 183 | 2757 | Lucia’s Real-Life Voice Actress Laughing vs GTA 6! 😭❤️ #GTA6 #shorts | Vice City Vault | cast-actors | on-camera clip (actor) |
| 7,801,687 | 2,840 | 2747 | I Saved an NPC's Life in GTA 6 / GTA 6 GAMEPLAY / #gta6 #gaming #npc # | Man vs Gamez | gameplay-funny | gameplay edit |
| 8,875,186 | 3,330 | 2665 | The Secret to a JACKED Jason in GTA 6 🤫 (I Turned Jason Into a BEAST ) | NyxVice | gameplay-funny | gameplay edit |
| 5,469,374 | 2,210 | 2474 | Beer is All You Need to Rob a Store in GTA 6 | Kai Inc | gameplay-funny | gameplay edit |
| 16,605,195 | 7,590 | 2187 | Gangnam styleTrend / VICE CITY / GTA 6 GAMEPLAY#shorts #viral | MR KISHAN CARTOONS | skit-lifestyle | skit-animation |
| 10,737,710 | 5,890 | 1823 | ROCKSTAR COOKED WITH GTA 6... | RENZI | gameplay-funny | gameplay edit |
| 976,141 | 537 | 1817 | O QUE TEM NESSA TORRE DO GTA 6? | Luan Ardigó Ramos | secrets-eggs | gameplay edit |
| 4,175,762 | 2,320 | 1799 | Ain’t no way #gta6 #gta #rockstargames | ReverseRants | gameplay-funny | gameplay edit |
| 3,149,743 | 1,870 | 1684 | 😍 Noob to Legend! GTA 6 Logo Drawing Levels 🎨🔥 #shorts | Rudransh Art's | skit-lifestyle | skit-animation |
| 25,390,331 | 18,700 | 1357 | Gta To Gta 6 ~ Car Door Vs Train😱🔥#gta #gtavicecity #gta4 #gta5 #gta6  | Nixen Games | compare | gameplay edit |
| 8,213,856 | 6,730 | 1220 | Gangnam style Trend / VICE CITY / GTA 6 GAMEPLAY#shorts #viral | Mr Mandal Magic | skit-lifestyle | skit-animation |
| 4,919,805 | 4,570 | 1076 | RANKING BEST GTA VI MOMENTS # #gta6 #viral #usa #shorts | REGTA | gameplay-funny | gameplay edit |
| 4,472,132 | 4,400 | 1016 | NOTHING I’D RATHER DO🤪 #gta # #gaming #gta6 #gtavi | GjonyBronx | gameplay-funny | streamer clip |
| 9,248,595 | 9,110 | 1015 | Can Characters Keep Their Balance? - GTA6 | MrJemison | compare | gameplay edit |
| 17,310,460 | 17,100 | 1012 | #gta6#avengers#shorts | GTA6·罪城超英狂徒 | skit-lifestyle | skit-animation |
| 15,112,204 | 15,600 | 968 | Wife Destroyed His GTA 6 Gaming Setup! 😂🎮 #shorts#viral#trending | 𝐕𝐞𝐧𝐮  | skit-lifestyle | skit-animation |
| 27,964,892 | 37,500 | 745 | The weirdest GTA 6 copy I've ever seen 🥀😂 #gta #funny #shorts | Anker_eufyMake | skit-lifestyle | IRL clip |
| 1,340,701 | 1,830 | 732 | This Random NPC Tries to ROB a Store in GTA 6?! | Best GTA 6 Shorts | gameplay-funny | gameplay edit |
| 615,622 | 859 | 716 | BEST TATTOO LOCATIONS IN GTA 6 ⭐️🌴 #gta6 #gaming #fyp #viral | Trend 🏁 | tips-guide | gameplay edit |
| 4,843,202 | 8,090 | 598 | Gangnam style Trend / VICE CITY / GTA 6 GAMEPLAY#shorts #viral | Arif Magic Reveal 2 | skit-lifestyle | skit-animation |
| 2,113,522 | 3,560 | 593 | You're Using Focus Wrong in GTA 6 | Loredonia | tips-guide | gameplay edit |
| 2,578,125 | 4,400 | 585 | „Hey papi” was all I needed🤪 #gta #gaming #gta6 #gtavi | GjonyBronx | gameplay-funny | gameplay edit |
| 8,680,512 | 16,100 | 539 | GTA 6 Lucia Hates Getting Typecast! | Cayo | cast-actors | on-camera clip (actor) |
| 1,184,873 | 2,210 | 536 | Beer is All You Need to Rob the Store in GTA 6 | Kai Inc | gameplay-funny | gameplay edit |
| 875,819 | 1,640 | 534 | Game of the Year 2026? 🗿🔥/ MONTAGEM ZORA (Slowed) - #shorts #edit | SIGMA | tga-goty | gameplay edit |
| 2,583,897 | 5,510 | 468 | Beers in GTA 6 are the best weapons 😭 Part 3 #gta6  #gtavi | The Gaming Toad | gameplay-funny | gameplay edit |
| 12,372,270 | 26,600 | 465 | Pirating With Just Brews 🍺 / Grand Theft Auto 6 | KittyKittyLickLick | gameplay-funny | gameplay edit |
| 843,855 | 1,860 | 453 | El secreto MÁS OSCURO de GTA 6: 3 francotiradores y un OVNI 👽 #gta | FactX Explained | secrets-eggs | gameplay edit |
| 5,946,725 | 13,500 | 440 | GTA 6 as Lipsticks?Which Color Would You Dare to Wear? 💚💄#gta6 #shorts | Miss.Khrystya | skit-lifestyle | skit-animation |
| 1,790,312 | 4,120 | 434 | Where to find the immortal NPC and how to take down the unkillable NPC | WeAreRPGGods | secrets-eggs | gameplay edit |
| 5,509,590 | 12,700 | 433 | GTA 6 Players Are Already Finding Ways to Go Broke 😂 | Hello Hooman | gameplay-funny | gameplay edit |
| 2,749,807 | 6,650 | 413 | Living a peaceful life in Chapter 1... | WAY2LIT | gameplay-funny | gameplay edit |
| 8,485,759 | 20,700 | 409 | The Bike Glide is in GTA 6 | Drifty | glitch-other | gameplay edit |
| 6,265,494 | 16,300 | 384 | Just Deleted GTA 6's First-Person Mode | PatchedOut | patch-drama | VO explainer |
| 3,083,255 | 8,090 | 381 | Do bodies decompose in GTA 6 like in RDR2? 👀 #GTA6 #RDR2 #RockstarGame | Vander EN 🇺🇸 | gameplay-funny | gameplay edit |
| 5,792,614 | 15,500 | 373 | 💰 GTA 6: RAPINA IN BANCA + PORTAVALORI! 130.000$ DI BOTTINO! 🔥 | Game On Italia | gameplay-funny | gameplay edit |
| 3,116,249 | 8,450 | 368 | GTA6 Had Some Seriously Creepy Snacke Secrets! #gta | Elden Files | secrets-eggs | gameplay edit |
| 4,454,067 | 12,700 | 350 | He Really Thought His $2 Million Was Safe in GTA 6 💀 | Hello Hooman | gameplay-funny | gameplay edit |
| 23,163,904 | 69,400 | 333 | ❤ We Grew Up With GTA 5... Now lt'sTime to Move On! #gta #shorts #gta6 | DPEX EDITZ | nostalgia | gameplay edit |
| 1,054,296 | 3,230 | 326 | GTA 6 Most Insane Detail You Missed 🤯 | cryotalks | secrets-eggs | gameplay edit |
| 2,795,126 | 8,720 | 320 | Joe Bart Tries the Unlimited Money Glitch in GTA 6! 💰😭 | JB4Clips | streamer | streamer clip |
| 2,718,471 | 8,540 | 318 | Is GTA 5 Still Better Than GTA 6? Part-3 | Snap Gaming | compare | gameplay edit |
| 5,923,327 | 18,700 | 316 | Trying Viral GTA 6 Jelly Lips😱🌴🫦 | RedMur | skit-lifestyle | skit-animation |
| 1,290,005 | 4,400 | 293 | JASON eating GOOD😭🤪 #gta #gaming #gta6 #gtavi | GjonyBronx | gameplay-funny | gameplay edit |
| 4,355,575 | 15,000 | 290 | When GTA 6 becomes An Emotion🥹 #gta6 #ps5 #gta #emotions #game #shorts | Tushar Dewangan 2.0 | nostalgia | skit-animation |
| 11,948,521 | 42,400 | 281 | Gangnam style Trend / VICE CITY / GTA 6 GAMEPLAY #shorts #viral | SATEESH MAGIC BOY | skit-lifestyle | skit-animation |
| 4,504,313 | 16,300 | 276 | China Wants Rockstar to Fix GTA 6 Because Of This | PatchedOut | taiwan-flag-china | VO explainer |
| 4,353,234 | 17,300 | 251 | GTA 6 on an OLED is insane.. #gta6 #rockstargames #grandtheftauto6 #sh | smokeyIm2fried | gameplay-funny | gameplay edit |
| 1,478,090 | 5,990 | 246 | #gta6 | KMillion | gameplay-funny | gameplay edit |
| 535,602 | 2,220 | 241 | GTA 6 Has a Hilarious San Andreas Easter Egg! #gta6 #gtagameplay #gami | Quiet Pixel | secrets-eggs | gameplay edit |
| 3,970,994 | 16,900 | 234 | GTA VI vs 1fps vs 120fps - PlayStation Gameplay!!! | The Classic Ali | compare | gameplay edit |
| 12,976,829 | 55,700 | 232 | Ranking five funniest GTA 6 gift ever moments 🎯#shorts | ZynexAura | irl-gift-family | IRL clip |
| 3,829,223 | 17,200 | 222 | GTA 6 DESERVES THIS ENDING… 💀🔥 / GTA 6 Cinematic Edit #shorts | OMKAR PLAYS | theory-story | gameplay edit |
| 2,746,012 | 12,500 | 219 | GamerFleet's reaction to the GTA 6 ending after 60+ hours 😭#shorts #gt | Vice Cut | streamer | streamer clip |
| 1,052,739 | 5,260 | 200 | SOMEONE IS STALKING US IN GTA 6… 😳 #gta6 #easteregg #rockstar #mystery | BTwomey | secrets-eggs | gameplay edit |
| 3,740,471 | 18,700 | 200 | How Did IShowSpeed Lose 52 Hours of GTA 6 in One Second? 🎮 | StarXplained | streamer | skit-animation |
| 6,055,464 | 32,500 | 186 | NickEh30 Unlocks A New Worst GTA6 Ending 💔 | UnrealShortx | streamer | streamer clip |
| 3,652,992 | 19,700 | 185 | GTA 6 vs GTA 5 - Which Game Has best physics🔥#Shorts #GTA5 #GTA6 #GTAV | YODDHA PLAYZ | compare | gameplay edit |
| 898,543 | 4,860 | 184 | Lucia's Voice Actor REVEALS How She Got Cast in GTA 6 🤯 | Wasted HQ | cast-actors | on-camera clip (actor) |
| 2,286,776 | 12,700 | 180 | Find This Hidden American Flag Easter Egg in GTA 6! | Game Record | secrets-eggs | gameplay edit |
| 4,439,043 | 28,200 | 157 | Could we wash a vehicle in GTA 6 with a fire truck | SECOGTA USA | secrets-eggs | gameplay edit |
| 5,925,001 | 37,900 | 156 | Jynxzi Reacts to Nick Eh 30's GTA 6 Progress 💀😭#jynxzi #nickeh30 #gta6 | Junko Clipzz | streamer | streamer clip |
| 3,742,645 | 24,000 | 155 | GTA 6 vs The Last of Us Part 2 – Sand Physics Comparison 💀 #gta6 #thel | GameCompare | compare | gameplay edit |
| 13,782,321 | 89,400 | 154 | 13 Years of Physics Evolution in Rockstar Games - GTA 6 vs RDR 2 vs GT | TIMENG | compare | gameplay edit |
| 808,601 | 5,260 | 153 | THERE IS A HIDDEN MESSAGE IN A SONG ON GTA 6… 👀 #gta6 #easteregg #myst | BTwomey | secrets-eggs | gameplay edit |
| 1,731,784 | 11,400 | 151 | Existe um jacaré mutante no GTA 6! | Kyno | secrets-eggs | gameplay edit |
| 8,913,158 | 68,200 | 130 | GTA 6 as Lipsticks?! Which Color Would You Dare to Wear? 💚💄 #GTA6 #Sho | Dilara Glow Lab | skit-lifestyle | skit-animation |
| 1,538,501 | 11,800 | 130 | CHARLIE MEETS NIKO BELLIC IN GTA 6  #moistcritikal #penguinz0 #gta6 | Cr1tikally Online | streamer | streamer clip |
| 526,388 | 4,530 | 116 | Joe Bart Tries the Unlimited Money Glitch in GTA 6 👀💸 | JBTclips | streamer | streamer clip |
| 1,307,046 | 11,900 | 109 | The Moment Manni L. Perez Reveals Herself As Lucia In GTA 6 | The GTA Insider | cast-actors | on-camera clip (actor) |
| 2,170,955 | 20,900 | 103 | Agent Voted GTA 6 For EVERY Single Category At The Game Awards 💀😭 | DailyPlug4L | tga-goty | streamer clip |
| 51,320,463 | 496,000 | 103 | GTA VI New Character Style 🔥#gta #gta6 #grandtheftauto6 #shorts | CraftVerse Paper | skit-lifestyle | skit-animation |
| 3,505,304 | 35,100 | 99 | 13 Years Of Unforgettable Memories 💔🥀#shorts #gta5 #gta #gta6 #grandth | RMaxxEdits | nostalgia | gameplay edit |
| 1,171,241 | 12,000 | 97 | 3 Secret Bulletproof Cars You Missed in GTA 6 | Wreckage MG | secrets-eggs | gameplay edit |
| 1,052,815 | 11,400 | 92 | Como encontrar um ovo gigante no GTA 6! | Kyno | gameplay-funny | gameplay edit |
| 7,802,054 | 92,100 | 84 | Gangnam style Trend / VICH CITY /GTA 6 GAMEPLAY#shorts #viral | vikas magic | skit-lifestyle | skit-animation |
| 933,742 | 11,200 | 83 | GTA 6's Mandy Actress Reacts to Her Character's Dark Side | GTA HeatSide | cast-actors | on-camera clip (actor) |
| 2,658,323 | 35,200 | 75 | Never Take What This GTA 6 Woman Offers You | Tio Bit | secrets-eggs | VO explainer |
| 1,152,688 | 16,300 | 70 | Nick Eh 30's GTA 6 Money Glitch Backfired | PatchedOut | streamer | VO explainer |
| 1,580,929 | 23,900 | 66 | These Are The 5 Best Legendary Vehicles in GTA 6! | StillWanted | secrets-eggs | gameplay edit |
| 20,293,248 | 315,000 | 64 | What Happens If You Crouch in a Pool in GTA 6? | GTA Verse | gameplay-funny | gameplay edit |
| 2,235,136 | 35,200 | 63 | Why GTA 6 Players Are Leaving Lucia in Prison on Purpose | Tio Bit | theory-story | VO explainer |
| 997,102 | 16,100 | 61 | GTA 6 Lucia Has A Stalker 💀 | Cayo | gameplay-funny | gameplay edit |
| 4,219,101 | 74,800 | 56 | Agent00 Used EVERY Cheat in GTA 6! 😭 | ClipMadeHim | streamer | streamer clip |
| 1,880,149 | 34,200 | 54 | All GTA Protagonists in One Frame! 🤯🐐#gta5  #gta#gta6 | Ghaiming Extra | gameplay-funny | gameplay edit |
| 744,140 | 13,600 | 54 | Make Houses Great Again #shorts | M1NGU5 | gameplay-funny | gameplay edit |
| 2,503,746 | 47,700 | 52 | GTA 6 VS ROBLOX: A DIFERENÇA DE GRÁFICOS É ABSURDA! 🤯🐎🔥 #gta #klebiinh | Klebinho | compare | gameplay edit |
| 1,086,297 | 20,700 | 52 | The Grandfather, Arthur Morgan! 🤯🔥#gta6#gta | XD PANTHER GG | secrets-eggs | gameplay edit |
| 1,347,973 | 26,800 | 50 | #gta  #gta6  #shorts | Qatil x 2.0 | gameplay-funny | gameplay edit |
<!--/T-->

## Off-topic rows dropped

<!--T:off-topic-->
- youtu.be/zByic2UbstE 1,260,330 VicyCut GTA: Stop firing rockets in Michael house #gta6 #gta5 #michael #edit Patch  (GTA 5 footage tagged #gta6)
- youtu.be/k_QlHprDApc 74,618 Legendary Drops: Why Crimson Desert Is My Steam Game of the Year (Crimson Desert)
- youtu.be/5dlLgBkxiic 71,489 Wuthering Impact: WUWA IS DOMINATING The Game Awards?! (Wuthering Waves)
- youtu.be/CDynGLtosHk 7,252 Sừng Của Richie: ANANTA SẼ VẮNG MẶT Ở THE GAME AWARDS? (Ananta)
- youtu.be/_eAVaPZbrq4 2,168 Mattsubie: 2026 Toyota Tacoma drifting in the snow! #tacoma #gta #gta6 #supercars (Toyota Tacoma, #gta6 tag only)
<!--/T-->

## Methods and limits

- **Sample bias:**
  - regionCode=US and relevanceLanguage=en tilt the sample to English. Non-English rows still appear (Hindi skits,
    Portuguese, Chinese).
  - Views were fetched on 10 Dec between about 20:15 and 21:45 PKT. Shorts from 9-10 Dec are still climbing.
- **Launch window:** GTA 6 launched 19 Nov, so almost every GTA 6 Short beats its channel's normal. In the rising test,
  45 of 64 recent 100K+ Shorts cleared 3×.
- **Topic tags** are regex rules on title and tags plus 50 hand-set topics; a wrong tag on a small row would not move a
  median much.
- **Formats:**
  - Of the 240 rows at 500K+: 86 were checked on the cover frame, 3 against the video description, and 43 come from the
    channel.
  - The other 108 are topic-rule defaults, and none of them is in a portable or partly portable cluster.
  - A cover frame shows one frame, not the whole Short.
- **Subscriber counts** are YouTube's rounded figures (3 significant figures).
- **Odds** use (hits + 0.96) / (n + 4); they rank topics, they are not a forecast for this channel.
- **API use:** 12 searches out of the 12 allowed for slug gta6-faceless; 1,354 units for the slug today. Searches across
  all callers today: 43 of the shared 90.
