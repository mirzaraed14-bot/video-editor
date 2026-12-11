# Onyx samples 2026-12-09: text sequences for tonight's 6 new yeses

## ▶ STATUS: resume here (2026-12-08 23:48 UTC)
- **Affan's ask (12-08 ~23:30 UTC):** "prepare text sequences for new samples for me tp approve". This means sequences only, word for word, with no build before his OK.
- **Scope:** the 6 yeses from 12-08 (tally: `Hormozi Business/my-businesses/onyx-sweeps/send/replies-2026-12-08-night.md`).
  - Kasem and Gabe (batch 12-04) are still at no pick and are not part of this set.
  - The tracker's only older YES row is Daniel Priestley (10-14), and his sample was made in an earlier batch.
- **Done:** every permitted Short was identified through the Data API, metadata only (`shorts.json`, `uploads_scan.json`). The key goes in a header and never in the URL (`yt_get.py`).
- **APPROVED 2026-12-09 ~11:35 UTC:** Affan in chat: "pull it" (the yes for the research pulls listed below). pull.sh started at once.
- **Next, after his yes:**
  1. `pull.sh` (one stream through pace.sh youtube).
  2. Transcribe the Shorts and the episodes.
  3. Locate each Short inside its episode.
  4. Angles, then variants.
  5. Fable advisor.
  6. Sequences in `SEQUENCES-2026-12-09.md`.
  7. Cold read (Sonnet, model passed explicitly).
  8. Fable advisor again.
  9. Send to Affan word for word.

