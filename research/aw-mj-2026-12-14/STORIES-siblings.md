# STORIES-siblings: Michael's brothers, sisters and parents telling a story about him (14 Dec 2026)

Lane: Janet, La Toya, Rebbie, Jermaine, Tito, Marlon, Jackie, Randy, Katherine, Joe. The kids lane is `STORIES-kids.md`.
Research only: nothing built, downloaded or played. Affan's ask: 10-15 stories, and no story dropped for format or frame.
Only the brief's three hard rules disqualify a story. Everything else is a note.

**How to read this file**
- **Quotes:**
  - "disk ASR" = WhisperX / faster-whisper on the file on disk.
  - "YouTube ASR" = YouTube's own auto-captions, read in Chrome.
  - Both are **machine readings, unheard**. I copied them as they stand; `[ ]` marks my reading of an obvious garble, and `>>` marks a speaker change in YouTube's captions.
- **On camera:** "yes, seen" only where I looked at a frame. Everything else says "not frame-checked". Rule 1 depends on it, so every pick without "seen" is conditional on a frame check.
- **Numbers:** copied from the file named next to them.
  - `api/sib_v1.json` and `api/sib_v2.json` are today's `videos` calls.
  - `api/sib_cm_<id>.json` are today's `commentThreads` calls.
  - AW's own numbers come from `../aw-winner-hunt-2026-12-09/aw_uploads_2026-12-09.json`, except "Brother Was JEALOUS" 126,532, which is from `api/aw_uploads_2026-12-14.txt`.
- **AW status:** "no record found" means none of the story's key words appear in the cut files of the 18 MJ project folders. I searched the `edl*.json`, `cuts*.json`, `beats*.json`, `*.srt`, captions, `seq_words.txt` and BRIEF/BUILD/CUT .md files. Some AW Shorts have no words on file at all, so this is not proof: "Last Time The Siblings Spoke To Michael Jackson" (128,409; 65 s; tagged Janet, Jermaine, Marlon and Jackie), "TWO Personalities" and "Everyone Got Michael Jackson Wrong".
- **Disk:** ffprobe only. Nothing was opened in a player.
- **Calibration note for every story below:** a sibling or parent telling sits in the "MJ first telling, no child on camera" cell, which is 0/5 and 10 % (`../aw-winner-hunt-2026-12-09/CALIBRATION.md` line 62). "Family grief or love earns no bonus" (line 76). These are notes, not kills.

## The ranked list

Ranked by how interesting the story itself is: one event, Michael does or says something, and a payoff line. Outside proof breaks ties.

| # | Title idea | Teller | One line | Video status |
|---|---|---|---|---|
| 1 | Marlon Saw Through His Disguise | Marlon | Michael, disguised in makeup with a short afro, crooked teeth and rumpled clothes, is buying CDs. Marlon says "Michael, what are you doing?" and Michael says "Marlon, how did you know it was me?" "Those shoes did not help." | 2009 memorial; CBS2 feed on disk at 1920x1080 with a burned-in crawl; podium speech, frame-checked only on the speech's last 36 s, so the story span is still owed a check |
| 2 | Don't Bring Her Back | Katherine (La Toya reacts) | Katherine laughs that Michael used to say that when La Toya married, they'd tell the husband "don't bring her back". La Toya: "I don't remember that at all." | **Fails rule 1 until the original is found.** The only copy is a Soul Lounge re-upload with burned-in captions, a watermark and a photo strip (720p max). Katherine on camera, seen |
| 3 | His Daughter's Half Heart | La Toya | On the night only La Toya and Paris went to see his body, Paris put half of a split heart on his wrist. She still wears the other half. | ABC 20/20 2009; the full telling is SD 720x480, and the HD-labelled 1280x720 file has only the second half; not frame-checked |
| 4 | He Danced To The Washer | Jermaine + Katherine | Baby Michael, in a diaper with his bottle, danced in time to the rattling washing machine. Their mother: "he's got rhythm". | Two sittings: Jermaine on GGN 2014 (official, 1080p) and Katherine 2010 (SD; an HD 44 s copy exists); not frame-checked |
| 5 | Michael Fed The Homeless | Janet | Michael drove and Janet handed out restaurant dinners to homeless people, until one man threw something at them (the two machine readings say "it" and "a hat") and said he didn't need their "stinking" food. | CNN Piers Morgan Tonight 2011 (identified from a fan upload's title, length and timestamps); disk 1080p60; not frame-checked |
| 6 | His Allowance Went To Kids | Joe | Michael spent his Apollo money on candy, sat the neighbourhood kids in a circle and laughed while they ate it. | Three distinct Joe tellings in three files on disk, two 1080p and one 1440x1080; not frame-checked |
| 7 | Mother Said No Monkeys | Katherine | She told the trainer "I don't want anything here that can't wipe his butt." A week later Michael brought Bubbles home anyway. | Katherine 2010, SD 636x360; not frame-checked |
| 8 | He Wore His Brothers' Shoes | Katherine | Back in the Gary house: toddler Michael walked around in his big brothers' shoes. "All the kids are here but him." | OWN official 2013, 720p; not frame-checked |
| 9 | Too Young For The Group | Jermaine | Too young to join, Michael drummed on two Quaker oatmeal boxes with a pencil until grandma said "let him sing". | GGN 2014, official, 1080p; not frame-checked |
| 10 | Michael's Promise To His Mother | Katherine | As a boy, watching starving children on TV with her: "Mother, one day I'm going to do something about this." | Katherine 2010, SD 636x360; not frame-checked |
| 11 | Michael Never Carried A Phone | Jermaine | "Can you imagine him having a phone? It's like the president having a cell phone." | ABC 2011, SD 640x360; not frame-checked |
| 12 | La Toya Started His Look | La Toya | She claims she started his epaulet look: "Michael, put this here," and he cut up his belt buckle for it. | 20/20 2009, 1280x720 file; not frame-checked |

