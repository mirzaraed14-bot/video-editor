# NickEh30 Part 3: "Family Friendly Nick's Final Day" (AW Short): TEXT SEQUENCE (v0.3, 3 Dec, NOT built)

> Status: research + text only. Nothing built, nothing in Premiere, nothing listened to (silence rule: every "who says it"
> below is read from words, frames and a silent measurement, never heard).
> v0.3 = large-v3 re-time (v0.2) + every fix from the cold read `COLD-READ-1.md` (on v0.1, which is kept as `SEQUENCE.v0.1.md`).
> **Words and times: WhisperX large-v3 + word alignment** (`asr/lv3/<window>.wav.words.json`, run 3 Dec 10:25-10:52 PST (file times in `asr/lv3/`) under
> `.asr-lock` + `gpu.lock`). Times = **VOD seconds** of `v2946220229` "FAMILY FRIENDLY GTA 6! (Final Day)", which started
> 1 Dec 15:46:31 UTC and ran 33,321 s (`tw/vod_2946220229_meta.txt`: epoch 1796139991, upload_date 20261201).
> **Section offsets (`asr/align_sections.txt`):** file time = VOD second − the section's true start: v31040 / v31820 / v32210 /
> v32860 start 0.015 s early (31039.985 ...); **v31225-31290 starts 0.963 s LATE (31225.963)**. The build snaps every edge to the
> envelope (±0.05 s). Loudness per beat: `asr/beat_lufs.txt`.

## 0. What Affan asked for, and what the files can and cannot show

"nick eh 30 ends gta 6 marathon short, emotional but funny, the fact he got so much attention while doing all the things no
one expected from him, include other streamer reactions on him ending it, include his actual massacre bits, keep it
sentimental."

- **No streamer reaction to him ENDING the marathon was found, and the search cannot prove there is none.**
  - Twitch: the 7-day clip lists of 13 reactor channels, searched by title (`tw/clips7d_*.txt`). The last Nick-titled reactor
    clip is 29 Nov 17:21 UTC ("kai cenat reacts to nick getting wild in gta 6"). Title search misses reactions whose clip title
    doesn't name Nick: Lacy's IG reaction (30 Nov) has no Nick-titled Twitch clip. Jason's list ends 30 Nov 20:21 UTC, before
    the Final Day. xQc and CaseOh returned 0 clips (listing failed).
  - YouTube search s10 (after 1 Dec 22:00 UTC): 1 hit, a 1,471-view news Short. s11 (after 2 Dec): `api/s11_after2dec.json`.
  - Instagram / X / TikTok (`IG-LOG.md`): the farewell was posted by NEWS pages only (X @scubaryan_ 6,334,389 views; IG brgaming
    74.3K likes; IG livestreamtv_ 69K likes). The `#nickeh30gta6` top grid has nothing newer than 2 Dec 04:29 UTC.
  - **Streamer uploads published AFTER the farewell (2 Dec 01:01 UTC), checked as far as the pace allowed:** see § 0a.
- **What exists, captioned as what it is (never as a reaction to the farewell):**
  - to him **during the run**: Jason ("Somebody check on Nick", locator Short `Qi_Bn9NitAY` 574,543, uploaded 29 Nov); Joe
    Bartolozzi defending him ("Peak Bart" Short `9oT33G3dUB0` 27,274, uploaded 2 Dec); the B&W "terror" meme of Nick played on
    Kai Cenat's stream (Twitch clip `318016835`, created 24 Nov 17:48:57 UTC per `../aw30-gta6/nick/api/tw_kaicenat.txt`:
    epoch 1795542537); Clix IG 85.3K, Lacy IG 352.7K;
  - to him **finishing the STORY** (both uploaded before the Final Day began): Joe Bart on his *relationship* ending
    (`dGlkFgwdCCk`, 770,555, 1 Dec 02:09 UTC; Joe's first words are "I didn't watch Nick Eh 30's ending, but I watched... like,
    relationship ending"; a second locator is JBTclips `2ituxNve1Q4` 78,086); xQc on his review (`YoHV-7HrcfY`, 57,671, 1 Dec
    02:40 UTC): **xQc is OUT**: his first 2 minutes are his own GTA / Last of Us rant (9 swear words by count), no line about Nick
    (`asr/lv3/xqc.wav.lines.txt`);
  - to the **end of the marathon**: only Denny, a commentator, not a streamer (`wSpcgCERXqA`, 27,445).
