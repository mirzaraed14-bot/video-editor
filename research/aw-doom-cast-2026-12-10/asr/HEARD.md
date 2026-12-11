# HEARD (aw-doom-cast). Lines are HEARD only once ASR (medium.en) has run AND the words are checked; until then they are marked
# CAPTIONS: text read off a third party's burned-in captions. That is not hearing.

## Ov8Ff8MM864 Screen Off Script "The Russo Brothers pay tribute Sir Patrick Stewart at the UK Fan event" (src/Ov8Ff8MM864_s0-91.mkv)
- **Picture:** 1080x1920 25p, 90.0 s. TOP = a camera in the audience filming the stage (Anthony in a green velvet jacket, Joe in a
  blue suit, reading from cards; the cast chairs behind them are EMPTY). It is AI-upscaled: waxy faces, ~200 px face in the top
  half. BOTTOM = a film still of Stewart. **Loudness:** -14.6 LUFS integrated, LRA 8.0.
- **CAPTIONS (UNHEARD) 1 fps, `proof/Ov8_caps_1fps.jpg`** (white = Anthony, yellow = Joe; [brackets] = words the strip missed):
  - ANTHONY: "We'd like to take a moment right now to acknowledge someone very special, the incomparable Sir Patrick Stewart. ...
    Patrick Stewart as a performer was inspiring to so many of us. He had a beautiful and complex inner life, which could convey
    as much with a look as he could with dialog. It was unimaginable to Joe and I that we'd ever have the chance to direct him.
    [And] none of us knew [it would] be his last film. But we are so grateful [for his] contribution, and so happy that his final
    performance was with a character [he] loved playing for 25 years."
  - JOE: "And you know what [made it] even more special was that Sir Ian McKellen, Patrick's [friend] and collaborator, was there
    with him. We watched [them] play Charles [and Erik] together for years, [and] directing the[m] behind camera was a career
    highlight [that] we will cherish for the rest of [our lives]. So we miss Patrick dearly. We send our love to his family, [...]
    and [...] around the world. This film is [dedicated to] Patrick, [and it means] a great deal [to us] to share this tribute here
    in London."
- Matches the print (Evening Standard / Yahoo UK 8 Dec): "This film is dedicated to Patrick, and it means a great deal to both
  of us"; "None of us knew that it would be his last film"; "We miss Patrick dearly. We send our love to his family, his friends,
  and to all of his fans around the world".

## DiODwf61k74 One Take (the Pop Base capture of Marvel's screened tribute) (src/DiODwf61k74_s0-75.mkv)
- **Picture:** see `proof/QUALITY.md` (clearly below Prince = kill on the One Take copy). **Loudness:** -15.2 LUFS, LRA 7.8.
- **CAPTIONS (UNHEARD):** One Take's burned captions, 3 s sheet: Stewart "... the work that has been [done] is extraordinary.
  And even though I've only been [here two days], it somehow injected [me] ... because I ... thinking in a ... think, and
  letting something ..."; Jackman (archive): "I've learned so much from Patrick. It is a gift I don't deserve ..."; Pugh "...
  we got to work [with our hero] ... which is always a very special ... and that booming voice of his that ... and I'll miss ...".

## HEARD 21:42 (WhisperX medium.en, `asr/*.wav.lines.txt` + `.words.json`; ASR slips marked → the word the picture and print confirm)

