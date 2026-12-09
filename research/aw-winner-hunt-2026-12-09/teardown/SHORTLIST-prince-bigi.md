# PRINCE AND BIGI: first tellings with the son on camera (9 Dec 2026, evening, teardown session)

**Task (hub, 9 Dec evening):** the only measured 50 % cell is an MJ FIRST telling with his child on camera. Paris is covered (mj-kids, mj-family).
This lane takes **Prince (1/2 in the cell) and Bigi (0 tries)**: HD sittings, 2023-2026, where either tells an untold story about Michael as a father.
Rules: 2+ source videos, all HD and crisp; the son on camera for his lines; cold open on the spoken hook, close on the spoken payoff; never told
by AW; not a follow-up of AW's Prince Shorts. **p = the cell only; everything else is a note.**

**Bottom line:**
- **One Prince candidate, with ONE confirmed source.**
  - The rooftop nights (#1): Prince is on camera, by frame, for both the hook and the payoff in Sunrise 2026.
  - **Its second source is unseen, and it shows a minor:** the Celebrity Classified interview Prince gave "when he was just a child".
  - #2 hangs on the same unseen video.
- **No adult second telling was found.** Comments on KTLA, Big Boy, Extra, ABC and AP were searched for "roof / stars / Snickers": nothing.
- **Bigi: no pick found, one open lead:** the "Film Family" podcast, which Prince, Bigi and Taj host.
  - Its YouTube channel stopped in March 2020.
  - Two ChatGPT runs found no 2026 episode feed and no father story.
  - Only its Instagram clips are left, and nobody has read them.
- **Neither pick meets every rule as checked:** no line has been heard, and the second source is unseen.

## What was NOT done (read first)
- **No line was heard.** No download, no ASR run.
  - The Sunrise words come from two machine transcripts on disk that agree word for word: `projects/mj-son-red-armband/sources/uNF0GMRPO1w/uNF0GMRPO1w.fw.txt` (15 Nov) and `research/aw-mj-2026-11-23/asr/sunrise_roof.medium.txt` (23 Nov, medium model). Neither has been checked by ear.
  - Celebrity Classified's lines are known only from MJ Classified's own descriptions and its Shorts' comments.
- **Frames:** Sunrise only, from the file on disk.
  - 139-167 s at 1 fps, and 153-162 s and 163-167 s at 4 fps (`prince-bigi/proof/sunrise_*.jpg`).
  - **No frame of the Celebrity Classified interview has been seen.** Its "HD" is the API flag only, and "crisp by eye" (SOP rule 3) is unknown.
- **Discovery:**
  - The hunt's saved API files: 268 Prince/Bigi titles read.
  - One ChatGPT run (`gpt-6-luna`, do-not-sabotage skill), which found the Big Boy, KTLA and Extra sittings.
    - **It was wrong once:** it said Prince named Chaplin and the Three Stooges on Extra. The Extra page (opened) has only the Lord of the Rings line.
  - A second ChatGPT run (`gpt-6-luna`) on Film Family, Bigi and the rooftop memory: nothing new for either pick (details below).
  - The Big Boy iHeart transcript was only partly readable. 7news.com.au refuses automated reading, and goodmorningamerica.com failed (DNS).
- **No Instagram pass.** The Film Family clips (`filmfamilyclips`, incl. `DbTq_VRyW5G`) were NOT read. No variants, no cold read: this is a shortlist, not a sequence.
- **API:** `aw-hunt-teardown` is at 17 of 20 searches. 2 were used here: `prince-bigi/api/s_pb1_roof.json` (nothing relevant) and `s_pb2_filmfamily.json` (found the old Film Family channel). Also 1 `channels` call and 1 `playlistItems` call.
  - 3 `videos` calls (`v_pb1-3.json`).
  - 28 `commentThreads` calls at 1 unit plus 1 from the cache: `ct_*.json`, and `ctq_<id>_<term>.json` for the roof/stars/Snickers probe.
  - Sunrise `uNF0GMRPO1w` has comments disabled (HTTP 403). `KPDCiyBy6U4` returned nothing.

## The cell (CALIBRATION.md § "The best cell's 7 members")
- **p = 50 %:** MJ first telling + his child on camera, 5/7 since Aug.
- **By child:** Paris 4/5, **Prince 1/2** (Son Saw His Dad AGAIN 573K hit; Son SURPRISED Jaafar 284K miss), **Bigi 0 tries**.
- "The child alone doesn't carry it: **follow-ups with a child on camera went 1/5**." So each pick below prints both readings.

## Top 2

### 1. The rooftop nights: Michael woke Prince at night to watch the stars
- **Working title:** "Michael Jackson's Rooftop Nights" (32 characters, 4 words). Alternative: "Michael Jackson Woke His Son" (28 characters, 5 words).
- **Prince's words (Sunrise, machine reading, not heard):**
  - 140.85-145.27: "When we lived in the Middle East for a little bit, we used to spend a lot of time on the roof."
  - 145.45-154.55: "…we'd go up at night, that's when he would do a lot of his like creative thinking and he'd wake me up at night, we'd go
    [on] the roof and we'd look at the stars and we'd enjoy like a Snickers bar."
  - 154.93-163.13: "…sometimes he'd tell me stuff about his life as a child or growing up or what he wants for me as I grow up."
  - 163.65-166.03 (**payoff**): "Those are the moments that I miss and that I cherish."
  - It answers the question "a memory that the public wouldn't know, we've never heard before" (132.69-140.71).
- **On camera, by frame (4 fps):**
  - Wide two-shot 142-147 s; Prince single from ~148 s to ~154.4 s, so **the whole hook is on his face**.
  - A dissolve at ~154.5 s into **a family photo with all three kids as children** (minors), held to ~161.0 s, over "his life as a child… what he wants for me".
  - Prince single again ~161.0-166.3 s, so **the payoff is on his face**. Wide again at ~166.5 s.
  - The 17 Nov bank had "Prince on camera ~162-166.4"; the 4 fps strip shows ~161.
- **Source videos:**

  | # | id | sitting | date | length | flag | views | status |
  |---|---|---|---|---|---|---|---|
  | A | `uNF0GMRPO1w` | Sunrise (Channel 7), Dean McCarthy, official channel | 30 Apr 2026 | 4:59 | hd; 1920x1080 25p on disk | 161,661 | **confirmed by frame, words read by machine** |
  | B | `jrYypD1r8o8` | Celebrity Classified interview, Part 3, on its own MJ Classified channel ("We were among the first to interview Prince, Paris and Blanket", `P01ZQu1e33g`) | uploaded 11 Nov 2023; filmed "when he was just a child" (`JOvYLtWKRxs` description) | 8:24 | hd (flag only) | 6,568 | **unseen and unheard.** Its description says it covers "private conversations he had with Michael while star-gazing on the rooftops in Bahrain" |
  | (A') | `azGmG5lQISI` | the same Sunrise sitting, the reporter's own upload | 21 May 2026 | 4:45 | hd | 17,584 | same sitting, so it is not a second video |

- **The shape it allows (unheard):** cold open on Prince 2026: "he'd wake me up at night… we'd look at the stars and enjoy like a Snickers bar"
  → young Prince telling the same nights (B) → Prince 2026: "what he wants for me as I grow up" → payoff: "Those are the moments that I miss and
  that I cherish." About 25 s.
  - The device: he told the same memory as a boy and again at 29.
  - Michael-alone pictures replace the 154.5-161 s family photo.
- **AW repeat: never aired, but a RE-LIST (banked four times, never pitched as its own Short):**
  - 17 Nov: bank row B40 (`research/aw-mj-2026-11-17/pass2/BEATS.md` line 138).
  - 23 Nov: the close of the "toy stores / the childhood he never had" runner-up (`aw-mj-2026-11-23/BANK.md` row 2).
    - Verdict: "no beat PROVEN; lonely-childhood lane lost on AW (69-81K)".
    - The IG pass found "Roof / stars / Snickers: no proof found" (`IG.md` line 8).
  - 27 Nov: beat 5 of the "replica" sequence draft (`aw-mj-2026-11-27/SEQUENCES.md` line 111). The delivered replica cut
    (`projects/mj-did-the-opposite/captions/captions.txt`) does NOT contain it.
  - 4 Dec: POOL P04, "not pitched".
  - On 15 Nov `projects/mj-son-red-armband/PITCH.md` § V-C ("rooftop ending") was dropped.
  - No AW title names a roof, stars or Snickers.
- **Follow-up reading (the hub rules):**
  - It is a different story from every AW Prince Short.
  - But the **Sunrise sitting is not fresh to AW:** the job approved on 15 Nov, `projects/mj-the-dad-he-never-had` (by date, AW's "BEST Dad", 647,041,
    16 Nov; no video id in its files confirms that), used Sunrise 77.58-82.80 ("What was he like as a dad?" "Awesome…", BUILD-BRIEF row 5).
  - Same sitting, same "good father" theme, different act.
- **Lane:** mj-kids R4 holds Sunrise 108.94-127.82 (the Thriller prank) only. This lane claims 140.85-166.03 (`../PARIS-CLAIMS.md`).
- **p: 50 % as a first telling; 20 % if the hub reads it as a follow-up of BEST Dad** (the cell's own follow-up record, 1/5).
- **Notes, unmeasured:**
  - No outside telling of this memory at any size: YouTube search `s_pb1` (this lane) and the 23 Nov Instagram pass found none.
  - **ChatGPT run 2 found no other adult telling (2017-2026).** It also claims, UNCHECKED, that in the 2010 Oprah interview Prince recalled waking early in Bahrain and walking on the beach, and Paris recalled a roof in Las Vegas and Snickers.
    - Its link (goodmorningamerica.com) failed to load here (DNS error), and no Oprah 2010 transcript on disk has "Snickers".
    - If true, that is a third, child-era telling: a minor, and Paris's lane.
  - The 23 Nov cold read (`research/aw-mj-2026-11-23/COLDREAD.md` line 26) warned that "those are the moments that I miss" means the roof and the stars. Here the whole story is told, so the payoff keeps its meaning.
  - Source B itself has 6,568 views.
  - **A third voice exists, but in another lane:** Paris's first interview, same series, filed as about age 14-15, on disk, at 489.7-502.4: "there were a lot in Bahrain…" about hanging out on the roof (`research/deep-research-2026-11-14/ig-mj/FATHERHOOD-BITS.md` B4.18). It would be audio only.
- **Biggest risks:**
  1. **Source B decides rule 1, and it is unseen.**
     - The lines are unheard and their place in the 8:24 is unknown. Its crispness and true resolution are unknown.
     - **Prince is a minor in it, age and year unknown.** A child, if he was under the teen years, is outside Affan's 14 Nov teen ruling.
     - On 15 Nov Affan chose Paris's interview from this kind of footage as **audio only** (`projects/mj-the-dad-he-never-had/PITCH.md`).
     - If B is audio only, or fails, the pick has one sitting and fails rule 1. A' does not fix that.
  2. **The lonely-childhood lane lost on AW** (Tragic Prison 75,275; Loneliness 81,877; ENDLESS Nightmare 69,707). Keep the cut on the father-and-son memory, not Michael's childhood wound.
  3. **The Sunrise audio carries a music bed** (21.7 dB under speech in the BEST Dad window; 11-14 dB in the armband window). Clean it with Demucs, then check by ear.
  4. **The 154.5-161 s photo shows three children** (minors). Never use it.

### 2. "Kill them with kindness": Michael's advice to Prince about the press
- **Working title:** "Michael Jackson's Advice To Prince" (34 characters, 5 words).
- **The story (uploader's text, unheard):** Prince recalls Michael telling him to "kill them with kindness" about media attacks. Michael was "deeply hurt by
  the false narratives… often brought to tears — yet still chose compassion over bitterness" (`i8e_wi-vo_M` description).
- **Source videos:**
  - **A:** the same unseen Celebrity Classified interview, Part 3 `jrYypD1r8o8` ("addresses the relentless tabloid press").
    - MJ Classified's own 1:00 Short of the line, `i8e_wi-vo_M` (15 May 2026, **83,817**; top comment "Kill them with kindness… such a pure soul", 260 likes).
    - Prince is a minor there (as #1 B).
  - **B, adult Prince on camera, HD:** KIIS `6mbkmGadUsk` 920-952 s, on disk, 1920x1080: "he was a human being and he bled, he cried just like the rest of us".
    BigBoyTV `SRhnYR71Pf8` is titled with the same words (official, 30 Apr 2026, 8:49, 180,604).
- **Planned shape (unheard):** cold open on young Prince: "kill them with kindness" → the press → close on adult Prince: "he bled, he cried just like the rest of us".
- **AW repeat:** none by title. Only `mj-family/work/peers_family.md` lists the 83,817 Short, as a peer row.
  - **The press-cruelty theme is well told:** MTV Humiliated 1,474,951; Police HUMILIATED 5,953,444; This Rumor BROKE 6,628,261.
- **Lane overlap:** mj-kids FILE-MINE B3 ("bled, cried" → Michael's 1993 Grammy line) is "also considered", not shortlisted. The hub decides.
- **p:**
  - 50 % as a first telling with the child on camera;
  - 20 % as a follow-up;
  - 15 % on the injustice / media row (mj-kids' note: that shape went 0/13 since Aug).
  - **The headline is the low reading, 15 %,** until the hub rules.
- **Notes, unmeasured:** the exact line already has a Short at 83,817, so it is new to AW only.
- **Biggest risks:** the same unseen, minor-footage source as #1; the hook line unheard; the press theme pulls allegation comments.

## Bigi: no pick found, one open lead (the Film Family podcast)
- **2023-2026 speaking footage found** (both ChatGPT runs agree; no other 2023-2025 Bigi interview was found):
  - The Heal LA "King of Popcorn" clip (`UG9goo6j_vI`, a fan cut; the original is IG `DdNA4day7EY`). mj-kids killed it at 10 % (`../mj-kids/C5-PHASE2.md`): about 2 s on camera.
    Its opening line, per the video's description: "I think our father would be very proud." A Portuguese fan transcript paraphrases the rest: they were taught as children to care for other people (ChatGPT run 2, links in its answer). This is mj-kids' C5, so it is not taken here.
  - **Open lead: the "Film Family" podcast** (Prince, Bigi and Taj Jackson; clips account `filmfamilyclips`, posting since at least 27 Jul 2026 and still on 28 Nov; mj-kids `work/IG-LOG.md` rows 4, 31 and 32).
    - IG `DbTq_VRyW5G` (27 Jul 2026, the Men in Black films): 14k likes, 931 shares. Comments: "My first time to hear bigi speaks" (48); "I wonder what they thought when they saw their dad in the second one" (58). Michael has a cameo in Men in Black II.
    - The reels tab peaks at 85.7k plays (`De4ihsOyK3b`, mj-kids `C5-PHASE2.md`).
    - **The old YouTube channel is dead for this purpose:** "Film Family" `UCx5c_wPAC5DzLdl7ZH2x7cA` (@filmfamily5043, 53,900 subscribers, 111 videos).
      Found by this lane's search 2 (`prince-bigi/api/s_pb2_filmfamily.json`). Its newest upload is **9 Mar 2020** (`pl_filmfamily_1.json`): 2019-2020 film reviews, when Bigi was 17-18, so it falls outside 2023-2026.
    - **The 2026 episodes' home is not found** (mj-kids search k16 found none). Without it there is no HD file to check.
    - **ChatGPT run 2 (gpt-6-luna) found no 2026 episode feed** (no Spotify, Apple, Patreon or new channel) and **no clip where either brother talks about Michael as a dad**. The Men in Black comment about "their dad in the second one" is a viewer's line, not Bigi's.
    - So Bigi's father story on Film Family is unknown, not absent: only the IG clips exist, and nobody has read them. The next look would be the `filmfamilyclips` reels tab in Chrome (read-only, its own tab).
- **Not speech:**
  - the Berlin premiere (E! `2my51CIOUwA` 115,910);
  - the 2023 Las Vegas birthday visit (Extra `Y8ZWxDZmonw` 451,399; ET `asf60m22N14` 162,928; by description);
  - the 2024 court coverage.
  - The first ChatGPT run found no festival Q&A or speaking red carpet. It called "Film Family" unconfirmed, but mj-kids' Instagram log shows it is real.
- **His only in-depth interview is Celebrity Classified's, filmed when he was a child:**
  - comments: "obviously because he was a child", "at such a young age";
  - uploads: `U8QZ5p6Z21w` 227,675 and `KPDCiyBy6U4` 19,780.
  - Best line: watching Thriller together, Michael "barely looked at the screen. When asked why, Bigi simply replied, 'Because he's humble'" (`bbKIWrX3_Yc`, 9,874).
  - **A child on camera is Affan's call.** Its best use is as **a second voice for mj-kids R4** ("Michael Scared His Own Kids", Prince's Thriller prank). Offered, not taken.

## Also checked, not picked
- **Lord of the Rings nights:**
  - Extra `2NSGy9aw1vY` (31 Aug 2026, 14:12, hd, 83,987, official): "We used to watch it as kids growing up with my dad and we used to study it as a piece of art… the music, the score, the story". Bigi is a "mega movie buff". From the Extra page, not heard.
  - One source, so it fails rule 1.
- **Bubbles, fed from a backpack:** KIIS 640-700 s, on disk. Not about Michael as a father; one source.
- **Prince's first memory, Michael combing his hair:** MJ Classified Short `JOvYLtWKRxs` 109,082. Minor footage, one sitting.
- **"When he realized his dad was Michael Jackson":** `JxOz3OnKfu8` 203,996. A follow-up of AW's "Daughter Had NO Idea How Famous He Was" (566,380).
- **KTLA `gvbFQMTSISU`** (24 Apr 2026, 11:28, hd, 155,868) and **AP `fVIApXM7DZc`** (31 Oct 2026, 21:16, hd, 38,546): descriptions and comments only. Open to any lane.
- **Hotboxin** (`6gYAosbGAgs`, 30 Aug 2023, official, 1080p on disk): mined. The skin beat is AW's "On His Dad's Skin"; mj-kids has R4 and R5.

## Next step (needs Affan's yes, not the hub's)
> **Superseded for #1 (9 Dec ~19:15 PKT):** Phase 2 built Rooftop Nights WITHOUT `jrYypD1r8o8`, using the adult KIIS sitting as the second source, so item 1 below is moot for #1. See `VERDICT-rooftop-nights.md`: Affan's 28 Nov question first, then A1 (recommended) or D2, p 50 % at the cell. #2 stays benched.

1. **Pull `jrYypD1r8o8`** (8:24) via pace.sh, then medium.en ASR under gpu.lock.
   - Find the rooftop and kindness lines.
   - Check one full-size frame per line for sharpness and Prince's age.
   - Both picks hang on this one video.
2. Hear Sunrise 140.85-166.03 (already on disk) and test Demucs on the music bed.
3. Bigi: read the `filmfamilyclips` reels tab in Claude in Chrome (read-only, its own tab) for a clip where Bigi talks about his father. No 2026 full-episode feed exists that anyone has found.
4. Affan's calls:
   - a young Prince on camera, or audio only as with Paris on 15 Nov;
   - Bigi as a child, as a second voice for R4.

## Files (all under `teardown/prince-bigi/`)
- `api/v_pb1-3.json`, `api/ct_*.json`, `api/ctq_*.json`, `api/s_pb1_roof.json`, `api/log.txt`.
- `proof/sunrise_139_167_1fps.jpg`, `proof/sunrise_153_162_4fps.jpg`, `proof/sunrise_163_167_4fps.jpg`.
- Claims: `../PARIS-CLAIMS.md`, this lane's last 6 lines (the Film Family line added after the advisor call).

## Advisor log
- **Call 1 (after the first draft), all applied:**
  1. Recounted the Sunrise sheet and added 4 fps strips: the kids' photo runs ~154.5-161.0 s, not 154-158, so the hook and the payoff are both on Prince's face.
  2. Removed "teen, 2012, about 15" (in no file for Prince). It is now "a minor, age and year unknown", here and in PARIS-CLAIMS. "Its description says", and both picks hang on one unseen video.
  3. Bigi is now "no pick found, one open lead". Reading the lead showed it is the whole **Film Family podcast** (Prince, Bigi, Taj), not one clip. ChatGPT's "unconfirmed" was wrong; it is claimed in PARIS-CLAIMS and sent to a second ChatGPT run.
  4. Re-grepped both trees with the same terms. The rooftop is a RE-LIST (four banks, never pitched, never aired); "kindness" appears only as a peer row.
  5. Probed comments on KTLA, Big Boy, Extra, ABC, AP and the reporter's own Sunrise upload for roof / stars / Snickers: no adult second telling. Sunrise comments are disabled (403).
  6. BEST Dad is identified by date as `mj-the-dad-he-never-had`; `mj-did-the-opposite` is the 29 Nov replica.
  7. Added the follow-up reading beside the 50 % for #1.