Below the list: thinner stories (§ B), the already-known sibling items (§ C), what was checked and left out (§ D), open leads (§ E), and usage (§ F).

---

## A. The stories

### 1. Marlon Saw Through His Disguise
- **Teller:** Marlon, at the public memorial in Los Angeles on 7 Jul 2009, at the podium.
- **Story:** Marlon walks into a record store and sees an older man with a short afro, crooked teeth and rumpled clothes buying batch after batch of CDs. He says "Michael, what are you doing in this store?" Michael says "Marlon, how did you know it was me?"
- **Quote** (disk ASR, `projects/mj-siblings-found-out/transcript/memorial_end.words.json`, 1281.1-1343.3 s):
  > "I also, Michael, remember a time when I went into the record store, and there was this man purchasing a lot of CDs, and he would go and grab another batch of CDs. He was an older gentleman. He had short afro, but crooked teeth, and his clothes were rumpled. I walked up behind him and said, Michael, what are you doing in this store? He turned to me and said, Marlon, how did you know it was me? I told him, you're my brother. I can spot you anywhere, regardless of your makeup. I know your walk, I know your body language, and those shoes did not help. Michael wore the same shoes wherever we went. But I guess that was his way of trying to experience what we take for granted."
  - Just before it, at 1267.6-1281.1: after school they'd "[watch] the Three Stooges, as much of it as possible before mother would come in and say it's time to go to the recording studio". ASR says "wash".
- **Video:**
  - On disk: `E:\Bullshit Folder\Henry\Michael Jackson Memorial Service 1958-2009 (4K).mp4`, 1920x1080, 60 fps, 9825.6 s.
  - Where the story sits: about 9281-9343 s (2:34:41-2:35:43). I mapped `memorial_end.mov` onto the 4K file with an offset of +8000 s, from three anchors against `proof/inout_table.md` rows 5.1-5.4: "We" 1350.8 ↔ 9350.8 (row 5.1); "ridiculed" ends 1364.9 ↔ 9365.0 (row 5.3); "How much pain" ≈ 1366.3, with "pain" at 1366.8 ↔ 9366.3 (row 5.4). All three agree to within about half a second.
  - The picture is a **local CBS2 broadcast feed**: weather crawl, LIVE bug and a lower third burn into the bottom ~25 %. The Found Out Short had to punch Marlon in to 300 % to clear the crawl (`projects/mj-siblings-found-out/RUN.md` line 24).
- **On camera:** a live podium speech. Frames were checked only for 9340-9376 s, in the Found Out job. **The record-store span (about 9281-9343 s) still needs its own frame check,** because the feed may cut to wides or the audience. I tried to open the YouTube copy to take one paused screenshot, and the permission system refused the page load.
- **Other copies** (`api/sib_v2.json`):
  - `bOu0bwtfiZE` (MjsMemorialParis, 2010, sd, 4:49) and `G1RE2CweRJE` (TheKellyJackson, 2010, sd, 5:44): Marlon's speech, both SD;
  - `ppqFIagmkH8` (CINEKYD, 2025, hd, "4K 60FPS UPSCALE", 2:43:46 = 9826 s): **almost certainly the same video as the disk file** (9825.6 s), so the same crawl. It is not a clean feed.
  - No crawl-free HD feed has been found yet.
- **Second telling:** none found. One sitting.
- **Outside proof:** `1EvfvEBa3rc`, Soul Lounge Studio, "The Time Marlon Jackson Spotted Michael Jackson Wearing a Disguise at a Record Store", **1,739,110** (`api/sib_v1.json`).
  - AW's own **"Funniest Michael Jackson Story EVER" (504,860, `api/sib_v2.json`) is Akon's disguise story**. Its comments quote "take a picture with Akon" and "Dave Dave was a real good disguise" (`api/sib_cm_9rbVcBa8PDc.json`). So the disguise shape has already worked on AW, with a different teller.
- **AW status:** no record found of this moment. The same speech's ending ("Maybe now, Michael, they will leave you alone") closes "How Michael Jackson's Family Found Out He Was Gone" (599,060). Different lines, same speech and same podium shot. "Last Time The Siblings Spoke" (128,409) is tagged Marlon, and its words are not on file.
- **Notes:**
  - SOP rule 1: one sitting only.
  - **Minors:** Michael's children were on that stage in 2009, so use tight shots only (`projects/mj-siblings-found-out/brief/edit-brief.md` line 21).
  - No censor words.
- **Why:** Michael says something specific and funny ("how did you know it was me?"); the payoff is a brother's line ("those shoes did not help"); and it is already proven at 1.74M.

### 2. Don't Bring Her Back
- **Teller:** Katherine, sitting with La Toya (La Toya answers off camera or in a cutaway).
- **Story:** Katherine remembers that Michael used to say that whenever La Toya got married, they would tell her husband "don't bring her back". La Toya says she doesn't remember it and asks if it was "because of my ways... because I'm picky".
- **Quote** (YouTube ASR on `jKLNa0YAP5U`, read in Chrome with captions switched on and the video paused at each step, 0-19 s):
  > "I keep thinking about Michael. What he used to say, 'Whenever you get ready to get married, we're going to tell your husband, don't bring her back.'" >> [laughter] >> "What? I don't remember that at all." ... >> "Because of my ways?" >> "Don't bring her back." >> "Because I'm picky."
