# Real-footage peers: which MJ / Speed / HP / GTA 6 Shorts channels hit 500K+ most often? (9 Dec 2026, hp-speed session, for the hub)

## ▶ The answer first
**The hub's rule, applied to each channel's topic Shorts (real footage, ≥ 70 %, n ≥ 8, posted 25 Oct-2 Dec), passes five rows. Then each one was tested further:**

| Cell | Window | Further test | Verdict |
|---|---|---|---|
| **GTA 6 clips from streamer / creator channels** (Ben Esherick 17/22, iboclips 13/18, Cr1tikally 7/9; JOE CLIPPER 8/15 and Skyftbl 5/14 below the bar) | **50/78 (64 %)** pooled over all 5 frame-checked real channels | No older period (their first GTA 6 Shorts are 4-17 Nov). **Same channels, same weeks (16 Nov-2 Dec), other topics: 36/99 (36 %).** By week: 25/42, 17/24, then 5/9 (young) | **The only multi-channel lift on file.** 3 of 5 channels clear 70 % alone; the pool does not. It is launch-weeks only. **AW's own GTA 6 Shorts in the same weeks: 0/3 mature** (§ 4) |
| **Nexxo Recaps, Speed stream recaps** | 18/23 | 60/75 in Aug-Oct, tagged blind: **78/98 (80 %)** | Holds, but it is **one channel**. Other Speed clip channels run 31-46 % on the same footage. The cause is unexplained (§ 3) |
| Mr.Pottah, HP fan edits | 10/13 | 21/35 in 6 Aug-24 Oct: **31/48 (65 %)** | Fails, and the format (music edits) is not AW's anyway |
| dns "on-set incident told by the cast" (my cell) | 7/8 | 4/8 tagged blind | Fails. dns HP as a whole: **15/22 (68 %)** (§ 2) |
| Nexxo "two-part arc" (my cell) | 11/11 | 11/14 tagged blind, vs one-event 47/58 | No lift over the channel |

**On MJ, nothing real-footage reaches 70 %.**
- The best is FlairShow at 12/27 (44 %), archival photos + captions.
- Bolt Motivation runs 62/91 (68 %) in its window, all topics, and has only 1 MJ Short (1/1).
- Every MJ channel above 50 % in our files is 3D animation: Chris Story, Wendy and CoziePie.

**A note on the brief:** "highest rate" means **highest among the channels in our saved API reads**, plus 2 Chrome search pages (§ 5). It does not mean the highest on YouTube.

## 1. Every candidate channel, with its rate
**How the windows and hits are defined:**
- **Window:** Shorts (≤ 180 s) posted 25 Oct-9 Dec. "Mature" = posted by 2 Dec, so at least 7 days old.
- **Hit:** 500K+ views, read 9 Dec ~18:05-18:20 PKT through the free `playlistItems` + `videos` calls (`work/api/up_<channel id>.json`).
- **Topic:** a title naming MJ, Speed, HP or GTA 6.
- **Format:** one mid-video auto-frame (`hq2.jpg`) per Short, read by eye (`sheet_1-4.jpg`). "Titles only" means no frame was checked.

