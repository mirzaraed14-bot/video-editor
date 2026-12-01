import sys
sys.stdout.reconfigure(encoding='utf-8')
D = 'X:/Claude Projects/video-editor-client/video-editor/research/aw-gta6-drama-2026-11-27/'

def rep(s, old, new, tag):
    if old not in s:
        print('MISS', tag)
        return s
    return s.replace(old, new)

p = D + 'PITCH.md'
s = open(p, encoding='utf-8').read()
a = s.index('| # | t (s) | Picture |')
b = s.index('Labels (low band)')
table = '''Slots are computed from the word times in `asr/*.json` (pauses inside a beat closed; the build re-measures on full decode).

| # | t (s) | Picture | Words (verbatim; file @ s) | Source |
|---|---|---|---|---|
| 1 | 0.0-4.3 | Mandy in game at her door (Pipework), 9:16 crop of the 4K mezzanine | Mandy (her voice, in character): "Don't worry, I'm not gonna jump you… unless… you want me to?" (two inner pauses closed) + hook card (claim only): **ASMONGOLD VS HASAN OVER MANDY** | `src/pipework_mandy_4k_mezz_gyGEkYIcpYY.mov` (= `gyGEkYIcpYY` ~2:31-2:37; the mezzanine starts at an earlier keyframe than 2:26, so find the line by its in-game subtitle, ~5-11 s into the file) |
| 2 | 4.3-9.6 | Her own reveal video, 9:16 native 1080x1920 | "I'm in it. I play Mandy. I do her voiceover and I do her motion capture." | `src/lexie_reveal_own_JSJwQthWrZs.mp4` 4.71-9.99 (her Short, 196K), D1 |
| 3 | 9.6-13.9 | Hasan's stream: the two of them at the desk | Hasan: "…and you're like super woke." Lexie: "Super woke. Was already following you." | `src/hasan_vod_clean_88TNr9C8oEE.mp4` 91.07-95.39 (Hasan's own VOD upload, no burned captions), D2 |
| 4 | 13.9-21.5 | Her old video as aired (an Instagram post page dated June 3, 2025), cropped to the video, in a box on blurred fill; Asmongold's cam beside it | "Oh, I want the male loneliness epidemic to be real. What do you mean it's not real? How amazing does that sound? That sounds like justice to me." | `src/asmon_mandy_b_j2TinDauTEI.mp4` 25.59-33.19 (`j2TinDauTEI` 2:25.6-2:33.2), D3 |
| 5 | 21.5-34.3 | Asmongold on Hasan's screen (Hasan's cam inset, labelled) | Asmongold: "One of the reasons why I'm a very big fan of AI is because AI will remove these people's influence from society." Hasan: "What?" Asmongold: "And that's already happening with a lot of voice actors. And it's going to happen with motion capture actors as well." | `src/hasan_ai_answer_Ze1zg4zjHIc.mp4` 35.78-42.31 + 46.25-52.52 (`Ze1zg4zjHIc` 5:05.8-5:22.5, Hasan's own upload; "It will make these people effectively invalid" 43.51-45.67 is an optional extra 2.2 s), D9 |
| 6 | 34.3-43.4 | Hasan's cam (crop off the chat and the tiles) | (mocking Asmongold) "It's great, man. … We should eradicate voice actors from this industry … so that they don't hurt my feelings with their personal politics." | same file 59.68-60.44 + 63.12-67.64 + 71.53-75.31, D12 |
| 7 | 43.4-46.0 | Hasan's cam, then a cut to Mandy in game on "game" | "It has nothing to do with the game, by the way." | same file 75.57-77.13, D11 |

**About 46 s.** A 41 s cut ends beat 4 at "…it's not real?" (29.69) and starts beat 2 at "I play Mandy" (5.85). **Beat 6 is SARCASM:** Hasan is
mocking Asmongold's position, not stating his own. The build keeps "It's great, man" in front so it reads that way, and the caption carries the
mocking tone (italic). Context check: the AI line ends Asmongold's rant about her "openly anti-man… woke opinions" (`hasan_ai_answer`
0.1-10.9), i.e. about what beats 3-4 show, and Hasan's answer follows it directly in his own upload. Dropped from the first draft: Asmongold's
"imagine the people who hired her and did a background check" (it targets her employer: pile-on risk).

'''
s = s[:a] + table + s[b:]
s = rep(s, 'Labels (low band): "LEXIE SHOAIBI · MANDY (VOICE + MOCAP)", "HASAN PIKER · TWITCH", "ASMONGOLD · KICK", "HER TIKTOK, 2025".',
        'Labels (low band): "LEXIE SHOAIBI · MANDY (VOICE + MOCAP)", "HASAN PIKER · TWITCH", "ASMONGOLD", "HER OLD POST · JUNE 2025" (platform and date are on screen in the source page).', 'labels')
s = rep(s, 'Censor: none needed in the chosen lines.', "Censor: Hasan's upload already mutes the swear in beat 6, and the cut skips it; no drug or self-harm words.", 'censor')
s = rep(s, '| G5 Facts | PASS |', '| G5 Facts | PASS pending the ear-check |', 'g5')
s = rep(s, '''4. **The drama is huge on long-form and X, small as a Short.** 17 YouTube searches found no drama Short above 15.9K. Mandy-the-character
   Shorts do 2.8-5.0M.''', '''4. **The backlash is huge on long-form and X, small as a Short.** 17 YouTube searches found no Short about the BACKLASH above 15.9K. Shorts
   about her as a person do well when warm: her own reveal 196K; Hasan's own Short of her on his stream, `MidvNswUJ5A`, 1.02M (before the
   backlash, on a big channel). Mandy-the-character Shorts do 2.8-5.0M.''', 'p4')