- **Video:** `jKLNa0YAP5U`, Soul Lounge Studio, 19 s, 13 Jul 2026. It is a re-upload. The player offers at most 720p / 720p60.
  - The original interview is **not identified.** The frame at 8 s shows Katherine in a purple top in a restaurant booth, which looks like OWN's *Life with La Toya* (2013), but that is unverified.
  - Two Chrome searches did not find the original.
- **On camera:** yes, seen. Katherine is on screen at 8 s, with the Short's burned-in captions and a photo strip below her.
- **Hard rule 1: FAILS as found.** The only copy is a fan re-upload with burned-in captions, a channel watermark ("@SoulLoungeStudio") and a photo strip. It becomes buildable only once the original interview is found. No comment names a source; I checked the 40 comments in `api/sib_cm_jKLNa0YAP5U.json` for show and year words.
- **Second telling:** none found.
- **Outside proof:** **2,718,904** (`api/sib_v1.json`). The top comment has 5,844 likes (`api/sib_cm_jKLNa0YAP5U.json`).
- **AW status:** no record found. The "family vs La Toya" theme is AW's: "Family United Against La Toya" 1,707,272 and "FRAUD Sister" 666,590. "Sister BETRAYED" had 21,356. This is a new moment on a theme the audience already knows.
- **Notes:**
  - SOP rule 1: one sitting only.
  - The next step is a search inside OWN's own channel for *Life with La Toya* clips, not another general search.
  - No censor words.
- **Why:** Michael's own joke, told by his mother, who is still laughing, with La Toya protesting live. Already 2.7M.

### 3. His Daughter's Half Heart
- **Teller:** La Toya, ABC 20/20, 11 Sep 2009.
- **Story:** The night before the memorial, only La Toya and Paris went to view the body. Paris had bought a heart that splits into two halves. It wouldn't go around his neck, so they wrapped it around his right wrist. Paris still wears the other half and says she will wear it every day of her life.
- **Quote** (disk ASR, `La Toya Jackson on 20-20 - September 11, 2009 - Part 1 of 3.mp4`, 223.1-264.9 s):
  > "Well, no one really wanted to, except for myself and Paris, my sister. We went to see it. Paris put something in it. She put a heart that she had purchased, and she wanted Michael to have that heart, because it's the kind that separates the love heart ... She wanted to put it around his neck and we couldn't get it around his neck so she wrapped it around his wrist, his right wrist. And I felt so good, I said he will always have this next to him and yours is next to your heart and she's still wearing the other half today. And she said I will never ever [take it off] ... I will wear it every day of my life, every day."
  - "Paris, my sister" is the ASR as written. The interviewer asks "And where was it put on Michael?" at 242.6.
- **Video:**
  - The full telling is in the Part 1 file: **720x480, SD**.
  - `MICHAEL JACKSON - 1-3 HD - BARBARA WALTERS & LA TOYA.mp4` (1280x720, 30 fps) starts mid-story at "We couldn't get it around his neck" (0.0 s), so it has only the second half in HD.
  - An HD source of the opening is needed.
- **On camera:** a sit-down interview, not frame-checked. Narrator voice-over is cut in around it (209.6-217.1 is narration).
- **Second telling:** none found.
- **Outside proof:** none found for this telling. AW's own numbers on the same night: **"Parents AVOIDED His Casket" 4,867,978** and **"Mother Refused To See His Body" 2,020,800** (`aw_uploads_2026-12-09.json`). This story is who *did* go, and what was left with him.
- **AW status:** no record found. "Kids Wouldn't Leave His Body" (188,460) is a different story: the bedroom door and the morgue hugs, from Alvarez, Faheem Muhammad and Katherine (`../aw-mj-2026-11-17/pass2/BEATS.md` C31). No .md file hits on the heart or the wrist.
- **Notes:**
  - SOP rule 1: one sitting only.
  - **Minors:** the story is about Paris at 11. She is a public figure, so that is a note, not a flag. Any picture of her from 2009 would put a minor on frame; tell it on La Toya's face.
  - Death and the body: no graphic detail in the words. There is no picture of the body, and none should be used.
  - It overlaps the kids lane's subject, but the teller is La Toya.
- **Why:** a small, specific object and an unbearable image (half a heart on his wrist, the other half on his daughter) that links to AW's two biggest family Shorts.