| Channel | Subs | Posts/day | Median length | Mature hit rate | Topic hit rate | Format | Teardown pick? |
|---|---|---|---|---|---|---|---|
| MayGoesCrazy | 1.84M | 1.0 | 37 s | **35/39 (90 %)** | 6/7 (GTA 6) | his own scripted POV skits (frames) | No: AW can't make his skits |
| **Nexxo Recaps** | 1.21M | 0.6 | 56 s | **18/23 (78 %)** | 18/23 (Speed) | real stream clips + captions (frames) | **Yes** |
| Mr.Pottah | 314K | 0.3 | 16 s | 10/13 (77 %) | 10/13 (HP) | film / red-carpet fan edits to music (frames) | No: music edits, no story, no spoken open; 21/35 in 6 Aug-24 Oct (`work/api/oos/full_mrpottah.json`) |
| **dns** | 27K | 0.5 | 56 s | 13/19 (68 %) | 5/7 (HP) | cast interview clip + film scene, one-word captions (frames) | **Yes**: the closest to AW's format |
| Lumos fx | 323K | 0.7 | 10 s | 17/26 (65 %) | 17/26 (HP) | film fan edits (frames) | No: same as Mr.Pottah |
| CoziePie | 689K | 0.8 | 33 s | 21/33 (64 %) | 10/14 (MJ alone 9/12) | **3D animation** (3 of 3 frames, `sheet_5.jpg`), the same kind as Chris Story / Wendy | No: not real footage |
| Ben Esherick | 1.48M | 1.5 | 31 s | 27/55 (49 %) | 17/22 (GTA 6) | face-cam commentary (frames) | GTA 6 subset passes: see § 4, cell G |
| Cr1tikally Online | 11K | 0.4 | 29 s | 8/17 | 7/9 (GTA 6) | face-cam clip over GTA gameplay (frame) | GTA 6 subset passes on n = 9: see § 4, cell G |
| SpeedShor7s | 943K | 1.0 | 37 s | 17/37 (46 %) | 7/11 | real photo composite + captions (frame) | |
| FlairShow | 100K | 0.8 | 17 s | 12/27 (44 %) | 8/23 (MJ) | archival MJ photos + captions (frames) | |
| J Bollywood Timeline | 150K | 1.2 | 22 s | 18/41 (44 %) | 8/16 | "X & Y through the years" photo pairs (frames), **possibly AI** (e.g. MJ beside people he may never have stood with) | |
| Goofy Recaps | 3.84M | 2.1 | 27 s | 34/79 (43 %) | 17/37 (Speed) | stream clips (frames) | |
| iboclips | 287K | 2.5 | 17 s | 36/94 (38 %) | 15/22 (GTA 6) | stream clips (frames) | |
| JOE CLIPPER | 63K | 2.3 | 36 s | 32/87 (37 %) | 8/15 | stream clips (frames) | |
| Royal Echoes | 538K | 3.2 | 22 s | 40/122 (33 %) | 19/67 (MJ) | photo pairs with ages and years (frames), **possibly AI** | |
| Rap Vision | 117K | 0.6 | 23 s | 8/25 | 2/8 | titles only | |
| swayer | 302K | 1.3 | 11 s | 15/48 | 13/34 (GTA 6) | titles only (game footage) | |
| Skyftbl | 958K | 2.1 | 30 s | 23/74 (31 %) | 22/71 (Speed) | stream clips (frame) | |
| LEGEND BICKY | 58K | 1.6 | 16 s | 19/68 (28 %) | 19/57 (MJ) | titles only: MJ dance clips to one song | |
| NovaLumosArc | 158K | 4.2 | 11 s | 39/167 (23 %) | 39/167 (HP) | titles only: HP edits | |
| zozyblue | 572K | 4.4 | 18 s | 26/122 (21 %) | 0/1 | titles only (list cut short at 200) | |
| MJAR | 257K | 2.9 | 28 s | 22/111 (20 %) | 14/72 (MJ) | titles only | |
| Fabian | 84K | 3.4 | 40 s | 16/114 (14 %) | 5/12 (HP) | real footage, the famous-face-kindness 🥹❤️ format (hp-speed files) | |
| EraCrown | 28K | 1.4 | 23 s | 7/61 (11 %) | 5/16 | titles only | |
| SLY | 2.07M | 3.5 | 15 s | 14/140 (10 %) | 12/126 (MJ) | real archive clips (mj-one-act files) | |
| A Legend Called MJ | 241K | 0.6 | 30 s | 1/23 (4 %) | 1/23 | titles only | |
| *Bolt Motivation* | 3.22M | 2.6 | 30-60 s | 62/91 (68 %), 25 Oct-28 Nov, views read 5 Dec | MJ 1/1 | real-footage stories (AW's own template) | from `aw-theory-book-2026-12-05/tables/bolt.tsv`, not re-pulled |

**Reading the table:**
- **MJ real footage tops out at 44 %.** Every MJ channel above 50 % in our files is 3D animation: Chris Story and Wendy (FORMAT.md), and now CoziePie (MJ kind acts 9/12, 3 of 3 frames 3D).
- **High rates mostly go with posting at most once a day, with one exception: Bolt (about 2.6 a day, 68 %).** Of the channels pulled here, every one at 64 % or more posts ≤ 1.0 a day: MayGoesCrazy, Nexxo, Mr.Pottah, dns, Lumos fx, CoziePie. Every channel pulled here posting 2+ a day is at 43 % or below (Bolt, from the 5 Dec table, is the exception).
  - That is a channel trait, not something one Short can copy, and its cause is not measured here.
  - **Pooled across all channels:** topic Shorts from ≤ 1/day channels hit 25/37 for Speed and 32/46 for HP. From > 1/day channels: 43/119 and 44/180.

## 2. Teardown A: dns (HP behind-the-scenes, 27K subs)
**The shape of every dns Short** (frames + descriptions in `work/api/vd_dns.json`; who speaks is read from the stills only, with no audio heard, so it is **unverified**):
- A cast member's interview clip, with the teller on camera, cut with the film scene the story is about.
- One gold word on screen at a time.
- Length 38-75 s (median 56). About one post every 2 days.
- Title pattern on every Short: `<Actor/thing> <CAPS VERB> … in <Film>?!`, with no emoji.
- **Retold, not first tellings (unverified, not measured):** the stories look like well-known ones (the Weasley twins and the director's ribs, Lucius's cane, Jennifer Lawrence's crickets).

**Cells, mature window (posted 25 Oct-2 Dec) and earlier Shorts (4 Mar-24 Oct):**
| Cut | Window | Earlier | Both |
|---|---|---|---|
| Harry Potter | 5/7 | 10/15 | **15/22 (68 %)** |
| Hunger Games (off AW's topics) | 6/6 | 1/2 | 7/8 |
| Other films (Marvel, Pixar, Pirates …) | 2/6 | 3/12 | 5/18 (28 %) |
| "On-set incident between people" (my tag; earlier ones tagged blind) | 7/8 | 4/8 | 11/16 (69 %) |
| Everything else | 6/11 | 9/18 + 1/3 borderline | 16/32 (50 %) |
| By length: 46-60 s / 31-45 s / > 60 s | 6/8, 3/5, 4/6 | 4/9, 5/9, 5/11 | no length effect |

So the steady thing at dns is the **franchise**, not the story kind.
- HP and Hunger Games hit; other films don't.
- HP at 68 % (n = 22) is just under the 70 % bar.

**AW already ran one test in this cell.** dns posted "Tom Felton Kept MESSING UP His Lines in Harry Potter?!" on 3 Dec (`KVqLtG2FRJU`, 1,390,761). AW posted the same story on 8 Dec as "Draco Malfoy Kept MESSING Up This Scene 😅" (`C_omxYl_9N0`, 25,958 at one day old, `aw_uploads_2026-12-09.json`). Its 7-day number is the first same-story, real-footage comparison with dns.

## 3. Teardown B: Nexxo Recaps (Speed stream recaps, 1.21M subs)
**The shape of every Nexxo Short** (frames + descriptions in `work/api/vd_nexxo.json` and `work/api/oos/full_nexxo.json`):
- Speed stream clips, often with the second person on screen (KSI, Kai Cenat, Jamal, Ashton Hall, Randy Orton, MrBeast).
- Asterisk captions ("*STRUGGLING*", "*2ND RACE*") and a coloured keyword.
- Length 38-60 s (median 56). About one post every 2 days.
- Title: a lowercase slang line + one emoji + "#ishowspeed". Often it ends on "at the end" (4/4 hit in the window).
- Each description retells the moment as a story: "was streaming when …, then …".

**Retold:** many moments are old.
- Sha'Carri's offer was made "a few years ago".
- The FIFA-cover birthday was first posted 3 Oct.
- Nexxo also reposts its own stories. Three same-story reposts found by description match:

| Story | First post | Repost |
|---|---|---|
| Cheeseburger guessing | 4 Aug, 137,337,931 | 29 Oct, 893,611 |
| FIFA cover | 3 Oct, 17,087,330 | 25 Nov, 1,316,015 |
| Master throw game | 5 Oct, 2,900,760 | 15 Oct, 1,206,338 |

All 3 reposts still cleared 500K, at 15-150× fewer views (n = 3).

**Cells:**
| Cut | Window (posted 25 Oct-2 Dec) | Aug-Oct (tagged blind) |
|---|---|---|
| Two-part arc | 11/11 | 11/14 |
| One event, with a twist or payoff | 7/8 | 47/58 (one-event, any) |
| No event (praise, commentary, a concept) | **0/3** | 2/3 |
| One event, no twist (the gas-station kind act) | 0/1 | (in one-event above) |
| By length: 46-60 s / 31-45 s | 15/18 / 3/5 | 41/50 / 17/22 |
| By month | Nov-early Dec: 18/23 | Aug 18/28, Sep 24/26, Oct 18/21 |

- **Inside Nexxo, nothing I can cut separates hits from misses.** The channel hits on almost everything that has an event in it. The one weak cut, "no event", has n = 6 in all (2/6).
- **What Nexxo does that the 31-46 % Speed channels don't:**
  - longer recaps (56 s median vs 17-37 s);
  - fewer posts (0.6/day vs 1.0-2.5);
  - story descriptions;
  - stitching an earlier moment to a later one.
- But none of these reproduces the rate elsewhere in our files. The gap may be the channel's own audience (1.21M subs, view medians around 11M in Aug-Oct), so treat it as **unexplained**.

## 4. Cells to TEST on AW: rate and n only, never a p for AW (the CALIBRATION rule)
| # | Cell | Peer rate (n) | Holds on older Shorts? | Why it may not transfer |
|---|---|---|---|---|
| 1 | **Speed stream recap, 46-60 s, a story with an event, a second person on screen** (Nexxo's shape) | 78/98 (80 %), one channel | yes (80 % in Aug-Oct) | Same-footage Speed channels run 31-46 %. AW's own Speed Shorts: 73,715 (14 Nov); 27,230 (5 Dec) and 33,393 (7 Dec) are young, 2-4 days old (`aw_uploads_2026-12-09.json`) |
| 2 | **HP behind-the-scenes told by the cast on camera + the film scene, ~50-60 s** (dns' shape) | 15/22 (68 %) | yes (10/15) | Under 70 %. AW's same-story test (`C_omxYl_9N0`) is already running |
| 3 | Real-footage stranger stories (Bolt's shape) | 62/91 (68 %) in window | weaker: 22/46 Aug-Oct | AW's template channel: known to the hub. MJ n = 1 |
| G | **GTA 6 clips: a known streamer / creator reacting to or showing GTA 6, 13-67 s** (Ben Esherick, iboclips, Cr1tikally, JOE CLIPPER, Skyftbl) | 50/78 (64 %) pooled; 3 channels alone at 17/22, 13/18, 7/9 | no older period (launch weeks only); same channels' other topics in the same weeks: 36/99 | **AW's own GTA 6 Shorts in the same weeks: 370,028 (18 Nov), 27,198 (24 Nov), 145,794 (26 Nov) = 0/3; 2,132 (4 Dec, young).** Same story, different channel: AW's "NickEh30's Family Friendly GTA 6" 145,794 against the peers' NickEh30 clips at 7,591,788 (iboclips), 4,783,437 (Ben) and 309,915 (JOE). The launch lift may be fading: the week of 30 Nov is 5/9 so far |

**⚑ Flags (≥ 70 %, n ≥ 8):**
- **Cell 1:** only as "one channel's rate".
- **Cell G:** only as "3 of 5 channels alone". The pool is 64 %.

**Cell 1 (Speed), three AW candidates:**
- All three are **Nexxo's own stories**, so AW's version would be a retelling.
- None is in AW's 301 uploads (searched by story words: Ashton, Orton, Sha'Carri, Serena, Jamal, Slipz: 0 matches).
- **Sources are located, not pulled. HD and the second source are unverified.**

| Candidate | The story | Real people on camera | Second source (from Nexxo's description) | Peer proof | Risk |
|---|---|---|---|---|---|
| C1 "Speed vs Ashton Hall" | Ashton tries to out-lift and out-run Speed, and loses | Speed + Ashton Hall | Ashton admits it on a podcast with Logan Paul (Nexxo's 6 Nov follow-up, `p1u8114L-J0`, 286,803) | `aCt-AwZi380` 61,968,106 (1 Nov) | The audience may have seen a 62M Short 5 weeks ago. Nexxo's own reposts fell 15-150× |
| C2 "Sha'Carri offered to train him" | Sha'Carri Richardson said she'd teach Speed to run; later he beat her time | Speed + Sha'Carri Richardson | her interview + Speed's race | `8PPltNuAP94` 3,479,465 (29 Nov) | Posted 10 days ago: inside the 14-day collision window. Its payoff is the Usain Bolt race: the same event as our benched S2 (`../hp-speed/SHORTLIST.md`, which failed rule 1 as one event) |
| C3 "Randy Orton taught him to sell" | Speed thinks he hurt Orton; Orton explains "selling" | Speed + Randy Orton | WWE / stream footage. A second source was not found in our files | `OsaJhvAnWkg` 4,159,919 (17 Nov) | May be one source (SOP: no source 80 %+) |

**If the hub wants an HP test in cell 2 instead:** dns' older HP stories that AW never told (AW's uploads have no Dobby, laugh, Fiennes, Voldemort, prank, kiss or wand title) are:
- "Lucius Malfoy Was NOT Supposed to Kick Dobby" `QOxpY3-G-U4`, 14,114,155 (17 Mar);
- "Emma Watson Got FINED for Laughing" `TJNg72UAakg`, 5,042,010 (9 Apr);
- "Ralph Fiennes TERRIFIED Everyone as Voldemort" `ZLTKILb_QQY`, 4,371,256 (15 May).

Each is told by the cast on camera, per dns' descriptions. Two HD sources per story: not located yet. Check Fabian's last 14 days before any pick.

**Cell G (GTA 6), three AW candidates** (peer stories AW never told: no "New Zealand", "VPN", "leaker" or Speed-in-GTA-6 title in AW's 301 uploads). Sources: streamer VODs and clips, **located in peer Shorts, not pulled**. Real people on camera: the streamers.

| Candidate | Peer proof (same story on 2+ channels where noted) | Risk |
|---|---|---|
| G1 "Players used New Zealand to play GTA 6 early" | Ben `RBK7WtQ2jWM` 9,027,152 (26 Nov); JOE `1V2z3-1emS4` 4,057,400 (18 Nov); iboclips `9ROHHZg6R1s` 825,349 (17 Nov): 3 of 3 hit | 3-4 weeks old by any AW post date. Time words must be true on the post date |
| G2 "Speed beat GTA 6 without sleeping" (Speed crossover, AW's Speed lane) | iboclips `TwFzZNzrNfM` 4,274,858 (21 Nov); Skyftbl's Speed-plays-GTA-6 clips 5/14 hit | Skyftbl shows the same footage can miss |
| G3 "The original GTA 6 leaker is free" | Ben `tGr9WdkRfUM` 5,393,892 (24 Nov), one channel | One teller found. The leaker's identity and any legal detail must come from news sources, not the Short |

## 5. Method and what was NOT done
- **Channel list:** ranked from every saved API read (`tools/index.py`: 52,061 videos, 6,363 topic Shorts since 25 Oct), then the full upload list of 26 channels pulled through the free calls (`tools/uploads.py`).
  - The channel list is biased toward channels that earlier view-sorted searches found. The per-channel rates are not, because they use every upload.
- **API:** about 100 free units by this session. The shared day stood at 9,668 of 10,000 units at ~18:20 PKT. No `search` call was used.
- **Stills:** fetched by curl inside pace.sh youtube slots, 1.5 s apart, not yt-dlp. All returned HTTP 200 (`work/fetch.log`).
  - **Two slots, not one:** 38 stills at 18:27-18:29, then 6 more (CoziePie ×3, Skyftbl, SpeedShor7s, Cr1tikally) at 18:41:52-18:42:04 (`work/fetch2.log`). That is 44 in two slots, against the hub's "≤ 40 in one paced slot" ruling. I will fetch no third batch.
- **Chrome:** 2 YouTube search pages (HP behind-the-scenes, MJ "real story", both "this month + Shorts"). They loaded normally, with no bot page, in one tab, and the tab was closed. The ≥ 30 s gap between the two loads was kept by hand and not logged.
  - The results were dominated by HBO-series news.
  - One new lead: Bolt Motivation's "Nobody Believed Michael Jackson…" (3,003,118 in the 5 Dec table).
  - Shorts shelves show no channel names, so the pass found no new channel in dns' or Nexxo's format.
- **Blind tagging:** older Shorts were tagged from title + description with views hidden. The tags were saved first (`work/tags_dns_oos_blind.tsv`, `work/tags_nexxo_oos_blind.json`), then joined. Window tags were made with views visible (`work/tags_dns.tsv`, `work/tags_nexxo.tsv`).
- **Not done:**
  - No video was pulled, watched or heard. "Who speaks" comes from stills and descriptions.
  - First telling vs retold is only measured on Nexxo's own 3 reposts.
  - No Instagram.
  - The sources for C1-C3 and the HP stories are not pulled, so HD is unverified.

## Files
- `work/api/up_*.json`: every channel's window uploads.
- `work/api/vd_*.json`: descriptions.
- `work/api/oos/`: the older Shorts, plus the blind copies.
- `work/tags_*`: the tags.
- `thumbs/`, `sheet_1-5.jpg`: the stills.
- `tools/`: index.py, uploads.py, rates.py, grep_index.py, fetch_frames.sh, sheet.py.

## Appendix A. Every dns Short of the window (tags made with views visible)
| Posted | Id | Length | Views 9 Dec | Hit | Franchise | Kind | Title |
|---|---|---|---|---|---|---|---|
| 2026-10-26 | `Uy7AV7Mf-nM` | 54 s | 18,503 | miss | Marvel | craft/how they made it | How They Made Thor FAT in Avengers: Endgame?! |
| 2026-10-27 | `nShBXKWXc6g` | 55 s | 918,147 | **hit** | HP | on-set incident between people | The Weasley Twins BROKE Their Harry Potter Director's Ribs?! |
| 2026-10-28 | `3vLuEkXiDnE` | 56 s | 666,282 | **hit** | Hunger Games | casting | Josh Hutcherson Was the PERFECT Choice for Peeta in The Hunger Games?! |
| 2026-10-30 | `KB6DEd9dY4g` | 67 s | 44,698 | miss | Pirates | craft/stunt | Keira Knightley DEMANDED Sword Fights in Pirates of the Caribbean?! |
| 2026-10-31 | `_OHIEvb184Y` | 45 s | 81,741 | miss | HP | casting/look | Harry and Hermione Were Supposed to Look DIFFERENT in the Movies?! |
| 2026-11-02 | `SBI1k3cbr64` | 43 s | 2,202,853 | **hit** | HP | on-set incident between people | Lucius Malfoy Actually HIT Draco in Harry Potter?! |
| 2026-11-04 | `8pLcRc3DX5c` | 38 s | 1,007,780 | **hit** | Hunger Games | on-set incident between people | Jennifer Lawrence PEED Her Pants on The Hunger Games Set?! |
| 2026-11-05 | `hjduQ7jJbv8` | 56 s | 167,040 | miss | HP | casting | Luna Lovegood's Harry Potter Audition Was PERFECT?! |
| 2026-11-06 | `jUFMQQJwNRw` | 39 s | 42,049 | miss | Blade Runner | on-set incident between people | Harrison Ford Actually PUNCHED Ryan Gosling on Set?! |
| 2026-11-09 | `Cd8-RfikO9o` | 65 s | 788,742 | **hit** | HP | props, several cast voices | Harry Potter Cast Reveals Their FAVORITE Props?! |
| 2026-11-10 | `u6YI0IrbJGA` | 73 s | 1,299,283 | **hit** | HP | props, several cast voices | Harry Potter Cast's Favorite Props From the Movies?! |
| 2026-11-14 | `5io1Q9nmaZo` | 62 s | 4,072,954 | **hit** | Aladdin | craft/how they made it | Robin Williams IMPROVISED Genie's Lines in Aladdin?! |
| 2026-11-15 | `5yW9G5QqDxQ` | 63 s | 877,004 | **hit** | HP | casting | Harry Potter Villains Almost TURNED DOWN Their Roles?! |
| 2026-11-17 | `XkMjVzuOggc` | 60 s | 1,284,827 | **hit** | Hunger Games | on-set incident (danger) | Jennifer Lawrence Ran Through REAL FIRE in The Hunger Games?! |
| 2026-11-18 | `upIfZtd6OCQ` | 39 s | 2,019,940 | **hit** | Tangled | craft/how they made it | Disney Had a HOT MAN Meeting for Flynn Rider in Tangled?! |
| 2026-11-20 | `Ddv2iRSX2qE` | 60 s | 2,805,342 | **hit** | Hunger Games | on-set incident between people | Jennifer Lawrence & Josh Hutcherson Couldn't Stop LAUGHING in The Hunger Games?! |
| 2026-11-21 | `bvzeUGr97LY` | 75 s | 27,997 | miss | Toy Story | craft/how they made it | Tom Hanks Was EXHAUSTED Voicing Woody in Toy Story?! |
| 2026-11-21 | `6G8A0fp5IDs` | 50 s | 5,305,943 | **hit** | Hunger Games | on-set incident between people | The Hunger Games Elevator Scene Was Filmed in a REAL HOTEL?! |
| 2026-11-24 | `RWbNquL98es` | 55 s | 1,598,624 | **hit** | Hunger Games | on-set incident between people | Jennifer Lawrence Got PRANKED With 200 Crickets in The Hunger Games?! |
| 2026-12-03 | `KVqLtG2FRJU` | 52 s | 1,390,486 | young | HP | on-set incident between people | Tom Felton Kept MESSING UP His Lines in Harry Potter?! |
| 2026-12-08 | `gcExv-I8QRQ` | 49 s | 54,084 | young | Marvel | casting | Robert Downey Jr.'s Iron Man Audition Was a HUGE GAMBLE?! |

## Appendix B. Every Nexxo Recaps Short of the window (tags made with views visible)
| Posted | Id | Length | Views 9 Dec | Hit | Kind | Arc | Second person | Title |
|---|---|---|---|---|---|---|---|---|
| 2026-10-25 | `yZtkH0ePVCs` | 46 s | 3,664,143 | **hit** | danger/animal | two-part | none | Speed was about to learn the real lesson 😳 #ishowspeed |
| 2026-10-26 | `h602c51kG0s` | 39 s | 3,525,816 | **hit** | recurring character | two-part | fan (White Speed) | No way White Speed found him everywhere 😳 #ishowspeed |
| 2026-10-27 | `UZ4qvMyZ3gk` | 38 s | 1,371,029 | **hit** | friendship/heart | two-part (flashback) | KSI + Amy | Amy was the real one for speed ❤️‍🩹 #ishowspeed |
| 2026-10-29 | `vRL1OYNdgBU` | 60 s | 893,611 | **hit** | challenge/funny | one event, reversal | Jamal (brother) | Bro sent him to Dagestan 😭 #ishowspeed |
| 2026-10-31 | `Woh3OFM2OUw` | 59 s | 5,019,460 | **hit** | family/heart | two-part | Jamal (brother) | Jamal got the best brother! ❤️‍🩹 #ishowspeed |
| 2026-11-01 | `aCt-AwZi380` | 56 s | 61,967,627 | **hit** | rivalry/humbled | two-part | Ashton Hall (famous) | Speed humbled Ashton Hall fr 🥶 #ishowspeed |
| 2026-11-03 | `zZmujhU0c6g` | 57 s | 4,980,389 | **hit** | challenge/reality hits | one event, reversal | stranger | The move at the end is crazy 🤯 #ishowspeed |
| 2026-11-04 | `ZHCYxdgGwt0` | 54 s | 2,420,564 | **hit** | challenge/funny | two-part | stranger + kids | Speed got mogged at the end 😭 #ishowspeed |
| 2026-11-06 | `p1u8114L-J0` | 42 s | 286,803 | miss | praise (no event) | one source | Ashton Hall (famous) | Massive respect from Ashton Hall 🥶 #ishowspeed |
| 2026-11-08 | `h0oMo3kOMZo` | 43 s | 86,438 | miss | kind act by Speed | one event | stranger | They thought speed was not paying for it ❤️‍🩹 #ishowspeed |
| 2026-11-11 | `2mzbPltxS_Q` | 56 s | 202,015 | miss | praise (no event) | commentary | none | Speed is in his own league 🥶 #ishowspeed |
| 2026-11-13 | `Xp94jJx5yxE` | 59 s | 4,448,965 | **hit** | skit/funny | one event, reversal | Jamal in disguise | Bro is saiving the city of New York 🥶 #ishowspeed |
| 2026-11-15 | `W_PwriCBoCU` | 49 s | 364,934 | miss | praise (no event) | commentary | none | Speed is the best streamer ever! 🥶 #ishowspeed |
| 2026-11-17 | `OsaJhvAnWkg` | 54 s | 4,159,911 | **hit** | famous lesson | one event, reversal | Randy Orton (famous) | Speed is becoming a WWE superstar after this 😳 #ishowspeed |
| 2026-11-19 | `fvqacXZMdcI` | 58 s | 6,651,463 | **hit** | crew/backfire | one event, reversal | Slipz (cameraman) | Slipz is too good man 🥶 #ishowspeed |
| 2026-11-20 | `J08vhgd5kZ8` | 59 s | 2,623,965 | **hit** | funny/verify | two-part | caller, then locals | Nah I'm sure bro mean it at the end 😭 #ishowspeed |
| 2026-11-21 | `Y_FybNEWzsg` | 46 s | 483,512 | miss | rivalry/race | one event, reversal | stranger | Never try to compete with speed 🥶 #ishowspeed |
| 2026-11-23 | `wD5aE52umhw` | 56 s | 657,989 | **hit** | prank/caught | one event, reversal | Jamal + Kai Cenat | Bro got caught at the end nahh 😭 #ishowspeed |
| 2026-11-25 | `PhVhgVE5aJ4` | 48 s | 1,316,010 | **hit** | famous/reversal | one event, reversal | Kai + Adin + Messi on the cover | Messi's Aura changed speed's mind 🥶 #ishowspeed |
| 2026-11-28 | `wB3JhABxr5k` | 58 s | 1,596,388 | **hit** | famous meet | two-part | Franklin's actor + Kai | Franklin was ready for speed 😳 #ishowspeed |
| 2026-11-29 | `8PPltNuAP94` | 43 s | 3,479,253 | **hit** | callback/proof | two-part (years apart) | Sha'Carri Richardson (famous) | Bro is faster than Sha’Carri Richardson now 🥶 #ishowspeed |
| 2026-11-30 | `zoFF3fnk-DQ` | 58 s | 1,325,399 | **hit** | lesson then test | two-part | coach, then Serena Williams | Speed can play Tennis nahh 😳 #ishowspeed |
| 2026-12-01 | `7D840AM8ojs` | 58 s | 1,379,302 | **hit** | fan honesty/heart | two-part | fans | Speed found a true fan ❤️‍🩹 #ishowspeed |
| 2026-12-04 | `osf5cpiJOqs` | 49 s | 60,953 | young |  |  |  | Speed admits Kai as his best friend at the end ❤️‍🩹 #ishowspeed |
| 2026-12-07 | `42OaM4SVItw` | 51 s | 33,795 | young |  |  |  | Speed save him for nothing 😭 #ishowspeed |
| 2026-12-09 | `7BrajgiLss0` | 55 s | 174 | young |  |  |  | Speed meets his favourite UNC again! ❤️‍🩹 #ishowspeed |

## Appendix C. The GTA 6 pool (Ben Esherick, iboclips, JOE CLIPPER, Cr1tikally; Skyftbl's 14 are in `work/api/up_UCa6vIuw2jqv-5ar6YebPiBw.json`)
| Channel | Posted | Id | Length | Views 9 Dec | Hit | Title |
|---|---|---|---|---|---|---|
| Ben Esherick | 2026-11-07 | `wgxbbLVOeaY` | 32 s | 689,242 | **hit** | Wendy’s Video Game Before GTA 6😭 |
| Ben Esherick | 2026-11-16 | `WstrRUiVaAE` | 29 s | 768,994 | **hit** | CALLING OUT SICK FOR GTA 6 (Dr. Xbox) |
| Ben Esherick | 2026-11-19 | `F-wN8PqKuOo` | 58 s | 1,570,196 | **hit** | THIS IS WHY GTA 6 IS GAME OF THE YEAR |
| Ben Esherick | 2026-11-19 | `bi7v1AAQHQ0` | 23 s | 425,427 | miss | FURRY CHAOS IN GTA 6😭 |
| Ben Esherick | 2026-11-19 | `Uce5ZSy12ww` | 45 s | 95,136 | miss | FINAL SHOWER BEFORE GTA 6 |
| Ben Esherick | 2026-11-21 | `y0EqgT-wWo4` | 32 s | 1,272,549 | **hit** | Best GTA 6 Clips (So Far) |
| Ben Esherick | 2026-11-21 | `-NEKK5zwz5c` | 58 s | 3,854,984 | **hit** | NPC STEALS MY CAR IN GTA 6 |
| Ben Esherick | 2026-11-23 | `QUtgiwHjAxs` | 25 s | 574,753 | **hit** | GTA 6 Haters are CRINGE |
| Ben Esherick | 2026-11-23 | `0FDJbOsXNzg` | 32 s | 698,112 | **hit** | Do NOT drive a Tesla in GTA 6… |
| Ben Esherick | 2026-11-23 | `6i-gNUjihCA` | 28 s | 379,250 | miss | GTA 6’s Realism is NEXT LEVEL |
| Ben Esherick | 2026-11-23 | `9eQO0iL83tA` | 28 s | 950,964 | **hit** | Nick Eh 30 is Going Insane in GTA 6 |
| Ben Esherick | 2026-11-24 | `tGr9WdkRfUM` | 25 s | 5,393,892 | **hit** | Original GTA 6 Leaker IS FREE |
| Ben Esherick | 2026-11-25 | `C7x2GlFBoqY` | 47 s | 1,108,879 | **hit** | GTA 6 INFINITE MONEY GLITCH😭 |
| Ben Esherick | 2026-11-26 | `RBK7WtQ2jWM` | 32 s | 9,027,152 | **hit** | New Zealand GTA 6 Glitch BACKFIRES… |
| Ben Esherick | 2026-11-27 | `b0w68jY3pEA` | 25 s | 4,783,437 | **hit** | Nick Eh 30’s WILD GTA 6￼ DISCOVERY |
| Ben Esherick | 2026-11-28 | `M3qZB-bz7uE` | 26 s | 1,960,703 | **hit** | GTA 6 players are INSANE😭 |
| Ben Esherick | 2026-11-28 | `gORC5EL-6q4` | 26 s | 902,105 | **hit** | GTA 6 MULTIPLAYER 60FPS ON PC 😭 |
| Ben Esherick | 2026-11-29 | `OPXfiPGQh8k` | 31 s | 608,577 | **hit** | Nick Eh 30 Breaks GTA 6😭 |
| Ben Esherick | 2026-11-30 | `urmTALqBNko` | 23 s | 90,549 | miss | STOP TRYING GTA 6 IRL |
| Ben Esherick | 2026-11-30 | `iaBLIg-VJ3A` | 24 s | 3,010,274 | **hit** | GTA 6 Graphics CONTROVERSY |
| Ben Esherick | 2026-12-01 | `aUUtC3F0Ja4` | 28 s | 295,383 | miss | GTA 6 uses ZERO AI |
| Ben Esherick | 2026-12-02 | `uslwUkEiJdk` | 29 s | 1,875,752 | **hit** | Nick Eh 30’s LEGENDARY GTA 6 Run Ends💔 |
| Cr1tikally Online | 2026-11-17 | `ZsLzM-p_LTg` | 29 s | 2,196,927 | **hit** | IS 30 FPS ACCEPTABLE FOR GTA 6?  #moistcritikal #penguinz0 #gta6 |
| Cr1tikally Online | 2026-11-18 | `iFuXApfxdK8` | 42 s | 60,893 | miss | GAME AWARDS NOMINATIONS ARE DISAPPOINTING  #moistcritikal #penguinz0 #thegameawards #gta6 |
| Cr1tikally Online | 2026-11-19 | `jNPqg8Gmnwo` | 28 s | 1,048,635 | **hit** | HOW CLOSE TO FLORIDA IS IT? 🤔 #moistcritikal #penguinz0 #gta6 |
| Cr1tikally Online | 2026-11-20 | `0CY1eaOki7U` | 33 s | 634,070 | **hit** | GTA 6 HAS A CRAZY AMOUNT OF CONTENT   #moistcritikal #penguinz0 #gta6 |
| Cr1tikally Online | 2026-11-21 | `KNQ-bdmMpHk` | 30 s | 700,358 | **hit** | CHARLIE ONLY COMPLAINT WITH GTA 6 #moistcritikal #penguinz0 #gta6 |
| Cr1tikally Online | 2026-11-23 | `KJ5QGenpuSE` | 22 s | 790,141 | **hit** | IS JASON TOO BORING?  #moistcritikal #penguinz0 #gta6 |
| Cr1tikally Online | 2026-11-24 | `UJl9JpjGHwA` | 16 s | 1,524,003 | **hit** | IS GTA 6 A 10/10?  #moistcritikal #penguinz0 #gta6 |
| Cr1tikally Online | 2026-11-29 | `c8L78Jh6WyU` | 26 s | 311,746 | miss | MAIN STORY VS SIDE CONTENT IN GTA 6  #moistcritikal #penguinz0 #gta6 |
| Cr1tikally Online | 2026-12-01 | `VYwLRU1W4hU` | 37 s | 1,463,932 | **hit** | CHARLIE MEETS NIKO BELLIC IN GTA 6  #moistcritikal #penguinz0 #gta6 |
| JOE CLIPPER | 2026-11-04 | `tOH_eVD2IvI` | 37 s | 1,089,401 | **hit** | JOE BART FINDS OUT GTA 6 WILL BE 30 FPS! 😱 |
| JOE CLIPPER | 2026-11-18 | `1V2z3-1emS4` | 42 s | 4,057,400 | **hit** | Joe Bart On Streamers Using New Zealand VPNs to play GTA 6 early 💀 |
| JOE CLIPPER | 2026-11-18 | `HNbYESS6_Ds` | 37 s | 28,827 | miss | Joe Bart Shows His GTA 6 Stream Schedule 📅 😂 |
| JOE CLIPPER | 2026-11-20 | `D3mmDqBr_U8` | 48 s | 1,290,069 | **hit** | Joe Bart Rants on GTA 6 StoryMode hate! 😒 |
| JOE CLIPPER | 2026-11-21 | `neDxUIgEPg0` | 39 s | 309,915 | miss | Joe Bart Reacts to NickEh30 Getting Out of Character in GTA 6! 😭💀😂 |
| JOE CLIPPER | 2026-11-21 | `dCoWSFYvPbM` | 22 s | 1,026,333 | **hit** | Joe Bart Explains Why Rockstar Didn't Release GTA 6 On Pc 🤔 |
| JOE CLIPPER | 2026-11-21 | `0F1KIj1XLnE` | 40 s | 218,223 | miss | Joe Bart Rants On  GTA 6 Being 30 FPS 💀 |
| JOE CLIPPER | 2026-11-21 | `5wNsVHailOI` | 45 s | 1,750,752 | **hit** | Joe Bart's Take On GTA 6 Being A "boyfriend simulator" 💀 🤔 |
| JOE CLIPPER | 2026-11-22 | `1facUieu6jk` | 67 s | 2,065,021 | **hit** | Joe Bartolozzi's honest GTA 6 vs GTA 5 comparison 🤔 |
| JOE CLIPPER | 2026-11-22 | `uaQYxmtJWFg` | 35 s | 786,834 | **hit** | Joe Bart Finds GTA 6 HULK!  ✋😮🤚 |
| JOE CLIPPER | 2026-11-26 | `CJb14cVHI7I` | 54 s | 428,449 | miss | This was Joe Bartolozzi's Worst Day in GTA 6 😂 |
| JOE CLIPPER | 2026-11-28 | `X3ACLiVqq_g` | 45 s | 219,504 | miss | Joe Bart Snaps On Chat For Hating His GTA 6 Gameplay 💀 |
| JOE CLIPPER | 2026-11-29 | `8e6FUmpO71M` | 44 s | 17,174 | miss | Joe Bart Freaks Out Over GTA 6 Bank Heist 😂😭 |
| JOE CLIPPER | 2026-12-01 | `dGlkFgwdCCk` | 35 s | 954,787 | **hit** | Joe Bart Reacts To NickEh30's GTA 6 breakup ending 💀 |
| JOE CLIPPER | 2026-12-02 | `qVVmkifnD6s` | 35 s | 244,435 | miss | Joe Bart Spots Jimmy De Santa in GTA 6 😂 |
| iboclips | 2026-11-10 | `3o2P2bvdRLY` | 18 s | 1,447,162 | **hit** | Jynxzi Finds Out GTA VI is 200GB! 💀😭 |
| iboclips | 2026-11-16 | `1i5XLsSZwi4` | 15 s | 1,183,133 | **hit** | Jynxzi Reveals He Won't Be Marathoning GTA 6! 👀🎮 |
| iboclips | 2026-11-17 | `9ROHHZg6R1s` | 19 s | 825,349 | **hit** | Jynxzi Reacts to People Getting Banned for Making New Zealand Accounts to Play GTA 6! 😱💀 |
| iboclips | 2026-11-18 | `SevrSdBqOno` | 15 s | 223,539 | miss | Jynxzi Encounters His First Bug in GTA 6! 💀😭 |
| iboclips | 2026-11-19 | `az4bMENIh1s` | 19 s | 361,107 | miss | Jynxzi Reaches the Highest Point in GTA 6 and Discovers a Hidden Easter Egg! 😭🥚 |
| iboclips | 2026-11-19 | `aCAU0A-UXiA` | 26 s | 681,136 | **hit** | Jynxzi's Mod Hivise Warns Him About GTA 6 Having No Autosave After the Jasontheween Incident! 😭💀 |
| iboclips | 2026-11-20 | `YI8jaxbWItw` | 26 s | 2,868,026 | **hit** | Jynxzi Thinks GTA 5's Story Is Much Better Than GTA 6's! 👀 |
| iboclips | 2026-11-20 | `nxj0qaQMP24` | 16 s | 631,859 | **hit** | Jynxzi Is Disappointed by GTA 6's Plane Crash Physics! 💀😭 |
| iboclips | 2026-11-21 | `TwFzZNzrNfM` | 13 s | 4,274,858 | **hit** | Jynxzi Finds Out IShowSpeed Already Beat GTA 6 Without Sleeping! 💀😭 |
| iboclips | 2026-11-23 | `E5oCohy69RE` | 25 s | 2,929,933 | **hit** | Jynxzi Reacts to NickEh30 Getting Out of Character in GTA 6! 😭💀 |
| iboclips | 2026-11-25 | `0pPMT_Hu-X8` | 12 s | 46,089 | miss | Jynxzi Finds Red Hulk In GTA 6! 😱💀 |
| iboclips | 2026-11-28 | `2T2wlG98_Ps` | 25 s | 2,723,959 | **hit** | Jynxzi Reacts to NickEh30 Breaking GTA 6 by Eliminating Too Many People! 💀😭 |
| iboclips | 2026-11-28 | `St9w5HDhXWw` | 26 s | 1,138,378 | **hit** | Jynxzi Reacts to NickEh30 Visiting the Zoo in GTA 6! 😭💀 |
| iboclips | 2026-11-28 | `xXDeWa4VCfE` | 16 s | 72,406 | miss | Jynxzi Reacts to an Insane Bug in GTA 6! 😳💀 |
| iboclips | 2026-11-29 | `gKMAFcPLpaw` | 25 s | 627,396 | **hit** | Jynxzi Catches NickEh30 Trapping People in a Circle of Fire in GTA 6! 😭💀 |
| iboclips | 2026-11-29 | `KyrsKQAh2dE` | 27 s | 7,591,788 | **hit** | Jynxzi Breaks Down NickEh30's GTA 6 Playthrough! 💀😭 |
| iboclips | 2026-11-30 | `_ehhhr6alEM` | 39 s | 1,949,249 | **hit** | Jynxzi Reacts to NickEh30 Breaking GTA 6 With a Bridge Glitch! 💀😭 |
| iboclips | 2026-12-01 | `VseczHVtJE4` | 41 s | 393,312 | miss | Jynxzi Reacts to NickEh30's Most Evil Moments in GTA 6! 💀😭 |
