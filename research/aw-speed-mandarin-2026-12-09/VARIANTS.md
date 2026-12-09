# Variants (9 Dec ~06:30, after hearing the original stream 21:00-27:00). Every line was heard (HEARD.md). Times are SOURCE times.

> **SUPERSEDED for B's times and shares by `VERDICT.md` + `beats_FINAL.tsv` (9 Dec, after the cold read).** What changed:
> - G2 ("It ain't working") is dropped.
> - G3 is cut whole, 1:59.1-2:04.8 in the re-upload: the glasses WORKED, so the 2025 beat is "he needed glasses to say it".
> - The 2025 beats move to the original stream g4TDjwPRArg, which has no SUBSCRIBE banner.
> - U1 starts 25:05.5; U3 is 25:17.0-25:20.5.
> - T is 25:37.2-25:43.0. Unc's word is 英格利希 "Ing-ge-li-shi", not 英语, and there is one instance only (the 25:42.8-25:46.0 exchange has an unresolved speaker).
> - The 2025 beat 3 ends before "All right, Beth" (2:09:07.38).
> - The shares are in VERDICT.md. Variant A uses the same final clips in promise-first order.
> - The premise says "speaks", not "learned". The audio is 说, and the phone's screen is never seen.


**The one premise:** Speed learned Chinese so he could talk to China "directly, without translation". When Uncle Goose held up
his phone to translate, Speed refused, in Chinese. Then Unc asked for English lessons.

**What changed since the first draft:** the payoff is no longer the narrator Short's tail. All of it is in the ORIGINAL stream
FWJVFJXMqPU at 25:03-25:53, in 1080p with no subtitles and no narrator:
- 不用翻译 is heard on the stream audio by both models (翻 0.70/0.77, 译 1.00/1.00);
- the twist (Unc: 我教你中文，你教我英语) is clean by ear in both reads;
- Speed's "That ain't the Chinese I learned, brother" / "No, he's speaking English!" agrees across both models.

## Shared beats (clip in/out as they would be cut)
| Beat | Source, in-out | Words (heard) | Speaker |
|---|---|---|---|
| U1 | FWJVFJXMqPU 25:05.7-25:09.3 | (不，)不用翻译！我可以说中文！ "No, no! No translating! I can speak Chinese!" | Speed |
| S | FWJVFJXMqPU 0:53.4-1:00.1 | 我说的中文，就是为了能直接跟你们说话，不用翻译 "The Chinese I speak is so I can talk to you directly, without translation." | Speed |
| G1 | T1mKnXcwW3A 0:12.0-0:16.0 | "Wait, this can translate live?" / "Yes, have a try." | Speed / demonstrator |
| G2 | T1mKnXcwW3A 0:20.8-0:25.6 | "I don't see nothing … It ain't working." | Speed |
| G3 | T1mKnXcwW3A 2:02.6-2:04.8 | "Hi bro! I speak Chinese!" (2025, glasses on) | Speed |
| U0 | FWJVFJXMqPU 25:03.0-25:05.7 | Unc holds up his phone: 说一点点…对我 (low p, *no caption*) | Unc |
| U2 | FWJVFJXMqPU 25:09.3-25:12.2 | 我说中文…给你 "I speak Chinese … for you" | Speed |
| U3 | FWJVFJXMqPU 25:16.9-25:20.5 | (所以)可以直接跟你说话 "So I can talk to you directly" | Speed |
| T | FWJVFJXMqPU 25:37.2-25:43.7 | 我教你中文 / 对 / 你教我英语 / 英语 "I teach you Chinese / yes / you teach me English / English" | Unc |
| P | FWJVFJXMqPU 25:47.5-25:52.8 | "That ain't the Chinese I learned, brother." … "No, he's speaking English!" | Speed |

## B (PICK): conflict first, ~42 s
U1 (cold: Speed shouting at a man holding a phone) → S (why: the promise on the tower) → G1-G3 (2025: the glasses failed; the
"I speak Chinese!" joke) → U0 → U2 → U3 (back in Shanghai: the promise kept, face to face) → T (Unc wants English) → P.
- **Hook:** the same conflict hook as the 563,940 narrator Short zST57dTAHJ4 (api/18), but in Speed's own voice.
- **Payoff:** a reversal in his own words, spoken. Rule 1, measured by clip duration (`beats_B.tsv`, `tools/share.py`):
  FWJVFJXMqPU 31.3 s = 74.0 %, T1mKnXcwW3A 11.0 s = 26.0 % (same split per stream: 7 Dec Shanghai / 31 Mar 2025 Chengdu). PASS.

## A (runner-up): promise first, chronological, ~42 s
S (cold: the tower promise) → G1-G3 → U0 → U1+U2 (merged, 25:05.7-25:12.2) → U3 → T → P. The same clips and the same shares.
- **Why it is second:** the two speech-then-Unc tellings sit at 1,422 (WaDoLOaXtYA) and 5,012 (l2z-LhsC-N8) (api/18). A sentence
  said to a crowd is a weaker first 2 s than a man refusing a phone.

## C (control): Gemini's telling fixed to the verified words
S → G (glasses) → the street fan in Lujiazui, XftdC_Yjq-8 0:18.2-0:49.1 (fan: "how is your Chinese so good"; Speed: 因为我上个月说了中文 …
我看中国电视剧，我有一个中国老师 … 我爱我的中国粉丝) → 5bSy "家人" close.
- **Why it loses:**
  - Its headline "three months" is subtitle-only; by ear it is 上个月, "last month".
  - Its only found upload is a 720p split-panel edit with burned subtitles; the street original in the stream is not located.
  - It has no conflict and no reversal, so it is two facts ("he speaks Chinese" + "fans love it"), not one arc.
EOF