s = rep(s, '''- YouTube long-form: Asmongold "Rockstar is f*cked.." `j2TinDauTEI` 4.04M (TikTok beat only); "This explains everything" `6MpLA3N8a6Q` 2.45M;
  Hasan on stream `MidvNswUJ5A` 1.02M; Hasan's replies''', '''- YouTube Shorts about her, warm: Hasan's Short `MidvNswUJ5A` 1.02M (her on his stream); her reveal `JSJwQthWrZs` 196K.
- YouTube long-form: Asmongold "Rockstar is f*cked.." `j2TinDauTEI` 4.04M (old-clips beat only); "This explains everything" `6MpLA3N8a6Q` 2.45M;
  Hasan's replies''', 'yt')
s = rep(s, '''- YouTube Shorts on the drama: 15.9K, 7.7K, 7.5K, 3.8K (AI beat), 3.4K, 3.0K, 2.4K, 2.0K (AI beat); writer ≤ 2.3K.''',
        '''- YouTube Shorts on the backlash: 15.9K `i3eIjtCIDok`, 7.7K, 7.5K, 3.4K, 3.0K, 2.4K. The AI line: 3.8K `dYRoA7FvYzg`, 704 `qlcKqsVbCJw`.
  Asmongold's "burning the entire thing down": 2.0K `czUB9yMxIzs`. Writer ≤ 2.3K. (Every count: `api/s*.json`, one file per search.)''', 'shorts')
s = rep(s, '- Our channel: GTA 6 lane =', '''- Closest AW winner and loser: "Saying Goodbye To GTA 5" 368,639 (an emotional farewell, not news: no shared mechanism) and
  "GTA 6 GOTY Confirmed?!" 26,734 (a streamer-verdict compilation: the same build pattern as A2, cams + one question). A2 is closer to the
  loser. Our 500K+ winners are all celebrity emotion Shorts; none is drama or news.
- Our channel: GTA 6 lane =''', 'closest')
s = rep(s, '''**NOT max effort yet: (1) no line heard by ear (work-in-silence rule; ASR only), (2) no anchor/Topaz test on beat 4's soft window, (3) TikTok
search errored ("Something went wrong"), so TikTok proof is missing.** Everything else on the gate is done:''', '''**NOT max effort yet: (1) no line heard by ear (work-in-silence rule; ASR only), (2) no anchor/Topaz test on beat 4's soft window, (3) TikTok
search errored ("Something went wrong"), so TikTok proof is missing, (4) Instagram reel VIEW counts read for 1 reel only (likes and shares for
the rest), (5) Hasan's "truly psychotic" not found first-party, so it is not used.** The idea-run items (a 25-candidate kill log, 5 peer
channels) do not apply: this is one assigned topic, not an idea hunt. Done:''', 'stmt')
s = rep(s, 'Arc: **setup** GTA 6\'s most-loved side character', 'Arc: **setup** GTA 6\'s most-loved side character', 'arc')
open(p, 'w', encoding='utf-8').write(s)
print('pitch ok')

p = D + 'FACTS.md'
s = open(p, encoding='utf-8').read()
s = rep(s, 'Upload CONFIRMED; lines: see A7-heard', 'Upload CONFIRMED (lines: § D)', 'a7')
s = rep(s, '''Reported: he called the AI-replacement line "truly psychotic". | Uploads CONFIRMED; line: see A8-heard |''',
        '''His "truly psychotic" answered Asmongold's "burning the entire thing down / whenever these people get replaced" (third-party re-cut only); his answer to the AI line itself is D12 + D11 (first-party). | Uploads CONFIRMED; lines: § D |''', 'a8')
s = rep(s, 'Upload CONFIRMED; content: see A9-heard', 'Upload CONFIRMED; content: § D16', 'a9')
s = rep(s, '**Heard by us (filled in from the downloads):** see § D.', '**Lines from the downloads:** § D.', 'heard')
s = rep(s, '(filled in after transcription; every quoted line in PITCH.md must appear here with file + time)', '(every quoted line in PITCH.md appears here with file + time)', 'filled')
s = rep(s, '| A6 | Old TikTok clips of hers resurfaced on X around 22-24 Nov.', '| A6 | Old clips of hers (outlets call them TikToks; the one A2 uses is an Instagram post, A6a) resurfaced on X around 22-24 Nov.', 'a6')
s = rep(s, 'dog [muted] AI so that', 'dog [sh*t, muted in his upload] AI so that', 'dog')
s = rep(s, '(15 YouTube searches, `api/`)', '(17 YouTube searches; every count is in `api/s*.json`, one file per search)', 'count')
s = rep(s, '| D12 | Hasan |', "| D12 | Hasan (SARCASM: mocking Asmongold's position; preceded by \"It's great, man. It's great.\" 58.9-61.3) |", 'd12')
s = rep(s, '| D1 | Lexie Shoaibi (her own reveal Short) |', '| D1 | Lexie Shoaibi (her own reveal Short; A2 uses 4.71-9.99) |', 'd1')
open(p, 'w', encoding='utf-8').write(s)
print('facts ok')
