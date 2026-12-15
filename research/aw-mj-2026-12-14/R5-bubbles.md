# R5: one more bit for "Michael STILL Feeds His Chimp" (15 Dec 2026)

**The job:** find one extra 6-15 s bit, ideally a relative telling a first-hand Bubbles story, on clear HD video. The current Short runs ~22 s: KIIS (Prince) rows 1, 2 and 4 + the Hotboxin row 3.

**Method:** read-only. Chrome in my own tab, muted on every load and seek (`pause()` + `muted=true` + `player.mute()` + volume 0). Words come from the YouTube transcript panel. Frames come from paused seeks plus zoom screenshots. Views come from one `yt_api.py aw-mj14 videos` call (1 unit, 15 Dec), saved to `api/r5_bubbles_videos.json` (11 ids). Nothing was downloaded and nothing was played out loud.

**Timing precision:** every panel time is **±2 s (captions)**. On-disk ASR times are chunk-level.

---

## Candidates

### C1. Jaafar Jackson (nephew), Jimmy Kimmel Live: "The chimps" (**PICK**)
- **Show and date:** Jimmy Kimmel Live, guest host Colman Domingo, posted 21 Jul 2026.
- **Video:** `vYPDIJUF42M`, https://www.youtube.com/watch?v=vYPDIJUF42M. Official channel (Jimmy Kimmel Live). **701,568 views** (API, 15 Dec, `api/r5_bubbles_videos.json`). 11:17.
- **Not on disk.** BRIEF.md line 4 already notes the Kimmel sitting is not on disk.
- **Words** (transcript panel, ±2 s; the panel has no speaker labels, so the labels below come from the frames and the context):
  - 10:12 HOST: "You went to the ranch. I haven't been able to go to the ranch, but you went to the ranch and you've met the pets." JAAFAR: "Yes."
  - 10:19 HOST: "Who was the friendliest and who was the meanest?"
  - 10:22 [laughter]
  - 10:24 JAAFAR (speaker **unverified**: the wide frame at 624.6 doesn't settle whether he or the host repeats the question): "The friendliest?"
  - 10:26 JAAFAR: "The chimps. I would throw Starburst and they'd catch it and open it just like a human." HOST: "Okay."
  - 10:31 (the tiger answer follows: "the meanest? The tiger for sure ... I ran away and I was hiding behind a tree", to 10:49)
- **Lengths:**
  - Host question plus answer, 10:19 to ~10:31: **~12 s**.
  - Answer only, 10:24 to ~10:31: **~7 s**.
- **Picture:**
  - The player serves **720p** (`videoHeight` 720, read with no ad showing). The formats top out at 720p/720p60.
  - Paused, muted seek frames:
    - 620.5, 624.6, 626.0, 627.3 and 627.8 s: a **wide two-shot**. Jaafar is on the left in the chair, and Colman Domingo is at the desk with his name plate. Jaafar's face is small in this shot (an estimate from the zoom, not measured).
    - From **~628.0-628.3 s**: a **single on Jaafar**. It holds at 628.3, 629.1, 630.0 (a tighter angle) and 632.5. His face is clean.
  - So **"The friendliest? The chimps. I would throw Starburst" is in the wide**, and about **"...and open it just like a human" is in his single**. The word-to-cut alignment is from caption times and is not word-exact.
- **Text on screen:** none of my span frames (620.5-632.5) shows burned-in captions, banners or a lower third. The only JAAFAR JACKSON card I saw was on the cued poster, not on a video frame. Round 2 noted a small Kimmel bug at the bottom right on the singles. No minor on screen.
- **Fit:** between rows 3 and 4.
  - Row 3 ends on Prince's "He loved animals as a kid." The obvious next beat is an animal at the table.
  - Jaafar gives a first-hand, family picture of Michael's chimps eating like people.
  - Prince's row 4 backpack line then lands as the payoff on the same thread: his food.
  - It also breaks the "Michael" ambiguity the brief flagged, because it says "the chimps" outright.
- **Caveats:**
  1. He says "**the chimps**", plural, and never says Bubbles. Nothing I read establishes that Bubbles was among the chimps Jaafar fed, so don't caption or label it as Bubbles.
  2. The first half of the answer is in the wide.
  3. **Pronoun clash, flagged for the main session and not resolved here.** Right after "...they'd catch it and open it just like a human", row 4's "I am told he likes **it** in a backpack" first reads as if "it" were the Starburst. Prince's second sentence ("...likes to have his food given to him in a backpack") repairs it.
  4. **Overlap:** this spends the Starburst line that STORIES-FINAL.md line 93 earmarks as the second half of the Candy story (and STORIES-kids.md #9). It is the same Kimmel sitting as the candy-machine bit.
  5. "Starburst" is a brand name.

### C2. Rashida Jones (friend, Quincy Jones's daughter), TODAY with Hoda & Jenna: "bit by Bubbles", plus "still alive in Florida"
- **Video:** `b0TIL7vcmTI`, https://www.youtube.com/watch?v=b0TIL7vcmTI. Official (TODAY with Jenna & Sheinelle). Posted 10 Jul 2024. **10,927 views**. 6:30. Formats to **1080p**.
- **Words** (manual broadcast captions as the panel shows them, all caps and garbled; who says which line is unclear):
  - 4:28 ">> DID YOU REALLY GET BIT BY BUBLES?"
  - 4:32 ">> I DID. >> DO YOU HAVE A SCAR? >> YEAH. >> WAIT, WHAT?"
  - 4:38 ">> YEAH. >> WE GOOGLED THAT BUBLES IS STILL ALIVE, RETIRED IN FLORIDA. >> THEY SAID HE WAS ON THE FARM."
  - 4:45 ">> I IS IN FLORIDA. >> I THINK WE ARE GOOD."
  - About 4:28-4:50, ~20 s, which is over the 6-15 s limit. Mostly the hosts talking; Rashida's own words are short.
- **Picture:** the player serves **1080p** (`videoHeight` 1080, no ad showing on the second load). Paused, muted seek frames:
  - 269.5 and 273.5 s: a **wide three-shot**. Hoda and Jenna are on the left, and Rashida is on the right; at 269.5 she gestures at her hand, which fits her "I did" answer. The wides carry RASHIDA JONES on the set screen behind them and an NBC peacock/Olympic-rings bug at the bottom right.
  - 279.5, 285.5 and 288.5 s: a **clean single on Rashida**, crisp at 1080p, with a small HODA&JENNA bug at the bottom right.
    - At 279.5 her lips are pressed shut: she is listening while a host speaks off camera.
    - At 285.5 she is laughing.
    - At 288.5 she is talking, most likely "I think we're good".
- **Speakers** (inferred from frames plus context, **unverified** per line): a host asks "Did you really get bit by Bubbles?", and Rashida answers "I did", on the wide. "We Googled that Bubbles is still alive, retired in Florida" is a host off camera over Rashida's single. "They said he was on the farm" is unclear. "I think we are good" is most likely Rashida (288.5).
- **Proposed sub-span:** about **4:38-4:50 (~12 s)**, "We Googled that Bubbles is still alive, retired in Florida ... I think we are good". It is mostly on Rashida's single, with the hosts' voices off camera.
- **Fit:** after row 1 or row 2. It is a light, funny "he's alive in Florida, and I'm not visiting" beat. But it is a friend, it is mostly the hosts' words, and it pulls the tone toward "Bubbles bites".

### C3. Rashida Jones, The Late Late Show with James Corden: "Bubbles and I were not friends"
- **Video:** `ZJEuRRX_lEI`, https://www.youtube.com/watch?v=ZJEuRRX_lEI. Official. Posted 22 Jan 2016. **207,774 views**. 2:05. **720p**.
- **Words** (manual broadcast CC exactly as the panel shows them, garbled):
  - 0:23 ">> I WANT TO FOA ABOUT BUBBLES, WAS IT BUBBLES THE CHUMP. >> BUB EMS AND I WERE NOT FRIENDS."
  - 0:30 "HE-- THIS IS A TRUE STORY. HE BIT ME. >> James: NO. >> HE BIT ME ON MY THUMB. YEAH, I HAVE A SCAR."
  - 0:53 James: "WHAT DOES MICHAEL JACKSON DO WHEN THAT IS HAPPENING." ">> HE WAS NOT PRESENT. WHEN HE CAME IN THE ROOM, HE WAS BESIDE HIMSELF, HE WAS SO UPSET."
  - 1:02 "HE FELT TERRIBLE, TERRIBLE."
- **Picture:** frames at 27.5, 31.5 and 35.0 s are all a **wide four-shot** (Corden, Lily James, Rashida, Sean Hayes) with the CBS eye bug at the bottom right. Rashida's face is small. **Weak picture.**

### C4. Prince, same KIIS sitting: the fake Jaafar photo (on disk, 1080p)
- **Video:** `6mbkmGadUsk`, https://www.youtube.com/watch?v=6mbkmGadUsk. Official 102.7 KIIS FM. Posted 2 May 2026. **733,596 views**.
- **File:** `E:\Bullshit Folder\Henry\Prince Jackson Opens Up_ Michael Jackson's Legacy, the Michael Movie _ Moments Fans Never Knew.mp4`, 1920x1080.
- **Words** (on-disk ASR, chunk-level, no speaker labels; `projects/mj-showed-his-mother/guide/scan/Prince_Jackson_Opens_Up_Michael_Jackson_s_Legacy_the_Michael.json` 630.4-653.2): HOST: "Did you see Jafar went to visit Bubbles, but it was an AI photo?" ... PRINCE: "I did see that. I wasn't even going to bring that up, but that is not true. That is not true. ... Jafar went to go see bubbles. He would have told me that if he did. But then you zoom in and it's it. His face looks a little off. It's not my cousin."
  - About 678-687: "because I saw Jafar maybe like two days before that photo I feel like he would have told me if he went to go see bubbles and that never came up".
- **Picture:** **NOT FRAMED.** SEQUENCES.md S2 row 3 already lists this as an OPTIONAL row (host cutaway at ~640).
- It is the same sitting as rows 1, 2 and 4, so it is a fallback, not the "one more voice" Affan asked for.

### C5. La Toya Jackson (sister), Animal Planet "Michael Jackson and Bubbles: The Untold Story" (2010). **Fails HD; don't pick.**
Content-wise this is the best family Bubbles material that exists. On every copy I found, the picture is SD.

- **Copies:**
  - `gNKDckrMS-I`, https://www.youtube.com/watch?v=gNKDckrMS-I. Fan channel "CJ's La Toya Archive", 2022, **1,874 views**, 16:41.
    - The container is 1080p, but the frames are an **upscaled SD UK broadcast recording**. There is a **"+1" channel bug** at the top right, and the archive footage is pillarboxed.
  - Animal Planet's official clip `e4ZRkS5GWj8` ("La Toya & Bubbles Meet Again", **107,634 views**) is **240p max**.
  - PureToy `q3bf7Yz9dFY` (**1,194,334 views**) is **240p**.
  - The full documentary `G2kaQxYDchs` (mj2000wattsable, **145,983 views**) is **360p**.
- **Words** (`gNKDckrMS-I` panel, auto-captions, ±2 s): 4:15-4:48 "...all the cooks in the house love bubbles bubbles you can stir the food mother goes don't you dare let him do this i don't want him preparing food for me bubbles ate at the family table and he ate just like we did with the knife and fork he has to have tabasco on his food and then he starts to eat it and it was the cutest thing he knew what he wanted he would open up the refrigerator in the freezer go and get the hawking dash [Häagen-Dazs, ASR] get a spoon sit down and start eating it was always the cutest thing and when he's done he just gets up and walks away".
  - Speaker presumed La Toya, **unverified**. The frames at 4:27 and 4:40 are archive footage of Bubbles in overalls, so **she is off camera** for at least part of the span.
- **Other La Toya spans in the same file:**
  - The sanctuary visit, 15:00-15:17: "hi bubbles ... you know i miss you i haven't seen you in ages bubbles do you remember me bubbles".
  - The mimic story, 6:27-6:52 (Bubbles brushing his teeth and combing his arm).
  - "Bubbles grows up", 9:15-9:40.
- If an HD master of this documentary ever turns up (it is listed on Prime Video DE), the table/food span is the strongest bit in this whole search.

### C6. Katherine Jackson (mother), 2010 book interview. SD, on disk. **Don't pick.**
- **File:** `E:\Bullshit Folder\Henry\Katherine Jackson Interview 2010 Part 1.mp4`, **636x360** (ffprobe today).
- **Words:** on-disk ASR (`projects/mj-showed-his-mother/guide/scan/Katherine_Jackson_Interview_2010_Part_1_mp4.json`), 871.1-934.5: "Well, the first time he brought Bubbles home ... I don't want a monkey here ... and so about a week or two later, Michael brought him home ... He was a baby, but he would go and stand in front of you and hold his little hands up for you to pick him up."
- The interviewer's name ("Sonia Lowe") is from the ASR and is **unverified**. Two targeted YouTube searches surfaced no upload of this interview at all. I read no player resolution for any Katherine upload, so an HD copy is not ruled out, just not found.
- It is already logged as SD in STORIES-siblings.md #7.

### C7. Michael himself, "Take Two" (2003). SD, on disk. **Don't pick.**
- **File:** `projects/mj-daughter-said-this/sources/birth_take2/take2.small.en.txt` 2409.9-2423.4: "You let the chimps use your own bathroom?" "Sure, yeah, of course. Bubbles would go himself. And he'd sit at the table and he picks up his spoon and his fork and he eats and he's very polite."
- He is not a relative, and it is 2003 TV.

### Low-priority notes
- **Graham King, MovieWeb** (`LXQuEZBS_2w`, 14,038 views; `projects/aw-mj-scan-2026-11-13/max/scan/LXQuEZBS_2w.txt` 2:57-3:14): he describes the film's Bubbles scene ("meet my new friend, Bubbles ... Joe just sitting there, like shaking his head"). It is a producer on a film scene, not first-hand. The speaker on screen was not checked.
- **MJ's bodyguard, E152** (on disk, `projects/aw-mj-scan-2026-11-13/raw/bodyguard_e152.mp4` ~2070-2105 s): it is about the biopic's CGI chimp ("it was actually a little girl who played the role, and then they CGI'd it"). It is not a Bubbles story.
- **Rashida Jones, Kimmel 2020** (`IU46eWpf1KQ`, 238,342 views): a remote/quarantine interview. The only line is 4:00 "he'd sometimes bring his boa constrictor it's chimp". Weak.
- **Jon Bon Jovi:** a Yahoo headline says he "recalls partying with Michael Jackson's chimp Bubbles". Not opened. A spare friend lead only.

---

## Pick

**C1. Jaafar on Kimmel, `vYPDIJUF42M`, 10:19-~10:31 (or 10:24-~10:31 without the host's question), between rows 3 and 4.**

> HOST: "Who was the friendliest and who was the meanest?" JAAFAR: "The friendliest? The chimps. I would throw Starburst and they'd catch it and open it just like a human."

- **Why:** it is the only **family** voice I found on **HD** video (720p, official) telling a **first-hand** chimp moment. It names "the chimps", and it sits on the Short's food thread (estate pays for the food, then the chimps unwrapping candy, then the backpack).
- **Weak points:** the answer starts in a wide two-shot (his single begins ~10:28). 720p is the floor of the HD rule. He never says "Bubbles".
- **If Affan wants a bit that names Bubbles in HD,** the only options are friends: C2 (TODAY, 1080p, a clean single on Rashida for ~4:38-4:50, though the Bubbles words are mostly the hosts') and C3 (Corden, 720p, wide four-shot). The best family Bubbles stories (C5 La Toya, C6 Katherine) exist only in SD.

---

## What I searched and didn't find
- **On disk:** grepped all five listed paths for `bubbles|chimp|monkey`. Hits: Katherine 2010 (SD), the KIIS sitting (already used), Take Two (SD), Hotboxin row 3 (already used), Graham King and the bodyguard (not first-hand), plus a "not your monkey, not your circus" idiom in `paris_osbourne` (irrelevant).
  - Also grepped `research/aw-mj-2026-12-14/*.md`. That surfaced the Jaafar Kimmel chimps line (NOTES-round2.md line 15), which this file now verifies by transcript panel and frames.
- **YouTube search (Chrome, muted)** on "<name> Bubbles (chimp)" for Prince, Jaafar, Taj, Jermaine, Janet, Paris, La Toya and Katherine:
  - No 2015+ HD family telling of a Bubbles story turned up.
  - The only Paris, Taj, Jermaine and Janet results were fan compilations, the John Mulaney "Bubbles Jackson Interview" sketch (comedy, not real), TMZ sanctuary pieces, and the 2010 Animal Planet uploads.
  - Not searched individually: TJ/Taryll (3T), Bigi, Rebbie, Randy, Marlon, Jackie and Tito by name on YouTube. The brothers were covered only by one WebSearch, which found nothing.
- **WebSearch:**
  - Jaafar never talked about visiting Bubbles. The sanctuary says he never visited, and the photo was AI (TMZ 28 Apr 2026, Miami New Times).
  - No junket quote from Jaafar on filming the Bubbles scene was found. The film used actress Lilly Colucci plus CGI (per press).
  - No Prince Bubbles telling outside KIIS was found. AP `fVIApXM7DZc` was read in round 2 and has no Bubbles.
  - La Toya's 2010 visit is the only Jackson-family visit on record, per a sanctuary spokesman quoted by NME.
- **Jackie Jackson, ET** (`x__ed--R6lo`, on disk at `projects/aw-mj-scan-2026-11-13/dl/x__ed--R6lo/`): surfaced under the Jaafar + Bubbles search. Its transcript panel (3,413 chars) has **no** hits for bubbles, chimp, monkey, animal or neverland.
- **Eddie Murphy original:** not passed. Another helper owns it.
- **Not done:**
  - a frame check on C4;
  - a speaker check on the La Toya spans;
  - word-exact cut points (caption precision only).
