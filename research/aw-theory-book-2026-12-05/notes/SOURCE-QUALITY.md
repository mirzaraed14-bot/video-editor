# SOURCE-QUALITY: Private Home Movies (PHM) and ITN Diana clip

Made 2026-12-05 by a mechanical pass. Every number below came from an ffmpeg or ffprobe command run in this session. No audio or video was played. Nothing was downloaded. The sources were not changed.

PHM = `E:/Bullshit Folder/Henry/Michael Jackson - Private Home Movies (Full Version).mp4`
ITN = `research/aw-mj-2026-11-17/pass2/dl/6B7cvRRMKF4/6B7cvRRMKF4.mp4`

## 1. ffprobe table

| | PHM | ITN |
|---|---|---|
| Container | mov,mp4 (MP4) | mov,mp4 (MP4) |
| Video codec | h264, yuv420p, progressive | h264, yuv420p, progressive |
| Frame size | 1440 x 1080 | 1920 x 1080 |
| Display aspect ratio | 4:3 (pixel aspect 1:1) | 16:9 (pixel aspect 1:1) |
| Real picture area | full frame, no bars (cropdetect 1440x1080 at x=0) | 1430 x 1080 at x=244, so 4:3 picture with black pillarbox bars left and right (cropdetect) |
| Frame rate | 25 fps | 25 fps |
| Video bitrate | 2,668,394 bit/s (2.67 Mbit/s) | 3,930,930 bit/s (3.93 Mbit/s) |
| Audio | AAC, 2 ch, 44100 Hz, 128 kbit/s | AAC, 2 ch, 44100 Hz, 128 kbit/s |
| Duration | 4666.468 s | 278.802 s |
| Overall bitrate | 2.80 Mbit/s | 4.06 Mbit/s |

Note: the ITN file is 1080p only by container. The picture inside is about 1430 px wide and is soft SD-tape quality.

## 2. Files made

Folder: `research/aw-theory-book-2026-12-05/`
- Timestamp burn-in worked (this ffmpeg has drawtext). Each tile shows its source time as h:mm:ss. A tile reading 00:21:30 = PHM 1290 s.
- `proof/phm_A_1290_1500_2s_01.jpg` (tiles 1290-1360), `_02.jpg` (1362-1432), `_03.jpg` (1434-1498). 2 s step.
- `proof/phm_B_3012_3140_2s_01.jpg` (3012-3082), `_02.jpg` (3084-3138). 2 s step.
- `proof/itn_C_0_279_3s_01.jpg` (0-105 s), `_02.jpg` (108-213 s), `_03.jpg` (216-276 s). 3 s step.
- Full-size single frames, 1:1, no scaling (JPEG q2): `proof/full_phm_<sec>.jpg` for 1300, 1340, 1356, 1375, 1390, 1420, 1440, 1458, 1475, 1486, 3020, 3040, 3070, 3080, 3090, 3100, 3110, 3125; `proof/full_itn_<sec>.jpg` for 30, 110, 130, 150, 170, 200.
- `notes/audio_windows.txt` (raw audio numbers), `notes/asr_extract.txt` (the ASR copy below). The silence checks printed nothing at -35 dB, so no file was kept for them.

Tile 1:1 check: I looked at every contact sheet and every full frame listed above. A 2 s step can miss short captions or one-off frames.

## 3. Shot log, span A: PHM 1290-1500 s (supermarket story)

Burned-in items are marked BURNED. "Crop" = would a centre 9:16 crop (full height, 607 px wide, x 416 to 1023 of the 1440 frame) keep the subject.

