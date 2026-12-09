# VERIFY: Gemini's 6-cut "Speed learned Mandarin" sequence, checked word by word (9 Dec 2026)

How each line was heard (work in silence, nothing played):
- **Pulls:** each source section was pulled through pace.sh (HLS, ≤ 2:00 each).
- **ASR:** faster-whisper large-v3, run three times under gpu.lock: zh with a simplified-Chinese prompt, zh with no prompt, and en. The no-prompt zh pass is the one quoted.
- **Where the passes differ, or a word scores p < 0.5:** the word is marked *unclear*. Where Speed's own published edit burns subtitles onto the same words, those are given in their own column ("as subtitled by Speed"), never merged into "as heard".
- **Times:** FILE times in the pulled section, which start at the section's own 0:00. Segment edges are ±0.3 s; word edges are measured at build.

**Note on the cut-1 table:** the "Reading" column is the ASR text. Wherever a word was fixed from Speed's own subtitle or a homophone, the raw ASR word is named in brackets. The zh and no-prompt zh passes are NOT independent reads: they are the same model and they agree after the first 30 s. Three uploads of the same speech were heard (the stream, Speed's Short and the Speedy Boykins clip).

Verdict scale: VERBATIM · CLOSE · PARAPHRASED/STITCHED · WRONG SPEAKER OR SOURCE · NOT FOUND (every place searched named).

---

## Cut 1: cold open, Jinmao Tower speech (7 Dec 2026)
- **Gemini:** "IShowSpeed Gives an Entire Speech in Chinese!" (0:28-0:34). The beat: he "learned Chinese so he could talk to them directly without a translator".
- **Gemini's title:** NOT FOUND as a YouTube upload. Searched: API search (api/02, api/06), the uploads of Speed, Live Speedy, Speedy Boykins and SpeedUniverse (api/01, 11, 12), and 3 web searches.
- **The real moment:**
  - **Original, Speed's own stream:** https://www.youtube.com/watch?v=FWJVFJXMqPU "irl stream in China 🇨🇳 Shanghai", IShowSpeed, published 2026-12-07T10:05Z.
  - Pulled at 1920×1080, 60 fps, H.264 (api/13 says hd). Views: 10,731,186 (api/13).
  - The speech opens the stream. Pulled section 0:00-2:00 = stream 0:00-2:00.
- **Speed's own Short of the same speech, edited, with burned Chinese and English subtitles:** https://www.youtube.com/watch?v=x3Jk_9YxcGA "CHINA I'M BACK WITH A GIFT!", IShowSpeed, 2026-12-07T04:43Z, 29 s, hd, 8,101,754 views (api/13). The same edit is on Instagram as DgolulTxV3F (6.2m likes / 1.1m shares, IG-LOG #2).

| Stream time | Reading (ASR, with fixes marked) | Pinyin | English | As subtitled by Speed (Short / reel) |
|---|---|---|---|---|
| 0:24.86-0:26.98 | 大家好，我是甲亢哥 (ASR wrote 甲康哥, a homophone) | dàjiā hǎo, wǒ shì Jiǎkàng Gē | Hello everyone, I'm Jiakang Ge (his Chinese nickname) | 大家好 / 我是甲亢哥 "hello everyone / i'm jiǎ kàng gē" |
| 0:27.60-0:30.80 | 我很开心再次来到中国 (我很 *unclear*, p 0.20) | wǒ hěn kāixīn zàicì láidào Zhōngguó | I'm very happy to come to China again | 我很开心 "i'm so happy" |
| 0:30.80-0:34.16 | 上次来你们把我当家人一样 | shàngcì lái nǐmen bǎ wǒ dàng jiārén yíyàng | Last time I came, you treated me like family | 你们把我 / 当家人一样 "you treated me / like family" |
| 0:34.16-0:38.02 | 你们的热情我到现在都忘不了 | nǐmen de rèqíng wǒ dào xiànzài dōu wàng bù liǎo | Your warmth, I still can't forget it to this day | 大家的热情 … 到现在 "and even today … not forget" |
| 0:38.86-0:42.70 | 中国人的善良是我见过最真诚的 (ASR wrote 建构; the subtitle reads 是我见过) | Zhōngguó rén de shànliáng shì wǒ jiànguo zuì zhēnchéng de | Chinese people's kindness is the most sincere I've ever seen | 中国人的善良 / 是我见过 |
| 0:43.46-0:48.58 | 所以 *unclear* 我带来了一个礼物，我的鞋子品牌 Balun (ASR wrote 写字 = 鞋子) | suǒyǐ … wǒ dàilái le yí ge lǐwù, wǒ de xiézi pǐnpái | So I brought a gift: my shoe brand, Balun | 我的鞋子品牌 "my shoe brand" + "BALUN" cutaway |
| 0:50.14-0:53.58 | 今天正式在上海全球首发 (ASR wrote 正是…春秋; the subtitle reads 正式…全球) | jīntiān zhèngshì zài Shànghǎi quánqiú shǒufā | It launches worldwide today, here in Shanghai | 今天正式在 / 上海全球首发 "today is making / global debut" |
| **0:53.58-0:59.92** | **我说的中文，就是为了能直接跟你们说话，不用翻译** (说 heard in every pass: large-v3 zh p 0.54 on the stream, 0.93 on 5bSypD87MlI; independent medium read 0.77 / 0.77 / 0.80 on all three uploads, `asr/beat/`) | **wǒ shuō de Zhōngwén, jiùshì wèile néng zhíjiē gēn nǐmen shuōhuà, búyòng fānyì** | **The Chinese I speak is so I can talk to you directly, without translation** | 我学中文 / 就是为了能 / 直接 "i made sure to / learn chinese / so i can speak" (his subtitle says 学 "learn"; the audio says 说 "speak") |
| 1:00.68-1:04.22 | 谢谢大家的支持，我爱你们 | xièxie dàjiā de zhīchí, wǒ ài nǐmen | Thank you all for your support. I love you | 我爱你们 "love you guys" (reel thumbnail) |
| 1:05.38-1:08.66 | 我们开始直播吧 | wǒmen kāishǐ zhíbō ba | Let's start the stream | 我们开始 "lets start" |
| 1:09.88-1:10.82 | "Let's go!" (English) | | | |
| 1:21.7-1:58.8 | (English) "we are here, we are here in China … this is it guys, the start of the tour. I love y'all so much … it's going to be a long 40 days, and this is only the first of the stream" | | | |

