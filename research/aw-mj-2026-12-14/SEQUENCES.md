# MJ family stories: text sequences + the HD check (15 Dec 2026, early hours PKT)

Affan, 15 Dec: "give me the text sequences and read which have proper high res videos".

## ▶ STATUS: resume here
- 11 text sequences below cover 12 of the 13 stories: S5 joins Marlon's and Paris's disguise stories. Janet's homeless story gets none: its only video is a soft upscale.
- **Only 4 of the 11 pass SOP rule 1 (2+ videos), and each with a caveat:** S1, S2, S3, S5 (details under "SOP rule 1").
- **Nothing is heard.** Every word is a machine transcript. Nothing was played, nothing downloaded, Premiere untouched.
- **Waiting for:** Affan's pick. Then: a word-level ASR pass on the picked story's spans, a listen for the marked garbles, and the build (Kimmel needs his OK to download).

## How this was checked (all silent: ffmpeg/ffprobe stills, no audio decoded)
1. **File:** ffprobe resolution, frame rate, bitrate.
2. **Real detail:** 1:1 crops of the teller's face, judged by eye (`proof/hd/sheet_1to1.png`, `proof/hd/sheet_michael_1to1.png`, `proof/hd/my_c603.png`).
   - Three crops in the first sheet caught the wrong face: Toys = the host's arm, Pigeons = Tyson, Joe "My Son" = archive Michael. They were re-checked on the teller (`proof/hd/sheet_toys_pig.png`, `proof/rows/`).