| Time (s) | a. On screen | b. Burned in | c. Under-18 | d. Quality / 9:16 crop | e. Brands |
|---|---|---|---|---|---|
| 1290 | Dark night exterior, yellow-green tint, a person at right raising something to the face (unsure what) | none seen | none seen | very soft, dark | none |
| 1292-1294 | Title card "MICHAEL GOES SHOPPING / HOME MOVIES", moving collage of squares and stills | BURNED: on-screen title card, whole frame | none | graphic, text spans the whole frame width; centre crop cuts the words ("SHOPPING" overflows the frame at 1294) | none |
| 1296-1306 | Michael in a red theatre seat, black jacket, talking to camera, hands together at 1300 | none | none | sharp, clean, no combs. Head sits about x 560-960 so a centre crop keeps the whole head and hands; shoulders and jacket sides are cut | none |
| 1308 | Home-video: man in black hat and pink shirt in a mall, back of a person at right edge | none | none | soft | a sign, unreadable |
| 1310 | Crowd of young people leaning on a yellow railing in a mall food court, cheering | none | looks like several teenagers and possibly younger children in the crowd (1310) | very soft, yellow cast | sign "EXPRESS" with a pizza-slice logo, bottom right (1310) |
| 1312 | Checkout area, man in black hat at a counter, a man in red top, a man in green top | none | none | very soft | none readable |
| 1314 | Interview shot again | none | none | sharp | none |
| 1316-1320 | Archive clip of a person being made up with a bald prosthetic head (hands applying make-up) | BURNED: collage layout, clip is in a window with coloured squares; a small interview thumbnail sits bottom right | none | clip window is about 2/3 of frame, left side. Soft. A centre crop cuts the window edges and the thumbnail | none |
| 1322-1324 | Archive: crowd on a street, a person in a Minnie Mouse costume at 1322, a wide street crowd at 1324 | same collage layout | looks like a mixed crowd, children possible (unsure) | very soft | none readable |
| 1326-1332 | Archive: close shots of cheering young people reaching at the camera | same collage layout | looks like several teenagers (1326-1332) | very soft, motion smear | none |
| 1334-1336 | Supermarket, wide aisle, a person in black with long dark hair pushing a cart, seen from behind; staff in white at the far end | BURNED: "2003" in white, bottom, about 35-60 percent across the frame (inside a centre crop) | none | soft and painterly; shelves smeared into blocks at 1:1 (full_phm_1340). Subject is centred, a centre crop keeps him | wall sign letters "EATS" (a meats sign, partial), a Union Jack flag, price tag "2.18" (1340) |
| 1338-1342 | Same aisle, person with cart moving away from camera | "2003" gone by 1338 | none | soft | none |
| 1344-1350 | Interview shot | none | none | sharp | none |
| 1352-1360 | Aisle, person in black (cap) pushing cart, a man in a white shirt and grey trousers at the shelf | none | none | soft, blocky shelves (full_phm_1356). Both men are near the centre, crop keeps most | none readable |
| 1362-1366 | Same, man in white shirt, person bending to shelf | none | none | soft | none readable |
| 1368-1376 | Person in white cap, dark glasses, red shirt, black coat facing camera; checkout lanes behind; at 1376 back view of the person, cap | none | none | soft; 1375 frame shows blocks and smear on the shelves. Subject centred, kept by crop | none readable |
| 1378-1380 | Shelves blur (fast pan), then a man in a white shirt and shorts photographing in the aisle | none | none | very soft, motion blur | none |
| 1382-1386 | Person in cap, dark glasses, red shirt, wearing a yellow rubber glove, reaching toward camera | none | none | soft; face fills a lot of frame, kept by crop | a sign with price ".99" at 1386 |
| 1388-1392 | Fast pan, then back of the person near a newsstand and a "7" sign, balloon at right | none | none | very soft, dark, heavy smear (full_phm_1375 is the same kind of look) | magazine rack, covers partly readable ("Country"-like title, "KATH"-like word, unsure); a US flag |
| 1394-1396 | Smiling face in cap and glasses, yellow glove waving | none | none | soft, motion blur | none |
| 1398-1406 | Wide aisle, person far away with cart; cart rolling alone at 1400-1404 | none | none | soft; subject is small, a crop shows the aisle, the person is tiny | shelves of jars, none readable |
| 1410-1414 | Close: hand on oranges at produce, magazines, a US flag at 1414 | none | none | soft | oranges, bananas; magazines unreadable |
| 1416-1420 | Person in cap and glasses at left, person in teal smock with long blonde wig and brown hat at right, cans on shelves | none | none | soft, painterly. Two people are 300+ px apart, a centre crop (x 416-1023) cuts the left person almost out (full_phm_1390) | cans, unreadable |
| 1422 | Blonde woman smiling, talking | none | none | soft | none |
| 1424-1426 | Person in cap holds a magazine, a woman's face on the cover | none | none | soft | LIFE magazine, readable on the cover (1426) |
| 1428 | Person at cart, teal-smock person behind | BURNED: subtitle "That's what I'm talking about..." bottom centre | none | soft | none |
| 1430-1450 | Mix of fast pans along juice shelves, person in cap bending to cart, leaning to camera; close face at 1452 | none | none | very soft in motion; 1440 is heavy horizontal smear (full_phm_1440) | none readable |
| 1452-1462 | Person in cap and glasses with a flyer, hand out, juice and sauce shelves; teal smock at right edge | none | none | soft but readable; subject at x 260-700, kept by crop; right-edge person cut (full_phm_1458) | juice and sauce bottles. A label like "V8" appears on many (unsure). Another blue label begins "LARG..." (unsure). Others unreadable |
| 1464-1478 | Person in white cap walking up a bread aisle, hand to face; shopping cart; a man in a white shirt with a camera far back | none | none | soft, blocky (full_phm_1475). Subject centred | bread packs, unreadable; ceiling camera dome |
| 1478-1486 | Freezer doors, person in cap with a paper-like object on his head, a young man with curly hair in a white uniform laughing, a woman's arm raising something above the cap | none | the young man looks like a teenager or young adult (unsure, 1478-1490) | soft, faces clear (full_phm_1486). Michael at x 440-1000, the young man at x 940-1200 is half cut by a crop | none readable (a "..OD" sign at top right) |
| 1488-1490 | Same freezer shot, Michael laughing, a bag in hand | none | same young man, unsure of age | soft | none |
| 1492 | Michael in cap, laughing, a hand at the cap | none | none | soft | none |
| 1494-1496 | Group of four: Michael in cap in the middle with three young men in white shirts or aprons, arms round shoulders; a white flash dissolve at 1496 | none | the three young men look like teenagers or young adults (unsure) | soft, white flash at 1496 | none readable |
| 1498 | Same group, posed | none | same | soft | none |