- **On frame:** Speed alone, in a harness on the fogged Jinmao Tower ledge, with a live-chat overlay and a subscriber counter top right. No other person and no child (contact sheet `frames/FWJ_s0000-0200_sheet.jpg`, 1 frame / 2 s).
- **Subtitles:** none burned into the stream (the sheet shows none). Speed's Short x3Jk_9YxcGA carries burned Chinese + English subtitles.
- **The ASR also produced two 24 s lines** ("请不吝点赞…", "Subtitles by the Amara.org community"). These are known whisper hallucinations on the pre-speech music bed, not speech.
- **Gemini's timestamps fit a third upload, the Speedy Boykins clip:** https://www.youtube.com/watch?v=5bSypD87MlI "iShowSpeed Can SPEAK CHINESE".
  - Speedy Boykins is Speed's official clip channel. Published 2026-12-07T11:24Z, 1:42, 1920×1080, 60 fps, 74,193 views (api/13).
  - No subtitles are burned in: only the stream's chat overlay and subscriber counter (`frames/5bSy_sheet.jpg`).
  - Its section 0:02.28-0:48.04 = stream 0:24.86-1:10.82, same words. Heard in it (no-prompt zh pass):
    - **0:30.76-0:35.70 我说的中文就是为了能直接跟你们说话** (说 at p 0.93);
    - **0:35.70-0:37.10 不用翻译**.
  - Gemini's 0:28-0:34 lands on 今天正式在上海全球首发 (0:27.22-0:30.76), running into the key line, which ends at 0:37.10.
- **学 or 说, the one word that matters:**
  - Every pass on all three uploads hears **说** ("the Chinese I speak is so I can talk to you directly, without translation").
  - Speed's own burned subtitle reads 学 ("I learned Chinese …").
  - Treatment in any build: caption it "I speak Chinese so I can talk to you directly. No translator." That is true under either reading.
- **Gemini's "(English subs on screen)":** true only of Speed's own Short x3Jk_9YxcGA. The stream and the Speedy Boykins clip have no subtitles.
- **Verdict on Gemini's cut 1: CLOSE.**
  - The beat is real, on camera, in Speed's voice.
  - Gemini's timestamps are right for 5bSypD87MlI (0:30.76-0:37.10), but Gemini's title "IShowSpeed Gives an Entire Speech in Chinese!" is not that upload's title, and no upload with that title was found.
  - Gemini's English ("learned Chinese … without a translator") follows the subtitle, not the heard 说.