- **The Kai voice is NOT Kai's (cold-read H5, now settled by the files):** the "Yo... Nick, what the hell?" words (kai clip
  20.34-25.75) are burned into the TikTok edit in the same caption style as Nick's own stream's live captions ("always family
  friendly", "to help strangers"; the same style is on his Final Day clip `frames/nickCrazy_1s.jpg`), so that audio was on
  Nick's stream, not Kai's mic. A silent MFCC comparison (`asr/lv3/voicecmp.txt`) also puts it furthest from Nick's own voice in
  the same clip (cosine −0.51, the lowest pair in the table). Whoever it is, it is not Kai: **v0.1's beat 11 is dropped.** Kai's
  stream stays as a picture only (the meme on his stream).
- **"Ends" = ends the MARATHON, not GTA 6.** His words at 33040-33063: "I'm still gonna play GTA... I'll probably play it in
  December again... GTA Online"; the Reaper line ends "...is over. For now." (32964.53-32976.57). The refreshed VOD list
  (`tw/nick_vods_refresh.txt`, 3 Dec ~10:25 PST) still ends at the Final Day: **14 GTA 6 streams in a row** (`v2932380541`
  "DROPS ON - FAMILY FRIENDLY GTA 6!" → `v2946220229`), which matches his "14 days in a row". No card or title says he quit GTA.

### 0a. Streamer uploads published after the farewell (content checked only where pulled)
| Upload | Published (UTC) | Views (file) | Checked | Finding |
|---|---|---|---|---|
| Nogla & Terroriser React, "Nick Eh 30 GTA 6 Drama, Cheating Potato Streamer & More!" `_xI-AkEEhFc` | 3 Dec 00:01 | 70,247 (`api/v01_2.json`) | 0:00-2:00 (`asr/lv3/nogterr.wav.lines.txt`); chapter "GTA got people mad" 21:10-30:51 being pulled (queue 5) | cold open teases it: "Nick Eh 30 is scaring the f*** out of me." (23.74-25.86); "God, it's a video game... It's not real." (33.40-36.04). See the queue-5 note at the end of § 0a |
| Typical Gamer, "I Became Nick Eh 30 in GTA 6..." `8jdUtLm5oPM` | 2 Dec 18:53 | 50,528 (`api/v01_2.json`) | 0:00-2:00 (queue 4) | see the queue-4 note at the end of § 0a |
| Nogla, "Playing GTA 6 Like Nick Eh 30!" `2E1eh9IrIKA` | 2 Dec 19:00 | 30,140 (`api/v04_1.json`) | 0:00-2:00 (queue 4) | see the queue-4 note at the end of § 0a |
| Joe Bart Files, "Joe Bart Reacts To NickEh30's Terrible GTA VI Ending" `kTnh0xZ2oUA` | 2 Dec 12:59 | 26,481 (`api/v01_1.json`) | pull failed (format) | by title, the story ending again (same reaction as `dGlkFgwdCCk`?) |
| YourRAGE on the "stats of chaos" (X @yohomieallen_, `IG-LOG.md`) | 3 Dec | 533 views | not pulled | reacts to the stats, by the post text |

Queue notes: (filled in below this line when the pulls land)

## 1. The arc (all three variants)

He planned one casual day and streamed 10-hour days for 14 days. The family-friendly Fortnite guy became the internet's "Vice City
Reaper". On the Final Day his last to-do item was a body avalanche off a mountain; the whole truck rolled off the mountain instead,
and he forgot his own villain name laughing. Then he thanked everyone: "What a run. I didn't even expect GTA to blow up that much."
**Funny first, sentimental last.** One subject in every beat: Nick.

## 2. VARIANT A: "The final to-do list" (RECOMMENDED; ~48.5 s; chronological; his motto twice)

Layout default (as Part 2): TOP = the game (1080x960 crop of the stream frame), BOTTOM = Nick's cam over a blurred twin, label
`NICKEH30`. Green-screen farewell: full-height face crop. **Voice over another picture = cam cropped out** (no lip-sync break).
The "Code NickEh30" lower third and EH badge on his cam are promo frames: plate or crop them in every beat.
Beat numbers follow v0.1 (beat 5 is now an add-back, beat 11 is dropped, 11b is new). Captions = the large-v3 words exactly.

| # | tl (s, est.) | picture (source) | words (Nick unless named) | in → out (VOD s unless named; large-v3 word edges) | notes |
|---|---|---|---|---|---|
| 1 | 0.00-1.95 | `v31040-31100`: the dump truck on the highway, his cam | "This is the final thing on my to-do list." | 31066.27 → 31068.05 | **Hook card on frame 1:** `FAMILY FRIENDLY GTA 6: FINAL DAY` (his own stream title, `tw/vod_2946220229_meta.txt`), "FINAL DAY" coloured. Captions from frame 1 |
| 2 | 1.95-4.70 | `v31225-31290` (**true start 31225.963**): the big orange dump truck climbing a forest road at dusk, his cam (`frames/vod_31225_2s.jpg`) | "I'm going to collect bodies and dump them off the mountain." | 31258.33 → 31260.91 | "Because" (31258.07-31258.31) is outside the window, so the caption starts "I'm going to" |
| 3 | 4.70-6.05 | same | "Like a body avalanche." | 31281.22 → 31282.44 | "Yeah," (31281.08-31281.20) is outside the window |
| 4 | 6.05-9.40 | `v31820-31930`: Jason carries a woman over his shoulder to the truck at dusk (~31832-31840) | "Sorry ma'am, it's part of the mission. The family friendly mission." | 31834.43 → 31837.63 | the comic thesis of the run, in his words. The tail of "quick" ends 31833.39 (1 s before the in). The dog line before it is not used |
| 6 | 9.40-12.55 | `v32210-32320`: loading bodies into the truck bed at night, Nick laughing | "I never backed down, I never gave up. I told you guys." | 32307.50 → 32310.53 | **bookend 1:** his life motto, said over the body pile. Very dark at 32306: lift in the grade, never in the plan |
| 7 | 12.55-18.20 | `v32860-33321`: the truck full of bodies on the summit at night, his cam grinning | "The Vice City Reaper ends his spree..." + "...now." | 32897.20 → 32901.48 + 32904.68 → 32905.44 | the 3.2 s pause before "now" is cut to ~0.6 s. Loud continuous room/game audio around "now": the build checks the out on the envelope |
| 8a | 18.20-22.15 | same | "Let's wiggle it. Oh, no, no, no, no, no, no." (six "no") | 32929.06 → 32932.92 | the truck tips over the edge (4 fps, cold read: over the edge 32932.25-32933.0) |
| 8b | 22.15-27.25 | same: ONE continuous window: tumbles front-up 32933.0-32935.75 (sparks ~32935-32936), wheels-up 32936.75-32937.75, on its side from 32938.0 | no words: his own laughter | 32932.92 → 32938.00 | **no cut inside the roll** (cold-read H1). Full-size check done (`frames/full_roll_stack.jpg`): no body or blood in frame, dark but readable. The cut to 8c is a stated time cut to the aftermath (11.4 s later) |
| 8c | 27.25-31.90 | same: the wreck at the bottom in the dark trees; his cam grinning | "And just like that, the Vice City... Murderer... what's my name again?" | 32949.42 → 32956.31, pauses trimmed: after "that" 1.12 → 0.35 s, after "city" 1.60 → 0.70 s (his search for the word stays), after "Murderer" 1.00 → 0.40 s | **the payoff:** he forgets his own nickname, laughing. "Murderer" is his word, not a censor word |
| 8d | 31.90-33.50 | same | "It ended just like that." | 32957.79 → 32959.15 | |
| 9 | 33.50-36.75 | green screen, full face | "Every night... I'll go through TikTok and I'll just like look at all the funny memes" | 33118.68 → 33119.25 + 33121.90 → 33124.46 | out after "night" moved to 33119.25 (cold-read H3: "night" runs to ~33119.15-33119.25). Caption keeps "like" (cold-read M2) |
| 10 | 36.75-38.60 | the meme on Kai Cenat's stream: kai clip **1.0 → 2.8** (B&W shop-robbery frames, no burned caption in frames 1-12; `frames/kai_318016835_1s.jpg`) | Nick (voice over): "...the black and white with the terror music." | 33128.66 → 33130.44 | label `ON KAI CENAT'S STREAM · 24 NOV`. **Blur the viewer count under his cam (30,474) and the chat column**; cover the TikTok watermark; plate any EH / Code mark from Nick's inset. No Kai audio is used |
| 11b | 38.60-40.15 | Jason's stream, his own cam (locator: Streamer Central Short `clips/yt/Qi_Bn9NitAY.mp4`, "Jason Reacts to NickEh30 Playing GTA 6", 574,543, uploaded 29 Nov) | **JASON:** "Somebody check on Nick." | Short 42.93 → 44.36 | label `JASONTHEWEEN · DURING THE RUN`. **Whose mic:** his mouth moves on these words in the frames (`frames/yt_Qi_Bn9NitAY_1s.jpg`, top half 40-44 s) and the voice measures unlike Nick's (`asr/lv3/voicecmp.txt`: −0.05 to −0.48 against four Nick spans). Read, not heard. The build cuts it from Jason's own VOD (not located): under this line the Short's lower half carries a burned profane caption from Nick's clip |
| 12 | 40.15-43.30 | green screen, full face | "What a run. I didn't even expect GTA to blow up that much." | 33142.41 → 33145.47 | the tweet's line, verified in his VOD. "I'm not even going to lie" (33145.49-33148.17, a 1 s drawl) is cut |
| 13 | 43.30-45.35 | same | "I was going to stream it for a day and kind of see how it goes." | 33180.98 → 33182.93 | "thing." ends 33180.96, 0.02 s before the in: the build snaps the in to the envelope (cold-read L4) |
| 14 | 45.35-48.55 | same, end on his face | "And I hope you guys never back down, never give up, and keep on being amazing." | 33283.94 → 33284.20 + 33285.38 → 33288.22 | **bookend 2.** The 1.2 s pause after "And I" is cut. "All" starts 33288.24, 0.02 s after the out: the build checks the envelope. The outro promo ("Never Give Up" car, Please & Thank You, CODE NICKEH30) starts ~33290 (`frames/vod_33260-33321_2fps.jpg`); his "Keep on being awesome, A-Team... Peace!" (33290.19-33293.07) plays over it and is not used |

**Defaults (A):**
- Length ~48.5 s. If it must be shorter: 8b ends at 32936.75 (−1.25 s), then drop beat 3 (−1.35 s).
- Subscribe prompts at ~12.55 s (cut 6 → 7) and ~33.50 s (cut 8d → 9), on cuts (README § 12).
- No music bed. Captions: whole line, subtle rise. The hook card holds 0-2 s. Reaction beats carry a "DURING THE RUN" or dated
  label, so nothing in the Short reads as a reaction to the farewell (cold-read H6).
- **Add-backs (each OUT by default):**
  - beat 5, the hikers (between 4 and 6, +3.75 s): "Just act normal." (31897.90 → 31898.82) + "Don't mind me. Just inspecting."
    (31915.82 → 31918.40), Jason at the truck while hikers walk past (~31912-31919). Adults at 1 fps
    (`frames/hikers_31885-31930_1s.jpg`); **a full-size minors check is owed before it goes in**. The fight after 31920 is never used;
  - "Ladies and gentlemen." before beat 7 (32893.90-32895.86, +2 s);
  - Jason's whole line in 11b: "Yeah nah bro, this is pure evil-ness. Somebody check on Nick." (40.16-44.36, +2 s);
  - **the Final Day penthouse jump** as a "that morning" beat before beat 1 (it happened ~5.3 h into the stream,
    `tw/clip_offsets.txt`: `nick_tw_nickCrazy` ends at VOD ~19207).
    - Proof: X @419twizzz "throwing an elderly woman into spinning helicopter blades" 3,205,078 (`IG-LOG.md`); YouTube YoRico
      "NickEh30 just created a SCARY killing method" `MaDRmGyoPTw` 688,874 (`clips/yt/MaDRmGyoPTw.info.json`; frames
      `frames/yt_MaDRmGyoPTw_1s.jpg` = this exact beat); IG fan reel `Dgdlp3kuh3b` 38.7K views. **Freshness: already a 688,874
      Short**, so it is an add-back only.
    - Words in order (`clips/nick_tw_nickCrazy_1730676914.mp4`, large-v3): "I gotta see, I don't want to throw her in the wrong
      direction. Screw it, I'm doing it." (8.09-11.05) → "It's not throwing, it's not throwing!" (13.26-14.57) → "Yes! We did
      it. I don't care, we did it." (16.82-19.64). Picture: over the rail ~18, the fall past the tower 19-21, the helicopter pool
      21-22, "wasted" 23 (`frames/nickCrazy_1s.jpg`).
    - **The frames do NOT show the woman going into the blades**: no caption claims it. "Wasted" shows a red-tinted body in the
      pool (frame-by-frame check owed). This clip carries Nick's burned LIVE captions (lagging ~6 s): plate them.

## 3. VARIANT B: "The Reaper cold open" (~49 s; attention-led; the most reactor voices)

1. **0-5.65**: beat 7 as a cold open: "The Vice City Reaper ends his spree... now." Card: `FAMILY FRIENDLY GTA 6: FINAL DAY`.
2. **5.65-7.75**: beat 13: "I was going to stream it for a day and kind of see how it goes."
3. **7.75-12.25**: voice over a Final Day massacre montage, cam cropped: "We've been streaming 10-hour streams every single day
   for, what, 14 days in a row now." (33099.92-33104.24; "now" ends 33104.24). Montage, ~1.5 s each: the penthouse fall
   (`nick_tw_nickCrazy` 18-23, burned live captions plated); the buggy ramming a man off a lookout (`nick_tw_execMethod` ~3-6);
   the dump truck climbing the forest road (beat 2's picture).
4. **12.25-23.30**: the attention, every voice labelled `DURING THE RUN`.
   - (a) beat 10: the meme on Kai Cenat's stream under Nick's "...the black and white with the terror music." (1.8 s)
   - (b) **JOE BARTOLOZZI defends him** (locator: "Peak Bart" Short `clips/yt/9oT33G3dUB0.mp4`, 27,274, 2 Dec; Joe's own cam,
     frames `frames/yt_9oT33G3dUB0_1s.jpg`): "...watching Nick Eh 30 play the game and they're like, yeah, I really just think
     this guy's a psychopath." (2.51-5.96) → "Let's not act like it's crazy to kill people in a game about killing people."
     (13.27-18.97; "killing" is drawn out 16.55-18.49, trim to ~0.5 s). His f-word (7.36-7.72) is outside both windows. Label
     `JOE BARTOLOZZI`. The build cuts it from Joe's own VOD (not located), never the clipper's Short (burned captions, zoom).
     Loudness −27.9 LUFS (`asr/beat_lufs.txt`): needs ~+10 dB at the mix.
   - (c) beat 11b, Jason: "Somebody check on Nick." (1.4 s)
   - Not used: Joe on the relationship ending (`dGlkFgwdCCk`: two f-words at 6.33-7.01 and 11.40-11.66 per large-v3, both also
     burned into its captions; and it predates the Final Day). The Nick line inside that Short ("You know what? I got family
     friendly to go on. I don't got time for this. Let's continue.", 30.45-33.49) is an insert from Nick's own earlier stream
     placed by the clipper, NOT an answer to Joe: usable only as his own line, located in his own VOD. Denny: narration over
     Nick, the role Part 2 rejected.
5. **23.30-27.40**: receipt, his own stats screen (`clips/nick_tw_stats_2240643153.mp4`, 2560x1440, VOD ~28948-29004):
   "Civilians killed, 523." (14.20 → 15.96; the next "Civilians" starts 16.02) → "People on Twitter saying I got 500,000
   kills." (22.48 → 24.64). "That's not a lot" (19.96-20.76) is NOT used: it follows "Enemies killed, 793". **Not fresh**: four
   stats Shorts exist (`VawK_eTTaZA` "Family Friendly Nick's Final GTA 6 Stats" 20,416 and `hh7xI5M4aB4` "...Killed 523
   Civilians" 26,788 in `api/v02_1.json`; `y4-qNXTuiXI` 7,295 and `TEvampIIpNg` 5,706 per COLD-READ-1 M5) plus the X
   @Kick_Champ card 50,513.
6. **27.40-42.70**: beats 8a-8d (the wiggle → the unbroken roll → "the Vice City... Murderer... what's my name again?" → "It
   ended just like that.").
7. **42.70-49.05**: beats 12 + 14.

## 4. VARIANT C: "His own top pick" (~48 s; NO reactor beat; pure Nick)

1. **0-9.10**: Final Day, his own cam over the truck on the highway (`v31040-31100`; the picture he was on when he said it, so
   no throw is implied, cold-read M4), reading chat: "What family-friendly rampage has been most memorable? When we were
   throwing bodies off the top of the hotel. That was so funny. Like, just the animation and the screaming was great."
   (one window 31072.42 → 31081.32; "hotel." ends 31076.74 and "That" starts 31076.76, too tight to cut, so the line stays
   whole). Card: `FAMILY FRIENDLY GTA 6: FINAL DAY`. The slowest open of the three.
2. **9.10-40.85**: beats 1, 2, 4, 6, 7, 8a-8d (beat 3 dropped for length).
3. **40.85-48.40**: beats 12 → 14 (beat 13 dropped for length).

## 5. Variants compared

| | A (recommended) | B | C |
|---|---|---|---|
| Hook | his own line + his title "FINAL DAY": a clear premise and an open question (will the plan work?) | the strongest single line, but "Vice City Reaper" needs context to land | a chat question + his answer: intimate, slowest (9 s) |
| Funny | one story with a payoff: the truck rolls and he forgets his own villain name | montage + defence + receipt: more bits, less story | same story as A |
| Sentimental | the farewell + motto bookend (said over a body pile, then to his fans) | "one day → 14 days" is the clearest "attention" frame | ends like A |
| Streamer voices | 1 (Jason, during the run) + Kai's stream as picture | 2 (Joe Bartolozzi, Jason, both during the run) + Kai's stream | 0 |
| A reaction to him ENDING it | none (none found anywhere, § 0) | none | none |
| Fresh vs Parts 1-2 | all Final Day + Jason + Kai's stream (neither is in Part 1's `NICK-SEQUENCE.md`; check Part 2's timeline at the build) | same + Joe; the stats are NOT fresh | the "hotel" memory is a callback in a new role (his own pick) |
| Risk | the payoff picture is dark (night); Jason's own VOD not located | Joe's and Jason's own VODs not located; Joe is quiet (−27.9 LUFS); the most cuts | misses the reactions part of the ask |

## 6. Gate statements (PITCH-CHECKLIST § 0), for Variant A

| Gate | Result | Evidence |
|---|---|---|
| G1 Quotable image | PASS | "I'm going to collect bodies and dump them off the mountain... like a body avalanche" (31258-31282); "Sorry ma'am, it's part of the mission, the family friendly mission" (31834); "the Vice City... Murderer... what's my name again?" (32949) |
| G2 What's on screen | PASS | the act itself, on his stream: the truck climbing (`frames/vod_31225_2s.jpg`), bodies carried to the truck (`frames/vod_31820_4s.jpg`), the truck tumbling off the slope (`frames/vod_32925-32965_1s.jpg`, `frames/full_roll_stack.jpg`), his face for the farewell (`frames/vod_33260-33321_2fps.jpg`) |
| G3 Tone | PASS | he is crying with laughter through the finale, then plain and warm on the green screen; no chat-show laugh |
| G4 Freshness | PASS for the finale, ENTRY TAX for the farewell | dump-truck lane: Shorts under 2K (`api/s06_dumptruck.json`); IG `body avalanche gta`: No results. The farewell is already a 333,998 narrator Short (`uslwUkEiJdk`, Ben Esherick, `api/v04_1.json`) plus Denny 27,445 and IG brgaming 74.3K likes. **Our join** (the to-do list → the truck rolls → he forgets his name → "what a run" → his motto twice) was not found as a Short |
| G5 Facts | PASS | the farewell is on his own VOD (`v2946220229`, `tw/vod_2946220229_meta.txt`); "14 days" is his own words and matches the 14 streams in `tw/nick_vods_refresh.txt`; "ends" = ends the marathon (33040-33063, "for now"); reaction beats labelled "during the run" |
| Judgment | PASS | the viewer's judgment, in real comments: "Stopping before all his PG Sponsors leave him😂" (IG brgaming, 1,687 likes); "They call him the vice city butcher" (IG, 61,178 likes); "how's his stream title still, FAMILY FRIENDLY GTA" (IG, 841); Jason: "Somebody check on Nick." Reversed in his own voice: the "Reaper" thanks everyone and signs off with "never back down, never give up" |
| Shape | F-frame not checked | one subject, one day, a setup (his to-do list) and a payoff (it fails, then he thanks everyone). Flagged like Part 1: not matched against F1-F7 |
| Source quality | PASS with notes | VOD sections 1920x1080 at 60 fps (ffprobe); Final Day clips 2560x1440. Integrated loudness per beat (`asr/beat_lufs.txt`): −15.1 (A7) to −22.0 (A6) LUFS, except A9 −25.6 and Jason −23.0; one static gain per beat at the build. No music under his voice in the VOD windows: measured only, nothing heard. Minors: none in A's default beats; the beat-5 hikers (add-back) are adults at 1 fps, full-size check owed. The anchor test was NOT run |
| Proof | PASS for the topic, thin per beat | X @scubaryan_ farewell 6,334,389 views / 101,293 likes; X @ayeejuju "will go down in history" 524,806 (`IG-LOG.md`); YouTube farewell narrator 333,998; IG farewell 74.3K + 69K likes. The attention itself: a non-gaming POV skit using Nick's face as the top "criminal profile", "The vice city butcher" `zPxqNBWk42c` 1,149,225 (`clips/yt/zPxqNBWk42c.info.json`); Jason's reaction Short 574,543. The finale beat itself: unproven (no Short over 2K, no IG reel found) |
| His rules | PASS | no music bed; two subtle subscribe prompts; streamer face cams labelled, never blurred; Kai's viewer count and chat blurred; no chat on Nick's own layout; no censor words in A (Joe's and xQc's swearing stays out); time words match a 3-4 Dec post ("Final Day" = 1 Dec, his title) |
| **Why it's interesting** | — | The family-friendly Fortnite guy spent his last GTA day trying to dump a truck of bodies off a mountain, the whole truck rolled off instead, he forgot his own villain name laughing, and then he thanked his fans like a proud dad |

## 7. Prediction (locked, unchanged since v0.1) + title

- **Anchors (each with its file):** Part 1, 82,785 (`presets/youtube-shorts/abundance-wisdom/HUB.md` line 518, the 30 Nov
  RESULTS block); Part 2's own lock, centre 75K (`HUB.md` line 492); the farewell lane's best Short, 333,998 (`api/v04_1.json`);
  AW's own sentimental precedent, "Saying Goodbye To GTA 5", 368,639 (`HUB.md` line 585).
- **Lock (Variant A):** centre 70K, range 20K-300K, **P(≥ 500K) ≈ 5 %**.
  - Why not higher: the farewell is 2 days old and already covered (333,998).
  - Why not lower: our finale is fresh, and the farewell topic proved itself at 6.3M on X.
  - Not a reason to move the lock: the large-v3 "what's my name again?" payoff (unproven) and the dropped Kai voice.
- **5K pre-mortem:** posted after the news cycle (4 Dec+), the hook reads as another "Nick is evil" clip, and the dark night
  picture loses the swipe.
- **5M pre-mortem:** the truck roll + the forgotten name land as the funniest fail of the run, and the motto bookend gets shared
  as "end of an era".
- **Title (≤ 5 words, default):** **Family Friendly Nick's Final Day** (5 words, 32 characters). Close to an existing Short,
  "Family Friendly Nick's Final GTA 6 Stats" (`VawK_eTTaZA`, 20,416): the shared 4 words are his own stream title, the topic
  differs. Runner-up: **Family Friendly Nick's Last Mission** (5 words; from his own "the family friendly mission", beat 4).
  Rejected: "The Vice City Reaper Retires" (he is not retiring from GTA: "for now").

## 8. Open before the build

- Full-size frame checks still owed: the beat-5 hikers (minors) and the penthouse pool (gore under "wasted"), only if those
  add-backs are used. The roll (8b) is done and clean.
- Jason's line is read as his from frames + measurement; the build confirms by ear (the build session, not this one).
- Own VODs not located: Jason (beat 11b) and Joe Bartolozzi (B's defence). The clipper Shorts are locators only.
- Edges the build checks on the envelope: 7 "now", 13 in, 14 out (each within 0.02-0.25 s of the next sound).