Other checks for span A: no channel bug or logo seen at any sampled time. No lower thirds seen. No pillarbox or letterbox (the frame is 4:3 full). No interlace combs seen at 1:1. No compression blocks like standard JPEG tiles; instead the supermarket footage looks heavily smoothed, as if it was cleaned or upscaled: shelves turn into smeared blocks and faces look waxy in 1340, 1375, 1440 and 1475 (unsure of the cause).

## 4. Shot log, span B: PHM 3012-3140 s (Princess Diana story)

| Time (s) | a. On screen | b. Burned in | c. Under-18 | d. Quality / 9:16 crop | e. Brands |
|---|---|---|---|---|---|
| 3012 | Dark theatre; a small picture of a performer in a white hat and a seated silhouette in a red seat at bottom | none | none | very dark | none |
| 3014 | Abstract blue striped panels | graphic | none | clean graphic | none |
| 3016-3018 | Title card "THE PRIVATE PRINCESS / HOME MOVIES", collage | BURNED: on-screen title card | none | title overflows frame width at 3018; centre crop cuts letters | none |
| 3020-3062 | One continuous shot: Michael in the red theatre seat, black jacket, talking. Hands in view at 3048-3052. | none | none | sharp, clean, no combs (full_phm_3020, 3040). Head is centred at about x 650-950, a centre crop keeps the head | none |
| 3064-3070 | Archive: very large stadium crowd, a stage at right with a banner | BURNED in the archive picture (not an overlay): banner "PEPSI ... MICHAEL JACKSON DANGEROUS ... LONDON" | crowd is large; faces are tiny; cannot tell ages (unsure) | soft, noisy, purple cast (full_phm_3070). Banner is at the right edge, a centre crop cuts it off | Pepsi logo and banner text |
| 3072-3074 | Wide archive: a line-up in a hall, people in suits, a woman in yellow | BURNED: "1988" in white, bottom, about 40-58 percent across (inside a centre crop) | none seen | soft, warm | partial Pepsi logo at top left |
| 3076-3082 | Michael in a black studded jacket at a white wall with a Pepsi logo, a table with flowers and a wrapped gift; a woman in a yellow suit (looks like Diana) with a man in grey (looks like Charles) in the group | none | none | soft but clear (full_phm_3080). Michael at x 130-480 and the woman in yellow at x 1150-1390: far apart, a centre crop cuts both | Pepsi logo (large, on the wall) |
| 3084-3098 | Two-shot: Michael left, woman in yellow right, talking; a framed plaque held by Michael | none | none | soft, faces clear (full_phm_3090, 3100). Michael x 200-600, the woman x 840-1290: a centre crop gets one and a half faces | Pepsi logo partial |
| 3100 | Same two-shot | none | none | soft | none |
| 3102 | Interview shot | none | none | sharp | none |
| 3104-3106 | Archive concert: performer with a mic stand in a white shirt at 3104; pink and purple stage flare at 3106 | none | none | very soft, glow | none |
| 3108 | Dark blue shot, a person's legs in water | none | none | dark, smeared (full_phm_3110 is this frame) | none |
| 3110-3112 | Interview shot | none | none | sharp | none |
| 3114-3122 | Archive: seated audience in a stand behind a metal rail, a white board with red letters "MENS" below; a woman in yellow at the lower left | BURNED in the archive picture: red "MENS" board text | looks like a child in a white top clapping at about x 570-690 and a girl in a red and white top at the left edge (3125 frame) (unsure) | soft, dark, grainy (full_phm_3125). A centre crop shows the audience and the board | "MENS" board (full word cut off) |
| 3124-3126 | Same stand, woman in yellow waving; then close of Michael in studded jacket with people at 3126 | none | same | soft | none |
| 3128-3134 | Close: woman in yellow and a man in a grey suit, then back-of-heads | none | none | soft | none |
| 3136-3138 | Interview shot | none | none | sharp | none |