## Cut 6, option B: "you treated me like family … never forget your warmth"
- **Same source:** FWJVFJXMqPU, stream 0:30.80-0:38.02 (rows 3-4 above).
- **In the Speedy Boykins clip 5bSypD87MlI (Gemini's times fit it):**
  - 0:08.38-0:11.22 上次来你们把我当家人一样 ("Last time I came, you treated me like family").
  - 0:11.72-0:15.16 你们的热情，我到现在都忘不了 ("Your warmth, I still can't forget it").
  - These match Gemini's 0:06-0:16.
  - Gemini's 0:35-0:45 = 不用翻译 (0:35.70-0:37.10) · 谢谢大家的支持 (0:37.88-0:39.40) · 我爱你们 (0:40.28-0:41.38) · 我们开始 (0:42.54-0:43.52).
- **Verdict on Gemini's cut 6, option B: CLOSE.**
  - The words are there, in Mandarin, in the clip Gemini's times fit. "Never forget" is fair English for 忘不了.
  - The title is wrong (same as cut 1).
  - Stitched across two ranges (0:06-0:16 + 0:35-0:45), as Gemini itself says.

## Cut 6, option A: "a real Speed podcast clip where he talks about people judging him off 10-second clips and respecting his fans' culture"
- **Verdict: NOT FOUND.**
- **Searched:**
  - a standard web search;
  - AW's own Aspire transcript (Aspire with Emma Grede, YouTube _Or7gHGYb9Q, `research/aw-speed-2026-12-04/asr/aspire_speed.wav.lines.txt`).
- **The closest real on-camera words** are at Aspire 0:27:44-0:28:05: "there's three barriers to my fans … the people who watch my TikTok clips, who just watch the clips". They are about fan tiers, not judgment, and nothing about China or culture.
- **Drop it.**

## Cut 2: the critics ("All he does is bark at a camera" / "He's just loud, there's no real talent there")
- **Verdict: NOT FOUND.** Neither line exists as a findable quote, on camera or in print.
- **Searched:**
  - 2 quoted web searches (0 hits each);
  - news coverage of the tour (China Daily, RADII, Fashion Times, Plan B, China Academy; `web/NEWS-LEADS.md`);
  - YouTube API searches (api/02, api/06).
- **The closest real material:**
  - China Academy's unnamed "some viewers find the shouting vulgar" (print, no speaker);
  - a Sportskeeda piece on xQc's opinion of Speed (print, and not about his Mandarin).
- No on-camera critic of his Mandarin was found. **Drop it.** It is also a rule-1 risk: two 3 s clips from unknown voices.

## Cut 4: the World Cup fan (June 2026)
- **Gemini:** "IShowSpeed Starts Speaking CHINESE After Meeting a Fan at World Cup Game" (0:00-0:20, trimmed tight). "A Chinese fan apologizes for his bad English, and Speed surprises him by switching into Mandarin mid-stream."
- **Found, the title is close:** https://www.youtube.com/watch?v=cXrNlL8WROU "IShowSpeed Starts Speaking CHINESE After Meeting a Fan at World Cup Game".
  - Clixion Clips, a third-party channel. Published 2026-06-23T16:53Z, 41.7 s, 69,416 views (api/13).
  - Burned onto it: a title bar and one-word captions (`frames/cXrN_sheet.jpg`).
  - **Picture:** 16:9 at full width inside a 1080×1920 frame, i.e. 1080×608. **Below 720p, fails rule 3 as a link.**
  - **Original:** Speed's stream, probably itNtA0Te30U "irl stream Portugal 🇵🇹 Vs Uzbekistan 🇺🇿!" (published 2026-06-23T19:20Z, 10,753,536 views). The moment's position in it was NOT located.

| Clip time | As heard (en pass; zh where Mandarin) | Who (by frames, `frames/cXrN_10-26_mouths.jpg`) |
|---|---|---|
| 0:00.60-0:01.46 | "You're from China?" / "Yeah." | Speed / fan |
| 0:02.08-0:06.76 | "Listen, Portugal needs to win this game today. Give them some motivation, bro, turn them up, bro." | Speed |
| 0:06.98-0:08.62 | "I'm… English very, very bad." (zh pass: 我的英文很差 "my English is very bad"; the language is *unclear*) | fan |
| 0:08.78-0:11.00 | "Okay, okay, okay, hold on, okay, uh, uh," | Speed |
| 0:11.00-0:12.80 | 冷静，冷静 lěngjìng, lěngjìng ("calm down, calm down"; the en pass hears "Longjing") | Speed (hand at his mouth) |
| 0:13.30-0:15.38 | "I speak Chinese. … I speak Chinese." (said in ENGLISH) | Speed |
| 0:16.86-0:22.96 | *unclear* … 我的直播 *unclear* … 加油，加油 ("… my livestream … come on, come on") | Speed, pointing at the camera (prompting) |
| 0:23.02-0:26.24 | 加油加油加油，中国加油，葡萄牙加油 ("come on … go China … go Portugal") | mostly the fan, his mouth wide open on his mic; Speed chants along |
| 0:28.30-0:32.30 | "Hey, that's what I'm talking about. Now speak some Portuguese." | Speed |

- **Verdict on Gemini's cut 4: CLOSE, with the claim overstated.**
  - The fan does say his English is very bad. Speed answers with a few Mandarin words (冷静, 我的直播 … 加油) and "I speak Chinese" said in English, and then gets the fan chanting 加油 in Mandarin.
  - "Switching into Mandarin mid-stream" is an overstatement: Speed's own Mandarin here is a handful of words.
  - The press says the same in paraphrase (RADII: "he switched to Mandarin for a Chinese Portugal fan struggling with English").
  - Usable only through the original stream at HD, and only as "June: a few words".

## Cut 3: the "before", Chengdu translation glasses (March 2025)
- **Gemini:** "IShowSpeed tries a translation Glasses in Chengdu, China" (0:00-0:16, trimmed tight into 1:59-2:05). "He literally needed AI translator glasses just to understand locals."
- **Found:** https://www.youtube.com/watch?v=T1mKnXcwW3A "IShowSpeed tries a translation Glasses in Chengdu, China".
  - World Football, a third-party re-upload of Speed's stream. It adds a red SUBSCRIBE banner that the original stream does not have (checked on g4TDjwPRArg 2:09:03-2:09:07, HEARD.md). Published 2025-03-31, 3:13, 18,606 views (api/13).
  - Pulled at 1920×1080. No burned subtitles.
- **Original:** Speed's own stream https://www.youtube.com/watch?v=g4TDjwPRArg "irl stream in Chengdu, China 🇨🇳".
  - 2025-03-31T12:10Z, 5:23:23, hd, 9,140,181 views (api/22).
  - The glasses are at ~2:08:34 (a timestamp comment, 425 likes, api/24). The exact second is to be matched at build from the sub counter (37,508,987 at the clip's 0:00).
- **Heard, clip 0:00-0:16 (Gemini's first range):**
  - 0:00.00 "Hey, have a try. This is a translator glasses." (the man in the black jacket)
  - 0:02.44 "Translator glasses?" (Speed)
  - 0:03.66 "Yes, you can ask this teacher to ask some medicine knowledge."
  - 0:10.16 "What?"
  - 0:10.88 "They can translate it."
  - 0:12.22 "Wait, this can translate live?" (Speed)
  - 0:14.04 "Yes, have a try."
- **Then:** 0:20.92-0:25.52 "I don't see nothing. … It ain't working. It ain't working." (Speed) and 1:47.14 "Oh, it says 'sorry, it didn't work', bro" (Speed). Full table in HEARD.md.
- **Gemini's title is exact:** the upload's title is "IShowSpeed tries a translation Glasses in Chengdu, China 🔥🇨🇳". World Football, published 2025-03-31T09:17:46Z (api/05, api/13).
- **Heard, clip 1:55-2:14 (Gemini's second range, "1:59-2:05"; pulled section s155-314, clip time = 1:55 + file time):**

| Clip time | Words (en pass, word p) | Who (frames, `frames/T1mK_s155_sheet.jpg`) |
|---|---|---|
| 1:55.0-1:57.8 | "Hold up, wait, speak Chinese again … Welcome to Chengdu" | Speed / a staff member |
| **1:59.1-2:00.2** | **"Hey sweetie, it's working"** (working p 0.97) | Speed, wearing the glasses |
| 2:00.9 | "Woah!" | Speed |
| **2:02.8-2:04.7** | **"Hi bro! I speak Chinese!"** (p 0.88-0.98) | Speed, jumping, the glasses OFF in his hand (original stream frames `frames/minors/FINAL_b4_g4TD_21050-21057.jpg`) |
| 2:07.2-2:15.7 | "Nah, I ain't gonna lie, you can't see it on camera … which eye? … it's both of them" | Speed / the demonstrator |
| 2:19.5-2:21.5 | "That's crazy, I *unclear* to speak Chinese now!" (dare p 0.40) | Speed |

- **On frame:** adult staff in white coats and an adult crowd. No child seen at sheet scale.
- **Verdict on Gemini's cut 3: CLOSE.**
  - The title and both time ranges are right for T1mKnXcwW3A.
  - The beat is overstated. He is trying a demo pair in a medicine hall, not "needing them just to understand locals". The glasses fail first ("It ain't working … it says 'sorry, it didn't work'"), then work, and he jokes "Hi bro! I speak Chinese!"
  - That joke is better material than Gemini's framing: in 2025 he "speaks Chinese" only through the glasses.
  - **Use the original**, g4TDjwPRArg at ~2:08:34, at HD. T1mKnXcwW3A is a third-party re-upload.

## Cut 5: the Shanghai street payoff (7 Dec 2026)
- **Gemini:** "IShowSpeed speaks Mandarin as he kicks off Asia tour in Shanghai, delighting fans" (0:23-0:41 + 1:14-1:32). "Explaining he studied for three months, trading language lessons, with locals laughing and cheering in disbelief."
- **Title:** NOT FOUND. Searched: API search (api/02, 06, 14), the uploads lists (api/01, 11, 12) and 4 web searches (`web/NEWS-LEADS.md`).
- **The moment exists.** Heard on https://www.youtube.com/watch?v=XftdC_Yjq-8 "IShowSpeed surprised fans in China with his ability to speak Chinese" (like whatever man, 2026-12-07, 1:12, 720×1280, 1,422 views, api/15).
  - This upload is the split-panel edit with burned English subtitles, the same layout as the @hotfreestyle reel DgonjhgRdxQ (1.9m likes).
  - **The original is Speed's stream FWJVFJXMqPU.** Not located: no timestamp comment exists (api/16), and the reel went up at 04:55Z, so it is early in the stream.
- **Gemini's 0:23-0:41 fits XftdC_Yjq-8.**
  - 0:20.8-0:29.1 因为我上个月说了中文 (Speed)
  - 0:29.0-0:41.4 我看中国电视剧，我有一个中国老师，他的名字是小勇 ("I watch Chinese TV dramas, I have a Chinese teacher, his name is Xiaoyong")
  - 0:47.0-0:49.1 我爱我的中国粉丝 ("I love my Chinese fans")
  - The fan asks 0:18.2-0:19.8 你的中文怎么这么好 ("how is your Chinese so good"). Full table in HEARD.md.
- **Gemini's 1:14-1:32 does not exist in this 1:12 upload,** and in no other upload of the scene that was found.
- **"Studied for three months":** as heard, 上个月 ("last month"), in 3 model reads. "Three months" comes from the burned subtitle and the press. Subtitle-dependent, so *unclear*.
- **"Trading language lessons":** not in this scene. **It is in the Uncle Goose reunion, heard on the original stream (FWJVFJXMqPU 25:25.8-25:46.0, HEARD.md):**
  - Unc: 我教你中文 … 你教我英格利希 ("I teach you Chinese … you teach me Ing-ge-li-shi", a Chinese-sounding "English"). 英格里希 is heard by medium on a tight cut, 格 1.00 / 里 0.99 / 希 1.00 at 25:43.8; large-v3 normalises it to 英文 / "English".
  - Speed (25:47.6) "That ain't the Chinese I learned, brother."
  - The lesson itself follows at 26:00-26:50; it was heard before on yNv4HWPNQPw 33.9-43.2 ("Hello, I'm Unc / I miss you guys / on YouTube").
  - Only upload found that tells it: -mYuyfApTiA "Chongqing Uncle Spoke ENGLISH to IShowSpeed?! 😂", speed irl hilights, 2026-12-08, 28 s, hd, 1,237 views (api/25).
- **Verdict on Gemini's cut 5: PARAPHRASED/STITCHED.**
  - The street conversation is real, with a second voice (the fan), and its 0:23-0:41 words match.
  - "Three months" rests on subtitles; by ear it is "last month".
  - "Trading language lessons" is pulled in from a different scene.
  - The title is not findable, and the second range is not in any found upload.


## 9 Dec, after the cold read: the 2025 beats found in Speed's ORIGINAL stream g4TDjwPRArg (no SUBSCRIBE banner)
- **"Wait, this can translate live?" / "Yes. Yes, have a try."** = 2:09:03.96-2:09:06.68 (live 0.82, translate 1.00). The next line, "All right, Beth … speak Chinese", starts at 2:09:07.38.
- **"Hey sweetie, it's working … Wow! … Hi bro! I speak Chinese!"** = 2:10:50.44-2:10:55.90.
  - working 0.95; I speak Chinese 0.98/0.98/0.93.
  - "Hey sweetie" is weak (0.05) and stays uncaptioned.
  - Before it: 2:10:43.4 "What the f**k?" and 2:10:45.7 "speak Chinese again". After it: 2:10:58.5 "Nah, I ain't gonna lie, you can't see it on camera".
- Both are in HEARD.md (the g4TD sections). Picture 1920×1080, the sub counter 37,509,02x and 37,509,32x-34x, as in the re-upload.
