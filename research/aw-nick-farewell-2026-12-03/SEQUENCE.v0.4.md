# NickEh30 Part 3: "Family Friendly Nick's Final Day" (AW Short): TEXT SEQUENCE (v0.4, 3 Dec, NOT built)

> Status: research + text only. Nothing built, nothing in Premiere, nothing listened to (silence rule: every "who says it"
> below is read from words, frames and captions, never heard).
> v0.4 = v0.3 (`SEQUENCE.v0.3.md`: the large-v3 re-time + every fix from `COLD-READ-1.md`) + every fix from `COLD-READ-2.md` (the
> cold read of v0.3) + three streamer beats found after v0.3 (Valkyrae, Typical Gamer, Nogla: § 0a).
> **Words and times: WhisperX large-v3 + word alignment** (`asr/lv3/<window>.wav.words.json`, run 3 Dec 10:25-11:10 PKT, file times
> in `asr/lv3/`, under `.asr-lock` + `gpu.lock`; this machine's clock is PKT = UTC+5). Times = **VOD seconds** of `v2946220229`
> "FAMILY FRIENDLY GTA 6! (Final Day)", which started 1 Dec 15:46:31 UTC and ran 33,321 s (`tw/vod_2946220229_meta.txt`: epoch
> 1796139991, upload_date 20261201). Clip and YouTube times = seconds in the file named in the beat.
> **Window mapping (cold-read 2 L2):** the six VOD word windows `w31040 / w31225 / w31820 / w32210 / w32880 / w33090` are
> sample-identical slices of `asr/vodtail_30300.wav`, so **VOD second = window name + file time**, with no offset. The offsets in
> `asr/align_sections.txt` apply only when a VOD second is mapped into a VIDEO section file: file t = VOD s − the section's true
> start (v31040 / v31820 / v32210 / v32860 start 0.015 s early; **`clips/nickvod_2946220229_v31225-31290.mp4` starts at 31225.963**).
> The build snaps every edge to the envelope (±0.05 s). Loudness per beat: `asr/beat_lufs.txt`.
> **Timelines are computed, not typed:** `tools/timeline.py` → `asr/timeline.txt`. Each slot = the exact source duration of its
> windows. A pause that is kept is written INTO the windows (it is room tone after a word, never the next word).

## 0. What Affan asked for, and what the files can and cannot show

"nick eh 30 ends gta 6 marathon short, emotional but funny, the fact he got so much attention while doing all the things no
one expected from him, include other streamer reactions on him ending it, include his actual massacre bits, keep it
sentimental."

- **No streamer reaction to him ENDING the marathon was found, and the search cannot prove there is none.**
  - Twitch: the 7-day clip lists of 13 reactor channels, searched by title (`tw/clips7d_*.txt`). The last Nick-titled reactor
    clip is 29 Nov 17:21 UTC ("kai cenat reacts to nick getting wild in gta 6"). Title search misses reactions whose clip title
    doesn't name Nick: Lacy's IG reaction (30 Nov) has no Nick-titled Twitch clip. Jason's list ends 30 Nov 20:21 UTC, before
    the Final Day. xQc, CaseOh and `clips7d_joebart.txt` returned 0 clips (listing failed); Joe is covered by
    `clips7d_joe_bartolozzi.txt` (197 clips).
  - YouTube search s10 (after 1 Dec 22:00 UTC): 1 hit, a 1,471-view news Short (`api/v03_2.json`). s11 (after 2 Dec):
    `api/s11_after2dec.json`.
  - Instagram / X / TikTok (`IG-LOG.md`): the farewell was posted by NEWS pages only (X @scubaryan_ 6,334,389 views; IG brgaming
    74.3K likes; IG livestreamtv_ 69K likes). The `#nickeh30gta6` top grid has nothing newer than 2 Dec 04:29 UTC.
  - **Every streamer upload published after the farewell was pulled and read where the pace allowed (§ 0a): none mentions the
    ending.** The closest thing is the next day: Typical Gamer (16.4M subscribers) and Nogla (7.42M) both posted "playing GTA 6
    as Nick" videos on 2 Dec, 7 minutes apart.
- **What exists, captioned as what it is (never as a reaction to the farewell):**
  - to him **during the run**:
    - **Valkyrae**, the loudest critic, on her stream: "He's like the most family-friendly guy ever and he is doing the most
      insane sh*t I've ever seen." On the Wine About It podcast with QTCinderella (the podcast's own IG post `DgLWfkYs1KC`, 25 Nov,
      "Nickeh30 has gone EVIL 😭"): "And you know what's the biggest surprise? Nick Eh 30's behavior." Her X post about the
      backlash is dated 11/28/26 on screen ("I've followed Nickeh30 for YEARS and he has ALWAYS done family friendly content...",
      `frames/yt_xI-AkEEhFc_s1390_4s.jpg`). All three are inside Nogla & Terroriser's 3 Dec video (§ 0a). The drama around it was
      the 30 Nov runner-up pitch "They Called NickEh30 EVIL" (Asmongold "GTA 6 just started a witch hunt.." 3.03M, Jynxzi 2.09M,
      xQc 184K: `../aw30-gta6/SOURCES.md` row 2, `../aw30-gta6/PITCH.md` § 6);
    - Jason ("Somebody check on Nick", locator Short `Qi_Bn9NitAY` 574,543, uploaded 29 Nov 00:36 UTC);
    - the B&W "terror" meme of Nick played on Kai Cenat's stream (Twitch clip `318016835`, created 24 Nov 17:48:57 UTC per
      `../aw30-gta6/nick/api/tw_kaicenat.txt` line 52: epoch 1795542537); Clix IG 85.3K, Lacy IG 352.7K;
  - **said at an unknown time**: Joe Bartolozzi defending him ("Peak Bart" Short `9oT33G3dUB0` 27,274, posted 2 Dec 01:24:22 UTC,
    22.5 min after the Final Day ended; his VOD is not located, `tw/joe_vods.txt` has no dates);
  - to him **finishing the STORY** (both uploaded before the Final Day began): Joe Bart on his *relationship* ending
    (`dGlkFgwdCCk`, 770,555, 1 Dec 02:09 UTC; Joe's first words are "I didn't watch Nick Eh 30's ending, but I watched... like,
    relationship ending"; a second locator is JBTclips `2ituxNve1Q4` 78,086); xQc (`YoHV-7HrcfY`, 57,671, 1 Dec 02:40 UTC) argues
    with Nick's own review audio played on his stream (Nick: "story wise, the Last of Us Part Two is better. However, GTA 6 as a
    whole is probably the best game I've played of all time", `asr/lv3/xqc.wav.lines.txt` 39.24-65.36 and 99.21-120.03), without
    naming him; 8 swear words by plain match (9 counting "cuck"); predates the Final Day: **xQc is OUT**;
  - **the day after** the marathon ended (2 Dec): Typical Gamer, "I'm not Typical Gamer anymore. I'm Typical Eh 30, and you will
    respect me."; Nogla, "I'm taking inspiration from my favorite GTA 6 YouTuber, Nick Eh 30." Neither mentions the ending;
  - to the **end of the marathon**: only Denny, a commentator, not a streamer (`wSpcgCERXqA`, 27,445).
- **The Kai voice is NOT Kai's (cold-read 1 H5):** the "Yo... Nick, what the hell?" words (kai clip 20.34-25.75) are burned into
  the TikTok edit in the same caption style as Nick's own stream's live captions ("always family friendly", "to help strangers";
  the same style is on his Final Day clip `frames/nickCrazy_1s.jpg`), so that audio was on Nick's stream, not Kai's mic. **v0.1's
  beat 11 is dropped.** Kai's stream stays as an add-back picture only (the meme on his stream).
- **"Ends" = ends the MARATHON, not GTA 6.** His words at 33040-33063: "I'm still gonna play GTA... I'll probably play it in
  December again... GTA Online"; the Reaper line ends "...is over. For now." (32964.53-32976.57). The refreshed VOD list
  (`tw/nick_vods_refresh.txt`, 3 Dec ~10:25 PKT) still ends at the Final Day: **14 GTA 6 streams in a row** (`v2932380541`
  "DROPS ON - FAMILY FRIENDLY GTA 6!" → `v2946220229`), which matches his "14 days in a row"; together they last 535,848 s =
  **148.8 hours**, 10.6 h a stream on average (`asr/gta6_hours.txt`). No card or title says he quit GTA.

### 0a. Streamer uploads published after the farewell (2 Dec 01:01:52 UTC)
| Upload | Published (UTC) | Numbers (file) | Read | Finding |
|---|---|---|---|---|
| Typical Gamer, "I Became Nick Eh 30 in GTA 6..." `8jdUtLm5oPM` (description: "free roam (no spoilers)"; 31:39 long) | 2 Dec 18:53:45 (epoch 1796237625) | 53,157 views; channel 16,400,000 subscribers (`clips/yt/8jdUtLm5oPM.info.json`) | 0:00-2:00 pulled, large-v3 (`asr/lv3/typgam.wav.words.json`; frames `yt_8jdUtLm5oPM_4s.jpg`, `_0-12_2fps.jpg`) | his own GTA 6 free roam "as Nick" (a tank, his Bugatti). Opens: "I'm not typical gamer anymore. I'm typical [Eh 30]... and you will respect me." (0.211-1.752, 2.952-4.313, 8.475-9.635). **Used: A + B** |
| Nogla, "Playing GTA 6 Like Nick Eh 30!" `2E1eh9IrIKA` | 2 Dec 19:00:34 (epoch 1796238034) | 31,006 views; channel 7,420,000 subscribers (`clips/yt/2E1eh9IrIKA.info.json`) | 0:00-2:00 pulled, large-v3 (`asr/lv3/nogla.wav.words.json`; frames `yt_2E1eh9IrIKA_4s.jpg`, `_0-18_1fps.jpg`) | his own GTA 6 play "as Nick": "I'm taking inspiration from my favorite GTA 6 YouTuber, Nick Eh 30. I'm gonna try and basically look for every single opportunity to be a psychopath in this game..." (11.881-23.007). His "should I say, Dai [Eh 30]" pun (4.978-7.799) is misheard by large-v3 ("Dahi de Nikkei 30"): not used. A SpongeBob insert at ~2-5 s: never used. **Used: B** |
| Nogla & Terroriser React, "Nick Eh 30 GTA 6 Drama, Cheating Potato Streamer & More!" `_xI-AkEEhFc` | 3 Dec 00:01 | 70,247 (`api/v01_2.json`) | 0:00-2:00 and the "GTA 6 got people mad?" chapter (21:10-30:51): 21:10-25:10 pulled + large-v3 (`asr/lv3/nogterr*.wav.words.json`, `frames/yt_xI-AkEEhFc_*`); 25:10-30:51 = queue 6, see the note under this table | the chapter is the mid-run CONTROVERSY, not the ending: the Wine About It clip (Valkyrae alone in frame, `_s1270` 26.0-31.0; wide shot with the B&W Nick meme inset 32-37), Valkyrae's stream (`_s1390` 7.6-29.5), her 11/28/26 X post (`_s1390` ~68-80), a Terroriser parody of it, and their own takes (f-words throughout). At `_s1390` 113-118 one of them says "speaking of normal people, I did talk to Nick Eh 30, of course he's..." **Used: Valkyrae's stream line in A + B** |
| Joe Bart Files, "Joe Bart Reacts To NickEh30's Terrible GTA VI Ending" `kTnh0xZ2oUA` | 2 Dec 12:59 | 26,481 (`api/v01_1.json`) | pull failed (format) | by title, the STORY ending again (same reaction as `dGlkFgwdCCk`?) |
| Clipper Shorts in `api/s11_after2dec.json`, checked by title only: YoRico "Lacey couldn't believe How evil NickEh30 is" `ScRw83s2-VI` (2 Dec 12:10, 17,016, `api/v04_1.json`); Scalp_Clips "Jynxzi Realizes Nick Eh 30 Is Barely Progressing" `P1r1p0evJFk` (2 Dec 18:30, 23,880); BalrightClips "Jynxzi Caught NickEh30 Dangling A Car" `y-TGg2-j86M` (2 Dec 03:00) | 2 Dec | as listed | title only | the titles name gameplay moments, not the farewell |
| YourRAGE on the "stats of chaos" (X @yohomieallen_, `IG-LOG.md`) | 3 Dec | 533 views | not pulled | reacts to the stats, by the post text |

Queue 6 note (TNN 25:10-30:51): (filled in when `clips/yt/queue6.log` lands; until then "I did talk to Nick Eh 30" is an open lead).

## 1. The arc (all three variants)

He planned one casual day and streamed 14 days in a row, 148.8 hours. The family-friendly Fortnite guy became the internet's "Vice
City Reaper", and even Valkyrae said so. On the Final Day his last to-do item was a body avalanche off a mountain; the whole truck
rolled off the mountain instead, and he forgot his own villain name laughing. Then he thanked everyone ("What a run. I didn't even
expect GTA to blow up that much."), and the next day a 16.4M-subscriber YouTuber was playing GTA 6 as him. **Funny first,
sentimental last.** Nick is the subject of every beat; the streamers only ever talk about him.

## 2. VARIANT A: "The final to-do list" (RECOMMENDED; 52.16 s; chronological; his motto twice)

Layout default (as Part 2): TOP = the game (1080x960 crop of the stream frame), BOTTOM = Nick's cam over a blurred twin, label
`NICKEH30`; head lock on every jump cut of his cam (memory: head steady across cuts). Green-screen farewell: full-height face crop,
never more than ~4 s of face without an overlay (memory: face cam max 4 s). Streamer beats: their own cam, full height, name label.
**Voice over another picture = cam cropped out** (no lip-sync break). The "Code NickEh30" lower third and EH badge on his cam are
promo frames: plate or crop them in every beat. Beat numbers follow v0.1 (beats 3, 5, 10 are add-backs, beat 11 is dropped;
V, 11b and TG are streamer beats). Captions = the large-v3 words exactly (spelling fixes in brackets).

| # | tl (s) | picture (source) | words (Nick unless named) | in → out (VOD s unless named; large-v3 word edges) | notes |
|---|---|---|---|---|---|
| 1 | 0.00-1.78 | `v31040-31100`: the dump truck on the highway, his cam | "This is the final thing on my to-do list." | 31066.27 → 31068.05 | **Hook card on frame 1, held to 2.0 s (into beat 2):** `FAMILY FRIENDLY GTA 6: FINAL DAY` (his own stream title, `tw/vod_2946220229_meta.txt`), "FINAL DAY" coloured. Captions from frame 1 |
| 2 | 1.78-4.36 | `v31225-31290` (video file starts at 31225.963): the big orange dump truck climbing a forest road at dusk, his cam (`frames/vod_31225_2s.jpg`) | "I'm going to collect bodies and dump them off the mountain." | 31258.33 → 31260.91 | "Because" (31258.07-31258.31) is outside the window, so the caption starts "I'm going to" |
| 4 | 4.36-7.56 | `v31820-31930`: Jason (his character) carries a woman over his shoulder to the truck at dusk (~31832-31840) | "Sorry ma'am, it's part of the mission. The family friendly mission." | 31834.43 → 31837.63 | the comic thesis of the run, in his words. "quick" ends 31833.39 (1 s before the in) |
| 6 | 7.56-10.59 | `v32210-32320`: loading bodies into the truck bed at night, Nick laughing | "I never backed down, I never gave up. I told you guys." | 32307.50 → 32310.53 | **bookend 1:** his life motto, said over the body pile. Very dark at 32306: lift in the grade, never in the plan |
| 7 | 10.59-16.23 | `v32860-33321`: the truck full of bodies on the summit at night, his cam grinning | "The Vice City Reaper ends his spree..." + "...now." | 32897.20 → 32902.08 + 32904.68 → 32905.44 | the 3.2 s pause before "Now." is cut to 0.60 s of room tone after "spree." (ends 32901.48). Loud continuous room/game audio around "now": the build checks the out on the envelope |
| 8a | 16.23-20.09 | same | "Let's wiggle it. Oh, no, no, no, no, no, no." (six "no") | 32929.06 → 32932.92 | the truck tips over the edge (4 fps: over the edge 32932.25-32933.0) |
| 8b | 20.09-25.17 | same: ONE continuous window: tumbles front-up 32933.0-32935.75 (sparks ~32935-32936), wheels-up 32936.75-32937.75, on its side from 32938.0 | no words: his own laughter | 32932.92 → 32938.00 | **no cut inside the roll** (cold-read 1 H1). Full-size check done (`frames/full_roll_stack.jpg`): no body or blood in frame, dark but readable. The cut to 8c is a stated time cut to the aftermath (11.42 s later) |
| 8c | 25.17-29.79 | same: the wreck at the bottom in the dark trees; his cam grinning | "And just like that, the Vice City... Murderer... what's my name again?" | 32949.42 → 32956.31, pauses trimmed: after "that" 1.12 → 0.35 s, after "city" 1.60 → 0.70 s (his search for the word stays), after "Murderer" 1.00 → 0.40 s | **the payoff:** he forgets his own nickname, laughing. "Murderer" is his word, not a censor word |
| 8d | 29.79-31.15 | same | "It ended just like that." | 32957.79 → 32959.15 | |
| 9 | 31.15-34.42 | green screen, full face | "Every night... I'll go through [TikTok] and I'll just like look at all the funny memes" | 33118.68 → 33119.39 + 33121.90 → 33124.46 | 0.25 s of room tone kept after "night" (ends 33119.14; "like" starts 33119.86). The second window drops "like I'll end the stream and I'll just sit here, I'll go through twitter". Caption keeps "like" (cold-read 1 M2) |
| V | 34.42-39.64 | Valkyrae on her stream: her own cam, alone in frame, mouth moving on these words (`frames/yt_xI-AkEEhFc_s1390_14-32_1fps.jpg`); locator = Nogla & Terroriser `clips/yt/_xI-AkEEhFc_s1390.mp4` (section 23:10-25:10) | **VALKYRAE:** "He's like the most family-friendly guy ever and he is doing the most insane sh*t I've ever seen." | section 24.294 → 29.515 | label `VALKYRAE`. **The thesis of the Short, from the loudest critic, said half-laughing.** Caption "sh*t", audio as is (AW precedent: Kai's "that sh*t was beautiful", HUB.md line 965; a bleep is his call). Who says it: read from frames, Nogla's own cam inset (bottom left) is still. Her stream date is not located; the controversy is dated during the run by her X post (11/28/26 on screen) and the Wine About It IG post (25 Nov). Picture is soft (her stream inside TNN's box, ~1225 px wide): crop to the box; the build cuts from her own VOD if located. **Pile-on risk** (the 30 Nov pitch's flag): only this amused line is used, never her "evil inherent behavior" or "killing women" lines; a no-Valkyrae fallback is in the defaults |
| 11b | 39.64-41.07 | Jason's stream, his own cam (locator: Streamer Central Short `clips/yt/Qi_Bn9NitAY.mp4`, "Jason Reacts to NickEh30 Playing GTA 6", 574,543, uploaded 29 Nov) | **JASON:** "Somebody check on Nick." | Short 42.93 → 44.36 | label `JASONTHEWEEN · DURING THE RUN`. **Who says it:** the clipper's word-by-word captions sit on Jason's half (top) at 40-43 s ("YEAH NAH", "PURE EVIL", "NESS", "CHECK ON", `frames/yt_Qi_Bn9NitAY_1s.jpg` row 5); Nick's clip lines are captioned in the bottom half in another style. **Condition (cold-read 2 M4):** the Short's lower half replays Nick's clip with its burned "SUCK MY D*CK MATE" caption at 40-44 s, so its audio under Jason's line may carry that NPC line. 11b is used only from Jason's own VOD (not located), or after the build checks the Short's audio at 42.93-44.36 by ear and hears Jason alone. Otherwise 11b is OUT (A = 50.73 s) |
| 12 | 41.07-44.13 | green screen, full face | "What a run. I didn't even expect GTA to blow up that much." | 33142.41 → 33145.47 | the tweet's line, verified in his VOD. "I'm" (33145.49, the start of "I'm not even going to lie") is 0.02 s after the out: envelope snap |
| 13 | 44.13-46.08 | **overlay, not his face** (breaks the green-screen run at 3.06 s): his 14 GTA 6 stream titles stack up from `tw/nick_vods_refresh.txt` ("DROPS ON - FAMILY FRIENDLY GTA 6!" → "(Day 6)" ... "(Day 13)" → "(Final Day)"), a counter to `148.8 HOURS` (`asr/gta6_hours.txt`) | Nick (voice over): "I was going to stream it for a day and kind of see how it goes." | 33180.98 → 33182.93 | "thing." ends 33180.96, 0.02 s before the in: envelope snap (cold-read 1 L4). The graphic sits in the top two-thirds, so the captions stay where they are |
| TG | 46.08-48.85 | Typical Gamer's video (`clips/yt/8jdUtLm5oPM.mp4`, uploaded 2 Dec): his GTA 6 game + his cam inset; his cam zoomed full height from ~8.5 s (`frames/yt_8jdUtLm5oPM_0-12_2fps.jpg`) | **TYPICAL GAMER:** "I'm Typical [Eh 30]... and you will respect me." | 2.952 → 4.563 + 8.475 → 9.635 | label `TYPICAL GAMER · 2 DEC`. **The day after he ended it, a 16.4M-subscriber YouTuber renamed himself after him** (subscribers from `clips/yt/8jdUtLm5oPM.info.json`). 0.25 s of room tone kept after "a30" (ends 4.313; nothing until "and" at 8.475). Caption "Typical Eh 30" (large-v3 "a30"). These 12 s are a "COMING UP..." teaser: the title text is burned in at ~0.5-3.5 s (plate it), and the build finds the same moment later in his 31:39 video for a cleaner cam. His own video and cam, so his mic |
| 14 | 48.85-52.16 | green screen, full face; end on his face | "And I hope you guys never back down, never give up, and keep on being amazing." | 33283.94 → 33284.41 + 33285.38 → 33288.22 | **bookend 2.** 0.25 s of room tone kept after "I" (ends 33284.16; "hope" starts 33285.38). "All" starts 33288.24, 0.02 s after the out: envelope snap. The outro promo ("Never Give Up" car, Please & Thank You, CODE NICKEH30) starts between 33289.5 and 33290.0 (`frames/vod_33260-33321_2fps.jpg`); his "Keep on being awesome, A-Team... Peace!" (33290.19-33293.07) plays over it and is not used |

**Defaults (A):**
- Length 52.16 s (`asr/timeline.txt`). If it must be shorter: TG becomes an add-back (−2.77 s → 49.39), then 8d out (−1.36 s →
  48.03). The roll (8b) is never cut inside.
- **Subscribe prompts (README § 12: ~35-45 % and ~70-80 %, never on a label card, the payoff or the last 3 s):** prompt 1 at
  17.29-20.09 s (33 %), over 8a's "Let's wiggle it... no, no, no", gone as the roll starts; prompt 2 at 41.07-43.87 s (79 %), over
  beat 12 (no label card; the payoffs are 8c and 14).
- No music bed. Captions: whole line, subtle rise. Every streamer beat carries its name label; nothing in the Short says or implies
  that a streamer reacted to the farewell (cold-read 1 H6).
- **No-Valkyrae fallback** (if Affan wants no critic in it, for the pile-on risk): V out, beat 10 (Kai's stream, below) in, and
  Jason's whole line → 52.16 − 5.22 + 1.78 + 2.77 = 51.49 s.
- **Add-backs (each OUT by default):**
  - beat 3, "Like a body avalanche." (31281.22 → 31282.44, +1.22 s; "Yeah," 31281.08-31281.20 is outside), after beat 2;
  - beat 5, the hikers (between 4 and 6, +3.50 s): "Just act normal." (31897.90 → 31898.82) + "Don't mind me. Just inspecting."
    (31915.82 → 31918.40), Jason (his character) at the truck while hikers walk past (~31912-31919). Adults at 1 fps
    (`frames/hikers_31885-31930_1s.jpg`); **a full-size minors check is owed before it goes in**. The fight after 31920 is never used;
  - beat 10, the meme on Kai Cenat's stream (after 9, +1.78 s): `../aw30-gta6/nick/clips/kaicenat_318016835.mp4` 1.0 → 2.8 (B&W
    shop-robbery frames, no burned caption in frames 1-12; `frames/kai_318016835_1s.jpg`) under Nick's "...the black and white
    with the terror music." (33128.66 → 33130.44; "cuts" ends 33128.64); label `ON KAI CENAT'S STREAM · 24 NOV`; blur the viewer
    count (30,474) and the chat column; cover the TikTok watermark; no Kai audio. Nick's B&W inset face stays on screen under his
    own voice: the accepted exception to "voice over another picture = cam cropped out" (cold-read 1 M1);
  - "Ladies and gentlemen." before beat 7 (32893.90-32895.86, +1.96 s);
  - Jason's whole line in 11b: "Yeah nah bro, this is pure evil-ness. Somebody check on Nick." (40.16-44.36, +2.77 s; "Holy sh-"
    38.48-39.34 stays out);
  - Valkyrae's podcast line instead of her stream line: "And you know what's the biggest surprise? Nick [Eh 30]'s behavior."
    (Wine About It, `_xI-AkEEhFc_s1270.mp4` 27.875 → 30.936, 3.06 s, −2.16 s vs V; she is alone in frame with her mouth moving,
    `frames/yt_xI-AkEEhFc_s1270_26-52_1fps.jpg`; "game." ends 27.735, 0.14 s before the in). Dated (25 Nov), cleaner words, less
    on-thesis;
  - **the Final Day penthouse jump** as a "that morning" beat before beat 1 (it happened ~5.3 h into the stream,
    `tw/clip_offsets.txt`: `nick_tw_nickCrazy` ends at VOD ~19207).
    - Proof: X @419twizzz "throwing an elderly woman into spinning helicopter blades" 3,205,078 (`IG-LOG.md`); YouTube YoRico
      "NickEh30 just created a SCARY killing method" `MaDRmGyoPTw` 688,874 (`clips/yt/MaDRmGyoPTw.info.json`; frames
      `frames/yt_MaDRmGyoPTw_1s.jpg` = this exact beat); IG fan reel `Dgdlp3kuh3b` 38.7K views. **Freshness: already a 688,874
      Short**, so it is an add-back only.
    - Words in order (`clips/nick_tw_nickCrazy_1730676914.mp4`, large-v3): "I gotta see, I don't want to throw her in the wrong
      direction. Screw it, I'm doing it." (8.09-11.05) → "It's not throwing, it's not throwing!" (13.26-14.57) → "Yes! We did
      it. I don't care, we did it." (16.82-19.64). Picture: over the rail ~18, the fall past the tower 19-21, the helicopter pool
      21-22, a red-tinted pool 23, a B&W pool 24, "wasted" from 25 (`frames/nickCrazy_1s.jpg`).
    - **The frames do NOT show the woman going into the blades**: no caption claims it. The pool frames show a red-tinted body
      (frame-by-frame check owed). This clip carries Nick's burned LIVE captions (lagging ~6 s): plate them.

## 3. VARIANT B: "The Reaper cold open" (51.29 s; attention-led; the most streamer voices)

| # | tl (s) | picture | words | in → out | notes |
|---|---|---|---|---|---|
| 7 | 0.00-5.64 | as A beat 7 | "The Vice City Reaper ends his spree... now." | as A | cold open. Card: `FAMILY FRIENDLY GTA 6: FINAL DAY` |
| 13 | 5.64-7.59 | green screen, full face | "I was going to stream it for a day and kind of see how it goes." | as A | 1.95 s of face, then the montage |
| 10h | 7.59-11.91 | Final Day massacre montage, cam cropped, ~1.4 s each: the penthouse fall (`nick_tw_nickCrazy` 18-23, burned live captions plated); the buggy ramming a man off a lookout (`nick_tw_execMethod` ~4); the dump truck climbing (A beat 2's picture) | Nick (voice over): "We've been streaming 10-hour streams every single day for, what, 14 days in a row now." | 33099.92 → 33104.24 | |
| V | 11.91-17.13 | as A | **VALKYRAE:** "He's like the most family-friendly guy ever and he is doing the most insane sh*t I've ever seen." | as A | label `VALKYRAE` |
| Joe | 17.13-21.40 | Joe's own cam (locator: "Peak Bart" Short `clips/yt/9oT33G3dUB0.mp4`, 27,274, posted 2 Dec 01:24 UTC; `frames/yt_9oT33G3dUB0_1s.jpg`) | **JOE BARTOLOZZI:** "Let's not act like it's crazy to kill people in a game about killing people." | Short 13.267 → 18.974, with "killing" (aligned 16.551-18.494) kept at 0.50 s | label `JOE BARTOLOZZI` (no date: when he said it is in no file, cold-read 2 M5). The 1.94 s on "killing" may be a pause the aligner stretched the word over (the clipper's "K*LLING" caption shows only at frame 16, cold-read 2 L12): the build reads the envelope; if it is a pause, cut it to 0.25 s; if it is a held vowel and it can't be cut cleanly, keep it whole (+1.44 s). "Like," starts 18.994, 0.02 s after the out. His f-word (7.36-7.72) is outside. The build cuts from Joe's own VOD (not located). Loudness −27.9 LUFS (`asr/beat_lufs.txt`): ~+10 dB at the mix. Placed after Valkyrae it plays as a debate: **no card says he is answering her** |
| 11b | 21.40-22.83 | as A | **JASON:** "Somebody check on Nick." | as A | same condition as A |
| 8a-8d | 22.83-37.75 | as A | as A | as A | the wiggle → the unbroken roll → "the Vice City... Murderer... what's my name again?" → "It ended just like that." |
| 12 | 37.75-40.81 | green screen, full face | "What a run. I didn't even expect GTA to blow up that much." | as A | 3.06 s of face |
| Nog | 40.81-45.21 | Nogla's video (`clips/yt/2E1eh9IrIKA.mp4`, uploaded 2 Dec): his GTA 6 game + his cam inset (a Nick photo pops into the cam box at ~16 s: Nogla's own edit) | **NOGLA:** "...taking inspiration from my favorite GTA 6 YouTuber, Nick [Eh 30]." | 12.301 → 16.704 | label `NOGLA · 2 DEC`. "I'm" (11.881-12.041) left out for a clean in (0.26 s gap). His own video, so his mic |
| TG | 45.21-47.98 | as A | **TYPICAL GAMER:** "I'm Typical [Eh 30]... and you will respect me." | as A | |
| 14 | 47.98-51.29 | as A | "And I hope you guys never back down, never give up, and keep on being amazing." | as A | |

- Subscribe prompts: 22.83-25.63 s (45 %, over 8a, before the roll at 26.69) and 37.75-40.55 s (74 %, over beat 12).
- If 11b is OUT (its condition): 49.86 s.
- Not used in B: the stats receipt (`clips/nick_tw_stats_2240643153.mp4`: "Civilians killed, 523." 14.20 → 15.96, "Civilians"
  starts 16.02; "People on Twitter saying I got 500,000 kills." 22.48 → 24.64, "crazy." ends 22.46; never "That's not a lot",
  which follows "Enemies killed, 793"). It is **not fresh**: four stats Shorts exist (`VawK_eTTaZA` "Family Friendly Nick's Final
  GTA 6 Stats" 20,416, `hh7xI5M4aB4` "...Killed 523 Civilians" 26,788, `y4-qNXTuiXI` 7,295 and `TEvampIIpNg` 5,706, all in
  `api/v02_1.json`) plus the X @Kick_Champ card 50,513. Add-back only.
- Not used anywhere: Joe on the relationship ending (`dGlkFgwdCCk`: two f-words at 6.33-7.01 and 11.40-11.66 per large-v3, both
  also burned into its captions; and it predates the Final Day). The Nick line inside that Short ("You know what? I got family
  friendly to go on. I don't got time for this. Let's continue.", 30.45-33.49) is an insert from Nick's own earlier stream placed
  by the clipper, NOT an answer to Joe. Joe's first sentence in the Peak Bart Short ("...watching Nick Eh 30 play the game and
  they're like, yeah, I really just think this guy's a psychopath.", 2.514-5.958; "This" starts 5.978) repeats what Valkyrae
  already says. Denny: narration over Nick, the role Part 2 rejected. Valkyrae's "kicking animals... killing women" list
  (Wine About It `_s1270` 42.655-50.961): a charged list about a real person, never used.

## 4. VARIANT C: "His own top pick" (46.42 s; NO streamer beat; pure Nick)

| # | tl (s) | picture | words | in → out | notes |
|---|---|---|---|---|---|
| Q | 0.00-8.90 | Final Day, his own cam over the truck on the highway (`v31040-31100`; the picture he was on when he said it, so no throw is implied, cold-read 1 M4) | reading chat: "What family-friendly rampage has been most memorable? When we were throwing bodies off the top of the hotel. That was so funny. Like, just the animation and the screaming was great." | 31072.42 → 31081.32 | one window ("hotel." ends 31076.74 and "That" starts 31076.76, too tight to cut). "Alright," starts 31081.34, 0.02 s after the out. Card: `FAMILY FRIENDLY GTA 6: FINAL DAY`. The slowest open of the three |
| 1 | 8.90-10.68 | **voice over the truck climbing at dusk** (a 1.78 s range of `v31225-31290` with the truck in view, picked from `frames/vod_31225_2s.jpg` at the build; cam cropped), NOT the highway shot: beat 1 was said 6 s before Q in the same continuous shot, so its own picture would rewind (cold-read 2 L11) | "This is the final thing on my to-do list." | as A | |
| 2, 4, 6, 7, 8a-8d | 10.68-40.05 | as A | as A | as A | beat 3 out |
| 12 | 40.05-43.11 | **overlay, not his face:** the 14-stream title stack and `148.8 HOURS` (as A beat 13) | Nick (voice over): "What a run. I didn't even expect GTA to blow up that much." | as A | breaks the green-screen run (12 + 14 would be 6.4 s of face) |
| 14 | 43.11-46.42 | green screen, full face | "And I hope you guys never back down, never give up, and keep on being amazing." | as A | |

- Subscribe prompts: 16.46-19.26 s (35 %, over beat 6) and 38.69-41.49 s (83 %, over 8d and the start of 12; the ~70-80 % band
  falls on the roll and the payoff 8b-8c, so it moves later, like Affan's own 84 % on Harry Diana, README § 12).

## 5. Variants compared

| | A (recommended) | B | C |
|---|---|---|---|
| Hook | his own line + his title "FINAL DAY": a clear premise and an open question (will the plan work?) | the strongest single line, but "Vice City Reaper" needs context to land | a chat question + his answer: intimate, slowest (8.9 s) |
| Funny | one story with a payoff: the truck rolls and he forgets his own villain name; then "Typical Eh 30" | montage + critic + defender: more voices, less story | same story as A |
| Sentimental | the farewell + motto bookend (said over a body pile, then to his fans) + "one day" over his 14 stream titles | "one day → 14 days" is the clearest "attention" frame | ends like A |
| Streamer voices | 3: Valkyrae, Jason (during the run), Typical Gamer (the day after) | 5: Valkyrae, Joe Bartolozzi, Jason, Nogla, Typical Gamer | 0 |
| A reaction to him ENDING it | none (none found anywhere, § 0); Typical Gamer is the day after, not about the ending | none; Nogla + Typical Gamer the day after | none |
| Fresh vs Parts 1-2 | all Final Day + Valkyrae + Jason + Typical Gamer. Part 1 (`../../projects/nickeh30-family-friendly-gta6/BRIEF.md`: Joe Bart on the bike/harpoon, Jynxzi, Tim, the swearing family, the PSYCHO menu) has none of them; it lists Typical Gamer's PRE-launch call with Nick as "checked, not used". Part 2 (`../aw30-gta6/nick/NICK-SEQUENCE.md` v1.5) has none of them and "nothing about Valkyrae/QT" (its G5) | same; Joe Bart is in Part 1 describing clips, here in a new role (defending him) | the "hotel" memory is a callback in a new role (his own pick) |
| Risk | the payoff picture is dark (night); Valkyrae's and Jason's own VODs not located (soft locator pictures); 11b's audio condition; the Valkyrae pile-on risk; 52 s is long | the most third-party sources, none of their own VODs located; Joe is quiet (−27.9 LUFS); the pile-on risk is bigger with critic + defender | misses the reactions part of the ask |

## 6. Gate statements (PITCH-CHECKLIST § 0), for Variant A

| Gate | Result | Evidence |
|---|---|---|
| G1 Quotable image | PASS | "I'm going to collect bodies and dump them off the mountain" (31258); "Sorry ma'am, it's part of the mission, the family friendly mission" (31834); "the Vice City... Murderer... what's my name again?" (32949); Valkyrae's "the most family-friendly guy ever... the most insane sh*t I've ever seen"; "I'm Typical Eh 30, and you will respect me" |
| G2 What's on screen | PASS | the act itself, on his stream: the truck climbing (`frames/vod_31225_2s.jpg`), bodies carried to the truck (`frames/vod_31820_4s.jpg`), the truck tumbling off the slope (`frames/vod_32925-32965_1s.jpg`, `frames/full_roll_stack.jpg`), his face for the farewell (`frames/vod_33260-33321_2fps.jpg`); each streamer on their own cam |
| G3 Tone | PASS | he is crying with laughter through the finale, then plain and warm on the green screen; Valkyrae is half-laughing as she says it (`frames/yt_xI-AkEEhFc_s1390_14-32_1fps.jpg`, 24-29 s); no chat-show laugh |
| G4 Freshness | PASS for the finale and the streamer beats, ENTRY TAX for the farewell and the drama | dump-truck lane: Shorts under 2K (max 1,921, `api/v03_1.json`); IG `body avalanche gta`: No results. The farewell is already a 333,998 narrator Short (`uslwUkEiJdk`, Ben Esherick, `api/v04_1.json`) plus Denny 27,445 and IG brgaming 74.3K likes. The Valkyrae drama: covered on IG by news/meme pages 28-29 Nov (`IG-LOG.md`), drama Shorts ≤ 26K (`../aw30-gta6/PITCH.md` § 6). Typical Gamer's "Typical Eh 30": no IG post in the top grid. **Our join** (the to-do list → the truck rolls → he forgets his name → Valkyrae → "what a run" → 14 streams → Typical Gamer the next day → his motto twice) was not found as a Short |
| G5 Facts | PASS | the farewell is on his own VOD (`v2946220229`); "14 days" is his own words and matches the 14 streams in `tw/nick_vods_refresh.txt` (148.8 h, `asr/gta6_hours.txt`); "ends" = ends the marathon (33040-33063, "for now"); every streamer beat is labelled by name, plus "during the run" or "2 Dec" only where a file dates it |
| Judgment | PASS | the viewer's judgment, in real comments: "Stopping before all his PG Sponsors leave him😂" (IG brgaming, 1,687 likes); "They call him the vice city butcher" (IG, 61,178 likes); "Bro plays the game for what it represents and he gets critiqued for it" (IG wineaboutit420, 90 likes); Jason: "Somebody check on Nick." Reversed in his own voice: the "Reaper" thanks everyone and signs off with "never back down, never give up" |
| Shape | F-frame not checked | one subject, one day, a setup (his to-do list) and a payoff (it fails, then he thanks everyone). Flagged like Part 1: not matched against F1-F7 |
| Source quality | PASS with notes | VOD sections 1920x1080 at 60 fps (ffprobe); Final Day clips 2560x1440 at 60 fps; Typical Gamer / Nogla / TNN pulls 1920x1080 (`clips/yt/queue4.log`, `queue5.log`), but Valkyrae is a stream inside TNN's box and Typical Gamer's cam is a small inset until ~8.5 s: both soft, own VODs not located. Integrated loudness per beat (`asr/beat_lufs.txt`): −15.1 (A7, measured as one span with the 3.2 s pause) to −22.0 (A6) LUFS, except A9 −25.6 (second window only) and Jason −23.0 (measured on the Short's mix); V −15.4, TG −12.4 / −12.3, Nogla −20.1 (the bottom of `asr/beat_lufs.txt`; each is a YouTube mix, so music or game audio under the voice is possible: the build checks by ear). One static gain per beat at the build. No music under his voice in the VOD windows: measured only, nothing heard. Minors: none in A's default beats; the beat-5 hikers (add-back) are adults at 1 fps, full-size check owed. The anchor test was NOT run |
| Proof | PASS for the topic, thin per beat | X @scubaryan_ farewell 6,334,389 views / 101,293 likes; X @ayeejuju "will go down in history" 524,806 (`IG-LOG.md`); YouTube farewell narrator 333,998; IG farewell 74.3K + 69K likes. The attention itself: a non-gaming POV skit using Nick's face as the top "criminal profile", "The vice city butcher" `zPxqNBWk42c` 1,149,225 (`clips/yt/zPxqNBWk42c.info.json`); the Valkyrae drama's reactions, Asmongold 3.03M and Jynxzi 2.09M (`../aw30-gta6/SOURCES.md` row 2); Jason's reaction Short 574,543; Typical Gamer's video 53,157 in ~16 h. The finale beat itself: unproven (no Short over 2K, no IG reel found) |
| His rules | PASS | no music bed; two subtle subscribe prompts inside README § 12's bands; streamer face cams labelled, never blurred; no chat or viewer count in A's default beats (Kai's, the one with both, is an add-back with blurs); no censor words in A ("sh*t" captioned with an asterisk, AW precedent; Joe's, xQc's and TNN's f-words stay out); time words match a 3-4 Dec post ("Final Day" = 1 Dec, his title; "2 DEC" = Typical Gamer's upload date); face ≤ ~4 s without an overlay (beat 13 is an overlay) |
| **Why it's interesting** | — | The family-friendly Fortnite guy spent his last GTA day trying to dump a truck of bodies off a mountain, the whole truck rolled off instead, he forgot his own villain name laughing, Valkyrae called it the most insane thing she'd seen, then he thanked his fans like a proud dad after 148.8 hours, and the next day Typical Gamer was playing as him |

## 7. Prediction (locked, unchanged since v0.1) + title

- **Anchors (each with its file):** Part 1, 82,785 (`presets/youtube-shorts/abundance-wisdom/HUB.md` line 518, the 30 Nov
  RESULTS block); Part 2's own lock, centre 75K (`HUB.md` line 492); the farewell lane's best Short, 333,998 (`api/v04_1.json`);
  AW's own sentimental precedent, "Saying Goodbye To GTA 5", 368,639 (`HUB.md` line 585); the drama runner-up's own lock, 70K
  (`../aw30-gta6/PITCH.md` § 6).
- **Lock (Variant A):** centre 70K, range 20K-300K, **P(≥ 500K) ≈ 5 %**.
  - Why not higher: the farewell is 2 days old and already covered (333,998); the Valkyrae drama was covered 25-30 Nov.
  - Why not lower: our finale is fresh, and the farewell topic proved itself at 6.3M on X.
  - Not a reason to move the lock: the "what's my name again?" payoff, Valkyrae's line and Typical Gamer (all unproven as Shorts),
    the dropped Kai voice.
- **5K pre-mortem:** posted after the news cycle (4 Dec+), the hook reads as another "Nick is evil" clip, the dark night picture
  loses the swipe, and 52 s is too long.
- **5M pre-mortem:** the truck roll + the forgotten name land as the funniest fail of the run, Valkyrae's line gives non-gamers the
  stakes, and the motto bookend gets shared as "end of an era".
- **Title (≤ 5 words, default):** **Family Friendly Nick's Final Day** (5 words, 32 characters). Close to an existing Short,
  "Family Friendly Nick's Final GTA 6 Stats" (`VawK_eTTaZA`, 20,416): the shared 4 words are his own stream title, the topic
  differs. Runner-up: **Family Friendly Nick's Last Mission** (5 words, 35 characters; from his own "the family friendly mission",
  beat 4). Rejected: "The Vice City Reaper Retires" (he is not retiring from GTA: "for now").

## 8. Open before the build

- Full-size frame checks still owed: the beat-5 hikers (minors) and the penthouse pool (gore under "wasted"), only if those
  add-backs are used. The roll (8b) is done and clean.
- Who-says-it is read from frames and captions for Jason, Valkyrae and Typical Gamer; the build confirms each by ear (the build
  session, not this one). 11b's audio condition (above) comes first.
- Own VODs not located: Valkyrae (V), Jason (11b), Joe Bartolozzi (B), and Typical Gamer's full-video moment (TG). The clipper /
  reaction videos are locators only.
- TNN 25:10-30:51 (queue 6): the lead "I did talk to Nick Eh 30, of course he's..." (§ 0a note). `kTnh0xZ2oUA` not pulled
  (format failure).
- V, TG and Nogla are measured off YouTube mixes (`asr/beat_lufs.txt`); whether anything plays under the voice is a by-ear check at the build.
- The Valkyrae pile-on risk: his call (the no-Valkyrae fallback is in A's defaults).
- **Edges within ≤ 0.06 s of a neighbouring word (the build snaps each on the envelope):** beat 2 in ("Because" ends 31258.31);
  beat 3 in ("Yeah," ends 31281.20); 8a in ("it." ends 32929.04); beat 9 second in ("twitter" ends 33121.88); beat 9 out ("of"
  starts 33124.50); beat 10 in ("cuts" ends 33128.64); beat 12 out ("I'm" starts 33145.49); beat 13 in ("thing." ends 33180.96);
  beat 14 out ("All" starts 33288.24); Joe outs 5.958 ("This" 5.978) and 18.974 ("Like," 18.994); stats out 15.96 ("Civilians"
  16.02) and in 22.48 ("crazy." ends 22.46); C's Q out 31081.32 ("Alright," 31081.34); beat 7 "now" (loud room audio); V in
  (24.294; "It's..." ends 23.254, clear).