Other checks for span B: no channel bug or logo seen at any sampled time. No lower thirds seen. No pillarbox. No interlace combs seen. The archive is clearly lower quality than the interview. The interview is the only sharp material; the archive hall footage (3072-3100) looks like 1988 video that has been upscaled.

## 5. Shot log, span C: ITN whole file, 0-279 s (3 s step)

| Time (s) | a. On screen | b. Burned in | c. Under-18 | d. Quality / 9:16 crop | e. Brands |
|---|---|---|---|---|---|
| 0-9 | Michael in a black studded jacket at a white wall, close shots, people around him; back of head at 6-9 | ITN logo, top right of the picture (about x 1337-1555, y 112-235 of the 1920 frame); black pillarbox bars | none seen | soft SD tape look but clean. Face is at the middle of the frame, a centre 9:16 crop (x 656-1263) keeps the face and cuts the ITN logo out | Pepsi logo partial at 12 s |
| 12-15 | Wide hall: a line of people along a wall, Michael at the table | ITN logo | none seen | soft; subjects small, crop shows only part of the line | Pepsi logos on the wall |
| 18-24 | Jacket and back shots, a man beside him | ITN logo | none | soft | none |
| 27-39 | Michael facing camera, smiling, talking to men in suits | ITN logo | none | soft, clear face (full_itn_30). Crop keeps the face | none |
| 42-45 | Jacket detail; feet in black trousers, white socks, loafers | ITN logo | none | soft | none |
| 48-60 | Wide: line of people along a wall, a man in a grey suit walking at 51-57 (looks like Charles), handshakes | ITN logo | none | soft; subjects small | Pepsi logos (48) |
| 63-69 | Michael close, then wider with the man in grey | ITN logo (fades slightly at 63) | none | soft | Pepsi logo partial |
| 72-90 | Michael with a gold-trimmed jacket facing the man in grey; ear and hair of the man at 84-90 | ITN logo | none | soft; the two people are 300+ px apart in the wide shots, a crop cuts one | Pepsi logo partial |
| 93-105 | Wide: Michael and the man in grey with a woman in pink | ITN logo | none | soft | Pepsi logo partial |
| 108-114 | Man's back, woman in yellow (looks like Diana) at 114 | ITN logo | none | soft | none |
| 114-138 | Woman in yellow close shots and profiles, Michael to the left in wide shots | ITN logo | none | soft and clean, no combs (full_itn_110, 130, 150). Profile close-ups fit a centre crop | Pepsi logo large at 110 |
| 141-170 | Wide and mid shots of Michael with the woman in yellow, a framed plaque | ITN logo | none | soft | Pepsi logo partial |
| 171 | Close of a cheque held up: "The Princess Trust", "Four hundred and fifty thousand Dollars", "$450000", signed (readable at 171 s, wider at 170) | ITN logo | none | soft, readable | Pepsi logo on the cheque |
| 168-185 | Michael with a man in a striped tie holding the cheque, the man in grey and the woman in yellow beside | ITN logo | none | soft (full_itn_170: Michael at x 400-650, so he would be cut by a centre crop) | Pepsi logos on the wall |
| 186-210 | Close of Michael's face; hands with a jacket and gift; a gold record plaque held up at 216-219 | ITN logo | none seen | soft; one dissolve with a horizontal split band at 200 s (full_itn_200), probably a tape or edit artefact (unsure) | none |
| 222-264 | Michael with the woman in yellow and the man in grey, looking at plaques and a hat; close of the woman at 246; close of Michael talking at 261-264 | ITN logo (faint at 237 and 243) | none | soft | none |
| 270-276 | Dark end card, turntable image, text "Subscribe now" in white at upper left, full 16:9 without pillarbox | BURNED: end card text; no ITN logo | none | clean graphic | none |