3. **Who is on screen at every row:** one frame per row, or several (`proof/rows/S*.jpg`). This is where the problems below were found.
4. **Face size:** YuNet face-box height in source pixels (the model the project's `face-frame.py` uses).
   - Yardstick: the accepted Skin Short ran Hotboxin Prince (~435-455 px face) at 226 %, about 1,000 px of face on the 1080x1920 canvas.
   - Precedents from the files: 226 % accepted (Skin, `aw-mj-2026-11-23/README.md` line 41); 300 % used (Found Out, `projects/mj-siblings-found-out/RUN.md` line 24); a soft ~1.8x blow-up failed (McTeer, HUB.md line 428).

**Time labels:**
- **word** = WhisperX word-level on the disk file.
- **chunk** = scan segments, about ±1 s, with the in-point inside a chunk unknown.
- **±2 s** = YouTube caption starts, for a file not on disk.
- The memorial words file maps onto the 4K memorial file at **+8000 s** (±0.5 s, three anchors, STORIES-siblings.md § 1).

## The HD verdict, all 13 stories

| Story # (STORIES-FINAL) | Sequence | Story | Teller's video | Verdict |
|---|---|---|---|---|
| 2 | S2 | Bubbles | KIIS 2026, official, 1080p; Prince ~420-450 px face, crisp at 1:1 | **PROPER HD.** KIIS + DTLA bugs in the corners; host cutaways in his answers |
| 3 | S3 | Giraffe | KIIS (as #2) | **PROPER HD** |
| 4 | S4 | Toy stores | KIIS (as #2) | **PROPER HD.** Host cutaways at 1440 and 1446, inside his answer |
| 6 | S6 | "I Love You, Paris" | Zane Lowe 2026, official, 1080p; Paris ~325-357 px, crisp; on camera in every row | **PROPER HD, the cleanest of all** |
| 12 | S5 (rows 1-2) | Disneyland disguise | Paris first interview, 1080p file (0.95 Mbps); Paris ~430-470 px, crisp at 1:1; on camera in every row | **PROPER HD.** Paris is about 12-14 (you accepted Paris at 14 on frame) |
| 8 | S9 | Allowance | Joe "Exclusive Leak" (NewsOne / TV One), 1080p; Joe ~510-585 px close-up, crisp with grain | **PROPER HD.** NewsOne + "one" bugs; a black "Michael's Early Generosity" card at ~550-556, so the story starts ~557. The other two Joe tellings are **not** HD: "My Son" is an ITV2 SD interview inside a 1080p compilation, and Take Two is an AI upscale (waxy skin) |
| 1 | S1 | Candy machine | Kimmel, official, **720p is YouTube's top quality**, not on disk (needs a download: your OK) | **HD AT THE 720p FLOOR.** Its second video (Today, 1080p, Jaafar ~350 px) is proper HD, but during the candy line the show cuts to a Michael/Jaafar photo (101-109 s) |
| 10 | S10 | Tyson pigeons | Hotboxin 2023, official, 1080p but 1.09 Mbps; Prince ~435-455 px | **HD WITH A BURN-IN.** TYSONPRO.COM bar on every frame, plus a "HOTBOXIN' PODCAST" watermark at chest height. You accepted both at 226 % in the Skin Short. Tyson cutaways at 2574 and 2580 |
| 11 | S11 | Brando | Hotboxin (as #10) | **HD WITH A BURN-IN + A WIDE.** The key line ("the godfather was my godfather", 3606-3612) is a wide three-shot with Prince tiny |
| 7 | S7 | Washer | GGN 2014, official, 1080p; Jermaine **~140-165 px** in the wide two-shot the whole span | **HD FILE, SMALL FACE.** About 6x to frame him like the Skin Short; past every precedent. A ticker runs at the bottom |
| 13 | S8 | Oatmeal bongos | GGN (as #7); Jermaine ~265-286 px in the medium shots, ~145 in the wides | **HD FILE, MIXED.** Medium shots at 393-397 and 419-423; wides elsewhere; Snoop close-up at 431-433 |
| 5 | S5 (rows 4-7) | Marlon's disguise | 2009 memorial, CBS broadcast, 1080p60 fan "4K" file; Marlon ~410-465 px in close-up, decent at 1:1 | **HD-ISH BROADCAST, THREE PROBLEMS.** (a) The CBS "Farewell" banner on every frame; (b) a weather crawl from ~9341, on the last line; (c) for the first ~21 s of the story (9286-~9306) the feed is on WIDE shots of the family with **Michael's children on stage** (2009, minors), and Marlon is on camera only from ~9307 (`proof/rows/marlon_9307-9311.jpg`) |
| 9 | none | Janet, homeless | CNN 2011, a 1080p60 fan upload; soft and waxy at 1:1 | **NOT PROPER HD** (an upscale). No sequence |

**Second tellings that were checked and FAIL as HD:**
- **Katherine's washer:** the 2010 file is 636x360 SD. The "HD" copy `Z61Jno1CuTo` ("Katherine Jackson: Michael Was Born With Rhythm") was opened in Chrome, muted, paused at 0, 13 and 30 s, then closed. It's a fan Short by MJ Classified, served at 720x1280. It opens on title cards and a baby photo of Michael. At 30 s Katherine is on camera in a tight vertical crop of a 16:9 interview, but with smoothed skin, burned-in captions and the MJ Classified watermark. **It fails as a clean source.** **Open lead:** its description says the full interview was "filmed inside the Jackson family home in Gary, Indiana" and links it from their bio. An HD original of that interview would give the washer story its second teller and pass rule 1. Not searched: today's 10 API searches are used.
- **Joe:** "My Son" is ITV2 SD; Take Two is an AI upscale.
- **Michael, Private Home Movies 2003:** a 960x720 file of a 2003 TV special. AW's Speed+MJ and Thriller Shorts used it before (HUB.md lines 757 and 684). It is listed below as an option only, for you to rule on.

## SOP rule 1 (2+ source videos) per sequence
- **Passes:**
  - S1 Candy (Kimmel + Today). **Caveat:** Jaafar is on camera for only ~2 s of the 7.5 s Today row; the rest is the show's photo.
  - S2 Bubbles (KIIS + Hotboxin). **Caveat:** the Hotboxin row is ~6 s, the co-host is on screen at 128 and 130.5, so Prince is on camera for only ~1.4 s of it, with the TYSONPRO bar + watermark.
  - S3 Giraffe (KIIS + Hotboxin). **Caveat:** two different giraffes (Hayvenhurst, Neverland); the Hotboxin row carries the bar + watermark.
  - S5 Disguise (Paris + Marlon). **Caveat:** Marlon is off camera for his first ~21 s (wides with Michael's kids). The on-camera-only cut (below) avoids that.
- **One sitting (fails rule 1 as it stands):** S4 Toys, S6 Paris tape, S7 Washer, S8 Oatmeal, S10 Pigeons, S11 Brando.
- **Only with an SD second telling:** S9 Joe.

---

## S1. "Uncle Michael's WHOLE Candy Machine" (35 chars)
**Premise:** Michael told his little nephew he could take the whole candy machine, and he did.

**Video:**
- Kimmel `https://www.youtube.com/watch?v=vYPDIJUF42M`: 720p, not on disk.
- Today (Jenna & Sheinelle) `https://www.youtube.com/watch?v=rMaeRE55OQg`, 1080p, on disk at `E:\Bullshit Folder\Jaafar Jackson on Auditioning for 'Michael,' Family Reactions, More.mp4`. The same 377.37 s video was used in "Brother Saw Him AGAIN" (`projects/mj-family-saw-him-again`), but only its ~317 s grandmother line; the candy line (95-111 s) was not used.

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 HOOK | Jaafar | Kimmel ~9:31-9:58 (±2 s) | "And I remember my uncle Michael coming out of the doorway to come in to sit down to have breakfast, and I was saying, 'Can I have candy? ... Is there anybody I can get some candy?' And he said, 'Oh, of course you can, you could take the whole candy machine.'" [captions' stammers cut where clean: "uh", "I I", "And and", "of course of of course", "the whole the whole"] |
| 2 | Jaafar | Today 103.30-110.84 (word) | "We'd have wonderful times at Neverland and just playing hide and go seek, eating as much candy, going on rides, watching movies. It was all fun." **Picture:** the show's Michael/Jaafar photo split until ~109, Jaafar on camera from ~109. Our b-roll covers it |
| 3 END | Jaafar | Kimmel ~9:58-10:03 (±2 s) | [HOST, cut by default: "So you took the whole candy ..."] "It's like, it's big. So I actually took the whole candy machine home." |

- ~40 s.
- Optional button: HOST (Colman Domingo) "That's a good uncle." It's the host's voice, so it's off by default.
- Outside proof: 30.9M / 8.15M / 7.47M copies; IG 59.3k likes (STORIES-FINAL #1).

## S2. "Michael STILL Feeds His Chimp" (29 chars)
**Premise:** 17 years after his death, Michael's estate still pays for Bubbles' food.

**Video:**
- KIIS `https://www.youtube.com/watch?v=6mbkmGadUsk`: on disk, 1080p.
- Hotboxin `https://www.youtube.com/watch?v=6gYAosbGAgs`: on disk, 1080p.

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 HOOK | HOST, then Prince | KIIS ~653.5-657.1 + 657.1-~659.5 (chunk) | HOST: "Is Bubbles still alive in a retreat somewhere?" PRINCE: "Yes. He's at the Great Ape sanctuary, I believe in Florida." (the host is on screen for the question) |
| 2 | Hotboxin co-host, then Prince | Hotboxin 127.36-131.55 + 131.77-133.19 (word) | HOST: "Your dad really loved monkeys, huh? What was the monkey thing? What was that about?" PRINCE: "He loved animals as a kid." **2nd video (rule 1).** TYSONPRO bar |
| 3 OPTIONAL | HOST, then Prince | KIIS 630.4-~653 (chunk) | HOST: "Did you see Jafar went to visit Bubbles, but it was an AI photo?" [CUT HOST: "So nobody really verifies these things, right?"] PRINCE: "I did see that. I wasn't even going to bring that up, but that is not true. That is not true. [...] Jafar went to go see Bubbles. He would have told me that if he did. But then you zoom in and [...] his face looks a little off. It's not my cousin." (host cutaway at 640, inside Prince's line; [...] = garbled ASR) |
| 4 END | Prince | KIIS ~659.5-669.3 (chunk) | "My father's estate still pays for his food. I am told he likes it in a backpack. I'm not sure why, but I've been told he likes to have his food given to him in a backpack." |

- ~25 s; ~45 s with row 3.
- **Row 1 doesn't name Michael, so Hook B is the safer open:** row 4's first sentence ("My father's estate still pays for his food."), then rows 1, 2 and the backpack line.
- Never show the AI photo as real. Show it only labelled as the fake.
- Proof: the fake-photo Short 6,785,767; "what happened to Bubbles" 11,654,143.

## S3. "Michael's Giraffe Was Actually REAL" (35 chars)
**Premise:** the family "tall tale" of a giraffe at the Jackson house was true.

**Video:** both on disk.
- KIIS `https://www.youtube.com/watch?v=6mbkmGadUsk`, 1080p.
- Hotboxin `https://www.youtube.com/watch?v=6gYAosbGAgs`, 1080p, TYSONPRO bar + watermark.

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 HOOK | HOST, then Prince | KIIS 342.6-354.0 (chunk) | HOST: "Any Michael stories in the movie that you didn't know?" PRINCE: "I had always heard that there was a giraffe at Havenhurst, but I thought it was a joke, you know, like where are you going to fit the giraffe? It's such a big animal." |
| 2 | Prince (speaker unconfirmed: no labels; Prince is on camera, in profile) | Hotboxin 4138.32-4144.73 (word) | "Like the elephants and the giraffes would just be going on walks. You may wake up one day and there's a giraffe or an elephant there." **2nd video.** This is **Neverland**, not Hayvenhurst; the caption must name the place. TYSONPRO bar + watermark |
| 3 | Prince | KIIS 354.0-372.6 (chunk) | "And during the research phase of the development, we were pulling a lot of photos and everything like this and going through archives. And there was an old photo of a giraffe there at Havenhurst. And that, you know, my grandma told me this, my uncles told me this, and my cousins, I was like, you know, all right, that's a tall tale we just tell in the family." |
| 4 END | Prince | KIIS 372.6-375.1 (chunk) | "No, there's a photo of it. There was actually a giraffe there." |

- ~39 s.
- **Weakest of the 11:** Michael does nothing in it, and the hook names Michael only in the host's question.

## S4. "Michael Shut Down Toy Stores" (28 chars)
**Premise:** Michael closed whole toy stores, with the windows taped over, for his three kids, and his son still does it today.

**Video:** KIIS `https://www.youtube.com/watch?v=6mbkmGadUsk`, on disk, 1080p.

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 HOOK | HOST, then Prince | KIIS 1432.0-1450.5 (chunk) | HOST: "Give me the most Michael or unbelievable moment you did with your dad." PRINCE: "I look back on it now, and it's shutting down toy stores. I think that's just insane. That's crazy. It's really, and for like three of us, for me that was normal growing up, but looking back and seeing it now is, and I always remember they would cardboard or tape up the windows so he could have privacy in there." (host cutaways at 1440 and 1446) |
| 2 | HOST, then Prince | 1450.5-1464.5 (chunk) | HOST: "Did you get it as a kid what they were doing or did you really, did it hit you?" PRINCE: "I understand it more now, like it was explained to me as a kid and why they were doing these things, but after seeing it kind of a third person point of view and why he had to do things like that," |
| 3 END | Prince | 1464.5-1479.7 (chunk) | "and us also having the benefit of hosting our toy store takeover a couple times with the Heal Los Angeles Foundation. It's not an easy thing to do to shut down the toy store, but it really is, it's one of those MJ things." |

- ~47 s.
- **Rule 1: one sitting.** Michael's own "he had them close the whole shopping mall" (Private Home Movies 1333-1351) is already in the delivered Speed+MJ cut (HUB.md lines 757 and 865).
- Toys was a NO PICK on 11 Dec for weak subject numbers. The animated version has 1,979,821.

## S5. "Michael's Disguise Didn't Fool Marlon" (37 chars)
**Premise:** Michael was happiest in disguise, but his brother saw through it in one look.

**Video:**
- Paris first interview, `https://www.youtube.com/watch?v=9Cnw4Hn6KL0` (the ID of the on-disk source folder; not re-opened today), on disk at `projects/mj-the-dad-he-never-had/sources/9Cnw4Hn6KL0/9Cnw4Hn6KL0.mp4`, 1080p.
- Memorial, `E:\Bullshit Folder\Henry\Michael Jackson Memorial Service 1958-2009 (4K).mp4`.
- The memorial's YouTube copy `https://www.youtube.com/watch?v=ppqFIagmkH8` is the same CBS feed (a fan "4K" upload). No crawl-free HD feed has been found.

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 HOOK (names "your dad", not Michael) | INTERVIEWER, then Paris (~12-14) | Paris first interview 502.4-518.6 (chunk) | INTERVIEWER: "What do you think was the happiest, your dad?" PARIS: "I would probably say he was happiest when he was like in disguise and he could, like we went to Disneyland several times and he would be in disguise and he could just act like normal." |
| 2 OPTIONAL | Paris | 518.6-522.7 (chunk) | "There would be no one like bothering him or like asking him." |
| 3 OPTIONAL (your ruling) | Michael | Private Home Movies 1314.64-1325.42 (word), `E:\Bullshit Folder\Henry\Michael Jackson - Private Home Movies (Full Version).mp4`, 960x720 | "That's why I love disguises so much. I could sit on a bench at Disneyland and see what people really do and talk about. But when they see it's Michael Jackson, they change." Michael is full-frame only to ~1317; after that the special's own collage, with Michael small in a corner. Not in the Speed+MJ cut: that cut stops at ~1314 just before this line (its BUILD-BRIEF beat 4) and resumes at 1333 (beat 6, the mall line). It was also not found in the other Speed job folders |
| 4 | Marlon | memorial words 1285.93-1297.37 → 4K file ~9285.9-9297.4 (word) | "I also, Michael, remember a time when I went into the record store, and there was this man purchasing a lot of CDs, and he would go and grab another batch of CDs." **Picture: wide shots with Michael's children on stage. Cover with b-roll; never show them** |
| 5 | Marlon | 1299.31-1313.70 → ~9299.3-9313.7 (word) | "He was an older gentleman. He had short afro, but crooked teeth, and his clothes were rumpled. I walked up behind him and said, Michael, what are you doing in this store?" (very wide stage shots to ~9306, Marlon on camera from ~9307) |
| 6 | Marlon | 1316.92-1335.26 → ~9316.9-9335.3 (word) | "He turned to me and said, Marlon, how did you know it was me? I told him, you're my brother. I can spot you anywhere, regardless of your makeup. I know your walk, I know your body language, and those shoes did not help." (Marlon close-up, banner) |
| 7 END | Marlon | 1337.50-1348.37 → ~9337.5-9348.4 (word) | "Michael wore the same shoes wherever we went. But I guess that was his way of trying to experience what we take for granted." **The weather crawl starts ~9341, so a punch-in is needed (Found Out used 300 %)** |

- **Length:** rows 1 and 4-7 run ~71 s as recorded (rows 2-3 not counted). Their speech alone is ~59 s, so ~60 s with the memorial's pauses tightened, or ~57 s with "and he would go and grab another batch of CDs" / "He was an older gentleman." cut.
- **On-camera-only cut (~41 s), the one that clears rule 3:** row 1, then Marlon from 1309.12 ("I walked up behind him and said, Michael, what are you doing in this store?"), then rows 6-7. Paris's line carries the disguise; Marlon is on camera for every word. It loses the afro and crooked-teeth description, and the record-store setup; that join (a Disneyland line into "I walked up behind him") is **not read through yet**. If it doesn't hold, keep row 4's "I went into the record store" under b-roll.
- **Hook B:** open on row 6's "Marlon, how did you know it was me?"
- **Same premise as our posted Akon disguise Short (504,860),** with new tellers. Marlon's version has 1,739,110 outside.
- **Split option:** Marlon alone (rows 4-7) or Paris alone (rows 1-2) are each one sitting, so they fail rule 1.
- **Posted neighbours:** our "How Michael Jackson's Family Found Out He Was Gone" (599,060) uses the same speech from 1350.8, 2.4 s after this END, so the disguise lines themselves are not in it. "Last Time The Siblings Spoke To Michael Jackson" (128,409) is tagged Marlon and its words are not on file, so whether it used this story is **unchecked**.
- Nothing censorable in these rows. The run-in before row 4 (ASR "wash the three stooges") is not used.

## S6. "Michael's 'I Love You' Tape" (27 chars)
**Premise:** on a home video, Michael tells little Paris "I love you" and she goes straight back to her cartoons.

**Video:** Zane Lowe `https://www.youtube.com/watch?v=jtFZfXDODnA`, on disk, 1080p.

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 HOOK | Paris | ZL ~747.9-753.22 (word) | "Me and my older brother were sitting on the bed. We were watching TV. My dad comes over." (in at "me and my older brother"; the run-in "And that was one of the things where just" is cut) |
| 2 | Paris | 754.68-769.20 (word) | "And I'm just like, in my own world, distracted by the tube. We rarely got to watch TV. It was probably a weekend where we were given one or two hours to watch it. And so I was very sucked in. It was cartoons, probably Transformers or something." |
| 3 | Paris | 771.73-781.37 (word) | "Yeah, he's just like, I love you, Paris. I love you, Paris. I look over and I'm like, I love you. Immediately, you know, go back to my show." |
| 4 | Paris | 781.51-787.38 (word) | "And, of course, there's that, like, you dumb little girl. That's a very special moment." |
| 5 END | [HOST, optional: "You're so distracted by the TV."] Paris | 789.58-792.78 (word) | "And I think we take certain things for granted when we're little." |

- ~40 s.
- **Hook B:** cold open on row 3's "he's just like, I love you, Paris. I love you, Paris."
- **Rule 1: one sitting.** Michael's real voice from the tape is inside her song "the breeze" (music rights). Whether an official HD video shows the tape picture is unchecked.
- History: you cut "the camcorder" from the BANNED sheet yourself; it was never posted.

## S7. "Baby Michael Danced To THIS" (27 chars)
**Premise:** before he could talk, baby Michael danced in perfect time to the family's rattling washing machine.

**Video:** GGN `https://www.youtube.com/watch?v=NOUJ2LxWV70`, on disk, 1080p. **Picture:** a wide two-shot for the whole span, Jermaine's face ~140-165 px (about 6x to frame him like the Skin Short, past every precedent), with a ticker.

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 OPTIONAL setup (default OFF: if used, it opens the Short and the cold open is lost) | Jermaine [+ Snoop] | GGN 161.59-176.71 (word) | "And we had a washing machine that we would pull out in the middle of the floor. And this washing machine would make this noise. It's kind of one of those kinds that have the rollers where you stick your finger in there and you get smashed up." [SNOOP: "Yeah, that's that old school."] |
| 2 HOOK | Jermaine | 177.03-185.85 (word) | "And Michael used to stand by the washing machine, and it made this kind of beat. And he was in his diaper, sucking his bottle, and he was just shaking to the beat of the washing machine." |
| 3 END | Jermaine | 186.19-188.66 (word) | "My mother used to watch [him; ASR "me"]. She'd say, he's got rhythm." |

- ~12 s; ~27 s with the setup.
- **Too short alone, and one sitting.** Katherine's tellings fail as HD (above).
- **Merge option:** S7 + S8 as one Short, "Michael before the Jackson 5" (~40 s). It's still one sitting.

## S8. "Grandma Said 'Let Him Sing'" (27 chars)
**Premise:** too young for the group, little Michael drummed on oatmeal boxes until his grandmother said "let him sing".

**Video:** GGN `https://www.youtube.com/watch?v=NOUJ2LxWV70`, on disk, 1080p. **Picture:** mixed: Jermaine ~265-286 px in the medium shots, ~145 px in the wides; ticker.

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 HOOK | Jermaine | GGN 392.14-396.29 (word) | "And so Michael was just wanting to be in the group, and we said, you're too young." (medium shot) |
| 2 | Jermaine | 415.9 (estimated in-point at "He was") - 429.07 (word file) | "He was playing bongos first on the Quaker oak boxes, oatmeal boxes. He had the two round boxes, and he had a pencil stuck between them, and he was [beating; ASR "reading"] the bongos while we were singing." (wide at 416, medium 419-423 with GGN's "KING OF THE BONGOS" photo graphic, wide 425-428) |
| 3 OPTIONAL | Jermaine OR Snoop (unconfirmed: Snoop is on screen at 431-433) | 429.61-433.65 (word) | "Like, I'm going to be in the group. Y'all not leaving me out of this [sh*t: BEEP]. I'm going to be in the group." |
| 4 END | Jermaine [+ Snoop] | 396.31-402.23 (word) | "All of a sudden, my mother's mother said, let him in the group. Let him sing." [SNOOP: "Your grandma said that?"] "Yeah, let him sing." **Stops before 402.65, "We put him in the group, and it was over": that line is POSTED in JEALOUS** |

- ~24 s; ~28 s with row 3.
- **One sitting.** Partly posted: JEALOUS used the line right after the end.

## S9. "Michael Gave Away His Allowance" (31 chars)
**Premise:** as a boy, Michael spent his money on candy for the neighbourhood kids and laughed while they ate it.

**Video:** Joe "Exclusive Leak", `E:\Bullshit Folder\Henry\EXCLUSIVE LEAK- Joe Jackson's FULL Interview.mp4`, 1080p. The outlet is NewsOne / TV One (bugs); the year is not identified. **No YouTube link found: a rule 7 gap.**

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 HOOK | Joe | Leak ~557-574.4 (chunk; in-point after the black title card ~550-556) | "I've seen Michael when he was younger, during the Apollo days, he'd make his little money and all that stuff and he'd come back to the area where he lives at close to 2300 Jackson Street." |
| 2 | Joe | 574.4-587.9 (chunk) | "And he'd go [buy; ASR "by"] a lot of candy. And they have all those kids in the neighborhood sitting around in a circle, like, in the middle of the circle, all this candy he was bought, and they'd be reaching out to see the candy." |
| 3 END | Joe | 587.9-590.3 (chunk) | "He would just laugh and having a good time with it." |
| 4 OPTIONAL (SD) | Joe | "My Son" doc 583.5-607.8, an ITV2 SD interview (Joe on camera ~594; archive of young Michael around it) | "When I was getting his allowance, he'd have these kids sitting around feeding them, you know. He loved to help. Now, he can't say no. Anybody want something from him? He would give it to them and cry later about it, but he let them have it." |

- ~33 s. With row 4 as the end, ~45 s: it's the best payoff line, but it fails your HD rule.
- **Rule 1:** passes only with the SD row.
- Six Joe Shorts are already up; this moment is new.

## S10. "What Michael Said About Tyson" (29 chars)
**Premise:** Michael told his son that Mike Tyson was a scary joker but the kindest man alive, because of his pigeons.

**Video:** Hotboxin `https://www.youtube.com/watch?v=6gYAosbGAgs`, on disk, 1080p, TYSONPRO bar + watermark.

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 HOOK | Prince | Hotboxin 2570.85-2578.27 (word) | "My dad used to talk about you, and he would say, he said that you are, I knew two things about you: you were a scary joker" (ASR "talk talk" stammer cut) |
| 2 | Prince | 2578.33-2589.38 (word) | "he used to call people jokers, yeah, not in a bad way, but just like, you know, he's a joker, but also the kindest human being, because he always used to talk about your pigeons." |
| 3 END (default) | Prince | 2589.42-2593.39 (word) | "And I think he felt a similar, like, kinship in that, because he had the rats and you had the pigeons." |
| 4 OPTIONAL button (becomes the end if used) | Tyson (likely; no speaker labels; Tyson on screen at 2598) | 2597.57-2600.85 (word) | "Hey, that is just my life. I just got some new birds." |

- ~23 s; ~26 s with the button.
- Tyson cutaways at 2574 and 2580, the co-host at 2583.
- **One sitting.** "I think his first pets were two rats" (133.43-135.27) is in the same video.

## S11. "The Godfather Was His Godfather" (31 chars)
**Premise:** Marlon Brando was Prince's godfather, and in his last years Michael bought him an oxygen tank.

**Video:** Hotboxin `https://www.youtube.com/watch?v=6gYAosbGAgs`, on disk, 1080p, TYSONPRO bar + watermark.

| # | Speaker | Source + time | Words |
|---|---|---|---|
| 1 HOOK | Prince | Hotboxin 3602.28-3611.84 (word) | "So I believe Macaulay Culkin is my sister's godfather. Marlon Brando was my godfather. So the godfather was my godfather. Pretty crazy." **Picture: WIDE three-shot at 3606-3612, Prince tiny, on the key line** |
| 2 END | Tyson (likely; on screen at 3619.5), then Prince | 3618.87-3628.98 (word) | TYSON: "Did you hang around him?" PRINCE: "I did. When he was older, he used to come over to Neverland a lot. My dad bought him an oxygen tank. He couldn't go out nowhere either. They'd mob him." (Prince on camera 3622-3628) |

- ~20 s.
- **One sitting.** The hook doesn't name Michael ("my dad" comes in row 2). It was killed as "trivia" on 17 Nov; only the oxygen tank is new.

---

## Checked against posted Shorts
- Hotboxin rows (127-135, 2570-2601, 3594-3629, 4136-4145) don't overlap the Skin Short, which cut Hotboxin 429-511 only (`projects/mj-skin-son-tyson/edl.json`).
- Today candy row: not used (see S1). Memorial disguise lines: not in Found Out (see S5); "Last Time The Siblings Spoke" is unchecked.
- GGN: the line after S8's END is in JEALOUS (marked).

## Openings on the interviewer
S2 (Hook A), S3, S4 and S5 open on the interviewer's question; in S3 and S4 the interviewer is on screen for it too. Each can cold-open on the teller's first line instead, with the question as a caption.

## What was not done
- No line has been heard. The garbles are marked in brackets.
- A Colman Domingo cast interview on disk (`michael_cast_interview`) was checked for the candy story: it has no candy line. No need to re-check it.
- The KIIS, Paris first interview and Joe spans are chunk times; Kimmel is ±2 s. A word pass runs on whichever story is picked, not on all 11.
- No new YouTube searches. Two YouTube page loads of `Z61Jno1CuTo` (muted, paused, closed), and no Instagram loads in this pass.
- No calibration score on these 11. The cells are in STORIES-FINAL and CALIBRATION.md.