### Ov8Ff8MM864, the Russos on stage, Olympia London, 7 Dec (src time = Screen Off Script's cut, NOT the event clock)
| t (s) | Who | Heard |
|---|---|---|
| 0.15-7.08 | Anthony | "We'd like to take a moment right now to acknowledge someone very special, the incomparable Sir Patrick [Stewart]." |
| 7.1-16.9 | - | (ASR gap: applause; the captions read "Patrick Stewart as a performer ...") |
| 16.97-25.64 | Anthony | "[...] inspiring to so many of us, he had a beautiful and complex inner life which could [convey; ASR 'invade'] as much with a look as he could with dialogue." |
| 26.46-30.39 | Anthony | "It was unimaginable to Joe and I that we'd ever have the chance to direct him." |
| **31.43-34.31** | **Anthony** | **"And none of us knew that it would be his last film."** |
| 35.39-46.89 | Anthony | "But we are so grateful for his amazing contribution and so happy that his final performance was with a character that he loved playing for 25 years." |
| 47.35-59.68 | Joe | "And you know what made it even more special was that [Sir Ian; ASR 'Serene'] McKellen, Patrick's longtime friend and collaborator, was there with him." |
| 60.20-69.91 | Joe | "We'd watched the two of them play Charles and [Erik] together for years, so to be there behind camera directing the both of them was a career highlight and something we will cherish for the rest of our lives." |
| 72.48-73.74 | Joe | "We miss Patrick dearly." |
| 74.00-79.26 | Joe | "We send our love to his family, his friends, and to all of his fans around the world." |
| **84.14-89.66** | **Joe** | **"This film is dedicated to Patrick and it means a great deal to both of us to share this tribute with all of you here in London."** |
- Speakers by picture (`proof/Ov8Ff8MM864_sheet.jpg`): Anthony (green velvet) to ~45 s, Joe (blue suit) from ~48 s. The print's
  attributions put "dedicated" with the Russos jointly; the picture shows JOE saying it. **The reason for the dedication in their own
  words** = none beyond "it means a great deal to both of us" (+ "none of us knew that it would be his last film" and "his final
  performance was with a character that he loved playing for 25 years"). No inference beyond these.

### gU5VcG971TA, AP, London carpet 7 Dec (HD, first-party news agency; PASSES the anchor test) — HEARD 21:45-21:47
Two ASR passes: the whole clip, then 22.5-35 s on its own (`gU5V_tail.wav`, offset +22.0 s). Cut Marsden → Joe at **16.2 s** (`proof/gU5V_cut15-17.jpg`). Loudness -22.8 LUFS, LRA 4.1.
| t (s) | Who | Heard |
|---|---|---|
| 0.33-1.81 | Marsden | "I mean, I love the man." |
| 2.27-9.88 | Marsden | "He was always so kind and generous and fun. He was so much fun." |
| 10.50-15.81 | Marsden | "And it was a nice reunion to get to share some time with him on set." |
| 16.15-17.01 | Joe Russo | "That was incredible." (his first words after AP's cut, so possibly mid-thought) |
| 17.05-22.69 | Joe Russo | "I mean, he was such an amazing person. He was filled with warmth and integrity. His characters were filled with warmth and integrity." |
| **23.09-34.85** | **Joe Russo** | **"The last day of set he gave such a ... sweet, lovely speech to the crew about working in the business and brought a lot of us to tears, and you know, it's just such an honor to work with him."** |

- **The disputed words, settled 22:59 (3 ASR passes + an energy trace):** passes 2 and 3 (tight windows) agree word for word:
  "such a sweet lovely speech", no "stunning", no "and". Pass 1's "stunning" sits in a ~1 s hesitation after "such a"
  (24.7-25.7 s): the energy trace there is near the floor (-35 dB) with one soft burst at 25.18 s (an aborted word or a
  breath), then silence (-45 dB) until "sweet" at 25.83 s. So the quote is "such a ... sweet, lovely speech", and the build
  may tighten the hesitation (natural-speech rule: never cut mid-phrase).


### MOOVyP9d5eY, BBC News, London carpet (HD, first-party; heavily branded, see QUALITY.md) — HEARD 21:59
| t (s) | Who | Heard |
|---|---|---|
| 0.09-10.64 | Pugh | "You know, I was just talking down there about being with Patrick Stewart for the portion of the shoot and having experiences like that on shoots this size, that was magical." |
| **10.72-14.80** | **Pugh** | **"That literally made all of my little childhood dreams come true."** |

### 8OJUyhSK8uY, TODAY (AU), Hemsworth sit-down (HD, first-party, native 9:16 25p; TODAY logo top left; -29.1 LUFS) — HEARD 23:02
On-camera map (`proof/8OJU_43-61.jpg`): Hemsworth ON CAMERA 44.5-47.0 and 54.5-60.0; Stewart b-roll (Doomsday teaser shots)
over 47.5-54.5. Tile `proof/tile_hems_t57.png`: sharp, natural skin = **PASS**.
| t (s) | Who | Heard |
|---|---|---|
| 37.27-44.52 | Host | "And then you've got Sir Patrick Stewart. I mean, you wouldn't have known that would have been one of his last roles when you were working with him, but what's your fondest memory of getting to work with him?" |
| 44.88-48.26 | Hemsworth (on camera to 47.0, then b-roll) | "Just meeting him and spending time with him. He was just kind and gracious." |
| 48.76-54.16 | Hemsworth (b-roll) | "I love meeting people that you have admired for so many years, and then they live up to that expectation." |
| **54.24-59.79** | **Hemsworth (on camera)** | **"And I've had the alternative happen, and it's not fun, but he was everything you'd hope and imagine and want."** |
- The one line in the whole lane with a turn in it (the "never meet your heroes" belief, reversed): he has met heroes who let him
  down ("the alternative ... it's not fun"), and Stewart was not one of them.

### DiODwf61k74, Marvel's screened tribute via the phone capture (hub: a labelled cutaway only, NEVER a needed spoken line)
| t (s) | Who (by picture) | Heard |
|---|---|---|
| 2.68-8.04 | Stewart (to the crew) | "The work that has been happening on this project is extraordinary." |
| 8.98-24.73 | Stewart | "And even though I [got to get here; unclear, print 'I've only been here'] for a few days, it somehow injected me because I found myself thinking in a way I don't usually think and letting something take over my body." |
| 25.75-26.25 | Stewart | "So thank you." |
| 30.92-38.44 | Jackman (archive talk show) | "I've learned so much from Patrick. It is a gift I don't deserve. And I have such gratitude for it." |
| 40.24-44.37 | Pugh (to camera) | "We got to work with our hero, which is always a very special thing." |
| 44.95-50.41 | Romijn (video message) | "And that booming voice of his that always spoke to the very back of the room, now I miss my friend dearly." |
- Unusable as lines under the hub's ruling. Kept for the record: Stewart's "thinking in a way I don't usually think" is the best
  line in the whole beat, and it exists ONLY in a fan capture.

## ASR status
- RAN 21:29-21:42 (headroom 14.5 GB). Before that it was blocked: commit headroom 9.2 GB (20:59), 9.3 GB (21:00), 3.9 GB (21:05) < 10 GB. `tools/asr_when_free.sh` waits in the
  background (log `asr/asr_wait.log`) and runs both wavs when headroom is ≥ 10.5 GB. The guard is never lowered.

### h_3lA-S8MZ0 30:00-32:00 (Marvel carpet EPK via TheMovieReport): HEARD 22:12. **No Stewart mention.**
- Joe/Anthony on London as "a new home" and Secret Wars in London, Anthony Mackie on the AD's microphone (back to Winter Soldier),
  "one of the great opportunities of our lives as filmmakers", "it's the characters ... they're flawed". Nothing for S1.
  32:00-33:40 is next in the queue.

### h_3lA-S8MZ0 32:00-33:40 (Marvel carpet EPK): HEARD 22:22. **No Stewart mention.**
- The Russos on characters that are "relatable ... to global audiences", "universal connectivity", "the best creative people on the
  planet", and actors "playing these characters for several years ... that devotion of time"; "the UK people, the talent are
  absolutely fantastic". Nothing names Stewart, so the EPK's Russo section gives nothing for S1.

### io2bDBji1EY 0:00-2:00 (Disney UK, first-party HD, the on-stage Q&A): HEARD 22:33. **No Stewart in the opening.**
- It opens with "London, the Avengers have officially assembled", the cast already seated (`proof/io2b_0_sheet.jpg`), then fan
  stories (Pedro, RDJ's "red pen" fan) and the host turning to the Russos at 1:40 ("how do you even begin to raise the stakes").
  The tribute ran in front of EMPTY cast chairs (the Ov8 capture), so it came before the cast walked on or after they left. The
  end section (24:46-26:46) is queued; if it isn't there, Disney UK's edit leaves the tribute out.

### h_3lA-S8MZ0 13:20-15:20 (Marvel carpet EPK, Kirby): HEARD 22:40. **No Stewart mention.**
- Kirby on "thousands of people ... the amount of love", Letitia Wright, Sue Storm "just the beginning", the shared common room
  "like you were at school", Hayley Atwell, getting to know Robert and Chris Evans, and the Russos as "a Marvel barbecue". Her
  "20 takes" stays PRINT ONLY, so Kirby is OUT of S1.

### io2bDBji1EY 24:46-26:46 (Disney UK, the Q&A's end): HEARD 22:47. **No tribute: Disney UK's edit leaves it out.**
- The host: "it is an out-of-body experience to be up here with you guys tonight ... It is time for me to say that's about all the
  time we have for tonight ... For the cast, just for the cast. There's more to come ... we're going to ask our cast to make their
  way off the stage right now", then the cast roll-call and the video ends. The Russos' tribute ran AFTER the cast left (the empty
  chairs in the Ov8 capture). **So no first-party HD copy of the stage dedication has been found.** The last route is Screen Off
  Script's own 16:9 full-event upload (t70DxTOC1ns, 47:38, 362K; filmed from the audience, maybe less processed than its vertical
  cut). Its final 2 min are queued after queueH (`src/queueF.log`).

### qIRSIKKkmYo (Screen Off Script, Duke ON STAGE at the fan event, 1080x1920 25p, 85.8 s): HEARD 22:55
- Picture: TOP = an audience capture of the stage Q&A (Duke with a mic, Rudd beside him), burned yellow captions; BOTTOM = a M'Baku
  film still. Same Screen Off Script processing as Ov8 (upscaled), so expect a FAIL; not tile-tested yet.
| t (s) | Who | Heard |
|---|---|---|
| 1.15-24.19 | Duke | "[...] moments every single day, seeing all these people that you love, you respect, you're absolute fans of ... and it's just, I couldn't believe my eyes, you know, there was a day on set where, you know, we had, you know, Ian McKellen and Patrick was on set, [captions: 'just like, whoa!']" |
| **30.50-41.66** | **Duke** | **"It felt like everyone else forgot that they had a line after they spoke because there was so much reverence for those actors and those characters."** |
| 42.15-85.19 | Duke | M'Baku "always afraid of when the Avengers call ... a guy named Doom ... what does he do? Everything." (off-beat) |
- **This is from the on-stage Q&A, so the same words are in Disney UK's first-party HD Q&A (io2bDBji1EY, 26:46), position
  unknown** (not in 0:00-2:00 or 24:46-26:46).

### XULbPyAxmDI, Dish Podcast (Waitrose) Short, Letitia Wright (S5 / R5) — HEARD 23:11
- Picture: studio podcast, HD, native 9:16 25p, Dish logo top left, burned captions mid-frame, a Dish end card at 63-72 s
  (`proof/XULb_sheet.jpg`). Hosts' cutaways at 0-3, ~22, ~36, ~42-45, ~57 s. Wright is sharp: passes by eye.
| t (s) | Who | Heard |
|---|---|---|
| 0.25-2.89 | Host | "How's the catering on like an Avengers movie?" |
| 3.05-8.00 | Wright | "We have a cheat code. ... Cheat code is Robert Downey Jr." / Host: "Oh, because he has his own chef." |
| 8.62-24.0 | Wright | "Oh, fun story. I'm on either Endgame or Infinity War. And I'm going to lunch. And **Chad[wick]** is walking in front of me. And he's like, 'Come here.' And I'm like, 'Where are you going? ... You're clearly going to lunch.' He's like, [...]" (ASR "Chad Chadwick"; the captions read "And Chad,") |
| 25.11-40.59 | Wright | "So we go through this like secret back way area and we're going and we're going and we're like, we're not going to lunch, where's the lunch truck? And there's like arcade games and a little like beautiful area where you can just sit. And I'm like, whose spot is this?" |
| 41.27-49.81 | Wright | "He's like, 'RDJ.' ... And he's got a chef and we're like eating. It was so cool." |
| 50.45-68.60 | Wright | "So on Avengers, like we have really great food ... but on those like off days, like where you can just like sneak into RDJ's like camp. He was like, 'Yo, what do you got? What do they make for you?' So he's very generous like that. He would like share his space." |
- Reading: the story is from the **Infinity War / Endgame shoots (2017-18)**, told on this tour (4 Dec). Its hidden hook is
  **Chadwick Boseman** (he leads her to RDJ's secret spot); the title sells RDJ. One source; a word-for-word recut would be a
  replica of a 1.6M first-party Short (flag). Verdict in SHORTLIST S5.

### t70DxTOC1ns 43:38-47:38 (Screen Off Script's 16:9 full event): HEARD 23:16-23:20
- The whole stage speech again, same words as Ov8 (this is the source Ov8 was cut from). Event clock: Anthony starts 44:15; "none
  of us knew that it would be his last film" 44:47.0-44:49.9; Joe's "This film is dedicated to Patrick ..." 45:39.7-45:47.0. Then
  Joe: "[we] made it right here in London ... felt like a reunion", and Anthony introduces the footage ("we do feel like we owe you
  a few scenes ... Let's roll it"). The picture FAILS (QUALITY.md), so none of it can carry the Short (hub ruling 2).

### io2bDBji1EY 13:00-15:00 (Disney UK HD Q&A): DUKE, HEARD 23:23 (src t + 13:00 = video time)
| t in window (s) | Video time | Who | Heard |
|---|---|---|---|
| 0.57-12.26 | 13:00.6-13:12.3 | Duke (on camera to ~11.0 s, then the audience) | "[... I couldn't believe] my eyes, you know, there was a day on set where, you know, we had, you know, Ian McKellen and Patrick was on set, and you're just like, whoa. Whoa." |
| **14.27-25.89** | **13:14.3-13:25.9** | **Duke (on camera)** | **"And it felt like everyone else forgot that they had a line after they spoke because there was so much reverence for those actors and those characters."** |
| 26.37-71.03 | 13:26.4-14:11.0 | Duke | M'Baku "afraid of when the Avengers call ... a guy named Doom ... what does he do? Everything." (off-beat) |
- Same words as Screen Off Script's capture (qIRSIKKkmYo 1.15-41.66), now from the first-party HD feed. The start of his answer
  ("moments every single day, seeing all these people that you love ...") lies just before 13:00 (not pulled; the line the Short
  needs starts at "there was a day on set", inside the window).

### 3rYcQyl2swI 0:00-2:00 (SFX magazine, "UK Fan Event, Part Three. Sir Patrick Stewart tribute", posted 9 Dec): HEARD 11 Dec 03:45
- The whole stage speech, same words as Ov8, in a third camera. Anthony 33.09-42.32 "And none of us knew that it would be his last film, but we
  are so grateful for his amazing contribution and so happy that his ..."; Joe 74.16-79.74 "We miss Patrick dearly. We send our love to his family,
  his friends, and to all of his fans around the world."; 85.81-91.30 "This film is dedicated to Patrick and it means a great deal to both of us to
  share this tribute with all of you here." The picture FAILS (QUALITY.md). Transcript: `asr/sfx_s0-120.wav.lines.txt`.

### MlqYTDCCw50 7:19-9:19 (ABS-CBN, Kevin Feige): HEARD 10 Dec 23:31. No Stewart in this window (`asr/feige_439.wav.lines.txt`).

### Z5rJVC3jwL4 1:39-3:39 (TODAY, the 3:39 TV package): HEARD 10 Dec 23:41 (window t + 99 s = video time; `asr/z5rj_99.wav.lines.txt`)
- Host 23.60-30.84: "And then you've got Sir Patrick Stewart. I mean, you wouldn't have known that would have been one of his last roles when you were
  working with him. But what's your fondest memory of getting to work with him?"
- Hemsworth 31.10-46.12: "It's just meeting him and spending time with him. He was just kind and gracious. And I love meeting people that you have
  admired for so many years, and then they live up to that expectation. And I've had the alternative happen, and it's not fun, but he was everything
  you'd hope and imagine and want." Same take as 8OJUyhSK8uY.
- **8OJU details settled 11 Dec 03:46 (isolated reads + energy trace + TODAY's burned captions, `proof/8OJU_windows.jpg`):** his answer starts
  "It's just" at 44.78 (the first pass dropped "It's"). "But he was, he was everything": the captions show it twice and the energy has two bursts
  (57.20-57.58, 57.65 on); WhisperX writes one "he was" in both copies. The cut never falls inside the line, so both readings build the same.
- **CORRECTION to the 8OJU camera times above:** measured scene cuts = Hemsworth on camera 44.62-46.34, Stewart film footage 46.34-54.64, Hemsworth
  on camera 54.64 to the end of the line.

### 3rYcQyl2swI 2:00-4:00 (SFX magazine, the screened Marvel tribute film, hall sound): HEARD 11 Dec 03:56 (window t + 120 s = video time)
- 71.57-78.05 Stewart to the crew: "The work that has been happening on this project is extraordinary." 78.07-93.84 "And even though I got to get here
  for a few days, it somehow injected me because I found myself thinking in a way I don't usually think and letting something take over my body."
  94.64-95.40 "So thank you." On screen: "LAST DAY ON SET", the crew applauding. Same film as the Pop Base capture; the line is the same.
- Also in it: 109.00-113.28 "We got to work with our hero, which is always a very special thing." Full lines: `asr/sfx_s120-240.wav.lines.txt`.

### MlqYTDCCw50 5:19-7:19 (ABS-CBN News, Kevin Feige, HD, on camera): HEARD 11 Dec 04:10. **FEIGE'S STEWART ANSWER FOUND** (video times)
- 322.17-336.20 "And when we were bringing Ian McKellen back for Doomsday, the chance to see the two of them together on screen again for the first time
  in many years was very special. It was very, very special for us."
- 336.38-354.22 "So that probably, to me, seeing him with his original cast members, Jimmy Marsden and Rebecca Romijn and certainly Ian McKellen, who he
  was obviously so very, very close with, was one level of dream come true."
- **354.58-375.17 "And the other was when he was interacting with the new cast members and seeing his Charles Xavier with the Avengers, again, was
  something when I was 26 years old in Toronto on the set of the first X-Men film could never even have dreamed that one day he'd be sharing scenes
  with Avengers."** On camera from 350.03 to the end (ABS-CBN's film cutaways 325.5-337.6 and 343.4-350.0).
- The answer starts before 5:19; the 3:45-5:25 section is being pulled.
### XGTAafyzLYw 0:00-0:50 (Shanghai Let's Meet, the 10 Dec fan event): HEARD 11 Dec 04:10. Only the host's introductions ("Mr. Chris Hemsworth. Mr. Chris
Evans. And Mr. Robert Downey Jr.", "This night may end, but the story goes on"). No Feige words, no Stewart. **Shanghai re-check: nothing for this lane.**

### MlqYTDCCw50 3:45-5:25 (ABS-CBN, Feige; window t + 225 s = video time): HEARD 11 Dec 15:40. The START of his Stewart answer
- Interviewer 275.95-290.26: "Can you share some memories of working with Sir Patrick Stewart since obviously sad news that we lost him after the
  filming? And did you make any adjustments to the film that we're going to see because of that sudden passing?"
- Feige 292.5-324.8: "[He] completed his photography on the movie. And we're just very thankful. We're thankful that we got those rights back, thankful
  that Patrick was so excited to return to Xavier. He came into Multiverse of Madness first, the first of the original X-Men to come into the MCU.
  That's not a coincidence. He was the very first person that we spoke with, and when we were bringing Ian McKellen back for [Doomsday] ..."
- He does NOT tell the speech-to-the-crew story on camera here; that stays print (EW).
- **Beat edges, isolated read (`asr/feige_beat.wav`):** he restarts: "And[358.51] seeing[358.69] and[359.29] seeing[359.47] his Charles Xavier ...
  Avengers.[374.75-374.93]". The dip to cut in is 359.15-359.25 (-42 to -44 dB). Silence from 375.00; the interviewer enters at ~375.40.

### FHaMtscPJOM 0:00-2:00 (Entertainment Tonight, Sir Ian McKellen, HD, 11 Nov; promoting 'Ebenezer'): HEARD 11 Dec 16:00. **McKELLEN ON STEWART**
- ET host 0.13-8.47 (off camera): "We wanted to send our deepest condolences on the passing of your dear friend, Patrick Stewart, and you two reunited
  one final time for Avengers Doomsday." Host 36.15-39.73: "What do you remember most about filming that project together and getting to work together?"
- McKellen 40.13-55.19: Stewart's one-man Christmas Carol (partly under stills of Stewart).
- **McKellen 55.67-73.24: "No, I just remember his friendship and his stout-hearted man, a good man, serious-minded, and always looking to make the world
  a better place, and he achieved that."** On camera throughout (cut at 73.64, then ET's transition). Pass 1 wrote "start-hearted", pass 2 "stout-hearted".
  Pauses inside: 58.19-59.71 (1.5 s), 60.52-62.16 (1.6), 62.44-64.08 (1.6), 65.64-67.10 (1.5), **67.60-69.90 (2.3 s, over the 2 s limit)**.

### FHaMtscPJOM 2:00-4:00: HEARD 11 Dec. All about Johnny Depp and 'Ebenezer'; nothing more on Stewart. (4:00-4:51 not pulled.)
### aAA5W0b8dvA 0:00-0:33 (ET's own Short, 1080x1920, 9 Nov): HEARD 11 Dec 16:18. The same answer, tightened by ET
- 22.17-31.12: "I just remember his friendship and his good man, serious-minded, and always looking to make the world a better place, and he achieved that."
  ET cut "stout-hearted man" and the long pauses. On camera only from ~27.0; photos cover 22.0-26.8. ET's captions are burned in.

### Correction, 11 Dec: MOOVyP9d5eY, Pugh says "for, YOU KNOW, the portion of the shoot"
WhisperX dropped it and stretched "for" over 3.35-4.01. BBC's burned captions show it (`proof/MOOV_sheet.jpg`, 4th tile). Fixed in all three verdicts.