ITN problem for a vertical Short: the picture is only about 1430 px wide, so a full-height 9:16 crop is 607 px wide (about 0.56 of 1080 wide). It would be scaled up about 1.78x to fill 1080 x 1920.

## 6. Audio table

Measured from PHM with `-vn` and `-f null -`. Window start = `-ss`, duration = `-t`. ebur128 gives integrated loudness and loudness range. volumedetect gives mean and max.

| PHM window (s) | Integrated (LUFS) | LRA (LU) | Mean (dB) | Max (dB) | Picture at that time (from the shot log) |
|---|---|---|---|---|---|
| 1296.3-1305.9 | -14.8 | 1.9 | -18.3 | -0.6 | interview |
| 1305.9-1314.9 | -14.5 | 1.1 | -17.5 | -0.0 | interview then archive crowd |
| 1333.6-1351.3 | -14.8 | 1.1 | -17.3 | -0.2 | supermarket aisle, then interview |
| 1351.3-1366.9 | -14.9 | 2.9 | -18.0 | -0.1 | supermarket aisle |
| 1397.8-1405.6 | -14.7 | 1.0 | -17.8 | -0.9 | supermarket, far shots |
| 1439.3-1442.1 | -13.4 | 0.0 | -16.6 | -3.1 | fast pan, shelves |
| 1452.9-1461.7 | -13.5 | 0.9 | -16.5 | -2.9 | juice aisle |
| 1478.7-1492.3 | -12.8 | 1.1 | -15.8 | -2.5 | freezer doors, group |
| 3076.2-3087.8 | -13.9 | 1.0 | -15.9 | -0.8 | archive line-up and two-shot |
| 3087.8-3102.8 | -13.8 | 0.8 | -16.2 | -1.4 | two-shot, then interview |
| 3102.8-3120.2 | -13.4 | 2.5 | -17.0 | -1.5 | interview, archive stage, crowd |