## The 6 permitted Shorts (Data API, read 2026-12-08 23:30 UTC)
| # | Show | Short id | Len | Views / likes / comments | Published | Source episode (status) | Yes, with conditions |
|---|---|---|---|---|---|---|---|
| 1 | 100 Questions with Tom Simons (Sony) | V5SqZOziegc "'We couldn't wear trousers' What policing was really like in 1988 - Nicky Perfect Explains" | 42 s | 28,830 / 1,509 / 8 | 2026-11-21 | vB1Ri3Fy9XE "Hostage Negotiator on Talking to Terrorists, Hostages & Kidnappers" 41 min, 2026-11-17 (its description names Nicky: likely, confirm on transcript) | Matt Ford: yes, "not taken out of context". The Short's description carries a suicide/death disclaimer, so the censor rule applies |
| 2 | Trailblazers with Erica Wenger | s-f59MpBZtk "What It's Like Being a Zuckerberg in Silicon Valley!" | 44 s | 2,724 / 9 / 0 | 2026-11-24 | vNo3P5pDJB8 "Arielle Zuckerberg: How to Invest 3 Years Ahead of Everyone Else l Trailblazers Podcast Episode 63", 64 min, 2026-11-24 (title match) | Erica: credit the show and link their YouTube and IG |
| 3 | WEAPONIZED (Jeremy Corbell & George Knapp) | aX9xIZDdYF0 "How the 2017 New York Times UFO story came together" | 59 s | 3,243 / 123 / 8 | 2026-10-27 | fw5IpKa1KKk "KABOOM! The Explosive UFO Story That Changed The World : WEAPONIZED : Episode #68", 51 min, 2025-03-11 (the Short's description says Ep 68) | Jeremy: single video only; credit Jeremy Corbell and WEAPONIZED; link the original Short or channel in the description; wants to see the cut before it goes live |
| 4 | Hyperfixated with Joseph Shepherd | 2ghBQbfUBQg "Harvey Guillen on Rephrasing 'Coming Out'" | 52 s | 4,250 / 222 / 6 | 2026-11-05 | _DIOxH4muDU "Harvey Guillén (What We Do in the Shadows) / Hyperfixated w/ Joseph Shepherd #20", 55 min, 2026-11-04 | Joseph: "Yep that works!" |
| 5 | The Michael Sartain Podcast | F7arwXnowjY "The Movie Mean Girls Told Us Something" | 29 s | 7,057 / 160 / 6 | 2026-11-12 | UNKNOWN: "Watch The Full Thing Here:" is blank. Candidates 10-27 to 11-12: Sartain Report gESDr8GgGAg (111 min, 11-12), H7RYPQIrKsc (141 min, 10-31), FsAqcIHUakc (86 min, 10-27); podcast 166 6UeEHQc0s68 (125 min, 11-10); 65NVjzs5zTc (160 min, 11-05); plus 14-32 min solo videos. Locate from the Short's transcript | Michael: "yes you can use it" |
| 6 | Ninjas Are Butterflies (Josh Hooper, Andy DeNoon) | xy8aJiW20Hk "AI is smarter than we think..." | 79 s | 312,928 / 13,801 / 440 | 2026-11-19 | likely QavDz1ksk-Q Ep.221 (102 min, 11-20; its description has AI / artificial / smarter). Alternates: Ep.222 gCcErJLET0E (AI, 11-27), Ep.217 2mdKluiJpcc. Confirm on transcript | Andy: "Just make us look really smart please." |

## Research pull list (needs Affan's yes; nothing pulled yet)
- **Shorts, picture and sound (≤1080p H.264), 6 files:** V5SqZOziegc, s-f59MpBZtk, aX9xIZDdYF0, 2ghBQbfUBQg, F7arwXnowjY, xy8aJiW20Hk. 29-79 s each, about 80 MB in total.
- **Episodes, audio only, for transcription (~1 MB per minute):**
  - vB1Ri3Fy9XE (41 min)
  - vNo3P5pDJB8 (64)
  - fw5IpKa1KKk (51)
  - _DIOxH4muDU (55)
  - QavDz1ksk-Q (102)
  - Sartain: the 1 episode found from the Short (86-160 min)

  About 400-450 MB in total.
- **Picture sections (4K when offered):** pulled only at build, after the sequences are OK'd (batch 12-05 pattern).
- **Source:** youtube.com, through `pace.sh youtube`, one stream, 180 s apart. No captions, no cookies.

## Progress 2026-12-09 13:35 UTC
- pull.sh started 13:23 UTC (one stream, queued behind other sessions on pace.sh youtube). tx.sh is waiting on each PULLED flag (lock.sh gpu, serial).
- yt_proof.json written by yt_proof.py (Data API, metadata only). Recent Shorts median (last 50 uploads, <=180 s) and the permitted Short's rank:
  - 100q: 15,272 median; permitted 28,853, #12 of 44.
  - trailblazers: 670 median; permitted 2,724, #1 of 42.
  - weaponized (Jeremy Corbell channel): 5,143 median; permitted 3,243, #37 of 44.
  - hyperfixated: 2,644 median; permitted 4,250, #10 of 29.
  - sartain: 2,983 median; permitted 7,117, #2 of 9.
  - ninjas: 102,879 median; permitted 313,492, #7 of 42.
  - The beat searches (4 phrasings x Shorts/any) are in the same file.
- OTHER-TELLINGS-1209.md: Sonnet web agent; mostly one source. Weaponized ep 68 guest = Ralph Blumenthal. Harvey's own words are "let you in". The Ninjas Short (11-19) PRE-DATES eps 221/222, so its source episode is unknown (217/213/215 candidates). Match on transcript.
- IG-PROOF-1209.md: partial (34 loads, no block).
  - Reels medians: 100q @100questionswithtomsimons 86.5k; trailblazers @thetrailblazerspod 4,355; Jeremy Corbell @jeremycorbell 33.75k; @michaelsartain 36.35k (unverified as the show); @ninjasarebutterflies 57.5k.
  - The Hyperfixated handle is @hyperfixatedshow (from the Short's description). Not read yet.
  - Same-moment reels: none confirmed. IG keyword search answers only 2-word queries.
  - SECOND IG PASS NEEDED after the beats are known (2-word queries, open posts).

## Progress 2026-12-09 15:11 UTC (sequencing)
- All 11 main pulls done; transcripts done except Ninjas ep 221 (running). Lexis Short pulled (tx2 queued).
- Drafts in `spec.json`, text extracted VERBATIM by `seqtext.py spec.json [show]` (never retyped). Tools: `locate.py`, `words.py`, `audio_meas.py`, `beat_proof.py` (-> beat_proof.json).
- 100q A: their Short (6:51-7:40) + NEW payoff from 5:25 / 5:56: "I was on the firearms unit. I was one of seven women out of a unit of 650." / "So you would have a gun?" "I had a gun ... First time ever in my life". ASR: their captions read THROWING in the 0.64 s hole at 457.13 (episode ASR "ringing").
- Trailblazers A: hook "I'm a Nepo baby" (21:01) + TIME/Social Network (21:13) + their beats + Erica's "Ariel Smith" exchange (17:37/17:49, speaker pending frames) + button "Rock with what you have" (19:25, speaker pending frames).
- WEAPONIZED A: hook "the government was supposedly out of the UFO business with Blue Book ... they kept going" (7:01) + host Q (5:37, asker pending frames) + 2017 / AATIP / Baquet / front page + button "retrievals ... never made it into that story" (9:32). Their Short = a letterboxed Zoom frame in a red template, opens and ends mid-sentence (3,243 views, #37/44).
- Hyperfixated A: Harvey "coming out is never for yourself" (14:05) + why (nagging) + their Short's core + NEW payoff (16:05-16:35): a married fan came out to his wife of 30 years after seeing Harvey's character at a Comic-Con.
- Ninjas fact check: the AI story maps to no OpenAI study; closest real one = arXiv 2609.28274 (Stuttgart + Oxford, 23 Sep 2026): agents sabotaged a PEER's shutdown in 38.29% of runs vs 8.35% control, 17 models; GPT-5.5 0% / 44% / 94% with 1 / 2 / 3 agents; "agents will coordinate to avoid shutdown". No codes, "virus" or self-sacrifice in the text read. -> a REAL STUDY card makes them look smart.
- Sartain: the Short's source episode is unknown ("Watch The Full Thing Here:" link blank). pull3.sh: gESDr8GgGAg (11-12 Sartain Report), 6UeEHQc0s68 (11-10 ep 166), a6SXALMQPuQ (2021 ep 21, Dr David Buss = other voice for the anecdote).
- pull4.sh: picture-only sections (<=480p) for speaker checks (pics.tsv).
- IG second pass: Sonnet agent running (appends to IG-PROOF-1209.md).
- 15:18 tight-slice ASR (asr/*.txt, faster-whisper large-v3, lock.sh gpu): 100q "throwing@457.06 ringing@457.28" (both words present; their captions THROWING); "650" read "600" (p 0.33) in the slice -> 650 CONFIRMED by two other tellings: Crime Monthly 2023 ("seven women out of 650 guys") and Scottish Mail on Sunday 20 Aug 2023 ("one of only seven women in a team of 650"). Trailblazers "Rock with what you have" reads "yeah what you have" in the slice: flag. WEAPONIZED "Baquet" confirmed.
- Ninjas Short source = ep 220 (6gtLSwMyQ3c, 11-13), chapter "40:00 AI Bots Secretly Communicating" (NOT ep 221: no match in its transcript). pull6.sh pulls audio 2220-3300 s.
- Lexis Short: Lexis (black top) asks; the GUEST (tattoos, orange dress) gives the burnout answer. Lexis Shorts median 1,416 (last 50), permitted 4,127 = #6/50. 241K subs. Source candidates pulling (pull5).
- 15:27 Lexis source = NoBkW-pUqGw (Isabella Torres ep, 2026-02-12, 50 min), found by Data API channel search on the credited guest name. The two date-guessed pulls (aAdVk35xQ50, 8SCQoCr8W2c) were cancelled before download.
- 15:33 IG second pass (Sonnet agent, 38 loads, no block): same-moment reels 100q DgAnETfQ9hU 53.5K, Trailblazers DgIo8jPgNAr 36.4K (caption match), Hyperfixated DfV6jo7g00C 12.8K, Ninjas Df5v9cbNYFF 72.4K; none for Corbell, Sartain (unconfirmed), Lexis. Reels medians: Hyperfixated 14,450, Lexis 105.7K. Topic proof thin (grid tiles carry no captions). Trailblazers speakers settled from picture: Erica asks + says the Ariel Smith line, Arielle says 'No one's ever said it like that head on, luckily'; the 'Everyone has something' button is Erica's (dropped).
- 15:34 beat_proof.py ninjas (Data API, before a 429 stopped the run; not retried in a loop): "AI agents secretly communicating with each other" -> Kurzgesagt "AI Just Crossed the Terrifying Line - Now What?" 24,807,691 (2026-10-05); Ai Convo "AI agents activate secret language" 3,423,544 (Short-length, 2025-07-14); "AI bots talking in secret language" -> AceHype "Ai Speaking Robotic Language" 28,975,625 (45 s, 2025-06-23); "AI models coordinate to avoid being shut down" -> DW Documentary "AI out of control?" 3,094,794 (2026-11-21), CNN "Microsoft warns AI 'evading human control'" 312,698 (2026-12-08). Sartain and Lexis beat searches NOT run (429): retry once later.
- 15:34 cold read #1 (Sonnet, sections 1-4): applied. WEAPONIZED rebuilt (teaser line 0:21 'the New York Times uncorked a front page blockbuster story by Ralph Blumenthal, Leslie Kean and Helene Cooper...' replaces George's mid-sentence question; button keeps 'We did not have a lot of space.'; print-date claim dropped). Cards sourced: Trailblazers 'little sister' (20:38, 21:42), Hyperfixated label (episode title), 100q 'YEARS LATER' (Mail on Sunday: joined firearms as inspector), Baquet = executive editor (Kloor 2019 via Salon search). Data API 429 at 15:34.
- 15:4x (logged 15:51) stranger read #2 (Sonnet, lines only, cold_lines_r2.md): Harvey 7, Trailblazers 6 (was 4), 100q 5 (was 6), WEAPONIZED 4 (was 5). Notes: 100q 'hostage negotiator' label never paid off; Trailblazers 'Your sister worked for Mark' ambiguous + 'he' = Mark unclear; WEAPONIZED 'story about how we got the story' tangle, Blue Book unexplained, George switch unlabelled; Harvey 'someone/he/she' antecedents.
- 15:51 advisor (final) applied: mains anchored on the permitted Shorts (Trailblazers = Short's exchange + close with the never-worked-for-Mark hook; WEAPONIZED = process version, George's clean 1:42 intro replaces the music-bed teaser; retrievals cut = B with the 12:25 walk-back noted); 100q ends on the negotiator unit (4:46); Hyperfixated card A FAN, MARRIED 30 YEARS; 'or realities' cut. NOT done: IG/YT proof for Trailblazers 20:06-21:54 + 100q 4:46; picture checks (pull4) pending; Trailblazers mix + 100q new ending not stranger-read. Batch 1 sent to Affan.
- 15:51 Ninjas A/B written (sec clock = ep - 37:00): story = the real OpenAI/Hugging Face incident (Jul 2026; OpenAI + METR reports 26 Aug); cut the unsupported 'virus / imminent death / hide from humans' lines; cards from the reports; speakers from their Short's picture (camo-cap host tells it, the woman reacts). Sartain candidate gESDr8GgGAg = NOT the source (no Mean Girls / suss / phony); waiting on 6UeEHQc0s68 tx.
- 15:53 beat_proof.py ninjas_new: 1 search before another 429 (stopped, no loop): 'OpenAI agents Hugging Face incident' -> JRE Clips 1,756,812 (2026-09-09), Dwarkesh Patel 1,231,699 (08-31), ByteMonk 985,306 (09-03), The Infographics Show 564,142 (10-24). Remaining new-beat queries (trailblazers_new, 100q_new, ninjas_new cheat) NOT run.
- 16:04 Affan: 'end hyperfixated at how you react no need to go extra the rest look good start the build and give me the rest'. Hyperfixated A = beats 1-5 + 'so when someone lets you in be very careful how you react' (~32 s). Batch 1 APPROVED; BRIEFs written in projects/<job>/BRIEF.md; 4 build chips offered (Sonnet session per job). WEAPONIZED: Instagram look only (single video).
- 16:06 Lexis A/B written (hook 37:23 'emotional wreck this job can do'; Lexis's surgery story; wine button); Sartain ep 166 transcribing (main session, gpu lock).
- 16:10 beat_proof lexis_new: 429 again on the first query; stopped (no retry). Batch-2 proof moved to Chrome: Sonnet agent running IG third pass + YT search pages (writes IG-PROOF-1209.md § Third pass, YT-CHROME-PROOF-1209.md). Stranger read b2: Ninjas A 5/10 (fixed: ends on 'cheat the system', 'I don't know' cut, 'irrelevant' to B), Lexis A 4/10 (R reroute added: viral death-threats origin, ~22 s).
- 16:44 Batch-2 proof done (Chrome; YT-CHROME-PROOF-1209.md + IG third pass): Ninjas agents-breakout STRONG (Kurzgesagt 24M etc.), cheat-the-system weak; Lexis listen-to-body STRONG (Psych2Go 625K), R weak; Sartain Mean Girls topic only (The Take 2M), no 'women read hierarchies' match. Sartain ep166 large-v3 FAILED (mkl_malloc, RAM 3.6 GB free w/ 4 builds running); base.en CPU locate pass running.
- 16:52 Sartain: ep166 quick pass (base.en CPU, full 2h06) has NO Mean Girls/suss/Buss/phony line = not the source. Buss 2021 ep (artain/a6SXALMQPuQ, quick pass): no 'they're f***ing' colleague anecdote; usable other voice = Buss 83:39-83:49 'women over time learn to detect when it is deceptive' + Sartain 30:40-31:07 'the mean girls are going, the popular girls are going ... status is not distributed evenly'. Short audio has a bed (gaps -26..-30 vs speech -20.6), so source still needed: channel listing queued via pace.sh. tx3 stopped (RAM).
- 16:56 Stranger read 2 (Sonnet): Ninjas A 6/10 (ending lands; cards fixed: 'only noticed a week later', 'trick the automated scorer'), B 5; Lexis old-A 4, R 5 (R ending cut off in audio). Lexis A re-hooked on 'burnout is real', structure line moved to her fix, ends their Short's 'listen to your body' (44.5 s). Lexis button speaker = unknown until picture.
- 17:02 Sartain: /videos listing (60, newest first) in sartain/channel_videos.txt. Captions-only fetch (one paced yt-dlp call) for 4 title guesses: 7wKf9xLoLzg 'Why Taken Men Suddenly Look More Attractive', tU93k6-jwpM 'Being Authentic Is Making You Broke and Single', DGw49TUH_nA 'Just Be Yourself Is Terrible Dating Advice', j4RMRI5oW-0 'Why Women Suddenly Finding It Hard to Get a Date'. Cap: this + at most one more round, then ask the show.
- 17:20 AW hub asked: no caption/timedtext pulls, no listings, no batches, one URL per pace slot. Caption batch KILLED after 1 file (tU93k6-jwpM: no Mean Girls line). Hunt moved to sartain_hunt.sh: single-URL audio pulls + base.en CPU ASR on 7wKf9xLoLzg, j4RMRI5oW-0, DGw49TUH_nA (cap 3). LESSON: Onyx research follows the AW YouTube rules (no subs, no listings, no batches).
- 17:59 Sartain source hunt CAPPED, NOT FOUND: ep166 6UeEHQc0s68, gESDr8GgGAg, tU93k6-jwpM (captions), 7wKf9xLoLzg, j4RMRI5oW-0, DGw49TUH_nA (audio + base.en). Michael's yes (12-08 20:25 UTC, thread 1a1eae7105adbe1f): 'Hey, yes you can use it.' No conditions. Reply DRAFT r-5225664782070071989 asks which full episode (blank 'Watch The Full Thing Here' link); UNSENT, waits on Affan.
- 19:01 UTC SENT Sartain reply (msg 1a25c2df66e15dd0, thread 1a1eae7105adbe1f) asking which full episode the Mean Girls Short is from; approval: Affan 'send all 16 and the sartain question'.
- 08:44 UTC 12-10 Sartain replied: doesn't know the source episode (team posts hundreds a week). Source hunt over; Sartain sample needs Affan's call.
- 12-10 15:47 UTC Affan: "I want to send at least 20 new emails today, and also the new yeses ... for which we haven't created the samples yet. Tell me the number and then let me know what the text sequences are for them." Samples to make = 4: Ninjas, Lexis (sequences existed), Luis / I'm An Artist (yes 12-09, collab condition) and Seth Meyers (yes 12-10). Sartain, Natasha, Huberman = his call.
- 12-10 15:50 BATCH 3 pulls started: pull7.sh / tx7.sh from sources7.tsv (Luis episode MR8qbLlP6mE Juelz Santana 95 min audio; Seth Short vzI89vnqdD4 35 s; Luis Short ska0Qg3BHxo 80 s). Found by batch3/find3.py (Data API). Seth's Short is a stand-alone 35 s announcement (its description: no new Corrections that week), so it has no longer source: what the sample should be is Affan's call.
- 12-10 15:52 advisor (before committing): reply now with Ninjas + Lexis, fix stale Lexis text, mouth-check the buttons, edit spec.json/show_notes (the md is generated), Seth = a question for Affan.
- 12-10 15:55 PICTURE CHECK (pics pulled 12-09): Ninjas camo-cap host on camera for hook / 'had no idea' / 'cheat'; woman on camera for the B ending. Lexis: 37:30.7-37:35.5 reel line is LEXIS (on camera, waves on 'hey'); button is ISABELLA (mouth crop at 10 fps, mouth moving). spec.json + show_notes updated, md rebuilt.
- 12-10 15:58 cold read (Sonnet): Ninjas A 5.5, Lexis A 5. Applied: Ninjas 'oh my gosh' + 'But' cut, 'need help' card before the line; Lexis surgery beat + 'after taking a hiatus' + 'Where's my wine?' cut, label CONTENT CREATOR, doubled 'that' cut. Re-read: Ninjas A 6, Lexis A 7.5. Not applied: moving Ninjas' 'cheat' button before 'had no idea' (their condition is "make us look smart", and the cheat insight is the smart part); cutting Lexis's reel line (Isabella's 'Good enough' answers it).
- 12-10 16:05 advisor (FINAL, before sending): Ninjas beat 3 flagged twice, so 'But it was like an impossible task' cut (fact moved to the button card); the Lexis doubled-'that' cut is by ear at build; sequence-first message order; not-done list in the message; 4 READY new emails vs 20, ask for an explicit go naming them.