### 4. He Danced To The Washer
- **Tellers:** Jermaine (Snoop Dogg's GGN, 2014) and Katherine (2010 interview; also an MJ Classified HD sitting).
- **Story:** The family's rickety old washing machine made a beat. Baby Michael stood by it in his diaper with his bottle and shook in perfect time. Their mother saw it and said he had rhythm.
- **Quote, Jermaine** (disk ASR, `projects/jermaine-mocked-skin/sourcing_v4/asr_ggn/transcript/words.json`, 156.9-188.4 s):
  > "And we had a washing machine that we would pull out in the middle of the floor. And this washing machine would make this noise. It's kind of one of those kinds that have the rollers where you stick your finger in there and you get smashed up. ... And Michael used to stand by the washing machine, and it made this kind of beat. And he was in his diaper, sucking his bottle, and he was just shaking to the beat of the washing machine. My mother used to watch me. She'd say, he's got rhythm."
  - The interjection "Yeah, that's that old school" is Snoop's.
- **Quote, Katherine** (disk ASR, `Katherine Jackson Interview 2010 Part 1.mp4`, 243.1-285.3 s):
  > "The first time I noticed that Michael had talent is we had a Maytag washing machine ... This one was so rickety that it had a dee, dee, dee, doo, doo, doo ... And Michael was there on the floor, wearing a diaper, and had his little bottle up, and he's just dancing to the rhythm of what the washer machine made. And I noticed that in perfect timing. I noticed then that he had talent."
- **Video:**
  - GGN: `NOUJ2LxWV70`, SnoopDoggTV, **official**, 2014, hd, 848,170 views (`api/sib_v2.json`). On disk at `projects/jermaine-mocked-skin/src/NOUJ2LxWV70.mkv`, 1920x1080 (ffprobe).
  - Katherine 2010: `E:\Bullshit Folder\Henry\Katherine Jackson Interview 2010 Part 1.mp4`, **636x360 SD**.
  - Katherine in HD: `Z61Jno1CuTo`, MJ Classified, "Katherine Jackson: Michael Was Born With Rhythm", hd, 44 s, 25,668 views (`api/sib_v2.json`). Its description says it was filmed inside the Gary home. Not read.
- **On camera:** not frame-checked for these spans. Jermaine is on camera in GGN in the span the JEALOUS Short used (`projects/jermaine-mocked-skin/BRIEF.md` line 7, "GGN wide").
- **Second telling:** yes. **Two tellers, three sittings. SOP rule 1 is met.**
- **Outside proof:**
  - the detail.'s doc `gKjebv-LyKo` (2,345,209, `api/sib_v1.json`) uses the GGN telling at 3:03-3:18;
  - `Z61Jno1CuTo` has 25,668.
  - No big Short found.
- **AW status:** no record found.
- **Notes:**
  - Baby Michael B-roll is fine: he is the public figure.
  - No censor words in the span. GGN has profanity later (around 1078-1088 s), well away from it.
- **Why:** the origin of the dancer in one image (a baby, a bottle, a rattling washer), told by both his brother and his mother.

### 5. Michael Fed The Homeless
- **Teller:** Janet, *Piers Morgan Tonight*, CNN, 2011 (her *True You* book tour).
- **Story:** Janet and Michael would buy a stack of dinners at a restaurant called Love's and drive around giving them to homeless people. One man threw his back at them. Janet: "Mike, let's get out of here." Michael was driving; Janet was the one handing the food out.
- **Quote** (YouTube ASR on `DNj7XxiWxVk`, 27:25-28:15):
  > "We were very close. Mike and I were very close. We used to uh we used to go to this restaurant called Loves. I don't think it's in existence anymore. And we used to get these a ton of dinners and we'd drive around in the car looking for homeless people to give them to." >> "Did you?" >> "Mhm. We did it. We used to do it all the time and just give them food. One guy threw it at [laughter] us. I don't need your stinking fing. [laughter] I was like, Mike, let's get out of here." >> [Piers] "I'd imagine Michael probably freaked when that happened." >> "Well, no, he was driving and I'm the one that's passing around the [laughter] We got out of there though."
  - Disk ASR on the same moment reads "a hat" and "stinking food" (`../aw-mj-2026-11-17/pass2/BEATS.md` B24). YouTube reads "fing". **Listen before captioning:** it may be a bleeped swear.
- **Video:**
  - `DNj7XxiWxVk`, itzjakebitch, a **fan upload** of the full interview. Posted 2025, 42:38. It streams at up to 2160p60, labelled "4K 60FPS", so it is probably upscaled. 38,238 views (`api/sib_v2.json`).
  - Disk: `E:\Bullshit Folder\Henry\Janet-Jackson-SnapYT.App.mp4`, 1920x1080, 60 fps, 2557 s.
  - **Outlet:** the earlier files called it "UK TV, outlet unverified". I identify it as **CNN's Piers Morgan Tonight (2011)** from the fan upload's title, its matching length (42:38 vs 42:37) and its matching timestamps (27:25 here vs 1645 s on disk). No official full copy has been seen.
  - CNN's official 6:02 clip `t5zTf94FTJo` (1,937,211, sd, `api/sib_v2.json`) is titled "I'm not close to Joe". Whether it contains this moment is not checked.
- **On camera:** a sit-down interview, not frame-checked.
- **Second telling:** none found.
- **Outside proof:** none found. Two searches in Chrome turned up no Short of it. This matches `../aw-winner-hunt-2026-12-09/mj-one-act/SHORTLIST.md` A4.
- **AW status:** no record found. Listed on 9 Dec as off-cell lead A4, "Michael Jackson Fed The Homeless"; I found no record of it being pitched. The Dunk nickname comes from the same interview (12:39), and it was shown twice.
- **Notes:**
  - SOP rule 1: one sitting only.
  - The possible swear (above).
  - No picture exists of the act itself.
- **Why:** a secret kindness with a twist ending (the food thrown back), told by the one person who was in the car.

### 6. His Allowance Went To Kids
- **Teller:** Joe, three times on camera, in sit-down interviews.
- **Story:** In the Apollo days, Michael spent his money on candy, sat the neighbourhood kids around in a circle and laughed while they ate it. Joe: "He would give it to them and cry later about it, but he let them have it."
- **Quotes** (disk ASR):
  - `EXCLUSIVE LEAK- Joe Jackson's FULL Interview.mp4`, 547.1-590.3 s:
    > "I've seen Michael when he was younger, during the Apollo days, he'd make his little money and all that stuff and he'd come back to the area where he lives at close to 2300 Jackson Street. And he'd go [buy] a lot of candy. And they have all those kids in the neighborhood sitting around in a circle, like, in the middle of the circle, all this candy he was bought, and they'd be reaching out to see the candy. He would just laugh and having a good time with it."
  - `My Son, Michael Jackson - Joe Jackson In His Own Words` (the detail.), 583.5-607.8 s:
    > "I got a kick out of Michael this one. He was the smallest. When I was getting his allowance, he'd have these kids sitting around feeding them, you know. He loved to help. Now, he can't say no. Anybody want something from him? He would give it to them and cry later about it, but he let them have it."
  - `The Michael Jackson Interview TAKE TWO_ The Footage You Were Never Meant To See (2003) - 4K UPSCALE.mp4`, 2918.3-2934.7 s:
    > "he'd buy so much candy and kids would be in a circle, standing around in a circle, and they all be eating candy off the allowance I had given him. But one thing he enjoyed to see those kids eating that candy, he'd be laughing."
- **Video:**
  - Exclusive Leak: 1920x1080, 23.976 fps. The outlet and year are unknown.
  - My Son doc: 1920x1080, 60 fps, a compilation by the detail. The interview it draws this line from is not identified.
  - Take Two (Fox, 2003): 1440x1080, 25 fps, an upscale file.
  - All three are on `E:\Bullshit Folder\Henry\`.
- **On camera:** not frame-checked in any of the three.
- **Second telling:** yes: three distinct tellings in three files, with different words each time. **SOP rule 1 is likely met**, if the doc's clip is not cut from one of the other two (one voice, though).
- **Outside proof:** none found.
- **AW status:** no record found. Six Joe Shorts are already up: "CRUEL Father" 5,160,162, "LOVED His Michael" 736,232, "FINAL CALL" 688,863, "Dad Couldn't Save Him" 281,509, "FIRED His Own Father" 54,301 and "Broke His Father's Cycle" 33,480. This is a new moment, but Joe is a well-used face.
- **Notes:**
  - **Allegation-adjacent context:** Take Two is the 2003 rebuttal special. The span itself is clean, but the lines around it (2903-2915) are Joe answering Michael's loneliness claim.
  - No censor words.
- **Why:** the hard father softening on one warm image (a small boy in a circle of kids, laughing as his candy disappears), with a payoff line: "cry later about it, but he let them have it."

### 7. Mother Said No Monkeys
- **Teller:** Katherine, 2010 interview.
- **Story:** Michael kept talking about getting a chimpanzee. Katherine told a trainer she didn't want anything in the house that couldn't use the bathroom and clean itself. A week or two later Michael brought Bubbles home anyway, and the whole house fell in love with him.
- **Quote** (disk ASR, `Katherine Jackson Interview 2010 Part 1.mp4`, 871.1-934.5 s):
  > "Well, the first time he brought Bubbles home, I didn't know that he was going to bring him home because he had talked about getting a chimpanzee. And so I told one of the trainers, I said, I don't want a monkey here. I don't want anything here that can't go to the bathroom and wipe his butt. ... And he said, oh, he can do that too. ... And so about a week or two later, Michael brought him home. ... He was a baby, but he would go and stand in front of you and hold his little hands up for you to pick him up. Just adorable and everybody fell in love with him around the house."
- **Video:** 636x360 SD. The file is a packaged programme: a narrator introduces the clip at 865.5 ("In this next clip, Catherine describes the first time Michael came home with Bubbles").
- **On camera:** not frame-checked.
- **Second telling:** none found. MJ Classified's HD Katherine series ("12 rare and intimate interviews", per its pinned comment in `api/sib_cm_2Ks4EODSKqQ.json`) may contain it; unchecked.
- **Outside proof:** none checked.
- **AW status:** no record found.
- **Notes:**
  - SOP rule 1: one sitting only.
  - SD.
  - "Butt" needs no censoring.
  - It pairs with the kids lane's #3 (Prince: Bubbles is alive, and the estate still feeds him).
- **Why:** Michael openly defying his mother, and a mother's punchline you don't expect from Katherine.

### 8. He Wore His Brothers' Shoes
- **Teller:** Katherine, in the old living room at 2300 Jackson Street in Gary, on OWN's *Life with La Toya* (2013).
- **Story:** When the older kids were at school, toddler Michael would find their big shoes, Jackie's or somebody's, and walk around in them. She can still see him in the house. "All the kids are here but him."
- **Quote** (YouTube ASR on `50l5HAWTjwE`, 0:01-0:48):
  > "I sit in that house sometimes and I can see Michael running around in it and when the kids used to go to school and he was home and he would find their shoes he was just a little thing and find those big shoes of [Jackie's] or somebody's and just walk around in them you know how little kids like to walk around and I can see him in my mind's eye and just bring tears to my eyes because all the kids are here but him and now that we've coming back and he's the only one that can't come back and it hurts inside"
- **Video:** `50l5HAWTjwE`, OWN, **official**, 18 Apr 2013, 1:19, hd. The player offers at most 720p. 137,063 views (`api/sib_v2.json`).
- **On camera:** not frame-checked.
- **Second telling:** none found.
- **Outside proof:** none found beyond the 137,063 on OWN's own upload.
- **AW status:** no record found. Katherine's grief has been used before: "Mother Still CRIES" (108,332, from 60 Minutes Australia 2013) and "Mother Refused" (2,020,800). This one is a follow-up in feel.
- **Notes:**
  - SOP rule 1: one sitting only.
  - It is the same house as the hub's C3 Gary-house idea (`../aw-winner-hunt-2026-12-09/mj-family/SHORTLIST.md`, benched at about 20 %), which could use it as a second voice.
- **Why:** a tiny, true picture of baby Michael in shoes too big for him, said in the room where it happened.

### 9. Too Young For The Group
- **Teller:** Jermaine, GGN 2014.
- **Story:** Michael was too young for the group, so he played "bongos" on two Quaker oatmeal boxes with a pencil while his brothers sang. Then grandma said "let him sing", and "it was over. It was magic."
- **Quote** (disk ASR, GGN, 392.1-433.0 s):
  > "And so Michael was just wanting to be in the group, and we said, you're too young. All of a sudden, my mother's mother said, let him in the group. Let him sing. ... [ALREADY POSTED in JEALOUS: We put him in the group, and it was over.] It was magic. ... But he was playing bongos first on the Quaker oak boxes, oatmeal boxes. He had the two round boxes, and he had a pencil stuck between them, and he was [beating] the bongos while we were singing. Like, I'm going to be in the group. Y'all not leaving me out of this shit. I'm going to be in the group."
- **Video:** `NOUJ2LxWV70`, official, 1080p (as #4).
- **On camera:** not frame-checked for this span.
- **Second telling:** none found.
- **Outside proof:** none found.
- **AW status — partly posted.**
  - "Why Michael Jackson's Brother Was JEALOUS" (126,532) used, from this same GGN stretch, "**We put him in the group, and it was over.** I was the lead singer first." (row S5), and "They want to forget, but the Jackson 5 is what gave Michael and Janet the platform..." (rows S6/O5) (`projects/jermaine-mocked-skin/BRIEF.md` lines 31-34).
  - **New, with no record found:** "you're too young", grandma's "let him sing", "It was magic", and the oatmeal-box bongos (392.1-401 s and 417.5-433.0 s).
  - A cut must skip 400.5-406 s ("We put him in the group, and it was over") or accept the repeat.
- **Notes:**
  - **Censor "shit".**
  - It is Jermaine voicing Michael's attitude, not a quote of Michael.
  - SOP rule 1: one sitting only.
- **Why:** a funny, specific image of the would-be star (oatmeal boxes and a pencil), from the brother he later outshone.

### 10. Michael's Promise To His Mother
- **Teller:** Katherine, 2010 interview.
- **Story:** Mother and son lay on the floor watching TV footage of starving children, both crying. Michael, still a kid, looked up and said he would do something about it one day, and later he did.
- **Quote** (disk ASR, `Katherine Jackson Interview 2010 Part 1.mp4`, 408.0-456.1 s):
  > "One remembrance that I have of him. And I always tell this story. ... They used to show the little African kids, so sick, little hot bellies very starving to death, flies all around their [little] face. Michael and I would lay there on the floor watching TV, and like nuts, we were both there and they were crying. Michael looked up at me and he said, Mother, he said, one day he was only a kid then, I'm going to do something about this. I'm going to help anyway."
- **Video:** 636x360 SD.
- **On camera:** not frame-checked.
- **Second telling:** none found.
- **Outside proof:** none found.
- **AW status:** no record found. It is listed in `../aw-mj-2026-11-17/pass2/BEATS.md` B22, in the theory-book bank as MJ-084, and in the cold-read arcs as N13.
- **Notes:**
  - SOP rule 1: one sitting only. SD.
  - **Keep out:** the "slit my own wrist" line at 156.5 s in the same file.
- **Why:** the origin of his charity, in his own childhood words, told by the only witness.

### 11. Michael Never Carried A Phone
- **Teller:** Jermaine, ABC, 2011 (book tour for *You Are Not Alone*).
- **Story:** Asked why Michael ignored his letters and packages for years, Jermaine says Michael could have called any time, "but Michael don't call", and then the joke.
- **Quote** (disk ASR, `'You Are Not Alone'_ Michael Jackson's Childhood Revealed by Brother.mp4`, 205.4-217.9 s):
  > "It's not that he didn't want to see me. He could have picked up the phone and seen me anytime he wanted it. No, Michael don't call. Michael doesn't carry a phone. Can you imagine him having a phone? It's like the president having a cell phone."
- **Video:** 640x360, **SD**. ABC.
- **On camera:** not frame-checked.
- **Second telling:** none found.
- **Outside proof:** none found.
- **AW status:** no record found. It is in the theory-book bank as MJ-102. The estrangement theme sits next to "Brother Was JEALOUS".
- **Notes:**
  - SOP rule 1: one sitting only. SD.
  - The same broadcast also has **Jermaine's escape plane** (allegation-adjacent): keep it out.
- **Why:** a funny line that is also sad, about how unreachable Michael was even to family.

### 12. La Toya Started His Look
- **Teller:** La Toya, ABC 20/20, 2009, dressed in a military jacket "in honor of him".
- **Story:** She says that growing up she would tell Michael "put this here", and he would cut the buckle off his belt and pin it on. That, she says, is how the epaulets started.
- **Quote** (disk ASR, `MICHAEL JACKSON - 1-3 HD - BARBARA WALTERS & LA TOYA.mp4`, 164.3-184.4 s):
  > "You're dressed like Michael today." "Yes, yes, yes, yes. This is an honor of him. ... It's so funny, because growing up, I would say, Michael, put this here. He said, well great, now take off my belt, take the buckle off and cut it and put it here and put it here. And then he just started wearing all the [epaulets] and everything and... It's all your fault."
  - Who says "It's all your fault" is not clear in the ASR. The narrator follows at 188.7.
- **Video:** 1280x720, 30 fps (ffprobe). The source is ABC 20/20 2009; the file's uploader is unknown. The BETRAYED job pulled the same broadcast as `CL_2020_ABC_2009` from `UpTnvwxRyW8` (`projects/latoya-betrayed/BRIEF.md` line 255). Its transcript has these exact lines at about 4-15 s of that clip.
- **On camera:** not frame-checked.
- **Second telling:** none found.
- **Outside proof:** none found.
- **AW status:** **no record found of these lines.** "Sister BETRAYED" (21,356) cut the **same 20/20 source**, but its EDL uses 449.1-502.1 s of it: the closet, "puppeteer" and "he would kill me" lines (`projects/latoya-betrayed/edl.json`). The epaulet lines are not in the EDL.
- **Notes:**
  - SOP rule 1: one sitting only.
  - **Unverified claim:** it is La Toya's own account. Say "La Toya says", never state it as fact.
- **Why:** a surprising origin story for the most copied outfit in pop, though from the least trusted sibling.

---

## B. Thinner stories (real, on camera or likely, but weaker as stories)

- **Katherine: "What is he going to do?"** (Motown 25).
  - Disk ASR, Katherine 2010, 1092.5-1106.3 s: "And all the brothers left the stage. And I was surprised they were leaving him up there alone. I was thinking, what is he going to do? And that's the first time I saw him do the moonwalk. And the theater went crazy."
  - SD. A mother's-eye view of the most famous TV moment. Not a story about Michael doing something off stage.
- **Marlon: one word for each sibling** (Mo'Nique Show, BET, 2010).
  - Michael = "Blessing"; La Toya = "Next!" Content from the comments in `api/sib_cm_GBqmDmrP2-U.json` and `api/sib_cm_91I1sJ96Tis.json`; transcript not read.
  - Outside: `GBqmDmrP2-U` **2,070,267** and `91I1sJ96Tis` **3,602,828**, Soul Lounge (`api/sib_v1.json`).
  - Funny and proven, but the joke is about La Toya, and Michael's part is one word.
- **Rebbie: the house at 2300 Jackson Street.**
  - Two bedrooms; the girls slept on a fold-out couch; "Marlon [and] Michael slept in a bunk bed together"; "Janet used to sleep literally on my stomach".
  - YouTube ASR on `k9SSFb-QRJg` (MJ Fan Club Forever, 382,164, `api/sib_v2.json`). Rebbie on camera, seen (lower third at 5 s). The original interview is unidentified.
  - Supports the benched C3 Gary-house idea; no Michael action.
- **Possibly Rebbie: "anything for a laugh".**
  - In the detail.'s doc `gKjebv-LyKo` at 3:18-3:34 (YouTube ASR): "He used to always make funny faces. If everybody was down or whatever, he'd walk in the kitchen and buck his eyes or whatever and do something really crazy to make you laugh... Anything for a laugh."
  - **The speaker is not identified.** The neighbouring lines (2:27-2:57) match Rebbie's interview above, but that is an inference.
- **Katherine: the Rolls-Royce ribbon.**
  - Disk ASR, Katherine 2010, 565.1-602.2 s: the children led her outside along a long ribbon to a red Rolls-Royce. Janet picked the colour; Katherine changed it later.
  - A gift from "them", not Michael specifically.
- **Jermaine: the last song** (Larry King Live, CNN, 2009).
  - Disk ASR, `projects/jermaine-mocked-skin/scan2/raw/jermaine626.mov`, 597.6-624.6 s: "The last time I saw him, we were singing a song together... I said, Michael, I love what you did on that song. He said, thank you. That means a lot coming from you."
  - The scan file is audio only, so the video source and resolution are unknown.
  - **Check it against AW's "Last Time The Siblings Spoke To Michael Jackson" (128,409, 65 s) before using it.** That Short's tags name Jermaine, Janet, Marlon and Jackie (`../aw-theory-book-2026-12-05/api/aw/v_02.json`), and its words are not on file, so this line may already be in it.
- **Tito: "we heard Michael sing one day".**
  - `vgxA9BzIMVw`, MJ Classified, 213,939 (`api/sib_v1.json`). YouTube ASR: "...couldn't believe it was our brother singing this song and ... we rushed him home, get in the group."
  - **At 1.5 s and 10 s the picture is archival footage with the voice over it, not Tito.** It turns into Motown history, and child Michael is on frame.

## C. Already-known sibling items (listed so they are not lost)

- **Janet: "Dunk" / "I love you too, Dunk".** Shown to Affan twice; he chose another Short (`../aw-next-three-2026-12-11/SEQ-1-janet-dunk.md`). It is in the same CNN interview as #5 (12:39 in `DNj7XxiWxVk`).
- **Janet and Michael's VMA 2009 dance; "His Brothers Went Back Home" (Gary).** See `../aw-winner-hunt-2026-12-09/mj-family/SHORTLIST.md`, C1 and C3.
- **The brothers roasting Michael on 1970s TV.**
  - Outside proof 4.96M (the brief). Today `ogzHhhfdZnI` "Michael Jackson Called Marlon 'Fred'" had **4,991,573** (`api/sib_v2.json`).
  - Archival comedy with Michael on screen as a minor; no sibling telling a story.

## D. Checked and left out (hard rule or not a sibling story)

- **"Under the bed"** (`ljBBf5RQLVA`, IF (comedy), 2,948,832, `api/sib_v1.json`). The comments say it is a scene from a film ("This was a great movie", "Jermaine playing Jermaine and now Jaafar playing Michael", *The Jacksons: An American Dream*) (`api/sib_cm_ljBBf5RQLVA.json`). It is a dramatisation, not a teller on camera: **rule 1**. Not watched.
- **"Little Janet was Ruthless | Tito"** (`7Bt_0wW4U1g`, 6.12M in the cache). **Removed by the uploader** (Chrome: "Video unavailable. This video has been removed by the uploader"). It is not in `api/sib_v2.json`.
- **La Toya on The View, Whoopi stops her** (`CMM_UzV8kiE`, 4,751,393; `XVUtbr-2sK0`, 1,202,132; `api/sib_v1.json`).
  - The comments say La Toya was going into who killed Michael and his Beatles/Sony catalogue (`api/sib_cm_CMM_UzV8kiE.json`).
  - It is a **conspiracy / murder claim**: AW's conspiracy cell is 0/6 in 2026 (CALIBRATION line 64). The payoff is Whoopi's interruption, not a Michael story. Words not read.
  - Not a hard-rule fail: listed so the hub can decide.
- **Janet on fighting her siblings** (`V5gK6tbI63A`, 3,315,926). It is about La Toya and Randy (pool balls), not Michael (`api/sib_cm_V5gK6tbI63A.json`).
- **Tito "reveals the truth"** (`M1KFoBYEXEc`, 1,063,600). Tito defending Michael against the people who "bring you down" (comments). Allegation-adjacent, and no story.
- **Jermaine's escape plane before the 2005 verdict** (GGN 1062-1127 s, "Saudi Arabia or something"; ABC 2011, "Bahrain"). **Allegation-adjacent**, with a slur nearby on GGN (around 1078-1088 s). Not listed.
- **Katherine 2010, "slit my own wrist" (156.5 s).** Excluded from any quote.
- **Tito / Rebbie, HeyUGuys 2011** (`N4G-u7u7B3A`, 184,912, 1080p). Read in full: opinions only ("the jokes that he did, he was just a bundle of joy"), no story.
- **Rebbie, first interview after his death** (`YCzwS7efUTg`). A news package, 240p, no story found.
- **Marlon "breaks down"** (`1XILFSbz2EU`, 959,143). The title is about not knowing where his mother was (2012). Not a Michael story.

## E. Open leads (not finished in this pass)

- **Tito's iPhone note.**
  - Michael sent every sibling an iPhone for Christmas. Tito sent his back with a note: "I don't want your money. All I want is a phone call from my little brother."
  - Known only second-hand: Matt Fiddes quoting Tito (`../deep-research-2026-11-14/ig-mj/line-leads.md` #2). Tito's own on-camera telling was not found.
  - A strong story if it exists.
- **The original of "Don't Bring Her Back"** (#2). Probably *Life with La Toya* (OWN, 2013); an HD original is needed.
- **MJ Classified's HD Katherine series:**
  - `yL39PTF-xmk` 455,013; `lBJBbfzbomA` 286,379; `2Ks4EODSKqQ` 341,284 (`../aw-winner-hunt-2026-12-09/mj-family/work/peers_family.md`);
  - `Z61Jno1CuTo` 25,668.
  - Could give HD versions of #7, #10 and #4. Not read.
- **For #1:**
  - a frame check of 9281-9343 s in the disk memorial file (Marlon on camera?);
  - a crawl-free HD memorial feed. `ppqFIagmkH8` is almost certainly the same CBS2 video as the disk file.
- **Randy and Jackie:** nothing found in which either tells a story about Michael on camera. The cache titles are 1970s roasts, Motown 25 performance clips and Jackie crying at Jaafar (used). Not searched further.

## F. Usage (this lane, 14 Dec)

- **Chrome:** **18 page loads of 20**, in one tab of my own, closed at the end.
  - Every page was muted and paused right after loading, and again after about 3 s. Nothing played out loud.
  - Once, a seek on `gKjebv-LyKo` put the player into an ad state. It was already muted, and I left it.
  - On three Shorts (`jKLNa0YAP5U`, `vgxA9BzIMVw`, `k9SSFb-QRJg`) I read YouTube's auto-captions by switching CC on and stepping a paused player. I switched CC back off afterwards.
  - **Two actions were refused by the permission system,** and I did not retry either one any other way:
    - fetching a transcript through YouTube's internal transcript endpoint;
    - a 19th page load to screenshot the memorial for #1's frame check.
  - A second tab in the group, "(2) Instagram", is not mine. It was left untouched.
- **YouTube Data API (`aw-mj14`):** 2 `videos` calls (`api/sib_v1.json`, `api/sib_v2.json`, 1 unit each), plus 11 `commentThreads` calls (`api/sib_cm_*.json`, 1 unit each; `7Bt_0wW4U1g` returned an error because the video is gone).
  - **0 searches.** The kids lane found the label already at 10/10 searches for the day (`STORIES-kids.md`), so I used the cache and Chrome instead.
- **Disk:** ffprobe only. No downloads, no ASR, no Instagram.