Silence check: `silencedetect=noise=-35dB:d=0.3` over span A (1290-1500) and span B (3012-3140): no silence found in either span. I also tried -30 dB and -25 dB (0.3 s min): none in both spans. At -20 dB with 0.5 s minimum: span A none; span B two short dips, 3043.43-3044.00 (0.570 s) and 3138.10-3138.65 (0.548 s) (times = ffmpeg time + 3012). No silence over 0.5 s at -35 dB, so there is no list to give.

What the numbers suggest (a guess from levels, not from listening):
- Windows 1296-1405: low loudness range (1.0 to 1.9 LU, 2.9 in one) and no gap quieter than -25 dB anywhere in span A. A steady level like this is what you get when something runs under the voice all the time, for example room tone, music or crowd. Probably something is under the voice here. Guess.
- Windows 1439-1492: louder by about 1.5 to 2 LUFS than 1296-1405, mean -15.8 to -16.6 dB. The ASR text in this part is short in-store chatter, so store music and crowd noise are probably under it. Guess.
- Windows 3076-3120: also loud (-13.4 to -13.9 LUFS), with no silence at -35 dB. The ASR says the voice is Michael in the interview, but part of this window plays archive pictures. Music or crowd probably under the voice in the archive moments. Guess.
- The ASR line at 1366.9 says "They planned everything right down to the music", which fits store music in the in-store audio. This is from the ASR text, not from listening.
- All windows peak between -0.0 and -3.1 dB, so the source is mastered loud with little headroom. Clean voice-only extraction is not possible from this file with levels alone.

## 7. ASR copy (machine readings, may be wrong)

Source: `projects/mj-showed-his-mother/guide/scan/Michael_Jackson_Private_Home_Movies_Full_Version_mp4.json`. List of {start, end, text}, 1176 segments. Segments with any overlap with the span. Copied as they are. These are machine readings, segment level only, and some lines look wrong against the picture. For example, the line "That's Shannon and my mother backstage at one of my concerts" at 1492-1496 does not match the picture (group photo with young men in white shirts at 1494-1498), and "Where's your card?" probably means "cart". Unsure which are wrong. Gaps in the list (for example 1428.9 to 1433.4) are places with no segment.

```
#### Span A (PHM 1290-1500 s)
[1289.40-1296.30] Michael.
[1296.30-1299.90] I said on one of my interviews,
[1299.90-1305.90] It's my dream to go on a supermarket and just shop and be like everybody else and put things in a basket.
[1305.90-1310.90] Because I can't do it. Because when I try to do it, people crowd around you.
[1310.90-1314.90] They want autographs and they want to sign things and take pictures.
[1314.90-1322.90] That's why I love disguises so much. I can sit on a bench at Disneyland and see what people really do and talk about.
[1322.90-1327.90] But when they see it's Michael Jackson, they change. I don't see the real thing.
[1327.90-1331.40] So I want to see the real world, what it's really like.
[1331.40-1333.60] And it's very difficult.
[1333.60-1337.80] So a good friend of mine who owns this mall,
[1337.80-1342.00] he had them close the whole shopping mall.
[1342.00-1348.00] And he had people in there that I knew pretending
[1348.00-1349.00] as if they were shopping.
[1349.00-1351.30] So it felt like it was a real environment.
[1351.30-1362.90] And my cousins dressed like they were bag boys and I went shopping.
[1362.90-1366.90] It was great.
[1366.90-1371.10] They planned everything right down to the music.
[1371.10-1383.10] Now people will know who you are when you put the glove on.
[1383.10-1387.10] What's he doing?
[1387.10-1393.80] Big red.
[1393.80-1395.80] That just red.
[1395.80-1396.80] Big red.
[1396.80-1397.80] It was a lot of fun.
[1397.80-1403.80] It gave me a chance to see in my way kind of what the real world is like, even though
[1403.80-1405.60] even though it wasn't the real thing.
[1405.60-1415.60] Yeah.
[1415.60-1418.90] Eventually, I started recognizing people like the woman
[1418.90-1423.10] and the blonde wig is my nanny.
[1423.10-1424.90] Even Elizabeth Taylor was there.
[1424.90-1426.90] She was on a cover of this magazine.
[1426.90-1427.40] Gotcha.
[1427.40-1428.40] What are you looking at?
[1428.40-1428.90] I don't know.
[1433.40-1435.60] Where's your card?
[1435.60-1436.60] It is.
[1436.60-1439.30] Oh, that one right there.
[1439.30-1442.10] Everybody was messing with me, trying to steal my cart.
[1443.10-1445.70] We'll definitely have to take this.
[1445.70-1447.00] Is there a problem here?
[1447.00-1448.00] There's my cart.
[1449.50-1451.20] Trade carts would mess up here.
[1452.90-1454.60] Where did my cart go?
[1454.60-1455.70] Right there, just take that one.
[1455.70-1457.40] Was he trying to steal your cart?
[1457.40-1458.40] 100%.
[1458.40-1461.70] If you can't keep track of your cart, you shouldn't shop.
[1465.20-1470.00] Oh, it's good, I'll put it.
[1471.70-1478.70] I'm going to buy that.
[1478.70-1480.70] Michael Jackson.
[1480.70-1482.70] Michael Jackson ice cream.
[1482.70-1490.30] We're just like being a Disneyland live team because I got to do something that I usually
[1490.30-1492.30] don't get to do.
[1492.30-1496.30] That's Shannon and my mother backstage at one of my concerts.
[1496.30-1498.30] I'm going to be there.
[1498.30-1500.30] I usually don't get to do.

#### Span B (PHM 3012-3140 s)
[3010.80-3014.60] You've been hit by, you've been hit by, Smooth Criminal.
[3014.60-3030.10] Lady Diana, in real truth, was one of the sweetest people I've ever known because we
[3030.10-3035.30] could relate to each other. We'd share something in common with the press. I don't think they
[3035.30-3041.60] hounded anyone more than her and myself. And we had a relationship, a very good relationship,
[3041.60-3051.50] we would call each other late at night for me and we would just talk about crying each
[3051.50-3057.30] other's shoulders, how hard and difficult and how mean the tabloids can be and how
[3057.30-3060.60] they lie and twist stories around.
[3060.60-3071.20] But she came to a concert at Wimbledon Stadium in London and they do in the Royal Family
[3071.20-3076.20] to come get the line up and you meet the family and everything.
[3076.20-3085.20] But at some point she called me away from the line and I saw Prince Charles looking
[3085.20-3087.80] at me and I said oh boy.
[3087.80-3089.80] She said I want to talk to you.
[3089.80-3091.80] So I said yeah, what's happening?
[3091.80-3096.80] She said are you going to do Dirty Diana tonight?
[3096.80-3098.80] I said no, no.
[3098.80-3100.80] I took it out of the show out of respect for you.
[3100.80-3102.80] She said, that's my favorite song.
[3102.80-3109.20] I said, are you serious?
[3109.20-3112.20] I said, I took it out of respect because I'm Dirty Diane.
[3112.20-3114.20] You're in the audience.
[3114.20-3117.20] So at that point, I couldn't put it back in the show
[3117.20-3120.20] because it was too close to show time.
[3120.20-3126.20] So I remember Prince Charles leaving the line,
[3126.20-3130.20] walking over to us, and he said,
[3130.20-3131.20] what are you talking about?
[3131.20-3134.20] And she said, oh, nothing like that.
[3134.20-3136.00] So that was that story.
[3136.00-3141.80] There's a couple of other ones, but I don't want to, you know, say too much.
```

### Word-level files for the same video

Searched `projects/` and `research/` for file names containing `PHM` or `Private_Home` ending in `.json`.

Word-level times (confirmed by opening them):
- `projects/katherine-never-got-over-him/win/asr_PHM.json` - the whole video, 8407 words with start, end, p (confidence). Covers 0 to 4666.4 s. In the spans: 378 words start between 1290 and 1500 s, 279 words start between 3012 and 3140 s. This is the best source for word times.
- `research/aw-mj-2026-11-17/pass2/asr/phm_3025.words.json` - 188 words from 3025.05 to 3103.07 (span B only, partly), plus 13 segments.
- `research/aw-mj-viral-2026-12-02/work2/asr/phm_296_336.words.json` - 62 words, window 296-336 s only (not in spans A or B).
- `projects/mj-last-tour/asr/phm.json`, `phm1.json` to `phm10.json` - have `words_ctc` and `words_fw` for windows near 296-308 s (not in spans A or B).

Not word-level:
- `projects/mj-last-tour/premiere/phm_subs_used.json` - list of 41 rows of numbers (looks like subtitle timing, near 300 s). Not in spans.
- `research/aw-mj-2026-11-17/pass2/api/s20_phm_diana.json` and `s20_phm_diana_stats.json` - API data files, not opened for word times (unsure, presumably video metadata).
- `projects/mj-showed-his-mother/guide/scan/Michael_Jackson_Private_Home_Movies_Full_Version_mp4.json` - segment level only (the file copied above).

## 8. Problems found

Burned in:
- PHM A: title card "MICHAEL GOES SHOPPING" at 1292-1294 (whole frame). "2003" bottom of frame at 1334-1336. Subtitle "That's what I'm talking about..." bottom centre at 1428. Collage layout with a small interview thumbnail in the bottom-right at 1316-1332.
- PHM B: title card "THE PRIVATE PRINCESS" at 3016-3018. "1988" bottom of frame at 3072-3074. Banner text "PEPSI ... DANGEROUS ... LONDON" in the stadium archive at 3064-3070, and "MENS" board at 3114-3122 (these are in the archive pictures).
- No channel bug, watermark or lower third seen in any PHM tile or full frame. A 2 s sample can miss a short one.
- ITN: ITN logo top right of the picture from 0 to about 267 s, black pillarbox bars, and a "Subscribe now" end card at 270-276 s (plus whatever sits in the last 3 s, not sampled).

Possible minors (looks like, not identified):
- PHM 1310 and 1326-1332: crowds of young people, several look like teenagers or younger.
- PHM 1478-1498: a young man and three young men in white uniforms, look like teenagers or young adults. Unsure.
- PHM 3114-3125: one child-sized person in white and a girl in red and white in the stand. Unsure.
- PHM 3064-3070: very large crowd, faces too small to judge.
- ITN: none seen.

Soft or weak shots:
- PHM supermarket (1334-1498): very soft and smeared at 1:1. Faces look waxy; shelves turn into blocks (1340, 1375, 1440, 1475). Fast pans (1378, 1388-1392, 1430-1450) are mostly blur. Many shots show two people far apart (1416-1420, 1478-1490) that a centre crop would split.
- PHM interview (1296-1314, 1344-1350, 3020-3062 etc.) is the only sharp picture. Even so it is 1440x1080 and would be scaled up about 1.78x for a full-height 9:16 crop.
- PHM archive (1310-1332, 3064-3100, 3104-3125): soft, noisy, colour casts.
- ITN: soft SD tape, 1430 px wide picture; one glitch band at 200 s.
- No interlace combs seen anywhere (all progressive 25 fps).

Crop notes for 1080x1920:
- A centre 9:16 crop of the 4:3 PHM frame is 607 x 1080 px of source. It keeps single-person shots (interview, Michael in a cap centred) and loses the second person in two-shots (Michael and the woman in yellow at 3076-3100, Michael and the teal smock at 1416-1420). A per-shot reframe or the full 4:3 picture on a 1080-wide band would keep both.
- A centre crop of ITN cuts the ITN logo out (x 1337-1555 is outside x 656-1263). It cuts out Michael in the cheque shot (170 s).

Music or crowd under the voice (guess from levels, not listening):
- No silence at -35 dB, -30 dB or -25 dB in either span; loudness range is 0.0 to 2.9 LU in all windows. Something is probably under the voice in most places. It cannot be removed without listening and a stem tool, and I did not check for that.
