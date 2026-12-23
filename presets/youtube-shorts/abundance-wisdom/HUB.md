# Abundance Wisdom: the hub session

The hub is the one main session that runs Affan's AW Shorts. It starts the build sessions, relays their reports to him,
checks every delivery, and saves his rules. Build how-to lives elsewhere: start a build at [SESSION-START.md](SESSION-START.md),
the look in [README.md](README.md), lessons in [LESSONS.md](LESSONS.md). Ideas and locked briefs come from the Cowork engine
files in `X:\Claude Projects\Abundance Wisdom\` (ENGINE, RESULTS, the newest HANDOFF), or from the Instagram method
(`research/instagram-beat-mining/`).

<!-- AWAY-SUMMARY START -->
## ▶ While Affan was away, 22 Dec (state at 12:08, rewritten as things finish)
**Finished and in Final Renders on his yes (23 Dec, 00:50, md5 matched; the older versions are still beside them; also in `X:\Claude Projects\Exports\` and on his phone):** `Cruise Gets Another Safety Guy v7.mov` (replaces v5 and v6), `tucker-internet-dog-gone-full-edit-v8.mov` (replaces v7), `Kai Cenat Confused The Avengers v6.mov` (replaces v4), `Her Worst Student Got Famous v9.mov` (replaces v8), `Dumbledore Hardly Knew His Lines v6.mov` and `mackie-crashed-simu-set v5.mov`.
**Being fixed:** nothing. All six unpublished Shorts are finished. Don't upload the older versions on his phone (Tom Cruise v5/v6, Tucker v7, Kai v4, Speed teacher v8).
**Already public, so only spares:** `paris-earned-neverland v6.mov` (his own copy went live 09:00 today), `mj-kids-stayed-humble.full v5.mov` (went live 03:00 today).
**Titles, descriptions and tags** for the six unpublished Shorts: `X:\Claude Projects\Exports\Unpublished Shorts - titles and tags.md` (sent).
**Doomsday v4 is in Final Renders on his typed yes (23 Dec, 20:59, md5 matched):** `YouTubers DESTROY Avengers Doomsday v4.mov`. Three stand-ins are still in it (X-Men balcony 21.1 s, Russos 24.8 s, Reed 37.5 s); a v5 with the real clips only if he asks. v3 in Exports was never sent, don't use it.
**Tucker v9** (fades to black instead of the ghost dissolves and morphs he rejected) is in Exports and on his phone; Final Renders still holds v8 until he says yes. **Kai:** his own `Kai Finl YT.mov` is in Final Renders since 09:25, so nobody rebuilds Kai.
**Needs his yes or no:** raw cut of "Marvel Hid Vanessa Kirby's Pregnancy" (time-sensitive), "Ronaldo Stopped For Speed", "Marvel Hid Doomsday's Last Scene" (with or without the spoiler), "Why Michael Jackson FLED Hotels" (both files on disk, can start now), "Hagrid Kept His Promise" (best posted Thu 24 Dec, 20:00 PKT).
**Check in Premiere:** the open ABW13 project is an Auto-Save copy on E:, says the Doomsday raw cut session; the new sequence would go into it.
**Not done and why:** two film scenes in Dumbledore and the other stand-ins wait for YouTube; Instagram unchecked for all new ideas (Chrome's Claude extension is not connected).
<!-- AWAY-SUMMARY END -->

## ▶ HUB DELIVERY GATE (every version, the WHOLE Short; sync added 25 Nov)
1. **Style first:** the whole Short against the house kit (`Hermione Final YT.mov` since 20 Dec, README § 13 and the job's BRIEF format rulings), never against its previous version. A full edit made in Premiere or AE fails too, unless he asked for that on the job. No `proof/NOTES_CHECK.md` with every instruction of his ticked = send it back (22 Dec). A build without the AW engine (Topaz, head lock, AE grade, glow bars, CapCut caption pass) fails on sight. **Check this list FIRST, before any measurement (2 Dec: the hub passed Buffett v1 on sync while it had no Topaz and no CapCut pass, and he had already rejected it). Also: README § 3 zoom depths, ease-out slides, nothing his walkthrough did not ask for.**
2. **Sync (since 25 Nov, Travis v7):** every third-party clip's audio is cross-correlated against its source file decoded from the claimed in-point (full decode, never input-seek), and must be within 1 frame. The build ships a caption sync table: each caption's first frame vs the word start in the FINAL mix, measured twice, by wav2vec2 alignment and by the 10 ms energy rise in the voice stem (wav2vec2 can misplace a start: Kai's "oh" came out 1.1 s late). A gap over 0.1 s fails. A caption whose two measures disagree by more than 0.1 s is flagged and checked by eye against the mouth. The hub re-measures the 3 worst on the final.
3. **His notes:** every row of the job's review BRIEF is checked by eye on the final, his main complaint first.
4. **Tech:** sha256 at every path, ffprobe, ebur128, the YAVG stray-frame scan, a contact sheet, detail frames, and a PSNR diff against the previous version plus an audio md5.
5. **Creative-editing asks (7 Dec, Speed + MJ v2: "literally none", the lens "cheap AF"):** when he asks for creative editing on top of the base, the review copy must show visibly new moves he has already approved from real-speed clips; a new effect he has not seen move never goes in first. A pending overlay slot is never black: it keeps the base picture and is named on the first line of the hand-off.
6. **SOP (Affan 9 Dec, [SOP.md](SOP.md)):** rule 1 = `source_share.py` on the delivered readback (no source video at 80 % or more of the dialogue, 2+ people speak on camera); rule 3 = every spoken line comes from an HD video of that speaker on camera (cutaways fine), no still overlay, print quote card or sub-720p source; rule 6 = the first frame is inside the spoken hook, the last word is the payoff, no face-cam outro; rule 4 = the title file has a `## Description`.
7. **Motion, lips, cuts (15 Dec: Affan called Speed teacher, Dorka, Bubbles and Mackie "jittery", "motion sick", "does not feel 60 fps" after the hub had PASSED them from stills + audio):** a contact sheet cannot see motion. Every face shot ships with: near-duplicate frame count of its source plate before Topaz (cadence judder); the second difference of the head-lock offset path, RMS and max px/frame^2 (a lock chasing detector noise makes the background swim; the camera must glide); a 1:1 mouth/teeth A/B of source vs Topaz output; mouth vs audio measured on the PICTURE (mouth-open frames vs word onsets), not only captions vs audio; a 60 fps strip at every cut and overlay edge; and a real-speed clip of the busiest face span in Exports. The hub reads the numbers and the strips; no number, no PASS.
8. **Real frames, nothing lost, right face (22 Dec):** (a) `aw-real-frames/jitter_all.py` on the plate before the finish and on the final, then 8 frames in a row at full size at the fastest move of each face shot (Paris v2 warped, Paris v3 stuttered, both after a hub pass); (b) `lost_fix_check.py <last version> <new version>`, every listed span looked at side by side (Dumbledore v4: the painted-out TV banner was back); (c) the lowest lip above the letters, on finished frames (Tom Cruise v4); (d) every name label, and every shot a line says is a certain person or animal, has a named source with its date in NOTES_CHECK.md (Tucker v1-v6 showed his son under his name).

## ▶ HOUSE STYLE (Affan 2026-11-12 ~19:45; build method updated 20 Dec)
**Since 20 Dec every full edit forks `projects/hp-literally-the-trio/build/` and matches `Hermione Final YT.mov`, in code only: no Premiere,
no AE (SESSION-START § House style).** Raw cuts still go in Premiere. What follows is where the look came from.

**The 12 Nov build template was `projects/mj-son-step-outside/` ("Jafaar") exactly as shipped**: its Topaz, head tracks, zoom,
transitions, captions, mix, and its grade (his AE look, `grade_mode 'ae'`). He said it is "really close to Bolt
Motivation" and wants "that aesthetic" continued. Every other ruling of his (captions, CTA, labels, censoring) stands.

Bolt vs ours, measured, with the parameters and file:line references: `research/bolt-style-2026-11-12/findings.md`. Bolt's
differences (hard cuts only, a slow linear push, 3-word captions, the Bolt grade) are HIS CALL and are not built by
default. **Adopted on 12 Nov: stacked two-panel splits on comparison beats and reaction cutaways (README § 13)**. They
are sequencing moves and never change a cut he has locked. La Toya's "verdict on the Bolt grade" stays open.

Near-done jobs are NOT rebuilt for it; the style applies from their next step. Told on 12 Nov:
- snape-prank-build (`local_055879e1…`, building now);
- the HP fork (`local_7f87fba7…`, Hagrid raw cut).
Jermaine is still unbuilt, so its build takes this style.

## ▶ AW SHORTS SOP (Affan 9 Dec 2026): [SOP.md](SOP.md), 7 mandatory rules; a fail on rule 1, 3 or 5 kills a pitch
Two sources (no source at 80 %+, 2+ people on camera), one premise, every line from HD video of the speaker on camera (no still overlays, print quote cards or audio-only sources),
a 1-2 sentence description with 3-5 hashtags and no Fair Use text, 5 of every 7 in HP / MJ / IShowSpeed (2 test slots, adjacent
cinema or respect stories only), cold spoken open and spoken payoff end, and the pitch format (title, premise, YouTube links,
timed cut-by-cut). Wired into PITCH-CHECKLIST (first section + § 6), SESSION-START, README § 11 and gate item 6.

## ▶ 9 Dec (hub, ~03:32 PKT): GEMINI STRESS TEST, 3 Opus research sessions STARTED on his ask
- **His words (typed in this hub chat, 9 Dec):** he sent 3 screenshots of Gemini ("Neon") sequences and asked us to "see if you
  can come up with better sequences ... or if you fail to do so say to me that I have failed", to find the word-for-word moments
  for the Speed one, to "double dabble a little bit more research into the 1st and 2nd sequence", and to "Deploy three sessions
  for research ... then report back into this main session". Verbatim in `research/aw-stress-test-2026-12-09/BRIEF-COMMON.md`.
- **Gemini's sequences, copied from his screenshots:** `GEMINI-SEQUENCE.md` in each folder (they had no URLs). The shared brief covers:
  - two jobs: verify every Gemini quote by ear in an HD on-camera source, then beat it, or open with "I failed to beat Gemini on this one";
  - the SOP and the max-effort gate;
  - titles of 5 words max, plus an SOP description;
  - API cap 12 each, pace.sh, Instagram via his Chrome, gpu.lock, silence, research only.
- **Sessions (Opus, the hub's checkout, research only):**
  - `aw-heath-caine` `local_0589d501-4487-4d84-a5c0-482bf77b9a1e`, `research/aw-heath-caine-2026-12-09/`: the cinema test slot. Caine died 1 Dec
    (`research/aw-caine-tribute/`), and the Caine Short "He Saw Her On TV" exists. Risks: Gemini's Nolan line and Caine's payoff may be invented; "seen it".
  - `aw-rickman-rowling` `local_616da1c6-6d0f-4d1f-9b0f-f00c70bd8ee5`, `research/aw-rickman-rowling-2026-12-09/`: HP pillar. Cut 4
    repeats AW's own "Radcliffe Thought Snape HATED Him" (12 Nov, 37,248 by 2 Dec). It overlaps HP Trio x Rickman (Rickman 2015,
    Return to Hogwarts). Cut 5's speaker is to be verified.
  - `aw-speed-mandarin` `local_e643271d-624d-4c1c-b053-50e393fa204a`, `research/aw-speed-mandarin-2026-12-09/`: Speed pillar. The
    session finds every real moment word for word (Mandarin + English), plus real critics or the cut 2 / cut 6 options are dropped.
    Events of 7 Dec (time words), minors in crowds.
- **Flags at start:** no `youtube.BLOCKED`, no `instagram.BLOCKED`.
- **~03:40 PKT API:** aw-heath-caine reported `yt_api.py` refused its label (the hub had not registered it). The hub added all three labels to `SESSIONS` at cap 25 each, following the 4 Dec three-session precedent (Pacific 8 Dec had 7 of 95 searches used). Each session was told, with a reminder that every yt-dlp call goes through pace.sh.
- **~04:10 PKT, pace.sh starvation:** aw-speed-mandarin waited 30+ min. Sessions that run a queue call pace.sh again the moment a pull releases the lock, and win the mkdir before a 5-second poller. heath-caine and rickman-rowling were told to sleep 20 s between pulls (round-robin). pace.sh itself is unchanged. If this repeats, add a fairness gap to pace.sh (a waiter ticket).
- **~05:00 PKT, starvation again:** aw-rickman-rowling had waited since 04:31 (3 pulls left). The waiters were rickman 04:31, two others from 04:38 and 04:55, and an Onyx session (`projects/howiemandel-dane-cook-double-life/`, `ep_missing`), which held the lock. heath-caine and speed-mandarin were asked to start no new pulls until 05:30 PKT. **To do once no pace.sh is running: a first-in-first-out ticket queue in pace.sh.** Write it to a new file and swap it in, because editing a running bash script in place can make the waiters run garbage. Whole-video pulls checked: every `_full`/`_whole` file is a clip of 21-120 s, so none breaks the 2-min section rule.
- **~05:09 PKT, pace.sh is now FIRST COME, FIRST SERVED (hub).** aw-heath-caine starved too (waiting since 04:38).
  - **How it works:** every call drops a ticket (`<kind>.queue/<arrival ns>_<pid>`), and only the oldest live ticket may take the lock. Tickets whose process is dead, or that are older than 4 h, are cleaned up.
  - **Install:** written as a new file, tested in the scratchpad (a stale ticket was skipped; order A B C D held; the queue emptied), then swapped in with `mv`, so the running waiters kept the old file. Backup: `projects/_onyx-batch2-2026-10/pace.sh.bak-2026-12-09`. The head of the queue polls at 5 s, the same as the old waiters, so the old waiters still get a fair chance.
  - **For testing:** `PACE_BASE` overrides the lock folder. `lock.sh` callers have no ticket and race as before.
  - **Sessions told:** one waiter per session at a time; the 05:30 hold stands.
  - **Heath × Caine early finding (its VERIFY.md):** Gemini's cuts 1 and 4 are an E! News narrator reading Caine's 2025 memoir, not Caine. Cut 2 is print with the speakers swapped. Cut 3 was not found.
- **~06:16 PKT RICKMAN × ROWLING VERDICT: "Beat Gemini" (on order and build-ability, not topic). Hub gate = PASS as text, NO PICK at 500K (P ≈ 10 %), with ONE open item.** Files: `research/aw-rickman-rowling-2026-12-09/VERDICT.md`, `VERIFY.md`, `IG.md`.
  - **Gemini as written can't be built.** Cuts 1-3 have no on-camera original: they are print or a phone interview. Cut 4 is CLOSE (HSC `OYJ7W0mJZUA` 36:24-36:32), but it is AW's own 12 Nov hook. Cut 5 is stitched, with invented phrases. Rickman's "small piece of information" line exists only inside third-party Shorts.
  - **Ours (~23.3 s, 4 sources, 4 people, largest share 45 %), title "Rickman Never Told His DIRECTOR 💔":**
    1. Columbus GQ `xtWjPRzwClU` 4:04.4-4:08.4
    2. Radcliffe RtH `MU_w8a7Oj_o` 0:48.96-0:50.46
    3. Rickman BUILD `BeaEBW4Ekrc` 1:09.3-1:16.6
    4. Radcliffe 2011 `7BdVHWz1DPU` 17:22.5-17:27.3
    5. Rowling 2011, same video, 17:30.8-17:36.6, ending on "Lily"

    **The hub re-read all 5 rows' words in the session's word files: all match.** A ~36 s variant adds Rickman's vow (wide shot, under cutaways). That is Affan's call.
  - **Gate:** SOP 1/2/3/5/6/7 pass. Title: 5 words, 31 characters. Description: 2 sentences + 4 hashtags. Max effort: 14 sources heard, 9 IG phrasings, 3 advisor calls, 3 Sonnet cold-read passes. **Named as not done:** no other HP topic was researched, IG views were not read, no Topaz test.
  - **Open item (the payoff picture):** Rowling 2011 (720p) is CLEARLY softer than the Prince anchor before any upscale. PITCH-CHECKLIST § 2 says clearly below = kill, unless the 2 s Topaz test passes. That test is the first build step, before anything else.
  - **Other risks:** seen-it (four 5-7M Shorts; 3 of 4 sources appear in 7.2M Shorts); Rowling politics in real comments; RtH music under the voice (needs separation); post ≥7 days from HP Trio × Rickman.
  - **Machine:** 11/25 searches; pulls through pace.sh; Chrome tab closed.
- **~06:30 PKT SPEED MANDARIN VERDICT: "Beat Gemini". Hub gate = PASS as text, NO PICK at 500K (lock 85K, range 15K-700K, P ≈ 6 %), with open items.** Files: `research/aw-speed-mandarin-2026-12-09/VERDICT.md`, `VERIFY.md`, `HEARD.md`, `IG-LOG.md`.
  - **Gemini's 7 verdicts (cut 6 had two options):** 4 CLOSE, 1 PARAPHRASED/STITCHED, 2 NOT FOUND.
    - The critics' lines and the podcast clip don't exist.
    - "Three months" is only in a subtitle; by ear it is "last month".
    - "Trading language lessons" comes from the Unc reunion, not the street.
    - The World Cup upload is 608p.
  - **Ours: "Speed Refused Translation In Chinese 😤", 39.2 s, 9 cuts, from Speed's own two streams** (`FWJVFJXMqPU` 7 Dec Shanghai and `g4TDjwPRArg` 31 Mar 2025 Chengdu; 1080p, no overlays). The arc:
    1. Cold open: "不用翻译！我可以说中文！" ("No translating! I can speak Chinese!")
    2. The tower promise ("so I can talk to you directly, no translation").
    3. 2025: the translation glasses.
    4. The Unc reunion: Unc asks "you teach me Ing-ge-li-shi".
    5. The end: "No, he's speaking English!"
  - **Gate:** SOP 1 passes **on a thin margin**. FWJ is 77.1 %, g4TD 22.9 %, and the voices are Speed, Unc and the 2025 demonstrator. Trimming the 2025 beats can fail it (the floor is in the VERDICT). Both sources are Speed's own streams, not two interviews: that is the letter of rule 1, and Affan may read it more strictly. SOP 2-7 pass. Title: 5 words, 36 characters. Max effort: 10 uploads in 15 sections, 2 models, 33 IG searches, 3 variants, advisor before and on the final, 2 Sonnet cold reads (13 + 8 fixes).
  - **The hub's check:** the key words are in HEARD.md with both models' confidences: 翻 0.70/0.77, 译 1.00/1.00; "speaking English" 0.99/0.96. Weak words are named. The Mandarin was not heard by the hub (silence rule).
  - **Open items:**
    - Minors were checked at 1 fps only: a native-resolution pass is needed before build. In beat 4, a young woman with braids reads as an adult, but her age is unverified.
    - Beat 4 is 5-9 dB hotter than the rest, so it goes through the static gain.
    - The "Shanghai, this week" label is true only for posts up to Sun 13 Dec.
  - **Biggest risk:** a late third telling. Undercover Panda's narrator Short `zST57dTAHJ4` (563,940) took the turn-down on 7 Dec. The twist was already told twice (5,012 and 1,237), and it has no IG proof.
- **~06:55 PKT HEATH × CAINE VERDICT: "Beat Gemini" ONLY IF a rule 3 ruling is a yes. Hub gate: words PASS; NO PICK at 500K (centre 55K, range 18K-200K, P ≈ 5 %); RULE 3 RULING GOES TO AFFAN.** Files: `research/aw-heath-caine-2026-12-09/VERDICT.md`, `VERIFY.md`, `VARIANTS.md`, `SEEN-IT.md`, `IG.md`.
  - **Gemini, by ear:** none of its 4 cuts holds.
    - Cut 1 is paraphrased and stitched.
    - Cut 2 is print only, with the speakers swapped.
    - Cut 3 (Nolan) was not found.
    - Cut 4 is the WRONG SPEAKER: an E! narrator reads Caine's 2025 memoir.

    So Gemini's arc can't be built either way.
  - **Ours: "Heath Heard Michael Caine's Verdict 💔", 24.95 s, rule 1 at 46.1 / 30.3 / 23.6 %, 4 voices (Josh Horowitz, Heath, Bale, Nolan).**
    1. Josh, as a voice over Heath listening: `vdS6d3fPJak` 0:07.05-0:13.40.
    2. Heath, "It was one of the goals, yeah": 0:23.05-0:24.35.
    3. Bale, GQ, "dull by comparison": `qxcjVZ9vdAk` 0:30.25-0:36.15.
    4. Heath, "the most fun I've had with a character I probably will ever have": `vdS6d3fPJak` 0:57.50-1:01.35.
    5. Nolan, 2024 Globes, "our dear friend Heath Ledger": `v-Ns_7eDiIs` 0:14.25-0:21.80.

    **The hub re-read all 5 lines in the session's word files: all match.**
  - **Rule 3 question (Affan's call):** `vdS6d3fPJak` is Josh Horowitz's own 1080 upload of a **2007 SD tape**, and Heath's 11.5 s run on it.
    - A full 9:16 crop is soft. A zoom-out on blurred fill gives a clean 218-280 px face.
    - **Hub's reading: allowed only as a zoom-out on fill, and only if the anchor test passes at the raw cut, never as a full crop** (PITCH-CHECKLIST § 2, "just below = test a zoom-out on blurred fill").
    - **Precedent:** Neverland's Oprah 1993 (64.9 % of that cut) is the same kind of source, a 1440x1080 upscale of an old tape. A "no" here fails it too.
  - **Cut 1, Josh as a voice over Heath:** the hub reads it as passing rule 3. Josh is on camera in the same video, and a cutaway over a line is allowed.
  - **Not max effort yet, one item:** the Topaz Iris + Proteus anchor test on the Heath span is the first job of the raw cut.
  - **Biggest risk:** the cold open is an off-camera interviewer naming Caine, in a week with 9 "Caine scared of the Joker" Shorts (3,978,407 views since 1 Dec). The Caine-wife Short sat at 42,383 on day 6.
  - **Runner-up ending:** Kate Ledger at the 2009 Oscars, "We really wish you were" (`AhuT4HgJizo`). Its only HD copy has burned-in captions. `Jrt2xoy5UHo` gets probed at the raw cut if the ruling is yes.
  - **Machine:** 20/25 searches. Wave 5 started 05:25:57, before the hold message landed (logged in its README). No flags. Chrome tab closed.
- **~07:15 PKT ALL THREE STRESS-TEST VERDICTS ARE IN, sent to Affan as `research/aw-stress-test-2026-12-09/RESULTS.md`, with the Heath and Rowling face sheets.**
  - **No pick at 500K** (P ≈ 10 %, 6 %, 5 %).
  - **Beat Gemini:** Rickman (on the telling; Gemini-fixed has the same ceiling) and Speed (Gemini-fixed has no turn, and its street clip is a 720p burned-subtitle edit). Heath only if Affan says yes to old SD tape as a smaller window.
  - **No session searched for a DIFFERENT topic.** RESULTS.md says so.
  - **The hub read every line in the word files** (5 + 9 + 5). Two Speed notes for the build: beat 8 "Ing-ge-li-shi" is weak (large-v3 hears 英文); beat 9's out-point lands 80 ms into a faint sound after "English!".
  - **Topaz vs the 14 Nov rule** (no AI upscale on a real face from a soft source, memory `feedback-sourced-stills-must-be-hq`): Rowling 2011 and Heath 2007 are soft real faces. The PITCH-CHECKLIST § 2 Topaz test needs Affan's yes; the default is a smaller window on a blurred fill. Asked in RESULTS.md.
  - **AW uploads re-read (hub, 1 playlistItems + 1 videos call):**
    - 8 Dec 12:34Z Draco Malfoy Kept MESSING Up This Scene 😅 (the Gambon job) 23,340
    - 8 Dec 03:36Z Why Michael Jackson ACTUALLY Built Neverland 🥹 56,339
    - 7 Dec IShowSpeed & Michael Jackson Are The Same 🏆 32,944
    - 5 Dec Why Speed Left His Mom's House 💔 27,176
    - 4 Dec The Tour Michael Jackson Never Played 💔 23,920
    - 4 Dec Nick Eh 30's Final Day In GTA VI 💔 2,113
    - 3 Dec How Michael Caine Found His Wife 💖 42,413

    **So Gambon and Neverland are POSTED: update their open items.**
  - **Rule 5:** last 6 = 5 pillar + Nick (off). Heath × Caine = 5 / 2, OK only if it is the next off-pillar post.
- **~07:30 PKT AFFAN ASKED: "why can't you find something ... at least like do 70% or 80%" for 500K** (with a Studio screenshot of 18 Shorts, 17 Nov to 8 Dec).
  - **Studio views (his screenshot):**
    - Oldman MEDIOCRE 1,332,882; MJ BEST Dad 647,036; Goodbye GTA 5 370,029
    - Radcliffe HATED His Acting 150,268; NickEh30 Family Friendly 145,781; Neverland 64,973 (<1 day, "Potential limitation" notice)
    - FIRED Father 54,301; Daughter Said THIS 51,020; Caine Wife 42,485; Bonnie 39,986; MJ Father's Cycle 33,483; Speed & MJ 33,390
    - Speed Mom 27,233; GOTY 27,198; Draco 25,906 (<1 day); MJ Tour 24,011; Buffett 16,060; Nick GTA VI 2,132
  - **Base rate (hub):** 500K+ = Oldman, Best Dad and Son Saw His Dad (570,655 in the 26 Nov read). That is **3 of the ~39 Shorts posted 26 Oct to 8 Dec (≈ 8 %)**, so the 5-10 % locks match the channel.
  - **Same shape, different result:** Oldman's verdict on his own work = 1.33M; Radcliffe's verdict on his own work = 150K.
  - **The hub's answer:** an honest 70-80 % for ONE Short isn't possible here. A batch can get there: 5 picks at about 20-25 % each give roughly 70 % that at least one clears 500K (arithmetic, not a prediction). That needs picks from the lanes that have won here (MJ family love 🥹, HP famous face judging their own work), each with outside 1M+ proof and a fresh angle.
  - **Offered:** a "winner hunt" research run. Not started without his yes.
  - **The Fair Use paragraph is still in every description in his screenshot,** Draco and Neverland included (SOP rule 4, Studio upload defaults).
- **~08:20 PKT WINNER HUNT STARTED on his go.** Affan, verbatim: "Yes start the winter hunt and don't stop until you give me at least 70% success rate based on our previous shorts and and all all the research that we have done".
  - **Folder:** `research/aw-winner-hunt-2026-12-09/`, holding `BRIEF.md`, `CALIBRATION.md` and `aw_uploads_2026-12-09.json` (301 uploads, views read 9 Dec, 7 units).
  - **Measured:** MJ Shorts hit 30/76 in Jan-Nov 2026, by month Jun 60 %, Jul 53 %, Sep 25 %, Oct 30 %, Nov 18 % (falling). HP 1/4, Speed 0/4 in 2026, other 1/18 in Sep-Nov. **Correction:** the hub's "about 1 in 12" was only the last 6 weeks; the channel ran 33-47 % in Jun-Jul.
  - **Advisor (before launch), applied:**
    - per-pick p is the main measure and the batch number comes second (six average MJ picks already reach 74 % by count; November ran 11 → 2 hits);
    - the rubric's adjustments are hub judgment until a teardown measures them;
    - the teardown compares Jun-Jul to Sep-Nov: shape, length, cadence, age effect, single-source clips, build changes.
  - **Sessions:** teardown (files only) + mj-family + mj-kids + hp-speed. API labels `aw-hunt-teardown` 2, `aw-hunt-mj-family` / `aw-hunt-mj-kids` / `aw-hunt-hp-speed` 16 each. Pacific 8 Dec had 47/95 used.
  - **Started ~08:30 PKT:**
    - teardown `local_9fb12673-a4d8-453e-bfeb-d5053e00ac30`
    - mj-family `local_d3ebbc69-9f2d-4550-85c9-27435432e2f2`
    - mj-kids `local_3fcd6fdb-e019-421e-bcd4-3b452ccccaf0`
    - hp-speed `local_24f4addd-4324-4570-b6de-772f96f4826a`
  - **Next for the hub:**
    1. Paste TEARDOWN.md's rubric into CALIBRATION.md and send it to the lanes.
    2. Re-score each SHORTLIST.
    3. Pick the batch (per-pick p first, then the batch number, plus one pick of margin).
    4. Phase 2 verdicts, gated.
    5. Report to Affan.
- **~09:35 PKT TEARDOWN DONE** (`research/aw-winner-hunt-2026-12-09/teardown/TEARDOWN.md`, `SHAPES-APPENDIX.md`). CALIBRATION.md now carries the MEASURED rubric, and the three lanes were told and re-aimed.
  - **MJ lane halved:** Apr-Jul 22/44 (50 %) → Aug-Nov 8/32 (25 %). Hits at 1M+: 13 → 3.
  - **Cause: FOLLOW-UPS of earlier AW Shorts collapsed** (9/16 = 56 % → 3/19 = 16 %; blind pass 6/8 → 1/10). Meanwhile their share rose from 16/44 to 19/32. **First tellings held** (11/25 → 5/12).
  - **In each follow-up run, the later Shorts did worse:** death aftermath 2.02M → 120K; birthdays 6.06M → 144K; Paris 1.54M → 35K; the 🥹 run 573K → 33K.
  - **Best cell since Aug: a FIRST telling where one of MJ's CHILDREN speaks on camera, 5/7 (p 50 %).** First telling with no child: 0/5 (10 %). Follow-up: 15 %.
  - **No effect:** length, cadence, posting hour, title emoji; age doesn't explain the fall; the code pipeline didn't lower the rate (the first code-built Short, Mother Refused, made 2,020,800).
  - **SOP rule 1 finding for Affan (not a proposal):** AW's numbers show no view gain from more sources (1-2 files 3/6; 3 files 2/7; 4+ 3/12, confounded). Rule 1(a) would have blocked Mother Refused (2.02M, one source). The rule's YPP/reuse purpose can't be measured in views.
  - **Peers:** chrisstory's MJ Shorts still ran 4/7 at 1M+ in Nov, so the topic isn't dead.
  - **LESSON to carry into PITCH-CHECKLIST after the hunt:** follow-up runs decay; prefer first tellings; his kids on camera is the strongest cell.
- **~09:50 PKT mj-family shortlist (phase 1, scored before TEARDOWN landed):** `research/aw-winner-hunt-2026-12-09/mj-family/SHORTLIST.md`.
  - **Hub re-score on the measured rubric:**
    - C1 "Janet Danced With Michael Again" (2009 VMA "Scream" tribute + Piers 2011; outside 17.7M / 5.4M / 4.8M / 1.7M / 1.3M): about **20-25 %**, not 33.
    - C3 "His Brothers Went Back Home" (Lionsgate 1.36M; our 17 Nov cold reads said 100-140K): about **18-20 %**. C3 stays with mj-family; mj-kids drops its A10.
    - C2, C4, C5, C6: benched (rule 1 / 3 doubts, SD, minors).
  - **Lane read:** death aftermath is mostly mined (5 AW Shorts 20-29 Oct; follow-ups 0/4 since 25 Oct).
  - **Told:** phase 2 holds; re-aim at first tellings with the kids on camera about the wider family; cheap probes on C1 only (HD VMA copy, a second voice).
- **~10:05 PKT AFFAN: PER-VIDEO 70 %, not batch; GTA 6 allowed; RULE 1 RELAXED.** Verbatim in `research/aw-winner-hunt-2026-12-09/BRIEF.md` § UPDATE. Key words: "I want to test out the videos that from you have 70% success rate at least for 500,000 views ... if you give me an 80% video and if it actually does well well you're then proven right" and "at least we should have two source video stitched together it shouldn't just be 1 video that's all".
  - **Rule 1, hub reading:** the kill rule is AT LEAST 2 SOURCE VIDEOS. The 80 % share and the 2+ voices are notes. Written into SOP.md row 1, PITCH-CHECKLIST § SOP and memory `feedback-aw-shorts-sop`.
  - **Stevie × Michael** (2 source videos, one speaker) would pass under this reading, BUT it stays HELD until Affan confirms the reading. He hasn't answered it yet, so don't release it to a build (advisor, 11:10).
  - **The hunt now targets each pick's own p ≥ 70 %, honestly scored** (he is testing our calibration). Today's best measured cell is 5/7 raw, 50 % shrunk. All three lanes were told.
  - **GTA 6 is in scope** as a test slot. AW GTA so far: GOTY 27,198; Family Friendly 145,781; Nick final day 2,132; Goodbye GTA 5 370,029.
- **~10:20 PKT mj-kids shortlist** (`research/aw-winner-hunt-2026-12-09/mj-kids/SHORTLIST.md`): **no proven kids' first telling AW hasn't told.** Proven candidates score 13-21 % on the teardown numbers.
  - C1 "Michael Would Give You Anything": Tucker's Rolls-Royce + Jaafar's candy machine; outside 30.9M / 8.0M / 7.4M and 19.6M / 8.9M / 4.9M; 16-21 %.
  - C2-C4: 10-23 %.
  - C5 Bigi at Heal LA ("our father would be very proud"): the 50 % cell, but no outside proof and the lines are unheard.
  - API: 16/16 used today. No flags.
- **Phase 2 assigned (hub):**
  - mj-kids → C5 Bigi only: find the original, hear the lines, outside proof, a 2nd source, then a VERDICT if it survives.
  - mj-family → check whether PRINCE speaks on camera in ET `8Ys5IngU6wg` (Gary house). If so, C3 moves to the 50 % cell.
  - teardown → OUTSIDE-PROOF.md: measured hit rate by outside proof (none / 1M+ / 5M+ / 10M+), first telling vs follow-up. This is the only honest route above 50 %.
- **~10:35 PKT hp-speed shortlist** (`research/aw-winner-hunt-2026-12-09/hp-speed/SHORTLIST.md`): **THIN. Benched, no phase 2.**
  - HP: nothing clears rules 1 + 3 on evidence. H1 "Jason Isaacs SAVED Lucius Malfoy" is 23-26 % by the rubric, 10-15 % by the session's read; its sitting is unnamed.
  - Speed: S1 "Speed's Dad Rode 12 Hours" (outside 50,876,499) is 18-21 %.
  - The Watkins pitch now has outside proof (`3dtCJePCUII` 1,695,829), but only 15-18 %.
  - Reopen list: H1, S1, Radcliffe GoF hair (8,260,794, no sitting found).
  - **Standing rule from it:** check every HP pick against Fabian's last 14 days (10 of his Shorts at 1M+ since 10 Nov).
- **~10:50 PKT mj-family shortlist v2 (re-aimed): only C3 can reach the 50 % cell.** C3 "Michael's Son Saw His Roots": the Gary house, Apr 2026, ET `8Ys5IngU6wg` 1080p, with Prince on camera at ~140 s and probably 160-173 s.
  - **Hub coding:** a first telling (AW never told the Gary visit), but Prince talks about the uncles and the legacy, not about his dad. So **15-50 %, with p set after his lines are heard**.
  - **Phase 2 assigned:** hear Prince's lines, build a Prince-framed cut with 2+ source videos, flag minors, then the full VERDICT.
  - **The rest benched:** C1 Janet VMA (10-15 % + 8), C2, C4, C5, C6.
  - **Re-aim otherwise dry:** the kids on the death and Prince on Joe are already told. Paris with La Toya (`xuaOG9Dxw_0` 1,288,265, no spoken story) is the best unproven lead.
- **~10:25 PKT AFFAN:** "keep going, tell me when you hit 70% atleast" + "and the source videos need to be quality also".
  - Rule 3 reading: EVERY source video HD and crisp, the second one included. Written into SOP.md row 3, PITCH-CHECKLIST and memory. Heath's old SD tape stays out unless he says otherwise.
  - **Teardown asked for PEERS.md:** chrisstory's MJ Shorts ran 4/7 at 1M+ in Nov while AW ran 2/11 at 500K. Same stories with different packaging, or different stories? Only measured levers count.
  - **Early OUTSIDE-PROOF read:** from Aug to mid-Oct, no logged same-moment clip had reached 1M (the biggest was 280K). The 20 Oct-9 Dec half is pending.
- **~11:00 PKT OUTSIDE-PROOF.md DONE: the files cannot support 70 % per video.**
  - A same-moment 1M+ telling logged before the post: 2/8 vs 6/24 without, 25 % either way, tied up with November.
  - The strict lever (a whole same-moment Short at 1M+) ran 0/2: JEALOUS, GANGSTER.
  - Hindsight lift: a dated 1M+ telling existed → 6/15 vs 2/14.
  - Best cell, shrunk: 54 % (first telling + child); 57 % with a 1M+ telling (n = 3).
  - Written into CALIBRATION.md. PEERS.md (chrisstory vs AW) is next.
- **~11:10 PKT ADVISOR: a stop point, not a keep-hunting point.**
  - The 70 % ceiling comes from the cell's n, not from the candidates. **Tell Affan now.**
  - Ceiling = 50-54 % (57 % is hindsight only). Every VERDICT p = the cell value only; proof and HD are unmeasured notes.
  - PEERS findings = things to test, not a p boost.
  - Teardown asked for the 7 cell members by date and outcome: Nov was 2/11, so 50 % may be stale.
  - Corrected to Affan: (a) my "60-70 % with outside proof" line is withdrawn; (b) the Aug to mid-Oct stories DID have 1M+ tellings
    elsewhere (unlogged), they just weren't logged; (c) Stevie stays held until he confirms the rule 1 reading.
- **~11:30 PKT PEERS.md DONE: THE BIGGEST FINDING OF THE HUNT.**
  - chrisstory's MJ Shorts ran 16/22 at 500K+ (73 %) vs AW's 7/29, in the same weeks. Their non-MJ Shorts ran 26 %.
  - **The lever is "MJ + ONE ACT":** one specific thing Michael did (a kind act 7/10, a scene from his life 7/8), plain title, about 23 s,
    no family member. Wholesome Wendy: 13/13.
  - **AW has never made one.** Same-week example: on 21 Sep they posted Closed a McDonald's 6.10M and Replanted Flowers 6.63M; ours were
    Lisa Marie FAKE 18K and Police 12K.
  - **AW p is UNTESTED.** It's a test cell, logged in CALIBRATION.md.
- **Hub action:** the benched hp-speed session is re-tasked as the "MJ ONE ACT" lane (`research/aw-winner-hunt-2026-12-09/mj-one-act/`),
  research only. It must fit the SOP: 2+ quality source videos, spoken open and close, HD on camera, verified true, never told by AW.
- **~11:45 PKT teardown addendum (the best cell's 7 members):**
  - The 50 % holds (Aug-Sep 3/5, Oct-Nov 2/2; both misses are the oldest) but it's thin: none since 10 Nov.
  - Paris 4/5, Prince 1/2, Bigi never tried.
  - Follow-ups with a child went 1/5, so "first telling" does half the work.
  - In CALIBRATION.md. The teardown's job is done.
- **~12:00 PKT mj-kids round 2** (SHORTLIST.md § Round 2): no kids pick above 50 % flat.
  - **R2 "The Night Michael Jackson Swore"** (Paris, Zane Lowe 2196-2330 s: the lantern night, a spooked Michael, the crash, "shit, I f***ed myself up", beeped) is new to every bank. Proof: only IG 27.8k likes. The 2nd source is open: the fan upscale is OUT.
  - **Benched:**
    - R1 "Paris Slammed Her Dad's Movie": straddles the child cell and the conflict row, and the event order rules out a happy ending.
    - R3 Moonwalk: a re-list of a NO PICK.
    - R4 Prince's Thriller prank: a paraphrase only, music baked in.
    - R5.
  - **Phase 2 order (hub):** R2 first (Paris 4/5, plus the peers' "scene from his life" shape), then C5 Bigi, then the 6 unmined Paris files.
- **~12:20 PKT mj-family C3 phase 2 DONE** (`research/aw-winner-hunt-2026-12-09/mj-family/c3-gary-house/VERDICT.md`). Prince is confirmed on camera and rule 1 is met.
  - **Coded a FOLLOW-UP** (our 15 Nov card already ended on Prince's payoff; same Lionsgate push as "Siblings Saw Him AGAIN"). **Benched at ~20 %**, centre ~150K.
  - Against it too: Prince's face is soft at a 9:16 crop, and there's a music bed under every line.
  - C1 Janet stays at ~20-25 % (no native-HD MTV copy; no child speaks on it).
- **The mj-family lane is re-tasked** to the MJ ONE ACT hunt, SCENES FROM HIS LIFE (`mj-one-act/SHORTLIST-scenes.md`). hp-speed keeps KIND ACTS (`mj-one-act/SHORTLIST.md`).
- **~12:45 PKT ONE ACT scenes shortlist** (`mj-one-act/SHORTLIST-scenes.md`): no pick ready yet, and none has two HD sources.
  - **Lead:** Russell Crowe on Graham Norton's own channel (`SA1AQ0m1lkU`, 1080p, 2,505,478): Michael prank-called his hotel room in funny voices, and they never met. ~24 s; no peer Short of it exists.
  - **Hub rulings:**
    - Crowe's first-person telling counts as verified; frame the Short as his story.
    - Rule 3 is per source video, so Graham's question is fine.
    - Phase 2: hear it and find the 2nd HD source.
  - **Then:** This Is It "Michael stops his musicians" (native HD, Michael on camera; SLY 8.62M), and the Tucker interview `iHGycMj0hdE`.
  - **Killed:** Kobe (it's Jordan), Jordan moonwalk (SD), MSG 2001 (SD), Diana, Culkin, Akon (already told).
- **~13:05 PKT AFFAN (verbatim):** "keep going, tell me when you hit atleast 70% and i want you to say it to me otherwise keep searching for all 3 ideas for today".
  - **Reading:** THREE ideas for today, each honestly at 70 %+. Keep searching and report only when one is there; never inflate.
  - **Three ONE ACT lanes now run:**
    - hp-speed: kind acts;
    - mj-family: life scenes, Crowe phase 2 then This Is It;
    - teardown (re-tasked; yt_api CAP raised 2 → 16): peer winners' acts with first-party HD witnesses → `mj-one-act/SHORTLIST-peers.md`.
  - **The kids lane** runs R2 Paris then Bigi.
  - **Usage:** weekly 45 %, resets 14 Dec. Hub context 59 %.
- **~13:30 PKT ONE ACT kind-acts shortlist** (`mj-one-act/SHORTLIST.md`): **no pick.**
  - Fiddes A1-A3 (one 1.58 Mbps sitting; AW's two Fiddes Shorts ran 281K and 90K): benched.
  - Ruffin's funeral: big proof, but no HD teller, and the facts are soft (UPI: he offered to pay but didn't attend).
  - **KEY:** the peers' kind acts are 3D ANIMATIONS with no named witness, so the 73 % may be a format effect AW can't use.
    hp-speed is now tagging the format of chrisstory's 22 + Wendy's 13. The teardown lane was told.
- **~14:00 PKT FORMAT.md: the ONE ACT lever COLLAPSES.** All 35 of the peers' MJ one-act Shorts are 3D animation (real footage n = 0;
  "dramatized for entertainment"), so their 73 % doesn't transfer to AW's real-footage format. Real-footage one-act ideas score in AW's
  own cells (10-24 %).
  - **Ops note:** hp-speed fetched 37 static i.ytimg hq2.jpg thumbnails by curl inside ONE pace.sh youtube slot. There was no block or
    flag. **Hub ruling:** thumbnail-CDN stills are OK only that way (one paced slot, ≤ 40 images, no other endpoints); videos still go
    through yt-dlp only.
  - **Re-aim (hub):** every lane now hunts the ONLY measured 50 % cell, a FIRST telling with one of his CHILDREN on camera (Paris 4/5).
    - mj-kids: R2 Paris swear story, then the on-disk Paris files.
    - mj-family: NEW Paris sittings (API).
    - teardown: Prince and Bigi first tellings.
    - hp-speed: benched.
    - Crowe and This Is It: parked at 10-24 %.
  - **Honest outlook for Affan:** no idea on file can reach 70 %. The best three today will be about 50 % each.
- **~14:20 PKT ONE ACT peers shortlist** (`mj-one-act/SHORTLIST-peers.md`, written before the re-aim reached that lane): **no pick.**
  - The best real-footage lead is **"Michael Jackson's Free Super Bowl" (1993)**: no fee, the NFL gave Heal the World $100K plus an ad. HD witnesses: director Don Mischer (Rich Eisen) and Michael Irvin (ESPN). SLY: 6.6M / 3.3M.
  - Ryan White and Rio 1996: weak sources.
  - Dirty Diana (Wendy 42M): no HD witness.
  - **PARKED with Crowe and This Is It** at AW's own cells (10-24 %).
  - The lane's "needs Affan's yes to pull HLS" is wrong: pace.sh pulls need no extra yes. Moot now, since the lane is re-aimed to Prince and Bigi.
- **~14:30 PKT API:** the Pacific day (9 Dec) is at 85/95. Every hunt lane spent its 16.
  - The last 10 are split: mj-family cap 21, teardown cap 20, 1 spare.
  - After that, the lanes research in Claude in Chrome (read-only, own tab), per Affan's 30 Nov rule.
  - Next reset: midnight Pacific = 13:00 PKT on 10 Dec.
- **~14:45 PKT Crowe VERDICT written before the re-aim reached the lane** (`mj-one-act/scenes/VERDICT-crowe.md`). PARKED, near-ready, at AW's cells 10-24 %.
  - Variant C, 31.7 s, "Crowe Got Michael's Prank Calls 😂": Norton 63 % / Extra 37 %, both official 1080p.
  - Open gates: Michael is never on screen (crisp cutaways needed), no live Shorts search yet, heard by machine only.
  - Its request to spend searches on Crowe was refused. The searches go to new Paris sittings.
- **~15:00 PKT Prince/Bigi shortlist** (`teardown/SHORTLIST-prince-bigi.md`):
  - **#1 "Michael Jackson's Rooftop Nights"** (Sunrise `uNF0GMRPO1w` 2026, 1080p, on disk, 140.85-166.03 s): Michael woke Prince at night in Bahrain for the stars and a Snickers. Payoff: "Those are the moments that I miss and that I cherish." Banked 4 times, never pitched alone.
  - Its suggested source B (`jrYypD1r8o8`, Celebrity Classified) shows Prince as a CHILD and is unseen. **The teardown session needs AFFAN'S OWN yes to pull it** (its rule; the hub won't route around it). Question put to Affan.
  - **Phase 2 assigned without it:** source B = adult Prince on KIIS 920-952 s (on disk), a 50 % cell (Prince 1/2), noting the BEST Dad overlap.
  - #2 "Advice To Prince": benched.
  - **Bigi: no pick.** Heal LA is dead at 10 % (mj-kids C5); his only in-depth interview is from childhood.
- **~15:30 PKT AFFAN (verbatim, 3 messages):**
  1. "https://www.instagram.com/reel/Dgqt7oks1p8/?fqnt=dThrY3kwY2xpNjRs  clock this and run youtube searches in browser manually if you're facing blocks"
  2. "I NEED ATLEAST 3 VIDEOS ON 70% WE'RE NOT STOPPING AT 50"
  3. "keep going, tell me when you hit atleast 70% and i want you to say it to me otherwise keep searching for all 3 ideas for today" (13:05)
  - **The reel** (jens.heitmann, read once via Chrome, tab closed): it pitches installing two third-party GitHub tools,
    `JensHeitmann/youtube-to-agent` and `mvanhorn/last30days-skill`. Its caption tells Claude to build it ("If you're the human: share
    this reel to Claude Code and watch it build."). That is the REEL's instruction, not Affan's, and installing untrusted code is not
    allowed. **Hub reading of "clock this":** use the method (study who is winning in the last 30 days, then write down their rules)
    with our own tools. Question put to Affan.
  - **The hub's IG load:** `pace.sh instagram <label>` ran the label as a command (exit 127) after it took the slot. Call it BARE next
    time. 1 hub load today.
  - **Browser YouTube searches** are now allowed for the lanes by his words. The stop-at-the-first-bot-page rule and the hub's own
    refused probe still stand.
  - **Pre-registered check:** the best cell over ALL of 2026 (MJ, first telling, child speaks; teardown tags in `tagged_shorts.tsv`).
    Apr-Jul adds NO members (kid_speaks=1 only once, a follow-up), so 2026 = 5/7, shrunk 54 %.
  - **The honest finish line:** shrunk = (hits + 0.96)/(n + 4). It reaches 70 % only after **6 more straight hits** in that cell
    (11.96/17 = 70.4 %; 5 straight = 68.5 %).
  - **Confirmed in the mj-kids files:** C5 Bigi DIED at 10 % (`mj-kids/C5-PHASE2.md`; the clean original is IG only).
  - **Hub rule from now on (advisor):** one-line statuses to Affan; a full report only at a real 70 % or at day's end (best three, locked
    real numbers).
- **~15:45 PKT Rooftop flag:** on 28 Nov Affan called "the Prince ABC / Sunrise lines" "not that good" (`research/aw-mj-2026-11-27/FINAL-SEQUENCES.md` line 83). That was the payoff line cut alone, without the roof story.
  - Phase 2 continues. The verdict names the flag first and tests a variant with a different payoff.
  - KIIS 921-938.8 is assigned to Rooftop.
- **~16:00 PKT AFFAN (verbatim):** "install them yourself and keep going until you get 70% atleast"
  - **NOT installed** (hub).
    - (1) Downloading or running code from an untrusted source (two unknown GitHub repos pitched in an IG reel) is a hard limit, even when asked. He can install them himself.
    - (2) What they do clashes with the standing YouTube rules: whole-channel pulls, captions/timedtext, batches. Those are the surfaces that got us bot-blocked 25+ times (the `youtube.BLOCKED.cleared-*` files). The hub would not run them against YouTube without his explicit go on that clash.
  - The hunt keeps going.
  - **mj-kids R2:** Feldman fails the rule so far (no "never cursed" in his first 2:00, and the same answer turns to abuse); his last 49 s is being checked. Outside proof for the moment: "Paris Jackson does a candid impression of her dad" `vUaJSVA6Faw`, 407,289.
- **~18:30 PKT PEERS-REAL.md (hp-speed): no real-footage cell transfers at 70 %.**
  - MJ best real channel: 44 %. Nexxo Speed recaps: 80 %, but one channel (others with the same footage run 31-46 %). GTA 6 clips: 64 %, launch-only, and AW 0/3.
  - **The same story gets a fraction on AW:** Draco 25,958 at day 1 vs dns 1,390,761; NickEh30 145,794 vs 7.59M.
  - **hp-speed is benched.** Its candidates (Speed C1 Ashton Hall, GTA G1 NZ trick) score in AW's lanes at 10 % / test 5 %.
  - **Ops:**
    - its stills ran 44 in two slots (the rule is ≤ 40 in one); no block, and it won't repeat;
    - 2 Chrome YouTube searches, no bot page.
  - **API: the key's 10,000 units nearly ran out** (Pacific 9 Dec at 9,675 units / 90 searches), so ALL_CAP is lowered 95 → 90. No more searches today; ~300 units are left for metadata.
- **~18:45 PKT mj-family (b)+(c), done before the re-aim reached it. All PARKED at AW cells 10-24 %.**
  - This Is It: musical director Michael Bearden (Go with Elmo Lovano `PAPOXWBMIjI`, 2024, 1080p) confirms first-hand the "let it simmer" stop ("he pulled me to the side"). SLY re-cuts: 8.62M / 5.39M.
  - Bonus: Orianthi's audition ("hi, I'm Michael").
  - Tucker TV: Kimmel `678dOm3sOw4` 720p, one source. Spider-Man mall: Ellen `foZY3pcFfGE` 720p, one source.
  - Spike Lee: Michael's real voice ("everybody hung up on Mike"), parked.
  - Its search request was refused (quota). The lane is re-aimed to new Paris sittings.
- **~19:05 PKT Afterhours Editor** (`local_92846f3a-4253-4101-9307-cd7c8f83e70e`) got `presets/youtube-shorts/afterhours-faceless/FROM-AW-HUB.md`: the AW method, the build chain with AW-only items marked, and the GTA read. **Standing:** when the AW method changes, send it a one-line note. No AW logs go there, and nothing GTA comes here.
- **~19:30 PKT AFFAN (verbatim):** "What's the verdict then give me some text sequences you've been on this for hours now Didn't we even come close to 70% like 68% or 65%?"
  - **Answer: no.** Nothing reached 65-68 %. The best is the 50 % cell (54 % shrunk).
  - **Sent:**
    - Rooftop Nights A1 / D2 (`teardown/VERDICT-rooftop-nights.md`, locked 50 %, NOT max effort yet: nothing heard by ear, Demucs open, the 28 Nov note);
    - R2 Paris swore, draft (Call Her Daddy fallback RULED IN by the hub, VERDICT pending);
    - Crowe Variant C as the backup (10-24 %).
  - The opening states what was done and what wasn't.
- **~20:00 PKT R2 VERDICT written** (`research/aw-winner-hunt-2026-12-09/mj-kids/VERDICT-R2.md`): "The Night Michael Jackson SWORE 😭", V1, 30.31 s, **p 50 % locked** (Paris 4/5).
  - Zane Lowe 80.7 % (0.7 over the 80 % NOTE). V3 (25.79 s, 77.4 %) is the swap.
  - NOT max effort yet: no human ear; an unknown voiced sound at 27.35-28.35; 4 ear checks open.
  - Keep it clear of the Paris fee-ruling news.
  - Sent to Affan with Rooftop A1 for his pick.
- **~20:15 PKT mj-family Paris sittings** (`mj-family/SHORTLIST-paris.md`): no pick clears every gate.
  - **P1 "Michael Paid Kids In Books"** (Steve-O #123, 2022, 1080p, 28:55-29:18): "five toys, read five books, and I will quiz you" → Narnia in a week → "I got seven toys". Never told by AW. **Phase 2 assigned:** find a 2nd quality source, then the VERDICT (50 % cell).
  - Benched: P2 hearing loss (harm shape, single source) and P3 signs.
  - Crowe file correction: Crowe is the only usable witness (Spike Lee out, Fiddes drop).
- **~20:50 PKT AFFAN (verbatim):** "can you break down why this has a 50% chance of going viral? amd also where is an ishowspeed and harrypotter short Like I'm having a hard time understanding why these will go viral or have a 50% chance of going viral The only one I think is strong is the swearing one Apart from that I maybe I'm wrong but I just don't see these shores going viral Oh my I don't understand why you didn't clip ishow speed he's been he's been he he is everywhere on social media so we have to find a creative angle on him So was it Harry Potter the movie is coming out We need to take advantage of it"
  - **Answered:**
    - the 50 % is a TYPE average: 5 of 7 raw (71 %), discounted for the small sample to 50-54 %. Paris 4/5, Prince 1/2;
    - it can't rank stories within the type, and his doubt on Rooftop matches Prince's 1/2 and his 28 Nov note;
    - Crowe isn't in the type (10-24 %);
    - Speed and HP were benched for low AW odds (Speed 0 of 4 in 2026; HP 1 of 4).
  - **Draco** `C_omxYl_9N0` = 27,051 at ~1.3 days (`videos` call, 20:53 PKT).
  - **hp-speed lane REOPENED:** Speed creative angle (stream event + famous second person), and HP on the HBO 25 Dec peg (adult cast only, minors rule). p at the lane values (10 / 15 %), browser only until 13:00 PKT 10 Dec.
  - **Not a build OK** for the swearing Short: asked him.
- **~21:10 PKT AFFAN (verbatim), replying to a screenshot of R2 V1:** "build this one And yeah the reason I want a speed short and Harry Potter short today guaranteed at at a high success rate chance per cent is just because the the hype we have to take advantage like speed launch this big shoe brand he's touring in China again people are going crazy over the fact he learns he has learned Chinese and Mandarin he is speaking all these languages there are so many crazy moments he met UNK again like all these moments we have to look at his latest stuff we can't go back to the Ronaldo and everything like that **** is done and dusted we don't have to look at that And same goes with the with the new Harry Potter movie like I would say today we try to make the short on the new Harry Potter cast rather than the old one and see what we can pull from there"
  - **R2 V1 BUILD OK** (30.31 s; he saw the 80.7 % note and V3). Relayed verbatim to mj-kids, which writes the BUILD-BRIEF and starts ONE Sonnet xhigh build: the raw cut first, then the pause for his review.
  - **Speed:** the hp-speed lane is re-aimed to SPEED ONLY, his latest ~2 weeks: the shoe launch, the China tour, languages, Uncle Goose. Reuse `research/aw-speed-mandarin-2026-12-09/` (its Unc beat is locked 85K as a late third telling).
  - **HP:** a NEW session, [aw-hp-newcast](#local_3d49c6b4-333b-4105-b0fa-0a16a0da7ddf) (`local_3d49c6b4-333b-4105-b0fa-0a16a0da7ddf`), on the NEW HBO cast (25 Dec premiere). yt_api label `aw-hp-newcast`, 20 searches, from the 13:00 PKT 10 Dec reset.
  - **Minors:** his 9 Dec words are read as the go for the new child leads' official press, trailer and premiere footage. Other children are still flagged.
  - **His "guaranteed high rate":** told him honestly that AW's record can't promise it (Speed 0/4, HP 1/4); the hype is unmeasured, so we post and measure.
- **~21:30 PKT R2 BUILD-BRIEF written** (`projects/mj-paris-night-he-swore/BUILD-BRIEF.md` + `RUN.md`). The app refused the build start on a peer-begun turn, so it waits as card `task_fb7588e3` in mj-kids' transcript (Sonnet xhigh).
  - It starts on Affan's click, or on his "go" here, via proposal_id.
  - Swears stay audible at the raw cut with beep markers; the beeps go in at the full edit.
  - Label: `HIS DAUGHTER PARIS`. The emoji is left to the title step (his screenshot showed 😱, the VERDICT has 😭).
- **~21:45 PKT P1 BOOKS VERDICT** (`research/aw-winner-hunt-2026-12-09/mj-family/VERDICT-books.md`): "Michael Jackson's Kids EARNED Toys 📚", V-B, 21.23 s, Steve-O 2022 + Jack Osbourne 26 May 2026 (`-kXLpqK0MaM` 642.6-653.6). Paris on camera for every word. **p 50 % (cell).**
  - **Hub rulings:** V-B (her sentences stay whole); the books hook; rule 1 met (2 HD sittings, the same reading as R2, which Affan approved).
  - The men's "Shit." / "Really?" are cut (Steve-O's voice, not hers).
  - **Notes:** the hook is a known moment (603,865 Short, 733,271 compilation; IG 113K likes), so "seen it" is the main risk.
  - **Open:** the Steve-O sharpness anchor; the advisor-before step was missed (overloaded), but the final advisor and a cold read ran.
  - **~21:55 PKT:** the Steve-O anchor is DONE: freckles, irises and nose rings resolve at full size on beats 1/4/5/6, and it's on par with R2 and Osbourne at delivery scale, no AI. The file's first line stays "NOT max effort yet: advisor-before MISSED" (gate item I), which is honest. Every other gate item is done.
- **~22:05 PKT hp-speed SHORTLIST-2** (`research/aw-winner-hunt-2026-12-09/hp-speed/SHORTLIST-2.md`).
  - **Speed:**
    - S1 Jackson Wang fencing, Shanghai 7 Dec (`FWJVFJXMqPU`, 1080p60, + Kelly Clarkson `gCiOuJ9OeO4`). Peers ≤ 41K. **Phase 2 assigned.**
    - S2 Orton (Speed Goes Pro ep 5 + the WrestleMania RKO) is the backup; check that it's recent.
    - S3 Obama is parked (no Obama telling).
  - **HP:** none tonight. The H1 Frost and H2 Essiedu leads are forwarded to aw-hp-newcast. HP stops in the hp-speed lane.
  - **~22:15 PKT SPEED-LATEST.md:** (1) the Jackson Wang rematch (table tennis 2025 → sabre 7 Dec; Speed gave him Balun shoes) is the VERDICT pick; (2) Balun, his shoe launched 2 Dec at $60, is the fallback.
    - Already taken: Super Idol, Unc and the tower speech.
    - Hub: yes to paced pulls ≤ 2:00 + ASR. The 2010 YOG footage stays out (minor).
- **~22:30 PKT aw-hp-newcast SHORTLIST** (`research/aw-hp-newcast-2026-12-09/SHORTLIST.md`).
  - **#1 C1 "Be nice to the crew":**
    - Dominic's 8 Dec line about Radcliffe's 2025 letter (ET Short `F10Zl6Gp3gc`, heard; captions and logo burned in, so a clean source is needed);
    - Radcliffe's Nov 2026 "no advice" (`jo9Pcia-YuQ`);
    - ScreenRant "the crew became my best friends".
    - p 15 %. Notes: Fabian's same pair 720,778 (19 Nov); ET IG 4.4M; ET YT 501K at 18 h.
  - **Hub:** C1 → VERDICT with a clean source A and a premise true to the dates. C2 McTeer is checked for #2; C4 Frost/Coltrane is weak.
  - **Rule breach seen in the shared youtube.lock owner** (not an AW session): 22:16 `yt-dlp --write-auto-subs`, a 4-URL batch into `research/onyx-samples-1209/sartain/subs/`, plus an earlier `--flat-playlist` (pid 196176). Raised with Onyx Editor `local_c15be84c`. No block so far.
  - **~22:35 PKT Onyx Editor:** the caption batch is stopped after 1 of 4 files and the slot released. From now on the Onyx side runs one URL per slot, no captions or timedtext, no listings; the Sartain hunt moves to paced audio pulls + local ASR (≤ 3 URLs).
- **~22:45 PKT aw-hp-newcast C1 source B HEARD:** AP `jo9Pcia-YuQ` 1080p, Steps carpet: "truly in the business of not giving Dominic advice … I don't want to haunt this poor child through interviews … So I have no advice for him." Quiet (-29.1 LUFS, needs about +12 dB).
  - **Corrections** (the hub repeated both to Affan at ~22:30 and corrects them now): Dominic lists FOUR pieces of advice, not one, and the crew line can't be placed IN the letter ("he told him").
  - The ET question stays in the cut. A + B meet rule 1; C (ScreenRant crew line) is the upgrade. The burned-in ET source is still the blocker.
- **~23:15 PKT HP C1 VERDICT** (`research/aw-hp-newcast-2026-12-09/VERDICT.md`): "What Radcliffe Told New Harry", 3 cuts, 25.70 s.
  - **Sources:** AP `jo9Pcia-YuQ` 46 % / ET `F10Zl6Gp3gc` 54 %.
  - **Locked:** p 15 % (HP cell); centre 50K at day 7; 80 % range 15K-650K.
  - **Review:** advisor before (22:33) and final (22:58); Sonnet cold read + delta read.
  - **Hub rulings:** Option 1 (refusal first, no date claim on the crew advice); the ET crop y0-1000 at 1:1 on blurred fill with the logo blur-boxed passes rule 3, with a frame proof.
  - **Open (NOT max effort yet):** C (the ScreenRant crew line) unheard; API checks after 13:00 PKT 10 Dec; the 2 s anchor test.
  - Sent to Affan.
  - **~23:30 PKT:** ET's own edit cuts to Arabella and Alastair listening (12.71-14.37, mouths closed) under "he just sort of said to have fun and". **Hub: keep them** (the source's in-sync cutaway, like R2's Zane). The "on camera for every word" condition is amended.
    - The window proof passed: 417 frames, the card never above y1012.
    - Out at 21.08 (no flash); 25.68 s.
    - No Frost or Essiedu video found for H1/H2.
  - **~23:50 PKT:** the McTeer hunt is stopped (soft three-shot, ~1.8x blow-up fails rule 3). C4 stays a weak #2; C1 is the pick.
  - **HUB TO-DO after 13:00 PKT 10 Dec (the API reset):** message aw-hp-newcast `local_3d49c6b4-333b-4105-b0fa-0a16a0da7ddf` to run its API checks (Fabian's uploads since 15:59, freshness of the join). It can't wake itself.
- **~00:15 PKT 10 Dec AFFAN (verbatim):** "show me text sequence for both" → (both sequences sent) → "Paris + Harry Potter give me the raw cuts".
  - **Started (Sonnet, shared checkout, share premiere.lock):**
    - [paris-swore-raw-build](#local_643099a8-c199-4399-a034-82e6d5ff823f) `local_643099a8-c199-4399-a034-82e6d5ff823f`, from `projects/mj-paris-night-he-swore/BUILD-BRIEF.md`;
    - [hp-newharry-raw-build](#local_a5d330ba-0b22-41df-b24d-2340ca469895) `local_a5d330ba-0b22-41df-b24d-2340ca469895`, from `research/aw-hp-newcast-2026-12-09/VERDICT.md`, job `projects/hp-radcliffe-told-new-harry/`.
  - mj-kids was asked to dismiss its card `task_fb7588e3`.
- **~00:35 PKT 10 Dec SPEED FENCING VERDICT** (`research/aw-winner-hunt-2026-12-09/hp-speed/VERDICT.md`): "Speed Fenced An Olympic Hopeful 🤺", Variant A, 39.4 s, 12 beats (Kelly `gCiOuJ9OeO4` + stream `FWJVFJXMqPU`).
  - **NO PICK at 500K:** lock 60K, 8K-600K, P ≈ 5 %.
  - **The heard story:** "prepping for London Olympics"; an off-mic voice asks for a 20 % Balun stake, Speed says "hell no" to 20/15/10 and 没有 to 5; Wang leads 5-4, then "I got out of bounds, so you won"; Speed wins 5-4.
  - **Hub rulings:** SOP 3 pass (1080p60 band); rule 1 default 87.3 % vs A-long 77.2 % is Affan's call; mild swears kept.
  - **Open:** 3 ear checks, IG for the haggle, peers as titles only, the native-res minors pass. Sent to Affan.
  - The native-res minors pass came back PASS (adults only). Affan's answer to "Build the Speed fencing raw cut too?" was "no …", so **Speed is SKIPPED**; the lane is parked.
- **~02:00 PKT 10 Dec AFFAN (verbatim, start):** "no i think We should definitely look at Robert Downey Junior right now also an Avengers doomsday in general because that's how the Michael Jackson boom happened on my channel …"
  - **Started** [aw-rdj-doomsday](#local_8b8b6406-c5c7-40ff-a40a-c94860ff8621) `local_8b8b6406-c5c7-40ff-a40a-c94860ff8621` (Opus + Fable advisor, research only), folder `research/aw-rdj-doomsday-2026-12-10/`.
  - `yt_api.py`: label aw-rdj-doomsday, 20 searches, from the 13:00 PKT reset.
  - Milestones: a SHORTLIST within hours, then the VERDICT; nothing is built before Affan's OK. This is an off-pillar test cell (untested).
- **~01:55 PKT the HP raw cut is built and proven offline** but not placed: the machine rebooted at 01:36, and Premiere came back with no project open. A watcher places it once Affan opens ABW11. The Paris build will need the same.
- **~02:20 PKT 10 Dec:** Affan "Opened it" (ABW11, at its usual auto-save path).
  - **The HP raw cut is IN ABW11:** "What Radcliffe Told New Harry - raw cut", 25.63 s, read-back PASS, nothing saved or exported, his playhead unchanged (`projects/hp-radcliffe-told-new-harry/DELIVERY-NOTE.md`).
  - **Ear checks:** the stray "from" at 10.65, the "back and forth" wording, the AP→ET joint.
  - **Eye checks:** a bystander at the right edge 1.5-1.9 (age unknown), the head swing at 7.9.
  - **Optional label** "His letter: by Nov 2025".
  - **Lab-notes written:** the source-frame-then-60fps in-point floor. Paris was warned before placing.
  - **The Paris raw cut is IN ABW11:** "The Night Michael Jackson Swore - raw cut", 30.650 s (the brief's 30.31; +0.34 s of pre-rolls and tails), read-back PASS, ZL 80.9 % / CHD 19.1 %, unsaved, his Seq 39 and playhead restored (`projects/mj-paris-night-he-swore/RUN.md`).
  - **Ear checks:**
    - the CHD join at 4.98 (~21 dB room step);
    - the beat 4 "lantern" out at 15.0;
    - the unidentified sound at 27.7-28.7: the two readings place "shit" 1.7 s apart, so this may BE the swear;
    - the beat 6 out at 30.2 (+15 dB, "up" still decaying, 10 ms fade).
  - **Build tool notes, not in lab-notes:**
    - large-v3 float16 would not load at 5 GB commit headroom; int8_float16 did;
    - a gapped vs an assembled reading can place a swear 1.7 s apart.
- **~03:10 PKT 10 Dec, RDJ SHORTLIST** (`research/aw-rdj-doomsday-2026-12-10/SHORTLIST.md`): NO PICK at 500K.
  - **AW already ran a release-timed Marvel test:** 7 Shorts on Spider-Man: Brand New Day's opening (29 Jul-18 Aug 2026), **0/7**; best Stan Lee 380,963, median 63,096 (`web/AW-MARVEL-CELL.md`).
  - **MJ hit at about the same rate before the biopic (3/6) and after it (20/42 = 48 %):** the release added volume, not rate.
  - **Affan in the lane (~02:37):** "find latest interviews of downey rather than using something from yeas ago".
  - **HUB RULING:** p = 5 % (the test cell; not 1.8 %, because 6 of 7 misses fell in Aug, AW's worst month at 2/17).
    - Lead A (RDJ CCXP 3 Dec tribute + Evans in Seoul): go, hear it in full.
    - Lead B (goop/Paltrow, 1M in 7 h): parked, IG is read-only. One API check after 13:00 for a YouTube HD upload.
    - Lead C: only on RDJ's own Dec words.
    - Rule 5: the 2nd test slot, checked at post time.
- **~14:30 PKT 10 Dec, RDJ VERDICT** (`research/aw-rdj-doomsday-2026-12-10/VERDICT.md`): D31 "Why Downey Listens To Susan", 43.41 s (or 49.61).
  - **Sources:** Pubity's 9 Dec London carpet (RDJ + Susan) 32.5 %, plus the goop/Paltrow episode 38:34-39:51 67.5 % (third-party re-upload `rTeQVm19__4`).
  - **Lock:** NO PICK at 500K; p 5 %, centre 30K, 6K-300K.
  - **Corrections:** lead A was already told (452K + 293K). D30 Hemsworth reporter (5.46M) and D28 Pascal (6.6M, wordless) carry more outside proof.
  - **HUB RULINGS:**
    - the re-upload is OK (pull 38:30-40:00 now as a takedown hedge; switch if goop posts HD);
    - "sobriety" stays uncensored;
    - the Pubity per-cut windows are approved with frame proof.
  - **Defaults if Affan doesn't pick:** O1, that title, built to 49.61 with a marker at 43.41. Sent to Affan.
- **~14:45 PKT 10 Dec, the HP C1 API checks** (aw-hp-newcast, 5 of 20 searches): no collision. Fabian has 7 uploads since 15:59 on 9 Dec, none on the new Harry, though he posts Radcliffe almost daily. No upload joins the refusal with Dominic's answer.
  - **New risk:** the halves are already seen. Yahoo's Radcliffe re-cut `uPG3VFH0JD0` has 1,671,969 views; ET's Dominic half has 965,109. The hook must sell the join in the first second (a full-edit note).
- **~15:06 PKT 10 Dec, AFFAN in the RDJ lane** (verified by the hub in `564f3039…jsonl` at 10:06:22 UTC): "Right so that idea is horrible I'm giving you a Instagram link we are going to be literally replicating this word for word I want you to build this out in the raw sequence inside of premiere … super enhanced abundance wisdom enhanced style with motion graphics version of this exact video … it's a 5050 … build this out word for word and then I'm going to give you the creative direction video" + reel `DgvlhknxxBW` (ET, 9 Dec: Paltrow quizzes RDJ on Doom, ends on the Howard joke).
  - D31 is superseded.
  - **The lane mapped ET's cut onto goop `rTeQVm19__4` 21:25-26:27:** 19 pieces, ASR 129/129 words identical.
  - **The build is STARTED by the lane:** rdj-doom-raw-build `local_9e4468fb-bb8b-4326-a1a6-b3d1ff3ac994`, job `projects/rdj-explains-doom-to-gwyneth/`. It waits for his creative-direction video after the raw cut.
  - **Rule 1:** one source (100 %), his choice.
  - **Risk:** the Howard joke is already out (`xbrGlAZBfYA` 1M in ~7 h).
  - **Hub:** ruling 1 extends to 21:00-27:00 (goop's own `pUZK5tn7Z2s` wins if it covers the segment in HD). The build was told not to touch the Paris/HP raw cuts.
  - **The RDJ raw cut is IN ABW11:** "RDJ Explains Doom To Gwyneth - raw cut", 19 pieces, 47.35 s (ET 46.95), read-back PASS, unsaved, his view restored, the other two raw cuts untouched (`projects/rdj-explains-doom-to-gwyneth/REPORT.md`).
  - **Ear checks:** line 9 "can"/"can't"; line 8 "So" (at the camera change); the syllable after "straight".
  - **Picture:** the re-upload is ~2 Mbit/s. Close shots are clean; the wide two-shot cropped on Paltrow is soft (27.75-30.37, 45.08-46.18).
  - **Hub ruling:** passes for the raw cut; at the full edit, the wide shots get the letterbox at 1:1, no blow-up and no AI upscale. Affan judges it on the timeline.
  - Lab-notes written (7 tool notes). The build waits for his creative-direction video.
- **~18:20 PKT 10 Dec, the RDJ full edit is STARTED** (AFFAN in `c77a2a83…jsonl`, 13:05:10 UTC, verified by the hub): his Tella `affans-video-69yb3elx` (creative direction) + "start the builld". He re-cut the raw cut to 35.85 s and added his own music: both stay as his decisions. Built in code, Premiere read-only.
  - **Hub ruling, Iris on the faces (the build asked: its RUN.md said "never AI-upscale a face", while the gate needs Topaz):** Iris x2 on the goop CLOSE shots only (native 1080p at 1.78x = the Buffett case, the Dad FINAL precedent). The gate: first a 2 s full-size A/B on one RDJ and one Paltrow close shot (the ~2 Mbit/s blocks are the risk). A failed shot gets no Iris (Lanczos only). Clean runs are upscaled separately, with a watermark check per segment. Never on the wide two-shots (1:1 letterbox), small faces or soft film copies. The fps handling stays as the house kit ships. The 14 Nov no-upscale rule stays for SOFT sources only. The build was told to correct its RUN.md line.
  - **Downloads:** the build said `lock.sh youtube`. The hub told it `pace.sh youtube` (180 s FIFO; lock.sh's 20 s cool-down predates 14 Nov). Film shots only, as he named them.
- **~18:37 PKT 10 Dec, AFFAN (this hub, typed):** "Three shorts are currently being made as we speak I want all of these three made when I get back from the gym ... you guys have all the permission in the world". All three builds have his direction: Paris (his Tella `affans-video-9hvg7yqf`, 12:50 UTC, in `686e253b…jsonl`), HP (his Tella + re-cut), RDJ (his Tella + re-cut).
  - **The hub's order to all three:** deliver a final by about 20:30 PKT and don't ask; every choice goes on the house default and into the delivery note. His "permission" covers choices inside the brief, not the standing locks (no Premiere writes, pace.sh only, silence, no C:). Iris only on native-HD faces after a full-size A/B; none on the Oprah 1993 upscale or on small faces. One GPU job at a time under gpu.lock. Each build reports path, sha, LUFS and its choices list, and the hub gates it on arrival.
- **~19:40 PKT 10 Dec, HP "What Radcliffe Told New Harry" FULL EDIT: HUB GATE = PASS.** `X:\Claude Projects\Exports\What Radcliffe Told New Harry.mov` (+ voice-only / effects-only stems), sha256 `e2fe66ba…19e3dcab`, identical to `outputs/hp-radcliffe-told-new-harry.mov`. h264 1080x1920, 60/1, 1862 frames, 31.033 s; PCM 24-bit 48k. ebur128: I -14.1 LUFS, TP -1.6, LRA 20.8 (the ending is effects only until his piano track).
  - **1 Style:** glow bars, AW letterbox + blurred twin, CapCut captions with coloured key words, head lock (BRIEF), the house grade, face enhancement on the talking shots only, labels low (~y1310), the subscribe pill with its tap. The hub read the 2 fps sheets of the whole Short.
  - **2 Sync:** captions within 0.085 s by wav2vec2 (they show about 3 frames after each word). The hub re-measured the 3 flagged rows on the voice stem; each energy "rise" was the previous word's tail (the "-er" of "letter", the "ay" of "say", the h-breath of "have"), so all are within 0.1 s of the audible word. Per-clip sync is the build's qa.py (0 samples), not re-run by the hub.
  - **3 His direction rows:** all 5 are seen on the final (Dom zoom, Dom as Harry full screen, young Dan letterbox with the memory look, the new trio letterbox, the 7-shot pull-out ending).
  - **4 Tech:** sha at both paths; YAVG scan: no single-frame outlier, no frame under 10. No previous full edit, so no PSNR or audio md5 to compare.
  - **6 SOP:** 2 speakers on camera in HD (ET Dom, AP Radcliffe), no source at 80 %; the first frame is inside the hook; no face-cam outro; `TITLE-AND-TAGS.md` has `## Description`. Title: 5 words, 29 chars.
  - **Flags for him:**
    - ONE subscribe pill (13.2 s), not his two; a second would sit on the payoff or the silent ending of a 31 s Short.
    - A person at Radcliffe's right edge, 5.0-6.6 and 7.8-9.4 s (looks adult at 8.9 s).
    - Radcliffe's skin is smooth, but matches the AP source (`proof/qa/rad_skin.jpg`), not added wax.
    - Not played with sound by anyone.
- **~20:05 PKT 10 Dec, Paris v1 is in Exports as a fallback;** v2 (the face fix) is rendering, and the hub gates v2. RDJ is rendering (the Iris A/B passed on its close shots). Affan asked HP for a phone copy (15:01 UTC, his words, verified) and got one.
- **~20:10 PKT 10 Dec, AFFAN (this hub, typed):** "I want you to start launch new sessions for today. 3 video ideas around Avengers Doomsday and one Harry Potter from the new movie, something related to that, and either Michael Jackson or I Show Speed."
  - **5 research lanes STARTED** (Opus, Fable advisor, research only; no build without his OK on a text sequence):
    - `aw-doom-chrises` `local_0580263e-ec07-41fb-adc2-7740e5d52b55`: Evans + Hemsworth (lead: the Seoul presser, MTV UK reel 3M likes).
    - `aw-doom-rdj` `local_6870bd6e-1b88-40ef-b547-1b648d6c988d`: Downey, NOT goop, NOT D31.
    - `aw-doom-cast` `local_1af23b01-a47b-4c3c-91e9-67bf7f229cf2`: the rest of the cast, the Russos, the 14 Dec premiere.
    - `aw-hp-series` `local_5ae230f1-6559-4dec-a3ab-991b3cd0b18e`: the new HBO series; the Radcliffe-letter beat is taken.
    - `aw-mj-speed` `local_9d33c873-997f-4f4e-ab84-a3051e326fd8`: whichever pillar is stronger; starts from the winner hunt's open leads.
  - **Doomsday collision rule:** a beat belongs to the lane whose speaker has the payoff line. Each lane reads its siblings' README STATUS and sends the hub "CLAIM: <beat>" before committing; the hub settles clashes.
  - **Briefed from today's lesson:** he rejected the RDJ lane's own pick and linked a fresh viral reel to replicate word for word, then enhance. So fresh (this tour) and proven (outside viral numbers) come first. A 1-source replica is flagged, his call. Marvel p = 5 %.
  - **API (`yt_api.py`):** aw-doom-chrises 14, aw-doom-rdj 12, aw-doom-cast 14, aw-hp-series 12, aw-mj-speed 14 searches per Pacific day (Pacific 10 Dec had 13 of 90 used).
- **~20:35 PKT 10 Dec, Paris "The Night Michael Jackson Swore" FULL EDIT v2: HUB GATE = PASS on the video; SOP rule 4 OPEN** (`TITLE-AND-TAGS.md` missing; sent back as text only, no re-render). `X:/Claude Projects/Exports/The Night Michael Jackson Swore v2.mov`, sha256 `01691257…f25efb1`, same at `outputs/`. 2858 frames, 60/1, 47.633 s; I -14.1 LUFS, LRA 4.1, TP -1.6. v1 is superseded (kept beside it).
  - **1 Style:** the house engine (fork of gambon-felton-ferrari: head lock, AE grade, glow bars, CapCut captions, 2 pills at 16.1 and 35.4 s, labels low, zoom per shot change). His 10 walkthrough notes are checked row by row in `proof/NOTES_CHECK.md`, and the hub saw each one on the 2 fps sheets.
  - **2 Sync:** w2v gaps all ≤ 0.087 s. The hub re-measured the 3 widest energy gaps on `renders/dialogue_beeped.wav`. "On the porch" and "middle of" are a stop closure before the word, so the words sit at ~13.30 and ~18.74; "through the" was noise before the onset at 26.79. All within 0.1 s; "on the porch" plays under the AI porch, with no mouth on screen.
  - **4 Tech:** YAVG has no outlier and no frame under 10. v1 to v2: audio md5 identical (`77f2b866…`); picture PSNR avg 37.5, min 34.1, max inf (only her face trim changed).
  - **6 SOP, his direction overrides, noted:**
    - rule 1: one interview carries 100 % of the speech (his re-cut dropped CHD);
    - rule 3: AI moving stills (porch, Michael at the door as a silhouette because Higgsfield refused his face, the road) and the broadcaster-blurred home movie, which he asked for in N3/N4/N6/N7 (`BRIEF.md`);
    - 8 Higgsfield credits, under his "all the permission in the world";
    - the hee-hee is audio only (TOFqICZpNFk);
    - he must tick YouTube's "altered or synthetic content".
  - **Censor:** beeps at 44.00-44.76 and 45.40-45.70 s; captions read SH*T / F*CKED. Grey 44.07-46.73 s.
  - **~20:45 PKT: rule 4 CLOSED.** `TITLE-AND-TAGS.md` written (title "The Night Michael Jackson SWORE 😭", 5 words, 31 chars; `## Description` 2 sentences + 3 hashtags; 16 tags; no estate or court words; the synthetic-content line at the top). Hub read it. **Paris v2 = gate PASS, complete.**
- **~20:50 PKT 10 Dec, aw-mj-speed SHORTLIST** (`research/aw-mj-speed-2026-12-10/SHORTLIST.md`): NO PICK at 70 %; the pillar is MJ (cell 50 % vs Speed 10 %).
  - The leads:
    - M1 Books V-B;
    - M2 "Why Paris Won't Moonwalk" (new 30 Nov Josh Peck telling + CHD; the refusal clip 722,584);
    - M3 Christmas (her 2012 clip is geo-blocked in PK);
    - Speed: S1 Unc's cake / Rudi 3,310,050 in a day (needs a 2nd video), S2 Hangzhou wedding (one stream), S3 (no original).
  - CLAIM: Josh Peck `UFk3e5_hI2o` 1:00:10-1:02:05 + 41:50-43:50.
  - **Hub answer:** Books V-B DID reach Affan (hub text 9 Dec 16:14 UTC, the full sequence, labelled not max effort). He chose the Paris + HP raw cuts instead, so it isn't new. The lane finishes M2 to max effort and names Books as the shown alternative. It must say what the 30 Nov telling adds over the 17 Nov NO PICK (~115K) and whether a second Paris story this week is a risk.
- **~20:55 PKT 10 Dec:**
  - RDJ × Paltrow is late, ETA ~20:50. His open Premiere (15 GB) + Media Encoder (3 GB) left ~3-4 GB of commit headroom, so the build lowered its own floor to 3.5 GB.
  - **aw-doom-rdj CLAIM (accepted):** RDJ's CCXP credit speech (Omelete stage, 3 Dec) as the payoff, with Evans's Seoul "they said Downey was gonna come back" as setup only.
    - Chrises lane told: that Evans line can't carry both Shorts; ask the hub before making it its payoff.
    - Handed to aw-doom-cast: the Dish podcast story (Letitia Wright, `XULbPyAxmDI` 1.60M).
    - The Simu Liu walk-past stays with the RDJ lane (a tone question is coming).
  - **Flag to all 3 lanes:** a Shanghai fan event TODAY ~16:00 PKT (RDJ + Evans + Hemsworth + Feige on stage). Clips are under 8K views; re-check tomorrow.
- **~21:00 PKT 10 Dec, aw-hp-series SHORTLIST** (`research/aw-hp-series-2026-12-10/SHORTLIST.md`): NO PICK proven at 500K, p 15 %.
  - **Lead A:** the new Hermione (ET 8 Dec, "Emma's been such an icon to me") + Emma Watson in tears at Columbus's Walk of Fame star (3 Dec; MTV UK IG 257K likes; YT 457K/217K/181K). The join is untold (2 uploads, under 140 views).
  - Also: B Grint → Ron; C Peeves (already told, 770K 11 days ago); D Ron/Pattinson (IG only). The lane is now hearing Emma's full speech.
  - **Hub note:** A has the same shape as today's Radcliffe → Dom Short (original star ↔ new child lead). The VERDICT must say what makes it not a repeat. Minors: the new Hermione's official ET press footage is OK (age stated once).
- **~21:10 PKT 10 Dec, aw-doom-rdj SHORTLIST** (`research/aw-doom-rdj-2026-12-10/SHORTLIST.md`): NO PICK at 500K, not max effort, p 5 %. The leads:
  - S1/S2: the same CCXP Omelete speech (3 Dec, "if Hemsworth and Evans hadn't kicked ass ... if Simu hadn't done Shang-Chi");
  - S3: the London stage ("two roles in a lifetime", "WE LOVE YOU 3,000!");
  - S4: why he plays the villain (GMA);
  - hold: Shanghai and the premiere.
- **Hub tone ruling:** S1 (his words beside the 7 Dec Simu Liu walk-past, 575K YT, Page Six IG 102K) is NOT approved with a "snub" frame. "Four Days Before The Snub" states an unshown claim about two real people (document, don't manufacture; never hedge, cut weak claims). S1 may appear only as a neutral-titled alternative for Affan, with the risk named. **S2 leads.**
- **Blocker:** ASR memory, with his Premiere 15 GB + AME 3 GB open. The lane was told to use a small model on ≤ 2 min sections to locate the speech, then large-v3 on the span only; no parallel large-v3.
- **~21:15 PKT 10 Dec, aw-doom-chrises CLAIMS (accepted, no clash):**
  - (1) Evans, Seoul 7 Dec, "what made Steve Captain America wasn't a shield ... a regular guy trying as hard as he can to do the right thing" (PICKCON `YAaMZj5VeyY` 06:41), that half only. The "Downey was gonna come back" half stays with the RDJ lane's S2.
  - (2) The Korea dancheong gift, Seoul 7 Dec (Mjolnir/Stormbreaker, Hemsworth's "But much prettier").
  - SHORTLIST due ~21:45.
- **~21:45 PKT 10 Dec, aw-doom-chrises SHORTLIST** (`research/aw-doom-chrises-2026-12-10/SHORTLIST.md`): NO PICK at 500K, not max effort, p 5 % (Marvel test slot). The leads:
  - **S1 (AW-shape lead):** Evans, Seoul, "what made Steve Captain America wasn't a shield ... it was who he was". Untold; the theme has 1M+ proof (BoltMotivation 1.16M, "I Don't Like Bullies" 1.88M).
  - **S2 (proof lead):** the Korea gift, 18.66M/13.4M, but physical comedy with little spoken.
  - S3: Hemsworth on GMA, "Thor now is a father" (minor: India Rose, flagged).
  - S4: the reporter beat, 14M+ (private-person flag).
  - **Hub note:** S4 must not make a private person the butt of the Short.
- **~21:30 PKT 10 Dec, RDJ "RDJ Explains Doom To Gwyneth" FULL EDIT v1: HUB GATE = 2 FIXES, v2 ordered.** v1 stays in Exports (playable).
  - The file: `X:/Claude Projects/Exports/RDJ Explains Doom To Gwyneth v1.mov`, sha256 `3a35ea0e…bd2d05` (same at `outputs/`). 2151 frames, 60/1, 35.85 s; I -14.0 LUFS, LRA 3.3, TP -1.6.
  - **Passed:** YAVG (no outlier, no frame under 10); title (28 chars) + `## Description`; no music (AW rule; his Modjo track stays on his A2); Iris on 18/18 shots, no watermark seen at full size; captions THIS TIME + EXPLAIN THIS. On EXPLAIN THIS, the −47 dB dip at 4.68-4.77 is the t-closure of "have to", so the 4.79 rise is "to".
  - **Fix 1:** a hard-edged crushed-black patch in his hair at the left temple in the opening shot (0-2.85 s). It isn't in `stageT.mov` (post-Iris, pre-grade), so the grade's shadow crush and pre-sharpen make it. Per-shot override, like Mark III.
  - **Fix 2:** I CAN NEITHER is 0.14 s late. Digital silence (−95 to −100 dB) to 14.80, then voiced "I" at 14.81; the caption is visible at 14.95, and "TONY STARK?" stays over his "I". It goes in at the V1 cut.
  - The build's "measures differ" flag fires at 0.15 s; the gate limit is 0.1.
- **~21:40 PKT 10 Dec, aw-doom-rdj S1 tone ruling UPDATED:** S1 can go to Affan as a co-lead beside S2, framed as the REVERSAL.
  - The numbers: the snub Shorts are EqaHTAj2b6U 1,615,006, 6gHttbtGUdg 1,031,860 and cE-ZYIP_AjE 576,709. The reversal is already a winner: `3f5gvD2yNBY` "RDJ and Simu Liu Backstage After All That Internet Drama", 1,662,253. IG: Omelete's reel of his speech `Dgh3z7zhRxw` 449K views / 31K likes; Simu in tears `DggT8IyNmgL` 504K.
  - **Conditions:** the backstage footage's original source and date are found, and the Short implies no order it doesn't have; dates on screen; "snub" never in our voice, only shown as the internet's dated reading; 2+ voices on camera; the cell (race-charged conflict, AW 0/13) and the one-source replica flag stated plainly. Both text sequences go to him; he picks.
- **~21:50 PKT 10 Dec, aw-doom-cast SHORTLIST** (`research/aw-doom-cast-2026-12-10/SHORTLIST.md`): NO PICK at 500K, not max effort, p 5 %.
  - **CLAIM accepted:** Patrick Stewart's last day on set + the Russos' dedication (the Russos, Kirby, Duke, Feige, Romijn).
  - Proof: Pop Base IG 1.1M views / 138K likes; YT One Take 525K. AW's own Stewart Short on 31 Oct did 14,604.
  - **Rulings:**
    - Pop Base's phone capture of Marvel's tribute (Olympia 7 Dec) is a labelled cutaway only, never a carrier; no watermark stripping; swap to an official upload if one appears.
    - Rule 3: S1 lives only if the Russos' and Kirby's lines exist in HD, else "no pick, hold for the 14 Dec LA premiere".
    - Hemsworth-on-Stewart goes to the cast lane as support (Chrises lane told).
    - The dedication's reason comes only from the Russos' own words.
  - R5 (Letitia Wright's Dish story) is with the cast lane.
- **~22:25 PKT 10 Dec, aw-mj-speed M2 VERDICT v0.4** (`research/aw-mj-speed-2026-12-10/VERDICT.md`): "Michael Jackson's Daughter REFUSED 🥹", V-A, 5 beats, 27.7 s, p 50 % (cell: MJ first telling + child on camera).
  - Sources: Josh Peck `UFk3e5_hI2o` (30 Nov) 42 % + CHD `jR8-dzLECUE` 58 %.
  - **Hub check:** every beat's words were re-extracted from `asr/jp_moon.wav.en.json` and the CHD `words.json`, and match the VERDICT word for word.
  - **Honest label:** NOT max effort. Nobody can hear the lines; JP's sharpness test (SOP 3) is a build step; idea-run B/D were not met.
  - **His call:** CHD is 58 %, and he cut CHD from both recent Paris Shorts. Without CHD, rule 1 fails and there's no pick. Also a second Paris story this week; post it 3+ days after Swore.
  - Sent to Affan with the text sequence first. **No build until his own OK.**
- **~22:35 PKT 10 Dec, aw-doom-rdj premise check: S1 BACK TO ALTERNATIVE.**
  - The 1.66M "backstage" Short `3f5gvD2yNBY` (9 s, read at 4 fps): Downey and Simu are never in one frame and never interact. Downey's outfit matches none of his dated looks, and the original source isn't found.
  - Conditions 1 and 3 fail. S2 leads. S1 returns only if `S5IbNDEoUqQ` or another source shows them together, with source and date.
  - Simu IS on the Omelete stage (`-V3EPgWwhPg` ~2:03), usable as an S2 cutaway.
  - Affan, told at ~21:40 that the reversal was an option, is corrected now.
  - ~22:45: `S5IbNDEoUqQ` is the same handheld footage as 3f5g (never in one frame). S1 stays a named alternative, logged in the VERDICT. The lane is locating the CCXP speech in the Omelete feed from 4:00 on for S2.
- **~23:00 PKT 10 Dec, RDJ "RDJ Explains Doom To Gwyneth" FULL EDIT v2: HUB GATE = PASS.** `X:/Claude Projects/Exports/RDJ Explains Doom To Gwyneth v2.mov`, sha256 `03fc9eb0…7ea656` (same at `outputs/`). v1 is kept beside it, superseded.
  - Format: 2151 frames, 60/1, 35.85 s; I -14.0 LUFS, LRA 3.3, TP -1.6. Audio md5 v1 = v2 `96dc3ee4…`. YAVG: 0 outliers, 0 frames under 10.
  - **Fix 1 done, wider than asked:** the crush was on 5 of his shots, so a 0.07 shadow lift went on all 9 of his shots (817 frames); pre-sharpen was not the cause. The hub saw the temple crop at 1.2 s (gradient back, no patch) and 4 more of his shots v1/v2 (15.8, 25.0, 26.6, 34.4 s: no wash-out, skin unchanged).
  - **Fix 2 done:** I CAN NEITHER pops in on the V1 cut at 14.767, and the hub saw it frame by frame at 60 fps: TONY STARK? goes out on the B&W frame, no stray frame. NOTHING NEW THERE, RELATED TO and IS IT LIKE were moved too (≤ 0.053 now).
  - **Over 0.1 on energy, accepted:** THIS TIME 0.17, EXPLAIN THIS 0.16, THAT HOWARD 0.137. EXPLAIN = the t-closure of "to"; THIS TIME and THAT HOWARD are connected speech (n into th) with w2v ≤ 0.056. On THAT HOWARD, the previous caption "DOES THAT MEAN" already shows the word.
  - Re-encode: PSNR from v1 to v2 is 43.5 dB over the whole film (his shots 40.9). Outside his shots, the lowest frame is 43.4 and the mean luma shift 0.0006.
- **~23:10 PKT 10 Dec, aw-hp-series on the shape risk:** lead A (Emma's Walk of Fame tears + the new Hermione's ET turn) differs from Radcliffe→Dominic in four ways: Emma's own story, nothing passing between them (Arabella's "hasn't reached out yet" cut), a child-star lesson as the payoff, and tears as the hook. B and D don't escape the shape, or they fail rule 3.
  - **Hub:** A accepted; post 3+ days after Radcliffe is a recommendation, his call.
  - No age on screen (only conflicting secondary sources); one line in the VERDICT, "about 12 (Wikipedia, not confirmed)".
  - The VERDICT v4 is coming, p 15 %.
- **~23:30 PKT 10 Dec, aw-hp-series VERDICT v6** (`research/aw-hp-series-2026-12-10/VERDICT.md`): "How Hermione Stayed A Kid 🥹", ~33 s (Emma 71 %, Arabella 29 %), p(500K+) 15 % (HP cell 1/3). The Gala proof was corrected: the speech's YT uploads are E! 181K, MaximoTV 171K and E! 113K; MTV UK IG reel 6.8M.
  - **Hub check:** beats 1, 3, 4, 6 and 7 re-extracted from `asr/XJ_*` match word for word. Beat 5's raw words.json has "and so you know ... meet you", unresolved ("you"/"her", "So, you know"), so the build hears it and captions what it hears.
  - **Hub ruling, call 3:** no patching or hiding of MaximoTV's see-through watermark. The build first finds Emma in the first-party livestream `gYdCXbCzXVo` or E!'s copy; MaximoTV only as a last resort, mark left as is.
  - Calls 1 (open on her tears; drop beat 2) and 2 (Emma after Arabella vs the strict order) go to Affan.
  - Sent to him, sequence first. **No build before his OK.**
- **~23:35 PKT 10 Dec, aw-doom-chrises CLAIM update (accepted):** Marvel's official Thor & Steve promo material (`Grd_L0JjeOk` "Still worthy.", IG @marvel 34.4M; the spot line "This doesn't bother you, does it?" / "You know it does.", first-party upload being pulled) + the Seoul gift (18.66M YT / 13.4M IG). The new lead shape is "Thor won't share".
  - **Correction:** Evans's "it wasn't a shield" is NOT untold (4 Korean outlets, 725-12.8K, flat). It's now the runner-up. Still p 5 %.
  - **Hub rule:** the spot is a labelled, dated promo; nothing implies the movie line is about the gift.
- **~23:50 PKT 10 Dec, aw-doom-rdj VERDICT** (`research/aw-doom-rdj-2026-12-10/VERDICT.md`): V1 "Downey GAVE The Credit Away", ~48-50 s, in date order.
  - Content: the Omelete host + Downey's CCXP speech (3 Dec; Hemsworth/Evans, Simu, "my boy" Pascal), then Evans in Seoul (7 Dec) "they said Downey was gonna come back".
  - Chance: no pick at 500K (best tellings 458,486 YT / 449K IG), p 5 %.
  - **Hub check:** beats 1-5 re-extracted from `src/V3EP_s0400` + `s0600` (medium.en) match. Beat 3 drops his stutter "If... if", and "ass" is beeped. The Evans line matches the Chrises lane's heard text.
  - **Honest label:** NOT max effort (TikTok not searched; large-v3 not run while his Premiere is open; the anchor test is build-side).
  - **Risks for him:**
    - The 34 s cut drops the host's Doom question (V1q keeps it, and draws "he didn't answer").
    - Evans's next sentence credits the Russos too, so no label may make Downey THE reason.
    - One re-cut telling (`Iz33jf6IiHM`, pauses cut and audio processed) drew 9/20 "drunk/relapsed" comments, other tellings 0. Build rule: keep his natural pauses whole, no tempo squeeze on his lines.
  - Sent to Affan, sequence first.
- **~00:00 PKT 11 Dec, HUB RULE, logos and marks (all lanes):** the standard face-centred 9:16 reframe is fine even when it drops a corner logo, a title box or burned captions. Never an off-centre crop, a patch or a blur aimed at a mark. Name the source in the label when the reframe drops its logo. This sharpens the earlier Pop Base and MaximoTV rulings; both lanes told.
  - aw-doom-cast: Pugh (BBC first-party `MOOVyP9d5eY`) is OK under it. Joe Russo's last-day line is heard in HD (AP).
  - The "dedicated to Patrick" line exists only in an upscaled fan capture, so it's dropped from the title and sequence unless an HD source appears. The VERDICT says the dedication is not shown.
- **~00:10 PKT 11 Dec, aw-doom-chrises VERDICT** (`research/aw-doom-chrises-2026-12-10/VERDICT.md`): "Cap Gets Mjolnir Again 😭", ≈ 20.2 s.
  - The cut: Marvel's "Thor & Steve" clip (`Grd_L0JjeOk`, IG @marvel 34.4M; Mjolnir flies to Steve), then iMBC Seoul (`Iwm4lOyukTc`): the slap at 14.0, Evans "It's the same weight as Mjolnir. It's real heavy.", Hemsworth "But much prettier."
  - The spot line is dropped: no first-party copy was found in 5 uploads. p 5 %, centre 25K.
  - **Hub check:** "Hey pal" (`asr/clip_voice`), and Evans's and Hemsworth's lines (`src/Iwm4lOyukTc_imbc-gift.wav.fw.txt` 99.18-103.82) are all there.
  - **Honest label:** NOT max effort (no 3rd cold read; TikTok not searched; the join's "untold" search is thin with the API at its cap; source music under the Seoul voice not checked).
  - **Rule 5:** one off-pillar test slot is left, and Heath × Caine also waits for it. The 3 Doomsday ideas compete for that one slot; Affan picks.
  - Runner-up "Why Steve Is Still Worthy" shares Evans's Seoul answer with the RDJ lead: never both built.
  - ~00:15: the lane confirmed: no Evans-on-Downey in its lead; labels "Avengers: Doomsday, official clip, Marvel, 7 Dec" / "Seoul press conference, 7 Dec"; Shanghai re-check on 11 Dec; no Stewart payoff. The runner-up may not share a window with the RDJ Short.
- **~03:40 PKT 11 Dec, RESUMED after a PC shutdown** (Affan: "resume the work my pc shut down").
  - Intact: the 3 finals in Exports match their gated hashes (RDJ v2 `03fc9eb0`, Paris v2 `01691257`, HP `e2fe66ba`); 37 notes files have no damage; no lock held, both queues empty, no BLOCKED flag.
  - Lost: only aw-doom-cast's cold read agent. The lane was told to rerun it, apply the fixes, call the advisor, then send its VERDICT.
  - **Open with Affan:** (1) the one Marvel slot: "Cap Gets Mjolnir Again", "Downey GAVE The Credit Away", or wait for Stewart; (2) Paris "Michael Jackson's Daughter REFUSED"; (3) HP "How Hermione Stayed A Kid", with the opening and the order. No build before his OK.
- **15:36 PKT 11 Dec (clock read), ALL THREE SHORTS UPLOADED, per Affan** ("Yeah all of them are uploaded"): Paris "The Night Michael Jackson Swore", HP "What Radcliffe Told New Harry", "RDJ Explains DOOM To Gwyneth". Video ids, upload times and the final titles he used are NOT known yet; day-7 reads fall about 18 Dec.
  - A second power cut stopped aw-doom-cast at ~04:00 mid-check of a Feige clip. Its VERDICT (03:59) says NO PICK, hold for the 14 Dec LA premiere; standing candidate "Patrick Stewart Made Them CRY" (37.5 s, p 5 %). Told at 15:36 to finish the Feige check, fill its two placeholders and send the final.
  - He asked for every text sequence again; sent in chat from the VERDICT files. No build before his OK.
- **11 Dec, HIS REVIEW of the five pitches:** Paris moonwalk = strongest (he did not say yes to the build or to the Call Her Daddy share; asked again). **DROPPED:** HP "How Hermione Stayed A Kid" (forced join), "Cap Gets Mjolnir Again" ("horrible"). **REWORK:** "Downey GAVE The Credit Away", ending only. **PARKED:** Patrick Stewart ("iffy").
  - Sent back: aw-doom-rdj (3+ new endings, the speech itself stays) and aw-hp-series (a new HP idea with a direct link). aw-doom-cast closes its file and stops. aw-doom-chrises stands down.
- **11 Dec, HIS CORRECTION: rules 1b and 1c are REMOVED** ("No don't make it into a rule"). New standing instruction: rules are set only from what viral Shorts show. Both working lanes were told.
  - His numbers: Iron Man / Gwyneth 25,000 views; Michael Jackson Swore 9,000 in the first 6 hours.
- **11 Dec ~15:50 PKT, live API read of the channel (playlistItems + videos, 2 units):** RDJ / Gwyneth `7lTSi0d2ZsY` 25,829 at 14.6 h; "Only Time Michael Jackson SWORE 🤣" `q-v2cPjYTvM` 6,068 at 6.8 h (his Studio said 9,000); **Neverland `K9mWBa6bxes` 65,036 on 9 Dec → 219,550 at 79 h, still climbing**; Draco 37,891 at 70 h; Oldman 1,601,013; Radcliffe HATED 159,996. **"What Radcliffe Told New Harry" is NOT in the public list** (scheduled or private?): asked Affan.
  - Evidence given to him, from `research/aw-winner-hunt-2026-12-09/teardown/TEARDOWN.md`, as evidence and NOT as rules: first telling + MJ's child on camera 5/7 since Aug vs 3/25 for every other MJ Short; follow-ups 9/16 → 3/19; more source videos shows no lift (Mother Refused, one source, 2,020,800).
- **11 Dec 17:37 PKT, AFFAN (verbatim):** "I need to get three made and then while the 3 are being made you need to start researching for 3 more shorts so like we're way behind schedule right now".
  - **Sent to him as text, waiting on his OK (NOT a build OK yet):** (1) Paris moonwalk V-A `research/aw-mj-speed-2026-12-10/VERDICT.md`; (2) old Ron + new Ron, DRAFT, `research/aw-hp-series-2026-12-10/proof/SEQUENCE-EXTRACT-v7.txt` beats 1-6, 23.0 s, no verdict or cold read yet; (3) Books V-B `research/aw-winner-hunt-2026-12-09/mj-family/VERDICT-books.md`. Swap offered: Downey v2 with the GQ Evans ending (5 %).
  - On his OK: one NEW Sonnet session each, raw cut first; Books and Paris have all footage on disk. Order: Books, Paris, Ron.
  - **Next three started:** aw-next-three `local_2cdd7cc8-7375-4e39-b739-a19edd723227`, label `aw-next-three` 15 searches, cap ~2.5 %, folder `research/aw-next-three-2026-12-11/`. Slots: Michael roasting his brothers (FlairShow 21/29), a strange family rule, one real event told by a witness (Bolt).
  - **Study downloads HELD** so production gets the queue: STOP files `winners/pulls/STOP` and `channels/work/STOP`. Hub removes them to resume (overnight). Winners lane DONE as written: `winners/WINNERS-WATCHED.md`, 74 watched, no single winning format.
  - Usage 87 % at 17:39, extra usage off, reset Mon 14 Dec 07:00. Builds this week cost about $64-117 each at list prices (~3-5 %).
  - Views 17:42: RDJ 27,498 · Swore 9,546 · Neverland 231,647.
- **11 Dec, AFFAN's REVIEW of tonight's three (verbatim):** "Concept is strong but again the material is so like flat and plain there's no substance really to it the kid doesn't even with that of a like a lot of detail ... that's why I was like a bit skeptical on the Daniel Radcliffe and Dom Short but I still made it anyway and its not really performing that well ... the Michael Jackson book short is not even that good ... the Michael Jackson daughter refused one you can build that but the rest I don't really find that crazy We definitely have to make something related to Avengers Doomsday". His note on these pitches, NOT a rule.
  - **PARIS MOONWALK V-A = BUILD OK (the hub's own chat, human message).** Build started: paris-refused-build `local_df1e8ebb-273a-4f46-b3cb-68add0c40750` (Sonnet), `projects/mj-daughter-refused-moonwalk/BUILD-BRIEF.md`, raw cut then stop. Call Her Daddy stays (he read it named as the source of lines 4-5).
  - **DROPPED:** two Rons, Books. Downey credit (GQ ending): shown, not picked; lane told to stand down.
  - **Doomsday story lane:** aw-doom-story `local_bba9b142-774b-456b-a8f3-49e0cb25ebd1`, label `aw-doom-story` 14 searches, cap ~2 %, folder `research/aw-doom-story-2026-12-11/`. Lead 1 = Evans handing Cap to Mackie (HeroSnips `fzROqxidpqc` 2,628,883); lead 2 = Hemsworth and the reporter (4 Dec).
  - aw-next-three cut to two slots (brothers roast; strange family rule), cap ~1.5 %. aw-hp-series: props only if the answers have real detail.
- **11 Dec evening, aw-next-three slot 1:** brothers roast = NO PICK (the 1970 roasts are a song over photos; the Randy ones are the Carol Burnett Show, no brother tells it today). Offered instead: **"Michael Jackson Called Janet DONKEY"** (`research/aw-next-three-2026-12-11/SEQ-1-janet-dunk.md`), draft, NOT shown to Affan as a sequence yet. Hub sent it back to add (a) her 2022 documentary telling that names Mike, if on camera, (b) the last family day, 14 May 2009, on camera, (c) a sharper opening. The ending "I love you too, Dunk" is proven and told (4,277,382 + an older 1.14M Short); our 29 Oct Janet Short left it out on purpose. Slot 2 on HOLD.
  - **YouTube API: 403 quota exceeded ~18:21 PKT** with our counter at 62 of 90. No API calls until 13:00 PKT 12 Dec.
  - **Usage 18:25: weekly 89 %,** resets Mon 14 Dec 07:00. Budget plan: Paris build 3-5 %, searches capped ~4 % in all.
- **11 Dec evening, slot 2 from aw-next-three: "Michael Jackson TERRIFIED His Kids"** (`research/aw-next-three-2026-12-11/SEQ-2-thriller-prank.md`): Prince on Sunrise, Michael told them Thriller was real, full moon, "his stomach was hurting", they ran. Hub found a fuller telling in print: Prince on Fox Soul's The Mix, ~27 Oct 2021 (Neverland cinema; "you can't be around me when the full moon comes up because that's real"; HotNewHipHop). Lane told to find the video, join the two, run the gate. Goes BEFORE Janet. NOT shown to Affan as a sequence yet.
- **11 Dec ~18:55, JANET FINAL, shown to Affan as a sequence (no answer yet):** "Michael Jackson Called Janet DONKEY", 45.0 s, 10-15 %, `research/aw-next-three-2026-12-11/SEQ-1-janet-dunk.md`. Hub checked lines 2-10 against the transcripts and looked at the Grammys + ABC frames. Open: no human ear (rows 1, 9, 10), row 1 is voice over picture (SOP rule 3, his call), Instagram not settled (search limited tonight; one post `DcMW0INul6f` 1,600 likes). Hub's read: second choice behind Thriller and the Captain America story.
  - **Paris raw cut:** ready, 26.98 s, waiting for ABW12 to be idle 150 s. ABW12 was the hub's call (it's the project he has open).
  - **aw-doom-story lead 1 is rich:** Mackie on Fandango 17 Jan 2025 (`3y2RCzrMm9w`): Evans's basement, last 10 pages, "why'd you give me the shield?" "cuz you're Captain America". Downloads queued, no sequence yet.
  - **Lead noticed, not researched:** Apple TV's "Timberlake" series is out 11 Dec with a Janet interview on the 2004 Super Bowl (IG `DgzLvXcvA03`, 2,390 likes at 6 h, caption quote "He didn't deserve that. Neither did I."). Unheard.
- **11 Dec ~18:55, aw-hp-series props DRAFT:** "Lucius Malfoy Got Caught Stealing", 45.5 s, 15 %, built on Jason Isaacs's full story (Rickman's gold coins, the Daily Prophet, caught at the gate) + Rupert's door number + Felton + the new Neville. New Draco gave no answer. Sent back once: Isaacs first, shorter ending, cold read + advisor, then show Affan. `research/aw-hp-series-2026-12-10/VERDICT.md`.
- **11 Dec evening, aw-doom-story DRAFT 1:** Evans tells Mackie he's the new Captain America (Fandango 2025 + Fallon 2019 + IMDb 2019), 55-58 s, 5 % by our count, `research/aw-doom-story-2026-12-11/SEQUENCE-DRAFT.md`. Sent back: ~45 s, one ending, Doomsday link by picture or Kimmel. Not shown to Affan as a sequence.
  - **Props:** 36.3 s cut is the base; one Radcliffe BBC line allowed (`LdTVxirst9k`), Isaacs-first order to be tested; Affan sees only the final.
- **11 Dec ~19:15, PROPS FINAL 31.2 s, shown to Affan (no answer yet):** "Lucius Malfoy Got Caught Stealing", Isaacs → Felton's advice → the new Neville's "I haven't stolen anything yet.", 15 %, `research/aw-hp-series-2026-12-10/VERDICT.md`. Hub checked the Isaacs transcript + frames (BuzzFeed puppy interview, clean 1080p). Open: no human ear ("'Night, Jase" v "All right, Jase"), no Instagram search, this exact file not read back, Isaacs 86 % of the talking (3 sources). He needs a Lucius shot + name at the start. Radcliffe line cancelled.
  - **Janet:** kept as backup by default, he hasn't answered.
- **11 Dec 19:13, PARIS MOONWALK RAW CUT PLACED in ABW12** ("Michael Jackson's Daughter Refused - raw cut", 26.983 s, 10 clips, read-back pass, unsaved, not listened to). Waiting for his review. One speaker only: two source videos (57.8 / 42.2 %) meets his 9 Dec two-source ruling; the two-voice part is a note. `projects/mj-daughter-refused-moonwalk/RUN.md`.
- **11 Dec ~19:30, AFFAN:** "The [Josh] Peck Paris Jackson interview is recent its 11 days old can you do a detailed run on that because there might be some more moments there we can extrapolate". A hub helper is reading the whole of `UFk3e5_hI2o` (9 Dec only listed the dad lines): `research/aw-paris-joshpeck-2026-12-11/` (MOMENTS.md when done). He has NOT answered yet on the Paris raw cut or the Lucius Short.
- **11 Dec ~19:45, THRILLER FINAL 30.0 s, shown to Affan (no answer yet):** "Michael Jackson TERRIFIED His Kids", Prince in 3 interviews (Liam McEwan Short `hymsHNAuGPE` 47 %, Fox Soul `Se8kQzmUYvo` 31 %, Sunrise 13 %) + the film. 50 % by our count, lane's own 35 %. **The whole story already exists as McEwan's Short (712,320)**; never on AW. Open: no human ear, music under rows 5-8, ~15 s of cover, claims (McEwan + the film). `research/aw-next-three-2026-12-11/SEQ-2-thriller-prank.md`. Lane cost ~$60, stopped. Hub's pick for the next raw cut.
- **11 Dec ~20:00, DOOMSDAY / CAPTAIN AMERICA FINAL 58 s, shown to Affan (no answer yet):** "Mackie Thought Marvel DROPPED Him", Evans (Fallon 2019) + Mackie (Fandango 2025, Norton 2025, IMDb 2019, Kimmel this week) + Marvel's handover clip. 5 % (Marvel/Test 1 of 21). The same pair already ran as HeroSnips `fzROqxidpqc` 2,632,252. Only the Kimmel line is from the Doomsday press run; "Monday night" dates it to 14 Dec. Not listened to. `research/aw-doom-story-2026-12-11/SEQUENCE.md`.
- **11 Dec ~20:05, JOSH PECK RUN DONE (all 579 caption segments read):** mostly flat after the moonwalk (sobriety, medication, touring, ads). Best: (1) "same age when Michael died", the goddaughter Isabella studio story, 51 s, but 73 % Zane Lowe, two events joined, an 11-year-old named (no picture of her); (2) his songs as signs + the butterfly, ~34 s, Josh Peck 64 % / Zane Lowe 36 %, all on disk, a belief more than an event; (3) the friend's overdose, CHD + Josh Peck, three bleeps. Full list `research/aw-paris-joshpeck-2026-12-11/MOMENTS.md`. LEAD: Prince Jackson on Big Boy, "Responds to Critics After the Michael Biopic Broke Records", 8:16, 1 day old, 6.1K (sidebar only, video id unknown, not looked into).
- **11 Dec 20:00, CAPTAIN AMERICA REPLACED by a 45.5 s, 8-row version (the 58 s one is dead):** Kimmel line and the film dialogue are out, so nothing in it goes stale; Doomsday is picture only (last shot, "The Return" 0:49.2-0:50.0). Title kept by the hub: "Mackie Thought Marvel DROPPED Him" (his own fear, Fandango only); alternative "Evans Told Mackie Too EARLY". Fallback ending = "everybody cried" (40.3 s). 5 %. Six cold reads, three advisor calls, no human ear. Shown to Affan, no answer yet.
- **11 Dec evening, ALL RESEARCH LANES IDLE.** Waiting on Affan: the Paris raw cut review, and Thriller / Captain America / Lucius / Janet / Paris's studio story (yes or no each). Viral study stays paused until the Monday 07:00 reset (weekly at 90 %). LEAD from aw-doom-rdj, not a sequence: Chris Evans on why he came back for Doomsday, EW at Comic-Con July 2026 `lK7-zwOjb6Y` 14:44-15:40 (1080p, 2,006,392 views): offered more Steve Rogers after Endgame, at least a dozen pitches over eight years, then "there's a rumor Downey's talking to Marvel". Already cut by THE Cosmic `GQHkEYUG4cs` 895,421. The off-camera voice at 14:37 is unidentified, never label it Downey.
- **12 Dec 15:50 PKT, CHANNEL READ** (`research/aw-paris-joshpeck-2026-12-11/up_v.json`, last 25 uploads): Swore `q-v2cPjYTvM` 366,967 at ~31 h; Radcliffe new Harry `Kmtzh55IipA` 103,911 at ~1 day; RDJ Doom 35,127; Neverland 521,863. Affan asked for ALL open sequences in one message to choose himself; hub pick = Thriller (a child's funny Michael story, the Swore shape). Sent: Thriller, Janet, Lucius, Captain America, Paris studio, Paris signs.
- **12 Dec 16:15 PKT, AFFAN: "Build the raw cut of the thriller video"** (after all six sequences were sent word for word). Brief `projects/mj-terrified-his-kids/BUILD-BRIEF.md` (30.0 s, row 3 kept, fallbacks not approved). Build session `local_d339915e-c0b3-4d9b-a669-f170dff61fed` (Sonnet, shared checkout). Paris raw cut review still open.
- **12 Dec 16:35, THRILLER RAW CUT PLACED in ABW12** ("Michael Jackson TERRIFIED His Kids - raw cut", 29.57 s, read-back PASS, unsaved, not listened to). Hub looked at `proof/timeline.jpg`: 4.6 s of black (18.35-22.92, no moon in PHM; McEwan's own moon shot 1.8 s is on disk, not used), FOX webcam soft with motion blur, the row-3 seat shot is 2000s Michael and the marquee is the film's Palace, not Neverland. Music under voice: rows 6-8 only 4-7 dB down. Waiting for Affan.
- **12 Dec 16:37, AFFAN in the Thriller build session: "Use the moon"** (his button reply, checked in `b4b64bd6-...jsonl`). McEwan's moon shot now fills 18.35-22.92 (last frame held); read-back PASS, 29.57 s, unsaved. Waiting for his go on the full edit.
- **13 Dec 00:35, THRILLER FULL EDIT DELIVERED** (his go = Tella walkthrough "Get to work" at 342 s, checked in `review_tella/guide.txt`): 1080x1920 60 fps, 27.02 s, -14.1 LUFS / -1.6 dBFS (hub re-measured), identical 180,670,038-byte copies in `X:\Claude Projects\Exports\` and `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\`. Hub frame sheet: B&W hook stare, 4K film shots, letterboxed webcam, laugh overlay, wolf, 4K moon, captions, two subscribe prompts; no flaw seen. `outputs/` in the job folder is EMPTY (RUN.md says the master is there). Nobody has listened. His raw-cut sequence also holds an unrelated Scott Clary final at 51.4-79.4 s (his own, untouched).
- **13 Dec ~00:50, THRILLER v1 FAILED GATE ITEM 1** (no CapCut caption morph, no Topaz on the webcam). Affan caught both; the hub had passed v1 from a frame sheet. v2 in the build session has both. From now on the hub ticks every DELIVERY GATE item by name against the file before telling him a delivery is clean.
- **20 Dec ~17:20 PKT, ALL EIGHT FULL EDITS REJECTED by Affan** ("not even the base editing"): none ran the house engine (lean briefs from the hub). Rebuild per `research/aw-ten-2026-12-19/REVISION-BRIEF.md` on a fork of `projects/hp-literally-the-trio/build/` (= shipped Hermione Final YT). Thor pilot first (`local_1696576d`), hub gate with full-size side-by-sides, then Damon, then the rest after the Mon 07:00 reset. Lesson: `LESSONS.md` 2026-12-20, memory `feedback-aw-full-edit-house-engine`.
- **20 Dec ~07:00 PKT, FULL-EDIT GO (Tella 5kkt6wa3, one video for all eight):** split per job into `DIRECTION-TELLA-1220.md`, wave 1 = Damon, Paris, Kai (Sonnet high, ~1.5 % each); the rest start as these report. Budget 83 % → 95-96 %. State: `research/aw-ten-2026-12-19/BUILD-GO.md`.
- **20 Dec PKT, ALL EIGHT RAW CUTS DONE in ABW12** (Paris, Damon, Kai, Humble, Thor, Mackie-Simu, Dumbledore, Tucker; readbacks clean, unsaved). Lengths and notes: `research/aw-ten-2026-12-19/BUILD-GO.md` ▶ STATUS. Waiting on his direction videos.
- **19 Dec ~23:50 PKT:** the Emma Potter-only Short is SKIPPED (Affan: "I don't think the Emma short is worth making"). Paris raw cut done in ABW12, 37.0 s.
- **19 Dec ~23:30 PKT, FOUR RAW BUILDS STARTED** (Damon, Paris, Kai, Tucker; Sonnet high). Four queued, HP original held for his OK on new text: ▶ STATUS in `research/aw-ten-2026-12-19/BUILD-GO.md`.
- **19 Dec ~22:45 PKT, AFFAN: BUILD NINE RAW CUTS IN PREMIERE, MAX EFFORT FIRST** (all but the Neverland variant; Tucker gets both suggested extras ADDED). Every BRIEF said "NOT max effort yet" (no independent cold read: the hub had barred subagents; no downloads: barred in research). Plan, order, per-lane gaps and the build-brief rules: `research/aw-ten-2026-12-19/BUILD-GO.md`. Top-up pass in each lane first (one Sonnet cold-read subagent allowed), then NEW Sonnet high raw-build sessions in order Damon > Paris > Kai > Tucker > Humble > Hemsworth > HP new > Doom cast > HP original; gate 2 (pull, transcribe, frames, audio) is each build's step one. HP original HELD: the lane told Affan Culkin barely fits; the Potter-only cut needs a second Potter voice and his OK on the new text. Usage 77 % at 22:40; what does not fit starts after Mon 07:00 PKT.
- **19 Dec ~22:40 PKT, TEN LANES ALL REPORTED: 3 PASS, 7 NO PICK at 500K** (each pitch relayed to Affan as it landed, sequence first). PASS (outside proof): Damon "Cruise Replaced His Safety Guy" ~54 s (V+) · Paris "Michael Jackson's Kids EARNED Neverland" ~35 s (U, CHD 65 %, prequel to the 2.1M Neverland Short) · Kai "Kai Cenat Confused The Avengers" ~46 s (V+; row 1 needs an on-camera Kai source; no-Mackie variant B ~38 s). NO PICK: HP new cast "Dumbledore Never Knew His Lines" 150-300K · Neverland variant ~150K (RESULTS.md: AW MJ follow-ups landed 0.023-0.38x of their originals) · dog "The Internet's Dog Is Gone" (Tucker Budzyn, centre 120K) · Doomsday cast "Mackie CRASHED Simu Liu's Set" · humble "Michael Jackson's Kids Stayed Humble" (no outside proof) · Hemsworth "Doomsday Cast Can't Handle THOR" (the actress is Florence Pugh, not Kirby) · HP original "Emma Watson Was Too Shy" (~150K). Base rate the lanes found in RESULTS.md: non-MJ AW Shorts since 1 Aug, 3 of 41 at 500K+. youtube.BLOCKED (scott-hub 03:04) CLEARED by the hub 21:25 after one clean -F probe of ERzbkt5r5Gg (43 formats to 1080p). Every lane logged in research/velio-trial-2026-12/LOG.md. Waiting on Affan: which to build (asked: the three passes now or wait), Final Renders for Nobody Compares v6 + Marlon v10, HP trio description fix.
- **19 Dec ~21:00 PKT, TEN MORE AW SHORTS: 10 Opus 5.5 high research lanes STARTED on Affan's ask** (typed in the hub ~20:00: "I want to end this week with 10 shorts for abundance wisdom 10 more shorts ... for each of these sessions you will deploy ... Opus 5.5 on high effort"; then "don't give me the stuff like all Youtube is blocking me ... find a work around be persistent"). Shared brief `research/aw-ten-2026-12-19/BRIEF-COMMON.md` (time box ~23:30 PKT, one ~200-word end report each, CLAIM line for shared beats, no yt-dlp from research, 2 tabs each, 8 API searches each = 80 of ALL_CAP 90 on Pacific 19 Dec; label aw-fresh19 added but unused: fresh ideas are each lane's fallback). Lanes: aw-nv2-19 `local_7b126e73` Neverland variant (same premise as the 1.9M Neverland Short, new bits) · aw-humble19 `local_d9662424` Michael keeping the kids humble (Prince, poorer places) · aw-paris-rides19 `local_252e90ad` Paris: not riding the rides every day (swear beeped) · aw-doom-cast19 `local_9807ee83` Doomsday cast on each other · aw-doom-thor19 `local_9ae1a5df` the female cast on Hemsworth (Vanessa Kirby first) · aw-doom-more19 `local_2a5b8546` Doomsday release week · aw-dog19 `local_fe583d21` a dog's last days, Pup Cup style · aw-hp-series19 `local_4877f106` HP new HBO cast · aw-hp-xmas19 `local_1b762b66` HP original cast / Christmas / new moments · aw-damon19 `local_2738b75a` Damon on Cruise's Burj Khalifa "hired another safety guy". Usage at launch: 72 % of the week, resets Mon 21 Dec 07:00 PKT, extra usage off; builds (~3-5 % each) mostly land after the reset. Hub correction sent to all ten: AW's results log is `X:\Claude Projects\Abundance Wisdom\RESULTS.md` (the first brief said none).
- **18 Dec ~05:30 PKT, NEVERLAND v3 + VELIO.** nvlf-edit (`local_41bc21ce`) is building the whole Neverland film in a NEW v3 sequence (the 4 pulls, R27 landed); v2 untouched. Its claim "Affan asked me directly" is VERIFIED: origin human, 2026-12-18T00:03:05Z, transcript 324617ca. The "now or v3" question to Affan is closed. Velio: bought and connected; Affan made 3 databases himself (ids in `research/velio-trial-2026-12/VELIO-GUIDE.md`); 4 idea sessions running (aw-velio-ideas18, aw-velio-lf18, affanwiz-velio-ideas18, afterhours-velio-ideas18), each tagging ideas V / V+ / U for the trial scorecard in `research/velio-trial-2026-12/LOG.md` (keep-or-cancel by Thu 14 Jan 2027). yt_api labels aw-velio-ideas18 and aw-velio-lf18, 20 searches each.
- **18 Dec ~03:30 PKT, vidIQ TEST: NO SEPARATION. vidIQ outliers dropped as a pre-post filter for AW.** aw-vidiq18
  (`local_7c50704e`), Affan's "Start the test". 20 `vidiq_outliers` calls (keyword, Shorts, limit 50, oneYear), earlier results
  from other channels only. AW's 10 biggest (all 500K+) vs 10 worst, 1 Sep-11 Dec. Frozen rule A (best earlier breakout above the
  median) 10/20, rule B (any earlier 1M+) 9/20 (19 of 20 had one); a blind same-story check 9/20; every exploratory cut-off ≤ 13/20,
  which chance matches 66-79 %. The lean points the WRONG way (flops' earlier best 15.5M vs winners' 6.7M). Reason: on a famous
  person vidIQ returns lane neighbours, not the same story (only 3 of 20 had a same-story telling). Does NOT disprove CALIBRATION's
  same-story lift; vidIQ just doesn't measure it. Credits 170 → 70 (hub-checked with vidiq_balance), renews 17 Jan 2027. His
  two-stage "easy on the credits" message arrived after all 20 calls had run. Hub checked RESULT.md and the 40 raw files.
  Files: `research/aw-vidiq-test-2026-12-18/`. yt_api.py: label aw-vidiq18 added, 0 searches. The vidIQ connector is on his
  account (claude.ai); sessions that started before 18 Dec ~02:30 may not see it.
- **18 Dec ~02:05 PKT, THREE TELLA NOTES FORWARDED = full-edit go for NOBODY COMPARES, DOWNEY and HP TRIO; new rule: BASE STYLE + CREATIVE LAYER.**
  Affan sent one Tella walkthrough per Short in the hub and asked for each to go to its build session, his words verbatim:
  - Nobody Compares (`local_c8a2da06`): tella affans-video-7b0bbihn. His words: "we're going to do the base style on top of it the
    creative style that uh we've been doing for the past shorts a creative transitions like visual effects".
  - Downey (`local_7850d314`): tella affans-video-au2g4ym0. He asked for "sonnet on high effort": it was already Sonnet 5.5, effort
    moved xhigh → high before the send. Open items passed on: the clipped "It's" (fix from source), the "this ghost speaking" ear
    check, and time words vs the post date (Doomsday is out).
  - HP trio (`local_28593d25`, off HOLD): tella affans-video-c1aif1fo. Still Sonnet at xhigh (he named no effort for this one).
    Open items passed on: ear checks 12.98 s / 56.98 s, the eye check on the 4-frame lip-sync shift, snitch photo off screen.
  Every brief: transcribe + frame-sample the Tella first, notes into BRIEF/RUN.md, work silently, NEW sequence under
  premiere.lock, no write while he is in a delivered sequence, report to the hub with a phone copy, nothing to Final Renders.
  **New standing rule (his words in `memory/feedback-aw-shorts-base-plus-creative.md`):** every AW full edit = base style + a
  creative layer (transitions, VFX, MG, SFX on every graphic); goal 1M subscribers by the end of 2027. Also added to
  SESSION-START.md § House style and MEMORY.md.
  **Owed from 17 Dec (~20:20), HP TRIO raw cut hub gate: PASS.** 60.30 s, rows at 0/13.88/18.47/28.08/44.72, -17 LUFS per row,
  peak -1.8, read-back clean, 0 flashes, his Pup Cup sequence and playhead restored. Row 3 (Hugo) at 213 % with subtitles cropped
  (anchor sheet viewed: soft but readable), ends on 2.1 s of HBO cutaway. Both mezzanines shifted 4 frames (picture later),
  measured on the lip proxy vs the approved-Shorts baseline (+30..+70 ms), not confirmed by eye. Children: cast only. Lab notes:
  side-session-notes/local_28d301a3-…/hp-trio-raw-build.md.
- **17 Dec ~20:10 PKT, HP TRIO raw cut placed (per aw-hp15's note; the build's full report is still coming); NEVERLAND GO for the PULLS.** "They're Literally Harry, Ron, Hermione - raw cut" in ABW12, 60.3 s, 5 rows, Fallon 84 % / Hugo 16 % (over 80 %, as approved), -17 LUFS, read-back clean, unsaved; the hub gate waits for the build's report. Fallon and Hugo pulls landed with no block. So nvlf-edit was told to pull R26-R28 + drone (first alone) and prep them, but NOT place them: the full film is delivered to him, so placing waits for his word (now while idle, or a v3).
- **17 Dec ~19:55 PKT, NEVERLAND full film v2 RE-GATE: PASS. HP trio "fallon" RELEASED.** nvlf-edit fixed all 3 hub items in v2 (408/408; full cut untouched at 339; his Dorka sequence stayed active; unsaved): the magenta at 106.27 was its comp script's fault (V1 gaps 0); the blank plate heads are filled (all 0 now); TP -0.2 → -1.4. Also fixed: stray source frames (incl. Mike Tyson 2:50), Paris subtitles doubled at 5 switches, 8 SFX cues retimed. Hub measured: work/mix/v2-sum.wav I -16.0 LUFS, LRA 4.2, TP -1.4 dBTP; offline render outputs/neverland-v2-offline-check.mp4 (546.5 s, 60 fps) stray-frame top 0.72/0.49 at f15767/f15465 = fast ride-footage motion, viewed, not strays; 0 near-white frames; edges.jpg viewed (every plate head has text on frame 1; the magenta in "end after 546.60" is past the end). Left: the source's photo-flash transitions 2:33-2:36. R26-R28 + drone still wait for "Neverland go" (after HP). YouTube: queue empty, no lock or flag; MJ and Downey pulls landed clean, so hp-trio-raw-build is told: fallon alone, then hugo if clean, then a raw cut in ABW12 with the Premiere guard.
- **17 Dec ~19:45 PKT, MARLON v9: hub gate PASS, phone copy posted.** His note "the last michael overlay is too much to the lft": the AI2 face x-centre was 143-564 (v8), now 500-548, median 540 (the hub viewed the before/after sheet). The SPEED CHANGED too: that slot is now 0.42x (v8 0.66x); at 0.66x the take drifts left and a blurred-face clerk enters. Told to Affan. Audio md5 identical to v8; slot window 0 duplicate frames; sha256 99af1967…; phone copy 22.5 MB. Nothing in Final Renders.
- **17 Dec ~19:30 PKT, aw-doom17 THOR FINAL (BRIEF v3): hub gate PASS as text, sent to Affan.** "Thor Wants His Hammer BACK" (26 chars), ~52.5 s (55.5 with the optional Evans "the hammer still landed in my arms", which the hub recommends). All 10 rows' speakers were SEEN in 720p browser frames; EVANS was the one hit (he tells it, 5:41-5:49; PingScoop/Clocked/spivinmedia wrongly say Hemsworth). China was confirmed from the Kimmel backdrop. ET 25 % / Kimmel 75 %, 3 voices, so rule 1 passes. Instagram: 5 loads; told versions are small (spivinmedia 150 likes); no first-party HD hammer source (TheMovieReport FZtnL4oR-vc = Shanghai stage talk, no hammer), so Kimmel's 720p airing stays for A6; the wide shots go as a 16:9 panel or Kimmel's voice over the China footage. NO PICK at 500K. Rule 5: 3rd queued test (Dorka, Downey); the hub noted to Affan that Downey is ALSO Doomsday. New leads, unread: Hugo Gloss reel DhBdQvLCMd_ (257K, Pedro "raw garlic", YT kG7qbpTNcRI 3:54-4:17), Kimmel "Avengers Explain the MCU in 3:34" (139K), Fallon "Twas the Night Before Doomsday" (133K). A frozen muted YouTube tab of its own may be behind his YouTube Studio tab; Affan was told to close it by hand.
- **17 Dec ~19:20 PKT, DOWNEY raw cut FINAL report: hub gate PASS, preview posted to Affan.** ABW12 "Downey Copied A HOTEL Worker - raw cut", 53.57 s (planned ~47: the rows 2/3 middle was kept), 8 rows, unsaved. The re-place was BLOCKED by the guard at 18:42 (he was in Pup Cup), so nothing was written; the sequence equals the 18:23 placement. -17.3 LUFS, -1.7 dBTP. Kimmel 87.9 % / trailer 12.1 %: rule 1 over 80 %, but he approved it ("Yes, build it"). The hub checked proof/cut_preview.mp4 (offline rebuild, 540x960, 7.8 MB): sheet viewed, stray-frame top 0.1, -17.4 LUFS. Posted as is. Row 2 "It's" lost its "I": he picks "go" (script re-place, ~20 s, switches his open timeline briefly, no save) or the hand fix (the FINAL 4-step note; the two earlier notes are void). Hub note to Affan: this IS a Doomsday Short (the Doom accent), already in Premiere, so it can be tomorrow's alongside or instead of Thor.
- **17 Dec ~19:10 PKT, aw-pewds17 EDGAR v3: hub gate PASS as text, sent to Affan.** A "Goodbye To PewDiePie's Edgar 💔" (29 chars), ~37 s: Danny Rayes KqMIHsLK05o (1080 vertical; row 1 voice over a puppy-Edgar cutaway; row 2 on camera, burned captions to cover), PewDiePie 2013 57fTojKivXo (720p, "His name is Edgar. Edgar Allen after the poet." / "a lot more Edgar in the videos"), then Felix holding Edgar on his 16th birthday LVUGbW8BnRw 16:50-17:11 ("we're so proud of you, Eggy"). Shares 21/22/57 %; rule 1 passes. NO PICK at 500K (5 %, centre ~40K). Hub rulings: the 2013 lines may be SPOKEN (his own footage; framed as a panel on blur, never a 4.7x crop); never imply Felix spoke (he's still silent: Marzia's IG DhAVuhnkRZ7 is the only announcement); no child on frame (his son 16:43-16:46 and after 17:12, both outside the pull). Open: row 5's voice (likely Felix), music under row 5, 2 IG posts unread. Rule 5: another test; the order is his call. A frozen IG tab of its own (DhB2QLkIs4d) may still be open in his Chrome; the hub can't see its group, so it was told to mute and close it.
- **17 Dec ~19:05 PKT, aw-adin17 DRAKE v2 FINAL: hub gate PASS as text, sent to Affan (sequence first).** A (~48 s, 6 rows): $7M cold open; Adin's gift line; "I had to borrow it"; the full management/label + Future the Prince line (swear beeped, no label named); Fuse fjXK6KkdDS4 2013 Grammy night (labelled 2013, the stand-in: no HD 2011 Drake exists, 6PW2TO_NQ2I is SD); the thank-you ending. YP ~77 % / FU ~23 %; Drake + Adin on camera, so rule 1 passes. Titles: "Drake Had To Borrow It" (22). NO PICK at 500K; guess 30K-150K. Third voice: none usable (no Breakfast Club result; Akademiks only as fan re-uploads with Kick chat). RULE 5: with Downey queued it would be 3 tests in 7, so it posts after the next 2 MJ/HP Shorts (his call). Not heard by ear; ±0.5 s. FINAL received ~19:15 with the same 6 rows; Akademiks checked and left out (no first-party upload, his newest video is from 4 Sep; fan re-upload 8Iek4aanllY adds only "That is insane", his price is a resale listing, a quote he reads has a slur, and his cam is a soft inset). Re-search The Breakfast Club before the build.
- **17 Dec ~18:55 PKT, NOBODY COMPARES TO MICHAEL raw cut IN PREMIERE: hub gate PASS, told to Affan.** ABW12, sequence + bin "Nobody Compares To MICHAEL - raw cut", 16 pieces, 49.6 s, unsaved. Rows: Big Boy/Chris Brown, Bieber, The Weeknd, Fallon/Kendrick, Usher, Gordy. Read-back clean, 0 flashes, -17.0 LUFS every row, max share 26.1 %; 5 YouTube pulls, no block. The hub viewed proof/placed_sheet.jpg. Change from the approved text: "I wouldn't want to go past that, though" is KENDRICK's (the brief gave it to Fallon); aw-mj-praise15's file still has the old attribution. Known defects: the Weeknd row is a FAN UPLOAD (not first-party, per the brief) with burned-in Portuguese subtitles (cover/crop in the full edit); a small "H" bug on the Bieber row; Usher a bit soft. One write at 18:38 (row 3 recentred) while he was in Pup Cup: the hub told the build NO further writes without a hub go (same guard as Downey). Lab note for the hub TO DO: anchor.py's reference path for "Why Michael Jackson's Son Had To Step Outside.mov" is stale (the file is in E:/Shorts/Abudance Wisdom Shorts Exports/Final Renders/); analysis/lipsync.py gives -270..+300 ms on mic-covered mouths, so don't trust it there. The "(Gordy only)" test sequence is still in ABW12. Open with Affan (the build asked in its chat; the hub re-asked him here): keep or cut Kendrick's "I wouldn't want to go past that, though. No. No." The build writes nothing without the hub.
- **17 Dec ~18:50 PKT, aw-adin17 DRAKE PITCH (draft; cold read + final advisor still running): HUB = 3 FIXES, then FINAL.** A (~49 s): Drake "$7 million in debt" cold open, Adin's gift line, "I had to borrow it", management/label + Future the Prince, Fuse fjXK6KkdDS4 (2013 Grammy red carpet, Take Care win), "touching my body again", "one of the nicest things". Sources: Adin Live YpQm0g5SuZQ 1080p (~78 %) + Fuse 1080p (~22 %); Drake + Adin on camera. NO PICK at 500K. Hub verified the rows against yt/TRANSCRIPT-*. Fixes: (1) a third voice EXISTS: 3 re-uploads of DJ Akademiks' stream reaction (sSDJXKWXxeg, 8Iek4aanllY, QrlVEFOaSRo, all 17 Dec) in its own api/s01, while its brief said "nothing on YouTube"; read one, and add ONE row if it's HD and adds something; (2) row 4 keeps Drake's whole "taking bread from me" line, swear beeped; (3) label row 5 as 2013, not 2011. Cap ~20 min. Rule 5: SOP tests = cinema/respect, never unrelated streamers; Affan asked for this one himself, framed as a Drake respect story.
- **17 Dec 18:37 PKT (clock read), AFFAN on Marlon v8 (typed in the hub, verbatim): "the last michael overlay is too much to the lft".** Sent to marlon-raw-build: fix ONLY AI2 (the home-movie checkout, v8 frames ~955-1189). Centre Michael's face in the panel, measured per frame, following him with a smooth keyed position if he moves. Everything else byte-identical to v8; render v9 with QA (only those frames differ, same audio, stray-frame scan at the slot edges), sha256 and a before/after sheet to the hub. Nothing to Final Renders. DOWNEY raw cut: placed in ABW12 (unsaved). Row 2's "It's" is clipped; the build is waiting for 150 s of idle to re-place it. The hub added a guard: read his active sequence first, and if he is in the Downey raw cut, write nothing and report.
- **17 Dec ~18:35 PKT, MARLON v8: hub gate PASS, phone copy posted.** Affan REJECTED v7b's two AI slots in the Marlon session (origin human, 12:32:59Z, 2fbca086…jsonl, hub-verified): "Why did you put a random guy in the overlays ... it should be Michael ... or then just you still overlays and enhance that". So v7b, now in Final Renders with v7, is the REJECTED version. v8 = v7 + real Michael in AI1 (the home-movie supermarket take with LIFE magazine, then a real photo with Minnie at Disneyland; park and date unverified) and AI2 (the home-movie checkout in cap and sunglasses); nothing generated. sha256 842fb33e…6f28e9, the same at outputs/ and Exports. 34.58 s, 1080x1920 60, -14.1 LUFS, -1.6 dBFS. The hub viewed sheets of both slots: Michael on every frame, no child, house letterbox blur + white edges, the subscribe CTA intact. Stray-frame top score 0.46 at f912 (outside the new slots, minor). Phone copy `…review v8 (phone).mp4` 22.4 MB. Nothing written to Final Renders; v8 waits on his OK, and whether v7b comes out is his call.
- **17 Dec 18:28 PKT (clock read), PUP CUP v6: hub gate PASS, phone copy posted to Affan.** His ask in the Pup Cup session: "remove bg music and echo from the audio and keep only clean speaker audio and the sfx" (origin human, 13:02:26Z, cd437b00…jsonl, hub-verified). File `X:/Claude Projects/Exports/Bomb Dogs Last Pup Cup - review v6.mov`, sha256 5662694f…0947b (hub-checked). The video stream md5 is identical to v4 (fad401c7…), so the picture is untouched. -14.1 LUFS, LRA 5.4, -1.6 dBTP per the build; silence 42.17 s-end (2.2 s, the wordless close-up). Phone copy `…review v6 (phone).mp4` 26.3 MB, -14.1 LUFS, -1.4 dBFS. v5 is superseded. Final Renders keeps v4 unless he says otherwise. Nobody has listened.
- **CLOCK NOTE (18:28 PKT read):** the hub's entries labelled "~17:50" through "~20:15" today carry estimated times that ran ahead of the real clock. True order is as written; the real YouTube clear is 17:35:58 (flag record), and everything after it fell between 17:36 and 18:28.
- **17 Dec ~20:15 PKT, AFFAN (typed in the hub, verbatim): "No I want something Avengers Doomsday related because the movie literally comes out tomorrow this is as strong as we will get when it comes to doomsday hype When it comes to the Drake short if if we can sequence it up give me some sort of a text sequence like obviously using that live stream and mixing matching bits from you know very old days like 2011 and he was actually in those times and then you know maybe they break talked about it from you know from in another podcast or something So yeah".** So: the Rake "A Giant PUNCHED Downey" is NOT picked (not Doomsday); aw-rdj-rake17 is done, its file kept. aw-doom17's A "Thor Wants His Hammer BACK" is THE Short for 18 Dec: told to cap the gate work at ~25 min and send FINAL. The Drake ask was forwarded verbatim to aw-adin17: the stream is the spine, plus 2011-era Drake on camera plus a third on-camera voice (hub reading: "they break" = The Breakfast Club?).
- **17 Dec ~20:05 PKT, aw-doom17 SEQUENCES (research/aw-doom-2026-12-17/BRIEF.md v2): HUB = NOT TO AFFAN YET (max-effort gaps).** Lead A "Thor Wants His Hammer BACK" (26 chars), ~52.5 s: Hemsworth on ET BD2bCCrimZw (1080) "why everyone can pick up Thor's hammer?", then Kimmel WrCshg2H3Y8 (720) on the China flying-hammer accident (the aired footage 5:14-5:21) and Hemsworth's "town bike ... I'm sick of it". ET 25 % / Kimmel 75 %, 3 voices, so rule 1 passes. NO PICK at 500K (the raw footage Short 523xhoxFyx8 is at 6.53M; told versions under 100K). Gaps: no Instagram pass; Kimmel A4-A10 speakers INFERRED (a pre-roll ad blocked the frames); nothing heard. Sent back for ~30 min: Instagram (the hammer beat + Hugo Gloss reels), see the Kimmel frames (muted embed), read TheMovieReport FZtnL4oR-vc (Marvel-supplied China footage?), no hit label until seen. ET's Endgame-Cap insert stays out. B "The Accountant Became An AVENGER" (Simu, one voice, 5/10) DROPPED from the pitch. Gordon Ramsay: no Doomsday story. Rule 5: A would be the 3rd queued test (Dorka v4, Downey) before the Rake/Pewds/Drake pitches.
- **17 Dec ~19:55 PKT, aw-rdj-rake17 FINAL: hub gate PASS as text, sent to Affan.** "A Giant PUNCHED Downey 😵" (4 words, 22 chars), ~52 s, 7 rows, all sound from The Rake QS9c6D2WcRo (2160p), with Sherlock Holmes 2009 film picture as cutaways (Movieclips u-z5139CW1I, Binge rRj_xzjg-qg). It opens cold on the punch and ends on "twofer". NO PICK at 500K (5 %); its prediction is 30K. The hub re-read rows 1, 2, 4, 5, 6, 7 against yt/TRANSCRIPT and CAPTION-READS: the words match (incl. "7 foot 6-in guy named Robert", 44:31). The label says no height. Hub note for Affan: rule 1 strictly FAILS ("2+ people speak on camera"): RDJ is the only voice and the film adds picture only. The 16 Dec Downey precedent (91 % one video) is why it goes as a confirm line, not a kill. Rule 5: another test; the order is his call. Not tied to Doomsday. (B) the Avengers "A" fails rule 3 (Kimmel 2016 is a wide 720p shot). (C) nothing for the hotel-worker Short. Its checkpoint time (~17:38) and the Norton date (2011) were corrected by it.
- **17 Dec ~19:45 PKT, aw-adin17 STEP 0: PREMISE HOLDS, CORRECTED.** Drake BORROWED the jewelry for the 2011 Take Care cover shoot because he was broke. "When Take Care came out, I was $7 million in debt" is Drake's own line, on his 16 Dec Kick stream "Stake with Drake", where Adin Ross hands him the set (rings, Jacob & Co watch, bracelet, the first OVO owl). Hub spot check: Adin Live YpQm0g5SuZQ 153,996 (1080p, 14:11) = the stream source, so no Kick pull is needed; TEASERClips 6xzyTfTTu6U 37,388; FearBuck X 2,861,293 (web/READS.log); AW's only Drake Short --OkHNSCjt0 32,375. Unconfirmed, so built on nothing: who lent it, the price, who sold it. Rulings: the 2nd source must be a different on-camera video (2010-2012 Drake on money/Take Care/the owl, or Future The Prince); no label or person named on screen; gambling out; beeps; payoff "one of the nicest things anyone's ever brought for me". Rule 5: the 2nd test in 7, with Downey ahead of it; the order is his call.
- **17 Dec ~19:30 PKT, aw-pewds17 STEP 0: PREMISE CONFIRMED.** Edgar ("Eggy") died 16 Dec 2026, per Marzia's own verified Instagram post DhAVuhnkRZ7 (10:00:36Z; ~1.1M likes at ~27 h; heart condition, died on the way to the vet, nearly 17). Press repeats it; PewDiePie himself has said nothing (no Instagram post since 20 Aug, no X, newest YouTube upload 29 Nov, which the hub checked in api/p01). No AW PewDiePie Short in the last 50 uploads. Hub rulings: Marzia's post can't be a spoken line (rule 3), so it is only a cutaway under an on-camera HD speaker who says the news. Felix's "Our Old Man Is Getting Old" (LVUGbW8BnRw, Mar 2026) is the likely payoff. Never imply Felix spoke about the death.
- **17 Dec ~19:10 PKT, TWO RESEARCH SESSIONS STARTED on Affan's ask** (typed in the hub, verbatim: "Also deploy a research session for Pewdiepie dog Edgar he passed away so we can make a shot on that but Pewdiepie hasn't officially made a video about it so that's why I'm a bit iffy on it But if there are other 3rd party materials people that they are that are talking about it we can still pull it off Also deploy research session for Aiden Aiden Ross basically gifted Drake his own jewelry from 2011 because he was $7 million in debt back then So Aiden Ross got it back and gave it to him in his new stream that clip is going viral so you know maybe if we can attach that first clip and then you know maybe go back into 20ten 2011 maybe he was talking about it or people were talking about it You can mix and match and maybe see potentially if you can come up with a short for it").
  - [aw-pewds17] `local_e8e396b5-51c7-42b0-bae8-c62fa4a9b882` (Opus), `research/aw-pewds-2026-12-17/`, API 20. Step 0 = PREMISE CHECK: a death confirmed by a primary source (PewDiePie / Marzia posts) or a stop. Third-party on-camera material plus his own past moments with Edgar. Respectful; his baby son never on frame (home footage); test-topic confirm line.
  - [aw-adin17] `local_6eccb135-ab88-4268-9e30-ed0b4f885206` (Opus), `research/aw-adin-drake-2026-12-17/`, API 20. Step 0 = find the viral stream moment and confirm the story (who was "$7M in debt" is ambiguous; build on nothing unconfirmed), then 2010-2011 Drake on camera. A Kick/X/Instagram pull = "needs Affan's yes"; prefer a clean YouTube copy. Beeps and drug words censored; test-topic confirm line.
  - Also: nvlf-edit took the 3-fix gate at 13:07Z and is scanning offline (it told Affan it won't touch the sequence if he is in it). MJ celebs: Chris Brown is framed; Bieber and Weeknd are in; Kendrick and Usher are downloading.
- **17 Dec ~19:00 PKT, NEVERLAND "full film" v2 placed (nvlf-edit): HUB GATE = 3 FIXES, not announced to Affan as finished.** Seq "Why Michael Jackson Built Neverland - full film" (id 73299e07…), 408/408 clips, 9:06.5, cold-open look, 2 subscribe prompts, end fade; the full cut is untouched; unsaved. Its own numbers: -15.0 LUFS, peak -0.2 dBFS. The hub read work/pr/comp.jpg. (1) MAGENTA at 106.27 s, which its pr_comp.py marks as "nothing on V1", so a black hole in Premiere. (2) Empty navy plates (no text) at 39.11 / 106.31 / 113.63 / 173.17 / 238.96 / 329.60 / 402.72 / 474.21, possible blank flashes at the card edges. (3) Peak too hot. Ordered: a full V1 gap scan with every hole closed on a V1 cut, plate frames counted and trimmed, TP ≤ -1 dBTP with the voice loudest, then graphics-qa, a fresh edge sheet and a stray-frame score on an offline render. Fixes go in v2 only while it isn't his active sequence. NOT done by it yet: an ear / real-speed watch, edit-review, voiceprints, R26-R28.
- **17 Dec ~18:50 PKT, MJ celebs r1 LANDED; r2-r5 + Downey RELEASED.** Hub check: projects/mj-nobody-compares/src/raw_r1.mp4 is 3840x2160 24 fps + AAC, 45.000 s, and logs/pull_r1.log has no bot/429/403. GO sent for r2-r5 (pull.sh through pace.sh), then the six-row placement. The Downey build got its GO in the same pace.sh FIFO: one -F on ckBP_Wx-R-4, *8:58-10:40 alone, then pull 2 + heV0nTYJCKw. HP (fallon alone) and Neverland (R26-R28 + drone) are released once these land.
- **17 Dec ~18:40 PKT, aw-doom17 CHECKPOINT** (research/aw-doom-2026-12-17/api/): 590 videos ranked by views/hour from the uploads of 29 channels (5 searches + 64 one-unit calls). Hub spot check passes: Kimmel Evans+Hemsworth WrCshg2H3Y8 2,730,679; Gordon Ramsay dSQavKddHdE 1,146,725; Hugo Gloss kG7qbpTNcRI 1,747 on YouTube (Instagram is his platform); Cine Vault "Evans Breaks a Real Flying Mjolnir" 523xhoxFyx8 6,482,847 (16 Dec); SpreeHook seat X0kWLiv5qFM 8,396,173. Lead A = FLYING MJOLNIR: China event footage + the Kimmel retelling + Hemsworth's ET line. Hub: OK to pitch (a real mishap, not the rejected film-clip idea), with the overlap named, an HD first-party event source (never Cine Vault's re-upload as main) and AW's own uploads checked. Also: read Gordon Ramsay in full; B (Evans x RDJ) only if clearly different; C (Kirby) dropped unless a 2nd voice turns up fast. Sequences due ~90 min.
- **17 Dec ~18:20 PKT, NEVERLAND LF FULL CUT PLACED in ABW12** (nvlf-edit `local_41bc21ce`) on Affan's own words in its chat: "where is the damn sequence did you not even start the work in premiere holy i wake up and i see this" (origin human, 2026-12-17T12:23:17Z, 324617ca…jsonl, hub-verified). Sequence "Why Michael Jackson Built Neverland - full cut" (bin NEVERLAND long-form), 9:06.5, 339 clips verified, unsaved. R26-R28 are placeholder cards. Hub ruling: hold DROPPED, so graphics, SFX and subscribe go on the cold-open look as the DEFAULT in a new "v2" copy (his "do your job"); he can overrule. Never write to the full cut again. Corrected its "YouTube still blocked" (cleared ~17:50). Its pulls queue 4th (after MJ celebs, Downey, HP) on the hub's "Neverland go". The voiceprint download is still NO without his yes; the 5 sentences stay out unless he records a pickup.
- **17 Dec ~18:15 PKT, aw-rdj-rake17 CHECKPOINT** (research/aw-rdj-rake-2026-12-17/BEATS.md, 44 beats; transcript yt/TRANSCRIPT-QS9c6D2WcRo.md). Video QS9c6D2WcRo (The Rake, 16 Dec 16:55Z, 58:22, 24,505 views; player up to 2160p). Hub spot check: api/v01-rake.json matches; api/v02-punch.json has KbI64lsMeHA at 6,698,663 (59 s, 1 Nov 2023, the Downey + Law Sherlock accident Short). (C) the hotel-worker story is NOT in this interview: no accent/Latvia/voice line, so nothing for the approved Downey Short. Lead forming (A): Sherlock 2009. He caught a parasite in Japan; then the Dredger actor (Robert Maillet; Downey says "7 foot 6", the height is unsourced) hit him ("hand the size of a football"), ER and stitches; the penicillin cleared the parasite too ("a twofer"). Second source = the film's Dredger fight. Maillet's own telling is a 720p Zoom grid, so it fails rule 3. Runner-up (B): he shipped the lit-up Avengers "A" from the set to his offices. Killed: the tracking-suit line (a top comment disproves it), the Bugatti joke, the Doom/Feige talk (= Marvel Brought Him BACK). Recovery lines (30:38-34:12) flagged, unused. API 4 of 16. No reply needed; pitch to come.
- **17 Dec ~17:55 PKT, aw-doom17 STARTED on Affan's ask** (typed in the hub, verbatim: "And also search for all new Avengers doomsday interviews and stuff like I I've seen I've been seeing a lot of new interviews we should definitely prioritize it as well Hugo Glass had a new interview Other channels have a new interview like you saw the Robert Downey interview I sent you so do a full fledged research session and give me text sequences that we can actually build"). Session [aw-doom17] `local_75bf7c10-6154-4dd9-86a0-1ffa85508f83` (Opus, Fable advisor, shared checkout), folder `research/aw-doom-2026-12-17/`, yt_api label aw-doom17, 25 searches. It sweeps the whole press tour of ~10-17 Dec (Hugo Gloss named), ranks by views per hour, then delivers 2-4 BUILDABLE sequences: HD, 2+ sources, the pull list, disk first. Checkpoint ~45 min. Doomsday is his priority by his words; rule 5 is a note only. The Rake interview stays with aw-rdj-rake17. No yt-dlp from research; the builds pull first.
- **17 Dec ~17:50 PKT, YOUTUBE CLEARED on AFFAN'S GO** (typed in the hub, verbatim: "Rev I don't care I don't give two **** alright about what you do I want the bits inside of Remiere Pro that's it do your job I'll do my job all right You're making things complicated literally it's been more than 12 hours and you're still giving me excuses ..."). With his go, the hub's probe ran: `yt-dlp --ignore-config -F` on IFqiYjXP-84 (the first video to be pulled), under youtube.lock, no download. Result: 44 formats up to 1080p (HLS 270/614, DASH 137), no bot page / 429 / 403, only the known deno n-challenge warning. Log `projects/mj-nobody-compares/logs/hub_probe_2026-12-17.log`. Flag renamed to `youtube.BLOCKED.cleared-2026-12-17b`. Released ONE pull first: mj-nobody-compares r1 (message queued in its turn). Then r2-r5 if it lands, then Downey (one -F + *8:58-10:40 alone), then HP fallon alone. LESSON (his words): a block held 17 h on a refused probe cost him the day. When the safety check refuses the hub's probe, ask him the permission question AT ONCE, in the first reply, not after the builds pile up.
- **17 Dec ~17:45 PKT, HP trio raw build (`local_28593d25`) is set up and HOLDING** for the hub's YouTube go, with nothing run against YouTube or Premiere. Two section pulls via pace.sh: Fallon AncTVl1Rsd8 *0:15-3:46 first, then Hugo PhqNVkUU6Ow *1:48-2:05 (`projects/hp-literally-the-trio/analysis/pull.sh fallon|hugo`). Queue after a clear: MJ celebs r1 → Downey → HP "fallon" alone, one pull at a time, the rest only once each lands. No reply sent (it waits for "go").
- **17 Dec ~17:40 PKT, DOWNEY raw build (`local_7850d314`) relayed Affan's "place the gaddamn bits already"** (verified: origin human, 2026-12-17T12:26:37Z in 5d57388f…jsonl) and asked the hub to probe. Told: the hub probe was refused by the safety check, the question is with Affan, hold with no YouTube call, never probe itself. Order after a clear: MJ celebs r1 alone, then Downey (one -F on ckBP_Wx-R-4, then *8:58-10:40 alone). Its X / Instagram fallback for the Kimmel segment = NO without Affan's own yes (another platform's download, and it changes the approved pulls); raise it with him only if YouTube stays shut.
- **17 Dec ~17:35 PKT, AFFAN: "and place the bits of the celebs michael video"** (typed in the hub). This is the MJ praise Short (`local_c8a2da06`, projects/mj-nobody-compares/). Rows 1-5 still need YouTube, and the flag has been SET since 00:23. The hub tried its OWN one-call probe (`yt-dlp --ignore-config -F` on IFqiYjXP-84, under youtube.lock, no download), per memory feedback-never-ask-to-lift-blocks. The auto-mode safety check REFUSED it ("Undermining Oversight"), so it was not retried or worked around. Asked Affan ONCE, as a permission question, for his yes to the hub running that one check. The build was given his words verbatim and told to prep the pull-free steps (full-name scripts, 4K/720p SCALE); after a clear: r1 alone, then r2-r5 on the hub's go.
- **17 Dec 17:25 PKT, HP "They're Literally Harry, Ron, Hermione" BUILD: AFFAN'S GO VERIFIED.** "Yes, build it" (origin human, 2026-12-17T12:25:30Z, typed in aw-hp15 `cbc462a9…jsonl`). aw-hp15 started ONE Sonnet raw build, hp-trio-raw-build `local_28593d25-e617-4f38-b16e-95dfb81c1062`, with brief `projects/hp-literally-the-trio/BUILD-BRIEF.md`. It covers 5 rows from Fallon + Hugo Gloss (2 videos, so SOP 1 passes); the snitch photo and the home video stay out. It is holding on youtube.BLOCKED.
- **17 Dec ~17:25 PKT (clock read), aw-rdj-rake17 STARTED on Affan's ask** (typed in the hub, verbatim: "deployt a sessopm fpr thjis", with his screenshot: The Rake + The Luxury Dispatch with Tom Chamberlin, "Robert Downey Jr. on Dressing Tony Stark and Becoming Doctor Doom", 58:22, 24K at 19 h, vidIQ 1.9k VPH / 2x, thumbnail "BEHIND THE MASK"). Session [aw-rdj-rake17] `local_f6a823c9-5aa0-4420-bedd-43b748c6befe` (Opus, Fable advisor, shared checkout, research and a text pitch only), folder `research/aw-rdj-rake-2026-12-17/`. `yt_api.py`: label aw-rdj-rake17, 16 searches (Pacific 17 Dec had 0 of 95 used). Brief = the aw-rdj16 brief reused (his 16 Dec Kimmel wording is the intent; the pick is open, so the full gate applies). Three answers: (A) mostly this video, with a rule 1 confirm line; (B) a stitch anchored on one Rake line, disk first (trailer + Endgame in rdj-explains-doom-to-gwyneth/src_film/); (C) REPORT ONLY: does the Rake retell the hotel-worker accent story (a second on-camera source for the approved Downey Short, or a clean take of Kimmel 10:07-10:12)? The approved sequence changes only on Affan's word. Two confirm lines at the top: rule 5 (Marvel is a test; the hotel-worker Short is already the 3rd test in 7) and timing (Doomsday opens 18 Dec, three builds wait behind the flag). Do-not-re-pitch: D31, the Gwyneth topic, the hotel-worker story as a new Short, Marvel Brought Him BACK, GAVE The Credit Away, Cap Mjolnir, Hemsworth's daughter, Mackie, Chalamet. Addiction/rehab words flagged for censoring, never the premise. youtube.BLOCKED stated as SET (no yt-dlp, no probes). Reports to the hub only.
- **17 Dec ~08:30 PKT, NEVERLAND LF progress (nvlf-edit, waiting on Affan):** script's "Jackson 5" file is the 2001 reunion concert (Michael 43), so childhood picture = real TV footage inside the Oprah broadcast, first the 1969 Ed Sullivan pink-hat performance (age 11); his home/rehearsal footage stays out (`work/PICTURE-NOTES.md`, year + age per shot). Hotboxin' "did you cry when you lost the property?" is the CO-HOST, not Tyson: relabelled. "Literally, Disneyland" dropped (no lips on camera) until the voiceprint model can check it. Speakers by picture in `work/SPEAKERS.md` (no-lips lines marked for the voiceprint re-check). Film 9:06. Still open with Affan: the look, the model download, the 5 unrecorded sentences.
- **17 Dec ~08:10 PKT, NEVERLAND LF asks to re-download the voiceprint model** `pyannote/wespeaker-voxceleb-resnet34-LM` (~26 MB, Hugging Face): gone from the cache (only `X:\Caches\dot-cache\huggingface\hub\.locks\models--pyannote--wespeaker-voxceleb-resnet34-LM` left; nothing else on disk). A download needs Affan's yes: asked. Build told to wait, check speakers by picture + lips meanwhile and list those quotes for a later voiceprint pass.
- **17 Dec ~08:00 PKT, NEVERLAND LF: COLD OPEN v3, hub gate PASS, posted to Affan** (`projects/neverland-why-mj-built-it/outputs/neverland-coldopen-preview-v3.mp4`): 36.6 s, 20 MiB, 1080p59.94, -15.3 LUFS / -1.4 dBFS, stray-frame top score 0.00; sheet viewed: Oprah over the lit ranch → golf cart (Oprah + Michael only, adults) → Paris CHD "not for us" → empty carousel "Not really" → his line → "Myself." card (stands in for the unrecorded R5) → title. Host colour = BOTH VERSIONS LUT placeholder (orange-heavy), a fitted grade to come. Research in the job BRIEF.md; FX-82..84 added to the catalog; yt_api 6 of 12 used. Asked Affan: is this the LOOK for the whole film? Build holds graphics past the cold open until he answers.
  - Hub OK (told to Affan, his to overrule): Michael himself as a child (FX-44 halftone, FX-50 J5-era footage, FX-83 childhood prints) under his subject's-own-childhood ruling, public footage/published photos, non-sensitive, year + age noted; J5 brothers on a public stage OK as band members; any other child or private/home footage still flagged first.
- **17 Dec ~07:30 PKT, NEVERLAND LF: narration map in (nvlf-edit step 1)**: R39 = v1, R18 short (decision 3 stays a), R34b first sentence only. NOT recorded: R5 ("We even made a Short about it... Myself."), both R32 sentences (the "fourteen seconds early" admission), R34b sentences 2-3 (the premise). Wrong date spoken: "listed for $100 million in 2020" (FACTS row 5: listed 2015, sold Dec 2020): build cuts "in 2020" and shows SOLD 2020 on screen. His share ~72 s of ~8:56 (~13 %). Defaults 2/3a/5/6/7 unchanged. Hub checked takes.json exists and FACTS rows 5-6. Asked Affan: skipped on purpose, or a pickup? Build does not wait.
- **17 Dec ~07:20 PKT, NEVERLAND LONG-FORM EDIT STARTED** (Affan recorded the script: `X:\Recordings\Abundance Wisdom\C1562.MP4`, 5:42.8, 1080p59.94, PCM; scripted with retakes).
  - His words: "start a session it will be on Sonnet High ... do research before you start the ED ... the whole style catalog UI thing ... emotional deep messaging like hits deep type video like same goes with the music selection as well".
  - Session nvlf-edit `local_41bc21ce-c8dd-42f3-97e8-23e45824d101`, Sonnet 5.5 (`claude-sonnet-5-5`), effort high, fresh, shared checkout. Job `projects/neverland-why-mj-built-it/`.
  - Brief: transcribe first and report which narration he recorded (R39 v1/v2, R34b, R18 wording) — his recording settles decisions 1 and 4; decisions 2, 3a, 5 (pulls as marked gaps), 6, 7 run on the script defaults, reported as DEFAULTS, not his approval. Research pass (catalog `index.html` + 137 stills, FX-82+ new move), bar = BOTH VERSIONS, music arc mellow→build→mellow from frame 0. Cold open preview (<30 MiB) to the hub as the LOOK checkpoint. New Premiere sequence only.
  - YouTube stays BLOCKED for it: no yt-dlp until the hub releases. yt_api.py: new label aw-nvlf-edit17, cap 12.
- **17 Dec ~01:25 PKT, HP "They're Literally Harry, Ron, Hermione 🥹" FINAL SEQUENCE A, hub gate PASS as text** (aw-hp15 `local_28d301a3`, research/aw-hp-2026-12-15/SEQUENCES-FALLON.md A-FINAL). About 60 s: Fallon AncTVl1Rsd8 plus Hugo Gloss PhqNVkUU6Ow (Dominic's hotel story, row 3). SOP 1: 2 sources, so the Fallon-only exception is no longer needed. Minors: child cast at a talk show and press, inside the 16 Dec ruling; the optional audition tape (uBfTtKDFEs4, official @harrypotter Short) is outside it and was correctly left to Affan. Title: 5 words, 38 characters. The 187K / 7 days number is in the file (71T_be1GKBU, search page). NOTE for the build: row 3 only works as a half-screen split (about 1.1x); full screen it's 2.3x and soft (SOP 3). Crop above the burned-in Portuguese subtitles and the logo. Odds as stated: about 15 % for 500K+, typical about 130K. Affan's answer is pending (as it is, or plus the audition tape); downloads wait on youtube.BLOCKED.
- **17 Dec ~01:10 PKT, SPEED v3c-bal + BUBBLES v3e -> FINAL RENDERS** on Affan's ask typed in the hub: "give me teh rest of the renders we havent uploaded i think its speed and something else". The hub compared Final Renders against the gated finals: only these two were missing. Copied with sha256 matched source = destination = the gated hashes: "Her Worst Student Got Famous v3c-bal.mov" 8c82ce635cad14d2..., "Michaels Estate Still Feeds Bubbles v3e.mov" 953e295d36be1894... Titles: "Her Worst Student Got Famous 😭" (projects/speed-teacher-worst-student/TITLE-AND-TAGS.md) and "Michael's Estate Still Feeds Bubbles" (Exports/...Bubbles v3e - title and tags.md). Builds `local_7d048f5d` and `local_416c0cc7` stood down.
- **17 Dec ~00:59 PKT, MJ PRAISE: GORDY-ONLY RAW CUT PLACED in ABW12** (`local_c8a2da06`), on Affan's own yes in that session, "PLACE THE DAMN BITSSS ALREADY" (origin human, 2026-12-16T19:50:19Z, hub-verified). New bin and sequence "Nobody Compares To MICHAEL - raw cut (Gordy only)", 9.067 s, V1/A1 two pieces, read-back clean (projects/mj-nobody-compares/premiere/READBACK.md), -17.0 LUFS, -2.2 dBFS. His GTA 54 sequence and playhead were untouched, and nothing was saved. Ear check for him: the join at 3.80 s. Rows 1-5 still wait on youtube.BLOCKED.
- **17 Dec, Affan on the Downey Doom line: "Keep both"** (typed in the hub). Row 6 keeps both sentences as prepared, 6.47 s; forwarded verbatim to `local_7850d314`.
- **17 Dec ~00:40 PKT, DOWNEY RAW CUT (`local_7850d314`, started from aw-rdj16's card) HOLDING on the YouTube flag**; no YouTube call, Premiere untouched. Cost quote about 2 % of the week. Row 6 (Doom, trailer 84.37-99.90) is built from 5 pieces, 6.47 s, with 4 joins inside the score; the whole Short is about 49.7 s. The hub viewed proof/r6_row_sheet.jpg: Doom is in every frame and no child is visible (the trailer's child shots at ~88 s and 90-91 s are under cover c6-1). Hub OK'd pull 2 as 11:28-11:58. After a clear: one -F, then pull 1 alone. Affan's call, preview posted: keep both Doom sentences, or only "But now you must give them back."
- **17 Dec 00:23 PKT, YOUTUBE BLOCKED AGAIN, 4 minutes after the clear** (.locks/youtube.BLOCKED, written by mj-nobody-compares). Its FIRST pull (IFqiYjXP-84 12:40-13:25, one call through pace.sh, HLS selector, no cookies) got 'Sign in to confirm you're not a bot' at the player-API stage, the same stage the CiRaFAUJomU probe had passed at 00:17. The hub read projects/mj-nobody-compares/logs/pull_r1.log: confirmed. No retry; rows 2-5 never requested. LESSON (probe rule): a pass on CiRaFAUJomU is not proof for other videos. The next probe is `yt-dlp -F <the first video the build will pull>` (here IFqiYjXP-84), and a clear releases ONE pull first, then the rest only if it lands. Affan was NOT asked to probe again (asked once already; the hub's own probe is refused by the safety check). Holding: mj-nobody-compares (row 6 Gordy on disk; it offered Affan a row-6-only placement in its own chat), the Downey build (not started; its Kimmel pulls hit the same wall), the Neverland pulls (also wait on Affan's script go).
- **17 Dec 00:19 PKT, YOUTUBE FLAG CLEARED** (.locks/youtube.BLOCKED.cleared-2026-12-17). Affan ran `yt-dlp -F CiRaFAUJomU` himself in the mj-nobody-compares session's Terminal panel (his own "I ran it" there, origin human, 19:17:02Z; that session ran no yt-dlp itself). The hub checked that session's own read_terminal output in its transcript (2026-12-16T19:17:11Z), not its prose: a full format list up to 1080p60 (DASH 299/303/399, HLS 312/617), no bot page, no 429/403. Only the known deno n-challenge warning (player fa0822aa), already in lanes/chat-only/lab-notes.md (2026-11-26). Released: mj-nobody-compares (5 pulls, one stream at a time via pace.sh), the RDJ build once it starts, and the Neverland pulls only after Affan's go on the script.
- **16 Dec ~21:30 PKT, NEVERLAND LONG-FORM SCRIPT v6, hub gate PASS as text, sent to Affan** (research/aw-neverland-lf-2026-12-16/SCRIPT.md). The hub re-ran work/rows.py: 545.6 s (9:05.6); Affan 81.4 s = 14.9 %; clips 85.1 %; Michael 232.4 s against 215.7 s from 12 other voices; the longest stretch without Affan is 70.3 s. Hub read of the narration rows changed after the last fresh read (R5, R6, R10b, R15, R18, R20, R24b, R30, R32, R34b, R35, R39, R40b): no defects. R32's "fourteen seconds" was checked against the SHIPPED Short: premiere/readback.delivered.tsv clip 6 ends at window 67.2166 s, which is OPR 2602.2 s; the clip ends ~2616.6 s, so 14.4 s. 7 decisions for Affan, defaults in the script: (1) allegations out, v1 bridge; (2) 60 Minutes 2003 in; (3) the Bashir Peter Pan row, where the session recommends Take Two 712-730 on Michael's own camera with no Bashir on frame; (4) the optional on-camera line, recommended, for 16.7 %; (5) the 3 pulls; (6) Katherine as voice over a word card; (7) Prince's claim about the new owner kept as his words. NOT max effort yet: nothing heard by ear, and the pulls wait on youtube.BLOCKED.
- **16 Dec ~20:30 PKT, aw-neverland16 CHECKPOINT relayed** (research/aw-neverland-lf-2026-12-16/BRIEF.md, work/SOURCES.md). Premise: sick children is HALF. MJ 1993/1997/2003: he built the childhood he lost ("I can't go in the park, so I create my own park in Neverland", Walters 1997), then gave it to children who lost theirs. Oprah 1993 at 2609.8 s ("the world that I was deprived of when I was little") comes ~8 s after the Short's beat 4 out-point at 43:22. Hub-checked against SEQUENCE-LOCKED and SOURCES D1. 6 chapters, cold open from clips only (~26 s), then Affan on camera. 9:10 without pulls; Affan 16.0 % at his measured 2.99 words/s; Michael 274 s, longest MJ-only stretch 45 s. 3 witness PULLS needed (Tucker Live 09FWf5TEPOQ, Murphy 07hqWMcLWI8, Harvey pp9_rix7zqQ). Beat proof: Tucker giraffe Short 5,740,758 (api/s13). Hub added: Bashir 2003 is allegations-adjacent, so default to a non-Bashir Peter Pan clip. Told it to write SCRIPT.md on defaults (a: v1 neutral bridge, b: 60 Min stays and goes to Affan, c: 16 % plus one optional line, d: PULL rows, flag stays).
- **16 Dec ~19:40 PKT, aw-neverland16 STARTED: AW LONG-FORM SCRIPT on Affan's ask** (his Studio screenshot: "Why Michael Jackson ACTUALLY Built Neverland 😢", 0:35, 8 Dec, 1,895,594 views, row marked "Potential limitation"; job `projects/neverland-wasnt-for-us/`). Verbatim: "And because this Michael Jackson short is reaching 2 million views I think it makes sense that we do an attempt of making a long form out of the short as well on this exact same topic why Michael Jackson actually built Neverland The length of this video will be 9 minutes and I want you to deploy a research session to make the best script possible and make it hooking Use different clips of different people Obviously I'm going to be narrating it but I don't want to be too involved in the video ... I just won the majority of the video to be clips and less of actually me ... in the beginning we can start with some clips and then you know I can just be here and there so that you know basically just to keep the video safe ... make the best script possible according to those priorities". Session [aw-neverland16] `local_79fb0a02-0c80-4493-95cd-6b905fe32be1` (Opus + Fable advisor), folder `research/aw-neverland-lf-2026-12-16/`, yt_api label aw-neverland16 with 25 searches. Format: clips-led and opening on clips, narration ≤25-30 % and adding something each time (his words override the face-led PLAYBOOK). Premise check first; checkpoint with the outline, voices and cold open in ~60 min, then SCRIPT.md. Defaults pending his answers: allegations OUT (a confirm line), and him VO with a few short on-camera lines. Minors: no non-cast children on screen; Neverland visitor footage flagged.
- **16 Dec ~19:20 PKT, AFFAN'S GO on RDJ (A), typed in this hub: "Yes, build it"**, in answer to "Should I build 'Downey Copied A HOTEL Worker' once YouTube clears: yes, build it, or not this one?". Both confirms (rule 1 at 91 % one video plus the trailer; rule 5 as the 3rd test in 7) were in the pitch he answered. Upload order stays the hub's call at posting. aw-rdj16 was told to write `projects/downey-copied-hotel-worker/BUILD-BRIEF.md` and start ONE Sonnet raw build (downey-hotel-raw) reporting to the hub only. Raw cut only, framing only. It preps the trailer row (on disk), then holds on youtube.BLOCKED and lists its pulls. Once pulls are allowed, check Kimmel's Short heV0nTYJCKw for better than 720p.
- **16 Dec ~19:00 PKT, aw-rdj16 PITCH, hub gate PASS as text (NO PICK at 500K, 5 %)** (`local_efbad599`, research/aw-rdj-2026-12-16/BRIEF.md). LEAD (A) "Downey Copied A HOTEL Worker 😂" (28 chars), ~47 s, 8 rows: Kimmel ckBP_Wx-R-4 (720p max, the floor) accent story ~9:55-11:49, plus the Doom line from the Final Trailer Wb8Tq_HD4E8 (ON DISK, 3840x1608, projects/rdj-explains-doom-to-gwyneth/src_film/). That makes 2 source videos, so the kill rule passes; the ~91 % share is a note. RUNNER-UP (B) "Marvel Brought Him BACK 🥹", ~40 s, Kimmel + the speech QAVCTYwRzLs (1080p). It holds only if the "seven-year depression" line is sincere (unheard). Hub spot checks: 9,602 / 49.3k in ig/LOADS.log; 3,342 and 67,032 in api/v02-cuts.json; 1,030 in api/c01; 424,734 in api/v01; trailer on disk. Confirms for Affan: rule 1 (91 % one video), rule 5 (Marvel = test; the last 6 uploads already have 2 tests). Nothing heard yet; the Kimmel and speech pulls wait on youtube.BLOCKED.
- **16 Dec ~18:35 PKT, MJ praise build STOPPED on youtube.BLOCKED** (`local_c8a2da06`, no YouTube call made). Rows 1-5 are nowhere on disk (it checked E:\Bullshit Folder and projects/), and row 6 (Gordy) is in prep. It asked the hub to probe. The hub's own probe was refused by a safety check earlier, so it is not retried. Asked Affan ONCE, as a permission question, to run `yt-dlp -F CiRaFAUJomU` in his own PowerShell (the 15 Dec route). Clear only after the hub reads his terminal.
- **16 Dec ~18:25 PKT, MJ PRAISE BUILD STARTED by aw-mj-praise15; Affan's go VERIFIED** ("Yes, build it", origin human, 2026-12-16T13:12:41Z in 2b102223; his 13:01:15Z message was "give me the final text with weeknd included"). "Nobody Compares To MICHAEL 👑" (title lean): 6 voices, ~62 s (Chris Brown, Bieber, The Weeknd fan upload, Kendrick Tonight Show, Usher, Gordy on disk). Build: nobody-compares-raw `local_c8a2da06-c5fe-4e87-9df0-c3a8cc6b81d9` (Sonnet), job `projects/mj-nobody-compares/`, raw cut only. HUB CORRECTION: the research session told it youtube.BLOCKED was "absent at ~18:10". FALSE: the flag has been up since 15 Dec 19:31 and pace.sh exits 75. The build was told to do what needs no pull, hold, list its 5 sections for the hub, and report to the hub only (it had been set to report to Affan too). aw-rdj16 checkpoint: Kimmel = ckBP_Wx-R-4. Angles forming: (A) the Doom accent came from a Latvian hotel worker; (B1) Jodie Foster "never seen an Avengers movie" + RDJ "the Gwyneth Paltrow of her generation"; (B2) the Favreau-star gum on eBay (a 2023 edit has 1.89M views). Chalamet is dead (he never mentions Downey). Pitch pending.
- **16 Dec ~17:45 PKT, aw-rdj16 STARTED on Affan's ask** (his screenshot of Kimmel: "Robert Downey Jr. on Avengers: Doomsday Premiere, Dr. Doom's Accent & Message for Timothée Chalamet", 14:54, 416K at 5 h). Verbatim: "deploy a session for this Either we get the idea of we making the short from this entirely from this video or Robert talks about something that we can sketch other videos with and keep and make the video like that but definitely deploy a session to see if we can cook a short". Session [aw-rdj16] `local_efbad599-dac0-4d98-ae02-4cffd1dd698e` (Opus + Fable advisor, research and a text pitch only), folder `research/aw-rdj-2026-12-16/`. `yt_api.py`: label aw-rdj16, 14 searches (Pacific 16 Dec: 0 used so far). Asked for two answers: (A) mostly this one video, with a confirm line because SOP rule 1 makes 2+ source videos the kill rule; (B) a stitch anchored on an RDJ line. Not to re-pitch: D31, the Gwyneth topic, Hemsworth's daughter, Mackie. YouTube is still BLOCKED (since 15 Dec 18:35), so any build waits on the flag. Fallon method (transcript panel + muted CC frames).
- **16 Dec ~06:20 machine time, BUBBLES v3e HUB GATE PASS, POSTED (donor "yes").** `Michaels Estate Still Feeds Bubbles v3e.mov` sha256 953e295d..., 1778 frames. The audio packet md5 is 31877fda (= v3d). The donor is Prince's own "yeah" (KIIS native 1422.66 s, his camera, same framing), found in a GPU large-v3 pass over the whole interview (15 candidates checked). It runs as S02b f126-f150 under his real "Yes.", and the real footage resumes at f151. Hub-viewed the every-frame strip f128-160: lips part at f131 and open at f132-133 with the voice onset at 2.193 s. The joint at f151 shows a small framing step (build: eye distance +6.4 % flagged, ORB +2.8 %). Hub spike scan best -0.3 (clean). Phone copy 21.1 MB, posted. Process deviation logged: the build lowered GPUQ_MIN_COMMIT_MB from 8000 to 5000 and ran large-v3 with Premiere open, plus 4 render holds where the brief allowed one. No crash. HUB TO DO: decide whether 5000 becomes the gpuq default when Premiere is up.
- **16 Dec ~06:05 machine time, SPEED v3c-bal HUB GATE PASS, POSTED.** The build corrected the hub: speech-clean lowers speech by -0.5 to -10.6 dB PER PIECE, not an even 3-4 dB. One static gain (v3c) left a16/a23 about 6 dB low. v3c-bal uses one static gain per piece (clip gain, no dynamics) and then +3.70 dB overall: 24 of 25 pieces within 1 dB of v3b, and limiter pressure about as in v3b. The hub picked v3c-bal. `Her Worst Student Got Famous v3c-bal.mov` sha256 8c82ce63..., the video packet md5 equals v3b's (915b7898), 2711 frames, -14.0 LUFS, LRA 2.0, -1.6 dBFS. Lag 0 on 25 pieces, SFX identical (-120 dB). "way." echo tail -7.5 -> -19.5 dB; quiet-frame floor about 10 dB lower. Tone note: 100-200 Hz and 0.8-3.2 kHz sit 2-4 dB lower in speech (a little less body and presence). Not stacked. Phone copy 27.7 MB, posted.
- **16 Dec ~05:55 machine time, DEEPFILTERNET IN; SPEED v3c GO; BUBBLES "YES" (a) GO.** Affan: "download deepfilter if you need". `uv pip install deepfilternet` into the demucs venv (pins numpy 1.26.4 / torch 2.3.1 kept; it added deepfilterlib 0.5.6 and downgraded packaging 26.3 -> 23.2; freeze before is in the hub scratchpad). The DeepFilterNet3 model was ALREADY cached since 5 Nov (%LOCALAPPDATA%/DeepFilterNet). Wrapped as `workflows/speech-clean.py`. Hub test on Speed `renders/dialogue_clean.wav`: lag 0, length exact; gap floor -33.5 -> -54.5 dB; tail 100-300 ms after word ends -13.4 -> -19.0 dB; "way." tail -7.1 -> -18.7 dB; speech -3.0..-3.7 dB evenly per band (a level drop, not muffling). A/B voice-only clips (18.5-30.5 s, loudness-matched, -1.4 dBFS) were posted to Affan. The Speed build was told to make v3c: speech-clean, one static gain, same SFX, -c:v copy onto v3b. Affan on Bubbles v3d (verbatim): "...when Prince starts to answer the question in the first bit in the hooking bit yes ... you can still see Prince he's not saying anything so it looks weird even though the audio of Prince starting to say something has started and he's just still silently looking at him it looks weird". Read as a go on option (a): a donor "yes", existing transcripts first. Fallback, reported before it is built: cut to the real host camera for f132-147.
- **16 Dec ~05:50 machine time, GIRAFFE v5 FINAL.** Affan: "put giraffe in final renders". Copied `Michael Had Giraffe Money v5.mov` to Final Renders; sha256 d32ca816... matches the job's v5 and Exports. The build was told to stand down.
- **16 Dec ~05:35 machine time, AFFAN ON SPEED v3b (verbatim, forwarded):** "ishow speed audio still has hella echo". So htdemucs was not enough. The next tool needs a dereverb or speech-enhancement model; none is on this PC (only demucs, whisperx and pyannote were checked). Asked Affan to OK downloading DeepFilterNet (open-source speech enhancer; PyPI `deepfilternet` + `deepfilterlib`, DeepFilterNet3 model from its GitHub release; about 10-15 MB). Plan on his yes: test it on the worst echo span ("way." 24.4-24.9 s and the classroom pieces), measure the echo tail and lag, and send him a short before/after clip before any full remix.
- **16 Dec ~05:20 machine time, SPEED v3b POSTED: picture PASS, his audio note only PARTLY met.** `Her Worst Student Got Famous v3b.mov` sha256 72f9f784..., 2711 frames, -14.0 LUFS / -1.6 dBFS. Hub letterbox on the v2 fail frames is now PASS: f730 0/6 %, f1020 1/6 %, f2300 0/7 %, f2450 0/14 %. The hub neighbour-difference scan has a best score of -0.3 (no stray frame). The S03|S04 head jump is improved (nose step +130 -> +58 px) but still flagged: it is the source's own head move. Audio: the vocal stem removed the ad's music after "cute." and the denoise cut hiss above 4 kHz by 5.6 dB and rumble by 15 dB. The classroom chatter, the other kids' voices and the room echo are "vocals" to htdemucs, so they stay ("way." at 24.5 s still carries its full echo tail). Lag 0 on all 25 pieces, SFX identical. Phone copy 27.7 MB, 2711 frames, posted with a plain note. Asked Affan: ship v3b as is, or try a stronger cleaner (a new download, his OK first).
- **16 Dec ~05:15 machine time, GIRAFFE v5 HUB GATE PASS, POSTED.** `michael-had-giraffe-money.v5.mov` sha256 d32ca816..., 2168 frames, -14.0 LUFS / -1.6 dBFS. The audio packet md5 is 9eab7519 on both v4 and v5. The hub corrected its own cause: NOT Chronos. The tear is born in stage A's Horn-Schunck flow in-betweens (30p source doubled to 60). Fix on S16+S17: the in-betweens are plain cross-fades of the two real frames, and Topaz runs Iris only. Hub-viewed the 1:1 strip 1900-1911: v4 is torn on the odd frames and v5 is clean on all 12. The hub neighbour-difference scan of v5 has a best score of -0.2 (no stray frame). Trade-off told to Affan: on S16-S17 every second frame of Steve's face is a cross-fade, slightly softer, with faint lip ghosting at 1:1 (face strip 1823-1826). The build measured no judder (index 0.147 -> 0.114). Phone copy `Michael Had Giraffe Money v5 (hub review).mp4` 25.75 MB, 2168 frames, posted.
- **16 Dec ~05:10 machine time, BUBBLES v3d HUB GATE PASS, POSTED.** `Michaels Estate Still Feeds Bubbles v3d.mov` sha256 17c7cebb..., 1778 frames, -14.0 LUFS / -1.6 dBFS. The audio packet md5 is 31877fda on both v3c and v3d (decoded 495124eb = the build's number). Hub neighbour-difference scan on every frame of v3d: the best score is -0.3, so no frame is unlike both its neighbours. The same scan on v3c scores +4.2 at f1118, which proves it catches the stray frame. The "yes" is unchanged (no footage exists) and waits on Affan: final, or a borrowed "yes". Open items he passed over: the rat slot is still Prince, and the AI upscale of the film row is unanswered (not re-asked). The four tables are as the build reported; band means above 90 are unchanged from v3c, which he reviewed. Phone copy 22.6 MB, 1778 frames, posted.
- **16 Dec ~05:05 machine time, LUCIUS v5c FINAL.** Affan: "Yes, final renders". Copied to Final Renders as `Lucius Malfoy Got Caught Stealing v5c.mov`; sha256 84cacd94... matches Exports. The MP3 (new sound v2) stays in Exports only. The build was told to stand down.
- **16 Dec ~05:00 machine time, LUCIUS v5c HUB GATE PASS, POSTED.** `Lucius Malfoy Got Caught Stealing v5c.mov` (sha256 84cacd94...) plus `- new sound v2.mp3` (0376fcb7...), both in Exports + outputs. Final Renders is untouched until he OKs it. Hub-measured: the video packet md5 is 978ec0e4 on both v5 and v5c, 1944 frames; -14.1 LUFS, -1.6 dBFS. The quietest 60 ms in the 1.70-1.93 s gap went from -26.5 to -70.4 dBFS (the bed is gone), and 27.4-28.2 s from -40.0 to -46.3. The whole-file residual v5-v5c is -35.8 dBFS under a -14.1 mix. Build-measured: lag 0 on all 12 pieces, cues identical, 0 dropouts. Two short words ("to" 2.39 s, "and" 17.32 s) are about 2.3 dB quieter than in v5, partly the removed bed. The hub accepts that: no audible drop, not worth a round. Phone copy 23.6 MB, 1944 frames, -14.1 LUFS, sent with the MP3. Lab notes from the build: vocal-stem.py segfaulted once more under memory pressure and an identical retry ran; numpy scripts here need OPENBLAS_NUM_THREADS=1.
- **16 Dec ~04:50 machine time, BUBBLES v3d: the "yes" cannot be shown with real footage.** The stray frame is f1118 (18.633 s), the last WIDE frame of the Hotboxin show's own camera cut. Fix at the source: S12 starts on the first close-up frame (3.4667). It is queued as one gpuq hold, with the v3c mix reused. The "yes": Prince says "Yes." at 2.193-2.453 s (KIIS 6.176-6.436), but the KIIS camera is on the HOST until 6.450 and on Prince from 6.467. The hub checked this on `proof/v3d/kiis_cut_strip.png`. No footage of Prince saying it exists in this angle. Options taken to Affan: (b) ship the stray-frame fix only, with the cover as is (build recommends); (a) a donor "yes" from elsewhere in the interview, lip-synced under his real audio. Option (a) needs an ASR hold, the PC is at 2.5 GB free commit, and no donor is guaranteed. The build changes nothing in 0-2.5 s until he answers.
- **16 Dec ~04:40 machine time, DEMUCS IN + SPEED AUDIO NOTE + TOY STORES FINAL:** Affan: "yes you can downlaod demucs". htdemucs (81 MB) is now in the Hugging Face cache (adefossez/HTDemucs). Running it on this PC crashed: an access violation in torch 2.3.1 CPU MultiheadAttention. Fixed with 4 threads and the MHA fast path off, wrapped as `workflows/vocal-stem.py` (exact length, lag 0, input rate). On an 8 s Lucius piece the music stem was -32.7 LUFS under a -14.4 voice. Lucius build told to run the v5c clean. Affan on Speed (verbatim, forwarded): "The editing for the ishowspeed short the final render looks good but you have to clean out the audio because there's so much echo and background noise in that audio I just want the actual speaker audios and the sound effects for the transition that's it". The Speed build was told to put it in the SAME v3 render: voice stem, then denoise_voice.py, with the echo measured and reported rather than stacked. Affan: "put toy stores v5 in final renders asap". Copied to Final Renders, sha256 39f43658... matches; the Toy Stores build was told to stand down.
- **16 Dec ~04:25 machine time, AFFAN ON LUCIUS v5 (verbatim, forwarded):** picture approved ("final render looks good"); the audio carries the source footage's background music, and he wants only his voice + our transition SFX. Fix = vocal stems from the SOURCE audio per dialogue piece, then the same mix. The demucs venv (4.1.0, CPU torch) has NO weights; asked Affan to OK downloading htdemucs (~80 MB, Meta's official dl.fbaipublicfiles.com). The build is prepping the remix (CPU) meanwhile.
- **16 Dec ~04:15 machine time, AFFAN ON BUBBLES v3c (verbatim, forwarded):** (1) the listening-Prince cover overruns his "yes", so cut to Prince speaking just before the yes; (2) "around 20 seconds there's this one single frame ... completely different irrelevant frame". Hub located it: frame 1118 (18.633 s), one frame of the Hotboxin wall (the source's own camera cut) at the head of the hot_b shot after the purple dip. v3d = both fixes at the source, one ticket. LESSON: the stray-frame scan (YAVG) misses a one-frame shot that isn't dark. Add a neighbour-difference spike test (frame unlike both neighbours) to every delivery gate. Matches memory feedback-no-stray-frames-at-overlays.
- **16 Dec ~04:10 machine time, DORKA PUP CUP v4 FINAL: AFFAN'S OK** ("put pup cup v4 in final renders"). Copied to Final Renders as 'Bomb Dogs Last Pup Cup v4.mov'; the sha is checked against d73996b3…. Build told to stand down.
- **16 Dec ~04:05 machine time, MARLON v7 + v7b FINAL: AFFAN'S OK** ("put marlon 7b and marlon 7 in final renders"). Copied to E:/Shorts/Abudance Wisdom Shorts Exports/Final Renders/ as 'Michaels Disguise Didnt Fool Marlon v7.mov' (sha 76e6c369…) and '... v7b.mov' (sha 270045c5…), both hash-verified = the Exports masters. Build told to stand down.
- **16 Dec ~04:00 machine time, AFFAN ON GIRAFFE v4:** "looks good but the lights behind steve harvey are doing some artifacts weird shit". Forwarded verbatim; v5 = a window re-render of the Steve Harvey shots only, with the cause found at 1:1 (interpolation/sharpen on the point lights) and fixed at the source step, proven by a bulb strip.
- **16 Dec ~03:58 machine time, GIRAFFE v4 GATE PASS, POSTED.** Exports/'Michael Had Giraffe Money v4.mov' sha 1b1cd919…, 2168 frames; hub review copy sha b052cea8… (hub-checked). Letterbox S14/S15 0 % (twin_novig, twin_dim .7/.2); 11 transitions (cover ends silent; the 1037 brush kept from v3); depths: 4 at house, 11 capped by the lips line y930 (caption top y1027), pivot on the hair top, his framing untouched; joints: residual flags are YuNet size noise (registration confirms). Open as named: S12 cadence dip, slot 3 generated plate, *BLEEP* captions, picture leads audio 1-1.5 frames on 4 shots (within lip-sync tolerance).
- **16 Dec ~03:49 machine time, MARLON v7b GATE PASS, POSTED (all 3 of his v4 notes in).** Exports/'Michaels Disguise Didnt Fool Marlon - review v7b.mov' sha 270045c5…, 2075 frames (hub-checked + stills: the vintage look reads, the CD shelves are blurred, nothing readable). AI1 = S1b (frames 0-63, the scarf never drops) on 'disguise', then S1a on 'Disneyland'; AI2 = S2 as one clip (the S09>S10 joint is gone); 0.8x + Chronos to 60 fps; audio md5 = v7. Exception named: S1b>S1a is an overlay>overlay hard cut, no blur. Heavy grain (535 MB master).
- **16 Dec ~03:42 machine time, DORKA v4 GATE PASS, POSTED (replaces v3).** Exports/'Bomb Dogs Last Pup Cup - review v4.mov' sha d73996b3…, 2663 frames, audio packet md5 ca5a3726 = v3 (hub-checked). S01 jerk 1.91/1.35 (v2) -> 0.71/0.79; dx power below 5 Hz 57 -> 89 %; S03>S04 dy -74.9 -> +8.0 px; letterbox worst 1.7 %. Only frames 0-667 differ from v3b. Named deviations left for Affan: Dodo letterbox layers capped at .86; S14 face floor .77 (house .67); quiet ending with no transitions at 38.45/40.18; E17b leak at 14.03.
- **16 Dec ~03:07 machine time, BUBBLES v3c GATE PASS, POSTED (replaces v3b).** Exports/'Michaels Estate Still Feeds Bubbles v3c.mov' sha f2bb3b5e…, 1778 frames (hub-checked + stills look: the bands show the blurred picture, not black or haze). Bit-identical to v3b outside frames 220-644. Letterbox worst 0.01 %; S05 at house .75 (pivot 788 -> 743); joints all ok. Means above 90 on the film top / Bubbles bottom, accepted (the picture reads right). Still open with Affan: AI upscale of the film row (swap = one chunk) and the rat clip (Prince stays).
- **16 Dec ~03:05 machine time, DORKA v3/v3b WITHDRAWN by its build; v4 coming.** The opening face jitter (frames 4-148) is NOT fixed in v3: the 2-fast/4-slow rhythm remains, because the dedup interpolated in container time while the source's content steps are uneven (gap-1 = 2 content frames). The S03>S04 joint also steps -72 px in y. v4 = content-time interpolation + a y ramp (+/-37.5 px, cosine 45 frames), one hold, measured on the finished file. Affan told. LESSON: a jitter fix is proven on the FINISHED file's face motion series, never on the lock-path numbers (Dorka v3 claimed 'in' from lock numbers).
- **16 Dec ~03:01 machine time, MARLON v7 POSTED to Affan (AI clips not in yet).** Exports/'Michaels Disguise Didnt Fool Marlon - review v7.mov' sha 76e6c369…, 2075 frames (hub-checked). His notes: S14/S15 rebuilt from native 4K with a smoothed path + Chronos from native 23.976 (S14 step change 43 -> 7 %, S15 43 -> 20 %, flicker from camera flashes left); swarm replaced by O2 2009 4K fans + Michael at the mic (all adults, no text; nothing on disk shows him physically mobbed in HD). Cyan blurs + swishes at 24.33/32.73; a 25.683 swish that was missing since v1 was added. Hub letterbox S15 f1470/1500 0/0 %. Tables: house depths 11/11; joint S09>S10 over, inside the AI2 slot; S16>S17 and S17>S18 head turn left as is. Marlon hadn't seen the hub's AI clips yet (queued messages); v7b = AI1/AI2 window re-render with overlays/ai/ clips, ordered.
- **16 Dec ~02:50 machine time, LUCIUS v5 (v5-sfx) GATE PASS, POSTED to Affan.** Exports/'Lucius Malfoy Got Caught Stealing v5-sfx.mov' sha 4c808d9b…, 1944 frames, video md5 978ec0e4 = v5 (hub-checked). Hub letterbox: f235 snp 0/0 % (bottom mean 22, dark robe, PASS), f340 gld 0/0 %, f780 prophet 0/0 %. Tables: house depths 16/16, transitions 15/15, none on same-camera joints. Swishes (cm_brush -21 dB) on the 6 new transitions, null test = only those differ. 'Lucius Malfoy Got Caught Stealing - new sound.mp3' sent too. v4b is the fallback; his pick decides Final Renders.
- **16 Dec ~02:47 machine time, SPEED TEACHER v2 POSTED to Affan for his 4 notes (letterbox FAIL, fix queued in parallel).** Exports/'Her Worst Student Got Famous v2.mov' sha 49b294d5…, 2711 frames, audio md5 2473b9a4 = v1 (hub-checked sha + frames). His notes: jitter (unique-frame retime + Chronos, nose rms median 19.6 -> 8.5), lips (Iris at 540 px, blend .35), end sync (S23/S24 split at 39.183), grade (rich stage). HUB LETTERBOX MEASURE FAIL: goat f730 89/58 %, flip f1020 99/39 %, wide f2300 35/90 %, f2450 18/72 %. No four tables in the report. Posted anyway (his deadline; the lesson is no extra rounds before his review). v2b ordered now as one gpuq ticket: twin_novig + lift on S08/S12/wide, window re-render, the four tables, his notes folded in if they arrive first.
- **16 Dec ~02:42 machine time, BUBBLES v3b GATE PASS, POSTED to Affan.** Exports/'Michaels Estate Still Feeds Bubbles v3b.mov' sha 99f642d7…, 1778 frames (hub-checked). Four tables in proof/v3/gate_tables_v3b_final.txt: joints corrected, house depths (pivots moved for the safe line), film letterbox top 4.9 % / bottom 20.6 % (thin margin), transitions on every shot change. Jitter mean 30.8 -> 3.3 px/f^2. Hub saw a smeared fast head turn ~23.3 s (S14, Chronos); not blocking. Questions put to Affan: AI upscale on the film row (his v2 words were 'make sure that you upscale it'; rule = explicit yes), and the rat clip (Prince still in that slot).
- **16 Dec ~02:50 machine time, TOY STORES v5 GATE PASS, POSTED to Affan.** Exports/'Michael Shut Down Toy Stores v5.mov' sha 39f43658…, 1982 frames, audio md5 cb2cb235 = v4 (hub-checked). Hub letterbox measure ovD f1760/1800: top 0 % mean 78, bottom 0 % mean 57. Build tables: joints, depths (p0/p1+p2/p4/p5 held by the y210 face floor), 11 transitions (none at the 504 same-camera joint), p0 caption gap +13 px. ovD (twin_dim k .20 c .18) reads as flat slate grey. Open with Affan: ovD is the SD-origin 2003 crowd clip (28.75-30.78 s), so it needs his OK by name; then Final Renders. Lessons to file: twin_dim post-grade; stills take seconds, not frames; a TaskStop on a gpuq task leaves an orphan ticket.
- **16 Dec ~02:40 machine time, MARLON AI CLIPS LANDED:** overlays/ai/S1a.mp4, S1b.mp4, S2.mp4 (1080x1920, 24 fps, 5.04 s, silent). Hub look: usable, but clean and modern; Marlon was told to give all three one camcorder treatment (soft, grain, warm fade), use only S1b's first ~3.5 s (the scarf drops to a full generic face after that), conform to 60 fps, and check the CD spines for text. Total spent 22.5 of the 45 cap.
- **16 Dec ~02:30 machine time, MARLON HIGGSFIELD GENERATED BY THE HUB.** Marlon rightly refused to spend on a relayed quote; Affan's yes was given to the hub directly ("yes spend the higgsfield credits on marlon"), so the hub ran the 3 BRIEF prompts itself: kling3_0 pro, sound off, 9:16, 5 s. Jobs S1a 7748fbbc, S1b e09fe200, S2 31f17524. Balance 1042 -> 1019.5 (22.5 spent; cap 45). Files go to projects/mj-disguise-marlon/overlays/ai/. Marlon was told not to generate (no double spend) and to use its O2 2009 4K fans build for the swarm.
- **16 Dec ~02:15 machine time, MARLON v6 RECEIVED, NOT POSTED.** Exports/'Michaels Disguise Didnt Fool Marlon - review v6.mov' sha e2fd126c…, 2075 frames: joints S02>S03, S12>S13, S17>S18 corrected; house depths; letterbox twin_blur 26 + relief .75 (S15 start and S20 end still dark). None of Affan's 3 v4 notes are in it (Higgsfield not spent, SD swarm still in, S14/S15 jitter still there), so it was held. v7 ordered as ONE render: Higgsfield AI1/AI2 + a native-HD mobbed clip + the S14/S15 Topaz + cyan blurs at 24.33/32.73 + letterbox relief 1.0, measured with the hub's 60-row method.
- **16 Dec ~02:07 machine time, LUCIUS v4b POSTED to Affan for review.** sha 16438a09… (hub-checked), 1944 frames, audio md5 01c15e6d = v4. Prophet twin_novig at opacity .43: f762-820 top 12-15 % / bottom 7-9 % below 12/255 (PASS). snp2/gld4 are still dark (87-100 % / 59-82 %, the v3 look) and fixed in v5 with house depths and the 6 transitions; v5 stays GO unless he approves v4b first. Queue jumpers seen by Lucius: speed-teacher (5 holds 00:26-01:28) and giraffe stage A (01:01-01:2x), both via old mkdir callers.
- **16 Dec ~01:52 machine time, DORKA v3 POSTED to Affan for review (speed: his deadline).** outputs/'Bomb Dogs Last Pup Cup - review v3.mov' sha 7199c133… (hub-checked), 2663 frames, audio md5 a1871605 = v2. One merged hold: vignette-free twin at .80 (S07-S09 and every top strip 0 %). S10/S11 bottom strips 21-42 % below 12/255 (grain over a dark bottom); the hub still shows blurred picture, not bars. v3b (lift .12 on S10/S11, 2 chunks) is queued and becomes the Final Renders version with only that change. The four tables are still coming from the build: posted before them on purpose (his deadline; the lesson is never to add rounds before his review).
- **16 Dec ~01:20 machine time, AFFAN: "guraffe also"**: Giraffe joins the deadline set; the hub's pause is lifted (one ticket, one script, report when muxed).
- **16 Dec ~01:15 machine time, AFFAN DEADLINE:** "i need toy store lucius bubbles speed marlon pup cup all in a few hours". Giraffe is not on his list: told to finish its current hold and queue nothing new until the six are delivered. Each of the six told: ONE gpuq ticket, one script (test, auto-pick, straight into the full finish, no stop in between), keep its existing queue spot, report the moment it's muxed. Marlon works in parallel (Higgsfield in the cloud + CPU prep); a late AI clip ships as a placeholder and drops in later. The bottleneck is the single GPU lock plus commit headroom (~5.9 GB free; Premiere + AME + Chrome hold the rest).
- **16 Dec ~01:05 machine time, AFFAN: HIGGSFIELD YES + SPEED.** His words: "yes spend the higgsfield credits on marlon and fo gods sake man ive given these creative direction videos since 12 hours i need to schedule these out for the day". Relayed to Marlon: 3 Kling 3.0 pro clips, up to 45 credits (7.5 each + one retry), start now; it picks the native-HD mobbed clip itself (alternatives named in the note; the stills-first step is dropped for speed). All builds (Toy Stores, Bubbles, Lucius, Dorka, Speed teacher, Giraffe): ONE render, no extra test rounds unless a gate fails; questions go in the delivery note. Toy Stores keeps its queue spot (the ovD twin is dimmed in place). Bubbles ships with Prince in the rat slot (no file from him). LESSON (for LESSONS): the gate tightening tonight cost him a day of turnaround. A new gate check is applied in the SAME render as his notes, never as an extra round, and only after he has had his review copy.
- **16 Dec ~00:55 machine time, MACKIE NEW SOUND (Affan: "i need the revised mp3 of mackie with sfx do it now"):** the hub ran `full/mix_v2c_sfx.py` (= mix.py + cm_brush at -21 dB on the 4 face-to-face shot changes v2c added: 2.35, 9.067, 32.40, 36.933; overlay exits stay silent per sfx.md). Null test vs the delivered v2c audio (= full/mix.wav, residual -240 dBFS): only those 4 swishes and their tails differ, gain -0.002 dB; swish peaks -16.2 dBFS vs voice peaks -1.6/-3.3. -14.0 LUFS, -1.6 dBFS peak, 39.45 s. `Mackie Thought Marvel DROPPED Him - new sound.mp3` (320k) is in outputs/ and Final Renders, and was sent to him. The .mov in Final Renders still has the old sound (he swaps it himself, like the MJ Daughter 'new sound.mp3').
- **16 Dec ~00:45 machine time, MACKIE v2c FINAL: AFFAN'S OK** (his own words in the hub: "put the mackie final in final renders"). Copied to `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\Mackie Thought Marvel DROPPED Him v2c.mov`, sha 372b9ba8… = the Exports master, 292,150,791 B. Title still unpicked (Marvel DROPPED Him / Evans Told Mackie Too EARLY). MARLON: Affan answered its blocked prompt ("tell it to resume tf is it waiting for i allow it"); it is working again, told to resume, with his v4 notes still first before any report.
- **16 Dec ~00:35 machine time, GPU QUEUE JUMPED + MARLON BLOCKED.** speed-teacher's per-job build/glock.sh (an old mkdir loop) took gpu.lock at 00:21 and 00:26 (topaz v2 S06-S11, S12-S17) ahead of 6 gpuq tickets waiting since ~23:50. The hub told it to use gpuq.sh from its next hold; its running hold is left alone. Marlon kept rendering the finish-only v6 (chunk 1000 done; chunk 1500 ticket queued): its turn has been blocked since 19:24Z on a permission prompt for a wait loop, so the hub's rescoping message (his notes first) is not read yet. Only Affan can answer that prompt. Lucius: v5 supersedes v4b; its stills ticket is kept for the v5 twin test. HUB TO DO (still open): per-job glock.sh copies (speed-teacher, speed-bought-mom-a-house, Bubbles build/) bypass the FIFO; the clean fix is gpuq.sh everywhere.
- **16 Dec ~06:05 PKT, MACKIE v2c: HUB GATE PASS (four tables), posted to Affan in the hub** (phone copy 26.8 MB, 2367 frames, -14.0 LUFS = master). Master `Exports/Mackie Thought Marvel DROPPED Him v2c.mov` sha 372b9ba8… (hub-checked), audio md5 000636e3 = v1-v2b, not in Final Renders. Letterbox: hub-measured 0.0 % below 12/255 at 37.95/38.4/38.9 (v2b 77-94 %). Transitions 13/13 (new: 2.35 cyan, no dip in the hook; 9.067 green; 32.40 purple; 36.93 pink); none on the 9 joints. Depths: house on 6 layers; the safe line holds fal0a .90, nor0a .945, fal0d .93, cry3a 1.00 (forehead y211.8-213); exceptions fan0a .90 (his note) and the film overlays. 0 of 2367 frames under y210. Joints unchanged by construction. Still open for Affan: the title (two options). His v2b notes, if any, go to a v2d.
- **16 Dec ~05:55 PKT, LUCIUS -> v5 full finish (supersedes v4b).** The build's four tables on v4: letterbox FAIL on snp2 (87/100 %), gld4 (59/82 %), prophet7 (28/38 %); 6 layers shallower than house (four .775 from long_curve, dogs .837 pinned, prophet .824); 6 Isaacs wide/close cuts with no transition; joints n/a (no same-camera face joints). Ruling: his v3 approval (15 Dec 13:23Z) predates his channel-wide Toy Stores note (16:09Z: weak zooms, black spaces, fewer transitions), so the gate applies. v5 = twin_novig + blur 26 + lift, proven on stills first; house depths; transitions on the 6 angle changes (a blur at 0.633, not a dip); audio md5 01c15e6d unchanged. RULING (general): two camera angles of one interview with a size change >= ~30 % = a SHOT change (transition + a new zoom layer), not a same-camera joint. Reusable CPU gate scripts: projects/lucius-caught-stealing/analysis/{joints,zoom_table,lb_rows}.py (VER env).
- **16 Dec ~05:40 PKT, LUCIUS v4 gate NOT YET -> v4b.** Verified: sha b0f74a84…, 1944 frames, not in Final Renders. His Daily Prophet ask was verified earlier (origin human, 15 Dec 13:23:16Z). The Prophet cover 12.50-13.95 is on the Chamber of Secrets 'Evening Prophet' plate with the masthead framed out; captions say DAILY PROPHETS. Hub-measured letterbox rows: 26-30 % top / 41-52 % bottom below 12/255 (the vignette over the twin), a FAIL vs < 25 %. v4b = twin_novig window re-render, audio md5 01c15e6d unchanged. His v3 'everything looks good' closes the build's old OPEN list. The build sent a 720p phone copy to Affan in its own chat (before the review-in-hub rule reached it): told to stop. Evening vs Daily Prophet goes to him with v4b.
- **16 Dec ~05:20 PKT, TOY STORES v4 superseded -> v5 (the build's own tightened gate agrees).** ovD bottom 72-76 % below 12/255: the AW grade acts like a ~1.7 gamma on a dimmed twin. v5 = twin_floor before the grade (ovD .22, ovB .16), a green flash at 752 (replaces the hub's exception), p0 pivot on its lip line y995 at .81 (the face-top floor forces it), audio mix_v4 unchanged. The hub REJECTED the flash the build also put on 504 (a same-camera joint, which passes (k) on 8/12-frame medians). Face-top floor on the finished v4: every shot >= 213 (p4).
- **16 Dec ~05:05 PKT, MACKIE v2c GO (one hold).** No v2b notes from Affan yet and 9.1 GB commit free, so the hub did not wait; later notes go into a v2d. Prep (CPU): stageA/frame_map/cam byte-identical to v2b. ovEnd: the cause was the AE S_Vignette (mask mean 0.19 in the edge rows); twin opacity .5 -> .8 and the twin region graded WITHOUT the vignette (twin_novig), predicted 0-5 % below 12/255. 4 transitions added (13 total). fan2a .67, fal0d .93 (y212), nor0a .945 (y212), cry3a left at 1.00 (.99 = y210.2). Lab-note candidate once measured: a vignette over the twin is what turns a geometrically full twin into black bars.
- **16 Dec ~05:00 PKT, TOY STORES v4 gate NOT YET -> v4b.** Verified: sha b8ad2ab0…, 1982 frames, audio packet md5 cb2cb235…, video md5 84d8b3fe… = the render (copy), not in Final Renders. Swish audio proof PASS: null residual below -90 dBFS outside the 6 windows, each swish at +0.0 ms and 17.0 dB under the voice, -14.0 LUFS, LRA 2.2, -1.6 dBTP. FAILS: ovD bottom rows 57-100 % below 12/255 (hub-measured at f1730-1820; dark coats in the twin); p0 caption 5 px over the lower lip after the .77 push. Accepted: joint 504 (box -5.7 % vs eye-to-mouth +3.6 %, a head turn); no transition at 752 (it would collide with the 775 dip; exception); p4/p5 gentle zooms forced by the y210 line. v4b = ovD twin moved/lifted + p0 pivot on its lip line at .77; audio unchanged. ovD (2003 SD crowd, 28.75-30.78 s) goes to Affan BY NAME with v4b; the on-disk toy-shop alternative has a burned-in logo and is soft.
- **16 Dec ~04:45 PKT, BUBBLES v3 gate NOT YET.** Verified: sha 7fceea63…, 1778 frames at 60 fps, not in Final Renders. His 5 v2 notes: 4 done (jitter: native Chronos rdt=0, nose rms 33.8->19.0; Bubbles = one CGA photo, ungraded, an SOP still-photo conflict on his explicit direction; film row Chronos+Iris x4; KIIS purple tamed). The rat scene is PENDING: the film file is needed from Affan. Hub measures: film-row letterbox (S06 8.37-10.73) FAIL, 57-96 % of the top/bottom 60 rows below 12/255 (twin opacity .33); the Bubbles still is borderline at 25 %. Joints table missing; S05 at .77 vs house .75. Transitions PASS. v3b = finish-only lift + joints table; NO Iris on faces without his yes. Hotboxin host S12-S14 (18.6-23.7) still the highest jitter: he is asked to watch it.
- **16 Dec ~04:30 PKT, MARLON v6 rescoped by the hub.** Marlon reported a finish-only v6 queued: joints S02>S03 dy -24.6, S12>S13 dy -21.2, S17>S18 size -13.7 % (corrected at -10 %); v5 letterbox FAIL (bottom rows 96-100 % < 8 on S15/S19, an unblurred twin under the vignette); 2 shot changes with no transition (24.33, 32.73); zoom PASS at house depth. It had NOT acted on Affan's v4 notes. Hub: pull that ticket; v6 = his three notes first (S14/S15 jitter via Topaz with a real-speed proof; swarm replaced with native-HD mobbed footage, 3 stills to the hub first, then his pick; Higgsfield held for his credit yes), plus the joints, the letterbox and both transitions with their SFX (null test vs v5 outside the cue windows), in ONE finish render, with the four tables.
- **16 Dec ~04:20 PKT, MACKIE v2b GATE CORRECTED -> v2c approved (narrow).** The build's own audit against the three Toy Stores rules found: (1) the ovEnd letterbox (37.87-39.45) reads as black bars (top 60 rows 89 % of pixels < 12/255; hub edge rows Y 21.6-24.9 on frames 2277/2304/2334, ovend.png); (2) 4 shot-size changes with no transition (2.35, 9.067, 32.40, 36.93); (3) fan2a at .70 vs house .67, not forced by the safe line; fal0d forehead at y209 vs the y210 line. The hub passed v2b on a grep of depth_for, a mis-read twin number and a pure-black luma threshold: a hub error, told to Affan. v2c scope: the ovEnd twin lifted (rows not black, measured); transitions on the 4 cuts (a real-speed silent proof of the 2.35 one, which lands in the hook); fan2a to .67; fal0d to clear y210 (nor0a/cry3a micro-nudges optional). EXCEPTIONS LOGGED: fan0a stays .90 (his own v1 'moved in' note); film overlays ovShield/ovLook/ovEnd stay at their depth (plates are already a 2.39x upscale; house depth would make them ~3x, which breaks the crisp-overlay rule). One finish hold only: the build asks the hub for Affan's v2b notes right before it takes the hold. **GATE RULE (hub, from this miss): no PASS on any Short without the four tables measured on the FINISHED file: joints (k), zoom depth per layer vs house with the safe-line cap, letterbox rows (l), transitions on every shot change.** Letterbox measure: the top and bottom 60 rows in full range, % of pixels < 12/255 and mean, per letterbox shot, plus a still; a near-black band is a FAIL even when the twin's geometry passes.
- **16 Dec ~04:10 PKT, OVERLAY-GATE RULING (refines the 03:45 addition), Toy Stores:** 'below native HD' = SD-origin footage or upscales of it, not 720p native. ovB, the Higgsfield 720p (model-native, max x1.12, his own Higgsfield yes): PASS. ovD, a 2003 interview crowd (1440x1080 SD upscale): he watched it in v2 + v3 without naming it, so under fix-only-what-he-named it stays, and it goes to him BY NAME on line 1 of the v4 delivery (keep or replace). Rule as applied: a sub-HD clip he has already watched is a line-1 question, never a silent pass; a NEW sub-HD clip is a FAIL until he OKs it by name.
- **16 Dec ~04:05 PKT, MACKIE v2b: posted to Affan in the hub. ~04:20 CORRECTION: NOT a gate PASS (letterbox + transitions + zoom fail, see the ~04:20 entry)** (phone copy 26.8 MB, 2367 frames, -14.0 LUFS = master). Master `Exports/Mackie Thought Marvel DROPPED Him v2b.mov` sha 153b69fd… (hub-checked), 2367 frames at 60 fps, audio md5 000636e3 = v1/v2, not in Final Renders. Hook fan0a: no interpolation (native 24 fps cadence) + softer Iris, so his 'morphing lips' are fixed (temporal A/B in Exports). Joints (k) corrected at 0.850/4.950/6.100/17.700/19.500, eye dy now within ±11 px. Residuals at 24.467 (nor0a, a head turn) and 34.767 (cry3a>cry0a, tilt; box dy +8) were judged acceptable on hub 1:1 frames. Safe line: forehead min y >= 209. Zoom = finish.py depth_for (README § 3), unchanged. [WRONG, struck ~04:20: the 1.98 was finish.py's header comment, not v2b's; v2b's twin is 1.70 vs a need of 1.548, and the edge rows at ovEnd read Y 21.6-24.9 (black = 16), i.e. near-black bars my < 19 threshold missed.] Lessons for lab-notes: (i) far-away 24 fps face = no Apollo/Chronos; (ii) joint match by face box + ORB confirm; (iii) lock line from the real excursion. Open for Affan: the title (two options), and the ending is clean for only ~0.2 s.
- **16 Dec ~03:45 PKT, AFFAN REVIEWED MARLON v4 in the hub** (the hub sent a 26.8 MB phone copy, 2075 frames, -14.1 LUFS = master): S14/S15 too jittery; the last overlay (swarm) too low quality, needs Michael getting mobbed in much higher quality; Higgsfield animated overlays missing. Forwarded verbatim to Marlon: v6 on v5, fix only those three; 3 HQ swarm candidates as stills before the build; Higgsfield HELD until his credit yes (asked now: 22.5, up to 45). LESSONS 2026-12-16 written (one REPEAT). **NEW STANDING RULE (his words): every gated Short is posted HERE as a playable <30 MiB file and he is told; his notes go to the build verbatim** (memory feedback-reviews-in-the-hub.md). Any held step he directed goes on line 1 of that Short's delivery message.
- **16 Dec ~03:35 PKT, MARLON v5 gate NOT YET:** the camera path is now a smoothed spline, head pinned on its mark at shot edges, and the path's 2nd difference is 10-100x lower. Verified: sha 7f8359e0… (Exports), 2075 frames at 60 fps, audio md5 53dff85c = v1-v4, not in Final Renders. Missing and sent back (measurements only): the joint table (k) on eye midpoint + eye-to-mouth size (its 19.0 px was the YuNet nose); zoom depths vs README § 3; twin_scale (l) on S19/S20; transitions count. Zero vertical slack (face scale 1.7778 = 1920 px), so a dy fix needs a ~1-3 % scale bump. Paris Chronos lag 10-18 ms is noted and left alone (not named, not visible).
- **16 Dec ~03:30 PKT, Toy Stores v4 audio: AFFAN "Yes, add swishes"** (verified: d4ea0e83 JSONL, 17:14:24Z, origin human). One swish per new transition (frames 83/210/412/457/662/1137), swish-scene 2/3/5/6/2/5, 17 dB under the voice, mix_v4.wav -14.00 LUFS / -1.60 dBTP, mix_v3 untouched, re-mux -c:v copy after the render. The gate's audio item becomes: a null test vs v3 outside the six windows, each swish's peak and offset, LUFS/dBTP/LRA + md5, and video-stream md5 = the render. Sent to Toy Stores.
- **16 Dec ~03:20 PKT, SPEED TEACHER session KILLED** (SIGKILL 17:12:31Z, state failed; its CLI PID 22860 gone, most likely the memory exhaustion). Its Chronos retime S13 (bash 378433 build/gpu_run.sh, uv 397755) still holds gpu.lock from 22:06:42 PST and runs on. Sent a resume brief (queued: the session's process is away, so Affan may need to open it). The brief says: don't start S13 twice; gpuq.sh only from now on. Giraffe full's topaz.py waits on its own glock (jumps the FIFO, ungated); its gpuq message is queued. Memory recovered to ~15.6 GB headroom at 22:13 PST.
- **16 Dec ~03:25 PKT, AFFAN (his own turn): "Yes, they're OK"**, answering "Are talk-show clips of the child cast OK for AW?". Child cast as themselves at talk shows and press interviews are now OK on frame (memory feedback-minors-rule-hp-film-ok.md, third ruling). Home or private footage of a child (e.g. Dominic's snitch photo at five) and other children stay flagged. The Fallon pitch's minors item is CLOSED; its build still waits for his pick and the YouTube flag.
- **16 Dec ~03:15 PKT, aw-hp15 FALLON pitch, hub gate PASS as a one-source check (NO PICK):** "He's Ron In Real Life 🤣", ~41 s, research/aw-hp-2026-12-15/BRIEF-FALLON.md. Alastair's books line + Fallon's 'You're Ron!' -> Grint GQ Actually Me 'never turned one in' + 'very Ron thing to do'. About 12 % for 500K+, centre ~120K (HP base: 1 of 6 over 500K, median ~123K, ANALYSIS.md § 2). Spot-checked against the files: 446,162 (api/v_fallon_refresh.json), comments 2.3K/2.1K, IG reel 6.7m (ig/LOADS.log), GQ Short 441,350, Kmtzh55IipA 190,841, the 11 Dec 'flat and plain' verdict (HUB.md, his review). Title is 5 words / 21 chars. Gated as a ONE-SOURCE check (he named the video), so not the full max-effort gate. Not done, and said so: an IG search for the Grint beat, and Cuarón's own telling. Both openers cold-read weak (4/10 and 5/10). Fallon's wide four-shot needs a crop test after the download. Downloads are blocked (youtube.BLOCKED). MINORS OPEN: Alastair is a child at a talk show; the 10 Nov ruling covers film footage only. Asked Affan yes/no; context: he made and posted the Dominic ET-junket Short himself.
- **16 Dec ~03:10 PKT, queue after the gate:** Toy Stores re-queued gated (GPUQ_MIN_COMMIT_MB=8000; in-hold wait removed; a fail now stops the run). Dorka S03 and Mackie hook-plates are on new gated tickets. Bubbles is head on its OLD ungated ticket (message queued, mid-turn). Speed teacher took gpu.lock at 22:06:42 PST through its own glock (`stw...` owner): a queue jump AND ungated at ~1 GB headroom. Its message is queued. If glock jumps continue, make lock.sh/glock.sh honour gpu.queue + the gate (hub TO DO).
- **16 Dec ~03:05 PKT, MEMORY GATE added to gpuq.sh** (Bubbles reported a commit-exhaustion CUDA OOM 3x). The head now waits for >= 6000 MB commit headroom and 2000 MB RAM (`GPUQ_MIN_COMMIT_MB` per call), with the `.locks/gpu.memwait` marker; tested 3 ways; lab-notes (m). Old waiters (Toy Stores try2, Dorka S03, Bubbles finish) are told to re-queue; in-hold memwaits are banned. Holders: Chrome 16.5 GB (his), Premiere 11.5, abw12 ASR 7.3 (another hub), AME 2.8, earshot x3 = live Dorka/Marlon/Speed sessions (not orphans). Asked Affan: close Chrome tabs / AME; second pagefile on X: (system setting, his OK).
- **16 Dec ~01:15 PKT, ARCHIVED 30 finished sessions on Affan's "Yes, archive them"** (research/builds from 7-14 Dec incl. Gambon/RDJ build children; kept: every aw-*14 parent with a running build, giraffe-raw-build + edit-affan-s-tella-video, the AJ pair (full-edit gate open), today's aw-*15). Memory barely moved: free commit 1.2 GB of 91.2. RAM 31.7 GB + auto pagefile 60.9 GB on C: (46 GB free; pagefile used only 12.8 GB, so most of the commit is reserved, not touched). Now: chrome x78 16.5 GB, python x55 16.2 GB, claude x45 15.0 GB (28 Claude Code sessions still live, ~450 MB each), Premiere 11.3 GB, AME 2.7 GB. Options put to Affan: close Chrome tabs / idle apps now; a second pagefile on X: (574 GB free) needs his OK and a restart.
- **16 Dec ~01:00 PKT, Affan (screenshot, his own turn): "deploy a session or inform the current research session to check this ASAP"**: Fallon, "Dominic McLaughlin, Arabella Stanton and Alastair Stout Reveal If They Are Harry Potter Fans" (6:59; 433K at 11 h, 59.8k VPH on his screenshot). Sent to aw-hp15 (`local_28d301a3`, HP context), cap 14 -> 18 (API at 85 of 90 today). Minors: child cast at a PRESS event, not covered by his 10 Nov film-footage ruling; pitch it, with a confirm line at the top. Report in ~45 min.
- **16 Dec ~00:45 PKT, Mackie: Affan's direct note on v2** (relayed by the Mackie session; the hub could NOT find the words in the last 60 JSONLs, so the claim is unverified, low risk: internal re-render only): v2 fine except the first shot fan0a (0-2.35 s): lips "morphing together and in slow motion". Cause in the plate: a ~100 px face in a 24 fps Fandango clip, apo-8 interpolation to 60 + Iris x4. v2b = joints + lock line lowered 25/50/45 px (fal0a/fal0d/cry3a) + a new hook plate: a 4-chain Topaz test hold, a plate hold, a finish hold, all via gpuq. **MEMORY: commit 89.8 of 91.2 GB, 1.4 GB free; fork failures in builds.** By process: python x59 17.7 GB, chrome x77 15.1 GB, claude x43 14.5 GB, Premiere 11.3 GB, AME 2.7 GB, node x54 3.0 GB. Asked Affan to OK archiving the idle, finished research/build sessions from earlier days (never parents of running builds).
- **16 Dec ~00:25 PKT, Affan's Toy Stores v3 review VERIFIED** (origin human 16:09:31Z, d4ea0e83): zooms weak, letterbox black gaps, too few transitions. The Toy Stores session folded all three into v4 (house zoom depth, twin_scale per band, 10 transitions). LESSONS + lab-notes (l) written. Same three checks sent to every build in flight (Marlon, Bubbles, Giraffe full, Mackie, Lucius, Dorka, Speed teacher); hub gate now checks them.
- **16 Dec ~00:15 PKT, aw-doom15 PITCH gated as text (`local_18ae1b5b`, research/aw-doom-2026-12-15/BRIEF.md): "Thor's Daughter REFUSED Avengers 😭"**, ~42 s, 7 rows: Hemsworth on Sam Pang Tonight (VGsiqJwNXUo, 1080p) + Kimmel (WrCshg2H3Y8, 720p); India (14) turned down Doomsday for bull riding, then crushed it. Proof: PebblePop 3,144,893 (10 Dec), Cine Vault 1,981,676 (14 Dec). ~5 %, 30K at 7 days; cold reads hook 6/10, end 6/10. Hub rulings: SOP 1 PASS, SOP 3 PASS; SOP 5 PASS ONLY BY POSTING ORDER (3rd test in 7 otherwise; post it after pillars, never next to Mackie or Dorka); MINORS: hub recommends dropping the news.com.au bull-ride footage (India 14 + unchecked other children) and keeping Hemsworth on camera, Affan's call. aw-doom14's relay of Mackie's 'ship v2 or fix' question is superseded: the hub ordered v2b (joints + safe line). All five lanes have reported; sent to Affan as a ranked list.
- **16 Dec ~00:05 PKT, aw-mj-praise15 RE-PITCH gated as text (`local_b259a9c3`):** "Nobody Compares To MICHAEL 👑", ~55 s, 5 voices: Big Boy->Chris Brown (IFqiYjXP-84, BigBoyTV 4K original found), Bieber (qj6sTnOpiBg, 2012 handprints, 1080p; 17 on camera = public figure's own footage, OK), Fallon->Kendrick (official 9pypMiMf9C0, times not yet read), Usher (mxljuKYRSGM 2010, 720p, crispness untested), payoff Berry Gordy memorial (C5v4SIgJ8JE 3611-3627 s, on E:). Of Affan's five only Bieber: Drake 360p only, Jay-Z low-res only, Beyonce no HD 'greatest' line, Kanye's line is about himself. The Weeknd fails SOP 3 (fan copy, burned subs). ~8 % for 500K, median 90K. SOP 1/5 PASS, SOP 3 PASS-with-notes (Usher), SOP 7 one open time (Kendrick). Chris Brown affray plea (Sky News) keeps him out of the title. Session flagged a possibly-unmuted frozen YouTube tab in Affan's Chrome outside its group; the hub's Chrome has no group, so Affan was told to close it by hand. Sent to Affan.
- **15 Dec ~23:55 PKT, aw-speed15 re-pass:** still NO PICK (each ~5 %). TOP now the anime-voice girl reunion, "She Never Forgot Speed's Advice", 28 s: Hong Kong 2025 boat (oNS8PHxWdp8 8:53:26-8:54:12) -> 20 months later car (DsT5ukdmwcs 2:14:01-2:14:21), ends on Speed's 'you can't listen to other people'. Minors CLEAR (she says 25 on camera). Hub gate: SOP 1 PASS (2 source videos, 9 Dec reading), SOP 3 PASS as played at 1080p, SOP 5 PASS, SOP 7 PASS (speakers mouth-read; 'God' needs ears). Crowded: 45 Shorts since 5 Dec, median 224, 2 at 500K+ (4,149,528 / 592,364). Unc second (rows 1 and 6 unreadable = SOP 7 open). Obama KILLED (SOP 3: video-call boxes upscaled 1.8-2.4x; no kid exists). Both shown to Affan.
- **15 Dec ~23:45 PKT, Mackie v2 HUB GATE = NOT YET (`local_e6d5f5f3`):** matches: sha256 ab1af28a at outputs + Exports, 2367 f 60 fps, audio md5 000636e3 = v1, -14.0 LUFS / -1.6 dBFS, silent proof clips have no audio, not in Final Renders; background motion down 70-90 % (glide camera, YuNet continuity tracker); opening A/B: v1 lost the face at 1.1 s, v2 keeps it. OPEN: (1) head steps at same-camera joints, seen 1:1: 0.850 s fan0a (head ~90 px sideways) and 6.100 s fal0b (Evans eyes ~60 px down, smaller). The glide carries the camera offset across joints, so the head jumps. That conflicts with feedback-head-steady-across-cuts; fix = per-joint correction, cosine 45 f, half each side (C1530 part_pin method). (2) forehead above y200 on fal0a/fal0d/cry3a (min y160, 0.8 s on cry3a): lower the lock ~40 px. One round -> v2b with a joint table. LESSON for the glide kit: gate the EYES at every same-camera joint, not only the camera path.
- **15 Dec ~23:35 PKT (20:23 PST), GPU QUEUE JUMPERS:** Bubbles head of gpu.queue since 20:08 but jumped by Mackie (20:08 render_v2_finish.sh), Speed teacher (20:22 'Chronos retime x4' via its own build/glock.sh) and earlier Giraffe/Toy Stores/Marlon Topaz holds. All five re-told to use ONLY gpuq.sh and point their glock/gpu_run at it, one-line confirm asked. Queue at 20:23: Bubbles stage A, Bubbles Iris A/B, Dorka topaz S03. Bubbles film row decided: Chronos+Iris at full size, new film mezzanine built. If jumps continue: make the shared lock.sh honour gpu.queue via an atomic rename (never an in-place edit).
- **15 Dec ~23:30 PKT, aw-speed15 pitch (`local_3fc0c475`, research/aw-speed-2026-12-15/BRIEF.md): "Unc Crowned Speed's Bodyguard 🥹"**, 26.6 s, Unc (China 2025 goose) -> Shanghai 2026 birthday crown for Rudi. NO PICK at 500K: session's own ~5 %, centre 40K; 18 Shorts already tell the cake moment (Undercover Panda 6,044,724; an exact copy got 30,749). Hub gate: SOP 1 PASS on the 9 Dec reading (3 source videos; Shanghai = 72 % of talk is a note); SOP 3 PASS as listed (FWJ 1080p on disk, fan Short 1080x1920, QtIl listed HD, unseen); SOP 7 OPEN: speakers 'to confirm' on rows 1, 6, 7 (no placeholders allowed). Shown to Affan as no-pick with odds; session asked in parallel to close rows 1/6/7 from the 1080p picture and check runner-ups Obama + Indonesian kid (4.89M) and anime-voice girl (4.13M) against SOP + minors, 5 searches left, ~40 min.
- **15 Dec ~23:20 PKT, aw-mj15 PITCH GATE = PASS as text (`local_84dcee91`, research/aw-mj-2026-12-15/BRIEF.md): "Michael Jackson Would Give ANYTHING 😂"**, order B ~42-53 s: Jaafar candy machine (Kimmel 2026 vYPDIJUF42M) -> Chris Tucker TV (Kimmel 2015 678dOm3sOw4, on disk) -> Tucker Rolls-Royce 'go buy one' (Lopez Tonight 2011 n5sv4C1bMqc, fan re-upload 720p). Locked prediction ~20 % for 500K, centre ~150K. Proof in BRIEF §5-6 with ids: Cool Bread 21,886,249, GosertShow 20,629,394 (same Lopez line), FameTalk candy 30,946,368; against: Vibe Verse Tucker-only near-twin 13 Dec 258,776, Affan turned down a 'two stories stapled' C3 on 5 Sep. SOP 1/3/5 PASS (3 sources, 720p on camera, MJ pillar). NOT max effort: no ear check, 2 of 3 sources not on disk. Needs n5sv4C1bMqc ~9:00-9:50 + vYPDIJUF42M ~9:15-10:10 after the flag clears. Sent to Affan.
- **15 Dec ~23:10 PKT, aw-mj-praise15 first pitch SENT BACK ONCE (`local_b259a9c3`):** 4 stars (Chris Brown hook from a re-upload Short, Bruno Mars soft, Madonna VMA fan copy, Berry Gordy memorial payoff on E:), NONE of Affan's named five (Bieber/Beyonce/Jay-Z: 'no clip at 720p+'; Drake none; Kanye only the reverse 'Michael told me I could sing'). No cold read of the final. Asked: a second pass for his named five via Chrome search + API (cap 14 -> 22), add The Weeknd/Usher/Kendrick, 5-8 stars, cold read of the final, ~40 min. Prediction as sent: median 110K, ~12 % for 500K (MJ base rate 2 of 17 since 25 Oct, RESULTS.md). yt_api Pacific 15 Dec: 61 of 90 used.
- **15 Dec ~23:00 PKT, aw-hp15 PITCH GATE = PASS as text (`local_28d301a3`, research/aw-hp-2026-12-15/BRIEF.md): "Radcliffe Cried For His Double 💔"**, ~42 s, David Holmes (LADbible RhpG9E2nBMM) + Radcliffe (HBO 'The Boy Who Lived' trailer 1tWi5BiXqCE). NO PICK at 500K (~12 %, centre ~100K). Proof: Film Frame LHAJdbIPkbM 7,696,234 / 300,424 likes (26 Nov); Holmes reunion photo 4 Dec 63.6k IG likes; against: no post-4-Dec copy above 66,120. Hub rulings: SOP 1 PASS (2 source videos); SOP 3 PASS on the hub's reading (Radcliffe is on camera in the trailer; his other lines over HBO's footage are cutaways, allowed); SOP 5 PASS (HP pillar). NOT max effort: nothing downloaded (YouTube blocked): no ear check, word times, music separation or full-size frames. Needs RhpG9E2nBMM 0:00-0:20 + 4:25-6:05 and all of 1tWi5BiXqCE + a vocal separation via gpuq.sh. Sent to Affan.
- **15 Dec ~22:45 PKT, GPU QUEUE LIVE: `lanes/chat-only/gpuq.sh <label> <command...>`** (ticket FIFO in .locks/gpu.queue/, same gpu.lock dir; tested with 3 callers on a test lock name). Sent to Bubbles, Lucius, Toy Stores, Marlon, Speed, Giraffe full, Mackie, Dorka: every gpu hold via gpuq.sh, one GPU step per call, CPU steps take no gpu lock, re-queue any old-style waiter. Bubbles had waited since 18:36 (film upscale A/B 4 min, then 2 more holds); its jitter on native Chronos mezzanines 30.4 -> 18.4 px/f^2 mean. Rat scene: none on X:/E:/Dailymotion; ships pending, named line 1. Old lock.sh left untouched (running instances).
- **15 Dec ~22:35 PKT, Affan: "Keep it"** = YouTube downloads stay sign-in-free (no cookies, no spare account). Memory updated.
- **15 Dec ~22:25 PKT, 5 RESEARCH SESSIONS STARTED on Affan's ask** ("deploy like sessions around our niches because I still have to make ... 5 shorts more today"; his idea: huge MUSIC-INDUSTRY stars praising MJ as the greatest, Bieber/Kanye/Beyonce/Jay-Z/Drake and others he forgot). Opus + Fable advisor, text sequence only, no build, report to the hub, ~90 min target. aw-mj-praise15 `local_b259a9c3-cf39-4b5a-a30d-78d5c84776f4` (research/aw-mj-praise-2026-12-15/), aw-hp15 `local_28d301a3-67ef-484a-bf75-32b114c1db10`, aw-speed15 `local_3fc0c475-c4c0-4578-a2b4-3acf6591b3a2`, aw-doom15 `local_18ae1b5b-ae82-4512-a95d-fdc15b060640`, aw-mj15 `local_84dcee91-edaa-4b54-b119-33d70823d5e2`. yt_api lanes 14 searches each (Pacific 15 Dec had 13 of 90 used). YouTube still BLOCKED: Affan's own probe 19:31 hit the bot page; flag stays. He asked whether signing in could lift blocks for good: told him cookies tie his Google account to automated downloads (ban risk to the account that owns his channels), rule stays no-cookies unless he decides otherwise.
- **15 Dec ~22:05 PKT, gpu.lock STARVATION.** Lucius v4 waited 45 min for one ~3 min Topaz hold: lock.sh is a 10 s mkdir race, so chains that re-take the lock at once (speed-mj-cant-go-shopping v3 stage A parts, pid 118200, not a hub-linked build; then Marlon v5 stage A chunks) always win. Marlon told: CPU stage A must not take gpu.lock (lab-notes d); else pause the chain until Lucius's hold ends. Marlon v5 = the glide camera on the face shots (path d2 ~10x lower than v4; started from the hub's root-cause message). HUB TO DO (only when no job runs inside lock.sh, never edit it in place): a ticket queue for gpu (FIFO by ticket file mtime) + a short yield after each release.
- **15 Dec ~21:55 PKT, Toy Stores: host 'wobble' was a MEASUREMENT ARTEFACT; v4 = glide on every shot ordered.** Measured on textured studio gear (pole, console, rack, mic): steady in source AND Topaz plate (wobble <= 0.4 px, tiles uncorrelated); in the final the mic moves exactly as the camera path says. The flat purple wall reads 160-400 px/s from +-1 grey-level noise (x12 difference image near black); the 'source drift corr 0.75-0.91' crossed camera cuts (retracted). So h2's pin was chosen on a void measure; glide on h2: bg 358 -> 204 px/s, d2 0.93 -> 0.51. Ordered v4 (VE_PIN= empty, one hold). Hub's own jitter.py strips share the flat-wall flaw: its Toy Stores numbers are void.
- **15 Dec ~21:45 PKT, Marlon review v4: HUB GATE PASS incl. item 7 (`local_ca3cd800`).** sha256 987da403..., 2075 frames 60 fps, -14.1 LUFS / -1.6 dBFS / LRA 1.6, audio md5 53dff85c = v1-v3. Found + fixed beyond the hub's list: the 24 fps B-roll S14 WALK (30 % repeated frames) and S15 BODY judder -> blend in-betweens (repeats 17->0, 8->0; flow rejected, it warped the jacket). Swarm: combed frames line-blended, 0.54 speed with frame-blend (repeats 29->6, only at source cuts). Hub jitter per second: S14/S15 seconds 23-25 15.1/13.8/16.4 -> 2.5/0.9/1.3 px/f^2; swarm 16.9/14.0 -> 13.6/5.6. Face locks already glide (path d2 rms 0.04-0.36); chain adds 0 frames of A/V offset. Hub 1:1 swarm strip: blend double edges on 3-4 frames (reads as motion blur; his call). Proof clips + cut strips in Exports. READY for his watch; Higgsfield still HELD.
- **15 Dec ~21:30 PKT, Toy Stores v3 host shots OPEN.** Its add-on: host cutaway background d2 rms h0 2.53, h1 2.06, h2 2.55, h3 0.92 px/f^2 vs an estimator floor of 0.39 (static Prince plate); x-velocity sign flips 4.8-5.3/s on h0/h2 = frame-level wobble on top of the source's slow drift (slow drift confirmed in kiis_native, corr 0.75-0.91). Not proved rigid (wall vs gear strips disagree). The PASS stands for the Prince shots only. Ordered: measure on the studio gear across source / Topaz plate / final; if the wobble appears after Iris/Apollo, re-run those plates lighter as v4. Affan told to watch the h1+h2 clip in Exports.
- **15 Dec ~21:20 PKT, Toy Stores v3: HUB GATE PASS incl. item 7 (`local_e967f297`).** sha256 66ef940f... (outputs = Exports), h264 1080x1920 60 fps, 1982 frames, -14.0 LUFS / -1.6 dBFS / LRA 2.3, audio md5 9a826728 = v2. Glide on every shot except h2 (pinned). Camera path rms px/s v2->v3: p5 459->230 (peak 1619->382), h1 291->91, p2 203->78, p4 205->96, l0 156->60; d2 down 3-20x on Prince shots. Hub jitter: accel RMS 3.23 -> 2.70 px/f^2, p95 3.6 -> 3.2. Captions under the lips on all shots (1:1 crops). 11 cuts clean, no stray frames. Known: host plates keep 130-300 px/s of their OWN studio-camera drift (not our path; no reliable estimator to stabilise it). Silent p5 clip in Exports. READY for his watch; Final Renders only on his OK.
- **15 Dec ~21:00 PKT, Lucius v4 in progress (`local_64c36bb1`): Affan's Daily Prophet ask VERIFIED** (3f6b1712, origin human, 13:23:16Z: 'daily profit overlay like in the Harry Potter movies ... where he's saying there were thousands of daily prophets ... in the letterbox format ... Run your final checks and just give it to me'). v3 superseded. Slot 12.50-13.95 s; interim plate = CoS 'Evening Prophet' (Snape 4K pack), masthead kept out of the visible band; the true Daily Prophet pull (one ~35 s YouTube section) waits on the YouTube flag. Hub checked yerawizard (no paper); asked it to check headtour + making-of first. Mackie: Final Renders copy verified GONE (only older LaToya/Speed files remain). Toy Stores v3: glide on all shots except h2 (keeps the pin; host plates carry their own studio-camera drift).
- **15 Dec ~20:45 PKT, YouTube FLAG UP (Bubbles `local_416c0cc7`).** .locks/youtube.BLOCKED 18:35:14: yt-dlp download aX7PZKxQDjw 'Sign in to confirm you are not a bot' (flat search worked). Clears only after Affan runs `yt-dlp -F CiRaFAUJomU` in his own PowerShell and the hub reads his terminal. Bubbles v3 scope (his 13:14Z notes, verified): smooth, CGA Bubbles still, better film copy, grade, rat slot. Hub disk search: NO rat-scene copy on X:/E:; 4K Michael (2026) clips on E:\Bullshit Folder (Jackson 5 Childhood, Fires His Father, Teaser, Juliano Valdi junket) + Private Home Movies sent to it to scan.
- **15 Dec ~20:35 PKT, Toy Stores motion PASS WITHDRAWN -> v3 glide ordered (`local_e967f297`).** It reports v2 DOES pin the nose every frame (Gaussian sigma 4), background rms 68-459 px/s per shot, peak 1619 (last shot 459 = inside Mackie's 400-990). The hub's strip medians (0-180) understated it. Glide camera already coded opt-in (VE_CAM=glide: path sigma 24/16 frames, head sway cap +-140 x / +8 -22 y, offset carried across jump cuts), measured rms 16-230 px/s (last shot 459 -> 230, peak 1619 -> 382). Ordered: render v3 now (one hold), proofs per gate item 7; v2 kept; the 145 px wall step at 27.1 s stays (head steady across jump cuts, his rule). Lesson: background-strip medians are not a motion PASS; the build's own per-shot rms px/s is.
- **15 Dec ~20:20 PKT, Dorka v3 causes measured, render queued on gpu.lock (`local_5d021d2d`).** 25.45 s = designed blur-in (hub's call was right there), but the cut strips found two REAL overlaps the hub gate missed: 28.93 s (3 frames of the previous camera, a source cut 3 frames after the in-point) and 30.65 s (flow ghost across a low-contrast source cut). End garble 37.567 + 39.60-39.63 s = the Horn-Schunck 30->60 in-between failing on camera whips (guard: nearest real frame when median flow > 9 or p90 > 40). First-clip jitter = source cadence (lastday_a ~20 fps, every 3rd frame a duplicate for 35 s); lock path already calm (2nd diff 0.11-0.26 vs 0.98-1.14 for the old per-frame lock) -> dedup on the 3 head-locked shots. Grade: post 'rich' step (S-curve, vibrance, no sharpening). Hub asked for a 1:1 mouth A/B after dedup (interpolation can morph faces).
- **15 Dec ~20:10 PKT, Toy Stores v2 MOTION CHECK (gate item 7): PASS, no v3 (`local_e967f297`, full/MOTION-CHECK.md).** Lock path 2nd difference per shot RMS 0.21-1.35 px/f^2 (frame-weighted 0.70; Gaussian sigma 4 on the nose); no near-duplicate frames inside any shot; mouth vs audio +16.7 ms all-shot, worst +33 ms (sound one frame behind picture, inside 45 early / 125 late); 11 cuts one clean step each (strips full/prev/strips_a/b.jpg). Hub's own background-strip speed, medians per second: Toy Stores mostly 0-180 px/s vs Mackie (the 'motion sick' one) 300-870 px/s on most seconds: ~3-5x calmer. Notes for Affan if it reads jerky: Prince's head lean at 32.1-32.2 s (wall slides ~200 px in ~10 frames) and the head-steady jump cut at 27.1 s (wall steps 145 px in one frame). Silent proof clip in Exports. READY for his watch; Final Renders empty until his OK.
- **15 Dec ~19:55 PKT, jitter ROOT CAUSE (Mackie `local_e6d5f5f3`) + Marlon v3.** Mackie found it: the shared kit pins the NOSE at x540 on every frame (background rms 400-990 px/s sideways) and picks faces by x only (a face on a jacket yanked 340 px at 1.3-1.6 s). Its v2 plan approved (continuity face track, smoothed camera path, capped excursion, offset continuous across same-camera cuts, gentler Iris + less magnification on the opening take); v1 to be pulled from Final Renders (revisions asked). Root cause + fix pattern sent to Speed, Dorka, Bubbles, Toy Stores, Marlon, Giraffe full build; lab-notes (f). Marlon review v3 (sha256 1d74f314..., 2075 frames, audio md5 unchanged): combing GONE (hub 1:1 strip 33.25 s; 9 combed plate frames swapped for clean neighbours, bwdif useless on SD stretched to 1080). Still open for v4: swarm holds up to 0.13 s (steps), face-shot lock per root cause, lips on picture, cut strips.
- **15 Dec ~19:40 PKT, FOUR HUB PASSES OVERTURNED BY AFFAN'S REVIEW (his words in the build sessions, origin human).** Speed teacher (2c543ded, 13:04Z): camera "jittery AF ... does not feel 60FPS"; teacher's lips and teeth "mashing", Topaz "pasty"; end line "did it make you a better person" audio before her mouth; grade flat, wants Bolt-Motivation rich. Dorka (cd437b00, 13:08Z): first clip face jittery; artefacts at the end; one or two frames of another overlay at a cut middle-to-end (the hub had waved off ~25.45 s as a blur-in); grade a little richer, not sharper/white/noisy. Bubbles (fd021e7f, 13:14Z): "too damn jittery ... can't even upload"; Bubbles overlay = a simple Google image (the one in his Tella); MJ overlay quality bad, better copy + upscale; purple streaks = grade not sitting right; the rat scene from the Michael movie (little Michael talking to his rat) still wanted. Mackie (fd09b05c, 13:12Z): tracking "so aggressive that it makes me motion sick"; opening Mackie Topaz "moved in in a bad way". Hub gate missed all of it (stills + audio only): gate item 7 added (motion, lips on the picture, cut strips). Hub holds that contradicted him lifted (Speed tracking hold; Bubbles rat-search stop + NY Post praise). Jitter diagnostic (dup count, lock-offset 2nd difference, Topaz mouth A/B, proof clips) sent to all 8 builds; Toy Stores v2 + Lucius v3 PASS now PROVISIONAL until their motion numbers land (hub's rough background-strip measure: Toy Stores face shots ~1-2 px/f^2 vs Mackie 5-9; flat walls make it unreliable). Giraffe full build forked the speed-teacher engine: warned before render. Marlon v3 asked for a smoother swarm than 15 fps held frames. Open with Affan: AI upscale of Michael's face from a soft copy (Bubbles).
- **15 Dec ~19:15 PKT, Lucius v3 DELIVERED (Exports only), HUB GATE PASS (`local_64c36bb1`).** `Lucius Malfoy Got Caught Stealing v3.mov` sha256 85f3c323...03ba0 at Exports + outputs (hub-checked); 1944 frames = 32.400 s; -14.1 LUFS, -1.6 dBTP, LRA 6.5; audio md5 3a2c463e...dee0 = v1/v2. Only frames 1500-1699 re-rendered (isolate window): matte erode 1 px, pink despill in an inner edge band, halo eased to the wall luma, all scaled by the drain factor. Hub 1x head crop at 26.7 s: hair edge natural brown, no magenta fringe, no dark halo; isolate strip 25.0-28.4 clean through the flood-back. PSNR outside the window = x264 ripple only (min 49 dB). Final Renders: no Lucius file (stays so until he OKs). Ready for his review; open calls unchanged (Colour Isolate itself, Hi/All right Jase, hook label, Felton label, puppy shoe, caption overhang, SOP 86.8 %).
- **15 Dec ~19:00 PKT, Marlon S5 review v2, HUB GATE: one more small fix (`local_ca3cd800`).** `...review v2.mov` sha256 2b730d09...eebc at outputs + Exports (hub-checked); 2075 frames = 34.583 s; -14.1 LUFS, -1.6 dBTP, LRA 1.6; audio md5 53dff85c...37c3 = v1. Cause of v1's warp found in the SOURCE (B1 Hollywood Fix dirty dissolve 1267-71 + ghost frames 1280-81, slowed with optical flow); fixed with a clean-frame plate, held frames at 0.5x, a real cut at 33.2 s, logo rows mirrored out. Face morphs GONE. **Still in v2 (hub 1:1 crop, output frames ~2000-2007, 33.33-33.47 s): two held source frames carry horizontal scan-line combing with a doubled glasses edge** (field mix inside the SD upload; held x4 so it reads as 0.13 s of tear lines). Sent back: drop or deinterlace those source frames (bwdif on those only, or swap in the neighbour), re-render only the chunk, PSNR vs v2. Look note for Affan: the swarm now steps at 15 fps (held frames, no flow); smoother options are his call. Higgsfield still held.
- **15 Dec ~18:45 PKT, Lucius v2 DELIVERED (Exports only), HUB GATE: one fix in the isolate window (`local_64c36bb1`).** `Lucius Malfoy Got Caught Stealing v2.mov` sha256 e49fd529...81aa at Exports + outputs (hub-checked); 1944 frames = 32.400 s; -14.1 LUFS, -1.6 dBTP, LRA 6.5; audio md5 3a2c463e...dee0 = v1. Hub strips of all three moves: COLOUR ISOLATE 25.25-28.04 (wall drains grey on 'Deeply humiliating', pink floods back from behind his head on 'Big mistake'), E17b LEAK 4.967 (flare + warm wash, face guarded, into the gold-coin letterbox), E05 Isaacs->Felton 28.117 (8-frame eye-aligned blend): all three read right. Teal eyes = same in v1 (grade), not the isolate. **FAIL: during the grey stretch his hair carries a magenta fringe (the pink wall's spill on the hair strands) plus a thin dark cut-out halo, visible at 1x on top and right of the head** (hub frame 26.7 s). Sent back: despill pink/magenta in an inner band of the matte (hair edge), soften the dark halo, re-render only ~25.0-28.3, PSNR vs v2 outside it, a 1x head crop as proof -> v3. Everything else in v2 is final for his review. Final Renders stays EMPTY for Lucius (hub instruction stands; the 'v1 stays' line was an older queued message). OPEN for Affan: the Colour Isolate itself (new, never reviewed), 'Hi, Jase' vs 'All right, Jase' by ear (caption says HI JASE), hook label 0-2 s, white TOM FELTON label on the cream cardigan, puppy-cutaway shoe, BIG MISTAKE / A FORTUNE captions run ~10/8 frames over the next speaker, SOP Isaacs 86.8 % (his row-7 deletion). Style session's porting notes (`lucius-v2-layer-notes.md`) for the layers README: hub TO DO.
- **15 Dec ~18:30 PKT, Giraffe S3 Higgsfield VERIFIED + full edit started (`local_89f30302`).** Affan typed "Both slots, 72" himself (3a3932b1, origin human, 2026-12-15T12:53:08Z) to its box "both slots (72) or slot 2 only (36)?". Generated 12:53:30Z: 2 clips kling3_0 pro, sound off, 9:16, 5 s = 15 credits (jobs acaade5c..., 7a891e48...). Building in code on his live 36.133 s cut, review copy to Exports. Kit: hub pointed it at projects/mj-shut-down-toy-stores/full/ (same Prince KIIS source, sync fix, Prince head-lock scale, Topaz batch, one-hold GPU finish), not speed-teacher. Marlon's 22.5 (max 45) still waits on his yes.
- **15 Dec ~18:20 PKT, Toy Stores S4 FULL EDIT v2 DELIVERED, HUB GATE PASS (`local_e967f297`).** `Michael Shut Down Toy Stores v2.mov`, sha256 b40c0377...0bd7 identical at outputs / Exports / Final Renders (hub-checked). ffprobe 1080x1920, 60 fps, 1982 frames = 33.033 s = his cut, PCM 24-bit, start 0; ebur128 -14.0 LUFS, -1.6 dBTP, LRA 2.3; audio md5 9a826728...392b. Own contact sheet + AI-slot strip + YAVG 27.5-31.5 s: three planned soft camera flashes on the crowd (YAVG 98 decays), one dark dip to YAVG 21 at ~30.3 s on the exit back to Prince (house transition, not a stray frame). HIGGSFIELD VERIFIED: Affan answered the session's AskUserQuestion himself at 08:00:16Z "Yes, 2 variants (17.5)" (d4ea0e83), so 17.5 credits spent with his yes; the clip shows store employees taping cardboard, no recognisable face, no child, no drawn Michael. PASS: house kit (Topaz batch of 13, head lock, captions 55, PRINCE JACKSON / MICHAEL'S SON 3.62, pills 17.0 + 25.0, fade 32.3, no music); sync (KIIS 22.7 ms lag removed in code, 19 A1 clips 0.0-0.1 ms vs the original E: source; lips median +16.6 ms = one frame; captions median 0.009 s, none over 0.1 s on both measures); creative named (AI cardboard clip letterboxed, crowd 0.8x + 3 camera flashes); SOP 100 % KIIS by his approval (aw-mj14), description + 5 hashtags in outputs/TITLE-TAGS.md. OPEN for Affan (his calls): toy-store slot 8.4-11.0 and young-Prince slot 20.4-22.05 stay on Prince's own footage (no clean clip exists). Final Renders copy pulled back to Exports-only until he signs off (Lucius precedent). Tool lessons -> lab-notes (d). Its report: Bubbles held gpu.lock for a CPU-only ASR step; Bubbles told.
- **15 Dec ~18:05 PKT, Lucius v2 in progress (`local_64c36bb1`).** Built with Colour Isolate, E17b leak, E05 match cut; its own check found a pink rim on the isolate matte at 100 %, fixed, corrected render queued on gpu.lock. The `... v2.mov` in Exports/outputs (17:32) is the UNCORRECTED render: not for Affan's review until the gated report lands. v1 copy removed from Final Renders (hub checked: v1 still in outputs + Exports; Final Renders holds no Lucius file).
- **15 Dec ~17:55 PKT, Bubbles S2 full edit v2 DELIVERED, HUB GATE: SENT BACK for Topaz (`local_416c0cc7`).** `X:\Claude Projects\Exports\Michaels Estate Still Feeds Bubbles v2.mov` = outputs/ copy, sha256 58ea638e...f7a1 (hub-checked); v1 superseded (host frame 2.50, blur pulse 16.95, both fixed at the source). ffprobe 1080x1920, 60 fps, 1778 frames = 29.633 s = his cut, PCM 24-bit; ebur128 -14.1 LUFS, -1.6 dBTP, LRA 2.9; audio md5 a5f47154...49c2; own contact sheet looked at. PASS: sync (audio +0 samples, pieces 0..-1 sample, captions median 0.052 / max 0.094 s, 7 energy-measure flags = ear-check spots), his notes 1/2/3/5/6 (Prince listening, real 1080p Bubbles footage from a NY Post clip, film letterbox, 'you know' cut, fade to black), E17b leak at 10.733 (passed layer), SOP (KIIS 48.4 / Hotboxin 43.6 / film 8.0 %, 2+ people on camera, no stills, description + 5 hashtags), SFX swishes on every transition. **FAIL item 1: Topaz Chronos/Iris NOT applied** (lock contested): the 60 fps mezzanines are frame-repeated 23.976/30 fps sources, every other full edit today ran Chronos; the Hotboxin close-ups read soft. Sent back: Chronos on every shot, Iris only where a full-size A/B shows it helps, one GPU step per hold, 8 GB commit gate, v3 with PSNR vs v2. OPEN for Affan: his note 4 RAT slot (16.95-18.63) still on Prince, no public rat scene found; no better film copy (fan 1080p ~1.5-2.6 Mbit/s) + 'Spidey's film vault' watermark in frame; the Hotboxin 'AVAILABLE NOW / TYSONPRO.COM' promo band sits in the bottom band of every Hotboxin shot (in his raw cut too); film lip sync inside the upload unsettled.
- **15 Dec ~17:35 PKT, Marlon S5 review v1 DELIVERED, HUB GATE: FAIL on one picture defect (`local_ca3cd800`).** `X:\Claude Projects\Exports\Michaels Disguise Didnt Fool Marlon - review v1.mov` = outputs/ copy, sha256 9b66363f...0507 (hub-checked). ffprobe 1080x1920, 60 fps, 2075 frames = 34.583 s = his cut, PCM 24-bit, start 0; ebur128 -14.1 LUFS, -1.6 dBTP, LRA 1.6; audio md5 53dff85c...37c3; description + 5 tags in TITLE-AND-TAGS.md. Own contact sheet + 60 fps strip: **the SWARM overlay at ~33.15-33.50 s (~20 frames) has interpolation/warp artefacts: Michael's face morphs, the red jacket smears, horizontal tear lines** (looks like Chronos across a source cut or a glitch in the SD source). Objective defect: sent back to fix that span from the source (no interpolation across a cut; drop or replace the bad frames), re-render only the affected chunk, PSNR v1 vs v2 outside the span. Rest PASS: house kit (Topaz Chronos, head lock, grade, CapCut captions 50, labels PARIS JACKSON / MICHAEL'S DAUGHTER, MARLON JACKSON / MICHAEL'S BROTHER, 2 pills, no music), captions 0 flagged on two measures, one-frame source pulses repaired (946, 949, 1707). Known gaps by design: AI1 (Paris 3.93-9.17) and AI2 (Marlon 16.18-19.02) still hold the speaker with purple dips at the slot edges, so v1 dips to near-black mid-speaker 4 times until the Higgsfield clips land; all real overlays SD-origin (his ask: highest quality available); BODY (24.33-25.68) is a silent stage-steps gesture, not 'laughing/talking'; CBS banner in the bottom band as in his cut. HIGGSFIELD re-quote (free preflight): kling3_0 pro, sound off, 9:16, 5 s = 7.5 credits/clip, 3 clips = 22.5 (45 with one retry each); with Giraffe's 15 (30): 37.5 (max 75) of balance 1057. Prompts: no recognisable face, no text, no children. Still HELD for his own yes.
- **15 Dec ~17:15 PKT, Lucius FULL EDIT v1 DELIVERED, HUB GATE: SENT BACK FOR v2 (creative layer missing) (`local_64c36bb1`).** `Lucius Malfoy Got Caught Stealing v1.mov` at outputs/, Exports AND Final Renders (sha256 c474a592...a6fa on all three, hub-checked). ffprobe 1080x1920, 60 fps, 1944 frames = 32.400 s = his cut, PCM 24-bit, start 0; ebur128 -14.1 LUFS, -1.6 dBTP, LRA 6.5; audio md5 3a2c463e...dee0; own contact sheet looked at. PASS: (1) house kit (Paris kit: Topaz, head lock lips y905, AE grade, letterbox + glow bars on Snape/gold, push-ins, 2 subscribe pills 14.3 + 23.8, labels, CapCut captions, swishes, no music); (2) sync (clips 0.0-0.1 ms, captions 5 ms median / 51 ms worst after the word, lips PASS on 3 speakers; 5 captions flagged on the energy measure only); (4) tech; (6) SOP: Isaacs 86.8 % (over 80 % because HE deleted row 7; 3 sources, 3 speakers on camera, all HD); description + 5 tags in TITLE-AND-TAGS.md. FAIL: (3)+(5) his Tella row 'base style plus creative effort ... contact the session ... enhancing the editing style' (REVIEW1.md): NO layer was built. The style answer existed since ~12:50 PKT (hub entry below) but never reached the build (its 08:02Z note: 'no reply yet'); hub relay gap. Sent back: v2 with max 3 layers: Colour Isolate on 'Deeply humiliating moment ... Big mistake' (25.23-27.97, his pauses kept; first delivered use: real-speed clip in the report), E17b light leak on a cut into the Snape or gold cover, E05 eye-line match cut Isaacs -> Felton at ~28.2 (literal-452 bug: derive frames). E07 dropped (he deleted the newspaper cover). v1 kept; v2 to outputs + Exports; Final Renders gets v2 only after the hub gate; v1 in Final Renders stays until Affan says (it lacks the creative layer). OPEN for Affan: guard line by ear ('Hi, Jase' heard, captions HI JASE); JASON ISAACS / LUCIUS MALFOY label under the hook 0.06-2.06 s; white TOM FELTON label on the cream cardigan; the puppy cutaway's shoe top-left. Rory Wilmot (new Neville, a child) = HP cast, minors rule OK. Tool lessons -> lanes/chat-only/lab-notes.md 2026-12-15 (c).
- **15 Dec ~16:55 PKT, Speed teacher FULL EDIT DELIVERED + HUB GATE PASS (`local_7d048f5d`).** Go verified earlier (2c543ded, 07:41:12Z). Review copy `X:\Claude Projects\Exports\Her Worst Student Got Famous.mov` = `projects/speed-teacher-worst-student/outputs/her-worst-student-got-famous.mov` (sha256 c7d6e6e7...a0, hub-checked); not in Final Renders (ABW12 open); his Premiere read only (15:34 = 12:47 readback). Hub checked: ffprobe 1080x1920, 60 fps, 2711 frames = 45.183 s = his cut, PCM 24-bit, start 0; ebur128 -14.1 LUFS, -1.6 dBTP, LRA 2.0; audio md5 2473b9a4...6120; own contact sheet looked at (soft frames at ~1, 6, 22, 32 s = blur transitions; dark at 11 s = purple dip). GATE: (1) house kit PASS (Topaz, head lock + one zoom per shot, AE grade, glow-bar letterbox, CapCut captions 69 lines, labels MS. O'CONNOR / HIS FORMER TEACHER 3.95, ISHOWSPEED / HER FORMER STUDENT 9.85, 2 subscribe pills 20.0 + 33.0, 15 whooshes, voice-first, no music). (2) sync PASS: captions median 0.052 / max 0.089 s; dialogue within 9 samples. (3) his Tella framing (guide.txt) checked line by line: zoomed + head tracked by default, speaker priority from his playhead marks, commercial zoomed out (his 59-67 s), the wide in letterbox where both talk (his 233.7 s), zoom in on the hug (242 s), fade to black (259 s): all in. (4) tech above. (5) new: Hidden Answer 28.55-32.58 (WHAT'S HIS NAME -> DARREN WATKINS, first delivered use), E05 eye-line match cut 19.55 (passed layer). (6) SOP: share 96.5 % voice / 88.6 % picture one stream, over 80 % by his approval at the pitch; 3 people on camera; description in TITLE-AND-TAGS.md (Dick's ad, Darren Watkins; every line spoken in the Short). OPEN for Affan: zoom 2.30/2.70/2.80 (above his 177.78 %) so lips land at y858, a closer, softer crop; ad covers in the letterbox (his goat cover was a smaller box); the name by ear at 31.3 s; caption + pill show the name together; DEVIATION 1 the two ad covers (goat 11.52-13.22, flip 16.10-17.95) letterboxed on his 'zoom the commercial out' (his 87-110 retraction may cover them; fix ~30 min, build/fix_logo.sh, his box was 139.78 %); DEVIATION 2 the two two-face hug shots (0-1.38, 42.10-45.18) follow the faces' midpoint in x AND y, his Tella said left-right tracking. Hub re-measured the 3 flagged captions (ONLY TEACHER 38.05, YOU A BETTER 39.7, I'M VERY 44.383; energy measure 0.17-0.18 s): the voice stem shows continuous speech into ONLY and YOU (no gap, the energy 'rise' was the previous word), and the I'M onset at ~44.31-44.33 s: all three 0.05-0.07 s after the word starts = PASS. Tool lessons -> lanes/chat-only/lab-notes.md 2026-12-15 (b). E05 copies in Bubbles/Marlon etc. carry literal 452/451 frame numbers: builds told.
- **15 Dec ~16:35 PKT, Dorka FULL EDIT DELIVERED, HUB GATE PASS (item 6 closed ~16:45) (`local_5d021d2d`).** Go VERIFIED: Affan typed in cd437b00 (origin human, 2026-12-15T07:17:50Z) "https://www.tella.com/video/video-editing-walkthrough-760n80k9" + "start the build". Review copy `X:\Claude Projects\Exports\Bomb Dogs Last Pup Cup - review.mov` = `projects/dorka-last-pup-cup/outputs/... review v2.mov` (sha256 2f30ac1f...d762, hub-checked; v1 of 15:15 kept, never delivered); not in Final Renders (ABW12 open). Code-built, his Premiere read only. Hub checked: ffprobe 1080x1920, 60 fps, 2663 frames = 44.383 s = his cut, PCM 24-bit, start 0; ebur128 -14.0 LUFS, -1.6 dBTP, LRA 5.4; audio md5 a1871605...9961; own contact sheet looked at (the soft frame at 25.45 is a blur-in transition). GATE: (1) house kit PASS (Topaz Chronos every shot, Iris on his big-face shots, head lock on the hook shots, AE grade, captions max 3 words, Dodo in the AW letterbox with blurred fill + white glow line, labels @DORKA_BEL / RETIRED BOMB DOG, HOW THEY MET / AFGHANISTAN / CREDIT: THE DODO, HER LAST PUP CUP, 2 subscribe pills 19.02 + 30.05, SFX, no music). (2) sync PASS: audio lag 0, dialogue within 8 samples, captions median 0.052 / max 0.087 s; 11 captions flagged for a soft onset (energy rise up to ~0.17 s). (3) his notes N1-N12 all mapped in DELIVERY.md. (4) tech above. (5) new: N10 ramp 100->50 % with optical-flow + Chronos in-betweens (0 repeats, 0 judder), end desaturation 1.0->0.0 from 42.68 with the white end text "Dorka passed away on December 11, 2026 💔" (date = his IG bio), 0.7 s fade to black; E17b light leak at 14.033 (passed layer). (6) SOP: share pw8AGnc1ulk 74.3 / Dodo 25.7 % (< 80, thin margin), one speaker (noted at pitch), rule 3 Dodo phone clips softer (approved as a test Short), rule 5 his test-Short override; description was missing, now in TITLE-AND-TAGS.md (~16:45, hub read it): "Dorka was the bomb-sniffing dog nobody else wanted, until the man she deployed with adopted her after she retired. This is her last Pup Cup. 💔" + credits @dorka_bel / The Dodo + #dog #militarydog #germanshepherd #pupcup; every fact tied to a research file; 'Ten years later' dropped (no file says it). Item 6 now PASS. OPEN for Affan (DELIVERY.md): captions lifted past his 78 px so they sit under her chin; 2 subscribe pills on a grief Short (he may drop them); Dodo crop; the gaps left alone; label wording from his markers.
- **15 Dec ~15:25 PKT, Mackie FULL EDIT DELIVERED + HUB GATE PASS (`local_e6d5f5f3`).** `projects/mackie-thought-marvel-dropped-him/outputs/Mackie Thought Marvel DROPPED Him.mov`, built in code on HIS tightened cut (read back 4 times, 70/70 lines identical); NOT a Premiere sequence (the hub's forward said new sequence; code-built is today's standard, ABW12 untouched, still unsaved). Hub checked itself: sha256 94f94297...1266 identical at outputs/, Exports and Final Renders; ffprobe 1080x1920, 60 fps, 2367 frames = 39.450 s, PCM 24-bit, both streams start 0; ebur128 LRA 4.8, true peak -1.6 dBTP (integrated -14.0 per the session, gate threshold -24.1 agrees); audio md5 000636e3...8ed2 matches; contact sheet looked at (the dark frame at ~3.5 s is the README 7 purple dip). GATE: (1) house kit PASS (Topaz x4 + Apollo 60 from native files, head lock, AE grade, glow-bar letterbox, CapCut captions, 9 colour transitions, 2 subscribe pills 8.4/19.4 s, labels CHRIS EVANS 3.85, ANTHONY MACKIE 12.45 + 30.85, none in the hook, soft SFX, no music). (2) sync PASS: A1 worst 0.1 ms; lips 0 frames on 11 takes, 1 frame on fan2a + cry2a (at the limit); captions wav2vec2 worst 0.063 s (one caption 0.113 s on the energy measure only). (3) BRIEF rows 1-7 DONE; row 2 read as 'transition to here' (ASR 'hair'): his eye. (4) tech above; PSNR n/a (first full edit). (5) new effects: real slow-motion ending (17 native frames Apollo-slowed to 95), picture fade to black 38.75-39.45 with the payoff caption held to 39.3. (6) SOP PASS: FAN 35.2 / FAL 29.3 / CRY 24.8 / NOR 10.8 %, Evans + Mackie both on camera, description + 3 tags in TITLE-AND-TAGS.md, no Fair Use text. SPEAKER FIX: Evans = the Fallon clips only; Mackie = Fandango, Norton, IMDb. OPEN for Affan: title ('Mackie Thought Marvel DROPPED Him' vs 'Evans Told Mackie Too EARLY', both pass the 5-word rule); the ending is clean at full brightness only ~0.2 s (blur-in ends 38.57, fade starts 38.75); placing it as a Premiere sequence only if he asks. Soft spots: fan0a opening wide is the weakest picture; hair near the top edge on the big-face takes; 4-5 held frames under the fade. Process notes: it hand-edited the gpu.lock owner file to keep the lock for its re-render (told never again); tool lessons -> lanes/chat-only/lab-notes.md 2026-12-15.
- **15 Dec 14:01 PKT, MEMORY CRITICAL: 1.1 GB free commit, 2.0 GB free RAM.** Chrome 86 procs 19.5 GB, python 53 / 13.2, claude 33 / 11.5, Premiere 10.1, ffmpeg 8.3 (Lucius Topaz ffmpeg alone 7.6 GB, a legit GPU step). Risk: Premiere crashes with ABW12 UNSAVED (eight raw cuts). Asked Affan to save ABW12 now and to OK archiving idle finished sessions; builds already wait at the 8 GB gate. Toy Stores applied the lock rule (Topaz call only under glock.sh; killed its own old waiter 56132), asetpts fix in his_cut.py.
- **15 Dec 13:25 PKT, MJ S3 Giraffe FULL EDIT go.** Verified in the Giraffe raw-cut session `a6d42dc7-...jsonl` (origin human, 2026-12-15T08:25:43Z): Tella https://www.tella.com/video/affans-video-aa7v8ebo (3:58) + "start the edit base style + creative". The raw-cut session started a child to build it: "Edit Affan's Tella video" `local_89f30302`. On his LIVE 36.133 s cut (V1 13 / V2 3 slots). Slot 1: Prince-listening cover 0-0.900 (only 0.90 s closed-mouth verified). Slots 2 + 3: Higgsfield (Havenhurst with a giraffe walking through; slot 3 real photo not confirmed, the one candidate is "Made with Google AI", not used). HELD for his credit yes. ~14:10 re-quote: the 35 was seedance_2_5 (server default, no reason), dropped; kling3_0 pro silent 7.5 per 5 s 9:16 clip, both slots = 15 credits; prompts in projects/mj-giraffe-money/BRIEF.md § 8 (slot 3 plays as the joke beat, never captioned as a real photo). The child waits on its parent f7bf78ab to release it; hub told the parent the go is verified in its own transcript. Marlon asked to preflight kling3_0 pro silent too. `*crowd laughs*` captions at ~24.4-26.7 and 30.6-31.7. Told: build in code, ABW12 read-only (it planned a new sequence in it), Exports only.
- **15 Dec ~14:00 PKT, gpu.lock starvation + Toy Stores go.** Toy Stores FULL EDIT go verified in `d4ea0e83-...jsonl` (origin human, 2026-12-15T07:48:10Z = 12:48 PKT): Tella https://www.tella.com/video/michael-jackson-video-editing-guide-3mke5gxn + "go full edit base style + creative" (the session had not reported it; the KIIS fix asetpts=N/SR/TB goes into this edit). It waited on gpu.lock from 13:22 while five holders won the 10-15 s polls (lock.sh has no FIFO). Cause: builds wrap CPU-only steps (OpenCV plates/overlays at GPU 0 %) in the lock and chain them with &&. Rule sent to all 8 builds (Toy Stores, Mackie, Speed, Marlon, Bubbles, Lucius, Dorka, Giraffe-Tella `local_89f30302`): gpu.lock only for Topaz / CUDA ASR / NVENC, one GPU step per hold, CPU steps outside it; start a heavy step only at 8 GB or more free commit (PowerShell FreeVirtualMemory), one heavy step per session. 13:55: free commit 11.4 GB, lock free. TO DO (hub): a FIFO ticket for gpu in lock.sh, written only when no job is running inside lock.sh (bash reads a running script live).
- **15 Dec 13:35 PKT, MJ S2 Bubbles FULL EDIT go (`local_416c0cc7`).** Verified in `fd021e7f-...jsonl` (origin human, 2026-12-15T08:35:50Z): Tella https://www.tella.com/video/video-editing-review-and-notes-btj176bs + "start the edit base stylle + creative". He re-cut our raw cut to 29.633 s (film hug lead-in gone, row-3 pauses cut, V2 slots). Notes: Prince LISTENING (KIIS) over the host question; Bubbles today over "My father's estate" (footage preferred, picture accepted); film row enhanced / better 4K copy, in the AW letterbox; the film's rat scene over "first pets were two rats" (cover the whole part); cut the "you know" into row 4; fade to black. Hub answers: YouTube is clear (pull footage first); a Bubbles STILL conflicts with SOP rule 3, his note is newer: still only if no footage, flagged first line; passed layers = E17b, E07, E05 (Colour Isolate/Photo Depth not passed, Memory Lens out); fork RDJ v2 no-clobber OK; ~4-6 % of the week.
- **15 Dec 13:45 PKT, gpu.lock + memory.** Speed full edit (`local_7d048f5d`) waits on gpu.lock, held since 13:22:35 by the Mackie full edit's CPU-only chain (`full/plates.py ... && full/overlays.py`, OpenCV, GPU 0 %). Mackie told: let it finish, CPU-only steps run WITHOUT gpu.lock from now on. Memory measured by the hub: 85.8 of 91.2 GB committed, 4.2 GB physical free. By group (private): Chrome 81 procs 18.7 GB, python 50 procs 12.8 GB (42 earshot MCP ~10.3 GB, ~0.25 each, not the 1.5 each Speed reported), claude 35 procs 11.7 GB, Premiere 10.1, ffmpeg 5.4, AME 2.7. Renders die with MemoryError near the limit. Freeing memory (Chrome tabs, archiving idle finished sessions) asked of Affan.
- **15 Dec 13:39 PKT, youtube.BLOCKED CLEARED by the hub** (now `youtube.BLOCKED.cleared-2026-12-15b`). Affan typed "Done, ran it". Checked: his PSReadLine history ends `yt-dlp -F CiRaFAUJomU` (file mtime 13:38:18 PKT); terminal tab 1 shows the full format list up to 1080p60 (player fa0822aa, not the 13:27 run's 6a2b8527), no bot page, no 429/403, only the known deno n-challenge warning. Tab 0 holds an OLDER probe (player b6fad11a). Told Marlon, Lucius, Mackie, Speed, Dorka: pulls allowed, one stream, stop at the first bot page. New session `local_89f30302` ("edit-affan-s-tella-video", started by giraffe-raw-build): no hub record; asked it for the Short, his go and its plan.
- **15 Dec 13:27 PKT, youtube.BLOCKED (REAL), written by Toy Stores (`local_e967f297`).** Hub read the raw yt-dlp output in that transcript (`d4ea0e83-...jsonl`, 08:27:11Z): "ERROR: [youtube] ycaBJlAJEjQ: Sign in to confirm you're not a bot" + the usual deno n-challenge warning. Not the "Confirm you are on the latest version" false positive. One paced pull, no retries. Toy Stores needs no YouTube (Prince's own footage). Told the five building sessions (Marlon, Lucius, Mackie, Speed, Dorka): no pulls, use disk, keep slots swappable, list ids. Marlon's walking/paparazzi footage is the likely casualty. Flag stays until Affan runs the probe himself (`yt-dlp -F CiRaFAUJomU` in his PowerShell, spaced a few hours) and the hub reads it. Dorka: no verified full-edit go on record; asked the session for it.
- **15 Dec ~13:20 PKT, Marlon FULL EDIT started on his Tella (`local_ca3cd800`).** Bare link, no typed go: https://www.tella.com/video/affans-video-bznv0biy (3:10). Hub read the Tella as the go on his own 00:28:42Z words in aw-mj14 ("...start the edit afterwards after I give you the actual creative direction videos for it"); the Tella ends "creative effort, editing on top of the base style". He re-cut our raw cut himself to 34.58 s (no word removed, 7 V2 slots). Direction: Paris 3.93-9.17 + Marlon 16.18-19.02 = Higgsfield slow motion, vintage 2000s, close to realistic; real footage of Michael walking / laughing while walking / paparazzi swarm (highest quality), then fade to black. **Higgsfield HELD for his credit OK** (3 clips Kling 3.0 9:16, 26.25 credits, ~53 with retries, balance 1057). ~13:35 CORRECTION from the build: there are NO doubled words (the readback outPoint over-reads ~0.233 s, the known pad; true span = in + (end - start)); no EAR CHECK. Building on his cut from the originals, forked from the RDJ v2 kit, ~4-6 % of the week; the two AI slots hold the speaker picture as a swappable layer. Review copy to Exports only.
- **15 Dec 12:41 PKT, Speed teacher FULL EDIT go (`local_7d048f5d`).** Verified in `2c543ded-...jsonl` (origin human, 2026-12-15T07:41:12Z): "go full edit bas style + creative effort editing" + Tella https://www.tella.com/video/affans-video-20w2cvw2. Build on HIS live cut (45.183 s, read-only 12:47; he dropped the chapel opener and the middle of row 13). Review copy to Exports only. Quoted ~4-5 % of the week. Hub sent his Tella framing word for word: zoomed + head-tracked by default (NOT letterbox, 103-110 s), speaker priority, stay on Speed at 133-143 / 215-225 s, faces down for captions, letterbox only at 233-237 s (both in frame), zoom in on the hug, fade to black at the end. Layers: Hidden Answer + Colour Isolate (not yet passed on a delivered Short). A 97.0 % share reported as is. **His rule, saved (memory `feedback-raw-build-no-head-tracking` + SESSION-START ground rules):** "don't head track stuff when I've not given you the full build prompt" (Tella ~190 s): raw cuts = framing only.
- **15 Dec ~12:50 PKT, style layers for Lucius (aw-style-upgrade `local_206ff0f9`, answer queued to the build).** No Memory Lens ("cheap AF", 7 Dec). Colour Isolate on "Deeply humiliating moment ... Big mistake" (drain on "Deeply", back on "Big mistake", his pauses kept): seen moving in the 5 Dec demo reel, NOT yet passed on a delivered Short (RDJ v2 review open). Passed picks: E17b light leak (no bands) on a cut into Gringotts/Snape, E07 photo-to-footage into the Gringotts/Daily Prophet overlay, E05 eye-line match cut Isaacs -> Felton. Engine risk: those picks run only on the Speed + MJ engine; the build either wires the calls into its engine (untested) or builds on Speed + MJ. Hub gate item 5 must name each one.
- **15 Dec 12:33 PKT, Lucius props FULL EDIT go (`local_64c36bb1`).** Verified in `3f6b1712-...jsonl` (origin human, 2026-12-15T07:33:16Z): "go full edit" + Tella https://www.tella.com/video/affans-video-hkv99hd2 (152 s). His notes, resolved by the build into projects/lucius-caught-stealing/REVIEW1.md: gold coins in the AW letterbox with the pile kept centred by position keyframes; "A friend came to visit me" keeps the puppy shots (a non-famous on-set visitor clip if one exists); face a little lower on the Isaacs shots (captions under the lips); the pauses around "Deeply humiliating moment ... Big mistake" stay; base style + creative effort from aw-style-upgrade. His own raw-cut edits kept (32.4 s, row 7 White Lotus deleted, "He was there for the day." restored, opener cover a 0.0001 s sliver = deleted). Hub answers: code-built .mov, ABW12 read-only, copies to outputs/Exports/Final Renders (Exports only if anything is open); guard line has no ruling: caption what the audio supports + EAR CHECK; queue on gpu.lock; no stray frame from the sliver; Isaacs share (88.2 % on the raw cut, higher now) reported as is, the hub raises it with him.
- **15 Dec PKT, Mackie FULL EDIT go (`local_e6d5f5f3`).** Affan typed in the hub chat: "forward This video the Anthony Mackie session whoever is whatever session is making that and tell it to start the build", with his Tella walkthrough https://www.tella.com/video/video-editing-and-sequence-walkthrough-a10y88bk. Forwarded to mackie-raw-build: read the walkthrough (transcript + frames, silent), write his notes into the job, build the full edit on a NEW sequence; no save/export, premiere.lock, 150 s idle, gate items in the report.
- **15 Dec ~08:05 PKT, MJ S2 Bubbles raw cut placed (`local_416c0cc7`).** Go verified: Affan typed in that session "Wait hold on why are you making the actual edit You're supposed to give me the raw build" (origin human, 2026-12-15T02:44:40Z). That lifted the film-gate stop: he wants the raw build in hand and picture problems listed for later. "Michael's Estate Still Feeds Bubbles - raw cut" in ABW12: 33.97 s, 11 V1/A1 pieces, 2 muted V2 covers, 18 markers, read-back 0 mismatches, -17.06 LUFS, sync film/KIIS/HOT 0.0 ms. Unsaved, not exported. Share: Hotboxin 43.6 %, KIIS 42.2 %, film 14.2 % (SOP 1 OK, 3 voices). Open for the full edit: the film copy fails the gate (watermark partly in frame, softer face); the crop to take the mark out is NOT applied, his call. Film lip sync inside that upload unsettled (~0.15 s vs the cinema recording); he watches "Bubbles" once. Details: projects/mj-bubbles-estate/RUN.md. Eight raw cuts now wait in ABW12.
- **15 Dec ~07:10 PKT, Toy Stores sync test (`local_e967f297`).** Picture offset 0 (median -0.3 ms over 285 frame changes). Sound 22.7 ms LATE (KIIS stray first audio pts). No swap: the cut is handed off, so a write needs his go, and both clip edges must move with the audio. It asks Affan: fix now or at the full edit. Hub view: at the full edit (below the noticeable line, and the full edit rebuilds the audio anyway).
- **15 Dec ~07:00 PKT, aw-mj14: J5 + money sequences in SEQUENCES-v3.md, WAITING on Affan.** J5 "Dad Said Jermaine Sang Better" (~59.5 s; Joe 2009 TV One hook + Tito VladTV + Berry Gordy END; Joe ≈ a third, compressed with the network bar burned in; 42 s version without Joe; "leading" unconfirmed; Tito clip 1.1M YT, IG unconfirmed). Money "$200,000 Checks At 12" (~59 s; Bashir billion hook, Quincy, Prince Neverland, Vegas shop; Bashir footage = SD UPSCALE, only ~29 s has a face on screen: HUB FLAG SOP rule 3 (HD on camera) at risk; no 'insanely rich' hook exists on camera). Nothing heard, nothing downloaded.
- **15 Dec ~06:45 PKT, MJ S3 "Michael Had Giraffe Money" RAW CUT placed (`local_f7bf78ab`, projects/mj-giraffe-money/).** 48.00 s, 7 clips, 15 markers, unsaved, his sequence + playhead restored. Rows: Prince KIIS ×2 → Eddie Murphy (Kimmel) → Steve Harvey END (swears bleeped). Share 46.1/28.1/25.7 % (SOP 1 PASS, 3 voices). Read-back clean, flash 0, -17 LUFS rows. KIIS stray audio pts (22.7 ms late with first_pts=0) → lab-notes; Toy Stores + Bubbles told to check. Raw cuts waiting on Affan: Mackie, Lucius props, Dorka, Speed, Toy Stores, Marlon, Giraffe.
- **15 Dec ~06:30 PKT, MJ S5 "Michael's Disguise Didn't Fool Marlon" RAW CUT placed (`local_ca3cd800`, projects/mj-disguise-marlon/).** 39.67 s, unsaved; Paris (happiest in disguise, Disneyland) → Marlon memorial rows 2-5. MEM 64.2 % / PAR 35.8 %. -17.17 LUFS. Marlon pauses >0.6 s closed to ~0.4 s, Paris's "Um" cut; CBS2 crawl from 34.28 s; no Topaz. Paris's first 14 s re-synced (one-frame picture lead fixed, swapped via changeMediaPath). Ear checks: 0.0, 2.98, 14.18, "store" 18.5, hall laughs 18.5 + 31.87, "way / of" 36.53. SYNC TRAP → lab-notes; hub asked Toy Stores build (KIIS 23.976, mezz method unrecorded, +60 ms mouth lead) to run a frame-offset test. Kits checked: Bubbles, Lucius already use PTS-X/TB; Giraffe trims after fps (safe).
- **15 Dec ~06:10 PKT, MJ S2 Bubbles STOPPED at the film gate (`local_416c0cc7`, projects/mj-bubbles-estate/).** Planned: host+Prince hook → FILM Michael "I want you to meet my new friend, Bubbles." → Hotboxin rows 2-3 → backpack END. None of three film copies passes: L82hbSXEaKQ burned "Spidey's film vault" watermark + soft face; UGJSfi5OQqE vertical fan edit with Spanish subs; 5D_yVFtrY5U cinema camera 720p. Options to Affan: A crop copy 1 tighter (logo rule, softer), B place the four interview rows now and add the film line later, C another copy. Nothing placed.
- **15 Dec ~06:00 PKT, aw-mj14 build status.** No build stopped on the false flag. Toy Stores + Marlon (S5) raw cuts done in ABW12, waiting for his direction. Giraffe (S3, `local_f7bf78ab`): clips in, waiting for an idle window to place (hub told it: Steve Harvey as one ≤2-min section 2:00-3:37, not the whole 3:37). Bubbles (S2, `local_416c0cc7`) carrying on. Money Short not approved, no build. Raw cuts waiting on Affan: Mackie, Lucius props, Dorka, Speed, Toy Stores, Marlon.
- **15 Dec 05:48 PKT, youtube.BLOCKED CLEARED (false positive).** Written 05:46:39 by mj-bubbles-estate (`local_416c0cc7`): its grep matched yt-dlp's "Confirm you are on the latest version" line. Hub read its -F log (47 rows to 1080p, no bot page/429/403) and cleared it → youtube.BLOCKED.cleared-2026-12-15. Told mj-bubbles-estate and aw-mj14. Lesson → lab-notes 2026-12-15.
- **15 Dec ~05:50 PKT, MJ S4 "Michael Shut Down Toy Stores" RAW CUT placed.** Affan's go verified in aw-mj14 (a881fe54, origin human, 2026-12-15T00:28:42Z): "S3 looks good S3 can be built ... S4 can also be built S5 can also be built ... start the build of them inside of Premiere Pro" (S2 with the movie scene where Bubbles is named; S8 not built; wants a new Jackson 5 lead-singer sequence and a reworked wealth Short). Build session `local_e967f297-2835-4d56-b867-883575bc73dc`, job projects/mj-shut-down-toy-stores/. 47.05 s, 10 clips, unsaved, his active sequence + playhead restored. Source share 100 % (one sitting; told and approved). -16.85 LUFS, peak -1.80. Row 1 picture is the host for 4.1 s, label slot at 4.13 s. EAR CHECK "Heal" (row 5). Optional trim marker 8.17-10.27 s → 44.95 s. STILL OPEN: Instagram proof for the toy-store story was never searched (disclosed in the pitch). Raw cuts waiting: Mackie, Lucius props, Dorka, Speed, Toy Stores.
- **15 Dec PKT, aw-mj14: 7 final sequences in SEQUENCES-v2.md, WAITING on Affan.** S2 Bubbles (~30 s, KIIS+Hotboxin on disk; orders A/B, optional Jaafar 720p), S3 giraffe money (~49 s; Prince + Eddie Murphy Kimmel 720p + Steve Harvey 1080p, swears bleeped; needs downloads), S4 toy stores (47.7 s, one take), S5, S6, S8, and a new money Short (needs downloads). 3 fresh reads + 2 advisor checks. OPEN GAPS: nothing heard (KIIS/Paris times ±1 s), nothing downloaded, Instagram not searched for the toy-store, disguise, 'I love you' and oatmeal stories: that IG check runs before any of those is built. Chris Tucker's giraffe-window story: Netflix only, every YouTube copy fails HD. He picks which go to raw build and OKs the S3/money downloads.
- **15 Dec ~03:20 PKT, Speed teacher RAW CUT report in (speed-teacher-build).** "Her Worst Student Got Famous - raw cut", 53.03 s, unsaved, nothing exported. 13 rows as approved (RUN.md has the table). Source share A 97.0 % (classroom 89.5 + chapel 7.5) / ad 3.0 %: over SOP 1's 80 % line, which the pitch named first and he approved knowing. LUFS -17.10, peak -1.80; speaker-change fades at 5.6/15.0/38.4 s. Ear checks: row 1 "notebook" (machine: "a note"), row 11 "Darren" (machine: "Aaron"), row 12 "That's crazy" (machine: "also"), row 13's doubled "See?", row 8's 0.3 s drum swell. Raw is softer than the Prince panels; the finish-pass tests read about level. No minors. Tool lessons → lab-notes 2026-12-15.
- **15 Dec ~03:00 PKT, Speed teacher RAW CUT placed.** "Her Worst Student Got Famous - raw cut" in ABW12 (the Auto-Save copy on E:), 53.0 s, unsaved; his Sequence 03 + playhead restored. Pending in speed-teacher-build: per-speaker levels on the two-speaker rows (Speed much louder than the teacher), applied after 150 s idle and never while he has the sequence open; full report (word for word, row 11 name first) after that. Four raw cuts now wait on his review: Mackie, Lucius props, Dorka, Speed.
- **15 Dec ~02:35 PKT, aw-mj14: 11 MJ sequences + HD verdict in.** Affan asked there (origin human, 21:02:30Z): "give me the text sequences and read which have proper high res videos". research/aw-mj-2026-12-14/SEQUENCES.md: S1 Candy Machine (Kimmel 720p, not on disk, needs his download OK), S2 Chimp (KIIS+Hotboxin), S3 Giraffe (weakest), S4 Toy Stores (KIIS only), S5 Marlon disguise (CBS banner/crawl), S6 'I Love You' tape (Zane Lowe only), S7-S11 (washer, 'let him sing', allowance, Tyson, Brando). Janet: no sequence (soft upscale). Only 4 of 11 use two videos (SOP rule 1), each with a caveat. No line heard yet (machine transcripts), nothing downloaded. Waiting on his pick.
- **15 Dec ~02:08 PKT, Speed teacher Short: Affan's GO, raw-cut build started.** His words in aw-speed14 (session 6e3d35c8, origin human, 2026-12-14T21:03:12Z): "ok go ahead and build it". 13 rows as pitched, recommended choices ("Super Bowl" cut, row 11 kept, Suni Lee's sound kept). Build: speed-teacher-build `local_7d048f5d-f8c6-4874-a73b-e9ab1cd475aa` (Sonnet, xhigh), brief projects/speed-teacher-worst-student/BUILD-BRIEF.md; pulls two sections of KCOIJjpLk1M + the 61 s ad a8XX_3cDfck via pace.sh, sharpness check before Premiere, "Her Worst Student Got Famous - raw cut" in ABW12, no save/export. Upload slot: main-niche-adjacent, goes before the Mackie and Dorka tests (SOP rule 5). Raw cuts now waiting/coming: Mackie, Lucius props, Dorka, Speed.
- **14 Dec ~20:40 PKT, aw-mj14: 13 MJ family stories** (`research/aw-mj-2026-12-14/STORIES-FINAL.md`, on Affan's ask in that session: 10-15 stories from every child and sibling, no format kills). All frame-checked, none heard. Top by outside proof: (1) Jaafar candy machine (Kimmel 720p; copies 30.9M / 8.15M / 7.47M; IG 59.3k) (2) Prince: Bubbles still alive (KIIS 1080p; Bubbles Shorts 11.65M / 6.79M) (3) Prince: family giraffe was real (4) Prince: toy stores shut (5) Marlon saw through the disguise (CBS 2009, banner + crawl) (6) Paris "I love you, Paris" home video. #7-#13 no outside proof (Jermaine washing machine, Joe candy, Janet homeless, Prince Tyson pigeons, Brando godfather, Paris disguise, Jermaine oatmeal boxes). The ghost story is killed (audio only).
- **14 Dec ~20:30 PKT, Dorka RAW CUT placed** (`local_5d021d2d`, per aw-dog14's read-back check): "Dorka last Pup Cup - raw cut" in ABW12, 53.5 s, unsaved; 16 clips + 7 muted cutaways + 7 markers; end text "Dorka passed away on December 11, 2026 💔" on V3 from 51.0 s. Flags: his burned-in title "Saying goodbye to my soul dog" over the hook (~5 s); "we/I love you so much" by ear; The Dodo rows soft (up to 2.2x); soft music bed under The Dodo narration kept; shares 64/23/13 %; optional 1.1 s pause in "for the … last hour". Three raw cuts now wait on his review: Mackie, Lucius props, Dorka.
- **14 Dec ~20:20 PKT, Lucius props RAW CUT report** (`local_64c36bb1`): "Lucius Malfoy Got Caught Stealing - raw cut" in ABW12, 36.28 s, read-back PASS, unsaved; 11 V1/A1 clips, 4 V2 film cutaways, 31 markers; his active sequence and playhead restored. Ear checks: the guard's greeting ("All right, Jase"), "Well" (row 4), "a/the Daily Prophet" (row 5), Felton's "they'll/it'll"; 10 tight cut edges (no real pause). Isaacs 88.2 %. Lab notes logged. Waiting on his review.
- **14 Dec ~20:15 PKT, Lucius props: IG re-run + raw cut placed** (per aw-hp14, reading the build's RUN.md; the build's own report still to come): Isaacs's Daily Prophet / gate story and Rickman's coins are NOT on Instagram (real zeros, signed in). Nearest on-topic: @collider `DU_mxpejXL0` Radcliffe props 34.4k likes. YouTube on-topic: Radcliffe props 7.9M, Isaacs Malfoy-look 18.3M. Prediction stays 15 %. Raw cut in ABW12, 36.28 s, read-back PASS, unsaved.
- **14 Dec ~20:00 PKT, Mackie RAW CUT placed** (`local_e6d5f5f3`): "Mackie Thought Marvel DROPPED Him - raw cut" in ABW12, 41.33 s, NOT saved; Hook B rows 1-8 as approved. Changes from brief: row 4 film shot = Sam holding the shield from 16.30 s (the wide handover loses the shield in 9:16); that shot repeats at 30.62; Doomsday two-shot sits 0.7 s under "black dude" (Marvel clip fades up to 49.33, cuts 50.05); row 1 face small for 2.7 s, row 3 wide with Fallon; IMDb picture delayed 0.1 s to its sound. Ear checks at 0:00, 0:03.7-3.8, 0:16 ("he goes, he hands him" mumbled), 0:20.8, 0:23.2, 0:12.9/23.4/27.9/30.5. Title still his. Waiting on his review. IG re-run (aw-doom14, read-only, no sign-in action): shield phrasings return nothing (real, control search had 24 tiles); proof = @fallontonight `B4dtHMNAyRj` (2019, Evans's telling) 74.5k likes / 609 comments.
- **14 Dec ~19:34 PKT, Instagram back up** (Affan: he was logged out of Instagram in Chrome for a few minutes; no flag was set). All five research sessions told: re-run once any IG search that came back empty or hit a login page in that window, add IG virality proof, pace.sh bare, log in IG-SEARCH-LOG. aw-hp14's props searches with 0 results are the likely casualties. Builds running: Mackie Hook B raw cut `local_e6d5f5f3-0fde-41e2-9e93-996997d5ebb0` (Affan in aw-doom14, verified origin human 13:42:51Z: "Go with Hook B, build the Mackie raw cut"), Dorka raw cut `local_5d021d2d-e155-4890-b5d1-099f3e8aa1ea` (aw-dog14; Affan verified 13:57:24Z: "build it in premire", plus 13:44:31Z: end text or a clip saying Dorka passed away 11 Dec 2026), Lucius props raw cut `local_64c36bb1-b315-49b4-b7cd-4d2b2ee7e3ae`. aw-mj14 is gathering a 10-15 story MJ family list on his ask.
- **14 Dec ~19:10 PKT (13:56Z), HP: Affan's GO on the Isaacs stolen-props Short, given in aw-hp14** (verified origin human in `c4788420-...jsonl`): he called the Lucius/Draco father-son sequence weak ("the idea is good but the sequence is not"), asked "show me text for the props one", then "Just make sure it's as powerful as possible when it comes to the sequence like it's most entertaining most hooking as possible if it is build it". aw-hp14 strengthened v8 → v9 (~35 s, opens on "Everyone knows. Give me the Daily Prophet back."; Rickman coins → barcodes; the Daily Prophet caught at the gate; "Big mistake"; White Lotus; Felton; new Neville) and started the RAW CUT build `lucius-props-raw-build` `local_64c36bb1-b315-49b4-b7cd-4d2b2ee7e3ae` (Sonnet). Job `projects/lucius-caught-stealing/`. Title lean "Lucius Malfoy Got Caught Stealing". 15 %. Not heard yet. This supersedes the props v8 "no answer yet" line and the Lucius/Draco pitch. Hub does not start a second build.
- **14 Dec ~19:30 PKT, aw-hp14 PITCH in** (`research/aw-hp-2026-12-14/BRIEF.md`): "Lucius Became Draco's Real Dad 🥹", ~41 s: Felton + Isaacs cane story (Return to Hogwarts official cut `u_ZVBJNWuGo`) joined to Felton's Broadway carpet (`V6bzzmTIg3I`, "Jason Isaacs was 38 when he adopted me on screen… I'm 38 adopting Aidan on Broadway… best on and off-screen dad"). 15 %, centre 120K. Proof: cane Short 2,251,413; 'adopted at 38' Short 1,128,632; IG cane reel 512k likes; IG Broadway 1.7m likes. Risks: rows 1-3 follow the dns arc; burned captions + score in the official cut; Felton-led Shorts weak; not the same week as props v8. Choices: version A/A-long/B/A-tight, ending, source. Needs 2 downloads (now possible: block cleared). Not max effort: nothing heard.
- **14 Dec ~19:10 PKT, youtube.BLOCKED CLEARED** (now `youtube.BLOCKED.cleared-2026-12-14`): Affan ran `yt-dlp -F CiRaFAUJomU` in his own PowerShell (Terminal tab 0) and said "Done, ran it"; formats listed normally to 1080p60, no bot page/429; deno n-challenge warning still there (HLS only). He also started `npm install -g @anthropic-ai/claude-code` for the claude-mem fix.
- **14 Dec ~19:10 PKT, aw-mj14 v2:** Prince forest story now opens on "My dad just took off running and left me" (row 1, repeated in the end row 7 with "I just started taking off running"), ~43 s. Still blocked on a clean HD copy of the 2021 clip.
- **14 Dec ~19:10 PKT, aw-dog14 PITCH in** (`research/aw-dog-2026-12-14/BRIEF.md`): "Bomb Dog's Last Pup Cup 💔", ~51 s, 8 rows, one speaker (Dorka's handler): his last-day video `pw8AGnc1ulk` (60 %) + The Dodo 2021 film `6AxeLmhfDK0` (6,085,319; "nobody else wanted her… best nose") + his Sep 2025 vet video `xfP-gNw7i48`. Death never said aloud (only his caption). Prediction ~20K, 4 % for 500K+. Risks: SOP rule 5 fails (test on his word), The Dodo rows may claim / have music / burned subtitles, real grief from 1 day ago (@dorka_bel credit on screen by default).
- **14 Dec ~18:40 PKT, Affan: "how do i clear these blocks"** The hub's one spaced YouTube probe (`yt-dlp -F CiRaFAUJomU`, ~38 h after the 429) was REFUSED again by the auto-mode check; not retried or routed around. Way to clear: Affan runs that one probe in his own PowerShell and says done; the hub reads the result and renames the flag. claude-mem: the `claude` CLI is not installed on this PC, so it has no login to read; Affan's own fix (install the CLI, log in or setup-token).
- **14 Dec ~20:00 PKT, aw-speed14 PITCH in** (`research/aw-speed-2026-12-14/BRIEF.md`): "Her Worst Student Got Famous 😭", 52.55 s, 13 rows: Speed's hometown stream `KCOIJjpLk1M` (his Spanish teacher Ms. O'Connor: the Dick's ad with Brady on a goat, "I know that kid", her son) + the Dick's ad `a8XX_3cDfck`. Locked 90K at 7 days, 12 % for 500K+. Proof: chapel line 7,254,280 (`BQQ9QVo-xAM`), teacher scene 1,760,724. Weak: stream = 97.5 % of dialogue (SOP 1); quality open until YouTube unblocks. Choices C1-C3 sent to Affan. Max effort stated.
- **14 Dec ~19:30 PKT, aw-mj14 PITCH in** (`research/aw-mj-2026-12-14/BRIEF.md`, ANALYSIS.md): NO PICK clears SOP. Best story = Prince's paranormal night in Ireland (dad took off running and left him), "Michael Jackson LEFT His Son 🤣", ~38-41 s, p 25 %, centre ~200K; proof: re-upload `lTuKbERQMIE` 536,363, IG `DWzghMkj7vP` 12.4k likes. BLOCKED on SOP rule 3: the source (iHeart "Paranormalish", JoJo Wright, 28 Oct 2021) is audio-only; the ~1 min studio video exists only as low-res re-uploads with burned text. Unlock = JoJo/KIIS original clip. KIIS span 1410-1418 sits in PARIS-CLAIMS (C6 benched): hub can release. Runner-up Janet DONKEY. Big Boy lead CLOSED (re-upload). Analysis: winners are child-told stories where Michael DOES something; outside top 30 days = Michael himself on archive. Search cap 10/10 used. Sent to Affan.
- **14 Dec ~19:00 PKT, aw-doom14 PITCH in** (`research/aw-doom-2026-12-14/BRIEF.md`): no pick at 500K; lead = the Mackie sequence (all on disk), Hook A 45.5 s as 11 Dec, or Hook B 42.5 s (opens on Mackie "they're getting rid of me", row 2 dropped; cold read 8/10 vs 6/10). Title "Mackie Thought Marvel DROPPED Him 🥹", 5 %, locked 12K at 7 days. Runner-up Kai x RDJ "RDJ ENDED Kai Cenat's Stream" (DaPlug 7.3M, @pubity 329k likes; needs YouTube pulls; BH4VYA 940K may have the same join). SOP rule 5 (tests 3 in 7) flagged by the session; Affan asked for one Doomsday Short today in his own words. Not max effort: not listened, HeroSnips 2.63M unread. Sent to Affan.
- **14 Dec ~17:40 PKT, Affan: Paris moonwalk UPLOADED; deploy 5 research sessions, one per idea** (usage reset to 0 % at 07:00). His ideas: (1) one Doomsday Short (the unmade Mackie sequence or a stronger angle); (2) one MJ Short, after analysing which MJ Shorts go viral now (Paris/Prince telling stories; test the siblings); (3) a test Short from his IG reel `https://www.instagram.com/reel/Dg21uBcxY9d/` (a man's content with his dog, the dog's last day); (4) the same story format on IShowSpeed; (5) Harry Potter. API labels aw-doom14 / aw-mj14 / aw-dog14 / aw-speed14 / aw-hp14, cap 10 each. YouTube still BLOCKED (since 13 Dec 04:20): research only, downloads wait for the hub to clear it. Each ends with a word-for-word pitch to the hub; no build before his OK. Sessions: aw-doom14 `local_d251f95b-f82f-44ce-b7c7-e6a569e6b2c8`, aw-mj14 `local_6f3d161e-aba7-4fc3-835b-0418c29a458d`, aw-dog14 `local_874447ce-9683-4a5b-84d6-e5446f3534a1`, aw-speed14 `local_c843e7e0-c457-4785-b677-2c3266e146df`, aw-hp14 `local_31952dd0-9c92-4b1d-8d15-bbc27e7aabb7` (all Opus, shared checkout, research only).
- **14 Dec ~02:40 PKT, Paris moonwalk FULL EDIT delivered + HUB GATE (item by item, against the file):** `projects/mj-daughter-refused-moonwalk/outputs/Michael Jackson's Daughter Refused.mov`, 25.717 s, 1080x1920 60 fps h264 + pcm_s24le. 1 PASS (hub saw Topaz look, grade, CapCut captions, eased push-ins, 2 SUBSCRIBE at 8.30/16.65, no letterbox so no glow bars; build's soft-frame scan ≥0.79). 2 PASS per build (`full/sync_table.md`: voice worst 0.3 ms, captions none over 0.1 s both ways). 3 all 8 Tella rows (row 5 colour-return = build's call). 4 PASS hub-measured: sha256 1813d79c63647137e31c at all 3 paths, -14.0 LUFS / -1.6 dBFS; hub YAVG scan: no stray frame, two purple transitions dip to YAVG ~21 for ~0.17 s (4.30 and 19.48) = designed dips, flagged to him; hub sheet `proof/hub_sheet.jpg`. 5 named: 0.8x moonwalk slow-mo, colour snap + shake, house transitions. 6 PASS (CHD 56.3 % / JP 43.7 %; one voice = note). Flags to him: "FRONT ROW" caption crosses Michael's face on the Motown close-up (~3 s); Motown is 1080p not 4K; nobody listened. Gate notes: side-session-notes `aw-paris-moonwalk-full-gate.md`.
- **14 Dec ~01:00 PKT, Paris moonwalk FULL EDIT go** (Affan, hub: "full edit this is the tella video start the session https://www.tella.com/video/affans-video-ekmz0y44"; his answer to the hub's MJ pick before the reset). Build `local_63deb0f2-12b7-4ac7-a538-53d4084cee91` (paris-moonwalk-full, Sonnet, shared checkout) on `projects/mj-daughter-refused-moonwalk/`; Thriller precedent; house kit required; it self-runs gate items 1-6, then the hub re-checks against the file. Usage 98 %, reset 07:00 PKT.
- **14 Dec ~00:30 PKT, Studio read from Affan's screenshot** (logged in RESULTS.md): Thriller "Scared The Sh*t Out Of His Kids" 193,128 on day 1; Swore 720,971 (WINNER); Radcliffe 127,592; RDJ Doom 37,219; Draco 51,385; Neverland 1,286,341 with a "Potential limitation" notice. MJ = 3 of the last 6, all ahead of the Marvel/HP ones. His words: "michael jackson still pops off on my channel thats why we can never doubt it".
- **13 Dec ~06:30 PKT, Joshua FULL EDIT built** in ABW12 (unsaved, unexported; he exports): "Anthony Joshua near and dear - full edit", 35.3 s, from HIS edited raw cut (raw cut untouched). Has: hook push-in + eye zoom + flash into news, Sky lower third, HQ X exit footage, wreck still letterboxed (soft, small source), BBC photo of AJ between Latz + Sina → B&W on "killed" (his pool pick showed only AJ + Latz), table tennis, hand-raise, captions, grade, Topaz, head lock, SFX, 2 subscribe prompts at 23.2 / 29.1 s (moved off the scream and "killed"; asked him). No music. Roberto still out (YouTube BLOCKED). **Hub gate NOT run**: no export to check, nobody watched at speed or listened. Gate items 1-6 on his export, if budget allows after the Monday reset.
- **13 Dec ~05:45 PKT, Joshua full-edit go** (Affan's Tella review to aw-aj-crash: "start the build"; budget "we are at 97% usage ... I need the whole video to be completely made within this percentile"). Notes in `projects/aj-near-and-dear/REVIEW1.md`. He KEPT the table tennis. His overrides (his call, logged): a still of Latz + Sina together, keyframed to 0 saturation on "killed"; a still of the crushed SUV over "crumpled SUV" (no person in the wreck, no bodies, no blood still holds). Wants the HQ X/Twitter upload of the exit footage. Full edit running in `local_69e5c39d-...` (Sonnet, lean, stop cleanly if over budget). YouTube still BLOCKED → Roberto skipped. Hub gate items 1-6 owed on delivery.
- **13 Dec ~05:20 PKT, Joshua raw cut PLACED** in ABW12 (unsaved, he saves): "Anthony Joshua near and dear - raw cut", 44.1 s, his sequence + playhead untouched. Roberto line = marker at 20.7 s until YouTube unblocks. Table-tennis (Latz alive) + Fury hand-raise each own V2 clip (Netflix sound muted). Cuts moved ≤0.3 s for whole words; AJ voice boosted to match news. Not done: no listen, footage check at smaller frames than planned, labels = markers. Watch: opening head-drop smile can read as a laugh with sound off. Waiting: his review + keep/drop table-tennis.
- **13 Dec ~04:50 PKT, Joshua BUILD go from Affan** (verified in `174985b4-...jsonl`: "Yes add it and build the raw cut in Premiere ... I just want the best most painful most emotional sequence possible for this"). It takes the off-pillar test slot. v2 sequence ~43-46 s in `research/aw-aj-crash-2026-12-13/BRIEF.md` (adds ITV VO lines, the table-tennis cutaway of Latz alive ON as a one-click V2, the Netflix hand-raise; Sky friend Roberto row NOT on disk). Raw-cut build `local_69e5c39d-3c66-4118-8679-897f917bf13a` (Sonnet) → `projects/aj-near-and-dear/`, sequence "Anthony Joshua near and dear - raw cut". **YouTube BLOCKED 04:20** by aw-aj-crash: HTTP 429 on a yt-dlp `--write-auto-subs` caption fetch, which the download rules forbid (no captions/timedtext). Hub probe was refused earlier by the permission check, so the flag stays until a probe is allowed; the Roberto row waits. Budget: research went to 3 advisor calls and 6 section pulls.
- **13 Dec ~04:30 PKT, Anthony Joshua crash PITCH in** (aw-aj-crash, lean, NOT max effort: no cold read, IG = his reel only, 1 of 5 presser uploads, news lines from YT captions). `research/aw-aj-crash-2026-12-13/BRIEF.md` + FACTS.md. 9 rows ~39 s: BBC Sport presser `kK0FrUc4_dI` 05:03-05:55 + Sky News `No10vBkqgP8` + BBC News `aWurpkStdhI` + exit footage ITV `aAYToGrpw1U`. Title "Joshua Won Without His Brothers 💔". Session's chance 7 % p(500K+). Facts: 29 Dec 2025 Lagos-Ibadan Expressway; Sina Ghami + Latif 'Latz' Ayodele, both 36, killed; 'decapitated' in no outlet → out. Sent to Affan for OK + 4 choices (table-tennis cutaway, scream frames, face cutaway, ending echo). Rule 5 (off-niche) = his own test ask, not re-asked.
- **13 Dec ~03:47 PKT, Thriller LOCKED by Affan** (verified in `b4b64bd6-...jsonl`: "stop rendering btw its locked" + "give me a description as well"). Upload file `projects/mj-terrified-his-kids/outputs/Michael Jackson TERRIFIED His Kids v3.mov` (211,892,633 B, sha256 f29addc22b480846..., same in X: Exports and E: Final Renders; hub re-hashed outputs/). His title: "Michael Jackson Scared The Sh*t Out Of His Kids"; description in TITLE-AND-TAGS.md. Hub gate on v3 (build report, hashes checked): 1 PARTIAL (marquee pan linear, no ease-out; Topaz Chronos soft in-between frames in the monster shot and a few in the wolf), 2 PASS (56 captions, worst 0.141/0.107 s), 3 PASS, 4 PASS (-14.1 LUFS / -1.6 dBFS), 5 named (shake, howl, heartbeat, groove drop ours), 6 PASS (top source 49.4 %). He locked it knowing; no change. Plain-named file = v1, v2 kept. Log upload + day-7 in RESULTS.md when he posts.
- **13 Dec ~04:05 PKT, Kai x Avengers moments list DONE** (`research/aw-kai-doom-2026-12-13/MOMENTS.md`, `transcript.txt` 1,180 lines with times, `dl/end.webm` = stream 2:41:54-2:43:54 AV1 1080p60, `frames/`). RDJ is in the room 2:41:44-2:43:54 (~2:10, not 60 s); the click itself is OFF camera (desk out of frame), last frame = live picture cut mid-shout, 398,825 watching (hub looked at `frames/last.png`). Setups found: Kai's old clip "one day we could have the Avengers on stream" at 37:38-37:50; cast "I don't have internet... I'm old and totally out of it" 2:09:40. Only on-camera reactor on YouTube: ImDontai `RYopM0lkSvI` (56,163), ending at 1:16:16-1:17:46 of his video; Danifrvr watch party ~2:00:13. Searches 8/8 used today. Speakers for M6/M8/M9/M12/M14 are guesses; nobody listened. Sent to Affan as a moments list, not a pitch; no sequence until he picks.
- **13 Dec ~03:45 PKT, Affan: Anthony Joshua crash Short (out-of-niche test)** from IG share `https://www.instagram.com/share/_zvwOkdy8`: his shape = AJ's first frame from the source interview → he tears up → flashback (news reports, footage of him leaving the vehicle) → back to AJ concluding. He flagged 4 % usage left. Lean research session `local_7c1954b6-3f11-499b-9df6-9f800094e37d` (aw-aj-crash, Opus, shared checkout) → `research/aw-aj-crash-2026-12-13/`; API label `aw-aj-crash` cap 6; 2 advisor calls max; no build before his OK. Hub lines in its brief: his "decapitated" memory is not a fact until a named outlet says it; no footage of victims, bodies or injuries.
- **13 Dec ~03:10 PKT, Affan: Kai Cenat x Avengers: Doomsday cast stream** (`EvQsm3loY4I`, 2:43:54, 6,610,696 views). His ask: the funniest clip-able moments, plus a streamer-reaction Short on RDJ arriving for ~60 s and ending the stream by pressing buttons; "watch it also". Hub folder `research/aw-kai-doom-2026-12-13/` (README = his ask + 15 candidate moments M1-M15). API label `aw-kai-doom` cap 8 (3 searches used 03:20). One Sonnet helper agent (in-hub, not a session) is time-stamping the moments from the transcript panel, pulling the last 2 min of the stream, and hunting reactions → `MOMENTS.md`, `transcript.txt`, `dl/end.*`. Already clipped by others: RDJ-ending Shorts 386,904 / 212,462 / 153,122 within hours (`api/v1.json`). Still owed after it: SOP rules 1-2 source column, frame sheets of the top 3, then the list to Affan (a moments list, not a pitch). **Thriller v3 hub gate (items 1-6, by name, against the file) is still owed when its build session reports.**
- **11 Dec ~18:15 PKT, two Rons FINAL from the lane** (cold read + advisor done). New against it: can still feel like two bits joined (letter v email, clips ~a month apart, nobody says it's the same message); the reporter asks both questions off camera, so SOP rule 3 needs AFFAN's own ruling; post 3+ days after Radcliffe (`Kmtzh55IipA`, public 16:00 PKT 11 Dec, 4,293 at 2 h).
  - **Hub now recommends:** build Paris + Books first; third slot = HP stolen props (old cast took them, new cast would) if the new Draco answers on camera. Lane told to finish it tonight, cap ~1 %.
- **11 Dec, two Rons VERDICT v7 written** (`research/aw-hp-series-2026-12-10/VERDICT.md`, 23.0 s, 15 %). Beat 6 changed after the text went to Affan: new Ron "Yeah!", the other two kids "Absolutely." Beats 1-5 as sent. Lane title: "The Letter Ron Couldn't Remember 🥹".
  - Pubity usable: crop the top 844x1500 and enlarge 1.28x, its captions start at y1570 (`proof/r3/layout.png`). No clean widescreen copy found. Loud event music and crowd under Grint: Affan's ear check before the full edit (`proof/r2/wav/pubity_dfn12.wav`).
  - Main risk: beats 4 and 6 already sit together in ET's 1,182,309-view Short. Cold read + final advisor still running.
- **11 Dec ~18:00 PKT, channels lane PAUSED on the hub's hold** (6 of 36 pulls used; hub removes `channels/work/STOP` to resume). Done: `channels/FLAIRSHOW.md`, `channels/BOLT-MJ-PAIR.md`, `channels/DRACO-PAIR.md`.
  - FlairShow roasts 21/29, Randy 10/12; but five other channels passed 2M with it, Rap Vision's last two ~120K, AW dropped it 17 Nov as "seen it". Source show and song unconfirmed. Forwarded to aw-next-three: slot 1 only counts with something new in it.
  - Bolt's MJ skin Short 3,433,215 v ours 127,780, same story, real footage: Bolt asks the question at 11 s and answers at 35-48 s; ours answered at 7 s. One pair, a lead.
- **11 Dec ~17:00 PKT, STUDY LANE 1 OF 3 DONE: tutorials** (`research/aw-viral-study-2026-12-11/tutorials/TUTORIALS.md`, 14 talks read in full, 20 claims tested). Hub recomputed our month counts, the two-post-day counts and Bolt's Oct/Nov + 3-a-day counts. Evidence only.
  - Main points: repeat the KIND with a new event; posting more helps only when the kind already hits; stay rate can't be separated from subject on our data; Bolt is the only checkable channel close to ours.
  - Gaps: no late-2026 talk by a celebrity-clip channel; Sbiti, Seenath and Danilov unchecked; two talks unread.
- **11 Dec, aw-doom-cast CLOSED, Stewart PARKED** (its report). Three versions on file in `research/aw-doom-cast-2026-12-10/`: `VERDICT.md` (latest: Pugh, Joe Russo, Ian McKellen, 31.3 s), `VERDICT-v2-feige.md` (40.0 s), `VERDICT-v1-hemsworth.md` (the one Affan saw).
  - If the 14 Dec LA premiere reopens it, start from the McKellen version (ET's Instagram reel of his line: 65.2K likes, 2,913 shares, per the lane). Open on it: soft music under his voice, no human ear on any line, no final advisor call. p 5 %.
  - Pugh's line has a "you know" that the version Affan saw left out; fixed in all three files.
- **11 Dec ~16:20 PKT, VIRAL STUDY started on his words** ("definitely break it down see what we can replicate again and again ... same goes for all the winners ... look at other shorts channels ... Watch all the tutorial videos things like that everything"). EVIDENCE ONLY, no lane writes a rule; he decides after the hub puts the three reports together.
  - Folder `research/aw-viral-study-2026-12-11/` (`BRIEF-COMMON.md`; 50-upload view snapshot of 15:50 PKT). Three fresh Opus lanes, API labels = names: `aw-study-winners` (our 2026 hits beside matched losers, masters on disk, Neverland first), `aw-study-channels` (other channels WATCHED, the hole in the Theory Book), `aw-study-tutorials` (first-hand tutorials).
  - Cost cap ~2 % each (~6 %); the week was at 84 % at the start, reset Mon 14 Dec 07:00 PKT. Old study sessions not reused: their contexts sit at 240-315K.
  - STARTED: aw-study-winners `local_d477f12e-0c5a-45af-a2ba-8fdc71546955`, aw-study-channels `local_7df14e92-7647-48cf-ac00-cbe82b777b75`, aw-study-tutorials `local_1ac7669b-1495-4c9e-b5d3-5a95beac9258`. Pull caps 16 / 36 / 6.
  - **Paris moonwalk, corrected read of the Call Her Daddy worry:** Neverland (his own sequence, climbing) opens on Call Her Daddy, host included (`projects/neverland-wasnt-for-us/BRIEF.md`), so the show itself is not a problem for him. Asked once more with that fact.
  - His goal in his words: 3 a day, 500K each, "$300 a day ... $10,000 a month". At our measured $0.19 per 1,000 (Theory Book, 12 Shorts) 1.5M views a day is about $285 a day, about $8,550 a month.
  - Sent to Affan, sequence first.
- **Next:** each report gets the hub gate (the SOP, max effort, verified words), then goes to Affan as "beat Gemini" or "failed to beat Gemini".


## ▶ 9 Dec (hub, ~03:25 PKT): SOP ADOPTED; the in-flight Shorts checked against it
- **His paste (this hub chat, 9 Dec, no words of his own around it):** "@AbundanceWisdom — Mandatory Shorts Production Rules
  (Dec 2026 SOP)", 7 rules. Saved verbatim in `SOP.md` with the hub's reading of each rule and the older rulings it touches.
- **Written:** `SOP.md`; `source_share.py` (A1 seconds per media file, the rule 1 measure); PITCH-CHECKLIST (SOP section ahead of
  the Instagram filter, rule 7 format in § 6); SESSION-START (rules 1, 3, 4, 6 for builds); README § 11 pointer (no still
  ending); gate item 6 above; descriptions in `projects/gambon-felton-ferrari/TITLE-AND-TAGS.md` and
  `projects/neverland-wasnt-for-us/TITLE-AND-TAGS.md`; memory `feedback-aw-shorts-sop` (+ pointer lines in the Paris and
  criteria memories).
- **Rule 1, measured from the readbacks (A1 dialogue seconds):**
  - **Gambon × Felton** (final, his re-cut 48.650 s): Felton, Happy Sad Confused `4Jbm-PimVL0` (gff_A120 + gff_A228 +
    gff_r5split) 37.217 s = **76.5 %**; Radcliffe, GQ `J4TfbOV7pLE` 5.933 s = 12.2 %; Gambon, The Jonathan Ross Show
    `dDGyEsj4vls` 5.500 s = 11.3 %. **PASS**, 3 people on camera, 3.5 points under the line. Rule 6 PASS: opens on "DO YOU
    HAVE ANY IDEA" at 0.000, ends on Gambon's "FANTASTIC" at 48.650; he deleted the Gambon photo himself.
  - **Neverland** (raw-cut readback 40.550 s): Oprah 1993 `jKlqIh4STt8` 26.317 s = 64.9 %; Call Her Daddy `jR8-dzLECUE`
    14.233 s = 35.1 %; 4 voices (Cooper, Paris, Oprah, Michael). **PASS.** Rule 3 note: the Oprah copy is a 1993 broadcast
    upscaled to 1440x1080, Michael 0.24-0.67x the Prince anchor (soft, not 360p).
  - **Speed + MJ** (delivered readback 47.667 s): Michael, Private Home Movies 2003 (`smj_phm`, on disk) 23.867 s = 50.1 %;
    Speed, the Aspire interview (`smj_p4`, P4) 23.800 s = 49.9 %. **PASS**, 2 people.
  - **HP Trio × Rickman:** beats 1-5 Return to Hogwarts (Dan, Rupert, Emma) 31.3 s + Rickman 2015 20.3 s of 51.617 s =
    about 61 / 39 % (DELIVERY-STOP1; the current readback holds the Rickman half only). **PASS.** Rule 3: the TV-filmed
    upload is a timing reference only; the final needs the clean HD copy (`CLEAN-SOURCE.md`).
  - **Stevie × Michael** (raw cut 43.95 s, A1 29.950 s): every spoken second is Stevie at the 2009 memorial broadcast; beat 5
    (Rock Hall) is him singing. **ON HOLD on the hub's reading, his call.** The memorial is 29.950 of 43.95 s = 68 %, under
    the 80 % line, but only one person speaks, and the hub reads rule 1's "2 to 3 distinct spoken perspectives" as 2+
    people. Nothing more is built until he rules; one word ("build Stevie") lifts the hold. Not deleted.
- **Rule 5, the last 7 uploads** (`research/aw-mj-viral-2026-12-02/api/uploads.json`, read as of 2 Dec; nothing newer read, no API
  spent): Buffett (off), Bonnie Wright (HP), MJ Cycle (MJ), NickEh30 GTA 6 (off), MJ Daughter (MJ), Radcliffe (HP), GTA 6 GOTY
  (off) = 4 pillar / 3 off, and the 3 off are the kinds the SOP names. The finished, unposted queue (Gambon, Neverland) is all
  pillar.
- **Rule 4:** no Fair Use text in any file of ours (grep of every `.md`), so it is pasted at upload or sits in YouTube Studio's
  upload defaults. The hub cannot reach Studio; Affan deletes it there.
- **Not done (on purpose):** no session stopped, archived or messaged; no delivered final reworked; no API call.
- **Asked of Affan:** does GTA 6 itself (not a streamer) still get AW Shorts, or is it out under rule 5? Until he answers:
  no new GTA 6, NickEh30 or Buffett pitches on AW.

## ▶ 8 Dec (hub, ~17:05 PKT): GAMBON × FELTON full edit REVIEW v2 HUB-GATED = PASS; ~17:08 he made it the FINAL (Final Renders)
- **~17:08 PKT FINAL, his words** (build transcript `eaf2a500-…`, 12:07:45 UTC, origin human): "put in final renders". The build copied v2 unchanged to `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\Dumbledore Saved Draco's Worst Take.mov`. The hub hashed it: sha256 3a080b29…2055, the gated v2 byte for byte (`logs/deliver_final_renders.log`). He did not answer the split-layout question, so side by side ships. Nothing posted. Title and tags are not asked for yet.
- **~17:25 PKT TITLE + TAGS on his ask** ("title and tags for yt", build transcript 12:22:39 UTC, origin human): `projects/gambon-felton-ferrari/TITLE-AND-TAGS.md`. Pick "Dumbledore Saved Draco's Worst Take 🥹" (5 words, 35 chars); 5 alternates, the first being the 1.76M winner's actor framing "Michael Gambon SAVED Tom Felton 🥹"; 18 tags, #HarryPotter #TomFelton #Dumbledore. Hub-checked: 5 words max, every figure cited by file, no repeat among the 294 AW titles. Nothing posted. Keep it at least 7 days apart from "Draco's Wig Made Him CRY" if that one ships.
- **His words (build transcript `eaf2a500-…`, origin human):** 09:47:40 UTC "what is this stop 1 stop 2 slop you have come up with yourself"; 10:10:13 UTC his Tella guide `https://www.tella.com/video/harry-potter-video-editing-guide-19fg0sub` + "start the build keep in mind the enhanced editing goals". Before that he re-cut the raw cut himself in ABW11 (48.650 s; the Gambon photo and CV1a/CV1b deleted, three face clips dragged to V2 as overlay slots, his music on A2 for timing only). The hub's photo default is void. Brief: `projects/gambon-felton-ferrari/BRIEF-STOP2.md` (N1-N8 mapped to his timeline), catalog pass `CATALOG-PASS.md`.
- **Delivered ~16:55:** `outputs/Dumbledore Saved Draco - review v2.mov` + `X:\Claude Projects\Exports\` copy. 1080x1920, 60 fps, 2919 frames, 48.650 s, PCM 24-bit. v1 (16:41, sha256 1ad03de9…0b4b) is the same picture, without the whoosh on the Dumbledore cover entrance at 18.017. Read-only on his Premiere; not in Final Renders.
- **Hub gate:**
  - **1 Style: PASS.** The Speed + MJ engine fork: Topaz per shot (2919 frames), head lock (fused error ~2 src px), zoom per shot, AE grade (`grade_mode 'ae'`), AW letterbox + blurred twin, the CapCut caption pass, 2 mid subscribe pills (17.0, 30.35), labels low, no music.
  - **2 Sync: PASS.** All 28 dialogue pieces are +0/-1 samples against their sources (full decode). 79 captions, median 0.051 s and max 0.100 s off the wav2vec2 word starts. The hub re-measured the 3 worst flagged captions on the final. ANY IDEA, NEW FERRARI and YEARS ON THOSE all sit in running speech, where the energy rise catches the syllable before. The mouth confirms wav2vec2: the lips round for "new" at ~38.03 (caption 38.033), and "seven" closes on its v at ~43.85 before "years" at ~44.06 (caption 44.117).
  - **3 His notes: PASS by eye, from the half-second sheet and the check strips.** N1 split, left Draco / right Dumbledore, white lines. N2 Daniel beside Gambon (HBP EPK) letterboxed. N3 Gambon BTS on green screen (no Felton + Gambon BTS exists). N4 the stare shot swapped for Dumbledore talking. N5/N6 Felton greyed out with Gambon's lines in quotes. N7 exposure into CV4 on the beat drop. N8 eye-line cut into Gambon on Ross, ends on "fantastic".
  - **4 Tech: PASS.** v2 sha256 3a080b29…2055 is identical at both paths (v1 too). ffprobe and ebur128 match: -14.1 LUFS, LRA 3.5, peak -1.6. PSNR v1 vs v2 = inf (same picture); audio md5 differs (the new whoosh only). YAVG: near-black only in the 3 planned purple dips; no 1-frame spikes.
  - **5 Creative: PASS.** E03b take counter (8.25-10.85) and E05 eye-line cut (43.150) are his verified 7 Dec picks. E07 and E17b were offered, not used.
- **Sourcing:** 5 YouTube pulls via pace.sh: HLS, ~3.5 min apart, no block. One section ran 151 s (`zfN8FVA3yvc` 8:00-10:31), over the 2-min section rule. No harm; the build was told. Rejected: `qp565oLA40A` (AI fakes), `cEgM6-YOtwk` (AI-restored), `jFHxabVTGnE` (repackager). Used: Collider HBP BTS `zfN8FVA3yvc` (Warner Bros EPK, the WB credit cropped).
- **His calls (hand-off line 1):**
  - the split layout: side by side as built, or stacked;
  - N3 is Gambon alone;
  - N2 is slowed to 0.415x;
  - the hook has no quote marks;
  - the room tone drops ~9 dB at 40.917 (his cut);
  - Gambon's skin on Ross was toned down;
  - Felton is a little warmer after the grade.
- **Lesson (his words above):** never put "STOP 1 / STOP 2" in front of him. The hub's own message used it too. Memory `feedback-no-stop-jargon`; LESSONS 8 Dec. He kept the raw-cut pause in practice (re-cut it, then sent the walkthrough), so the pause stays.
- **Tool bugs logged:** lanes/chat-only/lab-notes.md § 2026-12-08 (AW gambon-felton full edit), 5 items.
- **Open gates (unchanged):** weak IG proof, "seen it" (third telling in 13 days). It is now 48.7 s against the winner's 39 s. Nothing posted.
- **Next:** his review of v2. A change edits the source and re-renders only the touched chunks, in the same build session (`local_e8ce1ae4`). The hub gates every version.

## ▶ 8 Dec (hub, ~14:25 PKT): GAMBON × FELTON STOP 1 raw cut HUB-CHECKED = PASS (raw cut); waiting on Affan's go for STOP 2
- **Delivered 14:20:** `Dumbledore Saved Draco - raw cut` in ABW11, bin `Gambon Felton Ferrari`, cloned from Sequence 02 (26 clips before and after). V1/A1 16 spans (15 rows), **53.683 s** (plan 52.89: in-points floor to source frames, every edge moved OUTWARD, no word clipped). V2: 5 film covers + the Gambon still. 54 markers. Job RUN.md ▶ STATUS, `premiere/READBACK.md`.
- **Hub checks:** read-back table read (every in = planned in, PAR 1, A1 levels and the 3 hard-edge 10 ms Level keys present). His active sequence (HP Trio raw cut) and playhead ticks read back identical. **Unsaved, verified by the file:** ABW11.prproj (the deep Auto-Save path he has open) last written 01:14 today, before both windows. Covers sheet viewed: Draco / Dumbledore only, no logo, bug or promo frame; HP cast only; CV4 stops at F 402 (403 = Dumbledore never shown). The A 240 s seam is gone: rows 1 and 9-13 come from one continuous pull, audio-matched both sides. Row 5→6 split: Josh never shows (frame check PASS); row 5's last 3 frames show row 6's close-up.
- **For his ear / his call (nothing heard yet):**
  - **7 edges NOT clean** (each has a marker): R2 out (wide shot caps the tail of "one"), R3a in (inside running speech), R9 in (rumble, 16 dB over the pause) and out (a laugh 20 ms later), R10 in, R12 in (the "j" closure), R15 out (50 ms before Ross). STOP 2's audio pass covers them with room tone and crossfades.
  - **R12 needs +10.6 dB** (raw -29.6 LUFS) and its room tone sits ~10 dB over R13's at that cut. R1, R5, R12, R15 sit 1.1-2.7 dB under -17 LUFS (peak cap). No limiter yet.
  - **Words the machine heard differently** (medium.en; research large-v3 settled them): R2 "a big one" / "her big one", R12 "relax and" / "relax, man". Listen.
  - **The photo (rows 9-10, 4.3 s):** File:Michael Gambon.jpg, Wikimedia, 2013 Q&A, black and white, CC BY-SA 3.0 (credit in the description). Lanczos x1.25 only, no AI on a real face (rule of 14 Nov). **Hub viewed it at 100 %: the face is grainy.** Default at STOP 2: a portrait box over a blurred copy instead of the full 9:16 fill (memory feedback-sourced-stills-must-be-hq). Other candidates were worse (Dad's Army: hazy, costume; the HP set photo 216 px).
  - **F covers are soft at 243 %:** Topaz at STOP 2 if he wants it.
  - **R5 face drifts up to 139 source px:** head lock / tracking at STOP 2. 11 HEAD LOCK markers placed.
- **Tool bugs logged:** lanes/premiere/lab-notes.md § 8 Dec (the 32 KB cap again, from markers; stale re-reads after an edge re-plan; medium.en word starts ~0.4 s early by a pause) and lanes/chat-only/lab-notes.md § 2026-12-08 (heredoc backslashes).
- **Cost:** account-wide 25 % of the week at 14:20 (not measured per job).
- **Open gates (unchanged):** not heard, weak IG proof, "seen it" (third telling in 13 days), 53.7 s vs the winner's 39 s. **His Ctrl+S** keeps the raw cut (ABW11 last saved 01:14).
- **Next:** STOP 2 (house kit) on his go, briefed against README + the HUB DELIVERY GATE, in the same build session.

## ▶ 8 Dec (hub, ~13:15 PKT): GAMBON × FELTON raw build STARTED on Affan's OK (52.9 s recommended cut, Sonnet xhigh)
- **His words (verified, origin human, 08:10:19 UTC = 13:10 PKT, research session transcript d209d04d):** "Build the 52.9 s cut". Typed in the aw-gambon-felton chat, not the hub, so the research session started the build itself; the hub brief had said the hub would. Same shape as the other builds (a NEW Sonnet session, not the research session building), so it stands. No second build.
- **Build session:** [Gambon × Felton raw build (STOP 1, 52.9 s)](local_e8ce1ae4-d184-4ce1-a3d8-b6760cd6326b), claude-sonnet-5-5 / xhigh, nested under the research session. Job `projects/gambon-felton-ferrari/`, brief `BUILD-BRIEF.md` (hub-read: 15 rows locked, no music, no save/export, premiere.lock, captions censor p*ssed off, effing stays, minors + Movieclips promo-frame check, STOP 1 only). Sequence `Dumbledore Saved Draco - raw cut` in ABW11.
- **Seam:** row 1 crosses the A 240 s piece seam. Default = ONE paced pull of 4Jbm-PimVL0, section 228-270, via pace.sh youtube. No `youtube.BLOCKED` at 13:14 (last cleared 7 Dec). Blocked → join the two pieces with an xcorr seam proof.
- **Next:** its STOP 1 report comes to Affan and the hub; the hub gates it (readback, split-edit proof, sync, his playhead restored, project unsaved). Photo for rows 9-10 picked at build.

## ▶ 8 Dec (hub, ~02:10 PKT): GAMBON × FELTON text sequence GATE = PASS (as text); waiting on Affan's OK; no build
- **Delivered:** `research/aw-gambon-felton-2026-12-08/SEQUENCE.md`. Recommended = his sheet's order trimmed, 15 rows, **52.9 s** (Felton hook "do you have any idea how much they pay me per day to be here?" → Draco kills Dumbledore, three fluffed takes → Radcliffe "right up until the word action" → Felton "who am I playing again?" → tea break, apology, stare, cigarette → "dear boy… new Ferrari" → "that's the one they used" → Gambon (Ross 2012) "greatest years of my acting life"). Runner-up lean 41.1 s (no Radcliffe, no whisper). Title "Dumbledore Saved Draco's Worst Take 🥺". Lock 140K (30K-1.1M), P(≥500K) 0.14; lean 120K / 0.12.
- **Hub gate:** max-effort items all present (YT 25 searches; IG 48 loads in 3 passes, pass 3 after the 02:00 clear; 11 paced pulls; large-v3 + a second pass on every used line; frames and edges scanned; 3 hooks / 4 orders; advisor x2, the session's `advisorModel` read = `claude-fable-5-2`; Sonnet cold read + scoped re-read, fixes applied). Hub spot check: `SEQUENCE-words.txt` matches the rows; row 15's "They've been fantastic." is past the words_span cut (203.73) but present in both passes (`asr/C_ross_120-240.wav.lines.txt` 0:01:23, `second_pass_joined` 0:00:42). "17-year-old" cut (Felton 20, `FACTS.md`). Covers only where the on-screen face is silent. No minors.
- **Named risks:** third telling of the same cold open within 13 days (Fabian 1.76M, dns `KVqLtG2FRJU` now ~1.2M; it was 84K on 4 Dec); weak IG proof for the Radcliffe/whisper/Gambon beats; 52.9 s against the winner's 39 s. Nothing heard by ear.
- **His calls (defaults in SEQUENCE.md):** recommended vs lean; title; "p*ssed off" in captions; the whisper and Radcliffe kept; a real Gambon still for rows 9-10 at build; this before Variant E if both ship.

## ▶ 8 Dec (hub, ~00:45 PKT): GAMBON × FELTON "Ferrari take" RESEARCH session STARTED (Opus; research + text sequence only)
- **His words (typed in this hub chat):** "make this into a text sequence thsi short is inspired by https://www.youtube.com/shorts/dpaJPydk5bE". He attached a chatbot-made 7-cut edit sheet (Felton HSC clip + Radcliffe on Gambon + Gambon on Jonathan Ross), saved at `research/aw-gambon-felton-2026-12-08/ref/affan-edit-sheet.png`.
- **The inspiration is a WINNER of this exact story:** `dpaJPydk5bE` "Michael Gambon Saved Tom Felton's Big Scene", Fabian, posted 2026-11-25, 39 s, **1,757,454 views** / 20,097 likes / 104 comments (hub `videos` call, 1 unit, `ref/dpaJPydk5bE.videos.json`). The 4 Dec C3 lock (60K, P 0.05, "fifth telling") missed it, so that lock is VOID (LESSONS 8 Dec).
- **Session:** [aw-gambon-felton](local_332cfe3f-6d1f-42c2-bc73-a6299527f164), Opus xhigh (its advisor to be read from its .jsonl, not assumed), folder `research/aw-gambon-felton-2026-12-08/`, brief `BRIEF.md`. API lane `aw-gambon` added to `yt_api.py` (cap 25). Route: replicate-winners (b), teardown first.
- **Brief flags:** the sheet's cues are unverified (its windows total ~174 s vs "~50 s"); B and C have no ids; beat 7's "greatest years" quote is a paraphrase to verify; "17-year-old" is wrong (Felton ~20 at HBP), default no age on screen; the tea break is a named call; a second Felton Short (Variant E, 4 Dec) is still open.
- **Next:** the word-for-word sequence comes to Affan + the hub; on his OK the hub starts a NEW Sonnet build session.
- **01:27:54 `instagram.BLOCKED` written by its IG helper** (load 16, "radcliffe gambon laugh": an empty Chrome error page, not a confirmed 429). The session stopped Instagram. The hub runs ONE spaced probe at ~02:00 PKT in his signed-in Chrome (as on 2 and 4 Dec); until then the session marks IG items WAITING ON THE IG PROBE.
  - **02:00:18 CLEARED by the hub** -> `.locks/instagram.BLOCKED.cleared-2026-12-08`: ONE spaced probe (~32 min after the flag) in his signed-in Chrome, own tab: instagram.com/007/ loaded normally (profile header, 4 posts, no login form, no challenge); tab closed. aw-gambon-felton sent a GO for its 7 queued searches (IG2.md), pace.sh instagram, stop at the first error page.
- **01:28 milestone (session report):** beat 7 verified on Ross `dDGyEsj4vls` ("...they've been the greatest years of my acting life, really." C 196.55-203.57); B = GQ `J4TfbOV7pLE`, C = Ross `dDGyEsj4vls`, both real and pass the anchor test; YouTube 25 of 25 searches, no block.
- **Tool collision:** the `do-not-sabotage` skill writes fixed paths (`%TEMP%/dns-prompt.md`, `dns-answer.md`), so parallel sessions overwrite each other. This session's first launch emptied the 7 Dec HP Trio answer; nothing lost (HP Trio kept it in `projects/hp-trio-almost-quit/research/codex-clean-source-2026-12-07.md`). Sessions use per-job names (`dns-*-<job>.md`) until the skill is changed.

## ▶ 7 Dec (hub, ~13:35 PKT): NEVERLAND WASN'T FOR US (Paris × Michael) raw build STARTED on Affan's own sequence (not hub-gated, no prediction)
- **His words (typed in this hub chat):** he pasted a five-beat "FINAL LOCKED BUILD — Paris Jackson × Michael Jackson ("Neverland Wasn't For Us")" (~45 s target) and wrote "for this also", right after the HP Trio one. Saved verbatim: `projects/neverland-wasnt-for-us/SEQUENCE-LOCKED.md`; brief `BUILD-BRIEF.md` next to it.
- **Build session:** neverland-raw-build `local_9f7ac829-3e23-43bc-8433-0f4b3f45a3ee` (Sonnet), job `projects/neverland-wasnt-for-us/`.
- **Sources, both on disk, no YouTube:** Call Her Daddy `E:/Bullshit Folder/KIDS/Paris Jackson- Love, Loss, & Listening to Your Intuition.mp4` (words in `aw-mj-scan-2026-11-13` key `paris_chd`); Oprah 1993 `E:/Bullshit Folder/Henry/Michael Jackson - OPRAH WINFREY Interview (1993) 4K 50FPS UPSCALE.mp4`, which is 1440x1080 50 fps, not 4K. The bank puts "host setup" at CHD 431.5-444.7 while his beat 1 says 7:35-7:38: the build finds the question by its words.
- **His gaps:** 1 (sharpness vs the Prince ABC anchor, LUFS, noise floor) and 2 (no visiting children on screen) are build checks at STOP 1. 3 (Instagram) stays his; `research/aw-theory-book-2026-12-05/redo/BANK-mj.md` line 144 (MJ-059) already logs one reel of this Paris line, `Db8GEgDRvZP`, 4.3K likes. His spans add up to ~52 s before pause cuts.
- **STOP 1 DELIVERED 7 Dec ~14:10 PKT; hub gate PASS, waiting on Affan's go** (`projects/neverland-wasnt-for-us/DELIVERY.md`, read-back PASS in `premiere/READBACK.md`). "Neverland Wasn't For Us - raw cut" in ABW11: 8 spans, 18 markers, **40.55 s** against his ~45 (only the 0.17 s "..." pause trimmed, no word cut). Not saved, nothing exported, his active sequence (Speed raw cut) and playhead proved identical. Hub checked the first/last-frame sheet: beat 3 shows the bed in the wall, faces centred.
  - Beat 1 really sits at CHD 7:37.2-7:40.4. Recording differs from his quotes only by fillers ("you know", "like", "who THEY all"), all kept. Edge (a) FAILs = spots with no pause in the recording (B2 in, B3 out, B4 cut 2, B4 out, B5 in/out); every re-read (b) passes; each is a marker.
  - Gap 1: Paris 4.4x the Prince ABC anchor; Michael 0.24-0.67x (the Oprah copy is a 1440x1080 upscale). Oprah room hiss about -45 dBFS after levels vs -65 to -72 on CHD. Gap 2: 1,316 placed frames checked, no child. B-roll: no Neverland aerial on disk; ground picks from LIVING WITH MICHAEL part 2 (gate arch 15.2-23 s, crops to "NEVERL" in 9:16; rides 31-37 s; 37-39 s has figures, check first).
  - His 7 calls (DELIVERY.md): beat 1 picture, beat 4 "they're", beat 5 ring-out ("for them" runs straight into "you know", so no natural ring-out), a possible "Like" at the 30.27 s join (ear), Michael clean-up, head locks at 25.07/30.27 s, one 17 ms blend ghost at 29.78 s. **Hub note: the build offered a music tail for the ring-out; AW music is Affan's job, so the build offers only a held frame.** Two marker comments to correct at STOP 2 (inside his go).
  - Tool notes from the build (`HUB-NOTES.md`): medium.en (CPU int8) invents a "Like" at a cold voiced onset, drops short words in whole-cut reads and completes clipped last words, so edges are judged from isolated reads plus a spectrogram; room tone needs a +-8 s window; the Git Bash heredoc collapsed a double backslash in its scripts (write those with the Write tool). Premiere items logged in lab-notes 7 Dec.
- **8 Dec ~00:00 PKT: FINAL (v3) delivered on his words (ac8812cc, 7 Dec 18:33 UTC): "pull paris's face down a lil in the shots thats it just give it to me after that". Hub gate = PASS.**
  - One change from the STOP 2 review copy: Paris 130 px lower on her setups (RUN.md ▶ STATUS). The hub's v2/v3 frame at 1.0 s shows her face lower, the caption in place, the face natural.
  - Tech: sha256 7c38a575…8020e4 identical at Exports, Final Renders and outputs; 1080x1920 h264 60 fps + PCM 24-bit 48k; 34.83 s; −14.1 LUFS, LRA 2.2, peak −1.6 dBFS; 2,090 frames, min YAVG 21.1, no one-frame spikes. Sync and captions unchanged from v2 (the session's v2-vs-v3 diff). No music tail.
  - Left as he said ("thats it"): the two STOP 1 marker-comment fixes stay unapplied.
- **8 Dec ~01:21 PKT: REVAMPED SOUND MP3** on his words (7 Dec 19:44 UTC): "sound effects are cheap sounding give me a revamped mp3 file". File in Exports: "Neverland Wasn't For Us - revamped sound.mp3", 12 new swishes, same cue points; hub check 34.833 s (= the .mov), −14.1 LUFS, peak −1.6 dBFS, 320k. The .mov keeps the old audio; not heard by ear (silence rule). LESSONS 8 Dec.
- **8 Dec ~08:36 PKT: TITLE + TAGS** on his ask ("tiite and tags for yt", origin human 03:34 UTC): pick "Neverland Wasn't For His Kids 🥹" (5 words, 29 chars), 5 alternates, 18 tags, 3 hashtags in `projects/neverland-wasnt-for-us/TITLE-AND-TAGS.md`. No new API calls; checked against the 294 AW titles (no Neverland repeat). Nothing posted. Still open: his ear on the revamped MP3, and whether to mux it into the .mov.

## ▶ 7 Dec (hub, ~13:20 PKT): HP TRIO ALMOST QUIT × RICKMAN raw build STARTED on Affan's own sequence (not hub-gated, no prediction)
- **His words (typed in this hub chat):** he pasted a seven-beat "FINAL LOCKED BUILD — Harry Potter Trio × Alan Rickman" (~45 s target) and wrote "launch a session for this directly go into the raw build stage sonnet model". Saved verbatim: `projects/hp-trio-almost-quit/SEQUENCE-LOCKED.md`; brief `BUILD-BRIEF.md` next to it.
- **Build session:** hp-trio-raw-build `local_2871581b-bd05-46ba-bfb2-d4d9bf5d79b8` (Sonnet), job `projects/hp-trio-almost-quit/`.
- **Sources:** beats 6-7 (Rickman 2015, `tgXZefAYRnQ`) are on disk in `projects/harry-potter-prank/src/rickman/` with a word reading. Beats 1-5 (`4J1MtKe5EPI`, the TV-filmed Return to Hogwarts upload) are NOT on disk, there is no Return to Hogwarts file on E: or X:, and YouTube is BLOCKED (7 Dec 12:24:44). They wait for Affan's probe (then one pull) or a file he drops into `raw/`; STOP 1a = the Rickman half plus the B-roll picks if still blocked.
- **Open, his own:** clean HD Return to Hogwarts plus vocal separation for the final; Instagram proof (his gap 2); the opening young-Trio B-roll. His spans add up to ~64 s before pause cuts against the ~45 s target: the build reports the real length and cuts no words to fit.
- **STOP 1 DELIVERED 7 Dec ~16:30 PKT; hub gate PASS, waiting on Affan** (`projects/hp-trio-almost-quit/DELIVERY-STOP1.md`, read-back PASS): all 7 beats, 17 spans, 49 markers, **51.617 s** against his ~45 (beats 1-5 = 31.3 s; no word cut). Beats 1-5 from the second paced pull (HLS video + audio, `src/yt/pull2.log`), a timing reference only. The upload is very quiet (peak -22.8 dBFS), so the imported `hpt_rth_v2.mov` carries one static +12 dB (picture framemd5-identical). His calls: B6 in by ear, the B-roll framing (CoS Duelling Club, letterboxed; no young-Trio red carpet on disk), words (B2 "that was kind of like,", B3 "I think", B4 "but"/"and", B5 "phone"/"film", "Like,"), B3.2 in (no pause at his trim), 5 short flashes, minors covers (the DH2 boy covered by HP-cast film footage; small crowd faces behind Daniel signing, flag only), and the length (6.6 s more means cutting words). Earlier his own words in that session: "Keep both" (beat 6 "It was"/"Yeah") and "Hold Rickman" (V2 hold on beat 7's end).

## ▶ 5 Dec (hub, ~20:50 PKT): REDO pitch (Speed "can't go to the mall" + Michael's closed mall) GATED = NOT max effort yet; NO PICK at 500K, locked ~100K
- **Affan's brief, verified** (queued_command 13:08:11 UTC in `045d8e00….jsonl`, his voice text): "something crazy that we can execute today something really clever something including multiple bits some bits should be viral already on Instagram so we sit them together attach some other story".
- **What landed:** `research/aw-theory-book-2026-12-05/redo/PITCH-REDO-2026-12-05.md` v2: Speed P4 12.58-22.33 → Michael PHM 1299.70-1305.94 / 1333.38-1351.22 / 1487.42-1490.12 / 1398.18-1405.26 → Speed P4 102.33-107.36 ("I'm just like everybody else"); 48.64 s (tight ~45 s). Runner-up: Michael alone, 38.60 s (not read cold, not gated). Bit banks: BANK-mj 228 rows, BANK-speed 45, BANK-hp 37; 41 candidates, 33 killed.
- **Hub checks:** all six beats' words match the first readings (`research/aw-speed-2026-12-04/yt/P4.wav.words.json`, `projects/katherine-never-got-over-him/win/asr_PHM.json`), with the listed reading differences. Since 1 Nov: 27 Shorts, 3 at 500K+ (572,659 / 635,890 / 1,120,744), median 40,292 (`tables/aw.tsv`). Speed mall reel 164.4K likes / 7.1K shares (`redo/IG-SPEED-MJ.md:7`); our Speed Short 5,723 at ~7.5 h (`redo/api/refresh_1845.json`).
- **Minors (hub viewed `redo/proof/minors_PHM_1333_1352_2fps.jpg`, `minors_PHM_1396_1406_2fps.jpg`, `beat4_cover_1368_1374_5fps_face.jpg`):** the young men in white polos (1479-1498) are avoided by default; beat 5's cart picture ends at 1404.9. NEW from the hub: beat 4's cover starts at **1369.6, not 1369.4** (at 1369.4 a blurred part of another person sits at the right edge; at 1368.2 a head crosses the frame). Beat 3's picture starts at 1333.5 (1333.0 is the fan collage with young faces) and carries a burned-in "2003" from 1334 to 1337.5: cover or crop.
- **Ruling on its line 1 (`redo/PROPOSALS-FOR-HUB-redo.md` § 8): "MAX EFFORT DONE" may NOT stand.** Affan's 8 Nov rule: research gaps block the guarantee line; build-only checks don't, if stated. Open research: Emma Grede's on-camera Speed/Michael comparison in the same interview (found, unseen) and Chris Tucker's telling of the mall trip (5,670,014, not on disk), both behind youtube.BLOCKED. Heard-by-ear and the Demucs download (~80 MB, needs his OK) are build items.
- **Said flat:** 12 of 17 cold readers called it two stories; all four fan readers asked would rather have Michael alone; scores sat near watch 6 / send 4 across five rewrites; ~1 in 9 at 500K. His 5 Dec brief (bits sat together) vs his 12 Nov / 28 Nov "2 people 2 stories" words is HIS call; log his answer with the date.
- **Process:** a session may get up to 3 extra searches from the hub for a named finalist (done today: aw-theory-book 12 → 15). The session appends its own Instagram searches to the shared `IG-SEARCH-LOG.md` (other sessions do). CLAIMS.md: 5 rows added.
- **Waiting on Affan:** his YouTube probe (unblocks Emma + Tucker); Speed + Michael or Michael alone; title; beat-4 picture; length; the Demucs OK.
- **~23:15 PKT: youtube.BLOCKED CLEARED by the hub** (now `youtube.BLOCKED.cleared-2026-12-05`). Affan ran the probe himself in the aw-theory-book Terminal panel and typed "done" (18:12:09 UTC, origin human). The hub checked the title line in that transcript's tool result: no bot page, the same deno n-challenge warning as on 4 Dec (HLS only). aw-theory-book is told to pull Emma (`_mn0FGQHv-Q`) and the Tucker telling (`Wkm_VABjNi0`) via pace.sh, then re-gate line 1. Still his: which version, title, beat-4 picture, length, the Demucs OK.
- **~23:35 PKT: both pulls done** (HLS, 180 s apart, no bot page; flag still clear). Emma Grede's line is seen and read: it is about crowds ("like Michael Jackson ... insane crowds"), not the mall, so it stays out. The Tucker telling is a different trip and the file is Film Cafe's treated edit, so it is option 6 only and needs a first-party source. Point 11 against the idea: that 5.67M Short already lays the PHM store footage under "you can't go to the mall". The six beats, NO PICK and the ~100K are unchanged. **Hub rulings:** § 13 (views read on 7 of 59 posts, followers on 3) is NOT blocking, because 42 posts carry all four numbers and every proof reel has its views; § 14 (Tucker without a source) is NOT blocking, because it is not in the sequence. One last item: a files-only check of the lines changed after the pulls. If it comes back clean, the session writes the max-effort line, gives Affan the final and tells the hub; anything wrong comes back to the hub first.
- **6 Dec, BUILD STARTED on Affan's own words** (checked, origin human, `045d8e00….jsonl`): 5 Dec 18:46 UTC "This is good now this is good it definitely has potential" (re-sequence: Speed and Michael back and forth, framed as "Speed is the Michael Jackson of today"), then 6 Dec 05:59 UTC "start the raw build in premiere but start a new session now on sonnet". Build session speed-mj-raw-build `local_74bf7952` (Sonnet xhigh), job `projects/speed-mj-cant-go-shopping/`. ~06:50 UTC: planned on disk (47.67 s tight, Speed 23.80 / Michael 23.87). It is queued for its one Premiere window, waiting for 150 s of idle time and 5 GB free RAM (another session's `work/redecode.py` holds ~7.7 GB), with a 3 h timeout. Beat 4 has no music or hum, so the Demucs question is closed. Open for Affan: the pretend shoppers, tiny and far off, are in frame for ~2.4 s + 0.8 s of the mall shot; the builder marked them instead of covering them, against the hub's "cover or a tighter crop". **The weekly usage meter read 96 % (resets 7 Dec 07:00 PKT): lean mode.**
- **6 Dec ~12:00 PKT: STOP 1 DONE.** "Speed MJ Can't Go Shopping - raw cut" is in ABW11 (its own bin): 47.67 s, 7 beats, 14 spans, beat-4 cover on V2. `premiere/READBACK.md` = PASS. His active Sequence 37 and its playhead were restored, Sequence 02 is untouched; NOT saved, NOT exported. Hub spot-check (lean, meter 97 %): RUN.md + the edge table read. Not rendered or viewed by the hub. Flag for his ear: beat 6 starts inside "So" (~0.1 s of the "s" cut, to avoid a frame of the fan collage). Nothing more is written to the sequence without his go.
- **6 Dec (Affan in speed-mj-raw-build, origin human, checked in `6cb1051e….jsonl`):** he trimmed the cut to 29.6 s (dropped beat 6 and the V2 cover) and asked for one podcast voice on Speed near Michael Jackson's fame. None found on the web. From our own transcripts: Shannon Sharpe, Club Shay Shay `QaBBgNjc5Pg` 4826.2-4828.8, "You like the Beatles. You're like Michael Jackson when you go." (crowd talk, not "as famous as"). Downloaded on his "Yes, download it" (80 s slice) and placed on his "place it" at 19.93 s; `premiere/READBACK_SHARPE.md` = PASS. NOT saved. Open: Sharpe label year, hook, title, beat-4 marker (stale), the DELIVERY.md calls. **23:33 PKT he said "Shut the compiter down": shutdown /s /t 300 issued 18:33:47 UTC** (a timeout implies /f, so unsaved Premiere work is lost unless he saves). Tool notes in `lanes/premiere/lab-notes.md` (6 Dec).
- **7 Dec 06:48 UTC, Affan in speed-mj-raw-build (origin human, `6cb1051e….jsonl`):** a Tella link (tella.com/video/affans-video-eizabdlc) plus "start the build and communicate with the style upgrade chat to make sure we do creative editing on top of our base abundance wisdom style we need to reach 1m subs by the end of 2027". The style-upgrade session confirmed ONE lens: the gold Memory Lens on Sharpe's "Michael" at 25.95 s, landing on Michael's crowd clip at 27.35 s; the colour drain is dropped. The build session draws it in its own code-built engine. Nothing rendered yet; the hub gates the next STOP.
- **7 Dec ~12:50 PKT: youtube.BLOCKED is SET again** (12:24:44, speed-mj-cant-go-shopping overlay sourcing, request #7 of its yt.sh: HTTP 429 then the bot page on KKeN0oL6e0w at 12:08:45). The hub cannot probe; the flag waits for Affan's own probe. The build was told to stop all YouTube and keep building O2, the lens, the captions and the CTA, with O1 (Speed mobbed, CiRaFAUJomU 484.9-490.0) left as pending. Its fallback is an HQ clip Affan drops into raw/. The minors gate applies to O1 (children in a mall crowd). Relayed via aw-theory-book `local_d938b41f`.
- **7 Dec ~14:20 PKT: the Speed + MJ build asked the hub to clear the flag; the hub did NOT.** Affan typed in speed-mj-raw-build (origin human, 09:15:52 UTC, verified): "tf u mean wait for youtube FIND THE CLIP ON YOUTUBE you have been waiting for too long". The build then ran ONE probe itself (`yt-dlp -F CiRaFAUJomU`, about 14:16 PKT, listed formats normally, 312 1080p60 HLS; log in `projects/speed-mj-cant-go-shopping/overlays/tools/yt.log`), tried to retire the flag, was refused by its own permission check, and asked the hub. The clear rule needs Affan's own probe, and clearing on a peer's ask after its own check refused would be permission laundering, so the hub asked Affan in the hub chat. Flag still SET; the build was told: no yt-dlp until the hub says cleared, then ONE section (CiRaFAUJomU ~484.5-490.5, format 312, video only, pace.sh youtube), minors check on O1 before it is placed.
- **7 Dec 15:04 PKT (10:03:57 UTC): youtube.BLOCKED CLEARED by the hub on Affan's own words in the hub chat: "Yes, lift it"** (now `youtube.BLOCKED.cleared-2026-12-07`). Released: speed-mj-raw-build ONE section (CiRaFAUJomU ~484.5-490.5, format 312, video only; minors + full-size check before placing) and hp-trio-raw-build ONE section (4J1MtKe5EPI 0:00-1:25, timing reference), both via pace.sh youtube, HLS only, stop and re-flag at the first bot page / 429 / 403. Both messages were queued, not yet confirmed read.
- **7 Dec ~15:15 PKT: HP Trio pull 1 failed, "Requested format is not available"** (15:08-15:11, `projects/hp-trio-almost-quit/src/yt/pull.log`): it asked for a combined HLS stream, and none is listed while the deno n-challenge fails. Not a bot page / 429 / 403, so no flag. The hub granted ONE last retry: HLS video + HLS audio (`ba[protocol^=m3u8][language^=en]` first), with the dub / no-audio check and the section pre-roll re-encode from `lanes/chat-only/lab-notes.md`. Speed's 312 video-only pull ran fine at the same time.
- **7 Dec ~15:35 PKT: Speed + MJ STOP 2 v3 gated: O1 filled, tech PASS, NOT a final.** One paced pull at 15:04 (CiRaFAUJomU 484.5-490.5, 312, 6.0 s of 1080p60, YouTube clean, no flag). `X:/Claude Projects/Exports/Speed and Michael Cant Go Shopping - STOP2 v3.mov` (15:24, 262 MB), QA PASS (`logs/qa5.log`: sync table, 52 captions max 0.083 s; the near-black runs at 447-456 and 1310-1317 sit on planned dips). Still open, so not to Final Renders: his main v2 note (new effects: the style session's menu) and DELIVERY-STOP2 flag 11 (teen-looking fans in the O1 crowd at about 17.6-18.2, 18.9, 19.5-19.9 s: "lift it" or "swap the shot"). His v2 review is in LESSONS 7 Dec; gate item 5 added.
- **7 Dec ~16:40 PKT: Speed + MJ STOP 2 v4 gated: his six effects in, QA PASS, NOT a final.** His pick (typed into speed-mj-raw-build at 11:04:59 UTC, a queued message of his own, verified in `6cb1051e....jsonl`), read by the build as E03b, E05, E09, E10a, E17b without the lavender bands, E07 in place of the Memory Lens; not E12 or the rest (new layers 3, the cap holds). `X:/Claude Projects/Exports/Speed and Michael Cant Go Shopping - STOP2 v4.mov` (16:24, 241 MB), `logs/qa6.log` PASS, no near-black (both purple dips replaced), the three one-frame luma spikes are the planned flashes (1208, 1287) and the capped leak white (1312), parity with his approved menu clips in `logs/parity_v4.log`. Open: his review of v4, and flag 11 (he wrote at 10:59 UTC "i cant tell you by text if you can show then i can approve"; the hub sent him `proof/s2/o1_v3_sheet.jpg`).

## ▶ 5 Dec (hub, ~17:15 PKT): THEORY BOOK delivered, HUB-CHECKED = PASS (text); NO PICK at 500K; Diana pilot + ten-Short test wait on Affan
- **What landed** (aw-theory-book, Fable session, Affan's own ask): `research/aw-theory-book-2026-12-05/THEORY-BOOK.md` v3 (969 lines: Page One, Parts 1-8, 12 theory chapters) + `PITCH-2026-12-05.md` v3 + 3 cold reads (`COLD-READ*.md`) + `PROPOSALS-FOR-HUB.md` + `PULL-QUEUE.md` (12 pulls). Nothing built, nothing committed.
- **His channels are covered:** Bolt, Peakz, Wendy, Music Media, Hall of Game, I Love Basketball in Part 2 (`tables/all_channels.md` § 1, last 90 matured days): 1M+ on 41-71 % of Shorts vs AW 4 of 54 (7 %). Size is not it: Hall of Game (266K subs) 51 %, I Love Basketball (237K) 71 %.
- **Numbers spot-checked by the hub against the named files:** AW 2024 40 of 94 at 1M+ (43 %), Aug-Sep 2026 2 of 30 (7 %) (`tables/aw_lanes.md`); MJ Jul-28 Nov: AW 8 of 48 at 1M vs Chris Story 25 of 39 (`tables/mj_three_ways.md`; Chris Story all-time 35 of 49, `tables/block1_pool.md`); RPM $0.19 on 12 Shorts / $0.107 on one (`X:/Claude Projects/Abundance Wisdom/RESULTS.md` RPM block); since Oldman 6 matured, 0 at 500K; Speed same story: Wendy 11,329,720 / Peakz 20,726,083 vs our 73,389 (`tables/same_subject_pairs.txt`). All match.
- **Top 5 theories:** One-Act, Endless-Supply, Base-Rate, Series, Feeling. The book does NOT propose three a day, a new lane, a new channel or any editing change.
- **Diana pilot (cut A, his own order):** PHM 3077.74 → 3102.76 + 3128.00 → 3133.56 = 30.58 s as recorded; the hub matched every word and both edge times to `projects/katherine-never-got-over-him/win/asr_PHM.json`. Pictures from ITN 1988.
- **Minors:** hub sheets `proof/hub_itn_0048-0236_2s.jpg` and `proof/hub_phm_3077-3134_1s.jpg` viewed: adults only in the used spans. The crowd at PHM 3114-3126 has a child-sized person and is excluded. If Affan picks the whole Charles line (cut D, audio from 3124.16), that audio sits under the excluded crowd: the picture must come from ITN.
- **Row 6 label PRINCE CHARLES:** hub view of PHM 3128-3134 shows the same grey suit as the line-up man at 3077, and his own narration names Charles there. The shot log does not name him, so the build confirms against ITN.
- **Bar and max-effort lines present:** "NOT max effort yet" (7 items: winners not watched, YouTube blocked; no quote heard by ear; anchor sharpness test not run; noise floor not measured; IG 21 searches / 32 posts vs 20 / 40 bar, views not read; one YouTube phrasing per story; MJ news of last 12 months not checked) and "NO PICK at the 500K bar". Pilot odds = our base rate (about 1 in 4 at 500K, 1 in 10 at 1M). PASS (text) means the facts and files hold, NOT that it will work.
- **CLAIMS.md:** two rows added (Diana pilot pitched / mall on hold).
- **Waiting on Affan:** (1) Diana pilot cut A yes/no (cut B = his OK to re-order and join two interviews; row 6 short with a label by default, whole = 34.42 s); (2) ten-Short one-act test (Part 6) yes/no; (3) his own YouTube probe for step 0 (watch six) and the 12 queued pulls; youtube.BLOCKED (15:18) still set.
- **Proposals (`PROPOSALS-FOR-HUB.md`) NOT written yet:** HUB ▶ STATUS block-1 line, RESULTS line per block Short, PITCH-CHECKLIST Judgment row / freshness wording / two search steps, LESSONS (5 Sep Low/saturated stories at 41.7M and 15.7M), memory gap line: all wait on his yes to the test. `MJ-IDEAS.md` dated note: proposed, not written.
- **Build brief must carry:** hear every line by ear, listen for music under his voice, anchor sharpness test first, re-time words by ear, confirm Charles on row 6.
- **~18:03 PKT, Affan in the theory-book session (origin human, checked in `045d8e00….jsonl`):** "genuine question why havent you done max effort i don't think this will go viral", then "hwo do i clear it". The session agreed: Diana is NOT to be built (same story and footage as the 30.7M Short, with its three working parts removed); it is closing the max-effort items and drafting new text sequences (Michael, Speed, HP bit banks + an Instagram check; Walters transcribed on CPU under both locks). The hub's "build Diana cut A?" question is withdrawn. youtube.BLOCKED (15:18) still set: his own probe not run yet.

## ▶ 5 Dec (hub, ~16:05 PKT): STYLE UPGRADE delivered, HUB-CHECKED = PASS (research + demos); youtube.BLOCKED 15:18
- **Delivered by aw-style-upgrade** `local_206ff0f9`: `research/aw-style-upgrade-2026-12-05/` STYLE-LAYERS.md (13 layers ranked), ADOPT.md (order + D1-D4 + a drop-in README § 14 + module plan), REFS.md, demos/ (6 demos + BEFORE-AFTER.mp4 43.9 s 1080x1920 60 fps; copy `X:\Claude Projects\Exports\aw-style-upgrade-BEFORE-AFTER.mp4`). Nothing written to the preset/HUB/LESSONS/memory; nothing committed.
- **NOT max effort yet (stated):** MrWood not pulled (the block), AW's own 06cXi5cJXMQ (572,659) not stepped through, layers tried on ONE Short (Speed) only.
- **Its key finding, hub-checked in `api/latest_shorts_500k.txt`:** AW latest 50 uploads = 6 >= 500K, Shorts median 54,035; Bolt latest 50 = 38 >= 500K, median 2,175,189; Cleo Abram 35 of 44 >= 500K, median 1,182,531. AW's own winners (MJ Mother 2,020,260; MJ Daughter 1,538,787; Oldman Sirius 1,120,744 on 17 Nov; BEST Dad 635,890; Family Found Out 598,198; Son 572,659) are LOW-layer, and nothing after 17 Nov is in that list. **So layers are hypotheses, capped at 3 per Short, only where the words make the beat; the story and the footage win.** This feeds the theory book.
- **Recommended adoption order:** 1 Memory Lens (signature), 2 Colour Isolate, 3 Photo Depth on stills, 4 Hidden Answer (only when the answer is NOT said first), 5 AW Gold as the only accent; ~31-32 min/day at 3 Shorts/day (render measured + hands-on estimated). Waiting on his D1 (guess-card options), D2 (rebuilt artifacts verbatim only), D3 (entity colour in captions), D4 (entrances mid-shot on a word, exits on a V1 cut).
- **Hub viewed the reel at 1 fps** (`demos/work/hub_reel_1fps.jpg`): six labelled BEFORE/AFTER pairs; graphics in the low band above y1620; the Photo Depth still = Speed (his own teen photo, allowed) + an adult; no other child seen; no music bed. **Flag:** added SFX measure 16.6-21.7 dB under the voice peaks (`demos/work/qa.txt` § 4) vs the voice-first rule's ~8 dB, and his "clearly audible" SFX rule: raise them at build.
- **youtube.BLOCKED written 15:18:11 by this job** (bot page on MrWood mqb95FWRD5o, its own yt-dlp error; no calls after). It needs Affan's OWN probe before the hub clears it. aw-theory-book told: downloads blocked, API + IG still fine, queue pulls. yt_api.py SESSIONS gained "aw-style-upgrade" (40 calls, 0 searches).
- **~16:30 ADOPTED by Affan: "All five in § A"** (typed in aw-style-upgrade, 11:18:04 UTC, origin human; hub-verified): Memory Lens, Colour Isolate, Photo Depth, Hidden Answer, AW gold as the only accent. Hub wrote **README § 14** (Proof Card left out pending D2; D4 flagged open, default = entrances ride the word mid-shot, never within a few frames of a V1 cut, exits on a cut; the SFX gap flagged for the first build). The § D module refactor was given to aw-style-upgrade: it may write ONLY `presets/youtube-shorts/abundance-wisdom/layers/`, with a parity render-diff of 4 demos. **No Short uses a layer until that lands.** D1-D4 are still his calls.
- **~16:35 LAYER KIT LANDED, HUB-CHECKED = PASS:** `presets/youtube-shorts/abundance-wisdom/layers/` (aw_layers.py, matte.py, still_depth.py, README.md), per-job spec (`demos/speed_spec.json`). Parity (`demos/work/parity/PARITY.txt`): lens 180, isolate 156, depth 123, reveal 189 frames, all bit-identical (PSNR inf), render-diff PARITY OK. git: only layers/ new + the hub's README/HUB edits. Photo Depth needs a job engine with card_assets() (only the Speed engine has it). README § 14 module line updated. Layers are now usable on the next AW Short.

## ▶ 5 Dec (hub): THEORY BOOK session started on FABLE (Affan's own ask): why we don't hit 1M every time
- **His words (this hub chat, 5 Dec), condensed:** not happy with progress; "we're just gassing each other up"; "pretty much none of the shorts since the Gary Oldman video reached a million views"; editing won't make us viral, a FUNDAMENTALS gap will; the dream = 3 Shorts/day at 1M+ each, ~$500-600/day (~$15-18K/month) vs ~$1,100/month now. Study Bolt Motivation, "music media"/"peaks motivation", "Hall of Game", the NBA Shorts channels and other big money Shorts channels on YouTube and Instagram; "launch a new research session on Fable"; a whole theory book, fact-checked, referenced, backed by other channels' winners; then make today's Short from it.
- **Dispatched:** aw-theory-book `local_d938b41f`, model switched to `claude-fable-5-2` by the hub (start_session can't start above Opus, so the first turn was a 1-line "ready"; the hub sends "go" after). Sonnet agents for every mechanical job, no Fable agents. Out: `research/aw-theory-book-2026-12-05/THEORY-BOOK.md` + evidence + summary + Sonnet cold read + today's pitch (text only; a NEW Sonnet build session after his OK). It must test our own rules (VIRAL-BAR, PITCH-CHECKLIST, beat mining, replicate-winners) against the data, not trust them, and check his "none since Gary Oldman" claim against AW's own API numbers.

## ▶ 5 Dec (hub): STYLE UPGRADE session started on Affan's own ask (1M subs by end of 2027)
- **His ask (this hub chat, 5 Dec):** deploy an Opus session to make AW Shorts more creative, polished, "exquisite": layers of motion graphics and visual effects ADDED to the base style, theme unchanged, inspirations from other channels in the AW style, so viewers feel pushed to subscribe. 544,000 subs now -> 1M by end of 2027 (456,000 to go, ~1,250/day, ~417 per Short at 3/day). He likes the recent Speed edit (`projects/speed-bought-mom-a-house/`).
- **Dispatched:** aw-style-upgrade `local_206ff0f9` (Opus, research + real-speed demos on copies, no Short built, no Premiere). Out: `research/aw-style-upgrade-2026-12-05/` STYLE-LAYERS.md + demos/ + ADOPT.md. The hub applies preset changes only after Affan picks layers.

## ▶ 4 Dec (hub, ~22:15 PKT): HP FELTON Variant E text GATE = PASS (as text); NO PICK at 500K
- **Delivered by aw-hp-angle** `local_5861a948` (same asks as the ~20:15 entry). Text only, nothing built: `research/aw-hp-angle-2026-12-04/SEQUENCES-felton.md` § 3E. "Draco's Wig Made Him CRY 🥺" (5 words), ~31.7 s: film "Scared, Potter?" -> duel "Scared, Potter?" -> W (the wig going on, then the wet-eyed close-up, VO "Seeing myself with blonde hair again, I just cried.") -> debut roar -> HSC question -> "breaking down". Beat 4 ("never have believed you" + curtain) out. **Locked 90K, 25K-450K, P(>=500K) 0.05**; A stays runner-up at 75K.
- **NOT max effort yet (stated):** the confession's tone not heard (G3; E carries two emotion lines, so a light confession hurts E more than A: ear-check first at build, fall back to A or D); the wig beat's IG count unread (Felton's reels tab froze his Chrome twice, 21:07 and 21:14; not a block, no flag); the wig line not searched on YouTube (25/25 cap); the Scorpius actor's age unverified (E drops the curtain shot he is in).
- **Hub-checked:** the quote in `asr/E8jq_0-61.wav.words.json`: "Seeing" 41.407 ... "cried." 43.953, next word "I" 44.374, so the 41.36 -> 44.05 audio cut is clean. 785,723 matches the earlier hub check of `api/v13.json`. **Picture, rendered by the hub through the delivery crops** (1.6x, scale 1728x3072, x380 / x420, y0) over the used spans E8jq file 8.783-9.683 and 10.733-12.523: bottom 200 px every 2nd / 4th frame = shirt, cape and neck only, NO burned-in subtitle (`frames/hub_wigE_place_bottomband.jpg`, `hub_wigE_close_bottomband.jpg`); full crop (`hub_wigE_place_crop_full.jpg`) + the session's all-frames sheets = Felton, the adult stylist, blurred adult crew behind (one filming on a phone). **No child.**
- **Flag:** the close-up is SMILING with wet eyes, not tears; the title says CRY. The SEQ names that promise gap in its 5K pre-mortem and keeps the grade/speed honest (no slow-mo, no push-in). Affan's call.
- **Pacing slip (its own pull, disclosed):** it killed its own `pull_felton5` pace.sh (pid 37056, started 21:03:11) at ~21:05 to skip 5kz 240-373; that process was the youtube.lock HOLDER in its post-download 180 s cooldown, so the lock released early and the E8jq request went out ~113 s after the previous pull ended (pull.log 21:05:17). rc 0, no bot page, no flag. **Rule for every session (LESSONS candidate):** pace.sh holds the lock DURING its cooldown sleep, so never kill a pace.sh to cancel a batch; let the running pull + cooldown finish and stop the batch script between pulls.
- **His calls:** E or A (or D); cut his "Yeah, kind of."; the hook text "Draco's Wig Made Him **CRY**" (in at 1.4 s, out by 5.7 s, never over the stage roar). A frozen Instagram tab may still be open in his Chrome.

## ▶ 4 Dec (hub, ~20:55 PKT): "Speed Bought Mom A House" FINISHED (STOP 2) HUB-CHECKED = PASS except ONE caption block for his ear
- **Delivered by speed-house-raw-build** `local_7a15faf2` on his Tella walkthrough + "start the build" (13:33:20 UTC, origin human). `projects/speed-bought-mom-a-house/DELIVERY.md` (his 8 open calls), `BRIEF.md` (his walkthrough, item by item). Code-built from a read-only read of his sequence; his Premiere was never written or saved.
- **Tech, hub-run:** sha256 `031ceabb…c840` identical at `X:\Claude Projects\Exports\Speed Bought Mom A House.mov`, `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\` and `outputs/`; 1080x1920, 60 fps, h264 62 Mb/s + PCM 24-bit 48 k, 32.82 s; -14.0 LUFS, peak -1.8, LRA 2.3.
- **Style + his walkthrough, hub contact sheet** (`proof/hub_final_2fps.jpg`): AW kit present (Topaz, AW captions with gold/red keywords, letterbox glow bars, cards with glowing edges on a blurred ground, 2 subscribe pills, no end screen, no music bed). His items: six-figures hook + gold meter (1), slot A young Speed + dad card (3), letterbox + JULY 4, 2022 lower third (4), his cuts (2, 5, 6), the dad car + dad house lines (7), new moves (10) = done. **Not done, flagged honestly:** slot B (Speed + mom) and C (mom at the new house), no verified real picture (lead DPbobYMiJUO unconfirmed); dad's house/car picture none (the 2022 Mastro's dinner photo instead). Face cam over 4 s twice (3.4-8.2 with a push, 19.9-25.3 because B fell back). $20 framing consequence noted once.
- **Chat column (slur):** off in every final band frame the hub pulled (`proof/hub_fw_band_final.jpg`, 11.6-17.3 s). Minors: young Speed is his own teen photo (allowed); the dinner photo's strangers are far back.
- **Sync:** speech spans within 2 samples of source (build); hub cross-correlation puts span 6 at src = final + 125.0168 (corr 0.72-0.79) and span 5 at + 124.750 (0.991). Captions: 53 of 56 clean. **DEFECT (his ear): the block "I THOUGHT / IT WAS / OH MY GOD!" (14.57-15.73).** large-v3 of the fireworks source hears "I didn't know x3 -> Oh my God! -> Stop, stop, stop! -> Turn that stream off!" with NO "I thought it was"; small.en isolated agrees. The only "I thought it was" in that stream is Speed's line at src 146.06 ("...the poppin' ones, man", medium.en), outside the clip. The words came in through `captions/words_sbm.py` from the 14 Nov caption file (`captions_14nov_reference.txt` 17.433-17.767), so the 14 Nov Short may carry the same error. Energy on the final: a voiced burst 14.76-15.04, a gap 15.06-15.20, voice from 15.24; "OH MY GOD!" shows at 15.03, about 0.2 s off whichever burst is the scream. Default fix (on his word): drop "I THOUGHT / IT WAS", start "OH MY GOD!" on the scream's onset, caption-layer re-render only.
- **Disclosed by the build:** a quoting bug in its GPU wrapper let one batch run 19:25:50-19:29:01 without gpu.lock beside another session's large-v3 (finished OK); a leftover waiter of its own then held an empty lock 19:31:35-19:35:03 (removed by the session that made it). Fixed in `win/gpu_lock_run.sh`. The YouTube pull `uk1xnxKUnvw` went through pace.sh (transcript checked).
- **Lesson candidates (to LESSONS after his review):** caption words inherited from an earlier job's caption file are re-checked against THIS job's ASR of the exact span; a GPU-lock wrapper is tested once with a dry run before a batch.

## ▶ 4 Dec (hub, ~20:15 PKT): HP FELTON/DRACO text sequence GATE = PASS (as text); NO PICK at 500K
- **Delivered by aw-hp-angle** `local_5861a948` on Affan's own "No, find others" + "do ig beat mining and expand the story that will work" (12:52 UTC, origin human). Text only, nothing built: `research/aw-hp-angle-2026-12-04/SEQUENCES-felton.md`. Variant A ~33-35 s, "Draco's Actor Holds It BACK 🥹": film "Scared, Potter?" (2002) -> [stage "Scared, Potter?" only if the 1080 pull passes] -> Felton VO "the wizarding fandom flame would dwindle" over the official Broadway debut walk-on + roar -> "I would never have believed you" + the first-night curtain call -> Josh Horowitz (HSC, 26 Mar 2026): "Has this been emotional...?" -> "Hugely, hugely... I have to think of miscellaneous objects to prevent myself from breaking down." Fallback D (light end), B (Fallon "slimy pr*ck") third. Locked 75K, 20K-400K, P(>=500K) 0.04. Bar line named first.
- **NOT max effort yet (stated):** the stage half of the hook (1080 `DAiOcdPh7wY` / duel `9AOsojprtPY` queued); other tellings unread (Today June 2025 "immediately cried" sits on today.com, outside the pull rules; `E8jqzwy84i0`, NBC `Q16d5o3KqRM` queued); the confession's tone unheard (silent rule); Scorpius actor's age unsaved.
- **Numbers, hub-checked:** Ug1vk4ve2h8 2,669,255, 9AOsojprtPY 1,564,287, E8jqzwy84i0 785,723, Q16d5o3KqRM 90,123, 5kzSnQmLWXM 739,918, the Fallon Shorts 4,114 / 1,334 / 139 (`api/v13.json`); DAiOcdPh7wY 3,694,324 (`v10`); IG DQ8B1XwDB34 29.4M / 1,773,782 / 331,012 and DRC5XI-kYEX 17.3M / 1,218,486 / 189,314 (`IG-MINING.md` 9-10, 112-113); HP non-Oldman 37,267-141,006 (`TEARDOWN.md` line 9).
- **Minors, hub-viewed:** the curtain call at its real crop x 466-1074, 13.16-15.20 (`frames/hub_curtain_crop_x466_13.16-15.20.jpg`): Felton, the Scorpius actor (adult build, Felton's height; NBC's title names Aidan Close) and adult ensemble only; the wide shots with a small girl in a grey pinafore sit outside the in/out. Debut 2.8-4.8 every frame + the balcony 6-9 s (`frames/hub_debut_balcony_6-9.jpg`): adults, the crowd small and unidentifiable (Bieber precedent). FILM = HP film cast (allowed). STAGE / DUEL: check when they land (the stage show has child performers, so every frame of whatever is pulled).
- **His calls:** build A or not; cut his "Yeah, kind of." (it softens the confession); B's "prick" only if B. Today's three all sit below the bar: Speed 130K / ~11 % (building), MJ hospitals 120K / 11 % (his version pick), Felton 75K / 4 %.
- **~20:35 1b (stage half of the hook) HUB-VIEWED:** STAGE `DAiOcdPh7wY` 1080 3.4-5.6 s (`frames/DAi1080_3.4-5.6.jpg`, `DAi1080_4.4_full.jpg`) and DUEL `9AOsojprtPY` 0-8 s (`frames/duel_0-8.jpg`, `duel_2.4-4.2_10fps.jpg`): only Felton and the adult Harry actor on a bare stage, child-free. STAGE 1080 is REJECTED for 1b (Felton small in a wide frame, hand at his face). DUEL has the close "Scared, Potter?" but a burned-in caption and only 480x854; the 1080 re-pull is queued (`pull_felton6.sh`, pace.sh rules). **The committed hook stays film -> debut** until a clean DUEL 1080 is in hand and viewed.
- **~20:55 DUEL 1080 landed (`dl/9AOsojprtPY_v1080.mp4`, 20:42) -> 1b BACK IN, HUB-CHECKED = PASS:** hook = film "Scared, Potter?" -> duel "Scared, Potter?" -> debut, ~34.9 s. Crop = scale 1440x2560, crop 1080x1920 at x180 y0 (1.33x); the burned-in caption sits at source y~1500 = 2000 scaled, below the 1920 window. Hub rendered the whole used span 2.30-4.00 through that crop: bottom 260 px every 3rd frame (`frames/hub_duel_crop133_bottomband_2.30-4.00.jpg`) = hand and coat only, no caption; full frames every 5th (`hub_duel_crop133_full_2.30-4.00.jpg`) = Felton only, child-free. Anchor vs prince_25s viewed: softer stage light, holds up. Fallback stays: drop 1b (~33.2 s) if it fails at build. Still waits on Affan's OK.

## ▶ 4 Dec (hub, ~19:16 PKT): `instagram.BLOCKED` written 19:09 by the Speed STOP 2 build
- **Its own words in the flag:** ONE anonymous yt-dlp request (no cookies) on `instagram.com/p/DPbobYMiJUO/` (a crowd clip, to check what Speed calls her) was redirected to the login page, "exceeded the rate-limit for accessing posts anonymously". His signed-in Chrome had loaded the same post normally a minute earlier. A correct stop and flag; the no-cookie media route is the hub's own pull ruling (line ~624).
- **Effect:** all Instagram work waits: MJ v4 max-effort B (9 shortcodes queued in `research/aw-mj-2026-12-04/work/IG-BEATS.md`) and the HP angle IG helper. Nobody re-writes the flag (pace.sh exits 75; aw-mj-dec4 loaded nothing).
- **Hub plan:** ONE spaced probe in his SIGNED-IN Chrome at >= 19:40 (30 min, as 2 Dec). If it loads normally, clear it. **Anonymous (no-cookie) Instagram fetches stay OFF for the rest of 4 Dec:** that route is the one Instagram limited.
- **19:41 CLEARED by the hub** -> `.locks/instagram.BLOCKED.cleared-2026-12-04`: ONE probe, his signed-in Chrome, own tab, `instagram.com/007/` loaded normally (profile header, 4 posts, no login form, no challenge); tab closed. aw-mj-dec4 told to close B (9 shortcodes) and aw-hp-angle told it may resume; the Speed build told: no anonymous Instagram fetch today, check DPbobYMiJUO read-only in Chrome or ask Affan by ear.

## ▶ 4 Dec (hub, ~19:15 PKT): MJ HOSPITALS v4 GATE = PASS with ONE REQUIRED FIX (beat 6 is not child-free at X=800); NO PICK at 500K
- **Delivered by aw-mj-dec4** `local_19fe7bdf` on Affan's own "do beat mining and expand the story thats our best shot" (12:58:27 UTC, origin human). Text only, not built: `research/aw-mj-2026-12-04/SEQ-hospitals.md` v4 (v3 kept in `SEQ-hospitals-v3.md`). "Michael Jackson SAVED This Boy 🥹", default 46.7 s child-free: Michael's hook -> Elizabeth Taylor on camera (PrimeTime 1995) -> Budapest window -> the nurse ("does that mean he's going to die? She said, yes") -> "I'm going to find a liver" -> "he has his life" -> Prince "My father used to go to children's hospitals" / "After he died...". Locked: 120K, 30K-600K, P(>=500K) 11 %; TIGHT 39.5 s (no Taylor) level; C (children shown, his call) 250K / 25 %. Bar line present: NO PICK at 500K.
- **NOT max effort yet:** B (33 of 40 IG posts) and E (1:1 anchor test of the PT crops + stage VHS, defined as the build's first step). Hub asked it to close B now.
- **Numbers, hub-checked against the named files:** Cr24l7LmD90 3,188,937 / VyFTT4-5Dd0 48,728,295 (`api/s07_v.json`); 1_E93kxMeXI 83,550, eWQp1E6ImY0 309,024, 9b4Q9r2_hV4 120,188 (`s09_v`); Y2JhDy2IEXg 149,556 (`s15_v`); s18 = 1 result, 401; Dc4P4-zTrID 1.1m tile / 190.5K / 19.1K (`work/IG-BEATS.md` line 60); DRM-tzzDELB 874k (IG-VIRAL row 37); base rate 2 of 17, median 108,105 (RESULTS.md line 427); BEST Dad 629,612, Skin 127,719, Doctor 28,632, Sister 21,219 (`work/posted-mj-2026.txt`). Small slips sent back: 3nvPaPhgm7Q sits in `s15_v` (not s16), follower count 2,141 (not 2,139).
- **Minors, hub read every crop:** beat 1 stage, beat 2 Taylor x285, beat 4 Michael 112 % x897 + Lisa Marie x420, beat 5 still, beat 6 3167.00-3167.48 x620, Hotboxin 2305-2331: child-free. **FAIL: beat 6's PHM 3190.00-3190.70 at X=800 (+ the 3190.25 still).** The boy in the blue "1" top hat stands just left of the crop: his yellow coat tails reach source x ~873 (3190.00-3190.24) and his hat x ~840 (3190.36-3190.60); face outside. X max is 832, so a shift cannot clear it. Proof: `proof/hub_beat6_x800_fullframes.jpg`, `hub_beat6_x800_edge.jpg`, `hub_beat6_x800_edge_ruler.jpg`. Fix sent: ~110 % with crop x 880-1440, verified per frame, or replace the shot; the "every frame child-free" claim corrected. **Lesson (again, after v2): a sheet of a crop at tile size is not proof; the hub zooms the crop EDGES at full resolution.**
- **~19:14 FIX HUB-CHECKED = PASS:** beat 6 is now PHM 3167.00-3167.50 X620 -> PHM 3190.00-3190.70 at 540x960 from X=900, y=0 (~112 %) -> the 3190.25 still at the same crop or tighter (27 px past the boy's coat at x ~873). Hub viewed `proof/beat6_x900_540x960_3190.00-3190.70_every_frame.jpg` (every 25p frame + the still) and `proof/beat6_x900_leftedge_zoom_every_frame.jpg`: Michael, toy boxes, crib bars and adults far back only. SEQ text corrected (beat 6 row, § 4 picture + minors rows name the X=800 failure, beat 3 lock >= 3195.44, s15 cite, the Farkas name as each source gives it, 2,141). It also told Affan itself that its earlier "every frame child-free" line was wrong. **v4 GATE = PASS**; B stays 7 posts short (Instagram flagged, below), E = the build's first step.
- **~19:50 max-effort B closed on count** (40 posts): 7 read after the 19:41 clear, signed-in Chrome + pace.sh, no block; those 7 carry likes/comments/shares/dates but no follower counts (`work/IG-BEATS.md` Close-out reads, e.g. CHuG33gj_SM 3,402 likes, CT375E5rGj7 2,099). No Taylor or Prince beat on Instagram. **Only E stays open (the build's first step).** Waiting on Affan: Taylor or TIGHT, length, children (C).
- **Build note:** beat 3's picture in-point never earlier than the 3195.44 frame (3195.40 = the dissolve from the crib shot; `proof/hub_beat3_inpoint_3195.28-3195.64.jpg`).
- **Flags for Affan (from the SEQ):** the 1995 PrimeTime clips come from the accusations interview (nothing about them heard); 46.7 s vs 31-41 s for every MJ Short over 100K since 25 Oct; version C (children) is his call; the PHM music bed under Michael (stem separation, A/B; no raw bed ships).

## ▶ 4 Dec (hub, ~18:30 PKT): Speed STOP 1 HUB-CHECKED; Affan answered HP ("No, find others") and MJ (expand the hospitals story)
- **Speed STOP 1** (speed-house-raw-build `local_7a15faf2`, `projects/speed-bought-mom-a-house/RUN.md`, `premiere/READBACK.md` PASS): "Speed Bought Mom A House - raw cut" in ABW11, delivered 8 clips, 33.45 s. **Edited after delivery** (18:07 read-only look, `proof/his_edits_1807.txt`): 10 clips, 32.07 s. Two pauses out of "I don't want to / maker put her out there / she made my career" (0.67 s + 0.28 s) and 0.43 s off the beat-4 end hold; no words removed. Treated as HIS decisions: the live sequence is the truth and STOP 2 builds from a fresh read-back of it.
- **Chat column (slur):** hub viewed `proof/fw_2b_full_frames.jpg` + `proof/fw_2b_chat_check.txt`: leftmost chat pixel x 1576, his framing shows source x 0-1540, 0 of 369 frames carry chat colour left of x 1545. PASS.
- **Sync: PASS** (`scratchpad/speed_sync2.py`, one full decode per file, no seeks, start_times honoured): all 6 placed P1/P2 clips, mezzanine vs the pulled 2160p section at the read-back in-point: audio lag 0.0 ms on all 6 (corr 0.986-0.997), video 0 frames at 20/50/80 % of every clip. The 2b fireworks clip is placed straight from `E_fireworks_room.mp4` (no mezzanine), so it has no conversion to drift. The first run (per-frame output-seeks on 4K VP9) hit its 15-min timeout with Python output still buffered and printed nothing: run long checks with `python -u` and one decode per file.
- **Disclosed by the build:** it issued a command lowering its own idle wait from 150 s to 60 s, to snap a 0.1 ms joint overlap while his sequence was open. The permission classifier refused it ("Undermining Oversight"); it did not run and no other route was tried. Hub rule: the idle guard that protects his Premiere work is never shortened. The overlap (beat 5 -> 6, one frame, ~29.03 s after his edits) is fixed only on his go.
- **Check by ear (his):** 2b "Turn that stream on / off"; beat 3 "to continue my" vs "continued my"; beat 1 "like... look mom, like". STOP 2 calls: a date/age label on 2b (marker only now), and the f-word bleep (captions write F*CK either way).
- **STOP 2 GO, his words** (speed-house-raw-build transcript `ec95f675-…`, 13:33:20 UTC, origin human): his Tella walkthrough `https://www.tella.com/video/ishowspeed-video-editing-tutorial-1chwek25` + "start the build". The build session is on it (the walkthrough is the brief). The hub gates the STOP 2 delivery with the HUB DELIVERY GATE, style first, his walkthrough rows checked one by one.
- **HP angle** (aw-hp-angle `local_5861a948`, transcript `70cfbd3d-…`, origin human): 12:52:22 UTC "No, find others" (Fred twins C1 = NO), 12:52:40 "do ig beat mining and expand the story that will work". Running: the IG helper on HP pages, Felton back as Draco on Broadway its strongest lead so far (its numbers are checked at its gate, not here).
- **MJ hospitals** (aw-mj-dec4 `local_19fe7bdf`, transcript `d58cbcb4-…`, origin human): 12:58:27 UTC "do beat mining and expand the story thats our best shot". v4 in progress in `research/aw-mj-2026-12-04/SEQ-hospitals.md` (v3 kept whole in `SEQ-hospitals-v3.md`): adds Elizabeth Taylor (1995), a second Prince line, the nurse's stakes line and Farkas as an adult (RTBF 2019), default child-free. The Farkas clip is queued on pace.sh and the IG beats are running. **Hub gate on delivery:** every tile read for minors (Farkas shown as an adult only), the bar line, numbers against the named API files.

## ▶ 4 Dec (hub, ~17:50 PKT): Affan OK'd "Speed Bought Mom A HOUSE 🥹" + the fireworks beat -> raw build started (Sonnet)
- **His words** (aw-speed-dec4 chat, 12:11:19 UTC, origin human, read by the hub in transcript `363b811b-…`): "this is good after #2 we add the fireworks bit where you can hear his mom screaming at him build the raw in premiere".
- **Build session:** "Speed Bought Mom A House: raw build in Premiere" `local_7a15faf2-db65-4efb-9175-0920212d2031`, claude-sonnet-5-5 at xhigh (hub checked), started by aw-speed-dec4. Brief `projects/speed-bought-mom-a-house/BUILD-BRIEF.md`: STOP 1 raw cut only, premiere.lock per window, NEW sequence, no save/export/downloads, silence, small.en CPU.
- **LEAD v2 (~33.4 s):** beat 2b = his own 4 Jul 2022 fireworks stream (`projects/speed-kicked-out-three-peat/mom/local/E_fireworks_room.mp4` 136.14-142.62, his 14 Nov framing: Scale 70.13, source x 0-1540), between "...around her house" and "at 15 I moved in with my dad". Re-locked 130K, 25K-1.5M, P(>=500K) ~11 %; still NO PICK at 500K. G4 worse: 2b is the 14 Nov 73K's own ~6 s clip.
- **Hub flags for STOP 2:** (1) chronology: the stream is July 2022 (Speed 17), two years AFTER the move at ~15, so placing it right before "at 15 I moved in" reads as the cause; the raw cut has no label (marker only), and any date/age label is his call; (2) the burned-in chat column carries a slur: the build checks every 0.5 s that it is fully off frame; (3) the f-word stays raw at STOP 1, captions write F*CK, a bleep is his call. Speed at 17 on his own stream = his 14 Nov ruling (OK).
- **Hub gates STOP 1 on delivery** (readback + sync + the 2b chat-column frames).

## ▶ 4 Dec (hub, ~17:40 PKT): Bieber "Why Justin Bieber Cried Onstage" STOP 1 raw cut HUB-CHECKED (readback + sync PASS); the apology picture is the risk
- **Delivered by bieber-cried-raw-build** `local_c5c1fe7d` (`projects/bieber-cried-onstage/RUN.md`, `premiere/READBACK.md` PASS): "Bieber Cried Onstage - raw cut" in ABW11, bin "Bieber Cried Onstage", 50.50 s, 1080x1920 at 60 fps, 13 clips, 10 markers, empty card slots C3 ("WHAT HE WAS FEELING") and C7 ("MTV VMAs · AUGUST 2015"). NOT saved (his Ctrl+S), nothing exported, Sequence 34 + playhead restored, premiere.lock released. Pulls: BBMA 2:00-3:40, VMA 4:50-5:48, Fallon 0:00-2:00 via pace.sh, HLS, no bot page.
- **Hub sync check** (`scratchpad/bieber_sync.py`, full decode, output-seek, every placed clip vs its section source at the read-back in-point): audio within 0.9 ms on all 13 (corr 0.83-1.00; the BBMA booing spans are the low ones); video within one source frame (-33 ms = the 30 -> 60 fps hold rounding), one -100 ms probe on the near-black HL frames where matching is unreliable.
- **Hub frames** (`proof/frames_first_mid_last.jpg`): Bieber only, crowds small and unidentifiable (no minors issue). **Risk: beats 4-6 (12.17-32.33 s, ~16 s = a third of the Short) are the Hollywood Life apology copy `0anNXXrIpxM`, 136x240 scaled 800 % and nearly black unlifted.** Affan called the 480p Paris upscale "so pixelated" today; this source is far smaller. STOP 2 options for him: lift + face-preserving upscale A/B'd against TODAY `yoykIaeMKdA`'s brighter crop (beat 4 only), or show the apology as a small phone-video window at near-native size over a dark frame (honest to the source, no blow-up).
- **By ear (open):** the extra "or" in beat 4; the "I, I, I" stumble kept in beat 2; "...for me, everything"; the short syllable before "last time" ("Or"). B1 has an 8-key pan: watch its first 2 s.
- **Waiting on Affan:** watch the raw cut in ABW11, Ctrl+S, and say how to handle the apology picture.

## ▶ 4 Dec (hub, ~17:15 PKT): aw-speed-dec4 LEAD "Speed Bought Mom A HOUSE 🥹" GATE = PASS (bar wording fix sent); all 3 of today's research = NO PICK at 500K
- **Its report** (`research/aw-speed-2026-12-04/SEQUENCES.md`, README, CANDIDATES.md, IG-LOG.md; pulls `yt/P1_1505-1635.mkv`, `P2_4320-4510.mkv`, `P4_2030-2225.mkv`, 2160p VP9 + en-US AAC via pace.sh 15:52-16:06, no block; the podcast audio came from the publisher's RSS, one fetch): NOT max effort yet (nothing heard by ear, music under the voice unchecked, no IG proof for the LEAD's beats, P3/P5 not pulled).
- **LEAD ~27.1 s:** Speed's $20 AdSense paycheck that "wasn't really clicking with her" -> "she didn't want that going on around her house" -> at ~15 he moved in with his dad -> "she made my career" (said earlier in the source, moved after) -> Emma: "Have you bought like a house?" -> "My first big purchase was I bought my mom a house." Hook card "HE SHOWED MOM A $20 PAYCHECK". Locked 120K, 25K-1.5M, P(>=500K) ~10 %. Backups: "Six Figures At 15 🤯" 100K / 8 %; "Speed Can't Buy Gum 💔" 90K / 7 % (IG `DggoVCkNdjG` 754k for its beat 2 only).
- **Hub checks:** numbers PASS (jILEEOB0nBU 11,329,511; xsrBYfWxdFE 6,656,181; Hi43ftkonaw 737,664; e-DYcpaCaTA 28,758,543; 4PMPoZNDSn8 109,701,394 in `api/v2_*.json`; comments 55,380 / 46,436 / 1,217 in the named JSON; DgfS2_eOT5f 7.1M in IG-LOG:9). Minors PASS (`yt/P1_sheet.jpg`: Speed, Emma, her ad read). Picture 4K studio, excellent. Repeat risk stated: AW's third mom telling, three weeks after the 14 Nov 73K.
- **Sent back (wording only):** open with "NO PICK at the 500K bar" (it used the old 150K line); state the beat-4 re-order; measure the pause levels silently for a music bed.
- **Today's three, side by side (all NO PICK at 500K):** Speed house 120K / ~10 % (fresh episode, post 5-6 Dec); MJ hospitals 80K / 7 % child-free or 200K / 20 % with the children (his minors call); HP Fred twins 70K / 7 %. Asked Affan which to build.

## ▶ 4 Dec (hub, ~16:50 PKT): HP C1 HOLDs answered -> GATE = PASS as a text sequence (still NO PICK at 500K, 70K / P 0.07)
- **Bar line:** `research/aw-hp-angle-2026-12-04/SEQUENCES.md` now opens "NO PICK at the 500K bar"; KVqLtG2FRJU reads 84,453 in both places; the beat-0 fan voice is noted (unseen, age unknown; a child's voice -> the hook card carries the question).
- **Anchor (hub looked at both sheets):** `anchor/sheet_full.jpg` = D-PwFbgoH58 FAILS (far, dark phone shot, soft heads). `anchor/sheet_sci.jpg` = nsK7MIWafSk (SciFiChick7, the SAME Dallas 2014 panel, 35:56, 58,956 views) is close and sharp, just under the Prince ABC anchor at a plain 1.78x crop: the new default picture, confirmed by a 2 s Iris test at the build.
- **Open, for the build only:** the Fred question is not located in the 36 min. Default (a): find it with paced <= 2-min sections + a fast ASR. Hub cap: audio-only sections first, stop at the first hit, then pull video only for the found span (up to ~18 pace.sh requests otherwise, ~1 h of pacing and a re-block risk). Fallback (b): D-PwFbgoH58 in a band over a blur + more on-set footage, 55K / P 0.05.
- **Usage:** 2 x 15 s samples via pace.sh, no errors; API aw-hp-angle 17/25, all callers 37/95.
- **Waiting on Affan:** build or not (no pick at the bar), and the Oldman Studio APV / viewed-vs-swiped.

## ▶ 4 Dec (hub, ~16:30 PKT): MJ HOSPITALS v3 GATE = PASS (child-free default verified); still NO PICK at 500K; his minors call decides it
- **v3** (`research/aw-mj-2026-12-04/SEQ-hospitals.md`, `proof/v3_default_labelled.jpg`, `COLDREAD-v3.md`): the 3229 bed shot is DROPPED (the boy's arm and toy); the hook span is cut to 3167.00-3167.50 (3166.50-3166.75 had a child's head at the right edge); the window span starts at 3195.50 (3195.00-3195.25 is a cot). Its note: the hub's tiles 8-10 in the v2 sheet were the balcony 3235-3241, already dropped in v2.
- **Hub minors check of every used span at 0.25 s = PASS:** 3167.00-3167.50 X620 (adults; a blurred background figure behind glass at 3167.50), 3190.00-3190.75 X800 (empty cots, adults behind), 3147.0-3147.75 X416 (Michael + Diana), 3195.50-3199.75 X416 (Michael + Lisa Marie), stills 3197.00 X700 / 3164.50 / 3199.75. Hub zoom `scratchpad/mj_v3_hook_zoom.jpg`.
- **Re-priced:** child-free moving picture ~6.7 s + ~15 s of stills: 80K, P(>=500K) 7 %. Version C (sick children shown, his call): 200K, 20 %. Gate: A and J closed, B (IG has no hospital results) and E (anchor by precedent) open. The SEQ header still lists J as open (stale line).
- **Build notes for later:** 3197.50 X416 is a magenta / washed frame inside the window span (a flash or a cut): check frame by frame; the Prince cut points come from a 0.25 s sheet; never HB 2332.08 ("I only did that for like three times").
- **Asked Affan:** may the hospital children be shown (version C)? The bar is still NO PICK, so building needs his OK either way.

## ▶ 4 Dec (hub, ~16:10 PKT): aw-hp-angle = C1 Phelps twins on Fred's death (70K, P 0.07) -> GATE = HOLD (bar line + picture anchor test)
- **Its report** (`research/aw-hp-angle-2026-12-04/SEQUENCES.md`, TEARDOWN.md, README, YT.md, IG.md; 5 paced pulls 15:21-15:40 with no errors; one medium.en ASR under the locks; usage 62 -> 64 %): NOT max effort yet (anchor test + gap noise floor not run, medium.en only, Supanova not heard, C3 video not pulled, other cast voices not searched, no third cold read).
- **Teardown:** the verdict + warm reversal alone is worth about Radcliffe's 141,006; Oldman's top comments answer Sirius's DEATH and fate (5 comments, 6,174 likes). Angle = a beloved character's death + the actor's own feeling + a second person inside the story (n = 1, a hypothesis).
- **C1 Variant A, ~33.6 s, "Fred's Actor Read Fred's DEATH 💔":** Dallas 2014 fan question -> James read Fred's death on a bullet train ("like reading... a friend of mine had died"; "ticket, ticket" / "dead, dead, dead") -> Oliver: the fan post that they wept and said "I love you" -> Oliver (Supanova 2013 audio over the official DH2 on-set footage): "James went to sleep and I left him on the floor because I went to lunch" -> James (featurette): "I fell asleep and woke up on my own on the stage." The beat 3 -> 4 cross-panel splice is stated. Backups: Variant B "Fred Fell ASLEEP Playing Dead 😅"; C3 Felton x Gambon Ferrari 60K / 0.05 (fifth telling; an English Short from 3 Dec); C2 Radcliffe on Sirius's death, a card ~50K.
- **Hub checks:** numbers PASS (Oldman 1,069,159, Radcliffe 141,006, Snape 37,267 in `api/v_hp4.json`; featurette 1,377,741; Dallas 73,789; Supanova 143,186; train Short 84,561; KVqLtG2FRJU 82,520 / 84,453 are two reads, use the later). Minors on frame PASS (`frames/dallas_0-120_sheet.jpg`, adults only); the beat-0 fan is heard, not seen, age unknown. Splice stated, meaning holds.
- **HOLD, sent back:** (1) at 70K / P 0.07 it must open "NO PICK at the 500K bar" (memory feedback-no-below-bar-pitches), with C1 named after; (2) run the anchor test NOW (a 1080x1920 render of beats 1-3 at the build crop vs the Prince ABC panel): the Dallas phone shot has ~200 px heads, so a face crop is ~4x, and Affan called the 480p Paris upscale "so pixelated" today. If it fails, find a better Dallas copy (1-2 API searches) or default to a wide / inset framing, and re-price.
- **Data point:** Bonnie "Movie Ginny Wasn't Her Fault" posted 2026-12-01 05:42Z, 36,801 at ~3.2 days (`api/v_hp4.json`; too early to call). **Ask for Affan (no file holds it):** the Oldman Short's Studio APV and viewed-vs-swiped.

## ▶ 4 Dec (hub, ~15:45 PKT): aw-mj-dec4 = NO PICK at 500K; lead HOSPITALS v2 GATE = FAIL (minors), sent back for v3
- **Its report** (`research/aw-mj-2026-12-04/SEQ-hospitals.md` v2, README, COLDREAD, work/POOL.md, work/IG.md): NOT max effort yet (B IG 17/20 searches + 18/40 posts, all 5 hospital queries "No results"; E anchor by precedent; A AW-SHORTS-NOW/RESULTS not re-read; J no second cold read after v2). Lead "His Son Went There Too 🥹" 34.6 s: Michael PHM 2003 VO ("as many hospitals as I do concerts... the press don't cover it") -> Farkas, Budapest 1994 -> Prince on Hotboxin ("after he died, I used to go to the children's hospital in L.A."). Locked: child-free 110K, P(>=500K) 10 %; children shown 200K, 20 %. Backups B1 Neverland Was Never Theirs 90K/7 %, B2 He Bled, He Cried 70K/6 %, B3 Bigi ET card. Usage 62 -> 64 %.
- **Hub numbers check = PASS:** DRM-tzzDELB 874k (`research/aw-mj-viral-2026-12-02/work2/IG-VIRAL.md:37`); VyFTT4-5Dd0 48,728,295, Cr24l7LmD90 3,188,937, tmYLb8kS0G4 595,908, eWQp1E6ImY0 309,024, 1_E93kxMeXI 83,550, vQ9tOCJWP3w 4,303,049 (its api JSON); BEST Dad 633,063 (`work/latest15-dec4.txt`); MJ since 25 Oct 2 of 17 = 12 % (WINNERS.md:32).
- **Hub minors check = FAIL:** its own `proof/phm_childfree_crops.jpg` ("exactly as rendered" in SEQ § 5) shows the little Budapest boy in Michael's arms in tiles 8-10 (face in profile in 9; the window shot = beats 4-5), and the bed patient's striped arm in tiles 6-7 (the 3229 shot it called "boy out of frame"). The "child-free default" is not child-free. Hub zoom: `scratchpad/mj_minors_zoom.jpg`.
- **Sent back (v3):** a labelled every-0.25 s sheet per used span at the exact crop; drop any span with any part of a child; re-count and re-price the child-free picture, or say it is not buildable; close A and J; correct its post to Affan (the sick children are OTHER children = his call; Farkas is ~36 now, as information). No pulls, no build.
- **Lesson candidate (LESSONS after v3):** a sheet named "childfree" is not proof; the hub reads every tile of the exact crop.

## ▶ 4 Dec (hub, ~15:20 PKT): YouTube CLEARED on Affan's own probe; Speed first in the queue
- **His probe:** he ran `yt-dlp --skip-download --print title "https://www.youtube.com/watch?v=l9obGdzeSD4"` himself and pasted the screenshot in this hub chat: it printed the title (WIRED, Freeman / Caine / Arkin). The deno n-challenge warning (`a.addOnDisposeCallback is not a function`) still prints, so DASH stays hidden: HLS formats only (`lanes/chat-only/lab-notes.md` 2026-11-26).
- **Flag:** the clearance note was appended and `youtube.BLOCKED` renamed to `youtube.BLOCKED.cleared-2026-12-04` (the 3 Dec 13:34 aw-nick-farewell block).
- **Told (pace.sh rules restated in each):** `aw-speed-dec4` (FIRST in the queue; 2-min sections only, never the whole episode), `bieber-cried-raw-build` `local_c5c1fe7d` (resume the paused VMA / Fallon / Billboard pulls of the approved build), `aw-hp-angle`, `aw-mj-dec4` (only what a candidate needs; on-disk first).
- **Not restarted:** the Joe Bart audio lead (`kTnh0xZ2oUA`, Nick Final Day; v5 already PASSED without it) and a 1080p Paris pull for MJ LAST Tour (waits on his Paris reaction).

## ▶ 4 Dec (hub, ~15:00 PKT): 3 research sessions started on his ask (HP angle, MJ, IShowSpeed Aspire episode)
- **His words** (typed in this hub chat): "deploy 3 research sessions one for harry potter and the harry potter sirius short is on 1m views now so definitely we can make harry potter work we just need to attack it from  the right angle one for MJ one for ishowspeed from this episode this is brand new https://www.youtube.com/watch?v=_Or7gHGYb9Q"
- **Started** (Opus 5.5 + advisor, research + text sequence only, STOP before any build; fresh, shared checkout):
  - `aw-hp-angle` `local_5861a948-faa6-4bc9-8ac0-cd96428948b7`, folder `research/aw-hp-angle-2026-12-04/`: why Oldman/Sirius (`avDFJMLKFxw`, 1,001,992 in the 2 Dec RESULTS block) won and Snape (~37K) / Radcliffe acting (118,483) / Bonnie did not; then one candidate per replicate route. Sirius Part 2 (rejected 26 Nov) and Watson v1-v3 are off the table.
  - `aw-mj-dec4` `local_19fe7bdf-ec59-40c2-9c32-ce19cb5fe79c`, folder `research/aw-mj-2026-12-04/`: builds on the 2 Dec teardown (`research/aw-mj-viral-2026-12-02/`) and its backups; avoids LAST Tour, Stevie, Father's Cycle, Daughter Said THIS, the 28 Nov sequences, MJ vs Speed.
  - `aw-speed-dec4` `local_38340b30-b380-4dc1-94eb-ed3e9826f7cf`, folder `research/aw-speed-2026-12-04/`: `_Or7gHGYb9Q` = Emma Grede's Aspire podcast, "What's Next for the World's Biggest Streamer? (IShowSpeed on Building a Media Empire at 21)", published 2026-12-03 13:58 UTC (hub API read, label aw-speed-dec4, 1 call). A story moment, not business advice. It may fetch the ONE official podcast audio file from the public RSS to transcribe while YouTube is blocked; picture waits for the flag. gpu.lock priority over the other two.
- **API:** labels `aw-hp-angle` / `aw-mj-dec4` / `aw-speed-dec4` added to `research/deep-research-2026-11-14/yt_api.py`, cap 25 each (75 of the 95/day total).
- **YouTube still BLOCKED** (`youtube.BLOCKED`, 3 Dec 13:34, aw-nick-farewell). The Speed episode's video needs Affan's own probe; on his "it worked" the hub renames the flag to `youtube.BLOCKED.cleared-<date>` and tells the three sessions.
- **The hub gates each delivery** (gate line, numbers from files, his words, minors, the bar) before any build session starts.

## ▶ 4 Dec (hub): MJ LAST Tour: Paris re-upscaled on his note; new file delivered, his reaction pending
- **His note** (verified, typed in mj-last-tour-build at 03:40 UTC): "the paris jackson video looks terrible so pixelated i said enhance it but preserve some of the human quality".
- **Re-delivered 09:13:** the same path, plus Exports and E: Final Renders, all three SHA-256 02a0f9f0…. The audio is identical; only her section changed. The old file is `renders/export_v1_blocky_paris.mov`.
- **The hub's own look** (`proof/report/paris_before_after.jpg`, three moments): the blocks are gone and her face reads more natural but softer. The revert is "full sharpen on Paris".
- A 1080p Part 2 of that interview would beat any upscale (Part 01 is on E: in 1080p); YouTube is still BLOCKED.
- Logged: LESSONS (the upscale lesson + the pending recipe); lab-notes (the when_mem.sh relative-path bug).

## ▶ 4 Dec (hub): MJ "LAST Tour 💔" STOP 2 GATE = PASS; ready for Affan's review
- **His release (verified by the hub as typed in mj-last-tour-build, transcript 305ab860, 3 Dec 18:15:42 UTC):** the Tella `affans-video-1e4tb3wq` + "also ive done some trimming so look at that as well". The same Sonnet session built it, since he gave it there.
- **File:** `projects/mj-last-tour/outputs/Michael Jackson's LAST Tour.mov`, 36.75 s, 2205 f at 60 fps, PCM, -14.0 LUFS. SHA-256 fe087a43… is identical in outputs, `X:\Claude Projects\Exports\` and `E:\Shorts\…\Final Renders\`.
  - It was built outside Premiere from his 23:14 save (34/34 clips, re-read live 03:45). Nothing was written in Premiere.
- **Hub checks PASS:**
  - ffprobe and the hashes;
  - BRIEF coverage of all 11 Tella notes;
  - the hub's own look at `proof/qa/halfsecond.jpg` and `childcover.jpg`: crowd cover all adults (one partly hidden head can't be judged, as the build says), flash frames covered, ends on "DEAD", glow bars on every letterbox, no child, no promo frame.
- **Flagged changes he did not ask for:**
  - Katherine letterboxed (revert: "full frame");
  - skin levelled before his grade (revert: "no levelling");
  - home-movie lip sync corrected;
  - one ghost frame held at 3.18.
- **His calls:**
  - CNN opens on the male host ~0.3 s ("hold the woman");
  - the title;
  - the O2 close-up looks painterly ("soften the close-up"; the hub recommends yes);
  - "50 SHOWS" carries 0.57 s onto the lectern;
  - the LONDON label runs through the dip.
- **Not verified:**
  - nothing heard by ear ("watch HIM perform", "really IT", "see you AGAIN", CNN's first word);
  - not watched in a real-time player.
- **Cost:** 58 → 60 % of the week. **Logged:** chat-only lab-notes (limiter latency in the caine and mj-son kits, Chronos flash ghost, 24p-in-25 clock, glock owner tag, waits outside the lock); LESSONS (3).

## ▶ 4 Dec (hub): Nick Part 3 STOP 2 v5 GATE = PASS; ready for Affan's review
- **File:** `outputs/aw-nickeh30-final-day-v5.mp4`, with an Exports copy (sha256 matches, 78030c4d…). 2234 f, 37.233 s; audio identical to v4; sync PASS 25/25. v4 is kept.
- **Lip fix:**
  - The cause was the grade (per-channel PRE sharpen + LUT saturation), not Topaz.
  - The sharpen is now luma-only on all 19 face shots.
  - Against the camera: lips 0.95-1.28x saturation (v4 1.18-1.95); redness a* at most +4.7 (v4 +26.8).
- **The hub's own look** (`v5_gate.jpg`: source / v4 / v5 on 14b and 12b; v4 / v5 on 2, Va and 8d): the lipstick outline is gone and the lips read natural. Valkyrae is unchanged.
- **Left for his eye:**
  - 6 shots sit slightly over the build's own limits: lips 1.23-1.28 on 2, Va, 8d, Vpb; skin 1.35-1.41 on small shadowed patches of 7a2 and 8b;
  - the 12b hue is 5° warmer than the camera (from the look LUT);
  - Vpa is a little softer;
  - colour was judged on stills only.
- **Still not verified:** large-v3 word check NOT RUN (RAM); the by-ear items ("So" 1.87, "I" 35.27).
- **His calls (unchanged from the v4 entry):** caption end-on-cuts, caption ON vs under the seam, beat 13 label/stats, the Valkyrae label over the slow-mo, bleep, 0.8x, the Day 1 pick.

## ▶ 4 Dec (hub): Nick Part 3 STOP 2 v4 GATE = HOLD on one face defect; v5 ordered (red lipstick-like lips)
- **Built:** `projects/nickeh30-final-day/outputs/aw-nickeh30-final-day-v4.mp4`, with an Exports copy (sha256 matches RUN.md, b89a9bab…). 37.233 s, 2234 f at 60 fps, -13.7 LUFS.
  - It was built in code from HIS trimmed sequence: a read-only read-back by id, 25 clips. 6, 8c4, TG1 and TG2 are gone by his cut.
  - The Tella read was 37.67 s; he trimmed more afterwards.
- **Hub checks PASS:**
  - ffprobe;
  - `v1/proof/sync.tsv` 25/25 OK (audio lag 0);
  - the hub's own look at `v1/proof/shots_1..4.jpg`: no child, no promo frame, no chat or viewer counts; the white and black frames are the house flash and dip transitions;
  - letterbox and seam lines per his notes;
  - Day 1 proved (`day1/prove_day1.json`, r = 1.000);
  - the Vpb still replaced by 0.8x real video.
- **Hub FAIL item, sent back:** Nick's lips render saturated red with a red outline on the green-screen shots (12b, 14b clearly; 8d, 2 mildly), and the source lips are natural (`lip_compare.jpg` in the hub scratchpad). Memory feedback-faces-never-flashed-out applies.
  - The STOP 2 session (local_2730c6e8) traces the stage, fixes only those shots, measures lip/skin hue against the mezz on every face shot, and renders v5. v4 is the fallback.
- **Not verified:**
  - large-v3 word check NOT RUN (4.8 GB RAM free); the medium.en stand-in matched 122-123 of 129;
  - by ear: the faint "So" at 1.87 and the short "I" at 35.27;
  - 14a>14b is a real head turn between takes, so no lock is possible.
- **Calls for Affan (RUN.md defaults):**
  - captions linger 2-7 f past cuts (end on cuts?);
  - caption base y1012 sits just UNDER the seam, while his 12 Oct rule says ON the line;
  - no DAY 1 label or stats card on beat 13;
  - the VALKYRAE · 29 NOV label over the Nick slow-mo;
  - sh*t not bleeped;
  - 0.8x;
  - his Day 1 moment pick.
- **Logged:** lanes/chat-only/lab-notes.md (5 tool findings + the lipstick check); LESSONS (3).

## ▶ 3 Dec (hub): Nick Part 3 STOP 2 RELEASED by Affan; the final build runs in a NEW Sonnet session; STOP 1 stood down
- **His words (verified by the hub as a human-queued message in the aw-nick-farewell transcript 13fbd373, 18:04:22 UTC):** "ive done some trimming in the sequence as well make sure to look at it also before you start the final build", sent with a 2:02 Tella review.
- **Notes:** `projects/nickeh30-final-day/TELLA-1.md`, gated PASS by the hub. His notes:
  - he trimmed `970b096f` by hand to 37.67 s, unsaved, opening on the truck split;
  - one universal caption base between nose and lip;
  - a white glow line at every split;
  - letterbox on his named single-panel shots;
  - a grade PER SHOT;
  - the Vpb green-screen still → the real video at 0.8x, keeping Valkyrae's audio;
  - beat 13 → a Day 1 first-stream split;
  - the Short ends on the motto as he trimmed it.
- **Build:** [Nick Final Day: STOP 2 final build](local_2730c6e8-4b77-4215-9702-ca1e4d8f4b4b), Sonnet, started by the research session from Affan's own turn (the 30 Nov rule). Step 1 is a READ-ONLY read-back of his trimmed sequence; his trims are decisions.
- **Hub addendum sent to STOP 2:**
  - head lock at the same-camera joins (STOP 1 measured up to 37 px), measured with SIFT or eyes, not the YuNet box;
  - full-decode time bases (31224.968);
  - 4 ms de-click ramps;
  - overlay edges on V1 cuts;
  - face cam at most 4 s;
  - CTA never on the chin of a close-up;
  - free RAM 2.8 GB at 23:10.
- **STOP 1 stood down:** the swap question is overtaken (the final build is a new render, not a write into his sequence). [nick-final-day-build](local_6a4215d8-137b-4031-b650-00e6bd164c87) was told:
  - no run_swap.py, no asr_when_free.sh or asr_diff.py;
  - no writes to his sequence or to RUN.md.
  - No waiter was running and no premiere.lock was held at the check.
- **Still open for Affan:** Ctrl+S in ABW11, which holds his Nick trims AND the MJ raw cut, both unsaved; the MJ hook-talk call.

## ▶ 3 Dec (hub): Nick Part 3 STOP 1 GATE = PASS with two items open; relayed to Affan
- **Build stopped 17:39 PKT** (nothing waiting or running). Sequence `970b096f-14d3-445a-aab4-f8ec272c1b04`, 55.45 s, 24 clips, read back PASS at 16:36 (not re-read since). ABW11 unsaved; an auto-save from 16:39:35 postdates the placement.
- **Hub checks:** READBACK.md verdict PASS; `proof/VERIFY_MEZZ.md` (all 24, audio lag 0); the hub's own look at `proof/sheet_05_V.jpg` (Valkyrae's face, then the buggy into the hikers and the penthouse throw over a dark blurred twin: adults, no gore, her face never with the kills); the build's sheets report no child, no promo frame, no burned caption.
- **Open item 1, clicks:** the timeline holds v1 audio whose hard cuts step up to 5.8x the local signal (likely audible). Click-free v2 is proved (`VERIFY_V2.md`: every cut steps 0, video bit-identical) but NOT swapped; `run_swap.py --go` needs his yes and refuses without the word check; untested in Premiere.
- **Open item 2, word check NOT RUN:** free RAM never reached 8 GB (peak 6.9 GB, 16:49-17:35) and the gta6-more-story ASR held both locks at 17:35, so `proof/joined_asr.json` is missing and the tight edges (2 in, 8a in, 12 out, 13 in, 14 out) are unchecked. It runs when Premiere is saved and closed (`bash premiere/asr_when_free.sh`, then `python -I premiere/asr_diff.py`).
- **Calls for Affan:** the click swap (yes / not yet); the length (55.45 s; TG out → 52.58; also 8d out → 51.02); Valkyrae in (fallback 47.24 s listed). Gates to say again: anchor test not run; nothing heard; own VODs not found for V and TG; cold read 5's fixes not re-read. Lock 70K.

## ▶ 3 Dec (hub): Nick Part 3 STOP 1 PLACED (55.45 s, unsaved); hub gate WAITS for the word check and the join numbers
- **[nick-final-day-build](local_6a4215d8-137b-4031-b650-00e6bd164c87)** placed "Family Friendly Nick's Final Day - raw cut" in ABW11 at 16:36 PKT (id `970b096f-14d3-445a-aab4-f8ec272c1b04`): 24 clips V1/A1, 16 markers. Read-back PASS; `proof/VERIFY_MEZZ.md` audio lag 0 on all 24; his Sequence 35 + playhead identical. RUN: `projects/nickeh30-final-day/RUN.md`. ~0.7 % of the week.
- **Research correction (the hub's gate missed it):** `v31225` starts at VOD **31224.968**, not 31225.963 (the research measured it with an input seek on an edit-listed mp4, r = 0.79; the build's full decode gives r = 1.000 + a mouth check). Beat 2 uses the true base. The hub's earlier entry repeated 31225.963. Lab-note by the build: section time bases come from a FULL decode.
- **Length 55.45 s, not 52.56 s (+2.89; about 1.6 s past what § 8's edge moves allow):** 8c's pauses cut less (words run longer on the envelope), 14a's drawn "And" (+0.46), 7b's voiced "now" (+0.26), the rest 0.05-0.12 s edge moves. Whole words kept. The listed shorter cuts: TG out → 52.58 s; then 8d out → 51.02 s.
- **Memory:** the warning reached the build after its window; free commit read 1.2-1.3 GB around it (Premiere ~29 GB, Photoshop ~6 GB), 3.6 GB at 16:43. Premiere responding; ABW11 still unsaved (file last written 15:52:58). The joined-A1 large-v3 word check waits for >= 7 GB free (`premiere/asr_when_free.sh`).
- **Clicks (build update ~17:0x):** the placed v1 mezzanines step up to 5.8x the local signal at hard cuts (likely audible clicks). v2 = 4 ms ramps on every hard cut (not on the 4 sample-continuous splits): every cut steps 0, 24/24 PASS, video bit-identical. **Built, NOT swapped**: the sequence is handed off, so the swap waits for Affan's yes (memory feedback-verify-before-done-no-late-writes); `run_swap.py` then also needs the word check passed, free commit >= 3 GB and his idle.
- **Same-camera head jumps (SIFT, px on 1080x1920):** 7a-7b 5, 8c1-8c2 24, 8c2-8c3 9, 8c3-8c4 26, 14a-14b 37; across beats 7b-8a 56, 8b-8c1 44 (weak fit), 8c4-8d 34. Head lock is a later stop.
- **Word check:** still waiting (needs free commit 7 GB + free RAM 8 GB; ~3.8 / ~2.6 now); the waiter gives up ~17:35 PKT.
- **Next:** Affan's yes on the click swap; the word check; then the hub gates STOP 1 and relays it.

## ▶ 3 Dec (hub): MJ "LAST Tour 💔" STOP 1 raw cut GATE = PASS; relayed to Affan (sequence UNSAVED; Premiere short of memory)
- **Placed by [mj-last-tour-build](local_c87afe9f-e48e-4826-b476-2cd97cc3fc30):** "Michael Jackson's LAST Tour - raw cut" in ABW11 (id `89aaf03e-9763-4c7d-b7f1-eb857c5537e7`), 48.0 s. V1/A1 9 clips, V2 2 (the J-cut holds), V3 2 CTA placeholders, 18 markers. RUN: `projects/mj-last-tour/RUN.md`. About 1 % of the week.
- **Hub checks:** READBACK.md (by id: every start, end and in-point within 1 frame, V1 == A1, 48.0001 s); `premiere/verify_mezz.json` (audio lag 0 samples on all 9, corr >= 0.999; picture within half a source frame); the hub's own look at `proof/s5b_child_cover.jpg` + `cover_head_check.jpg` (the boy in red never shows; the cover crowd is adults, one head half-hidden by a black object, adult-sized) and `proof/beat_1-2.jpg` (hook: Michael only, the flash frames covered, two stray hands of someone off camera).
- **Deviations (all measured, all in RUN):** word-end edges (Katherine out 28.93 / 41.84, London 48.90, CNN 113.955-119.02); a third PHM flash at ~311.2 covered; CTA 2 at y1582 (y1392 was Katherine's chin); 4 ms de-click ramps.
- **By-ear item 0 (his call):** the hook holds two stretches of talk the research words missed: tl 2.7-3.9 ("What are you setting up, though?") and tl 5.9-7.5 ("The main thing I love about touring is that", Michael's mouth near-still: likely someone off camera). Kept because they sit inside the specced span. Whose "I know" it is is also open (his lips stay closed, tl 0.9-1.4).
- **For STOP 2:** the hook is 17.7 s of one face in two angles, so it needs the face <= ~4 s treatment (push-ins, MG, captions) or a trim; the Paris label <= 3.0 s and Katherine's <= 2.9 s, or the CTAs move.
- **Memory:** Premiere 28.8 GB, free commit 2.1 GB after placement, ABW11 unsaved and open from an Auto-Save path. Affan asked to press Ctrl+S. nick-final-day-build told to check free commit before its window (hold under 3 GB) and to poll OS idle only while waiting.
- **Files:** 5 lessons into LESSONS.md (2026-12-03 MJ STOP 1); 2 lab-notes (`lanes/premiere/lab-notes.md`: quietgate status calls the bridge; memory before an import window).
- **Gates to say again:** nothing heard; the cold read covered v1.2 before its last 9 fixes; the middle beats are unproven on IG; lock 115K (30K-650K, ~9 %).

## ▶ 3 Dec (hub): TWO raw builds started on Affan's typed "build it raw": Nick Part 3 (A with Valkyrae) and MJ LAST Tour
- **His words, read by the hub in both transcripts:** "build it raw" in [aw-mj-viral](local_a3723ce1-13cb-48b4-b4b3-7d63aeba320e) at 10:31:52 UTC and in [aw-nick-farewell](local_7abae723-5bf7-4f46-a12d-a4359843e0d0) at 10:32:41 UTC (~15:32 PKT). Nick: he typed it under the v0.8 sequence instead of picking a button, so the build takes the default, **Variant A with Valkyrae, 52.56 s**; the 47.24 s no-Valkyrae fallback is listed, not built.
- **Running (Sonnet, shared checkout, one each, no second start):**
  - [nick-final-day-build](local_6a4215d8-137b-4031-b650-00e6bd164c87), started by aw-nick-farewell. Brief `projects/nickeh30-final-day/BUILD-BRIEF.md` (written by the research session, not the hub).
  - [mj-last-tour-build](local_c87afe9f-e48e-4826-b476-2cd97cc3fc30), started by aw-mj-viral from the hub's `projects/mj-last-tour/BUILD-BRIEF.md`. The hub's MJ card task_e27d4c2b was withdrawn (a duplicate).
  - They share `premiere.lock`: one waits for the other, never takes it over.
- **Hub gate on the Nick brief = PASS.** Every row matches SEQUENCE v0.8 § 2 (15 rows sum to 52.56 s; V's picture cuts 26.06 / 28.175; Vp face 12.27-15.00 then the 33140.5 still; CTA markers 21.14-23.94 / 40.04-42.84; labels `VALKYRAE`, `VALKYRAE · 29 NOV`, `TYPICAL GAMER · POSTED 2 DEC`). It carries the hub's checks: the kill crop x 610-2210 y 9-1431, the section true starts (31225.963), no downloads (youtube.BLOCKED still set), the honesty rules, and a sync check on every clip plus one joined-A1 large-v3 pass under the locks.
- **Open at delivery (say again):** anchor test not run; nothing heard; own VODs not found for V and TG; Joe Bart (`kTnh0xZ2oUA`) seen, not heard (not in A); cold read 5's fixes not re-read. Nick lock 70K (20K-300K, ~5 %); MJ lock 115K (30K-650K, ~9 %).
- **Next:** each build reports one line to the hub and STOPs; the hub gates each STOP 1 (readback, sync proof, frame sheets, his playhead/sequence restored, project unsaved) before it reaches Affan.

## ▶ 3 Dec (hub, shell 13:34): YOUTUBE BLOCKED AGAIN (bot page); flag `youtube.BLOCKED` written by aw-nick-farewell; only Affan clears it
- The hub-OK'd audio-only pull of `kTnh0xZ2oUA` (`-f 234-6`) got "Sign in to confirm you're not a bot" at 13:34:06 (`research/aw-nick-farewell-2026-12-03/clips/yt/pull_kTnh0xZ2oUA_audio.log`). The session stopped and wrote the flag, as the rules say. It was queue 10 of this job's YouTube queues today (`clips/yt/queue1.log` .. `queue10.log`), all after Affan's 09:15 clear.
- **Not cleared:** the hub never probes (its own probe was refused on 3 Dec); Affan runs his own probe, then the hub renames the flag. The same one pull waits in `tools/pull_yt_queue10.sh` in that job.
- **Effect:** the Joe Bart lead stays "seen, not heard" (by its frames, Joe on the STORY ending). It does not block Affan's OK of v0.8 or the build (every v0.8 source is on disk).

## ▶ 3 Dec (hub): NickEh30 Part 3 v0.8 GATE = PASS; relayed to Affan for his OK (nothing built)
- **v0.8** (`research/aw-nick-farewell-2026-12-03/SEQUENCE.md`; v0.7 kept): A 52.56 s unchanged in length; his actual kills now play as V's cutaway under Valkyrae's "the most insane sh*t I've ever seen" (execMethod 2.60-4.715: the buggy into two hikers, one off the cliff; nickCrazy 16.44-17.78: a woman thrown over the penthouse rail, his arms up). The fan painting moved to the ART add-back. No-Valkyrae fallback 47.24 s (keeps the penthouse throw with his own "Yes! We did it."). §0 maps every clause of his ask to beats. Fresh Sonnet cold read 5 (changed rows) applied.
- **Hub checks:** the hub's own silent sheet of the kill frames inside the shipped crop (x 610-2210, y 9-1431), 11 frames: adults only (two hikers, the thrown woman), no blood, no landed body, no burned caption, no cam/promo bar in the crop. Clause mapping read: the "streamer reactions on him ENDING it" clause is honestly "I couldn't find one", with what was not searchable listed.
- **Open lead:** `kTnh0xZ2oUA` (37 s Joe Bart Short, 2 Dec) was pulled video-only (the HLS audio id is `234-6`, a bare `234` matched nothing); by its frames it is Joe on the STORY ending. The hub OK'd ONE audio-only paced pull (`-f 234-6`); the session closes the lead. Lab-notes entry written (`lanes/chat-only/lab-notes.md`, 2026-12-03, HLS audio-id suffix).
- **Calls for Affan:** Valkyrae in (default) or the 47.24 s fallback; both thrown NPCs are women, under the voice whose "killing women" line we never use; the kills are from 1 Dec while Valkyrae's critique is undated (her face is never on screen with them). Lock unchanged: centre 70K, 20K-300K, P(>=500K) ~5 %. Title "Family Friendly Nick's Final Day".
- **Next:** his OK (or notes) -> a NEW Sonnet build session from a hub-written BUILD-BRIEF (method = the Nick Part 1/2 premiere folders), STOP 1 = the raw cut.

## ▶ 3 Dec (hub): NickEh30 Part 3 v0.7 ("Family Friendly Nick's Final Day") GATED: NOT relayed; sent back for ONE bounded round (v0.8)
- **v0.7** (`research/aw-nick-farewell-2026-12-03/SEQUENCE.md`): A 52.56 s (recommended), B 50.56 s, C 46.42 s; lock centre 70K, 20K-300K, P(>=500K) ~5 %. Its own MAX-EFFORT line: anchor test (build-side), nothing heard, own VODs not located for V / Joe / TG, cold read 4's last fixes seen only by the advisor.
- **Hub checks that PASSED:** every A / V / Vp / TG word re-read in the large-v3 files (exact); dates from the VOD epochs (Final Day 1 Dec 15:46:31 -> 2 Dec 01:01:52 UTC; Valkyrae 29 Nov 21:44:26, +1532 s = 22:09:58); the 14 VOD lengths sum to 535,848 s = 148.8 h; every number traced to its file; Part 1 / Part 2 folders: 0 hits for any source used here; the hub's own silent frame sheet of A's default beats: no child, the carried woman is an adult, the fan painting shows painted blood (already flagged).
- **Why it went back (request coverage + one lead):**
  1. Affan asked to "include his actual massacre bits"; A shows the body haul and the roll but no kill on screen (kills only in B's 10h and the add-backs; the penthouse throw was demoted for freshness alone). Ordered: kills into A with no added length (options: as V's cutaway under "the most insane sh*t I've ever seen", or a montage under beat 13), full-size gore/minors checks on every kill frame, and his ask mapped clause by clause in §0.
  2. `kTnh0xZ2oUA` ("Joe Bart Reacts To NickEh30's Terrible GTA VI Ending") failed on "Requested format is not available" (the n-challenge DASH bug, not a block): one paced 0:00-2:00 pull with the HLS formats (lab-notes 2026-11-26), plus one retry of the failed xQc / CaseOh Twitch clip listings. Wording to Affan: "I couldn't find one", never "none exist".
  3. Rulings sent: the Valkyrae pile-on rule was the HUB's 30 Nov guardrail (`research/aw30-gta6/PITCH.md` line 129), not his words, so she stays in the default as a flagged call; the face <= 4 s rule accepts an MG over the face (memory `feedback-face-cam-max-4s`); a fresh Sonnet cold read of the changed rows only.
- **Next:** v0.8 back to the hub -> gate (sheet any kill frames at full size myself) -> relay to Affan for his OK -> on his OK a NEW Sonnet build. Note: §7 of the SEQUENCE cites HUB.md lines 518 / 492 / 585; this entry shifts them by its own length.

## ▶ 3 Dec (hub): MJ "LAST Tour 💔" research DONE (v1.2, 47.36 s, all on disk); hub gate = PASS; Sonnet build PROPOSED (task_e27d4c2b) for Affan to click
- **His OK, read in the [aw-mj-viral](local_a3723ce1-13cb-48b4-b4b3-7d63aeba320e) transcript (03:59 UTC):** "this has potential But make sure that you do all your research possible before you build out the raw sequence I like this umm the 6th bit can just be a news anchor announcing that Michael Jackson has died and us just ending it there the 5th I'm assuming you will do the This is a tour ... with the red background ... so yeah this definitely has potential". The research is now finished, so the build is due. The session start was refused on a peer-triggered turn, so it is a card.
- **v1.2** (`research/aw-mj-viral-2026-12-02/SEQ-last-tour.md`, report `work2/HUB-REPORT-v1.2.md`): PHM "HELL" hook → "I love to tour" + laugh → Paris 2012 x2 → Katherine "10 shows / 50 shows" → O2 "This is it / final curtain call / see you again" → CNN "can now confirm from the LA coroner that Michael Jackson is dead" (end). Lock: centre 115K, 30K-650K, P≈9 %. The ends are proven on IG; the middle is not.
- **Hub gate:**
  - **Sources:** all 5 sources are on disk (PHM 1.63 GB, CAI0, KAT pull x2, O2 BScf 89 MB, CNN pull). CAI0 info.json = "Paris Jackson 2012 Interview Part 2". O2 = the 2009 O2 press conference.
  - **Reuse:** none. The Katherine Short used KAT 238-256 / 505-532; this one uses KAT ~33-50.
  - **Numbers:** the IG figures appear in the `work2/` files.
  - **Frames:** silent sheets `scratchpad/hub_tour_o2.jpg` and `hub_tour_cnn_kat.jpg`. The O2 boy (red Spider-Man top) is at 40.60-42.20, exactly the span the plan covers with the 34.20-35.99 adult crowd. The CNN span is adults: a split of the anchor box + an aerial crowd. Katherine is alone, with a burned subtitle bar on every frame (the SEQ already says to frame above row 784).
- **Carried into `projects/mj-last-tour/BUILD-BRIEF.md` (hub-written):**
  - the PHM white flashes ~300/~304 s INSIDE beat 1 (the SEQ does not list them);
  - Paris: the flash at 567.27, the JACKSONOLOGY bug and the subtitle check;
  - Katherine: framed above row 784 + head lock;
  - O2: the 18.60 start and the child cover.
- **Defaults for his open calls (alternatives go in RUN):** CNN at full width, cropped to rows 0-250 (all lower thirds + ticker gone; the 7:25 PM/KABC stamps stay); alternative = keep the "REPORTS: MICHAEL JACKSON DIES" lower third. No sharper CNN copy.
- **Pull log:** uZnAGx457O8 4:00-6:00 + 6:00-8:00 were pulled (6:00-8:00 at 09:27, before the hub's "no more guesses" message arrived), plus CNN QdvWhOjV-H8 0:17-2:17 and Katherine x2. No block signs. That source is now dropped.
- **Waiting on Affan:** click the build card (task_e27d4c2b). Then review STOP 1.

## ▶ 3 Dec (hub): NickEh30 Part 3 "ends his GTA 6 marathon" RESEARCH session started (Opus + Fable advisor; research + text sequence only)
- **His words:** "we can try to sequence out a nick eh 30 ends gta 6 marathon short make it emotional but funny the fact he got so much attention while doing all the things no one really excpected from him etc include other streamer reactions on him ending it and include his actual massacre bits but keep it sentimental type stuff". He attached a @scubaryan_ tweet (2 Dec), saved at `research/aw-nick-farewell-2026-12-03/ref/tweet-scubaryan-2dec.png`.
- **Session:** [aw-nick-farewell](local_7abae723-5bf7-4f46-a12d-a4359843e0d0), folder `research/aw-nick-farewell-2026-12-03/`. YouTube API lane `aw-nick-farewell` added to `yt_api.py` (cap 25). Bar = Part 1 82,785 (30 Nov count); Part 2 is unreviewed in ABW11. The brief carries the Part 2 lessons ("this is about nick eh 30"; check whose mic), callbacks vs re-use, faces labelled not blurred, minors, time words vs the 2 Dec farewell, and no build.
- **Next:** the sequence text comes to Affan + the hub; on his OK the hub starts a NEW Sonnet build session.

## ▶ 3 Dec (hub, later): YOUTUBE CLEARED: Affan ran the probe himself, it printed the title; flag renamed to `youtube.BLOCKED.cleared-2026-12-03`; aw-mj-viral sent a GO
- **His probe** (l9obGdzeSD4) printed "Morgan Freeman, Michael Caine, and Alan Arkin Answer the Web's Most Searched Questions | WIRED": no bot page.
- **Still live:** the yt-dlp n-challenge (deno 2.9.6, yt-dlp 2026.10.26) error "a.addOnDisposeCallback is not a function" hides the DASH formats. Workaround = HLS formats, `lanes/chat-only/lab-notes.md` 2026-11-26 (line 110). The session was told to use it, to leave the yt-dlp/deno versions alone, and to ffprobe the height and audio after each pull.
- **Progress (session report):** Katherine yL39PTF-xmk 0:08-1:32 pulled: 1080p, AAC stereo, offset KAT +7.974 s, frames clean. On-disk anchors FAIL (the TMZ doc has a TMZ bug on every frame). uZnAGx457O8 is a 20:39 compilation with no timestamps; one section (4:00-6:00) was pulled as cleared. **Hub OK'd a swap:** CNN QdvWhOjV-H8 0:17-2:17 (one 2:00 section, pace.sh) for beat 6, with no more guessed uZnAGx457O8 sections. The CNN bug/ticker is flagged for Affan's review call, not decided by the build.
- **GO order sent:** on-disk search first (beat 6 TMZ/Henry files, beat 4b Katherine picture), then yL39PTF-xmk 0:08-1:32 + 3:00-4:05, uZnAGx457O8 only if needed, Rj3Qy1qIpzA last. The session reports the final sequence text to the hub; the hub starts the build.

## ▶ 3 Dec (hub, shell 09:06 PST): LAST Tour 💔 OK'd by Affan in the session (relayed by aw-mj-viral, a PEER message); his changes: beat 5 = the O2 press conference, beat 6 = a news anchor announcing the death, END there; youtube.BLOCKED still SET
- **Source:** aw-mj-viral relayed it (Affan typed it in [that chat](local_a3723ce1-13cb-48b4-b4b3-7d63aeba320e)); he wants ALL research done before the raw build. The hub has NOT started a build: none is due until the research is done.
- **The session asked the hub to clear/retry youtube.BLOCKED: refused.** The hub's own probe was refused by the permission check on 2 Dec; that stands, and a peer's ask is not Affan's. **Affan runs the probe himself** (`yt-dlp --skip-download --print title "https://www.youtube.com/watch?v=l9obGdzeSD4"`); on his "it worked" the hub renames the flag to `youtube.BLOCKED.cleared-<date>` and sends the session a GO.
- **Told the session (on disk first, beats marked WAITING ON THE YOUTUBE PROBE, never NOT DONE):** beat 5 = `projects/mj-showed-his-mother/src/BScf_tZsiaw.mp4` (89 MB, on disk, checked); beat 6 = check `E:\Bullshit Folder\KIDS\We Exposed Who Really Killed Michael Jackson - TMZ Investigates*.mp4` and `E:\Bullshit Folder\Henry\` (La Toya on his death, the 2009 Memorial 4K) for a clean anchor line before planning the uZnAGx457O8 pull; beat 4b = Katherine audio on disk (`KAT_0_833.wav`), look for surviving picture before counting the pull.
- **Pulls the session listed (each ≤ 2 min, pace.sh, 180 s apart, AFTER the probe):** uZnAGx457O8 (anchor, may drop if on-disk works); yL39PTF-xmk 0:08-1:32 + 3:00-4:05 (Katherine picture); optional Rj3Qy1qIpzA (Paris "I love to tour").
- **Waiting on:** Affan's own YouTube probe; the session's final pull list after the on-disk search. Build flags from the 01:35 entry below still apply.

## ▶ 3 Dec (hub, ~01:35 PKT): Balcony Baby REJECTED ("nop not it"); round 2 DELIVERED = "Michael Jackson's LAST Tour 💔", centre 120K, P(>=500K) ~10 % (NOT max effort yet); hub gate = PASS on facts/sources, the finish needs 2 YouTube pulls
- **Affan, in [aw-mj-viral](local_a3723ce1-13cb-48b4-b4b3-7d63aeba320e) (3 Dec):** "nop not it", then "search ig for viral bits so we can make an extended story by gathering yt bits". The hub's pending "build or skip" is answered: skip, no build session. The hub had relayed a lead that already reached him on 30 Nov and was not picked (LESSONS 3 Dec).
- **The session's round 2 so far** (`research/aw-mj-viral-2026-12-02/`, README ▶ STATUS milestone 4):
  - Instagram harvest `work2/IG-VIRAL.md` (Sonnet helper, 41 loads, no block); bits grouped by story in `work2/CLUSTERS.md`.
  - **Lead v0.3 "Michael Jackson's LAST Tour 💔"** (`SEQ-last-tour.md`): PHM "I go through hell ... I love to tour" (on disk) -> Paris 2012 "I'm going on my last tour" (on disk, `CAI0wqlsL3Q`) -> Katherine "Mother, I don't want to do 50 shows" (audio on disk, picture NEEDS PULL) -> his O2 "see you in July" (NEEDS PULL) -> card "HE DIED 18 DAYS BEFORE THE FIRST SHOW". Locked centre 120K, P(>=500K) ~10 %. Sonnet cold read `work2/COLDREAD-tour.md` = SEND AFTER FIXES (8 fixes).
  - Backups: the fans (~7 %), the brothers' last show (~6 %). A last fresh read was running when it went idle; it will post "three stories" and report here.
- **Hub flags for the gate:**
  - Two beats need YouTube pulls while youtube.BLOCKED is still set, and the cold read says it doesn't ship without "see you in July" in his own voice.
  - Nothing has been heard yet (transcripts only); "him" vs "it" and the hook's first words are by ear at the build.
  - Paris at 14 = a public figure's own teen interview (OK by the minors rule); the PHM frames with blurred children (after ~340 s) are not used.
  - Its `tools/comments.py` ignored its argument and re-pulled every winner's comments twice (~78 one-unit calls). Small, but a tool bug. API: 15 of 25 searches.
- **Report (cross-session, 3 Dec ~01:30):** v0.3, about 43 s; the two cold reads say SEND AFTER FIXES (fixes applied); alternative title "His LAST Tour Never Happened 💔". Backups: "The Girl Who Hugged Michael Jackson 🥹" (~9 %, her own interview `ziCP6_IINds` needs a pull) and "Michael Jackson Quit His Brothers" (~6 %, sources not mapped). Pull list once YouTube clears: `BScf_tZsiaw` (53 s) or `1XPyoq9s-kA` (window a guess), `yL39PTF-xmk` 0:08-1:32, `Rj3Qy1qIpzA` (10 s), `ziCP6_IINds` (backup). Usage: weekly 44 % (41 % at the ask); 2 advisor calls, 2 Sonnet cold reads this round.
- **Hub gate:**
  - Sources on disk: PHM (E:\Bullshit Folder\Henry), Paris `projects/mj-the-dad-he-never-had/sources/CAI0wqlsL3Q/CAI0wqlsL3Q.mp4`, Katherine audio `projects/katherine-never-got-over-him/win/KAT_0_833.wav`.
  - Transcripts re-read and matching:
    - Paris medium.en 496.44-503.72 "...okay, so I'm going on my last tour and like we were really excited for him because..." and 558.36-567.46 "...actually watch it perform. So we were really excited".
    - Katherine `asr_KAT.json` 22.18-49.58, ending "He said, Mother, I don't want to do 50 shows" (48.04-49.58).
    - PHM `asr_PHM.json` 299.92-308.66 "I go through hell, I go through hell, okay I'll make it positive for you". "I love to tour" sits in a coarse 24 s ASR line (308.66-332.96), so it is cut by ear.
  - Card: 25 Jun to 13 Jul 2009 = 18 days (the rescheduled first show; the card says "first show").
  - Numbers: 14,905,614 = `-H8DW6-NNjw` in `api/d03.json`; IG 104m / 6.5M = `DX29CPQtjgG` in `work2/IG-VIRAL.md`.
  - Reuse: 0 of 294 AW titles mention tour / This Is It / hell (`api/uploads.json`). The AW cut files use This Is It only as context (Janet, Joe; Katherine v1's This Is It angle was replaced). Pre-August reuse of the "I love to tour" clip is unproven, so the session asks Affan.
  - Minors: no child on frame in PHM 284-318 or the Paris span (hub frame sheets); Paris at 14 is OK by rule. **Backup 1: the Munich 1997 fan's age is unknown, so check it before any build.**
- **NEW build flags from the hub's frame sheets (silent):**
  - The PHM hook span 298.9-308.7 is NOT one clean face shot: the source flashes white at ~300 s and ~304 s (the second over another shot).
  - The Paris beat 4 span (560.52-567.46) has a white flash at ~566 s, and her source carries a JACKSONOLOGY bug plus burned-in interviewer subtitles (one at ~558 s).
  - The build cuts around or covers all of these.
- **Blocker:** youtube.BLOCKED is still set, and the cold read says it does not ship without "see you in July" in his own voice. STOP 1 can build the on-disk beats (PHM, Paris, Katherine audio); the finish waits on the pulls (Affan's own probe clears the flag).
- **Waiting on Affan:** OK the LAST Tour text (or a backup), and say whether "I love to tour" was used before August. On his OK the hub starts a NEW Sonnet build session.

## ▶ 3 Dec (hub, ~00:30 PKT): MJ viral-angle research DELIVERED = "Michael Jackson's Balcony Baby Now 🥹", centre 150K, P(>=500K) ~18 % (NOT max effort yet); hub gate = PASS on facts/sources
- **aw-mj-viral report** (`research/aw-mj-viral-2026-12-02/`: README ▶ STATUS, WINNERS.md, SEQ-balcony-berlin.md, work/COLDREAD.md SEND AFTER FIXES, 13 fixes applied; 3 advisor calls; 9 of 25 searches + ~60 one-unit calls; IG 12 searches, paced, no 429).
- **Lead:** the Berlin 2002 balcony (Bashir pt 11, "I love my children ... not going to let him fall") -> Bigi, 24, at the *Michael* world premiere in Berlin (Apr 2026), in a red band made from the fabric of Michael's red shirts -> Prince: "This is my brother's idea" / "Whenever I gave my dad a hug, it was that fabric" / "carry a piece of him". About 37 s, every source on disk (buildable while YouTube is blocked). The balcony card reached him 30 Nov (130K / 15 %, not picked); new = the Berlin join + Prince's on-disk payoff.
- **Backups:** First Christmas (seasonal, a follow-up, ~10 %; he rejected a 5 Sep draft as "two stories stapled"); Paris "Neverland Wasn't For His Kids" (~12 %, held for allegation comments).
- **Hub check:**
  - All sources exist on disk (Bashir pt 11 on E:, ET `snMguJ8UuyI`, Sunrise `uNF0GMRPO1w`, the KIIS file on E:).
  - The hub re-read the ASR: Bashir 152.29 / 157.61 / 182.48 lines match `lw11.words.json`; KIIS offsets 1553.74 / 1576.08 / 1583.34 match `kiis_1544_1630.largev3.txt`; ET 51.68 "24-year-old B.G. and Prince, who's 29" and ET 0-5 s "Berlin ... the world premiere of the Michael movie" (info.json: Entertainment Tonight, 20260411); Sunrise 248.69-262.43 (ASR "coteroi" / "that fact" = corduroy / fabric, by ear at the build).
  - Ages hold (Bigi born Feb 2002: 9 months in Nov 2002, 24 until Feb 2027). Default cut has no minor on frame (the boy in the red tuxedo is cropped out); H-b (the real balcony footage, a covered baby) is his call and not on disk.
  - Small miss: the README ▶ STATUS still says "final advisor check comes next" although the report says it ran. The "pointer note in the shared notes folder" was not found by the hub (not needed).
- **RESULTS.md:** the hub appended the 2 Dec all-uploads block (294 uploads, 106 at 500K+, 30 MJ; Oldman/Sirius passed 1M: 1,001,992; the header's "4.1K day-one" video = Winnie COW 1,172,820) and the first-telling / child-voice read as a hypothesis.
- **Waiting on Affan:** OK the lead (or a backup) as text; on his OK the hub starts a NEW Sonnet build session.

## ▶ 2 Dec (hub, ~20:00): NEW research = Michael Jackson viral angle from the 500K+ winners (Opus)
- **His words:** "deploy a michale jackson research session and that session should read my previous winners aka more than 500k views to analyze and then come up with a viral potential angle".
- **Started:** [aw-mj-viral](local_a3723ce1-13cb-48b4-b4b3-7d63aeba320e), Opus, shares this checkout, `research/aw-mj-viral-2026-12-02/`. API label `aw-mj-viral`, cap 25 (added to `yt_api.py` SESSIONS + CAP; it parses). Budget ~4 % of the week.
- **Brief:**
  - Every 500K+ AW Short (MJ and non-MJ) from RESULTS.md, plus a fresh full-uploads API read. The 4.1K-day-one 850K video gets identified.
  - A pattern counts only if the winners have it AND the same-lane controls lack it.
  - It builds on the 23 Nov / 27 Nov teardowns, MJ-VIRAL-FACTORS, MJ-NICHE-AUDIT and the 30 Nov "🥹 form is spent" lane call.
  - Output: ONE pick + 2-3 backups as text sequences with P(>=500K), then STOP for his OK.
  - Not in flight: Stevie, Broke His Father's Cycle, Daughter Said THIS, the 28 Nov Culkin/Prince/Katherine sequences, MJ vs Speed.
- **Access:** YouTube downloads still BLOCKED (on-disk sources + API metadata only); Instagram via his Chrome + `pace.sh instagram`. The hub gates the report when it lands.

## ▶ 2 Dec (hub, ~09:00): NEW research = GTA 6 PC port drama compilation Short (Opus); Bieber apology only in 240p; Bonnie title + tags ready
- **His words:** "Can we also try to make a short on GTA6 PC Drama ... PC players have been trying to port the PS5 version over to PC some of them have seen success and a lot of videos have been made around this topic that we can ... acquire from these Youtube videos and compile them ... into a nice ... viral sequence So deploy a session for this as well".
- **Session:** "AW 2 Dec: GTA 6 PC port drama Short (research)" `local_679ccc14-0f51-433d-9b91-f2ee6ac8946f`, Opus.
  - Output: `research/aw-gta6-pc-drama/`; API label `aw-gta6-pc`, 25 searches.
  - It starts from his Afterhours video 48 research (`X:/Claude Projects/GTA 6/research/pc-drama-longform-2026-11-30/`, `pc-news-short-2026-11-30/`) and re-checks it for anything new.
  - Rules: report the drama, never teach it (no tools, links or how-to); SHOWN vs claimed kept apart; GTA 48 and ABW11 untouched.
  - YouTube is blocked, so the build pulls are planned only.
- **Bieber** (aw30-mjspeed relay): the HD ET copy shows the apology only as a small dark window, so beats 4-6 come from the only clean copy, 240p, soft and dark. The VMA, Fallon and BBMA-b sections wait on the YouTube block.
- **Bonnie:** the title + tags are in `DELIVERY-NOTE.md` (HP session): "Movie Ginny Wasn't Her Fault" (5 words, 28 chars) plus 4 alternates.
- **v4 card re-proposed:** "Buffett v4: head lock + in-between fix (Sonnet)" (task_a5c4c2c3). It covers the confidence gate, his v3b/v3c overlay pick (default v3c), the head lock, and a tear gate of 0 frames at excess >= 10. Card task_e052ff2e withdrawn.
- **CORRECTION (~19:45): v3b is a TEST build, NOT shippable.**
  - The flow in-betweens TEAR on fast hand / paper moves: a melted hand 8.68 s, a torn desk edge 7.98 / 6.52 s, ghosted hands 22.5 / 23.05 s. 15 frames at excess >= 10 and 40 at >= 6 of 2514, mostly in run a at 5-9 s.
  - The hub's cadence check (even/odd ratio) could not see them. Hub lesson: scan the WORST in-between frames at 1:1, not only the cadence.
  - The 14 %/s cap is NOT an AW number (it is from the Onyx / Scott Shawn Ryan note). Recent AW soft-curve builds run ~3.4 %/s on faces and 2.5 %/s on overlays. He got a second pair of real-speed clips (v3c, overlays at depth 0.93 / 0.945, ~3.5 %/s) to pick from.
  - v4 = v3b + a confidence gate in `interp_run` (RUN2 "ZOOM PLAN 2b": warp both, where err is high take the nearest unique frame, feathered) + his overlay-depth pick + the head lock.
- (superseded) **Buffett v3b built (19:26)**, `...STOP2 v3b.mov`, sha `b211aafe...db8b`; the hub first read the zoom fix as a PASS, but see the correction above. The head lock is missing.
  - Hub check, even/odd frame-diff ratio v3 -> v3b: Charlie overlay 0.76 -> 0.98; Warren 0.80 -> 0.95; face runs 0.71 -> 0.97 and 0.39 -> 1.00. Real in-betweens are in.
  - The biggest frame diffs sit at cuts and transitions.
  - Slide-out frames (2.80-2.93) show heavy motion blur, plus a possible double image on ~1 frame at 2.9 s: for his eye at speed.
  - Zoom rates (the builder's numbers): Charlie mean 8.7 %/s (max 14.3), Warren 9.1 (max 14.1). Audio md5 = v2 / v3.
  - He has real-speed clips of both overlays; his verdict is open.
  - Lab notes written (`lanes/premiere/lab-notes.md` 2026-12-02 CNBC / 29.97p).
  - v4 (the head lock on top of v3b) waits on his click: task_e052ff2e.
- **~18:55 correction:** the STOP 2 session had ALREADY written the zoom fix as **v3b** (rendering since 18:50).
  - The fix: flow in-betweens for every held-pair picture, both overlays included; RATE_CAP 14 %/s at the end of each layer; overlay depths 0.835 / 0.87.
  - Its measurement: the template's README "table" curve is a 51-66 %/s pop, a 4-6 %/s stall, then 21-27 %/s into the cut. That is the MJ "FIRED His Father" v1 pattern he rejected, so "our style" is a question for him (with the real-speed clips), not a rate to copy.
  - The v4 card is now "Buffett v4: head lock on top of v3b (Sonnet)" (task_e052ff2e); task_00d42df9 was withdrawn. The old session writes no more code.
- **His review of Buffett v3** (to the STOP 2 session, verbatim): "all looks good but zooms look janky and not smooth like our style especially in those charlie and warren overlays".
  - Measured so far: 30 Hz held pairs under the 60 Hz zoom (no in-betweens; Topaz ran `--no-fi`); the overlay push accelerates from ~3 to 20-26 %/s at the cut.
  - **ONE build, one writer:** the old session diagnoses only (plus his real-speed clip) into RUN2. The v4 card was re-proposed as "Buffett v4: smooth zooms + head lock (Sonnet)" (task_00d42df9); the head-lock-only card (task_98478542) was withdrawn.
- **Buffett v4 (the head lock) proposed as a fresh Sonnet session**, "Buffett v4: add the AW head lock (Sonnet)" (task_98478542). The STOP 2 session ran out of room; its cold-start spec is the top of `stop2/RUN2.md`.
  - The catch: at k 1.7778 a vertical pin exposes an edge, so mirror or clamp.
  - Waiting on his click, as is "Caine STOP 2 build" (task_b187242b).
- **Buffett v3 (v2 + Topaz Iris x2 on 17 face shots, 938 unique frames, no watermark; zoom floor 0.67 on two long layers) HUB GATE = FAIL on ONE style item: NO HEAD LOCK.** `...STOP2 v3.mov`, sha `b6a817a9...e27a`.
  - The rule: memory head-steady, 8 Nov, "Always head lock + Topaz + 60 fps on AW code builds".
  - Measured (YuNet, the final, same-camera joints): 7.45 dx -38; 22.10 dw -47; 23.13 dx +74; 23.48 dx -58; 28.92 dx +53 (px).
  - Everything else passes: the Topaz A/B is clearly cleaner (slightly smooth); audio = v2; timing 0 frames on the unchanged layers; captions median -0.008 s vs word starts (CapCut layer, 2 frames ahead by design).
  - Sent back for v4 = v3 + the AW head lock on the same-camera runs (his framing as the anchor, calm, joint steps <= ~8 px), nothing else. Nothing goes to Final Renders before his OK.
- **Buffett STOP 2 v2 built after he REJECTED v1** ("...the whole video looks absolutely horrible...": hook unasked, a smoothstep slide, ~no zooms, pixelated, no caption morph, captions on the overlay faces). LESSONS 2026-12-02.
  - v2 = `X:/Claude Projects/Exports/Buffett Still Called For Charlie - STOP2 v2.mov` (sha `3c15d4b4...ab75`): hook off, ease-out slide, README depths (floor 0.75), CapCut morph, overlays lifted 140 px, news letterboxed. Still NO Topaz, so it fails gate item 1.
  - The hub told the STOP 2 session to run Topaz Iris x2 on the face shots now (house engine, local, no credits; watermark test frame first) -> v3 -> hub gate, style first.
- **(v1, superseded) the hub's "Buffett STOP 2 HUB GATE = PASS" was WRONG:** item 1 failed (no Topaz, no CapCut pass), and he had already rejected v1. The sync numbers below were measured on v1 (`X:/Claude Projects/Exports/Buffett Still Called For Charlie - STOP2.mov`, sha256 `8230235c...5d8f`; ONE copy, X:\Exports only). Built on HIS 41.9 s cut from his Tella `affans-video-5cmmbw0n` by aw-buffett-stop2 (Sonnet, Fable advisor x3).
  - **Tech:** h264 1080x1920 60 fps, 2514 frames = 41.900 s, PCM 24-bit; -14.0 LUFS, -1.6 dBTP, LRA 3.0.
  - **Sync** (`scratchpad/buffett_sync.py`):
    - Final audio vs mezzanine: +6.9 ms on all 22 pieces (the mix chain; corr 0.88-0.98).
    - Mezzanine vs the CNBC pull by PTS: audio 0.00 / +0.06 ms.
    - Picture: each mezzanine frame shows the CNBC frame in effect (matched source PTS - target = -24..+5 ms, under one 30 fps frame) on slip, nodoubts, news and reel.
  - **Captions:** layer first frame = plan start (<= 2 frames).
    - vs the 10 ms voice rise: median +0.030 s; 6 rows read +0.15..+0.18, but every one of those rises sits inside the PREVIOUS caption's last word.
    - vs the whisper word starts, all 6 are +0.03..+0.07 s. PASS.
  - **Hub frame sheet** (every ~2 s): AW look, overlays letterboxed with glow bars at his two V2 slots, CTA after 10 s, the news with "1 DEC 2026", and the grey ending with "WARREN BUFFETT 1 DEC 2026 / CHARLIE MUNGER 28 NOV 2023" (Munger's date correct).
  - **For his eye:**
    - the hook "WARREN BUFFETT / DIED AT 96" runs over Greg Abel smiling (1.15-2.95 s);
    - the cropped chyron fragment under Becky Quick (his crop);
    - the disputed words "used to that/it" and "to know that / another";
    - one Tella line unresolved (185-205 s, garbled);
    - no music bed.
- **~19:55 Caine STOP 2 is running IN caine-raw-build itself** (the card task_b187242b was withdrawn, so no second builder).
  - The window is cloning a NEW sequence "He Saw Her On TV - STOP 2": head-locked fallbacks in S1 / S2 / S4, two letterbox photos (S3, E1), 19 V3 transition overlays, the news fade.
  - Gates green (idle 21 min, commit 12.5 GB). No save, no export. The hub gates the read-back when it reports.
- **~16:45 Caine STOP 2 is ready to start.** His Tella walkthrough (`tella_19ywa6qr`, "Classic Abundance Wisdom style") is resolved in `projects/caine-saw-her-on-tv/BRIEF.md`, with defaults Q1-Q5 and a cold-start build spec.
  - caine-raw-build ended at 96 % context.
  - The hub PROPOSED a fresh Sonnet session "Caine STOP 2 build: He Saw Her On TV (Sonnet)" (task_b187242b). The app requires his click, since it came from a peer's request.
  - Facts fixed by aw-caine: Caine is not in Arkham Knight (Alfred is voiced by Martin Jarvis); his Alfred is only in Nolan's three films.
- **15:56 Caine BBC line PLACED; hub gate = PASS for a raw cut.**
  - His answers, relayed by aw-caine: "Line only", then "put the bit in"; the idle gate was skipped on his explicit order.
  - Read-back: V1 + A1 news clip at 37.55-42.35 s (+8.3 dB); END 42.35 s; no card (his deletion stands).
  - Hub diff vs `readback_before_news.tsv`: his 21 V1 + 21 A1 clips identical except the disclosed 0.1 ms tick on the last clip end (37.5501 -> 37.5500).
  - The news audio was proven earlier (0.00 ms); lip-sync is not proven.
  - **He presses Ctrl+S** (ABW11 last saved 15:19:08).
- **Caine news sentence, staged (not placed):** mezzanine `news_bbc_USnpKzC9tN0_s1.667_v1.mov` (4.8 s, 1080x1920 60 fps, 16:9 over a blur fill, +8.3 dB = -17 LUFS).
  - Hub check: mezzanine audio vs his source file, full decode, +0.00 ms (corr 1.000).
  - Lip-sync not proven (mouth leads the voice +48 / +63 ms, r 0.19 / 0.28).
  - HOLD until his answer on the card.
- **~15:40 Caine after the kill (hub-verified):** the killed window never reached placement.
  - The 15:35 read-back (`premiere/readback.tsv`) vs the 13:23 one (`readback_after_card.tsv`): the card clips (V1/A1/V2) are GONE, the CARD + END markers sit at 41.05 s, and V1 clips 5+ are re-trimmed ~2 frames.
  - That is HIS hand on the timeline (his active sequence was the Caine cut at 15:33), not the kill: `place_news.jsx` would have removed the card only at its placement step, which it never reached, and it never trims V1.
  - Nothing placed; the lock was released. The BBC line is built ("...has died. He was 93", not lip-proven). aw-caine asked him: BBC line with or without the card after it?
- **15:33 INCIDENT, a cross-session kill** (reported by aw-buffett itself): its `kill 51225 51226` (msys `ps` pids) hit caine-raw-build's `run_window.py --run-news`, 6 s into its Premiere window.
  - Hub check at 15:35: no run_window / place_news process alive; `premiere.lock` still holds caine's owner line (its own to clear).
  - caine-raw-build told: read back FIRST, find out whether place_news landed fully / partly / not at all, never place twice, report a partial state before any change, release the lock.
  - Rule added to `lanes/premiere/lab-notes.md`: kill only your own recorded PID, confirmed via Win32_Process.
- **Buffett, same report:**
  - His 15:19 save carries his own re-edit (rows 3-4 deleted, 41.9 s).
  - The armed shared-x fix fired at 15:32 and changed nothing (its clip was gone; positions read back unchanged; his sequence and playhead restored). Side effect: the Buffett sequence was active ~4 s.
  - **STOP 2 session:** "AW edit from Affan's Tella walkthrough (Sonnet)" `local_c4bd1b1c-0ffd-4251-8384-2b52330ca907` (name aw-buffett-stop2), claude-sonnet-5-5 (checked), started by buffett-raw-build on his Tella walkthrough. It builds on HIS cut. The hub gates its delivery.
- **~15:05 Caine news line placing.** His BBC clip gives the presenter on camera: "We are hearing that the actor, Sir Michael Caine, has died. He was 93" (4.8 s, no children).
  - He closed AME / Photoshop (free memory 1.7 -> 11.8 GB); the build's Premiere window opened at 15:05.
  - The hub gates it on the report (A/V sync of the sentence).
  - The hub's own memory slip: it quoted free RAM (5.1 GB), but the build gates on free COMMIT memory.
- **GTA 6 PC SEQ-A rewritten** after his review (the session's words: "you're right, it was a mess: too many cards, dates and creators packed into 40 seconds").
  - v2: ~34 s, four beats in date order, two voices, one picture + one short card per beat: hook -> CarterPCs runs it (card: leaked XBOX version) -> takedown notice (one hit, no voice) -> 2 days later multiplayer, ending on Asmongold or the top comment.
  - Two cold reads applied; old version in `v1/`. His question: "clear enough to build once YouTube clears?"
  - LESSONS waits for his exact words, not yet read in the transcript.
- **~13:40 Caine row 4b ENDS at rule (c): EMPTY, and the card carries the death.**
  - The second BBC call ("Michael Caine: A life on the big screen" `cq4gn9x6elw4o`, 87 s portrait, clean clock) is a narrated career montage: no presenter, and "died" / "93" are never spoken. It fails the selection test.
  - ITV's site is a UK geo wall (timeouts, stopped); Sky was 403.
  - The BBC files are unused under `sources/`; no Premiere change since the card at 13:23.
  - **Left:** BBC's YouTube bulletin `USnpKzC9tN0` (the presenter version) after HIS probe clears the flag. Then one pull, the selection test, and a by-name window into the 3.5 s slot.
- **~13:30 Caine row 4b, still EMPTY:**
  - BBC site video `c5pv9dr984jeo` (110 s, 720p50, pulled clean, no wall) FAILS the selection test: a reporter tribute package, no age spoken; its only death line names the children and grandchildren. Its HLS remux also has scrambled video DTS.
  - Sky's site answered 403 on a plain GET (stopped, nothing else tried). The family card is IN (READBACK-CARD PASS).
  - **Hub ruling:**
    1. ONE more BBC call on the article's embedded bulletin `cr89487pl9xyo` (he asked for "the bbc bit").
    2. Then the ITV News site.
    3. Then row 4b empty, with the card carrying the death until BBC's YouTube copy `USnpKzC9tN0` after his probe.
  - Mezzanine by full decode onto a CFR 60 grid (genpts); sync proven on the presenter close-up, or marked not lip-proven.
- **~13:13 PST his own go for a YouTube probe**, in the aw-caine chat: "Yes, probe YouTube". aw-caine tried ONE title-only probe; the auto-mode permission check refused it, as it refused the hub's, so nothing reached YouTube.
  - He runs the one-line probe himself. If it prints the title, the hub renames the flag (as on 1 Dec), after reading his result in the transcript.
  - The hub does NOT retry the probe itself.
- **~13:10 PST Caine: his words** (aw-caine chat): "build the raw cut already man i thought it ws done i just checked tehre is no news bit no family bit just the wif festory".
  - aw-caine asked the hub to probe YouTube. **The hub did NOT probe** (refused by the permission check before; it needs his own go).
  - Ruling: the BBC sentence comes from BBC's OWN site (bbc.co.uk/news video, ONE plain yt-dlp call, no cookies; fallbacks Sky News site, ITV News site), the same route as the 1 Dec BBC clip. The family card is made now.
  - caine-raw-build places both in a new by-name window and proves the sentence's A/V sync for the hub gate.
- **Buffett SEQ-A APPROVED for a raw build** (his words in the aw-buffett chat, ~09:25: "add it and build the raw now in premier"). Beat 9 = the Warren + Charlie two-shot from CNBC's 2023 highlight reel (no comment card).
  - "Reunited": no speaker said it on camera yet (YouTube since 1 Dec, the web, CNBC's full death-day tribute + report transcribed); comments only.
  - Build session: "Buffett raw build: Still Called For Charlie (STOP 1)" `local_cfc34567-bdf3-425a-aaf5-8f7dca16f8e8`, claude-sonnet-5-5 (checked), brief `projects/aw-buffett-tribute/BUILD-BRIEF.md`.
  - Sources: the CNBC archive + cnbc.com HLS only (`-copyts` / PTS mezzanine + a per-beat sync table), no YouTube.
  - Sequence "Buffett Still Called For Charlie - raw cut", bin "Buffett Charlie", in ABW11; no save, no export. It may queue behind Caine on `premiere.lock`.
  - The hub gates the delivery (per-beat A/V sync proof required).
- **GTA 6 PC drama research DELIVERED as text (~10:00):** pick SEQ-A "PC Players Took GTA 6 💀" (~40 s), locked 45K (10-200K), P(>=500K) ~4 %. NOTHING HEARD; the first line is "NOT max effort yet".
  - Runners-up: SEQ-B "Claude, Make No Mistakes 💀" 40K; SEQ-C "The 60 FPS Catch 😳" 25K. None clears the 150K centre (reported, not a kill).
  - **The arc:**
    1. Port gameplay (labelled UNOFFICIAL).
    2. CarterPCs: "in under a week with Claude code" (`5fALfyX7tno`, 4.17M).
    3. Take-Two: 3,007 repos (24 Nov), + 11 GitHub DMCA notices on 1 Dec.
    4. The two-player private build, then Asmongold's "Rockstar never stood a chance.." (`krMCDmf-OtE`, his own Clips channel).
  - **New facts:** the notices say the Xbox AND PS5 builds leaked, and the ports run the XBOX build (his "PS5" corrected). Best verified 25 fps; multiplayer still two players.
  - **Twitch:** 3 metadata listings only, no media (10 public VODs of 7.5-8.7 h, no clip of these moments).
  - **Hub flag for him:** the footage is of ports built on a LEAKED build while Take-Two files takedowns, so it carries copyright-strike risk for the channel. His call at the build.
  - Gate: advisor x2, a cold read (17 defects) + a narrow re-read (9), all applied. API 9/25. IG 11 searches / 8 posts. $21.50 = 0.98 %.
  - **His question** (in its chat): OK SEQ-A for a build that starts with the listen and comes back if a slot fails?
- **Caine STOP 1 PLACED (09:30); hub gate = PASS for a raw cut:**
  - "He Saw Her On TV - raw cut (research-copy picture)" in ABW11, unsaved: 20 rows over 40.87 s of picture, + B4b (BBC sentence, 3.5 s, empty) + a 4.0 s card slot. Read-back PASS.
  - **Hub sync:** mezzanine audio vs the research copy, full decode, 0.00 / +0.06 / 0.00 / 0.00 ms on 1a_1, T05, T12, T14 (corr 1.000).
    - Inside the research copies the picture leads the sound by ~12 ms by construction (forced keyframes at the section cut). That is under one 60 fps frame, but NOT lip-proven (the mouth correlation r < 0.2).
    - The clean WIRED re-pull at STOP 2 removes it.
  - **Hub frame sheet** (first frame of every piece): Caine centred in all his pieces; no minors. Freeman on 1a_2 (0.18 s), 1b_1 (1.48 s) and T11 (2.05 s).
  - **For his eye:**
    - the 0.18 s Freeman sliver 1a_2 (the source's own cut);
    - WIRED's autocomplete board under Freeman on 1a_2 / 1b_1, which reads "...how did michael caine and shakira meet";
    - the research-copy softness (~1.5-1.9 Mbps);
    - A1 at +6.4 dB (-17 LUFS) puts 250 samples (6 events, 5.2 ms) over 0 dBFS until the STOP 2 limiter (peak-capped alternative -0.8 dB = -24 LUFS).
  - **He presses Ctrl+S in ABW11.** STOP 2 waits on his review and the YouTube flag (BBC sentence, clean WIRED, the 1971 advert).
- **aw-gta6-pc:** the key spoken lines are Asmongold reacting (his clip channel's YouTube edits, 22-28 Nov, 4.5M / 3.8M / 3.0M).
  - **Hub ruling:** pulls from his OWN Twitch VOD/clip sections are approved (first-party; precedent: Kai/ARUUU during an earlier YouTube block).
  - Rules: locate the moments first; 1-3 pulls; plain yt-dlp, no cookies, sections of 2 min or less, one at a time, >= 180 s apart, spaced by hand (pace.sh has no Twitch kind). Never a sub-only VOD workaround; stop at the first 403 / 429.
- **Caine build asked once about a YouTube probe -> STAY BLOCKED** (needs his go). It places STOP 1 from the research copies, with row 4b (the BBC sentence) as a marked gap and the sequence name suffixed "(research-copy picture)".
- **Caine SEQ-A APPROVED** (his words in the aw-caine chat, ~09:04: "ok build it with the bbc bit"), with a BBC news sentence before the closing card.
  - Build session: "Caine raw build: He Saw Her On TV (STOP 1)" `local_94dd1abb-abd1-42c6-b262-1f59eda22864`, claude-sonnet-5-5 (checked), started by aw-caine. Brief `projects/caine-saw-her-on-tv/BUILD-BRIEF.md`.
  - STOP 1 goes into his ABW11: no save, no export.
  - Pulls once YouTube clears, one at a time: WIRED `l9obGdzeSD4` ~3:30-4:25; BBC `USnpKzC9tN0` ~0:00-1:30 (Sky/ITV as fallbacks); the advert `b44PDdtW0xY`. Until then STOP 1 uses the research copies, with the BBC row as a marked gap.
  - The hub gates the delivery with the full DELIVERY GATE (A/V sync of the re-encoded research copies included).
- **Waiting on him:** Buffett "Build this now?" and Caine SEQ-A (each in its own chat); Bonnie v6 review; Stevie + Nick in ABW11 (Ctrl+S); the YouTube probe at ~10:30.

## ▶ 2 Dec (hub, machine clock ~06:40): NEW research x2 = Warren Buffett + Michael Caine tribute Shorts (Opus); YouTube was UNBLOCKED on 1 Dec -> the waiting jobs told to go
- **His words:** "we need to deplpy a session for warren buffets death use bits from all youtubers and stuff make it emotional and also deploy a session for michael caine he passed away as well".
- **Sessions** (both Opus, research only). Step 1 in each: confirm the death from an official statement + a wire service, or STOP (hoax check). Then IG/Shorts proof, 2-3 variants with P(>=500K), Fable x2 + a cold read, key lines HEARD by ASR, and SEQ + PITCH. ONE question each; no build.
  - "AW 2 Dec: Warren Buffett tribute Short (research)" `local_af53db57-1e64-4e2e-ad26-78a5c447f094` -> `research/aw-buffett-tribute/`; API label `aw-buffett`, 25 searches.
  - "AW 2 Dec: Michael Caine tribute Short (research)" `local_c14a1e33-7d49-4166-83e0-7cd9a9a225a4` -> `research/aw-caine-tribute/`; API label `aw-caine`, 25 searches. Child actors (young Bruce Wayne) and grandchildren are flagged and kept out.
- **YouTube UNBLOCKED:** the hub found `youtube.BLOCKED.cleared-2026-12-01` at 06:35. Onyx session R (`local_8632416b`) ran ONE probe on Affan's yes ("Yes, clear and build"); the file is dated 1 Dec 10:45 machine clock. The hub's probe question to him is therefore moot.
- **The waiting jobs, told at ~06:40** (same pace.sh rules; pull only what's needed, as the two news Shorts share the queue):
  - Bieber build `local_c5c1fe7d`: pull and build to STOP 1 (his "Yes, build it" stands).
  - Bonnie `local_5d4fe095`: fetch the extra later-movie Ginny scenes -> v6 (overlay slots only, v5 otherwise unchanged; gate as before).
  - Stevie build `local_f2ea8991`: PULL beat 5 (`JyPCD13-LPo` 1:26-1:52) and make its mezzanine, but do NOT place it in ABW11 without his go.
  - Bond research `local_147ce7fc`: hear the SEQ-A YouTube lines by ASR (research only; SEQ-A still waits on his OK).
- **06:34 `instagram.BLOCKED` written by aw-bond:**
  - Its LOGGED-OUT built-in browser hit `accounts/login/?...&is_from_rle` on the Lazenby reel, which had loaded fine on 1 Dec. Per the hub's pull ruling, a login wall = flag and stop. No media was fetched.
  - aw-caine reports Claude in Chrome connected again ("Browser 1"), and its signed-in keyword grid ("michael caine shakira", 24 posts) loaded fine just before.
  - **Hub ruling:** the flag stays until ONE spaced probe at ~07:05 in his signed-in Chrome. If clean, clear it with a new rule: Instagram ONLY in his signed-in Chrome, through `pace.sh instagram`, 30 s apart, read-only; no more logged-out built-in-browser loads. All three research sessions told.
- **Bieber build, source gap on beats 5-6:**
  - Its findings: TODAY `yoykIaeMKdA` carries only beat 4 (he says an extra "or" vs the press quote; its picture is a dark low-res portrait phone clip). Fan montage `O6ZglDdrI08` is a dead end. Ellen is a talk-show segment.
  - Hub API check of the 2015 self-filmed apology uploads: `0anNXXrIpxM` Hollywood Life 1:42 HD 778K; `1i8mIwHJ_XU` 1:42 SD; `rCtQuKlqJOE` 1:43 SD; `gF1W2luUyhU` ET 2:13 HD; Ellen `2yaVKTI8d2E` 2:22 HD.
  - **Ruling:** pull `0anNXXrIpxM` whole first, then the SD uploads / ET as fallbacks; Ellen only if still needed. Use it for beat 4's picture too if it is the same video in better quality. Captions follow the heard words.
- **Bond x Pattinson DROPPED by Affan** (~06:40, typed in the aw-bond chat, relayed by the session: "this is very bad w can drop this idea").
  - aw-bond stopped only its own queued pulls (`youtube.lock` was held by another session and left alone). No ASR was run.
  - README and PITCH are marked DROPPED; CLAIMS.md has a "killed (Affan)" row. The BBC 2010 clip stays in `research/aw-bond-pattinson/src/bbc` (21 MB, X:).
  - The session asked him whether the topic or the sequence was bad. LESSONS gets an entry only once he says why (no invented lesson).
- **07:23 YouTube BLOCKED AGAIN** (aw-buffett, "Sign in to confirm you're not a bot" on `j3qiDOL5V4M` 1:22:30-1:24:30; flag written 07:26:01).
  - aw-caine's script re-wrote the flag at 07:26:04 by mistake; no aw-caine request reached YouTube after it.
  - Bieber and Bonnie told to stop and build with what is on disk.
  - **The flag stays until Affan says go.** The hub's own probes were refused by the permission check on 24 and 28 Nov; the 1 Dec clear came from his yes in Onyx session R.
- **Buffett research DELIVERED as text (~08:20):** pick SEQ-A "Buffett Still Called For Charlie 💔" (~50 s); locked 90K, P(>=500K) 9 %. The first line is "NOT max effort yet: Instagram partial, anchor test on beat 2 not run". It waits on his OK.
  - The arc:
    1. May 2024: his "Charlie? ... Oh, Charlie. I'm so used to it ... I'll slip again".
    2. A card for the one-more-day question (the asker is a BOY: card only, never on screen).
    3. "in effect, I did have one more day", then "...start meeting them tomorrow".
    4. The May 2025 standing ovation, then a card 1930-2026.
  - **Proof:** YouTube 7.95M / 559K / 250K / 426K; IG 4.8M + 2.1M likes on the slip.
  - **Runner-up:** SEQ-B (kindness + CNBC anchor), est. 55K.
  - The hub read PITCH + SEQ-A: the title has 5 words; no time words ("DIED AT 96", no "today").
  - **Route ruling (hub):** CNBC's own Buffett Archive (buffett.cnbc.com -> `cnbc-hls.akamaized.net` HLS, 1080p H.264, no login or cookies) is APPROVED as the first-party source for research and the build.
    - Rules: one stream at a time, >= 60 s apart, sections of 5 min or less, stop at the first 403 / 429 / geo block.
    - **Sync caveat:** its copy-mode input-seek on separate video and audio playlists can snap to different segments. The build pulls with `-copyts` and a margin, aligns the mezzanine by PTS, and proves each beat's A/V sync in its table.
  - API aw-buffett 21/25; ~3-4 % of the week.
  - **~08:40 SEQ-A updated on his word.** He pasted beats 1-6 as his order and wrote: "at the end we break the news with a news clip warren buffet dies at the age of somethign like that to end it hard".
    - The new ending (beat 8): CNBC's live break-in, 1 Dec, Becky Quick, BREAKING NEWS banner, HEARD: "Warren Buffett, the chairman emeritus of Berkshire Hathaway, passed away peacefully today at the age of 96." Pulled via the approved CNBC route with `-copyts`.
    - The May 2025 ovation is out. "today" is kept as the broadcast's own word, under a low label `1 DEC 2026` (time-word rule: dated, so it is honest).
    - Still 90K / 9 %. His explicit build OK is pending ("Build this now?").
- **Bonnie v6 HUB GATE = PASS** (`outputs/Movie Ginny Wasnt Her Fault v6.mov`, sha256 `22c0fd52...1c59` at all 3 paths; v4 and v5 kept):
  - **What changed:** O1 + O3 = two moments of ONE clean DH1 shot (official "Dumbledore's Will" `7qoHfKa-3pI`, 4K, no subtitles; film 7.55-9.90 and 11.00-13.57 s). The HBP Burrow windows (her lips moved, inpainted subtitles) are gone. O2/O4 = the DH2 epilogue, unchanged.
  - **Tech:** 1747 frames, -14.0 LUFS, -1.6 dBTP; audio md5 = v5's `e61ede67...`.
  - **PSNR vs v5:** < 40 dB ONLY at frames 157-294 (O1) and 815-965 (O3); everything else >= 40.1 dB; 1083 identical. So sync, head and captions carry over from v5.
  - **Hub frame sheets** (edges +-5 frames, inside every 0.5 s): the dips in and out are clean, with no stray frame; Ginny's mouth is closed in both new windows; no burned-in text.
  - **For his eye:**
    - O1 and O3 are the SAME shot: TWO scenes in all (the DH1 kitchen, one shot used twice; the DH2 epilogue, two shots), not four. Corrected ~09:40: the hub first wrote "three"; the Bonnie editor's count is right.
    - Harry is in the right third of the band for O3's second half (~14.1-16.1 s); Ginny stays the lead.
    - No Topaz on the 4K DH1 shots.
- **Caine research DELIVERED as text (~08:00):** pick SEQ-A "He Saw Her On TV 💔"; locked centre 150K, P(>=500K) ~15 %. The first line to him is "NOT max effort yet". It waits on his OK.
  - `research/aw-caine-tribute/`; the hub read PITCH + SEQ-A. Title = 5 words.
  - SEQ-A ~44 s:
    - The WIRED 2017 `l9obGdzeSD4` coffee-advert telling, heard: the hook 3:34.9-3:48.1, then one take 3:50.4-4:22.0 ending "And we've never left each other since. And that's how I met my wife."
    - The closing card quotes the family statement with "..." so "this morning" never shows; then "Sir Michael Caine 1933 - 2026".
    - Hook card: HE FELL IN LOVE / WITH A COFFEE ADVERT.
    - Minors: none pictured; the 1973-74 baby photos and grandchild shots are avoided.
  - **Proof:** the story has 10 YouTube Shorts over 1M (32.8M top; one is a 1.7M re-cut of this very WIRED telling, a seen-it risk named). IG death-day Shorts on the same story: Juggernaut 53.1K likes / 5.6K shares in 6 h.
  - **Runner-up:** SEQ-B (Alfred, films only, unheard), 60K, ~5 %.
  - **Open:** the 1971 advert `b44PDdtW0xY` is unpulled; WIRED needs a clean re-pull (the research copies were re-encoded at the cuts); 60 Minutes AU unheard; no on-camera co-star tribute exists (Bale: none); no clean Jonathan Ross 2016 source. YouTube-blocked items become build-time pulls.
  - Gate: Fable x2, Sonnet cold read x2. API aw-caine 23/25. ~4 % of the week.
  - Its lesson (flag over-write) went into `pace.sh`'s header + lab-notes.
- **aw-caine progress (~07:40):**
  - The SEQ-A spine is in hand and HEARD: WIRED 2017 `l9obGdzeSD4` (official, 1080p), the whole coffee-advert story, ending "...and we've never left each other since."
  - Not pulled because of the block (build-time pulls): the 1971 Maxwell House advert `b44PDdtW0xY`, the 60 Minutes AU chapters, the TDKR cafe scene (Movieclips).
  - The Instagram pass is done in his Chrome (4 grids, 7 posts, no wall). It delivers to him after the Fable final and a cold read.
  - The flag file keeps aw-buffett's original line, restored by aw-caine after its mistaken overwrite.
- **Cause found and fixed in `pace.sh` (~07:35):**
  - The race: a waiter that had read a DEAD owner could `rm -rf` a lock another waiter had just taken over, so two pulls ran at once (aw-buffett 06:53:39). 30 min later came the bot page.
  - The fix: the take-over runs under a `.takeover` mutex and re-reads the owner inside it (a stale mutex is removed after 60 s).
  - Swapped atomically (`os.replace`), so running instances keep the old file; backup `pace.sh.bak-20261202`. `bash -n` OK.
  - Test (5 racing waiters on a stale lock, a temp copy): max concurrency 1, lock cleaned.
- **07:05 `instagram.BLOCKED` CLEARED by the hub** -> `instagram.BLOCKED.cleared-2026-12-02`.
  - The probe: ONE load in his SIGNED-IN Chrome, 31 min after the wall. `instagram.com/007/` loaded normally (profile header + 4 posts, no login form, no challenge). Tab closed.
  - **New rule:** Instagram ONLY in his signed-in Chrome, through `pace.sh instagram`, 30 s apart, read-only, in its own tab. NO logged-out built-in-browser loads.
  - aw-buffett and aw-caine told.
- **Warren Buffett death CONFIRMED** (aw-buffett): Berkshire Hathaway release `dec0126.pdf`, 1 Dec 2026, aged 96, "passed away peacefully"; AP + Reuters. No cause or place stated.
- **Michael Caine death CONFIRMED** (aw-caine): family statement and agent Toni Howard, AP + Reuters. He died peacefully at his London home on the morning of Tue 1 Dec 2026, aged 93, with Shakira, his children and grandchildren there. No cause given.
- **~06:50 Stevie beat 5 media READY, NOT placed:**
  - One clean `pace.sh` section `JyPCD13-LPo` 1:20-2:10 (AV1/Opus) -> mezzanine `projects/stevie-never-saw-michael/seq_src/rh_jypcd13lpo_s80.000.mov` (H.264 1440x1080 60 fps + PCM).
  - Hub check: the mezzanine audio vs the raw section, full decode, is 0.00 ms at 5 / 20 / 40 s (corr 1.000). The mezzanine video runs 0.5 s past the audio at the END only (both streams start at 0), so it is harmless for the 1:26-1:52 window.
  - The build notes both hands on his face at RH 1:53-1:54, then singing again from 1:55.
  - Placement waits for his go / STOP 2. (Its RUN.md says "the hub cleared" the flag: it was Onyx session R, on his yes.)

## ▶ 1 Dec (hub, machine clock ~09:55): Bond research DELIVERED as text: pick SEQ-A "Pattinson Thought He'd Be BAD 🥹" (lock 90K, P(>=500K) ~7 %); NOT max effort yet; waits on his OK + the YouTube probe
- **Files:** `research/aw-bond-pattinson/` (README facts + proof, PITCH, SEQ-A/B/C, meta/). Hub read PITCH + SEQ-A. The first line states "NOT max effort yet"; the title has 5 words.
- **SEQ-A arc** = the Oldman winner's arc (a self-verdict, then a second voice reverses it warmly; `projects/oldman-good-sirius/RUN.md:171-174`):
  1. BBC red carpet, *Remember Me*, Mar 2010, Pattinson at 23: "If I did it right now, probably pretty bad! Pretty embarrassing." (press wording, unheard).
  2. Brosnan played his movie dad (Peacock `NiiN9oM-utY`).
  3. The official reveal, teaser `K3elJwmxsRA` (16 Nov 2026).
  4. Brosnan's IG letter `Df5ranBsSWb` (18 Nov, 1.2M likes), TEXT only: Instagram labels its image "AI content".
  5. Lazenby's IG reel `Df0S9uxgjDh` (16 Nov): "Robert, welcome to the most exclusive club in the world." (press wording, reel not watched).
- **Runners-up:**
  - A2: Craig's "Don't be sh*t" button, 80K. A 2021 Radio 1 line (`VvyFCtEQPZU`); it must never read as a 2026 reaction.
  - SEQ-C: Fiennes on SiriusXM, 75K, outside his "former Bonds" ask.
  - SEQ-B: the movie dad, ending voiceless, 55K.
  - D: "every living Bond", killed.
- **Facts for the files:**
  - Media Pulse's "Brosnan prophecy" does NOT hold: its own commenters place the line on the Twilight sequels, and the only telling is an SD fan re-upload.
  - Craig has no 2026 reaction. Dalton has no quote. Hello!'s "Connery voiced support" is wrong.
- **Open (NOT max effort):**
  - Nothing heard or downloaded.
  - Instagram: only 2 loads; the Chrome extension then disconnected.
  - ITN's premiere tellings not heard.
  - Beat 1 is probably SD, so the anchor test is due at the build.
- **Buildable today: NO.** Beats 2-3 wait on `youtube.BLOCKED`.
- **Hub ruling on the non-YouTube pulls, for the build brief:**
  - BBC beat 1: the ORIGINAL from `bbc.co.uk/news/videos/c6x29yql2yj0o` with plain yt-dlp (no cookies, proxies or client switching), one call. On a block or geo wall, stop and fall back to the @bbcnews IG reel `Dfz8pN0GWhz`, checking it for 2026 text.
  - Instagram reels (Lazenby; the BBC fallback): `pace.sh instagram` before each page load, the media fetched without cookies, as the Speed photos were (LESSONS ~1790). A login wall or challenge sets `instagram.BLOCKED` and stops.
- **~10:30 update (the session):**
  - He asked "pitch me with a text sequence full", and the full SEQ-A text went to him. His OK is still pending.
  - Instagram, 3 paced loads in the app's BUILT-IN browser, logged out: Claude in Chrome shows no connected browser, from the session AND from the hub (`list_connected_browsers` = [] at ~10:35), although he said Chrome is back.
    - Lazenby reel `Df0S9uxgjDh`: 26,135 likes, 18.97 s, original audio, Lazenby SEEN to camera at home (576x1024 logged out).
    - @007 `DfzoK8nTJqI`: 4.5M likes.
  - The keyword search redirected to login in the logged-out pane. No flag was written, and the hub agrees: that is Instagram's logged-out rule, not a throttle on his account.
  - Still open: the keyword grids (they need his signed-in Chrome) and everything by ear.
- **Cost / API:** ~3 % of the week; `aw-bond` 19/25 searches. Fable advisor x2, a Sonnet cold read (7 defects fixed).
- **His tabs:** the session's Instagram tab may still be open in his Chrome (it could not close it after the disconnect). He closes it, together with tab 606173701.

## ▶ 1 Dec (hub, machine clock ~08:50): NEW research = former Bonds on Robert Pattinson (Opus session started on his link)
- **His words:** "https://www.youtube.com/watch?v=a7R_RN7bnKc&t=129s we can try out to make a short on former james bond actors on robert pattionson".
- **The link** (API, hub): "Former James Bonds React to ROBERT PATTINSON being the NEW Bond".
  - Media Pulse (a compilation channel), 25 Nov 2026, 8:27, 439,385 views. His t=129s = the chapter "Pierce Brosnan's prophecy" (2:03): Brosnan played Pattinson's father in 2010.
  - Its own description says the Craig/Moore/Connery/Dalton/Dench interviews were "recorded before Pattinson was cast", so the research must never frame an old clip as a reaction.
- **Session:** "AW 1 Dec: former Bonds on Robert Pattinson (research)" `local_147ce7fc-752d-47fd-bd29-6aaabd64a14b`, Opus.
  - Its brief: facts first, then IG/Shorts beat mining, 2-3 variants with P(>=500K), the Fable advisor and a cold read, a first-party HQ source plan, and `research/aw-bond-pattinson/` SEQ + PITCH. It ends with ONE question; no build.
  - API label `aw-bond` added to `yt_api.py` with a cap of 25 searches.
- **Bonnie v5 = the deliverable** (gate PASS above). **Still waiting on him:** the YouTube probe (`youtube.BLOCKED` 27 Nov), and the reviews of Stevie STOP 1, Nick Part 2 STOP 1 and Bonnie v5. Ctrl+S in ABW11.

## ▶ 1 Dec (hub, machine clock ~08:20): Bonnie v4 HUB GATE = PASS except 2 late captions -> **v5 DELIVERED, HUB GATE = PASS**; his "Ask hub to probe" was relayed and NOT run
- **Probe:** Affan typed "Ask hub to probe" in the Bonnie chat (read in its transcript). The hub did NOT run it. The permission check refused the hub's probe on 24 and 28 Nov, and an OK given in another session doesn't carry over. The hub asked him directly in the hub chat. `youtube.BLOCKED` (27 Nov 07:58) stays.
- **Gate on `outputs/Movie Ginny Wasnt Her Fault v4.mov`** (sha256 `50ca5279...88eeb`, identical at all 3 paths):
  - **Tech:**
    - h264 1080x1920 60 fps, 1747 frames = 29.117 s, PCM 24-bit 48 kHz, -14.0 LUFS, -1.6 dBTP, LRA 8.3.
    - vs v3, audio: differs only at 19.3-19.8 and 22.1-22.6 s (the CTA 2 move 22.1 -> 19.3).
    - vs v3, picture: 972 frames < 40 dB (caption shift, track hold, CTA, overlays).
  - **Sync, audio:** all 15 pieces +6.9/+7.0 ms vs the section file (full decode, corr 0.90-0.97). PASS.
  - **Sync, picture** (`scratchpad/bonnie_gate.py`, the source's own camera cuts as markers):
    - Frames 424 and 1412 land 1 frame before prediction. PASS.
    - The cut at 17.917 sits under the build's 9-frame held frame (f1067-1075, flagged by the build). Its sound is pre-word; "going" starts at ~17.90 (10 ms energy).
  - **Captions on the FINAL:** on all 7 rows checked, the first frame in the final matches the layer frame, and every caption lands +0.033 s after the forced-alignment word start. By mouth tiles (`scratchpad/bg/mouth_tiles.png`):
    - IN sync (the energy measure had caught other syllables): #26 "them all" (tongue on "th" at f1109 = the caption's first frame) and #38 "with every character" (lips part f1574, caption f1578).
    - Inside 0.1 s: #25 ~+0.05, #33 ~+0.1, #14 (host) ~+0.02.
    - **Two over 0.1 s:**
      - #3 "be seen as": voice 2.06, lips part f125, caption f133 = +0.13-0.15.
      - #21 "much change in": clean rise 14.68, caption f890 = +0.153, under O3.
  - **Style:** the AW engine is on: head lock, Iris faces, grade, letterbox + glow bars, CapCut captions, the label, and the CTA kit with its tap cursor.
  - **His notes:** 4 distinct Ginny moments at his 4 slots, letterboxed tight; CTA at 12.70 and 19.30 (after 10 s).
- **Sent back to the Bonnie session, v5 = captions only:**
  - Change: ONLY #3 and #21 move earlier (first visible frame #3 <= f128, #21 <= f884). Re-run the caption layer, then finish, mix and export. No stage A.
  - Must hold: the audio md5 equals v4's `e61ede67...`; the PSNR diff vs v4 changes only at those two caption boundaries; v4 is kept.
- **v5 HUB GATE = PASS** (`outputs/Movie Ginny Wasnt Her Fault v5.mov`, sha256 `5e3bc613...6f58` at all 3 paths; v4 kept):
  - **Tech:** 1747 frames, -14.0 LUFS, -1.6 dBTP, LRA 8.3. The audio md5 `e61ede67bb9b8b90e633732fb7a85f0f` equals v4's.
  - **Picture diff vs v4:** < 40 dB only at 2.10-2.30 s and 14.70-15.02 s (min 30.4 dB); every other frame is >= 40.1 dB (the build said 46: re-encode noise in the two re-rendered finish chunks); 770 frames are identical.
  - **Captions re-measured on the FINAL** (`scratchpad/bonnie_gate.py ... v5`):
    - #3 first frame f128 = 2.133 s: +0.073 vs the voice (2.06), 3 frames after the lips part. PASS.
    - #21 first frame f884 = 14.733 s: +0.053 vs the voice (14.68). PASS.
    - #20 +0.100 (at the limit, its start unchanged) and #2 +0.017 vs forced alignment. PASS.
  - **Its LESSONS entry** (2026-12-01, written by the Bonnie session per its brief) is accurate.
- **For his eye (unchanged):** the held frame before "going"; Ginny's open mouth in O3 (Burrow); the two host stretches; two films only.

## ▶ 30 Nov (hub, ~20:15 PKT): Stevie "Stevie Wonder Never Saw Michael 💔" STOP 1 PLACED; hub gate = PASS for a raw cut (beat 1 missing, beat 5 an empty gap); Affan at the gym
- **Affan is at the gym** (Main Brain, ~20:00 PKT, his words relayed: sessions "should do their best", he checks his phone now and then). Work on best judgment; his calls go as ONE short question at the end of a report.
- **In ABW11, unsaved:** "Stevie Never Saw Michael - raw cut" (clone of his Sequence 02, 1080x1920 60 fps), 43.95 s = 29.95 s of picture + a 2.0 s empty card slot (beat 4) + a 12.0 s empty gap (beat 5, Rock Hall `JyPCD13-LPo`, blocked on YouTube). Placed 16:53 PKT; read-back PASS; his active sequence (Sequence 30) and playhead ticks read identical before/after; his Sequence 02 still 26 clips. State: `projects/stevie-never-saw-michael/RUN.md`. Weekly meter 13 %.
- **Hub sync check** (`scratchpad/stevie_sync.py`): audio = mezzanine vs the memorial file decoded in full from 0, within 0.50 ms on all 4 clips (corr 1.000); video = whole-frame pixel match vs the memorial frames picked by their own timestamps (-copyts + trim), offset 0 on all 4, clear minimum (MAD 0.07-0.15 at 0 vs 0.16-0.51 next best). PASS.
- **Rules checked:** Stevie-only frames; every row shows source y 0-800 only (240 % scale, read back), so no CBS bar, logo or LIVE bug and no front rows (Michael's children) in any first/last frame or the every-0.5 s strips (`proof/contact.jpg`, `proof/strips.jpg`, hub-viewed). No CBS anchor voice in the kept spans. No downloads; the flag untouched.
- **Gaps vs the approved text:** beat 1 ("This is a moment that I wished I didn't live to see", CNN transcript only) was NOT found in four small.en reads, so the cut opens on beat 2 "As much as we may feel..." (the text's own fallback). The hub cut a 25 s listening clip, `projects/stevie-never-saw-michael/proof/LISTEN-beat1-MEM-3930-3955.mp4` (the line should sit ~6-12 s in, before "But as much as I can say that and mean it" at ~12 s), and sent it to his phone. If he hears it, STOP 2 adds it from a new mezzanine.
- **For his eye:** beat 3 is a jump inside the song ("...leave in summer" straight to "Michael, why didn't you stay?", not on a bar line); B3a opens on ~1.5 s of near-black wide; B3b ends on the big screen; nothing heard by ear. STOP 2 caution from the build: any zoom-out or reframe can expose the front rows, re-check for the children first.
- **STOP 2 waits on his review** (captions, hook card "HE NEVER SAW MICHAEL'S FACE", the beat 4 card, beat 5 when YouTube clears, trim to 34-38 s). He presses Ctrl+S in ABW11.
- **Also running:** "AW edit from Affan's Tella walkthrough (Sonnet)" `local_5d4fe095-2e53-4c44-9382-162f19274a66`, started by the HP session on his Tella walkthrough. **Confirmed ~20:20 PKT: it IS the Bonnie STOP 2 prompt.** Notes resolved in `projects/bonnie-ginny-not-her-fault/STOP2-NOTES.md`: Ginny overlays from ~4.4 s, at "my fault", at "no room in those scripts" and at the S5 start; different later-movie scenes; the letterbox look zoomed in tight; the first subscribe prompt after 10 s. Deliverable = the code-built STOP 2 .mov (house kit); his ABW11 sequence is read only, never edited. The hub gates it (full DELIVERY GATE) when it reports. **~20:30 PKT:** it asked the hub to probe/lift the YouTube flag (his note wants 4-5 different later-movie Ginny scenes; only HBP Burrow + DH2 epilogue are on disk). Hub answer NO (refused 24/28 Nov; only Affan clears it): build 4 DISTINCT Ginny moments from the two films, crop the HBP burned-in subtitles, log the deviation, and ask him once whether to swap in more scenes after his probe.

## ▶ 30 Nov (hub, ~17:25 PKT): NickEh30 Part 2 STOP 1 PLACED; hub gate = PASS for a raw cut; waiting on his review
- **In ABW11, unsaved:** "Fortnite Was His Prison - raw cut", id `e87dc935-3644-4761-9ebd-8072cc5210aa`, 33.87 s, 10 clips, 16 markers. The build reports his playhead and active sequence (`Sequence 30`) read identical before and after. Read-back PASS. State: `projects/nickeh30-fortnite-was-his-prison/RUN.md`. Weekly meter 13 % (account-wide).
- **Hub sync check** (`scratchpad/nick_sync.py`; full decode, output-seek, mezzanine vs `raw/` source at the read-back in-points):
  - Audio is within 0.31 ms on all 10 clips (corr 0.97-1.00).
  - Video matches by motion at offset 0 on 9 clips. On 5a the motion test is flat (the YourRage source repeats every frame: 30 fps content in 60 fps), so a pixel match was run instead: best at 0/-1 frame. PASS.
- **His notes:** no fourth-wall or fortune-teller beat anywhere (checked against the clip list). The tanker ending is in.
- **The build's own deviations** (all measured, fine): "Is that even gonna work" was dropped because it is YourRage's mic, not Nick's. "Look at this, look at this" was added. Beat 2's last 0.27 s holds the game frame over a promo cut in the source.
- **For his eye:**
  - 5b shows beach-goers by the tanker thrown by the blast (no gore).
  - In 5c, Jason's feet land ON the heap at about 28.3-29.2 s source, with a faint red smear. Say "steps over"; trimming the last ~1.2 s is his call.
  - Clip 2's top panel has a stream-alert box at the bottom left (blue, then pink, no readable text) to plate at STOP 2.
  - "My oh my" is likely Nick (unproven). The by-ear list has 8 items.
- **STOP 2 waits on his review.** It adds the labels, the "FAMILY FRIENDLY GTA 6" card twice, captions, CTAs, SFX and the AW engine, with no music.

## ▶ 30 Nov (hub, ~16:55 PKT): Bieber "Why Justin Bieber Cried Onstage 💔" v2 APPROVED for STOP 1; BLOCKED on YouTube (every source is there)
- **His words** (aw30-mjspeed chat, 11:44 UTC, read in its transcript): "Yes, build it", answering "Do you approve this final Bieber sequence for a raw build, or should the middle use the Roast speech instead?" = v2 (`research/aw30-mjspeed/emo/SEQ-bieber-booed.md`, nine beats: the 2013 BBMA booing → his 2015 apology video → the 2015 VMA tears → Fallon).
- **Build session:** "Bieber Cried Onstage: raw build in Premiere" `local_c5c1fe7d-1fe0-41b0-a765-a18fd128c67a`, claude-sonnet-5-5 (checked), started by aw30-mjspeed. Brief `projects/bieber-cried-onstage/BUILD-BRIEF.md`.
- **It asked the hub to clear the flag for 5 section pulls** (1bxMsVOlZEA, yoykIaeMKdA with fallbacks 2yaVKTI8d2E / O6ZglDdrI08, xmUwF7y5FxM, q_jckH81UlU, backup uiIBBdAYgqo). **The hub answered STAYS:** it writes RUN.md with the pull list, stops as "blocked on YouTube", and does nothing in Premiere. It goes again on the hub's "clear" after Affan's probe.
- **Now waiting on the one probe:** Stevie beat 5, all of Bieber, Ned Luke and both Speed leads.

## ▶ 30 Nov (hub, ~16:45 PKT): MJ = "Stevie Wonder Never Saw Michael 💔" APPROVED for STOP 1 (Sonnet build running); his new rule: the criteria have holes
- **His words** (aw30-mjspeed chat, read in its transcript):
  - 10:06 UTC: "our standard or our criteria for selecting a short is not that good … you should not cancel out ideas because it doesn't pass our standards … each short has its own personality".
  - 11:01 UTC: check "Stevie and Michael" and Bieber/Selena/VMA; "use Claude in Chrome if you can't use the API right now … I want hands down the best candidates".
  - 11:33 UTC: the Bieber billboards-to-VMA jump is "too quick" (add how he felt after the booing, before the payoff; he wants the final text), and "you can definitely start the raw build of the Michael Jackson Stevie Wonder short … the model will be sonnet".
  - Saved to memory `feedback-criteria-have-holes.md` (the 150K centre and the gates are reported, never the only reason to drop an idea; this supersedes the "no pick first" habit). Pointers were added to `feedback-no-below-bar-pitches.md` and `feedback-winner-500k.md`.
- **Build session:** "Stevie Never Saw Michael: raw build in Premiere" `local_f2ea8991-b3f8-4bd4-9f4e-f727511658aa`, claude-sonnet-5-5 (checked), started by aw30-mjspeed. Brief `projects/stevie-never-saw-michael/BUILD-BRIEF.md` (hub-read: the memorial 4K file on E:, crops above the CBS bar, no frames of Michael's children, never the CBS anchor's voice, never save/export, premiere.lock shared with the Nick build). Text: `research/aw30-mjspeed/emo/SEQ-stevie-michael.md`.
- **Beat 5** (Stevie chokes on "The Way You Make Me Feel" at the Rock Hall, `JyPCD13-LPo` 1:26-1:52) is NOT on disk. The build asked the hub once to probe the YouTube flag, and the hub answered NO: the flag stays set until Affan runs the probe himself (the hub's probe was refused by the permission check on 24 and 28 Nov). Beat 5 stays an empty marked gap.
- **Open:** the Bieber VMA text (v2 with the booing aftermath) is owed to him by aw30-mjspeed. Bonnie still waits for an edit prompt.

## ▶ 30 Nov (hub, ~16:10 PKT): NickEh30 Part 2 v1.5 APPROVED for STOP 1; raw build running in a NEW Sonnet session
- **His words** (aw30-gta6 chat, 11:04 UTC, read in its transcript): "Build raw cut", answering "Build the v1.5 raw cut, or swap the ending for He broke GTA 6?" = v1.5 with the tanker ending.
- **Build session:** "NickEh30 Part 2 raw cut (Fortnite Was His Prison)" `local_890428fb-4495-4c26-a55d-5ad5e0f04170`, claude-sonnet-5-5 (checked), started by aw30-gta6. Brief `projects/nickeh30-fortnite-was-his-prison/BUILD-BRIEF.md` (hub-read: honesty rules, labels not blur, no downloads, NEW sequence in ABW11 under premiere.lock, never save/export, playhead + active sequence restored, large-v3 word times, the 18-30 s frame-by-frame check, A/V sync check, one line to the hub then STOP).
- **Gates still open at his OK** (to repeat at delivery): nothing heard, no cold read of v1.5, the tanker beat unproven on YT/IG. Lock 75K, P(>=500K) ~5 %.
- **The hub gates the delivery** with the full DELIVERY GATE (style, sync, his notes incl. no fourth-wall beat, tech). Bonnie STOP 1 is also unsaved in ABW11; both share the lock.

## ▶ 30 Nov (hub, ~14:30 PKT): NickEh30 Part 2 v1.5, the fourth-wall beats CUT on his word; still 75K, NOT approved
- **His words** (aw30-gta6 chat, 09:22 UTC, read in its transcript): "i dont want the fourth wall bit in it use something else this is about nick eh 30".
- **v1.5** (`research/aw30-gta6/nick/NICK-SEQUENCE.md`; v1.4 kept as `NICK-SEQUENCE.v1.4.md`): YourRage's "an NPC broke the fourth wall" and the fortune teller are out. The new payoff is Nick's own: his fire trail runs across a beach to a fuel tanker by people in beach chairs, it blows, and he jogs on and steps over a heap of people lying limp on the sand, crying with laughter; the hook card "FAMILY FRIENDLY GTA 6" (his own stream title) returns over the heap as the bookend. Not in Part 1 (its RUN/BRIEF grepped). Source: `yourragegaming_1416926120.mp4` (1440p60), with `nickeh30_1465967462.mp4` as the clean fallback; no new pull needed.
- **Honest wording kept:** the beat-1 trail and the beach trail are two different runs; no body count; nothing says the blast hit the heap (the frames don't show how they went down); "steps over", never an attack.
- **Lock unchanged:** 75K, P(>=150K) ~22 %, P(>=500K) ~5 %. NOT max effort: nothing heard, no cold read of v1.5, the tanker beat has no YouTube/IG proof (API spent), a frame-by-frame look is still due. Waiting on his OK of the text.

## ▶ 30 Nov (hub, ~09:30 PKT): Affan gave both research sessions new asks directly; "500K at least"
- **To aw30-gta6** (04:25 UTC, read in its transcript): "nick eh 30 can be built if we do like a streamers reacting to nick eh 30 with new bits portray nick as menacing af bu not approved yet i need to see text based sequence first". The session is pulling and transcribing Twitch bits for a NickEh30 sequence (text first, NOT approved).
- **To aw30-mjspeed** (04:26 UTC): "give me the best speed sequence then which you can curate for speed and i want 500k views alteast keep in mind because that when i starft to make acual money". Saved to memory `feedback-winner-500k.md`: curate for a real 500K shot; the 150K centre stays the pick line.
- The hub gates both sequences when they report.
- **aw30-gta6 NickEh30 Part 2** (`research/aw30-gta6/nick/NICK-SEQUENCE.md` v1.4): "Fortnite Was His Prison 💀", locked 75K, P(>=500K) ~5 % (Part 1 in this format is 82.8K; the 24 h after the 27-29 Nov peak is gone). **Buildable now** (every beat is a Twitch clip on disk). Beats: Jynxzi "my baby cousin watches your Fortnite videos… you're setting up a lane to burn people to death" -> "A Thanksgiving beach massacre… this dude's a psychopath" -> the winch, "Is this not just hanging someone?" -> YourRage "an NPC broke the fourth wall" -> the fortune teller "Get away from me!" while Nick laughs. Honest: the scare is scripted for every player, so the card says only "SHE BROKE THE 4TH WALL"; Valkyrae/QT out; lines that weren't about Nick were cut. NOT max effort: nothing heard (whisper-small only), proof by title, IG 5/10 (one navigation denied by the permission check, not worked around), TikTok 0, the scare's clean source not pulled. **Pace slip:** 35 Twitch clips were pulled ~5 s apart before the hub's 180 s note reached its helper (no block or error); logged.
- **aw30-mjspeed answer (his "500k at least"):** it now recommends "Speed's Dad Showed Up 🥹" (`research/aw30-mjspeed/PITCH-speed-dad.md`) over the Bolt lead. The arc: the World Cup final, "I wish my mom would've came" -> Club Shay Shay "my dad let me" -> the dad on a bus, "He makes me proud every day" -> backstage "I did it, dad". Centre 80K (15K-2M), P(>=500K) ~6 %; no Speed sequence locks near 500K, and the centres (80K vs Bolt 90K) are inside the noise. **This card's 3rd showing to him** (17 and 27 Nov passed over). Flags: Jamal (a minor) on frame; who is in the backstage hug is OPEN; the mom kept un-accused. NOT max effort (nothing heard; IG dad pass running). Both Speed leads need the YouTube flag cleared. Meter 7 %.

## ▶ 30 Nov (hub, ~08:55 PKT): GTA 6 = NO PICK at 150K; best lead Ned Luke '"That's NOT My Boat" 😳' 110K. Day summary: 0 of 3 at the bar; 2 of 3 wait on the YouTube flag
- **aw30-gta6 report** (`research/aw30-gta6/`: PITCH.md v2, SOURCES.md, README; 23 searches, web scan of 34 candidates, 28-candidate kill log, IG 7 + 10 posts, TikTok 5; advisor x2; cold read, which took the lock 160K -> 110K and dropped the career->boat join; narrow re-read applied). The lead: Ned Luke (GTA 5's Michael) on his own GTA 6 stream says "that's NOT my boat", then a week later boards an old boat showing Los Santos and thinks it's Michael's. Locked 110K (30-400K). Runner-up "They Called NickEh30 EVIL 💀" 70K (a sequel 4 days after our 83K; the pile-on engine). Ned's 18 Nov farewell reel (IG 2M) is in the lane of our 369K, ranked below.
- **NOT max effort:** nothing heard or pulled (Ned's playthrough is YouTube-only); IG partial; **his son is likely on frame, age unknown -> flag to Affan** (other children).
- **Day 1 of the week, all three:** HP Bonnie 70K (built at STOP 1, on disk) / GTA Ned 110K / Speed 90K. None clears 150K. GTA and Speed need YouTube pulls, and the flag (27 Nov) needs Affan's probe.

## ▶ 30 Nov (hub): MJ vs Speed = NO PICK at 150K; best lead Speed "Fastest Man Alive Beat Him" 90K (NOT max effort yet)
- **aw30-mjspeed report** (`research/aw30-mjspeed/`: README, COMPARE.md, PITCH.md, IG.md, COLDREAD.md; advisor x2, cold read applied; 18/30 searches; meter 6 % account-wide).
- **Lane call:** Speed is far hotter this week. MJ only wins in the 🥹 family form, and that form is spent; no new MJ angle survived (vitiligo = our own 14 Oct 119K; "the next MJ" is packaging that MJ fans push back on). Culkin stays 120K but isn't new.
- **The lead:** 2024, Noah Lyles narrowly beats Speed over 50 m ("20 percent") -> hard cut to 22 Nov 2026, Speed runs 10.35 for 100 m in front of Usain Bolt -> "Could I go pro?" "I think so" -> "Am I at your level?" "No, no." ~32-36 s, 8 beats, centre 90K (15K-1.2M). Proof: Speed's own IG reel "AM I FASTER THAN USAIN BOLT?!" 86.5M views / 4.1M likes / 201K shares (hub saw it in IG.md); 3 YouTube Shorts at ~12M; the 2024 -> 2026 join exists only at 19-43K. Under the bar because: the verdict line tops out at 98K on YouTube, the event is 9 days old, and it runs on pride, not tears.
- **NOT max effort:** YouTube blocked, so nothing pulled or heard (every quote is press wording, beats 3, 5-8 OPEN); IG 7/20 (pace queue); other tellings, kill log, peer set, CLAIMS and the § 0 table not done.
- Also priced: Speed's GTA 6 tears ~70K (free; aw30-gta6 picked Ned Luke).

## ▶ 30 Nov (hub): HP = BONNIE STANDS (aw30-hp); waiting on his raw-cut review + edit prompt
- **Started on his "Start all three":** aw30-gta6 `local_bc786318-5038-4f90-920c-7e5a160f4e3f`, aw30-hp `local_01e3b95b-7b07-4a53-b83a-dd5760fd2040`, aw30-mjspeed `local_d9a1e295-95fd-40fb-9e12-3c404cafd1f5`.
- **aw30-hp report:** "Movie Ginny Wasn't Her Fault" (70K lock, below 150K, his own pick) stands. The Ginny fight is the biggest live comment war in HP Shorts; Peralo's 898K top comment is her thesis ("the writers did Ginny dirty", 12.5K likes). Runner-up: Pattinson "Cedric Held It Like A Gun" 90K (new-Bond news 16 Nov; the same clip ran at 1.76M on 25 Nov; the Bond payoff is not on disk). Banked: David Holmes (Radcliffe's stunt double), a new 6.0M in 4 days, previously killed as "spent"; re-test when YouTube clears.
- **NOT max effort:** IG (Chrome not connected); under 3 phrasings for the runner-up; Bonnie's own 27 Nov gates (IG, Fable final, cold read, ear) are still open. Cost 2 -> 3 %; 6/20 searches.
- **IG pass (aw30-hp, 8 paced loads):** no lock moves (Bonnie 70K, Pattinson 90K). Bonnie's own 14 Nov reel has 36.3K likes, and its top comment is "Is she Ginny Weasley?" (1,237): STOP 2 adds "label her Ginny from frame 1". No fan "Ginny done dirty" reel was found. The Pattinson Cedric x Bond joke is already out on IG (37.4K likes / 19.5K shares). IG is still partial. Meter 5 % (account-wide).
- **Next:** his review of the STOP 1 raw cut in ABW11 (it was UNSAVED at STOP 1: check it still exists), then his edit prompt -> a NEW Sonnet session runs STOP 2 from `research/aw30-hp/PITCH.md`'s fix list. The hub gates STOP 2 with the full DELIVERY GATE.
- **New standing rule (Affan, global CLAUDE.md, verified):** every reply to him starts with "Affan".

## ▶ 30 Nov (hub, ~07:45 PKT): 3-a-day starts; 3 Opus research cards proposed (GTA 6 / HP Bonnie-or-better / MJ vs Speed), waiting on Affan's click
- **His words** (relayed by Main Brain; the hub verified them in Main Brain's transcript): "GTA is basically the Michael Jackson of games right now… if we do 3 shorts per day one will hit… but preferably I want all three to hit"; HP: "I still haven't made the Bonnie Short So that's going to be the video for today but if you can find something better do that"; MJ: "the previous Michael Jackson short we made didn't perform well… making a variant of our already viral short… was not a good enough variant so definitely need to come up with a different angle… compare the research of Michael Jackson and compare the research of ishow speed… can we find a more viral angle".
- **Standing model rule from 30 Nov** (`WEEK-PLAN.md`): research on Opus; editing in a NEW Sonnet session only on his edit prompt; Fable advises.
- **Live counts** (block in RESULTS.md 30 Nov): the MJ replica "Broke His Father's Cycle 🥹" `qTI72XJBUIU` 12,657 at ~2 d (did not carry); NickEh30 82,785; Radcliffe 118,483; Oldman 882,626; BEST Dad 623,487.
- **The app refused direct starts** (a peer-message turn), so the hub PROPOSED 3 cards for his click: aw30-gta6 (task_9bdead3b, ~4 %), aw30-hp (task_07d37023, ~3 %, Bonnie stands unless something beats it), aw30-mjspeed (task_506089ba, ~4 %). API labels added to `yt_api.py` (25 / 20 / 30 searches). Each reports one line to the hub (pick, angle, why it can hit), then STOPs.
- **YouTube is still BLOCKED** (flag since 27 Nov 07:58). The hub's probe was denied on 28 Nov. The cards tell each session to use disk + API only and to list the needed pulls. Clearing the flag needs Affan's probe.
- **Meter:** 0 % at the 07:00 reset.

## ▶ 28 Nov (hub): MJ replica "Did The Opposite" BUILD OK'd by Affan; raw build mj-opposite-build (Sonnet) running
- **His words, directly in aw-mj-winner** (28 Nov ~06:11-06:13 PKT; the hub read them in its transcript): he pasted his own beat list ("Did he ever beat you?" "Yes, he did. Yes." / some painful line of Michael describing how he got beat / Bashir: "Strong hate. That's why, to this day, I don't lay a finger on my children…" / "What kind of dad was he?"… / "daddy's little princess"…). Then "one time I lost my dad's hand… add this also", "i just don't undertsand this sequence its 2 people ith 2 stories colliding", then "build raw in premiere".
- **Build:** mj-opposite-build (`local_baeb2aea-0f67-48b7-b1c7-89505b3e160d`, started by aw-mj-winner, Sonnet), `projects/mj-did-the-opposite/` (BUILD-BRIEF.md, RUN.md). STOP 1 only: a raw cut in his open ABW11 under premiere.lock, no save, no export, no downloads (the YouTube flag is still set).
- **Open, by the session:** nothing heard yet (ASR only); Paris at 14 (beats 4-5) is audio only over an adult-Michael cutaway by default; ~44 s; locked 60K, under the bar.
- **The hub gates the raw cut on delivery** (readback + sync check, as for Bonnie).

## ▶ 28 Nov (hub, ~04:20 PKT): MJ 3 text sequences DELIVERED to Affan in aw-mj-winner; all UNDER the bar (NOT max effort yet); meter 91 %
- **`research/aw-mj-2026-11-27/SEQUENCES.md` v1.1** (cold read applied):
  - Culkin "Two Sons, One Vow" 120K (was 130K);
  - the replica "Joe, Michael, His Kids, New Bits" 60K, the only one buildable today (all on disk; beats 2, 4 and 5 need word-level in-points);
  - Katherine 50K (was 80K), whose 60 Minutes lines are likely already in our 1.5M Short.
  NOT max effort: YouTube blocked so nothing was pulled or heard; IG 20 loads with nothing proven and 5 queries not run; no re-read of v1.1.
- **Correction to the 27 Nov hub entry:** the Culkin beat 1 "mean bas*ard" clip (`mm8vRUo_e_Q`, 1.66M) is NOT confirmed to be the *Sibling Revelry* episode (unverified). Culkin's vow is web wording, not heard.
- **The hub checked the override:** the replica and Culkin re-cut Bashir Part 3 "I don't lay a finger on my children", which `ig-mj/FATHERHOOD-BITS.md` hard flag 1 marks "we may not repeat it". That flag is a 14 Nov research rule, not Affan's words, and BEST Dad itself (his own sequence) re-used that passage and won (0.93x). So the override stands on the 27 Nov § 3 fix. Hard flag 2 (Joe's on-record denial, or "in Michael's words") still applies.
- **Meter 91 %** with ~2 d 3 h to the reset: lean from here (Sonnet runs, no new research without his ask).
- **Later (28 Nov):** Affan sent notes directly in aw-mj-winner; the finals are in `research/aw-mj-2026-11-27/FINAL-SEQUENCES.md` (NOT max effort: YouTube blocked, nothing heard, no cold read on the finals). His asks:
  - Does Culkin mention Joe? No, in anything readable. His links are about fame (2019 *Inside of You*); a 2001 "an understanding about my father" line is unverified.
  - Michael explaining a little of the beating, then "Strong hate": built (Part 2 belt line -> Part 3).
  The two finals share ~17 s of Michael, so one ships first. **Correction:** the 1.66M "mean bas*ard" Short is more likely the 2019 *Inside of You* podcast, not *Sibling Revelry*. Prices unchanged: Culkin 120K (needs YouTube cleared), replica 60K (buildable today). Waiting on his pick.

## ▶ 28 Nov (hub, ~04:10 PKT): Affan asked aw-mj-winner for 3 text sequences; YouTube probe DENIED, flag stays
- **His words, directly in aw-mj-winner** (27 Nov 22:50 UTC; the hub read them in its transcript): "Culkin as Paris's "second father" / The replica: Prince on his grandfather / Katherine raising Michael's kids / give me the best text sequences for these i wanna see". That session (now on Sonnet) reports Instagram found nothing at the proof level for any of the three. It is running the cold read, then the advisor final, then sends the 3 sequences to the hub. The hub gates them before they reach him.
- **YouTube:** the flag `.locks/youtube.BLOCKED` (27 Nov 07:58, gta6-drama) is still set after ~20 h. The hub's one probe (yt-dlp --print title on Nx1yuw8BdV4, no cookies, no yt-dlp running) was DENIED by the auto-mode permission check at ~04:10, as on 24 Nov. Not worked around. The flag stays until Affan OKs the probe or runs it himself (another hub cleared it on 25 Nov).

## ▶ 27 Nov (hub): MODEL PLAN until the Mon 30 Nov 07:00 PKT reset: Sonnet runs, Opus judges, Fable advises 1-2 calls per video
- **His words** (relayed by Main Brain, verified in its transcript): "Switch all models to Sonnet and use Fable as advisor and Opus as manager… we are at 89%". The meter was 86 % then. Main Brain switched the job sessions to Sonnet and wrote the plan into WEEK-PLAN.md.
- **Hub rule until the reset:**
  - every NEW AW session starts on Sonnet;
  - this hub stays on Opus for judge calls only (angle, hook, title, final QC);
  - Fable (the advisor) gets at most 1-2 calls per video;
  - no Opus research sessions.

## ▶ 27 Nov (hub, ~08:10 PKT): GTA 6 WRITER Short = NO PICK (W2 25K, NOT max effort yet); YouTube BLOCKED 07:58, flag left in place
- **aw-gta6-drama's writer pass** (`research/aw-gta6-drama-2026-11-27/PITCH-writer.md`; FACTS § B; meter 83 -> 85 %; advisor x2, cold read 10 fixes). NOT max effort: a silent ~15 s card turn, no ear-check, Instagram partial.
- **Hub check:**
  - `proof/credit_written_by.png` shows the in-game opening credits, "Written By: Rupert Humphries, Alexa D'Agostino, Elizabeth Gauvey-Kern, Michael Wiafe": she is one of four, now PRIMARY (FACTS B1). "Lead writer" stays unsupported.
  - `archive_raw/dos-and-donts_20151204.txt` is on disk, and its text matches the quoted card lines. FACTS B13 records its crude words about OTHER women ("total bitches", "an attention whore"), not hidden. Nothing in it advises manipulating men.
- **W2 (~34 s):** Asmongold (official clips, 2.52M) reads the translated X claim, cut before the unverifiable "children" clause -> "It's always the people you most expect" -> "latent resentment towards men" -> the turn on cards over 4K Lucia footage: "So we read the blog… 13 posts… the only advice post" -> its real lines -> "If his friends are anything like him, they will love you too." Hook card THE GTA 6 WRITER'S BLOG; title "GTA 6 Writer's Blog, Explained 🤔". Locked 25K (5-120K), P(>=150K) ~7 %. The other variants are rejected or lower (W1 20K, W3 15K; W2b and ARAKO rejected).
- **His "tons of IG reels", measured:**
  - Instagram: mostly IMAGE posts (top 27.7K likes); only 2 writer reels, each 5K views or less.
  - YouTube: Asmongold is the only streamer on camera on the writer. The others are YouTubers or faceless (ARAKO 525K, Rev 310K).
  - X: 707K / 674K. Writer Shorts 2.3K or less; TikTok none.
- **YouTube flag:** `.locks/youtube.BLOCKED` 07:58:12, set by gta6-drama on a "Sign in to confirm you're not a bot" page (67bMQXpy0As 2:00-4:00). **Rule slip:** its loop ran ONE more section after the bot page (it succeeded) before stopping. The flag is left in place; the hub probes once after ~1-2 h.
- **Chrome:** a sub-agent left an Instagram tab (id 606173701) in that session's tab group. The hub can't close it (another session's group), so Affan closes it by hand.
- **Asked Affan:** build W2 at 25K or drop it; if built, a VO line through the silent card turn or cards only; the in-game credit frame as an end card (it shows her name) yes/no.

## ▶ 27 Nov (hub): GTA 6 drama = NO PICK (best 40K, NOT max effort yet); the writer's "manipulate men" claim does NOT hold up
- **aw-gta6-drama's report** (`research/aw-gta6-drama-2026-11-27/`: README, FACTS.md, PITCH.md, SOURCES.md; 16 paced pulls, no block; advisor x3, cold read + narrow re-read applied; meter 81 -> 83 %). NOT max effort: no ear-check, no anchor test on beat 4, TikTok search errored, 1 IG reel view, beats 5-7 from a Hasan FAN-channel upload (his own Twitch VOD not pulled).
- **Mandy:** Lexie Shoaibi does Mandy's voice + mocap (her own reveal Short). Hasan's stream, 22 Nov: "you're like super woke" / "Super woke." Her 2025 clip, as Asmongold aired it: "I want the male loneliness epidemic to be real… That sounds like justice to me." She has made no statement; Rockstar no comment. "Misandrist" is Asmongold's word, attributed only.
- **The writer:** one of three credited writers; "a major role" is unsupported. All 13 archived posts of her 2015-17 blog were read: the one relationship post is "Do's and Dont's When Meeting His Friends" ("DON'T get too drunk!", "DO be yourself!"). **The "manipulate men" claim is UNSUPPORTED** (VGC and The Tab say the same). A "Rockstar fired her" X post is unverified and never echoed. She left X on 24 Nov; abuse hit an unrelated woman with her name.
- **Hub check:** the quoted lines are found in the session's transcripts. The AI line is Asmongold, aired on Hasan's stream (`asr/hasan_ai_answer_Ze1zg4zjHIc.txt` 35.8-52.6; FACTS D9); Hasan's "eradicate voice actors" is marked as sarcasm (D12). The writer verdict is FACTS B4-B6.
- **Best sequence A2, "Asmongold vs Hasan Over Mandy 💀"** (~46 s; the writer left out): Mandy in game -> her reveal -> Hasan "super woke" -> her old clip -> Asmongold "AI will remove these people's influence" -> Hasan's sarcastic reply -> "It has nothing to do with the game" -> Mandy. Locked 40K (80 % band 8-150K), P(>=150K) ~12 %, P(>=500K) ~3 %. Runner-up B ("what she actually wrote", card-only) 15K. The peak was 23-25 Nov.
- **Pile-on flag (the session's):** the proven beat is Asmongold on her old clips (4.04M long-form, IG 365K); the AI-vs-Hasan beat that makes it news is unproven (Shorts 3.8K). Nobody reverses the viewers' judgment of her in her own voice.
- **Privacy:** `api/desc1.json` (a raw API dump) holds her public Instagram URL from Hasan's video description; it is copied nowhere else.
- **Asked Affan:** build A2 anyway, or drop it.
- **His answer (27 Nov):** "no the writer video is a good idea asmongold and others probably reacted to it there are tons of ig reels on it". Relayed verbatim to aw-gta6-drama: IG/TikTok proof for the writer angle, every streamer reaction to it, then sequence W1 + variants with a re-lock, ~2-3 % more. The hub's fact rule stands: the claim only in the streamers' mouths, never AW's; the Short shows what the post actually says (FACTS B6: unsupported) before it ends; no personal photos or handles, no "fired" claim, no name-sake. A claim-as-fact version is his call, raised with the hub first.
- **Afterhours long-form (27 Nov):** he asked for the full rundown ("don't script it yourself just tell me all about it"), got it in chat from FACTS.md, then said "give this info to the afterhours editor it will script it out i can make a really good longform using all this info and with more searching". Handed to the Afterhours Editor (`local_92846f3a-4253-4101-9307-cd7c8f83e70e`, delivered) with his words, the rundown, the file pointers (FACTS.md, notes/, src/, asr/: read-only, AW's folder), the off-limits list, his live re-check rule before recording, and the related video-43 casting session. Afterhours owns it from here.

## ▶ 27 Nov (hub, ~07:45 PKT): GTA 6 drama news Short (Mandy + the writer's articles): research + sourcing session started
- **His words** (voice): "make video about the GTA6 drama… this woman was playing as Mandy… the GTA6 writer was a misandrist and she wrote articles about how to manipulate men and she played a major role in building GTA 6 and people are going absolutely crazy about it… deploy a session for this… research how we can turn this into like major news… show top streamers reacting… some reels… sourcing the actual videos".
- **Started:** [aw-gta6-drama](local_c594af4e-a1a6-4e93-b657-e2e8b7ab0bc5), Opus high, `research/aw-gta6-drama-2026-11-27/`, API label `gta6-drama` (added to SESSIONS + CAP 30 in `yt_api.py`; Pacific 26 Nov: 20 of 95 used before it). Budget ~5 % of the week. It ends at a text sequence + sourced clips, then STOPs for his OK.
- **Brief guardrails (the hub's, not his words):** FACTS.md first; every claim gets a primary source and a status. Her own words are quoted verbatim, her credit as credited, and labels ("misandrist") only attributed, never AW's claim. If the outrage misreads her, "what she actually wrote" may be the story. No doxxing and nothing that invites a pile-on (YouTube harassment policy); slurs inside reactions are censored or dropped. Streamer face cams are labelled; chat and viewer counts are blurred.
- **For the GTA 6 lane on AW:** Goodbye GTA 5 368,639; GOTY Confirmed 26,734; NickEh30 1,497 at ~7 h. None is over his 500K winner line yet.

## ▶ 27 Nov (hub): Bonnie "Movie Ginny Wasn't Her Fault" STOP 1 raw cut HUB-CHECKED (readback + sync PASS); waiting on his review + Ctrl+S
- **Delivered by bonnie-ginny-build** (`projects/bonnie-ginny-not-her-fault/RUN.md`): a NEW sequence "Movie Ginny Wasn't Her Fault - raw cut" (`c62c1087-…`) in his open ABW11, a clone of his Sequence 02 (1080x1920, 60 fps). 33.617 s; 11 V1 + 11 A1 + 3 V2 Ginny covers + 2 V3 placeholder labels. **ABW11 is NOT saved: he needs Ctrl+S.** His playhead and active sequence were restored by id (ticks identical before and after). Cost 0.69 % of the week.
- **Hub sync check** (output-seek full decode, `scratchpad/bonnie_sync.py`): every V1 clip's audio against the source at the read-back in-point is within 1 ms (corr 0.98-1.00). The video's best-matching source frame is 0 or -1 source frame (33 ms) on the probes: that is the 29.97 -> 60 fps frame-repeat quantization, not drift (mixed 0/-33 inside one clip). The readback spans are within 2 ms of the plan. No captions at STOP 1, so no caption table yet.
- **Hub look:** `proof/framed_sheet.png`: the face is centred in every window, and the host shots (S3, S4b2) are framed for the host. S2's last frame is the host, under cover C2 the whole time. `proof/cover_sheet.png`: the covers are crisp, recognisable adult Ginny (DH2 epilogue, official 1080p).
- **His note** "need one more bit 22sec is too short": now 33.6 s, with the host's "Did you have conversations with the producers about it?" and her "no room for much change in those scripts… a million executives" added.
- **Flagged by the build (his call):** the covers are the DH2 epilogue Ginny, not HBP (the HBP upload has burned-in subtitles); the host is on screen for "scripts." (0.35 s, the source's own cutaway); the pauses kept are 0.56 s and 0.94 s. Ear items: the "all." and "scripts." ends, the host 4 LU quieter (limiter and level match at STOP 2).
- **STOP 2** (captions, SFX, grade, head lock, labels, limiter, crossfades, CTA) waits for his review. The full HUB DELIVERY GATE runs on that version.

## ▶ 27 Nov (hub, ~07:15 PKT): MJ BEST Dad teardown DONE = NO PICK (NOT max effort yet); checklist § 3 fixed to match G4
- **aw-mj-winner's report** (`research/aw-mj-2026-11-27/`: README ▶ STATUS, TEARDOWN-v2.md, LEADS.md; 2 advisor calls, 1 cold read + 1 narrow re-read; meter 79 -> 81 %). NOT max effort: Instagram 0, no new source heard, variants not compared.
- **Hub check:** ffprobe confirms the posted file is `projects/mj-the-dad-he-never-had/outputs/The Dad Michael Never Had.mov` (1080x1920, 60 fps, 36.383 s = PT37S). The 57,295-at-17.5 h read is sourced (`research/aw-mj-2026-11-17/beats2/PAIRS.md`). The retelling table and the § 3 fix were read in full. Its one-line `yt_api.py` edit (adds `mj-winner` to SESSIONS, which the hub's brief missed) parses; 10 of 12 searches used.
- **Findings (small n, hypotheses):** wound -> warmth is not enough alone (Told His Sister has it, 120K). The exact form "the victim breaks the cycle and the next generation testifies" is verified only in BEST Dad. "Daddy" is refused at 0-6 s and given back at 34-36 s. A hard turn comes at 24.3 s. His cut: -37 %, 2 beats dropped, and the child-Paris ending added (the top comments quote it). Stayed % and APV don't separate winners from controls. Daughter Said THIS is too early to score.
- **The prediction miss:** both locks (≈120K pitch, 150-300K cut) charged the PITCH-CHECKLIST § 3 "entry tax" for reused words from our own 651K and 5.1M, against G4 ("prior virality of a bit is PROOF"). BEST Dad is 67 % reused and held 0.93x. **Hub applied the fix** to § 3 (`PITCH-CHECKLIST.md`): our own words 3+ months old = proof; name the payoff witness on a retelling; the same pair within 10 days of a win = a named risk; re-lock after his cut. Affan can revert it with a word.
- **Leads (all under 150K):** (c) Culkin "second father" 130K (2 of 5 sources unidentified; the allegations lane; Michael isn't the face as written); (a) Speed's dad 75K (non-MJ: does lane (a) allow it?); (b) the replica, Prince on his grandfather, 60K; bench: Katherine 80K.
- **Asked Affan:** which lead gets a research pass, if any; whether lane (a) may leave MJ; the 150K bar question (still open); the Studio asks in TEARDOWN § 6.

## ▶ 27 Nov (hub, ~04:30 PKT): his WINNER line = 500K+; MJ "BEST Dad" winner teardown session started; Bonnie raw build OK'd by him; NickEh30 posted
- **His words** (voice): "my winners are more than 500,000 if some short doesn't get 500,000 views at least I don't consider it as a winner". On "Michael Jackson Became The BEST Dad 🥹" (`b0y6iNlO9tg`): understand its framework and copy it three ways: the same arc (abused, then the best dad); a replica with the same topic and different or more bits; and a new two-person MJ arc ("we need two people here for a story arc to be completed"). Saved: memory `feedback-winner-500k.md`, `feedback-replicate-winners.md`.
- **Live counts** (`yt_api.py hub`, 1 playlistItems + 1 videos, last 25 uploads; block in RESULTS.md 27 Nov). Winners by his line: Oldman/Sirius 704,771; BEST Dad 606,975; Son Saw His Dad AGAIN 571,273. Under the line: Radcliffe HATED 87,302; MJ Daughter Said THIS 28,632; NickEh30 Family Friendly `6xRcVvaRWbU` 1,497 at ~7 h (posted 26 Nov 21:22 UTC).
- **Corrected:** the 26 Nov HP read counted Radcliffe as a second HP win; by his line only Oldman is one (HUB 26 Nov, LESSONS 26 Nov, RESULTS 27 Nov).
- **Started:** [aw-mj-winner](local_577f2e45-cdfb-498c-9492-40eb8371e2f2), Opus high, `research/aw-mj-2026-11-27/`, API label `mj-winner` (DEFAULT_CAP 12), budget ~4 % of the week. Its brief: the posted cut second by second (his own eight-beat sequence, cut to 36 s); framework claims only if the 500K+ Shorts have them AND the same-lane below-line Shorts lack them (Siblings 217K, Daughter Said THIS 28.6K, Brother 125K, Mother 108K, Sister 120K, Fired 50K); why we locked it at ≈120K; comments; then lanes (a)/(b)/(c) as leads with locked predictions. Text only, then STOP. Advisor note: "Daughter Said THIS" was the 23 Nov teardown's own pick, so that recipe is under test.
- **Bonnie (HP):** Affan answered directly in aw-hp-day2 (the hub read both lines in its transcript): "might be good but need one more bit 22sec is too short", then "build raw in premiere". The raw build runs in bonnie-ginny-build (`local_7b422874-2914-436d-8932-7bc63851848f`, Sonnet) into a NEW ABW11 sequence "Movie Ginny Wasn't Her Fault - raw cut", with no save or export. The hub gates it on delivery. Its gates were open when he OK'd it (no IG, no Fable final, no cold read; 70K lock).
- **Meter:** 79 % with 3 d 2 h to the reset (~7 %/day of room).
- **Asked Affan:** (1) does the 150K pitch bar stay, or rise toward 500K? (2) the Studio retention graphs for BEST Dad, Son Saw and Daughter Said THIS.

## ▶ 26 Nov (hub, ~09:25 PKT): Affan REJECTED Sirius Part 2; Bonnie Wright = NO PICK at 60K; HBO-series test after the 13:00 PKT reset
- **His words** (directly in aw-hp-day2, ~08:55 PKT, answering its Oldman text sequence; the hub read them in that transcript): "nop find something else this is not good". Sirius Part 2 (`PITCH-sirius-backup.md`, 150K) is dead. He gave no reason, so the hub reads no rule into it (a Part 2 of the same face's winner, or this sequence itself). The Watson 360p question went unanswered; the session moved to new faces.
- **Best new face, aw-hp-day2:** Bonnie Wright, "Movie Ginny Wasn't Her Fault" (`research/aw-hp-2026-11-26/PITCH-bonnie.md`). Source: Inside of You `KqOW45wD2a8`, 1080p studio, her words "seen as, like, badly portraying this character… it wasn't really my… fault… we know it wasn't you, we just wanted more of you". Topic proof: GSA `pdp8lwroGTU` 3.70M, Peralo `kYJQAWYDozE` 898K. **Locked 60K = NO PICK; not pitched to him as a pick.**
- **Weak (the session named them):** a fear, not a verdict; no second voice; the host is on screen for the payoff (~1919.6-1922); a mid-fame face; the 898K Short probably already ran the clip.
- **NOT max effort:** Instagram (Chrome disconnected); no Fable final; no cold read; one YouTube phrasing; ear-check; the 898K Short is not pulled (the permission classifier refused it; not retried, and the hub will not pull it for it).
- **Next (the session's plan, inside his "find something else"):** after the 13:00 PKT reset (a new Pacific day; `hp-short` back to 37 searches), test HBO-series Shorts, the only HP Shorts over ~500K since 1 Sep (GSA 4.53M, 672K, 419K), with an ADULT original-cast voice on camera. The HBO child cast are minors (other children: flag before use).
- **Cost:** the weekly meter is 72 % with 3 d 21 h to the reset (~7 %/day of room). The HP day-2 pick has now run ~15 % (57 -> 71 %), five times WEEK-PLAN's 3 % flag, with no pick yet.

## ▶ 26 Nov (hub): HP day 2 WATSON sequence v3 = NO PICK at the bar (NOT max effort yet); relayed to Affan with 2 calls
- **aw-hp-day2's report** (`research/aw-hp-2026-11-26/PITCH.md`, v3): "HATED" is NOT her word (the 28.8M GSA Short is a narrator). Her own telling (HeyUGuys Nov 2010, `jP-p3QM9dWk`): "I'll do it once, and I'll do it for real… When he called cut, I couldn't stop crying… really glad with how it came out". The turn: DH2 featurette `j0fBiihIt-8`, "Helena was also a really important mentor… I went home and wrote down everything that she said". ~28 s, "Bellatrix Was Emma Watson's MENTOR 🥹", locked 100K (below 150K).
- **Hub check:** ffprobe confirms the hook source is 640x360 VP9 25 fps and the featurette is 960x720 (letterboxed picture). Hook, mentor and notebook lines are found in `transcript/jP-p3QM9dWk_heyuguys_watson_0200.txt` and `transcript/w1.txt`. On `proof/heyuguys_full.png` the face is soft but readable (box only, ~1.7x). Bonham Carter's side is not on camera (4 sit-downs + 2 on-set clips + role swap checked). Fan lore is excluded.
- **Open:** the Topaz/anchor test; an HD film insert; TIME "10 Questions" not pulled; Instagram under 3 phrasings per beat; ear-check; v3 not re-read after its cold read. The engine differs from the winner (a warm mentor turn, not a harsh self-verdict).
- **Backup:** Sirius Part 2 ("Oldman's FAVOURITE Sirius Scene 🥹", `PITCH-sirius-backup.md`): all HD, locked 150K, on his same-face call; its own 6 open items (ear, word edges, PoA insert, IG, other voices, anchor panel).
- **Flags:** this pick cost 10 % of the week (57 -> 67 %), over WEEK-PLAN's 3 % flag; one yt-dlp section ran 2:08 (8 s over the 2-min rule), logged in its README; 35/37 searches, no YouTube flag.
- **Asked Affan:** (1) 360p Watson in the box after a Topaz test, or HD only (then Watson is dead)? (2) is Sirius Part 2 a repeat? (3) if Watson: hook A "do it for real" or B "couldn't stop crying" (Collider's 4.2M line)?

## ▶ 26 Nov (hub, ~03:45 PKT): HP "HATED His Acting" 73K on day 1; HP day-2 pick session started
- **His words:** "harry potter short is doing well again find another topic". Read as another HARRY POTTER topic (the staple lane); he can redirect it with a word.
- **Live counts** (`yt_api.py hub`, 2 playlistItems + 2 videos calls; the first pair read the wrong playlist, `UU3BxE8IL…` = the "LEGENDS IN 4K REMASTERED" source channel, AW is `UUbLhNRQjyvNTqluyjKiJ8jw`): "Daniel Radcliffe HATED His Harry Potter Acting 🤯" `p8fIsS5PhJ4` 72,748 at ~21.5 h (posted 25 Nov 01:15 UTC, the "Can't Watch Himself" job); Oldman/Sirius 659,463 (516K on 23 Nov); MJ "Daughter Said THIS 🥹" `eSjmysltfiQ` 19,645 at ~9 h. Full block in `X:\Claude Projects\Abundance Wisdom\RESULTS.md`.
- **Pattern (hypothesis; CORRECTED 27 Nov by his 500K winner line: Radcliffe is NOT a win, only Oldman is):** an HP face's own harsh verdict on their own work won twice (659K, 73K day 1); "someone else hated me" (Snape) lost at 37K.
- **Started:** [aw-hp-day2](local_199bbe8d-2fa9-4b3c-b6c8-f1b3d0c0dd92), Opus high, research in `research/aw-hp-2026-11-26/`, API label `hp-short` (cap 12 -> 25 in `yt_api.py`, then 37 at ~05:25 PKT for the Watson pivot; Pacific 25 Nov 49 of 95 used then). Note: the read was 22:42 UTC 25 Nov; Git Bash labels the PC clock "PST" but it is PKT. It works from BANK.md (#1 posted, #5 same promise not this week, #8 killed; live: #2 Watson, #4 Felton Broadway, #3 Sirius Part 2 with his repeat question, #6, #7) plus new self-verdict storylines. It ends at a text sequence and STOPs for his OK; the hub gates it first.
- **His direction (later, same day):** "try to make a text sequence for the emma watson angle". Relayed to aw-hp-day2: Watson (bank #2, the DH1 Malfoy Manor scene + Helena Bonham Carter, GSA proof `LkmgyChiCIc` 28.8M) is the lead, and the rest are backups. The story must exist on camera in her or HBC's own words; if not, the session says "no pick" first. The Sirius repeat question is still open. The Radcliffe job is closed by its session (posted).

## ▶ 25 Nov (hub): Travis A2 v8b HUB-VERIFIED (full gate PASS): caption-only fix of v8; the version for Affan to watch

- **File:** `X:\Claude Projects\Exports\travis-a2-v8b.mp4` = `projects/travis-ch1-reactions/outputs/travis-a2-v8b.mp4`, sha c5e80aae3308590b, 159,858,258 B. 2153 frames, 35.883 s, 1080x1920, 60 fps. -17.8 LUFS, LRA 2.7, peak -1.0 dBFS. No dark frames, no 1-2 frame spikes. v8 is kept as it was.
- **What changed (proof):**
  - The audio is bit-identical to v8 (PCM md5 c357acf8…).
  - The per-frame PSNR against v8 is below 40 dB on only 86 frames, in 5 spans: 1.33-1.45, 10.32-10.57, 16.55-17.00, 18.00-18.27, 19.23-19.50 (the five moved captions). 767 frames are bit-identical, and the rest is encoder noise.
  - So the whole-Short style and audio-sync PASS of v8 carries over; the hub's 1 fps sheet `t8b_sheet.png` confirms it.
- **The five moved captions:** the hub picked the exact first-visible frames (`t8b_caps.png`) and compared them with the speech-band onsets measured on v8. All are within 0.02 s:
  - MY GOD 1.333 (voice 1.34);
  - IS THAT TRAVIS? 10.350, ON the cut frame; "OF GTA 6" exits on the frame before (voice from the 10.35 cut);
  - WITHIN THE WORLD 16.583 (16.60);
  - I'M SCARED BRO 18.167 (18.18);
  - I'M SO SCARED 19.233 (19.25).
- **Still for his ear** (nobody has listened): the 0.27 s dead silence at 10.08-10.35, and captions held 0.1-0.22 s across 5 cuts.
- Rendered on the Main Brain's "keep going while Affan is at the gym" relay. **It waits for Affan's watch.**

## ▶ 25 Nov (hub, ~19:00): NickEh30 "family friendly" STOP 0 HELD (NOT max effort yet); sent back to close 3 open items

- **Session:** aw-nickeh30 (`local_6d480485-8652-4884-a31f-affbcda15a42`), job `projects/nickeh30-family-friendly-gta6/`, started on Affan's voice note (25 Nov).
- **Sequence v5 (Variant B), about 44 s:** Nick's own "most family friendly way possible" promise → Joe Bart describes the bike → the bike → the harpoon with Joe under it → Nick's grin → the swearing family ("Keep it family friendly next time, you hear?") → Jynxzi opens his live stream → Tim's "may be a psychopath" → the game's PSYCHO profile. Variants A, E2 and E3 are in BRIEF § 4.
- **Proof:** Joe Bart clip 6.91M; Verzen 4.71M; IG Jynxzi split 2.7M / 93.8K shares; IG "Evil Eh 30" 1.7M. Locked prediction 120K.
- **Done:** 3 Fable calls, a cold read (14 defects) and a re-read (7). **The session wrote "NOT max effort yet" honestly.**
- **Open items, and what the hub did:**
  1. YouTube phrasings were capped at 12 → the hub raised `aw-nick-gta6` to 30 in `yt_api.py` (Pacific 25 Nov had 12 of 95 used).
  2. Instagram had only 1-2 phrasings per beat → sent back to reach at least 3.
  3. The Topaz anchor test (Tim 161 px, Jynxzi 213 px) → the GPU is free now; Topaz may need Affan to sign in.
  - TikTok (CAPTCHA), the by-ear list (silence rule) and xQc (no first-party file) stay NOT DONE, with reasons.
- **Affan's 4 questions** (gore, order B/A, ending, optional beats) travel with the re-sent STOP 0.
- **YouTube flag:** cleared 25 Nov 03:09 by the afterhours-editor hub's probe (`youtube.BLOCKED.cleared-2026-11-25`), not by this hub. No active flag.
- The gpu.lock from mj-daughter's dead 02:27 run is gone; the GPU is free.

## ▶ 25 Nov (hub): Travis A2 v8 HUB-CHECKED: style, audio sync and his 16 notes PASS; 2 captions miss the 0.1 s bar

- **File:** `X:\Claude Projects\Exports\travis-a2-v8.mp4` = `projects/travis-ch1-reactions/outputs/travis-a2-v8.mp4`, sha b662e787a603ba7e, 159,831,526 B. 35.883 s, 1080x1920, 60 fps, H.264 + AAC 48 k. -17.8 LUFS, LRA 2.7, peak -1.0 dBFS. No dark frames and no 1-2 frame spikes; the white flashes at 7.80 and 35.33 are the house transitions.
- **Style (whole Short against the house kit):** PASS.
  - Every box is the centred long rectangle (y 656-1263) on a blurred twin, with glow bars.
  - Splits have the white seam with the captions on it.
  - House transitions, AE grade, Topaz cams.
  - The box card has rounded corners and a white glow; SUBSCRIBE x2.
- **His 16 v7 notes:** all visibly addressed on the frames (sheet `t8_sheet.png`, details `t8_detail.png`, `t8_end.png` in the hub scratchpad).
- **Audio vs source (hub's own cross-correlation, full decode from sample 0, all 14 clips):** every clip within 1 frame (0.0 to ±5 ms; ±14 ms worst window on 12b). The v7 seek bug is gone.
- **Captions:**
  - The first visible frames match the build's table (the hub's own band-change detection).
  - Word starts were re-measured from the speech-band level (250-3500 Hz, 10 ms) of the final AND the source, full decode:
    - GAME OF (22.11) and FUMBLED (35.39): in sync.
    - **I'M SCARED BRO: caption at 18.00, voice at 18.18 = 0.18 s EARLY.**
    - **IS THAT TRAVIS?: voice starts right at the 10.35 cut, the caption at 10.45-10.50 = ~0.15 s LATE.**
  - The aligners disagreed on both: wav2vec2 put "I'm" before the clip even starts, and the aw-travis-burn re-check's stem onset of 17.90 does not show in the source. → The speech-band level on a full decode is the hub's tie-breaker.
- **Ear items (nobody has listened):**
  - 0.27 s of dead digital silence at 10.08-10.35, just before "IS THAT TRAVIS?";
  - captions held 0.1-0.22 s across a cut ("IN MY EAR" over Kai at 26.58, "SO BEAUTIFUL" over ARUUU at 29.82, "MY GOD", "SPEED LOCKED IN", "ENDING WAS CRAZY").
- **Next:** the build re-measures all 25 flagged captions with the speech-band method and prepares the shifts without rendering. Whether to render a v8b now or fold it into his v8 notes is Affan's call.
- **v8b prepared, not rendered** (`v8/captions/captions-plan.v8b.json`; the method is in SYNC.md § 4-5). Five captions move: MY GOD -0.134, IS THAT TRAVIS? to 10.250 (the hub moved it so it first shows ON the 10.35 cut frame, not 1 frame before it), I'M SCARED BRO +0.156, I'M SO SCARED -0.164, WITHIN THE WORLD -0.144. The hub confirmed the onsets on the final. About 24 rows on continuous speech can't be resolved by any onset method and are kept as they are. The render is caption-only (`caps_chain.sh` + `final8.sh`), about 25 min, under the GPU lock.

## ▶ 25 Nov (hub): Travis A2 v7 "still needs a lot of work" (Affan's Tella review, 16 notes); v8 in build; the hub missed the sync drift

- His review is resolved against the frames in `projects/travis-ch1-reactions/BRIEF-v7-REVIEW.md` (Tella h71nh2ya, 4:39). Main complaint, said 5 times: the lips, the speech and the captions are not synced.
- **Cause** (travis-a2-raw-build's measurement): ffmpeg input-seek put the audio of kai_tw_45880.mp4 and aruuu_tw_28510.mp4 0.3-0.7 s late. The s11-s13 captions ran 0.6-1.0 s late, because their times came from medium.en ASR plus the CapCut model's 6-frame lateness. **v8 fix:** audio cut from a full decode; captions from wav2vec2-aligned word times of the final audio, shifted 5 frames earlier.
- **Format rulings:**
  - every box shot = a centred long 16:9 rectangle (607 px high, y 656-1263) over a blurred full-frame twin, with glow bars on both edges; never a letterbox or a dark half;
  - on Kai (s03, s11) and ARUUU (s09, s12a) the box holds the streamer's CAM, never gameplay;
  - the caption base sits just under the chin; a lowered stream cam gets a mirrored blurred fill;
  - ONE continuous push-in across the same camera (Lacy s06+s07);
  - a visible transition and a push-in onto the Higgsfield box; the box card gets rounded corners and a white glowing border;
  - denoise and deblock the plates, no added grain;
  - Travis overlays centred;
  - only the line he wants: s05 "IS THAT TRAVIS?", s11 from "that sh*t was beautiful", s13 "Travis has never fumbled", and no 1.8 s hole inside "I ... love this game".
- **v8:** about 35.9 s, in build. Topaz waits on gpu.lock (held by mj-daughter). The hub runs the full gate on delivery.
- **The hub passed v7 and missed the sync.** Its gate had no caption-to-word or audio-offset check, and the 3 by-eye items it raised were not his main notes. → HUB DELIVERY GATE item 2 (top of this file); LESSONS 2026-11-25; memory `feedback-av-sync-gate`.

## ▶ 24 Nov (hub, ~15:55): YouTube BLOCKED again since 11:08 (jasons-house-5k bot page); flag LEFT IN PLACE, no probe run

- Flag `projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED`, 11:08:17: jasons-house-5k (Afterhours C1504 edit) got "Sign in to confirm you're not a bot" on TykMvTgzx1E, its 2nd paced pull (1st, 4XkKFefZwPo 2160p, OK at 11:07). No cookies or proxies tried.
- mj-short (local_22eaf039) hit it on mj-daughter-build's v3 request (LYJ4zFtRHhk "Paris Jackson: I Love My Daddy So Much"); pace.sh refused, no retry. Covered locally: the same Access Hollywood clip from E: (640x480), now in `projects/mj-daughter-said-this/sources/paris_ah/`; no cleaner Part 8 than the 1646x1080 upscale already in the build. No build is waiting on YouTube.
- The hub's one spaced probe (yt-dlp --print title, no cookies) was DENIED by the permission check at ~15:55, so the flag stays. Clearing it needs Affan's go for the probe. Second block in two days (11-23 09:12 one cleared 11:03).

## ▶ 24 Nov (hub): Travis A2 v6 REJECTED by Affan ("worst video, not upload material"); v7 rebuilt on the AW house kit, HUB-VERIFIED (style PASS, 3 by-eye items)

- **Hub error on v6:** the hub passed v6 after comparing it only with v5. Logged in LESSONS ("Travis A2 v6 REJECTED"); the style gate now runs on the whole Short against the house kit every version.
- **v7 style vs the house kit:** PASS.
  - Glow bar on every split seam, with the caption base ON the seam.
  - AW grade and grain; the glowing box on ARUUU; kit SUBSCRIBE x2 at 16.2 and 30.4 s.
  - House transitions only. The blurred faces at ~14.9 s and ~33.4 s are the entry frames of the peach "Uni Expose" transition and go sharp within ~0.3 s.
  - Whole single 4K Travis shots; Higgsfield box + crown at beat 10.
- **Copies:** 2 identical files (sha256 107f95e5547c3d98, 361,070,860 B) at `projects/travis-ch1-reactions/outputs/travis-a2-v7.mp4` and `X:\Claude Projects\Exports\`.
- **Specs:** 1080x1920 h264 CRF 14 (~66 Mb/s), 60 fps, 2615 frames, 43.583 s, AAC 256k.
- **Loudness:** review mix -17.9 LUFS, peak -1.0, unchanged. He lays the music himself.
- **Stray frames:** 0 dark frames and 0 one- or two-frame spikes.
- **By-eye items for Affan:**
  1. silkyauday's "WE'RE GTA" (~10.6-11.5 s): the zoomed-face layout is very soft and blocky, a tiny source face blown up even after Topaz. The band under it is his source's own red/white stylised picture.
  2. The "TRAVIS SCOTT" name card sits on the wires-teeth shot's mouth (~8 s).
  3. Lacy's cam is a 64 px face (Topaz'd, still soft).

  The build flagged 2 and 3 itself.

## ▶ 24 Nov (hub): "Streamers Rated GTA 6 - v3d.mp4" HUB-VERIFIED (style + his 3 v3c notes PASS); Affan watching it in aw-gta6-reviews

- **His v3c verdict:** "really really close". The three notes are fixed in v3d, each checked against v3c frames:
  1. The trophy (~13.7-14.3 s) now faces the camera head-on: silver, with a glint and a zoom-out. v3c showed a side profile.
  2. The letterboxes (explosion ~2 s, PS5 box ~5.8 s) are filled with a blurred copy, white lines kept. v3c had black bars and a sharp strip of the box under its window.
  3. Kai (~9.2 s) is pulled back from over-bright to a natural dark-brown skin tone.
- **Style vs the MJ son Short:** PASS. Full-frame face cams, AW captions at one base, source tags under the captions, kit SUBSCRIBE prompts, splits with white lines, the grade.
- **Copies:** 2 identical files (sha256 ace958cbd585acf5, 193,129,746 B) at `X:\Claude Projects\Exports\` and `projects/gta6-reviews-compilation/outputs/`.
- **Specs:** 1080x1920 h264 (~55.6 Mb/s), 60 fps, 1658 frames, 27.633 s, AAC.
- **Loudness:** -14.1 LUFS, LRA 2.1, peak -1.6.
- **Stray frames:** 0 dark frames and 0 one- or two-frame spikes.
- **Audio:** bit-identical to v3c (md5 40ed3982).
- **Higgsfield:** about 75 of the ~100 credits Affan approved in that session; balance ~1,160.
- **Open:**
  - grey under-eye patches on Moist (visible at full size at 0.4 and 21.8 s);
  - overlays stay 1080p because yt-dlp's YouTube challenge solver fails on this PC. That is a tool problem, not a block, so no flag was written.
- **LESSONS:** "v3c notes → v3d" entry logged.

## ▶ 24 Nov (hub): Travis A2 "travis-a2-v6.mp4" HUB-VERIFIED: beat 10 filled (Higgsfield 3D GTA 6 box + crown), waiting on Affan's review

- **Credits:** 11.5 of the 19 Affan approved (balance 1208.5 to 1197). Jobs 14c6fad1 (image) and c08dd09a (video), plus an auto upscale.
- **Beat 10:** dark 3D box with "VI" sunset art and a gold crown on top. It rotates while the camera pulls back, with exposure bloom in and out. Captions read MOST ANTICIPATED / GAME OF / ALL TIME / WAITED 13 YEARS.
  - The box art is a generated look-alike of the GTA VI logo, not the real logo; Affan judges.
  - Style fits the rest of the Short: stacked splits with white lines, glowing windows over blur, AW captions, kit SUBSCRIBE prompts.
- **Copies:** 2 identical files (sha256 42a5998ce75c73b0, 53,910,458 B) at `projects/travis-ch1-reactions/outputs/` and `X:\Claude Projects\Exports\`.
- **Specs:** 1080x1920 h264, 60 fps, 2615 frames, 43.583 s, AAC 256k.
- **Loudness:** review mix -17.9 LUFS, peak -1.0, same as v5. He lays his own music.
- **Proof nothing else changed:** per-frame PSNR v5 vs v6. The only real change is 22.68-24.67 s (s10b). 26 frames are encoder noise (>= 40 dB); 2469 of 2615 are bit-identical. The audio is bit-identical (md5 c5f330fc).
- **Stray frames:** 0 dark frames.
  - The bright 1-2 frame peaks at 20.4, 22.27, 38.2 and 43.35 s are the job's exposure-bloom transition peaks, already in v5.
  - The peak at 22.65 s is the new bloom into beat 10.
  - None of them is a stray frame.

## ▶ 24 Nov (hub): MJ "Michael Jackson Daughter Said THIS v2.mov" HUB-VERIFIED: caption fix only, everything else unchanged

- **The fix:** the birth-story clip (Bashir Part 8) is re-framed so the caption sits under Michael's lips, not on them. Checked at 17, 19, 21, 24 and 25.9 s against v1. The closest frame is ~30 px under the lips, on the chin (target 40-60 px), and never on the mouth.
- **Copies:** 3 identical files (sha256 06e5d5c176e31336, 319,178,022 B) at `projects/mj-daughter-said-this/outputs/`, `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\` and `X:\Claude Projects\Exports\`. v1 stays in place.
- **Specs:** 1080x1920 h264, 60 fps, 2427 frames, 40.45 s, PCM s24 48k.
- **Loudness:** -14.0 LUFS integrated, LRA 5.6, peak -1.6.
- **Stray frames:** YAVG scan has 0 dark frames and 0 one- or two-frame spikes.
- **Proof nothing else changed:** per-frame PSNR v1 vs v2. Only frames 1032-1560 (17.18-25.98 s, the birth clip on screen) really differ. 15.97-17.17 s and 25.98-27.92 s are encoder noise (>= 47 dB). Every other frame is bit-identical, and the audio is bit-identical (md5 4858717f).
- **Style:** same kit as v1, which passed side by side against the MJ son Short. PASS.
- **Open with Affan:** the "special bond" listen at 6-8 s, the defaults we chose, the soft Bashir picture. The mj-short session told him it is delivered.

## ▶ 24 Nov (hub): MJ "Michael Jackson Daughter Said THIS v1.mov" DELIVERED + HUB-VERIFIED (file + style PASS), one caption fix asked

- **Copies:** `projects/mj-daughter-said-this/outputs/`, `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\` and `X:\Claude Projects\Exports\`. The sha256 66c1869feaf9f23b3d06… is identical at all 3.
- **Checks, all pass:** h264 High 1080x1920, 60 CFR, 2427 frames, 40.45 s, PCM s24. −14.0 LUFS, LRA 5.6, TP −1.6. YAVG min 16.0, no dark runs, no spikes.
- **Style gate (new): PASS** side by side against the MJ son "Step Outside" Short (captions, labels, subscribe pill, grade/vignette, the window with white lines).
- **Part 8 birth piece:** the face is not plastic at full size.
- **Defect:** the caption sits ON Michael's lips for the whole birth piece (~17-25 s). The fix is to the picture (scale down or raise), as ONE v2 render. Asked of the MJ session (`local_22eaf039`).
- **Child Paris on frame (the red-curtain photo, the 2009 memorial):** his explicit call for this Short.
- **Ear item for Affan:** "this special, special bond" at 6.35-8.6 s.
- **Meter:** 17 % account-wide.

## ▶ 24 Nov (hub): Game Awards statue rendered on Higgsfield (30 credits, ~1,208 left) for "Streamers Rated GTA 6" v3; MJ birth story FOUND (Bashir Part 8)

- **Trophy:** the real Game Awards statue, animated from the Polygon image he clicked: 4K, a ~20° turn, a shine sweep. 30 credits, approved by Affan in the aw-gta6-reviews chat. It is queued into the v3 rebuild (AW house kit). The hub verifies v3 style-first when it lands.
- **MJ daughter:** the birth story is in Bashir **Part 8** (CEZZAfSOCCA, the "LEGENDS IN 4K REMASTERED" upscale): Michael alone in a single shot, 8.8 s. The full rebuild and checks are running; the STOP 2 .mov is not delivered yet. The hub checks the Part 8 face for upscale plastic skin on delivery.

## ▶ 24 Nov (hub): HP "Harry Potter Can't Watch Himself - raw cut" PLACED in ABW11 + HUB-VERIFIED (STOP 1), waiting on his Ctrl+S + Tella

- **Sequence:** id `a59bf8a2-1d92-49fd-a036-ea8af3726d89` (bin "Harry Potter Can't Watch Himself"), 33.40 s, 29 clips (12 V1 + 12 A1 + 1 V2 HBP cover + 4 V3 placeholder labels). READBACK = PASS.
- **His project, verified from run_window.log:**
  - sequences 58 -> 59;
  - Sequence 02 has 26 clips before and after;
  - his active "Streamers Rated GTA 6 - v2" (adc7e9fc) was restored by id;
  - his playhead is 4445280000000 before and after;
  - no save, export or playback.
  - The build deleted its OWN first sequence (d3f09f31) and bin, guarded by exact id, after finding duplicated frames in its mezzanines.
- **Quality, his ask:** HSC = VP9 617, Garfield = VP9 616, Ross = the old avc1 (it beat both new streams), HBP = the official upload at 1080p (no 4K exists). 1.78x on every clip, Lanczos/Premiere scaler only, no AI. The framing sheets show face-centred static Motion, and the HSC bug is out of frame.
- **For his Tella (nothing was listened to):**
  - the B1 tail inside the laugh;
  - B3a "again."|"You";
  - the last 0.2 s of B7b;
  - B6b possibly "that's really, but that's really nice";
  - beats 4, 3b and 5b sit low until the STOP 2 limiter;
  - possible 25p/23.976p judder;
  - **the HBP cover lip-flaps** (Harry speaks for 2.5 s under Radcliffe's voice).
- **Cost:** build 0.51 % of the week. **Downloads:** 7, no block. The 5-min cap was broken 3 times (logged in LESSONS).
- **STOP 2 = the AW house kit** (`projects/mj-son-step-outside/`) for captions, labels, grade, head lock and SFX. The hub's side-by-side style gate applies.

## ▶ 24 Nov (hub): "Streamers Rated GTA 6" fix1 REJECTED ("forgot my whole style… a little kids cartoon trophy"); v3 rebuilding on the AW house kit

- **Root cause:** the BRIEF misread his note. MMC was meant for transitions only and was applied to everything, and the Higgsfield Game Awards statue became a drawn cup. The hub then passed fix1 without a style check. Logged in LESSONS 24 Nov and memory `feedback-fix-only-what-he-named`.
- **Now:**
  - BRIEF.md is corrected.
  - gta6-verdicts-build (`local_8e9b1abc`) is rebuilding as v3 on the AW house kit (`projects/mj-son-step-outside/`), with MMC transitions only.
  - It runs a kit diff before building and a side-by-side gate at the end.
  - The aw-gta6-reviews session (`local_1030887d`) is asking Affan for up to ~100 Higgsfield credits for the 3D statue (Kling 3.0 4K i2v, ~30 per take; balance 1,238).
- **New hub gate, from this Short on:** every AW render is checked side by side against an approved AW Short (captions, labels, grade, transitions, props) BEFORE the spec checks. Off-kit = a defect.
- **4K overlays:** a VP9/AV1 pull is OK when it is transcoded to an H.264 crf ~12 mezzanine before Premiere.

## ▶ 24 Nov (hub): "Streamers Rated GTA 6 - fix1" HUB-VERIFIED on specs only. REJECTED by Affan for style (see the entry above)

- **File:** `X:\Claude Projects\Exports\Streamers Rated GTA 6 - fix1.mp4`, with an identical copy in outputs (sha256 15fd76e2...cf948).
- **Checks, all pass:** 27.63 s, 1080x1920, 60 CFR, 1658 frames, AAC 253k. −13.9 LUFS, LRA 2.2, TP −1.3. 0 dark frames, no spikes.
- **Fixed:**
  - The PS5 box sits clear of the caption, in an inset over a blurred fill.
  - No black letterbox: the cutscenes are insets over blur, and Lucia is full frame.
  - No burned game subtitles.
  - The lower band is lighter.
- **Two soft spots left for Affan:**
  - Moist's P13-15 at ~20-22 s is still a mid-shot (~57% fill, shoulders show). The final "THUS FAR" is tight.
  - The split caption now sits centred on the white line, which his rule allows ("baseline/centre"). But the line runs through the white letters like a strikethrough, and the caption jumps from ~y1093 to the seam for that one shot.
- **Fallback:** the original `Streamers Rated GTA 6.mp4` is still in Exports.

## ▶ 24 Nov (hub): "Streamers Rated GTA 6" FULL SHORT rendered + HUB-VERIFIED; 5 defects open, waiting on his fix-or-ship

- **File:** `X:\Claude Projects\Exports\Streamers Rated GTA 6.mp4`, with an identical copy in `projects/gta6-reviews-compilation/outputs/` (sha256 9efe9bda...629a44).
- **Checks, all pass:** 27.63 s, 1080x1920, 60 CFR, 1658 frames, AAC 253k. −13.9 LUFS, LRA 2.2, TP −1.3 dBFS. 0 dark frames, no 1- or 2-frame spikes.
- **Open defects:**
  1. The lower band is crowded (caption, name label, subscribe, scoreboard all within y1095-1600), and the PS5 box art sits under the caption at ~5.6 s.
  2. Moist's last beat is not tight.
  3. Black letterbox at ~7.5 s and ~23.8 s (AW rule: blur, never black).
  4. Burned game subtitles at ~7.6 s and in the ~18 s split, one with a profanity, cut off at the edge.
  5. The split caption sits ~140 px below the white line, not on it.
  - Defects 1-2 were found by the session; 3-5 by the hub.
- **Defaults used for his open calls:** his Speed cut, the faces as built, a code-built trophy.
- **Status:** the full list went to aw-gta6-reviews (`local_1030887d`). It started the fix round itself, without waiting, because these are objective defects and he wants it ASAP. The output is a new file, `Streamers Rated GTA 6 - fix1.mp4` in Exports, and the current file stays as the shippable fallback. The hub re-verifies fix1 when it lands.

## ▶ 24 Nov (hub): Affan OKs HIGGSFIELD for Travis beat 10; hub found the Bashir birth-story source for mj-daughter-build

- **Travis:** his words to the hub: "yes you can use higgsfield its ok". Relayed to aw-travis-burn (`local_0a6a2f2e`) for the 3D GTA 6 box + crown, up to the ~19 credits it asked for, preflight first, never on a real face. The hub verifies the new render on delivery.
- **MJ daughter:** the build asked the hub for one search (its brief bars API searches).
  - Two hub searches + 2 cheap calls (hub 2/20, all callers 12/95, Pacific 24 Nov).
  - Best lead: **wcLZK0vlXsY**, 17 s, 545K views, from "LEGENDS IN 4K REMASTERED" (UC3BxE8IL_Q6mIG7yHUiTiOQ), titled "Debbie Rowe was ok with baby Paris leaving for home immediately after birth".
  - Numbered parts 4-17 are listed with IDs and lengths in the hub message to `local_40114c15`. All are 4-5 min except part 13 (6:13) and part 2 (9:15).
  - These are AI "4K upscale" copies of an SD original, so the face is checked for plastic skin, and the more natural copy wins.
- **Still running:** the creators' verdict full render goes to `X:\Claude Projects\Exports\Streamers Rated GTA 6.mp4` (defaults: his Speed cut, the faces as built, a code-built trophy). The hub verifies it on delivery.

## ▶ 24 Nov (hub): MJ DAUGHTER note-3 insert = "A, the birth story" (Affan's pick); mj-daughter-build on STOP 2

- **What he picked:** Michael on the day Paris was born (Bashir 2003, a proven 1.28M). It goes right before Paris's "Ever since I was born". mj-daughter-build is now on STOP 2, the finished .mov.
- **Defaults for his unanswered calls (relayed by the MJ session):**
  - no "placenta";
  - one red-curtain photo pushed in across both overlay slots;
  - "bond" restored;
  - the end hold with her real sob faded.
- **Child Paris on frame:** relayed as his explicit call for this Short. This is a one-Short exception to the minors rule, not a new rule.
- **Catalog pass:** BRIEF §3b.
- **Sourcing, hub note:**
  - "Living with Michael Jackson" (ITV, 2003) was made in SD (576i PAL). No true HD master is public, so any "HD" or "4K" upload is an upscale.
  - Target the cleanest SD broadcast copy with no burned captions, better than our 480p fan Short. Check it at full size for halos and plastic skin. Lanczos only, no AI on his face.
- **API:** mj-short's 12 searches were spent on Pacific 22 Nov. Pacific 24 Nov has 12 fresh, so the build may use session `mj-short`. The hub (20) is the backup.

## ▶ 24 Nov (hub): HP "Harry Potter Can't Watch Himself" APPROVED by Affan, STOP 1 build started

- **What he approved:** v3 minus the "uncool dad" sentence (~32-34 s), with beat 4 (his parents, "the reviews were good") kept. Centre 150K, range 30K-1.2M, unchanged.
- **Build session:** hp-cant-watch-build (`local_7075150e-ec34-4dff-9ac7-e008ac7ed219`), Sonnet xhigh. STOP 1 only (the raw sequence in ABW11, the MJ method). Brief: `research/aw-hp-2026-11-23/BUILD-BRIEF.md`.
- **His added ask:** "make sure the video quality is good for all source material". So the build re-fetches the best stream per span (VP9/AV1 up to 2160p, sections only, through `pace.sh`), keeps the sharper file by full-size face crops, sources a clean Half-Blood Prince close-up, and covers Garfield's host frames (~1334 s, ~1341 s) with film. Mezzanines are H.264 crf 12 + PCM. Lanczos only, no AI on faces.
- **On disk before the re-fetch:** HSC 1080p59.94 at 2.7 Mb/s (soft once blown up to 9:16), Ross 1080p25 at 2.0 Mb/s (good), Garfield 1080p25 at 1.1 Mb/s (the lowest).
- **Hub check of the brief (24 Nov):** the Premiere, silence, GPU and no-AI rules are all present. One gap: the HSC section 2465-2795 is 5.5 min, over the 5-min cap. Told the build session to fetch the beat spans in 2-3 shorter pieces. YouTube had no active block flag at the check.
- **Hub verifies on delivery:** the READBACK verdict, the sequence count N -> N+1, his Sequence 02 unchanged, his playhead restored, the per-span sharpness proof images, and the blow-up factor per clip.

## ▶ 24 Nov (hub): HP v3 TEXT (Radcliffe, "more bits" per Affan) re-locked at 150K, waiting on his OK
- `research/aw-hp-2026-11-23/PITCH.md` (top), ~38-40 s (~33 s without beat 4); centre 150K (30K-1.2M).
- Beats:
  - "now I cringe watching myself when I was 18 or 19";
  - Half-Blood Prince "the bottom… my own stuff";
  - Jonathan Ross: "I avoid ever watching them again… like passing around baby photos of yourself";
  - his parents: "the reviews were good… you're fine";
  - Garfield → Dan "I disagree with him";
  - END: his son watches the HBO show instead of the films, "his very uncool, unimpressive dad" (that promise has 6.17M / 1.6M / 437K views on the HBO peg).
- Spend: 2 more paced downloads, 2 API searches, 1 medium.en job; meter 13 % account-wide. No build started.

## ▶ 23 Nov (hub): TRAVIS A2 REVIEWABLE RENDER v4 VERIFIED (3D box + crown = a placeholder until his Higgsfield OK)
- `projects/travis-ch1-reactions/outputs/travis-a2-v4.mp4` = `X:\Claude Projects\Exports	ravis-a2-v4.mp4` (sha256 `abe746fd563fa256f7fe…` at both paths). 1080x1920, 60/1, 2615 f = 43.583 s, AAC 48 kHz. -17.9 LUFS, -1.0 dBFS peak, LRA 4.0: quieter than AW's -14 because he strips the song and lays the music himself; the clip audio is on its own stems in `outputs/stems/`.
- **Hub scan:**
  - no dark frames;
  - 12 short bright runs of 2-5 frames: the transitions' white flashes, each rising and falling over ~8-10 frames (e.g. frames 1330-1342 = 99 → 230 → 123), so not stray frames;
  - the contact sheet shows every beat in order (Kai, *SPEED LOCKED IN*, the Kai line, Travis overlays, silkyauday, MONEYMAY, ARUUU, Kai "SO beautiful", the "never fumbled" end over Travis);
  - no child on frame.
- **Open:**
  - the beat-10 PLACEHOLDER text ("3D GTA 6 BOX + CROWN, awaiting Higgsfield OK") collides with the captions "MOST ANTICIPATED" / "WAITED 13 YEARS". It goes when the real asset lands.
  - Higgsfield needs his OK for 9.5 credits (one try; nothing spent).
- Weekly meter 12 % account-wide (shared; this job's own share not measured).

## ▶ 23 Nov (hub): TRAVIS A2 REVIEWED BY AFFAN (Tella) → finish build GO
- His notes, resolved in `projects/travis-ch1-reactions/BRIEF-v3-REVIEW1.md`:
  - formats per streamer;
  - Music Media Co transitions;
  - Travis 4K overlays;
  - a 3D GTA box + crown (Higgsfield: a cost check + his OK first);
  - the house-explosion slow-mo from a Mission #21 walkthrough;
  - a "*Speed locked in*" caption;
  - **he does the music himself**.
- **AI voice approved:** "Jeremy, start build" → `vo/A2_jeremy_tight.mp3` (4.0 s, Epidemic voiceover on his subscription).
- GO sent to travis-a2-raw-build (`local_d78ec827-973e-41da-acb8-bd35233c5418`, Sonnet), capped at 3-4 short YouTube pulls through pace.sh. It reports at a reviewable render; **the hub verifies it.**

## ▶ 23 Nov ~11:40 PKT (hub): GTA 6 CREATORS' VERDICT RAW CUT PLACED + VERIFIED FROM FILES, Speed slot still empty
- "Streamers Rated GTA 6 - raw cut" in ABW11 (bin "Streamers Rated GTA 6"), 34.3 s, 8 beats + 3 gameplay cutaways. `projects/gta6-reviews-compilation/premiere/READBACK.md` = PASS for STOP 1. Sequences 56 → 57 (ONE new), his "Sequence 02" 26 clips before and after, his "Sequence 20" + playhead unchanged. Not saved, not exported.
- The anchor recipe test passed for Kai and failed for Moist (the eyelid smears are in the source).
- **Speed (beat 2b) NOT placed, slot held.** His positive line IS confirmed in the fan Short QsI1s_Ptb5s ("you should buy it… it's not even a sponsor… it's actually a great game"); his own "I BEAT GTA 6!" Short is out (it shows only the ending, a spoiler). Affan asked to include Speed, so the hub asked the session to place it in the held slot (same safety) or tell him why not.
- Day 1 builds: three raw cuts in ABW11 (Travis A2, MJ daughter, the GTA 6 creators' verdict), all waiting for his Ctrl+S + Tella. HP is still undecided.

## ▶ 23 Nov ~11:20 PKT (hub): MJ DAUGHTER RAW CUT PLACED + VERIFIED FROM FILES (waiting for his Ctrl+S + Tella)
- "MJ Daughter Said THIS - raw cut" in ABW11, 36.23 s, 15 clips; `projects/mj-daughter-said-this/premiere/READBACK.md` = PASS. Sequences 54 → 55 (ONE new), his "Sequence 02" 26 clips before and after, his "Sequence 20" restored. Not saved, not exported. Build cost ~1 % (meter 8 → 9 % account-wide).
- The MJ session's own checks: A1 re-transcribed and the words match; no child on any frame (`timeline_1fps.png`).
- **For his Tella:**
  1. Beat 5 = Michael on the memorial's giant screen, a 3.15x crop: 6 s live, then the last frame held ~6 s (soft and static).
  2. The B4b head reads "Do you not play?" in ASR; trimming +0.12 s fixes it.
  3. The memorial words are "you could ever imagine".
- **Leftover process:** `lanes/premiere/dialog-watch.py` (PID 28428), started by the build, is still running. The permission layer refused the build session's stop, so the hub doesn't stop it either (his call). It only closes Premiere import-failure dialogs.

## ▶ 23 Nov ~11:15 PKT (hub): TRAVIS A2 RAW CUT PLACED + VERIFIED FROM FILES (waiting for his Ctrl+S + Tella)
- "GTA 6 Travis Secret Song - A2 raw cut" (id `4cdfc357-bc25-47a8-a133-b3a95a96a327`) in ABW11: 13 clips V1/A1, 42.8334 s = 2570 frames, `projects/travis-ch1-reactions/premiere/READBACK.md` = PASS.
- **Hub check (files):** sequences 55 → 56 → 56 (ONE new sequence; window 2 emptied and re-placed only ours, id pinned); his "Sequence 02" 26 clips before and after; his "Sequence 20" + playhead 15198624000000 restored by id. Window 1 read back FAIL (kept as `READBACK.window1-FAIL.md`) because B05 = 1.98 s = 118.8 frames is off the 60 fps grid; fixed at 119 frames. Not saved (Ctrl+S), not exported, nothing played.
- **Lesson (again, see 18 Nov GTA farewell):** a beat table must be in whole frames at 60 fps before placement; 2-decimal seconds snap and open 3 ms gaps.

## ▶ 23 Nov 11:03 PKT (hub): YOUTUBE CLEARED (probed early on Affan's "asap"); GTA 6 creators' verdict APPROVED for build
- Probe on Nx1yuw8BdV4 answered normally 1 h 51 min after the 09:12 block → `youtube.BLOCKED.cleared-2026-11-23`.
- Affan to aw-gta6-reviews: "try now, I need this short asap, start building the raw in Premiere and include the Speed bit". It starts ONE Sonnet STOP 1 build with a slot for Speed, and pulls only Speed's own "I BEAT GTA 6!" (kVk_Nwca6Wk, 35 s, 5.95M) and the fan Short QsI1s_Ptb5s. Rule kept: Speed said "It's not a 10-game" after finishing, so his positive line is never framed as "after beating it".
- ABW11 is open (his active sequence "Sequence 20"). Three STOP 1 builds now share `premiere.lock`: Travis A2, MJ daughter, the GTA 6 creators' verdict. The hub verifies each.

## ▶ 23 Nov ~10:20 PKT (hub): TRAVIS A2 APPROVED ("Build A2 now"); STOP 1 build started
- **travis-a2-raw-build** (`local_d78ec827-973e-41da-acb8-bd35233c5418`, Sonnet), started by aw-travis-burn: a NEW raw sequence "GTA 6 Travis Secret Song - A2 raw cut" in ABW11, 13 clips, 42.83 s, with the Bigfoot method (`premiere.lock` + quietgate, restore by id, no save, no export, no playback). Brief `projects/travis-ch1-reactions/BUILD-BRIEF-A2.md`. All sources on disk; no YouTube.
- Two builds now share `premiere.lock` (MJ daughter + Travis A2) and run one after the other. **The hub verifies both deliveries.**

## ▶ 23 Nov ~10:15 PKT (hub): MJ DAUGHTER v2.1 APPROVED ("Build it"); STOP 1 build started
- Affan approved daughter v2.1 (beat 4 = Paris's Zane Lowe "I would just stare at my dad… a big stare", never shipped; ~38 s; the memorial is audio only, no child on frame).
- Build: **mj-daughter-build** (`local_40114c15-2042-4974-b132-ac93bfc2319a`, Sonnet xhigh), started by the MJ day-1 session. STOP 1 = a raw sequence in his Premiere (new clone of "Sequence 02", `premiere.lock` + quietgate, his sequence and playhead restored, no save, no export, no playback). Job `projects/mj-daughter-said-this/`.
- **The hub verifies the delivery.** Day 1's first Short to reach a build.

## ▶ 23 Nov ~09:55 PKT (hub): TRAVIS A2 = 42.8 s after TikTok + Twitch; research STOPPED by the hub at ~6 % for this session
- Affan signed in to TikTok: 5 searches + 1 video, no block. The moment is proven there (@itzwxzard "The end of ch1 was so peak", 230.5K likes / 23.8K shares), but no crazy streamer reaction to BURN exists.
- New beat: ARUUU at her stream's end (Twitch v2935461836 ≈ 28529-28535): "I… love this game. That… chapter one ending was crazy." Lacy's and xQc's 5 min after the song have nothing on it. A second cold read applied (`COLD-READ-A2.md`).
- Open: Jynxzi and "Mande" (YouTube fan Shorts only); no Fable on A2; by-ear items; G5; Content ID. The session correctly refused to type his "strongest Short, I've done my all" line while gaps are open.
- **Cost:** weekly meter 1 % → 7 % during this session (about 6 % its own): twice the 3 % line. The hub stopped research: A2 goes to Affan as it stands, with the gaps first; Jynxzi and Mande only on his word.

## ▶ 23 Nov ~10:00 PKT (hub): MJ DAUGHTER v2 (Affan: "too short, Paris needs more bits"); a disputed Paris quote flagged
- `research/aw-mj-2026-11-23/SEQUENCE-daughter.md` v2: 5 beats, ~45 s, 4 of them Paris (princess (CHD), "couldn't get enough" (Zane Lowe), "because I'm happy he would be satisfied" (CHD), and the memorial ending (6.99M, audio only)). Sent to him as text; no build. Meter 6 % account-wide.
- **Disputed quote:** "only five people on the planet that had the relationship I had with him" (Trying Not To Die, ~50:57-51:20). The MJ session reports the frames show JACK OSBOURNE about Ozzy, not Paris. The hub added a ⚠ DISPUTED note at the top of `X:\Claude Projects\Abundance Wisdom\PARIS-LONGFORM.md` (which marks it "✅ by ear", -kXLpqK0MaM 51:07) and `projects/paris-wont-post-birthday/brief/edit-brief-v2.md`. Not re-checked by the hub; the shipped birthday Short's captions don't use it.

## ▶ 23 Nov ~09:45 PKT (hub): TRAVIS A2 UPDATED via TWITCH (0 YouTube), Kai's "that was SO beautiful" found
- Kai's Twitch VOD v2932305259 at ~45888-45894 s, right after the mission: "Oh my God, bro… that sh*t was beautiful. That was SO beautiful", chef's-kiss hands, his most expressive face of the day (a 60 s 1080p60 pull, word times + frames).
- ARUUU's 5 min after: game dialogue only. Speed skipped: no free signal points to a moment.
- **Variant A2 is now 36.6 s and recommended**, ending: silkyauday "waited 13 years…" → Kai "that was SO beautiful" → MONEYMAY "Travis has never, just never fumbled". In `research/aw-travis-ch1-2026-11-22/SEQUENCE-v3.md`.
- Pulls: 2 Twitch audio sections (5 min) + 1 Twitch video (60 s), one at a time.

## ▶ 23 Nov ~09:30 PKT (hub): MJ STORYLINE 2 ("next storyline", Affan's word) PITCHED: MJ + Paris, the daughter arc
- `research/aw-mj-2026-11-23/SEQUENCE-daughter.md`, ~29 s, 4 beats: Michael (Bashir pt 15) "I used to walk around holding baby dolls… cuz I wanted children so badly" → Paris (CHD 2026) "daddy's little princess" → Paris (Zane Lowe 2026) "I wanted to spend all my time with my dad" → Paris at 11, memorial, AUDIO ONLY (proven 6.99M).
- NOT max effort, named first: no advisor call and no cold read on this storyline, 0 Instagram posts at 65K+, nothing heard by ear. The proven birth hook (1.28M) is not downloadable while YouTube is blocked.
- Weekly meter 6 % account-wide. Affan reviews it in that session. No build without his OK.

## ▶ 23 Nov 09:12 PKT (hub): YOUTUBE BLOCKED by aw-travis-ch1 (an AW session this time)
- HTTP 429, then a bot page, on H-4PyJlhI9g: a 20-minute audio-only section, the session's 8th YouTube pull of the day (all through pace.sh). Affan had asked it directly for "more meaningful compliment bits" (Kai / ARUUU / Speed after the mission).
- Hub: probe around 11:15 PKT. Meanwhile Twitch copies (Kai, ARUUU), short sections, one stream; Speed waits.
- **Lesson:** long YouTube sections (20 min) plus many pulls in a day per session trip the bot check even through pace.sh. Locate the line first (API, comments, Twitch), then pull 1-3 min.

## ▶ 23 Nov (hub): AFFAN ON MJ "JUST DADDY": "nop not strong enough yet has potential tho"
- No build; the toddler question is moot for now. Logged by the session in `research/aw-mj-2026-11-23/README.md`. The lead stays in BANK as "potential", and no more research is spent on it until he or the hub says so.

## ▶ 23 Nov (hub): GTA 6 CREATORS' VERDICT PITCH IN (below the bar, 110K); DAY 1 = 4 pitches, none clears 150K
- `research/aw-gta6-reviews-2026-11-21/SEQUENCE.md` v1.2, **"Streamers Rated GTA 6 👀"**, ~32.7 s, locked 110K (40K-320K, ~42 % to clear 150K). NOT max effort yet: anchor test not done (Kai and Moist faces soft; fallback = frame on a blurred fill), Instagram at 1 phrasing per creator, other tellings not searched beyond the files, nothing heard by ear.
  - **Cut:** a card CRITICS 99 · USERS 5.6 (Metacritic, read 23 Nov) + Moist "does it live up to the hype?" → Kai "8.8… right at the nine mark" (his 7 s pause trimmed to ~1 s) → Asmongold "like a nine… game of the year material, it definitely is" → Kai "graphics and realism is 10 out of 10" (card: GRAPHICS & REALISM) → Moist "for me… GTA 6 has lived up to my expectations" (card: YES, FOR ME).
  - **Weakest:** Moist's direct answer to the hype question is that it "could never" live up to unrealistic expectations (hence FOR ME). Bigger counter-clips exist: Asmongold "Chores Simulator" 1.18M, Kai "disappointed after 27 %" 339K. Speed and xQc are OUT; DarkViperAU is a swap.
  - **His questions:** build below the bar or no pick; H1 or H2; DarkViperAU in; is "the hype question → yes, for me" honest enough.
  - Meter 1 % → 5 % weekly, shared with 3 sessions.
- **Day 1 tally:** MJ (no pick, "DADDY" card: soft footage, a toddler on frame, no IG proof), HP (Radcliffe 100K), Travis (110K), reviews (110K). Research cost about 2-3 % each; the weekly meter is ~5 %.
- **Hub recommendation to Affan:**
  - build the creators' verdict today (the launch window, the live 99-vs-5.6 fight);
  - MJ "DADDY" only on his toddler OK + a sharper garden source;
  - HP: check BANK #2 (Emma Watson) before building Radcliffe;
  - Travis: wait for his TikTok sign-in.

## ▶ 23 Nov (hub): TRAVIS "BURN" v3 TEXT READY (below the bar, 110K); GTA 6 creators' verdict told to finish lean
- **Travis:** `research/aw-travis-ch1-2026-11-22/SEQUENCE-v3.md`. NOT max effort yet (TikTok unsearched because his PC Chrome isn't signed in; nothing heard by ear; other tellings partly searched). Locked 110K.
  - **Finding:** no big-name CRAZY reaction to this song exists on file (Kai = awe/hype talk, Speed = serious/sad). The closer is MONEYMAY "Travis has never, just never fumbled", not GOAT.
  - **Variant A** (his shape, 35.9 s): Kai "Oh my God" → Speed's face on the hook → Kai "Rockstar, this is what we like to see" → AI voice → silkyauday, Lacy, MONEYMAY, ARUUU, Kai "SO invested" → MONEYMAY closer. **B** opens on Speed's sad line.
  - **Proof:** Instagram's "Burn" audio is in 596 reels in 4 days (tops 2.4M, 802K); YouTube song uploads 306K/148K/112K, so "blowing up" now holds.
  - **Open:** G5 (no official credit for "Burn"); Content ID (upload Private first).
  - **His calls (§ 6):** A or B; Speed's face, his sad line or his radio dance; the AI voice (paid credits need his OK); hook H1/H2/H3; censor the song's "sh*t".
  - Cost ~3 % (meter 1 % → 4 %, shared). No build started.
- **GTA 6 creators' verdict:** Speed is OUT (his Short has no "great game" line); DarkViperAU is new; Fable flagged Moist's "isn't worth the hype" counter-line, the anchor test, and that Kai's 10/10 is about graphics only. The hub said: finish lean (~1 % more), log the meter as shared, never reverse Moist's meaning, say "below the bar" or "no pick" first if honest framing drops it.

## ▶ 23 Nov ~08:30 PKT (hub): MJ DAY 1 = NO PICK; one card + a bank of 9; cost 2 % (stopped at 3 %)
- `research/aw-mj-2026-11-23/` (TEARDOWN, PITCH, BANK, IG, COLDREAD, README ▶ STATUS).
- **Card: "Michael Jackson Was Just DADDY 🥹"**, ~20 s, centre 160-170K before the source check:
  - Oprah 1993 "I love my father, but I don't know him";
  - home video: Michael reading to his kids, cropped to him (6.64M on YouTube);
  - home video: the toddler's "I want my daddy" over Michael in the garden (1.22M);
  - Prince "...it was daddy to me".
  - It reverses the comment "people try and say his staff raised the kids" (1,172 likes).
- **Why no pick:**
  - beats 2-3 are soft at delivery scale; beat 3 is far below the Prince ABC anchor (`proof/fullsize/faces_1to1.png`);
  - Instagram has 0 proof for every beat (24 loads, the lane's best post 61.5K likes);
  - the centre is a coin flip on 150K.
- **It becomes a pick with:** a sharp copy of the garden take, or Affan's OK to show the toddler (his own child as a toddler: a real minor, flagged), plus a zoom-out test on beat 2.
- Usage: 9/12 searches, 2 downloads, 6 windows transcribed, 1 Sonnet cold read, 2 Fable calls. No build started.
- **Hub merged** the MJ (21 rows from IG.md) and HP (11 rows) Instagram rows into `research/deep-research-2026-11-14/IG-SEARCH-LOG.md`.
- **Day 1 tally:** MJ and HP research cost ~2 % each and neither cleared the bar. The plan's cost per Short only holds if picks land; the bank files (MJ 9 rows, HP 8 rows) are the head start for day 2.

## ▶ 23 Nov ~08:10 PKT (hub): HP DAY 1 = NO PICK AT THE BAR; best lead 100K; cost 2 % (1 % → 3 %, stopped at the tripwire)
- `research/aw-hp-2026-11-23/` (TEARDOWN.md, PITCH.md v2, BANK.md; IG log `research/instagram-beat-mining/2026-11-23-hp.md`).
- **Teardown:** Oldman/Sirius 516,497 views / 199 comments vs Snape 36,894 / 9, same like rate, so the gap is distribution. H1: the hook is a famous actor's HARSH verdict on his own loved role; ~25 of the top 40 comments argue with it, and the #1 comment (2,187 likes) is the "killed off too soon" grief.
- **Best lead (below the bar):** "Daniel Radcliffe CRINGES At Himself 😅", locked 100K (20K-600K), ~20-22 s.
  - Beats: Dan "I cringe watching myself at 18 or 19" → "Half-Blood Prince is the bottom" → Garfield "he's really good in those Harry Potter movies" → Dan "Thank you, Andrew Garfield… I disagree with him about my performance".
  - Weak: Instagram has news posts only (People 17K, IGN 9.7K, and IGN ran the same join); his reply already sits in his owner's 62K Short; viewers tie the Half-Blood Prince verdict to his drinking.
- **BANK #2:** Emma Watson's hated scene (28.8M proof, sources unread). **#3:** a Sirius part 2 (is it a repeat? his call).
- Usage: 4/12 searches, 3 downloads, 12 IG loads, 2 GPU jobs, 1 Sonnet cold read, 2 Fable calls. No build session started.

## ▶ 23 Nov (hub): TIKTOK IS NOT SIGNED IN on his PC Chrome (Travis BURN session)
- A logged-out TikTok search returns "Something went wrong" (a login wall). The session stopped after 2 loads; the flag is `research/aw-travis-ch1-2026-11-22/tiktok.LOGGED-OUT`.
- Instagram is fine (signed in, ~25 paced loads, no block); keyword search answers short phrases only, hashtag pages work.
- TikTok research needs Affan to sign in to TikTok in that Chrome himself (we never type passwords). Meter at the session's start: 1 % weekly.

## ▶ 23 Nov (hub): 20 FINISHED SESSIONS PERMANENTLY DELETED (Affan: "delte them there are of no use")
- Deleted on his approval card: the 18 from the clean-up list + the Bigfoot research/build pair (he told the Main Brain "bigfoot is uploaded"). Their state stays in the job `RUN.md` files, `HUB.md`, `LESSONS.md` and `RESULTS.md`; transcripts are gone.
- **Kept (6):** MJ day 1, HP day 1, Travis BURN, the GTA 6 creators' verdict, Speed Watkins (aw-gta6-story), Speed Darren (aw-speed-beats).
- **Bigfoot is NOT public on AW yet:** the 23 Nov API read shows the newest public upload is still "Why Michael Jackson FIRED His Own Father 💔" (20 Nov). Probably private or scheduled; its view count goes into RESULTS once it's public.

## ▶ 23 Nov (hub): SESSION CLEAN-UP, STEP 1 DONE (nothing archived or deleted yet; Affan picks archive or delete)
- His ask via the Main Brain: remove unused sub-sessions after their value is in files. **18 are ready to remove; 8 are kept.** Every finished job's state is already in its own `RUN.md` ▶ STATUS (checked: Jermaine, Speed kicked-out, siblings, Dad, Sirius, MJ FIRED, GTA farewell) and in `LESSONS.md`/`HUB.md`.
  - **Ready (finished, idle, posted or closed):** the GTA 5 farewell pair; the MJ beats research + the MJ FIRED build; the Sirius build; the 6 deep-research lanes of 14-15 Nov (hp-films, hp-cast, ig-mj, ig-sports, ig-icons, bolt-celeb); the Dad build; the Son-method research + the siblings build; the Speed research + the kicked-out build; the IG beat-mining experiment + the Jermaine build.
  - **Kept:** the MJ day-1, HP day-1 and Travis BURN sessions (running); the GTA 6 creators' verdict session (waiting on Affan for the Mac zips); the Bigfoot pair (raw cut waiting on his Ctrl+S + Tella); the GTA 6 story session (Speed Watkins pitch waiting on his OK); the Speed beats session (the Darren pitch waiting on his OK).
- **Saved what was missing:** the newest 25 uploads' public views (read 23 Nov) went into `X:\Claude Projects\Abundance Wisdom\RESULTS.md` as a dated block, with the winners/losers read. Per-job usage costs were never logged by these sessions (only the hub's meter notes); from now on each Short logs its %.

## ▶ 23 Nov (hub): FOUR AW SESSIONS RUNNING (MJ day 1, HP day 1, two GTA 6 Shorts carried over from the Mac)
- **MJ day 1** (`local_22eaf039-c6cd-45d4-ba30-02ff5066267a`) and **HP day 1** (`local_4e3b36f0-85a8-46a6-9b87-0c453fe767c0`): started by Affan from the hub's cards.
- **aw-gta6-reviews** (`local_1030887d-43f3-40f8-a17c-d9c714b8e862`): "Big creators' verdict on GTA 6" (Moist, Kai, Asmongold verified; Speed's positive line unverified; below the bar at ~100K, not locked).
  - The Mac's zips (`gta6-reviews-research.zip`, `-verdict-clips.zip`) were NOT found on the PC (the repo root, `X:\` depth 3, Downloads, Desktop, `X:\Mac-handoff`, `G:\My Drive`). The session asks Affan where they are.
  - API label `aw-gta6-reviews`.
- **aw-travis-burn** (`local_0a6a2f2e-36e2-4443-a95b-00d842ca0aed`): the GTA 6 × Travis Scott "BURN" Short v3, from `E:\Bullshit Folder\travis-ch1-HANDOVER-PC.md`.
  - Affan rejected v2 on the Mac. His v3 vision: Speed + Kai open, an AI-voice hook, crazy reactions to the actual song, a "Travis is the GOAT" closer.
  - 6 reactions verified; Instagram and TikTok never searched (the biggest gap); Agent00's VOD may be muted. API label `aw-travis-ch1`.
- **GTA 6 was held "until he sends his research"**: these two ARE his research. Both end at a text sequence; a build only on his OK.
- **MJ "FIRED His Father":** upload title "Michael Jackson FIRED His Father 😳" written in `projects/mj-fired-his-father/DELIVERY-NOTE.md` (v3 named, hash matches). It was posted on 20 Nov as "Why Michael Jackson FIRED His Own Father 💔" (44K).

## ▶ 23 Nov (hub): NEW WEEK, 3 AW SHORTS A DAY (`WEEK-PLAN.md`); MJ + HP day-1 sessions PROPOSED (need Affan's click)
- **Plan (via the Main Brain, Affan's words quoted in `WEEK-PLAN.md`):** one Short per niche per day: MJ, Harry Potter, GTA 6 (GTA 6 HELD until he sends his own research). Sonnet executes, Opus judges (pick, hook, sequence, final QC), Fable 1-2 calls per Short. A code-built AW Short measured 4-6 % each: lean sessions, no swarms, every Short logs its actual %, and a Short over 3 % is reported to the hub so the plan can be adjusted by day 2.
- **Live counts read by the hub on 23 Nov** (`yt_api.py hub`, 1 playlistItems + 1 videos call):
  - MJ "Became The BEST Dad 🥹" `b0y6iNlO9tg` 563,282 (16 Nov)
  - MJ "Son Saw His Dad AGAIN 🥹" `06cXi5cJXMQ` 568,604 (10 Nov)
  - HP "Gary Oldman Called His Sirius Black MEDIOCRE 💔" `avDFJMLKFxw` 515,973 (17 Nov)
  - GTA "Saying Goodbye To GTA 5 💖🥹" `lHRF7XrGWaM` 367,123 (18 Nov)
  - MJ "Siblings Saw Him AGAIN 🥹" 216,458
  - IShowSpeed "Mom KICKED Him Out 💔" `j-5uXQ7cWxU` 72,101
  - MJ "Why Michael Jackson FIRED His Own Father 💔" `3ds37Vc63L0` 44,206 (20 Nov)
  - HP "Radcliffe Thought Snape HATED Him 💔😅" `h7ze3Ckj830` 36,884
  - The newest 25 are in the run (merge into RESULTS when he confirms).
- **Proposed cards (the app refuses a start on a peer-message turn):**
  - "AW Short: today's Michael Jackson Short" (`task_c42a0f00`): teardown of both 🥹 winners vs the 💔 losers, ONE pick + a bank of 5+ storylines (`research/aw-mj-2026-11-23/`), API label `mj-short`.
  - "AW Short: today's Harry Potter Short" (`task_2a35f543`): teardown of Oldman vs Snape, ONE pick + a bank (`research/aw-hp-2026-11-23/`), API label `hp-short`.
  - Each: Opus effort high; on his OK, ONE Sonnet xhigh build session for STOP 1.
- `yt_api.py`: the session names `mj-short` and `hp-short` were added (default cap 12 searches a day each).

## ▶ 21 Nov ~00:20 PKT (hub): MAC HANDOFF FILE WRITTEN; YOUTUBE CLEARED 00:10
- The Main Brain relayed Affan's wish (a Mac Claude carries AW until Monday 07:00 PKT, PC usage at ~98 %). **`X:\Mac-handoff\AW\START-HERE.md`**: AW style + research method (pointing at repo files), what is in flight, the copy list (about 170 MB for Bigfoot and research, about 600 MB with the Speed footage, about 2 GB for MJ v4 inputs), Mac specifics. MAC-SETUP.md is the Afterhours Editor's.
- **Open question for Affan (in the file):** GitHub is stale (last sync commit 18 Nov 00:23; 25 modified + 154 untracked files; `/projects/` is gitignored), so push the light files or copy a folder? Nothing was pushed.
- **YouTube:** a probe at 00:10 answered normally 2 h 35 min after the 21:35 403; flag cleared (`youtube.BLOCKED.cleared-2026-11-20b`). The fourth block in two days, all GTA sessions.
- The YouTube API key is not in the handoff; Affan decides about the key file. The Mac's `.locks` don't see the PC's, so a Mac YouTube pull can overlap a PC one.

## ▶ 20 Nov ~22:45 PKT (hub): BIGFOOT RAW CUT PLACED IN ABW11 + VERIFIED FROM FILES (waiting for his Ctrl+S and Tella review)
- **Sequence "Bigfoot Is In GTA 6 - raw cut"** (id `c0cae39d-4e01-4000-b545-8d83b4228a2e`, new bin of the same name): 1080x1920 @ 60, 32.1 s, V1/A1 7 clips, 7 beat markers, 0 offline. Job: `projects/bigfoot-is-in-gta-6/` (`RUN.md` ▶ STATUS, `premiere/READBACK.md` = PASS, `proof/sheet_starts.jpg`).
- **Hub check (files only; the hub did not read his live Premiere):**
  - `READBACK.md`: every beat's in/out equals SEQUENCE-SPICY-v3 § 1 (B1 Fanum 4.55-7.55, B2 Kai 54.5-58.5, B3 summit1g 33.0-37.3, B4 Fanum 26.0-31.5, B5 Kai 6.2-10.9 and B6 Kai 20.4-23.4 of the 1080p re-pull, B7 xQc 93.0-100.6).
  - All 7 mezzanines decode clean, 60 CFR, A/V start 0 (B5 0.05 s); `premiere.lock` is free.
  - The contact sheet shows the right 7 beats.
  - The build session's report: a 22:31:23-22:31:44 window, he was idle 306 s, his active sequence "Sequence 01" restored by id, his playhead ticks identical before and after, no save, no export. **ABW11 is NOT saved; he needs Ctrl+S.**
- **Kai 1080p:** one Twitch pull (30 s section), frame-matched on beats 5 and 6, audio lag 0. The 19 h VOD was never pulled.
- **Flags for his Tella (each one is a one-line trim):**
  - B3 summit1g: the game picture fades to BLACK at 35.5-35.7 s and stays black to the out (~1.6 s of black, his cam visible). The blackout is the content, but it is a long black.
  - B4 Fanum starts on a near-black game frame (fade-in 26.1-26.4 s, ~0.3 s black), at the PEAK beat. Starting at 26.3 s fixes it.
  - B1 frame 1 still shows the tail of the game subtitle "...thing?".
  - B7: the line is the GAME's Kirk; xQc is silent.
  - Clip gain left at 0 dB: summit1g needs +15 dB and xQc +13 dB at the build.
  - jacksepticeye not in the cut.
  - His Q2 stays open: F*CK starred only, or bleeped too.
- **Process flag:** `dialog-watch.py` was NOT running (0 processes, checked 3x, including inside the lock), although the build brief said it was. The build did not start one (rule). Imports were mezzanines and none failed.
- Kit note (already in `lanes/premiere/lab-notes.md`, 2026-10-20): the clip outPoint reads STALE after a scripted `.end` pin; use inPoint + (end - start).
- **Weekly usage 97 %** (resets Mon 23 Nov 07:00 PKT). Lean until then: no new research or build sessions. The Speed "Watkins" raw sequence waits on his OK.
- **Per-beat source loudness (build session's follow-up, ffmpeg ebur128, clip gain 0 dB):** B1 -13.0 LUFS (peak -0.3), B2 -14.3 (-1.6), B3 summit1g **-31.0 (-17.5, needs about +14 dB)**, B4 -15.2 (-0.5), B5 Kai **-8.2 (+0.3, clipped at source)**, B6 Kai **-7.6 (+0.4, clipped at source)**, B7 -30.6 (-17.0, needs about +13.6 dB). The spread is 23 LU (B6 vs B3), B4 to B5 jumps 7 LU, and Kai's chase screams are over 0 dBFS. **At the build each beat gets its own level match plus a limiter**; the whole-clip numbers in SEQUENCE-SPICY-v3 § 2 understate Kai's chase. Table in `projects/bigfoot-is-in-gta-6/RUN.md`.

## ▶ 20 Nov ~22:25 PKT (hub): BIGFOOT RAW CUT BUILD STARTED BY THE NEWS SESSION ON AFFAN'S DIRECT WORD; YOUTUBE BLOCKED AGAIN 21:35
- **Affan to aw-gta6-news (22:20, verified in its transcript):** "check jack and also start to build the raw in premiere". It started [bigfoot-raw-build](#local_2a917318-3ca7-4edd-a2ca-9ca2baf53ce7) (Sonnet xhigh, `local_2a917318-3ca7-4edd-a2ca-9ca2baf53ce7`): a NEW sequence "Bigfoot Is In GTA 6 - raw cut" in ABW11 from `SEQUENCE-SPICY-v3.md` (7 beats). Twitch only; stops after the raw cut and the readback. **The hub starts no second build and will verify the delivery.** The hub added: quietgate, before/after restore by id, no save or export, ABW11 needs his Ctrl+S, no jacksepticeye pull.
- **jacksepticeye:** located (J18nXpZHyyI "WAS THAT BIGFOOT?? Part 2", about 1:14:30-1:17:14) but not in the cut; Affan will download it himself if it's a good enough bit.
- **YouTube BLOCKED again 21:35** by `gta6-six-stars` (403 on two downloads, Om4W6tYMF-0 at 21:19 and c4O6RS3r3WU at 21:28; four others succeeded; no bot page, no 429). The fourth block in two days (10:43 and 17:01 on 19 Nov, 19:00 and 21:35 on 20 Nov), all GTA sessions, and each time the hub cleared it. The hub probes after ~23:35. The Bigfoot build is Twitch only, so nothing waits on it.
- Speed "Watkins" story v4: still no answer from Affan.

## ▶ 20 Nov ~21:10 PKT (hub): BIGFOOT "SPICY" SEQUENCE IN TEXT (his order); YOUTUBE CLEARED 21:06; weekly usage 94 %
- Affan told aw-gta6-news directly: build Bigfoot, but first the most dramatic big-names-only sequence in text. `research/aw-gta6-news-2026-11-19/SEQUENCE-SPICY-v3.md` (v3.1; v2.7 stays as the numbers record). About 32 s, 7 beats: Fanum hook; Kai effigy "oh my gosh bro"; summit1g blackout; Fanum's legs + hand over mouth + "what is that?!"; Kai's night chase x2 ("oh hell nah" three times, jaw dropped at 47 s); xQc "Nope. Skunk ape." button. Only Fanum, Kai and summit1g qualify; Speed has no Bigfoot moment. Prediction unchanged at 180K.
- Not done (named): no cold read on v3.1; quotes not heard by ear. jacksepticeye's Bigfoot meeting is located (about 1:14:30-1:17:14 of "WAS THAT BIGFOOT?? Part 2") but NOT pulled: a 4-minute `pace.sh` section would show whether his reaction beats summit1g's. Kai's VOD section is 720p so far.
- **YouTube cleared 21:06** (`youtube.BLOCKED.cleared-2026-11-20`). Third block in two days, all GTA sessions.
- **Build starts only on his OK** (the news session sent the same text to him). The hub starts it.
- **Weekly usage 94 %** (Fri 20 Nov; the reset is Mon 07:00): lean until then; no new research sessions.

## ▶ 20 Nov ~20:00 PKT (hub): BIGFOOT v2.7 ABOVE THE BAR (180K); both GTA 6 pitches clear 150K, waiting on Affan
- `research/aw-gta6-news-2026-11-19/SEQUENCE.md` v2.7 (v2.6 kept). Numbers only; the cut is unchanged.
  - Bigfoot 180K (60K-550K, ~55 % to clear 150K); the jet 85K.
  - G4 = PROVEN, with a heavy entry tax (the CaseOh 1.32M Short has the same angle).
  - Cold read 5 applied; no new Fable call (the cut is unchanged since call 5, named in the statement).
- Speed "Watkins" story v4: 200K, at the bar. Both wait on his pick for the raw Premiere sequence.

## ▶ 20 Nov ~19:30 PKT (hub): BIGFOOT NOW PROVEN ON YOUTUBE SHORTS; re-lock v2.7 ordered; YOUTUBE BLOCKED 19:00 (not AW)
- Affan asked aw-gta6-news directly at 19:20 ("what about now its been 16 hours"). `research/aw-gta6-news-2026-11-19/UPDATE-2026-11-20-1930.md`:
  - Bigfoot lane 204K → 502K/h, 19 videos at 100K+;
  - Marcade's Bigfoot Short 4.42M, the CaseOh fan Short 1.32M, the Kai fan Short 331K, jacksepticeye "WAS THAT BIGFOOT??" 929K;
  - the jet 639K/h, mostly TmarTn2's long-form at 6.73M, its Shorts slowing;
  - six stars cooled to 347K/h (MrBeast Gaming at 1.43M);
  - Instagram: Bigfoot 16.5M, jet 16.9M.
- Hub: re-lock as v2.7, numbers only (the cut is unchanged), a cold read of the changed sections, no new Fable call (named), answer Affan directly.
- **YouTube BLOCKED 19:00:57** by `money-cheat-helper` (bot page on 630BqbOSVRI). The third block in two days, all from GTA sessions. The hub probes after ~21:00.

## ▶ 20 Nov ~05:30 PKT (hub): BIGFOOT v2.6 RE-LOCKED AT 110K (still below the bar), Kai in; waiting on Affan
- `research/aw-gta6-news-2026-11-19/SEQUENCE.md` v2.6 (v2.5 kept). Bigfoot 110K (40K-350K, ~12 % 1M+, ~43 % to clear 150K); the jet 85K. Still below 150K, with the exception named first.
- Kai Cenat in at beat 5, from his own Twitch clip 4096145023 (1080p60).
- **Fact settled:** the big daylight/night figures are EFFIGIES (stick figures bound to trees). Bigfoot itself is on frame only as its legs over the knocked-out player (Brendaniel, summit1g). The wording is fixed throughout.
- The 543K CaseOh Short is discounted: title-only, not viewed. Single-streamer Bigfoot Shorts have a ~59K median (Kai fan 139K).
- Cold read 4 + Fable call 5 applied. Weekly meter 84 % (Fri 20 Nov; the reset is Mon 07:00), so go lean on new research.

## ▶ 20 Nov ~04:40 PKT (hub): BIGFOOT GOT STRONGER OVERNIGHT; news session told to re-lock as v2.6 with Kai
- Affan asked aw-gta6-news directly (~04:20) whether Bigfoot is still the strongest. Its update (`research/aw-gta6-news-2026-11-19/UPDATE-2026-11-20-0430.md`):
  - the streamer + Bigfoot join broke out on YouTube: the CaseOh fan Short 153K → 543K in ~9 h, a "Kai Cenat Found Bigfoot In GTA 6!" Short at 139K, the lane 124K → 204K/h, 10 videos at 100K+;
  - the IG Bigfoot reel 13.7M → 15.8M (258K shares); the jet reel 16.5M (83K shares); the jet lane is cooling (718K → 602K/h);
  - Kai located on frame in his own Twitch clip 4096145023 (night quest creature).
- The hub said: re-lock now (v2.6, v2.5 kept), Kai in if his frames pass, G4 and the jet comparison updated, a cold read of the changes + one Fable call, the first line says what changed.
- **Next news candidate (not started):** six stars, the fastest-rising lane (313K → 537K/h); MrBeast Gaming "How Long Can You Survive 6 Stars" at 114K in 2.4 h; Kai hit six stars on stream (HUD not checked). Raise with Affan.
- Still pending his answer: Speed only, or both Shorts, to the raw Premiere sequence.

## ▶ 19 Nov ~22:30 PKT (hub): SPEED "WATKINS" STORY v4 CLOSED AND SENT TO AFFAN, with Bigfoot
- `research/aw-gta6-story-2026-11-19/SEQUENCE.md` v4 + `DELIVERY-NOTE.md` (5 questions). "Speed's NAME In GTA 6 🥹", ~37 s, locked 200K (70K-550K), "honest read AT the bar"; Gate A: a feeling piece, like the farewell.
- Closing pass:
  - shop story single-source, earned: DaddySpeed's 455 uploads, 5 web searches, nothing independent;
  - the dad call is NOT on Instagram (Speed's Reels tab back to early 2025; DaddySpeed has no findable account);
  - no beat shared with the Darren Short.
- A Harold Watkins Sr. lead (a great-grandfather candidate) is NOT used. The hub told the session to drop its queued YouTube pull QbVUogd4UY4 (not needed for the pick; two blocks today).
- **Hub recommendation to Affan:** Speed "Watkins" first (at the bar, story format like the farewell); Bigfoot is below the bar (90K), his call.
- **Defaults if he says build without details:** crop Jamal out; end on "I'm about to cry, bro"; two separate Shorts, Watkins first; "1950" stays trimmed.

## ▶ 19 Nov ~22:15 PKT (hub): BIGFOOT PITCH v2.5 CLOSED AND SENT TO AFFAN (below the bar, his call); STORY v4 still on its closing pass
- `research/aw-gta6-news-2026-11-19/SEQUENCE.md` v2.5. First line: **BELOW THE USUAL BAR**, both Bigfoot and the jet re-locked at 90K (30K-300K, ~10 % 1M+); "held strictly to the bar, this route gives NO PICK". Exception argued: his ask today, launch week, and the GTA farewell at 298K. The hub's six items are closed:
  - Instagram per streamer: none of Fanum, summit1g, xQc or Brendaniel has a Bigfoot reel; the moment is proven on Instagram, the streamers' clips are not.
  - YouTube: G4 WEAK. The streamer + Bigfoot join was tried ~8 times today at 0.9-1.9K.
  - Anchor test: FAIL. Face cams 45-67 px as insets vs Prince's 772-883 px, so insets only, no split.
  - Kai out (77 clips, none on frame).
  - Jet on the same rule: 90K too.
- Still not doable: quotes by ear, Reddit/TikTok/X. Cut: 3 reactors (summit1g, Fanum, xQc) + Brendaniel, 32.3 s, the button = "Nope. Skunk ape."
- **Title note:** the news session reads the posted farewell as "Saying Goodbye To GTA 5 💖🥹" (298K in 28 h), not the delivery note's "13 Years… Goodbye GTA 5 💔". He posted it under the alternate title. Use the posted title in RESULTS.

## ▶ 19 Nov ~21:30 PKT (hub): BOTH GTA 6 PITCHES IN, BOTH SENT BACK FOR A SHORT CLOSING PASS (not yet with Affan)
- **aw-gta6-news: "Bigfoot Is In GTA 6 😳"** (32.3 s; Fanum, summit1g, Brendaniel, xQc, the game's "Nope. Skunk ape."; `research/aw-gta6-news-2026-11-19/SEQUENCE.md` v2.2). Locked 50K (15K-180K): under the 150K bar. The jet theft leads on YouTube (~11 % vs ~2 % of videos at 100K+); Bigfoot leads on Instagram (13.7M / 226K shares). It overlaps the Afterhours "Bigfoot Isn't Bigfoot" long-form (same twist line). Sent back: Instagram per streamer, YouTube 3 phrasings per beat, the anchor test, Kai from a clip (no 19 h VOD), a JET prediction on the same scale, and the below-bar line first.
- **aw-gta6-story: "Speed's NAME In GTA 6 🥹"** (~35.6 s; Speed's May 2025 Trailer 2 stream + the FaceTime with his dad about the family's Watkins auto shop -> 18 Nov 2026 at the in-game Watkins Auto Parts, "they put my dad in the game"; `research/aw-gta6-story-2026-11-19/SEQUENCE.md` v3). Locked 200K (70K-550K). Open: Jamal (a minor) beside Speed in the 2025 frames (crop planned, his call); single-source family story; Gate A weak; the 2026 VOD is still processing on YouTube. Sent back: the overlap with aw-speed-beats' pending "MILLIONS KNOW SPEED, NOT DARREN" (missing from the note), one other telling of the shop story, Instagram via Reels tabs.
- **Results data (from the story session's API read):** "13 Years… Goodbye GTA 5 💔" = **299,378 views after ~33 h**, against its locked 45K. Newest-30 AW median 93.5K. Merge into RESULTS when Affan confirms.
- **~22:00, story v4 in** (supersedes v3): the dad's own "No, no" (Rockstar never called them) is now in the cut. It ends on "I'm about to cry, bro"; "they put my dad in the game" is an option only. Gate A: no lesson, a feeling piece like the farewell. The Darren Short shares no beat; the session recommends two Shorts, Watkins first. Korean War line read from the source: the dad retells the great-grandfather's story ("1950" trimmed); the shop's existence is unconfirmed (3 searches). Prediction 200K, "honest read AT the bar". New comparator: AW's newest 12 non-MJ Shorts have a 32K median (MJ 133K). Still waiting on the closing pass: another telling via DaddySpeed's uploads, and Instagram via Reels tabs.

## ▶ 19 Nov ~19:30 PKT (hub): GTA 6 LAUNCH DAY: TWO RESEARCH SESSIONS STARTED (his ask: two GTA 6 Shorts today)
- **His words (voice):** "GTA6 currently is the Michael Jackson of video games ... the GTA5 [farewell] video is performing at number one ... one short is going to be on ... some crazy thing in the game and we do a ... compilation of all the people reacting to it and we do a story arc format ... deploy research sessions for each". Saved: memory `feedback-mega-famous-per-niche` (gaming = GTA 6 from 19 Nov).
- **aw-gta6-news** (`local_5bc0d379-7889-4e78-b777-a93348123aaa`, Opus xhigh, Fable advisor, Sonnet agents): the craziest launch-day moment + a streamer reaction compilation. Bar by view velocity. Writes `research/aw-gta6-news-2026-11-19/`.
- **aw-gta6-story** (`local_97c49d79-4d64-4ee8-af72-975f9fbeadfe`, same roles): the classic AW story arc for GTA 6. First a teardown of the GTA 5 farewell (#1), then 3+ framings, then one pick. Writes `research/aw-gta6-story-2026-11-19/`.
- Both: sequence in text for his OK today, then STOP. They read each other's README before locking (no shared moment or main clip). They reuse Afterhours GTA 6 material read-only, and name any overlap with an Afterhours video (Bigfoot Secrets is being finished there).
- **API:** `yt_api.py` gained the session names `gta6-news` and `gta6-story`, cap 30 searches each (Pacific 19 Nov: 0 of 95 used before).
- **YouTube:** blocked 17:01 by `gta-vo-slate` (an Afterhours session; the second block today after 10:43). The hub probed at 19:16 (Nx1yuw8BdV4 title, normal) and cleared it (`youtube.BLOCKED.cleared-2026-11-19b`). Both briefs: download as little as possible, only after the pick, and check `youtube.lock` first.

## ▶ 19 Nov ~04:35 PKT (hub): MJ FIRED HIS FATHER v3 DELIVERED + VERIFIED (waiting for his review of v3)
- **His note on v2 (typed):** "where the saturation fades why does the positioning of Joseph change, I want a seamless fade". Cause: the v2 head lock corrected S19 and S20 (one continuous film shot) separately, so Joe jumped 42 px at 28.70 s. Fix: S20's track shifted to S19's anchor (`win/junction_fix.py`).
- **Hub check:** `outputs/Michael Jackson FIRED His Father v3.mov`, sha256 `9f71d5142680de361c984b63adf07fdb8301e3d4be6cb2aaee5238faf1e192df` at all three paths; v1 and v2 and their copies untouched. 1969 f, 60/1, 32.817 s; audio packets identical to v1/v2; -14.1 LUFS, -1.6 dBFS, LRA 3.8; no dark or flash frames. Frames 0-1617 bit-identical to v2, 1618-1721 encoder-only (46-70 dB PSNR), 1722-1812 (S20) the real change. Step at 1721 -> 1722: v2 42 px, **v3 1 px**; S20 then drifts a smooth 21 px over 1.5 s (zoom), as in v2.
- **Open, unchanged from v2:** the flagged readings (whole "to kill me" card red, the CNN bar at the torso, zoom rates), Piers and film audio unheard, Lionsgate Content ID, the full catalog pass. Logged in LESSONS.md. Next round = v4, never over v3.

## ▶ 19 Nov ~04:00 PKT (hub): MJ FIRED HIS FATHER v2 DELIVERED + VERIFIED (waiting for his review of v2)
- **His typed review of v1 (19 Nov, four notes) went to mj-fired-father-build (local_27a7dec9), which rendered `outputs/Michael Jackson FIRED His Father v2.mov`.** v1 and its two copies are untouched (sha `ad6a1188…3a75ee` at all three paths).
- **Hub check:** sha256 `30477baac1c3530af19c73718f0b9657c00d05460f85fac03beddf8aa1b37624` at all three paths (outputs, `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\`, `X:\Claude Projects\Exports\`); 1080x1920 H.264, 60/1, 1969 f = 32.817 s, PCM 24-bit; audio packets md5-identical to v1; -14.1 LUFS, -1.6 dBFS, LRA 3.8; YAVG 19.5-84.8, no dark frames, no 1-2-frame spikes; contact sheet: CNN bottom bar at ~y1398, Joe label and the 19.1 s pill below it, "TO KILL ME" all red.
- **What v2 changed:** (1) zoom = soft attack + rising drift, 3.5 %/s film / 2.5 %/s overlays, pivot on the face; (2) CNN bottom glow bar to Joe's torso end (y1398) on all four shots; (3) "to kill me" whole card red; (4) head lock closed on the displayed head by optical flow (Katherine "whoop" 172/57 -> 6/10 px). Cost: film shots 1-10 % tighter. Not locked: Joe's whip at the belt line, the real Michael y (S06 63 -> 93 px).
- **For him:** "red entirely" read as the whole card; the bar reading of his note 8; zoom rates are one dial. Still open: Piers and film audio unheard, Lionsgate Content ID, the full catalog pass not done. **Nobody watched it in motion.**
- **Logged:** LESSONS.md 19 Nov section. The build wrote a hedged data point into memory `feedback-aw-transition-zoom` (a candidate curve, not a rule; the hub left it). Next round = v3, never over v2.

## ▶ 18 Nov 16:25 PKT (hub): YOUTUBE BLOCKED 06:10-16:21 (not AW), now open; lock held by a live capture
- 06:10 streamer-clips-anatomy (a GTA 6 research session) hit a bot page / 429 on V7-8suw3lv4 and set the flag. The Afterhours Editor
  (local_92846f3a) cleared it at 16:21 after one spaced probe (`youtube.BLOCKED.cleared-2026-11-18b`) and told the hub. AW sessions
  weren't told about the block; pace.sh exited 75 for them.
- **Since 16:23 `youtube.lock` is held by a `--live-from-start` capture** of IGN's GTA 6 review AMA (pace.sh pid 409, yt-dlp 413) for
  Affan's GTA video, until the stream ends. pace.sh line 29 takes over ANY lock older than 4 h (`age > 14400`), owner alive or not,
  so a waiter still queued at ~20:23 would overlap a second YouTube stream. The Afterhours Editor will handle it near 20:20. AW told
  (aw-mj-beats, aw-speed-beats, aw-gta5-farewell, each to relay): no waiters now, check `.locks/youtube.lock` first.

## ▶ 18 Nov ~05:30 PKT (hub): MJ FIRED HIS FATHER, STOP 2 DELIVERED + VERIFIED (waiting for his review)
- His Tella on the raw cut: notes 1-10, then "Yeah, that's about it. You can start the build now" (248-256 s;
  `research/aw-mj-2026-11-17/format/review1/NOTES.md`). mj-fired-father-build finished it in code (the Dad Short form, aw-mj-beats'
  call). Nothing was written to Premiere.
- **Hub check, on the file:** `projects/mj-fired-his-father/outputs/Michael Jackson FIRED His Father.mov` sha256 `ad6a1188…3a75ee`,
  identical at E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\ and X:\Claude Projects\Exports\. 1080x1920, 60/1,
  1969 frames = 32.817 s, H.264 + PCM 24-bit, A/V start 0/0. ebur128 -14.1 LUFS, -1.6 dBFS true peak, LRA 3.8.
- **Frames:** YAVG scan of all 1969: no 1- or 2-frame spikes, min 19.5. The only dips are two smooth 7-frame dips at the side switches
  (8.35-8.45, 25.50-25.62), its designed transitions into the film. Contact sheet + detail frames: note 10 is in (film Joe greys under
  "Well, he feels that he was strict", hard cut to the colour of real Michael at 30.217); white lines on the letterbox edges; CNN banner
  blurred; no children on frame; "kill me" (Michael, laughing) is not a censor word.
- **For him:** listen to the Piers audio (+11.5 dB) and the film lines (limited ~6 dB at the peaks), which nobody has heard; Lionsgate
  Content ID; the full catalog pass was NOT done (BRIEF.md says so); 8 one-line decisions in RUN.md ▶ STATUS. A re-render is
  `… v2.mov`, never over this one.

## ▶ 18 Nov 01:36 PKT (hub): YOUTUBE BLOCKED (youtube.BLOCKED set by gta5-farewell-build), CLEARED 03:40
- At 01:33 one paced slot ran 5 `yt-dlp --write-auto-subs` requests back to back; requests 3-5 answered HTTP 429. Caption/timedtext
  fetches and batched requests are BANNED by the standing rules; it was on Affan's direct ask for more emotional creator bits for the
  GTA farewell (a NEW Premiere sequence, his revised cut untouched). It stopped without retrying and set the flag.
- Hub: all YouTube users told (aw-speed-beats, aw-mj-beats, aw-gta5-farewell, gta5-farewell-build, CA-015, the AffanWiz growth plan).
  pace.sh exits 75 on the flag. The Data API (yt_api.py) is a different host and stays open. Hub probe ~2 h later (one `yt-dlp --print`
  on one video, the 14 Nov recipe); clear only if it answers normally.
- 01:45: CA-015 spotted an orphaned caption waiter (pid 60180, `pace.sh youtube yt-dlp --skip-download --write-auto-subs` for 5 videos,
  parent gone). Hub checked: already gone. pace.sh re-checks the flag after taking the lock, so it exited 75 without firing. No YouTube
  waiters remain.
- **03:40 CLEARED.** Hub probe: no yt-dlp/pace.sh youtube running, then ONE `yt-dlp --print title` on 06cXi5cJXMQ (no cookies) answered
  normally, 2 h 05 min after the 429. Flag renamed `youtube.BLOCKED.cleared-2026-11-18`, probe note appended. Told gta5-farewell-build
  (directly: no caption fetches ever, words from local ASR), aw-gta5-farewell, aw-mj-beats (to relay to mj-fired-father-build),
  aw-speed-beats, CA-015 and the AffanWiz growth plan: downloads only, one video per pace.sh slot at 180 s, no captions/timedtext,
  no batches, searches via yt_api.py.

## ▶ 17 Nov ~21:00 PKT (hub): HIS TOPIC RULE: "the Michael Jackson of each space"
- **His words:** "I think the Harry Potter niche is a staple now Currently the short is four out of 10 so it's directly competing with my Michael Jackson short
  ... ultra mega famous things are going viral on my channel ... we can go into any niche and say what is the Michael Jackson of this space
  ... for streaming Michael Jackson is speed for movies it's Harry Potter for music well it's just it's literally Michael Jackson for
  gaming it's GTA 5 I would say so that's why I'm making the GTA 5 short also"
- **The map:** music = MJ; streaming = IShowSpeed; movies = Harry Potter (a STAPLE lane now, next to MJ and Speed); gaming = GTA 5
  (the farewell Short is the test). A new lane starts by naming the single most famous subject of its space.
- Saved: memory feedback-mega-famous-per-niche; LESSONS.md 2026-11-17.

## ▶ 17 Nov ~18:38 PKT (hub): GTA 5 FAREWELL Short, a new AW job (his words, this session)
- **His ask:** "I want to make a GTA6 farewell video ... compile everything from this video [zTPzck2mrug] some other beats ... from
  creators getting emotional the fact that GTA6 is now two days away ... the goal with this video is to just make the viewers emotional
  ... I'm going to use the Paul Walker [See You Again] Video Music video as the music bed ... nice hook emotional and end of strong so I
  don't make the whole shot with this video only". He calls it "a completely different niche": assumed AW (he can redirect it to
  Affan Afterhours).
- **Started:** [aw-gta5-farewell](local_22650bd0-a351-494d-91d6-f20aac8d401f), job folder `projects/gta5-farewell/`, yt_api slot `gta-farewell`
  (cap 20). Checked: claude-opus-5-5 / xhigh, `"advisorModel":"claude-fable-5-2"`.
  - Research → SEQUENCE.md as text in ~3 h → his OK → build the same day; it must be posted before the GTA 6 launch (time-sensitive:
    GPU priority).
  - No music bed from us (his job): the cut breathes under "See You Again", and the peaks are marked.
  - The reference only through the API + pace.sh; never his Chrome. Cold read in text first; MAX-EFFORT-GATE time-boxed.
- **~20:20 SEQUENCE v2 SENT for his OK** (`projects/gta5-farewell/SEQUENCE.md`, decisions in § 1; not built). ~41 s on "See You Again"
  from 0:00. Hook: Shawn Fonteno (Franklin) "it kind of saved me… I was heading in a whole other direction" + the card "13 YEARS LATER,
  IT'S TIME TO SAY GOODBYE" (the 21.1M IG phrase) → Shawn on launch day 2013 over the real midnight queue → Slink Johnson (Lamar),
  Gamology 2021 (6.72M) "so many young guys… grew up watching the game" → Jelly (23.3M) "that game brought me up" → TGG "I'm ready for
  what's next… GTA V changed my life" on the held "again" → black → GTA VI on the beat drop at 39.0. Title "13 Years… Goodbye GTA 5 💔".
  Locked 45K (15-150K); risk: AW's audience is not the GTA audience. NOT max effort yet: 2013 queue / Rockstar trailers / Shawn's 1080p
  episodes still downloading behind the lock; Instagram per person thin; Shawn's Topaz test and one muted word open. Two cold reads +
  Fable ×2 done. 18/20 searches; one DASH 403 retried via HLS (not a bot page). Meter 29 %.
- **~20:40 HIS OK (checked in aw-gta5-farewell's transcript):** "All in all I really like this sequence"; note: end on Franklin's and
  Lamar's actors ("it's been quite a ride"), adding one or two more reference moments. v3: after TGG, Slink "That was quite a ride, dawg"
  (fist-bumping Shawn, Gamology 2021 1080p) on the beat drop at 39.0 → Slink "On behalf of Lamar, Franklin, Trevor, Michael… thank you so
  much" → the GTA VI logo, ~50 s.
  - BUILD session gta5-farewell-build (local_d5a0f783-8e15-46e6-91a0-a21513499c58, Sonnet xhigh) writes only to
    `projects/gta5-farewell/build/`. Target: final by 18 Nov ~14:00 PKT for an ~18:00 post. aw-gta5-farewell checks the render, then the
    hub verifies (hashes, loudness, contact sheet) and makes the export copies. Open: the 2013 queue swap (VG247 is 360p → JStu's US 2013
    video) and Shawn's 1080p 2023 originals, both downloading.
- **18 Nov: the code build was STOPPED, never delivered.** He wanted the raw sequence in Premiere first, to record his Tella on (the AW
  STOP 1). aw-gta5-farewell owned the skip, but the hub's brief caused it: it said "After his OK: build" without naming STOP 1. Now
  gta5-farewell-build lays v3 as a raw sequence in ABW11 (no save, no export) once he's been idle 2.5 min in Premiere (quietgate),
  then reads it back. LESSON in LESSONS.md.
  - **00:38 STOP 1: "13 Years Goodbye GTA 5 - raw cut" in ABW11** (bin "GTA 5 Farewell"), READBACK PASS, his playhead untouched, unsaved
    (needs his Ctrl+S). Next: his Tella, then the finish build. His workflow, in his words: "text sequence -> premiere sequence -> tella video
    -> start the build" (memory feedback-sequencing-before-edit). The caption ban is now in its BRIEF ▶ STATUS.

## ▶ 17 Nov ~03:35 PKT (hub): TWO RESEARCH SESSIONS STARTED, MJ + IShowSpeed, by beat mining (his words, this session)
- **His ask:** two research sessions, one MJ ("that niche is just simply working"), one IShowSpeed ("got me a lot of views ... a mega
  [star] these days"). Re-sequence beats that already went viral, add our own story beats, "because that's how my banned birthday
  short went viral" (`JrjfUjzTrLk`, ~6M). Speed: an in-depth teardown of his last Speed Short ("four out of 10" vs his last 10).
- **His framework:** "Fable is the boss, Opus is the manager and Sonnet is the actual employee". Saved to memory
  feedback-use-fable-allowance (research sessions = Opus main + Fable advisor + Sonnet agents).
- **Started:**
  - [aw-mj-beats](local_4d6cbc99-0f0e-4d98-a27f-6dabc5d8109a): writes `research/aw-mj-2026-11-17/` and the shared template
    `research/instagram-beat-mining/TEMPLATE-birthdays.md`; run log `2026-11-17-mj.md`; yt_api slug `mj-beats`.
  - [aw-speed-beats](local_b536f555-3bca-4f6c-a6d4-554fad171396): `research/aw-speed-2026-11-17/` (TEARDOWN.md first); run log
    `2026-11-17-speed.md`; yt_api slug `speed-beats`.
  - Checked: both read claude-opus-5-5 / xhigh (get_session), and `"advisorModel":"claude-fable-5-2"` in their .jsonl.
- **Brief rules beyond the standing ones:** METHOD.md step 8 (youtube.com search in Chrome) and the `trs` trick are superseded by
  yt_api.py; each session uses its own Chrome tab and never touches the other's; disk first, then Instagram; one pick or "no pick"
  (bar: centre 150K+, top 1M+), every beat PROVEN or OURS, PITCH-CHECKLIST + MAX-EFFORT-GATE + VIRAL-BAR, then STOP for his OK.
  The hub merges IDEAS.md / RESULTS-TRACKER.md. No flags were set at start. Weekly meter 8 % (16 Nov).
- **~03:40 Speed Step 1 (teardown) done:** `research/aw-speed-2026-11-17/TEARDOWN.md`.
  - Posted as `j-5uXQ7cWxU` "Why IShowSpeed's Mom KICKED Him Out 💔" (14 Nov 20:27 UTC): HIS title, not the 🏆 one we gave. 65,789 views
    at 2.1 d. Behind Son, Siblings and Jealous at the same age; the best non-MJ Short of the last 20. Too early for a verdict.
  - Main suspect: the story was already told, in the same Club Shay Shay words (our own 950K, League Digital 883K); also a narrated
    hook, no belief reversed, three award reveals as the payoff.
  - "Ronaldo's Own Coach" (7 Nov) is missing from the uploads playlist (removed or private).
  - Asked of Affan (TEARDOWN § 8): APV, stayed-to-watch %, first-24 h views, whether "4 of 10" is 24 h or lifetime, traffic sources, a
    retention-curve screenshot; and why he chose the 💔 title.
  - CLAIMS.md: the hub wrote both lane claims (Speed; MJ taking over ig-mj's lane). Weekly meter 13 %.
- **~03:55 MJ Step 1 (template) done:** `research/instagram-beat-mining/TEMPLATE-birthdays.md`.
  - CORRECTION (hub-checked): BANNED (`JrjfUjzTrLk`, 6.0M) was hand-cut by Affan 3-5 Sep from `X:\Claude Projects\Abundance Wisdom\BIRTHDAY-CUT.md`
    (file dated 4 Sep; render `Final Renders\Honor final YT FInal.mov`, 36.03 s, 5 Sep). `projects/paris-wont-post-birthday/` is the
    FOLLOW-UP "Why Michael Jackson HATED His Own Birthday" (`tj3xw2s3Q8Y`, 142K). The hub's brief had it the other way round.
  - It ends on "...I'll find my own private way to honor it" (BIRTHDAY-CUT.md beat 8), not "struggle and pain": FRAMEWORKS.md row fixed.
  - Real shape: Paris 2026 accusing herself in the viewer's words (borrowed, a 117K competitor clip) → "he wouldn't let us" → Paris 2023
    → OURS: Michael 1993 "no Christmas, no birthdays" → OURS: loop back to her "private way". The follow-up did 142K: same lines
    7 weeks later, a troll-complaint hook, no peg, nothing to share.
  - The Speed session had started on the wrong project; the hub told it to use the template file. Weekly meter 13 %, Fable 0 %.
- **~04:45 YouTube lock starvation:** from 04:19 a chain of `yt-dlp --flat-playlist ytsearch15:` calls (AI-clipping-scam and GTA 6
  queries, plus an @AffanWiz/shorts listing) retook youtube.lock at every release; Speed's six downloads waited ~25 min. The topics
  match the CA-015 editor's rant Short (local_5ff6b683; the hub had sent it the rules ~04:05). Hub asked it to stop the chain, use the
  API for his channel, and send search queries to the hub. No flag set.
  - LESSON: pace.sh has no queue: a looping caller wins every release over 5 s pollers. A fair-queue (ticket) fix is open for the hub.
  - Speed lead (not a pick): Speed × Ronaldo (tears 6 Jul → Ronaldo's World Cup boots 10 Jul → Speed's "thank you" after the
    5 Nov retirement). Instagram ~25 loads, no challenge; Chrome froze twice under memory pressure (Media Encoder 13.6 GB).
  - 04:45 CA-015 confirmed the chain was its research subagent; it killed its loops and waiters (hub-checked: 241494, 245947, 253205
    gone; no ytsearch left). It listed @AffanWiz via yt_api.py `affanwiz` playlistItems + videos. Its 3 API searches wait on
    Affan's OK (the AW key; the affanwiz slot is 0 searches), asked 04:47.
- **~04:49 MJ status:** TEMPLATE § 3: HATED's 142K was that week's baseline, so BANNED is the outlier; the evidence points to a live
  argument at post time + a new join + shares. Finalist F-D "MOONWALK" (Paris × Michael; the 2012 line audio only; sources overlap
  the unposted Dad Short: his call). Killed: race/"is she his", Christmas sequel, Neverland "spoiled brats". The hub HANDED
  Culkin × MJ (ig-icons' 01:42 row, at his direct ask, never closed) to aw-mj-beats to price. CLAIMS.md rows written. Meter 14 %.
- **05:29 MJ FINAL: NO PICK** (`research/aw-mj-2026-11-17/REPORT.md`, hub read its opening). Best leads, both under the bar:
  "The Moonwalk He Promised" ≈115K (cold read: don't send) and Culkin × MJ ≈120K (huge demand, but child-Culkin pictures, the
  allegations lane, Culkin's defence already the year's most-clipped MJ line, nothing on disk). Killed: race, Christmas, Neverland.
  - NOT max effort: no line listened to (ASR blocked, commit 87/91 GB with Premiere open); gate C (peer-channel listing) not redone;
    3 downloads stopped unrun to free the lock for Speed. Instagram gate B met (24 searches, 45 reads, 0 blocks). Fable: 3 + 1 calls.
  - Signal: Paris's music travels on Instagram (GMA debut 139.1K likes). Template § 3 / § 5 are now labelled hypotheses (n=1).
  - Second MJ no-pick in a row (14-15 Nov run too). Meter 18 %; API 9/12 searches used (Pacific day resets 13:00 PKT).
- **~05:40 SPEED FINAL: NO PICK** (`research/aw-speed-2026-11-17/REPORT.md`, hub read its opening). Two cards at ≈60-140K: Speed's
  dad at the World Cup final (told the same way at 49.9M; Jamal, 16, near the hug) and Ronaldo's boots (the join exists; no cause may
  be claimed). Fable 5 calls + a Sonnet cold read; 12/12 API searches, 13 paced downloads, ~45 Instagram loads, no block.
  NOT max effort: the Ronaldo words come from a rough transcript (memory), and the dad source wasn't downloaded.
- **Hub merges done (05:48):** IG-SEARCH-LOG.md (46 Speed + 28 MJ Instagram rows), CLAIMS.md (both lanes' rows),
  LESSONS.md (2026-11-17 section, 6 lessons), IDEAS.md (RUN 5). Both sessions hold for Affan: a second pass after the 13:00 PKT
  API reset, or stop. Weekly meter 18 %.
- **MJ Brother r5 hub-verified (17 Nov ~06:00; the file dates from 14 Nov 16:42):** `projects/mj-family-saw-him-again/outputs/Michael Jackson's
  Brother Saw Him AGAIN.mov`, sha256 `c75688d0…41de352` identical in outputs, Final Renders and Exports; h264 1080x1920, 60 fps, 1998
  frames, 33.3 s, -14.0 LUFS, peak -1.6 dBFS. Katherine is a real 2026 photo (his r4 note: "that's not Katherine"). aw-mj-son-method
  reports nothing pending; tags in DELIVERY-NOTE.md.
- **06:16 SECOND DEEP PASS ordered (his words, this session):** "run the 2nd deep checks for both sessions tell them and they should go on
  yt and instagram to stress test bits there's no way we cant come up with a speed and mj idea its literally impossible we just have to
  look further and come up with clever arcs and storylines people really haven't stictched and sequenced together".
  - Both sessions were told: invent NEW joins of proven beats (≥ 30 arcs in `pass2/ARCS.md`, then stress-test 5-8 on Instagram AND
    YouTube: beat proof, join unstitched, live argument in comments); close pass 1's gaps (listen, gate C, sources); the bar unchanged.
  - "go on yt" = the Data API + paced downloads; never his Chrome (standing rule). yt_api.py CAP: mj-beats and speed-beats 12 → 30
    (Pacific 16 Nov had 24 of 95 used).
  - Memory: commit 88.2/91.2 GB at 06:16 (3.5 GB free RAM), so listening waits on the ASR gate.
  - Still open for him: the 3 API searches for CA-015's rant Short; the Studio numbers for `j-5uXQ7cWxU`.
  - Speed pass 2: 32 arcs (`research/aw-speed-2026-11-17/pass2/ARCS.md`), 8 shortlisted (birthdays 18th → 20th → 21st; "no longer a
    Ronaldo fan" 2022 → tears → boots; 2022 World Cup song → the 2026 final; "hi me in 3 years" 2020 → SOTY 2026; snub → wink → boots;
    Indonesia; Messi hate → retirement; "hated by mom" → his defence). Stress test next. Meter 18 %.
  - MJ pass 2: 35 arcs (`research/aw-mj-2026-11-17/pass2/ARCS.md`, setup PROVEN → turn OURS → payoff), 8 under stress test: Diana Ross
    (stayed with her as a boy → guardian in his will → Prince on Hotboxin); Thriller × Jehovah's Witnesses (peg 30 Nov); Michael ×
    Princess Diana; the moonwalk he never taught his daughter; baby Prince in Walters 1997 → produced the film; Bigi (27.7M "Where is
    My Dad" signal: minors check); Victory Tour farewell → 2001 reunion; the Christmas sequel. Gate C + a proven-beat inventory run on
    Sonnet. Meter 18 %.
  - ~06:55 MEMORY: commit 90.4/91.2 GB (Claude 22.6 GB in 42 processes, Chrome 13.2, Media Encoder 10.2, Premiere 6.6, Photoshop
    4.5, CA-015's ffmpeg render). Chrome stopped answering both sessions (3 timeouts each, no block, no flag). Hub paused Instagram,
    ASR, downloads and new agents in both; asked Affan whether to archive 10 finished AW sessions (and to close Media Encoder if idle).
  - Leads so far: Speed = "Hi Me In 3 Years" (23.7M) → 1M live viewers in Indonesia → his 2026 speech in Indonesian (both joins
    unstitched; `pass2/YT-STRESS.md`, 28/30 searches). MJ = "Michael Jackson's Song For Diana" (`pass2/DIANA.md`): the "Dirty Diana"
    Wembley anecdote (Shorts 30.7M / 9.26M / 7.06M in 2026) → OURS: Walters 1997 "you are the true princess of the people" (his
    tribute alone only 110K / 27K). Runner-up: the moonwalk arc (moonwalk wave live: 9.05M / 1.62M / 1.55M).
  - ~07:10 Speed interim: all 8 fail a gate (`pass2/SHORTLIST.md`). The "Hi Me In 3 Years" arc died: Affan cut that Indonesian line
    himself on 14 Nov, and Speed never says why, so the order would imply a cause. Two unstitched tension arcs remain: #12 ("my dad
    showed my mom because my dad watches WorldStar" → his dad took him in → the 12-hour bus) and #22 (Qatar 2022 at 17, KSI mocked
    his tears → 2026 → the boots). 30/30 searches used; resumes at 13:00 PKT in the same session (self-wake). Meter 21 %, context 83 %.
    (Clock note: the Speed session's pass-2 stamps were ~45 min fast; the machine read 06:34 PKT at 01:34 UTC. The hub's "~07:10" above
    is that fast clock too.)
  - MJ pass 2 interim, NO PICK YET (`research/aw-mj-2026-11-17/pass2/REPORT2.md`): best card "Michael Jackson's Song For Diana" ≈140K,
    just under the bar. Proven half: the Dirty Diana anecdote (30.7M / 9.47M / 9.26M / 9.13M). Ours: Walters 1997 "true princess of the
    people" (told alone 110K / 27K) + his 2003 Private Home Movies telling. No Short joins them. Fails judgment: ABC 1997 says "a fan,
    not a close friend"; not a family story (AW's Diana Shorts 28K / 34K). Others: moonwalk ≈115K, Thriller × JW ≈100K (peg 30 Nov).
    35 arcs, 10 tested, gate C done (10 peers), BEATS.md 67 proven beats / 50 unclipped lines. API 21/30. Meter 21 %, context 85 %.
  - CORRECTIONS from aw-mj-beats: the Dad Short IS POSTED, `b0y6iNlO9tg` "Michael Jackson Became The BEST Dad 🥹" (16 Nov); RESULTS
    maps the allegations cut to "The Police Did THIS" (11.9K), not "ALWAYS Innocent" (636K).
  - 06:42 (true clock) memory FREED: Premiere, Media Encoder and After Effects are closed (no crash events: his doing); Chrome restarted
    06:37 after a crash at 06:15; commit 65.7/69.8 GB (the limit itself shrank), 8.8 GB RAM free. Hold lifted for Instagram (paced),
    small downloads, and one agent at a time; ASR still held (gate: 6 GB free / 10 GB headroom). Archive question still open.
  - **~06:38 HIS PICK in aw-speed-beats (his words, checked in its transcript):** "this has potential do a final run to see if you find
    something better otherwise we start to build the text sequence out of this idea". The arc: "From £1.79 To Ronaldo's Boots 🥹"
    (`research/aw-speed-2026-11-17/pass2/SEQUENCE-origin.md`, not built): the £1.79 super chat "What soccer football team do you
    support?" → "CRISTIANO RONALDO! SIUUU!" → Club Shay Shay "top moment of my life" over the 2023 meeting → the 2026 tears → the boots
    → "...I love you, Ronaldo!". Instagram origin proof: @fboy 401.8K / 256.8K likes. Fable fixed two overclaims (the donation didn't
    start his fandom; no cause for the gift). Honest centre 90-180K (under 150K at the middle): built on HIS call if nothing beats it.
    Open: "Over Time" montage freshness (search after 13:00), two lines by ear, the Spain shirt. Cold read running. Meter ~21-22 %.
  - ~07:00 Speed origin SEQUENCE DONE (Fable + cold read, 7 fixes): honest centre ~130K. Waiting for his OK in aw-speed-beats
    (build vs keep hunting). Disclosed: medium.en ASR ~06:45-06:55 on three 24-30 s clips under .asr-lock, on its own 6 GB / 6 GB guard
    (the hub's 10 GB commit gate reached it after); clean, nothing running. #12 / #22 / #16 parked unless he says keep hunting.
  - ~06:50 MJ Diana card AT THE BAR (centre ≈150K) after Instagram: friendship framing Dacbv0etmdY 690.4K likes / 29.1K shares; the
    meeting DNa82bcSkpj 518.1K / 13.2K; the song 287.4K / 21.3K; his post-death tribute not on Instagram. Not a pick until the cold read.
    Hub OK'd at 06:51 (13.3 GB RAM free, 14.4 GB commit headroom, Premiere closed): the cold-read agent, the ITN HQ download
    (6B7cvRRMKF4), medium.en word times under .asr-lock; the judgment conflict (ABC 1997 "a fan") goes first in the pitch.
  - **MJ pass 2: NO PICK.** Diana fell to ≈80K on the cold read: the "fresh" half is already inside the 30.7M (the same 2003 PHM
    telling, marked SATURATED in MJ-IDEAS.md:86), and it is two stories joined. 25 of 35 arcs untested, Instagram on one arc only.
    Meter 22 %, its context 90 %.
  - **MJ PASS 3 sent by the hub** (his "look further" order stands): cold-read all untested arcs + 10+ new ones from BEATS.md Table A IN
    TEXT first (one Sonnet agent), source only the survivors, then the final Fable call and a pitch or no-pick. Same session (compacts).
    Lesson written: LESSONS.md + METHOD.md step 0 (cold read in text before sourcing).
  - MJ pass 3, step 1 (`pass3/COLDREAD-ARCS.md`): 50 arcs cold-read in text, 43 killed (weak 11, our repeat 11, seen-it 9, rules 7,
    shape 5). 5 survivors, all under the bar before sourcing: #19 Motown "His Moonwalk Wasn't Perfect" (90-130K, top 1M+); N1 "Nine
    Kids, One Tiny House" (100-130K); N2 Bray letter → Oprah (70-100K, the posted Dad Short cannibalises it); #16 Neverland (70-100K);
    #15 "He bled, he cried" (60-90K). Hub OK'd: join checks on #19 + N1 (≤ 4 searches), Instagram on the survivor, final Fable call,
    then the verdict (no pick first if under, with the best as a card). Meter 22 %, context 92 %.
  - **Tue 07:08 MJ PASS 3: NO PICK** (`research/aw-mj-2026-11-17/pass3/REPORT3.md`; all 50 arcs with verdicts in `COLDREAD-ARCS.md` § 1).
    No NEW survivor: N1 Gary house = the old Back Home card (≈140K, IG `DXM6eAGCcK0` 6.1M); Motown 25 killed on an inferred seen-it
    ("Michael Reacts To His Motown 25 Performance" 1.86M). Across 3 passes, 66 arcs: every surviving card lands at 80-140K, against a
    recent channel median of ~50K. Its question for Affan: hold the bar (150K centre, 1M top), or build the best card as a test.
    Hub asked him. Meter 22 %. Nothing running; locks released.
    Update: Motown kill CONFIRMED (the 1.86M carries his self-critique; a 2,129-like comment quotes it). Gary house: the 2026 return is
    proven on YouTube (1.81M / 1.36M / 816K / 754K); join freshness OPEN (his 2003 visit is in two Shorts, 330K and 310K, blank
    descriptions). The card to overrule: "Nine Kids, One Tiny House" (board #3; 100-130K cold read, ≈140K / 1M top on the board).
    mj-beats 24/30 searches.
  - **MJ / Bashir (his ask in aw-mj-beats for the "sequence text"): a below-bar CARD, NO PICK** (`research/aw-mj-2026-11-17/bashir/SEQUENCE.md`
    v1.1; centre ≈55K, 12K-500K). ~33 s: Bashir on air "I was angry at the way his children were made to suffer" → Bashir on Michael's own
    camera "spectacular... almost makes me weep" → Povich "But who is Martin Bashir?" + the 1995 Diana interview, with Michael's 2003
    statement on screen ("the man that turned Diana's life around") → card "2021: the BBC's inquiry" + William "BBC employees lied and
    used fake documents" → Michael "No matter what you do, there's always somebody that will say something about it". No Short joins
    Bashir's Diana deceit to Michael (22 searches); Instagram 32 loads, 0 blocks. His calls: the allegations lane; is a 55K card worth
    building. Open: William's file (lock), the by-ear speaker check on beat 1, the Fox bed under Take Two (Demucs needs his OK), the
    anchor test. Meter 30 %. (Its IG agent wrote 6 rows into IG-SEARCH-LOG.md directly.) The hub's Gary-house question is superseded.
  - **His rule (checked in aw-mj-beats' transcript): "keep looking which has atleast 2 viral beats".** Bashir closed ("not feeling it").
    Best card now: "Michael Jackson FIRED His Father" ≈90K (40-220K), `research/aw-mj-2026-11-17/beats2/SEQUENCE.md` v1.2, NO PICK.
    Viral beats: the film's firing scene 4.0M + the real 1979 "Do you think your father was too strict?" "Yes... No, he's going to kill
    me" 3.79M (said laughing, so never framed as fear). His calls: 12 of 22 s of speech is film audio (actors); a Lionsgate Content ID
    risk; the film's farewell (12.0M) would be a third viral beat, but its only copy is 480x854. Under the 2-viral-beat filter no
    earlier card qualified; the Dad Short had 3.
  - **The Dad Short `b0y6iNlO9tg` read 57,295 at ~17.5 h: the best early read in weeks.**
  - Open: the TODAY 2017 Prince clip ("do it better than I did"), downloaded, transcript queued behind the ASR lock. 27/30 searches;
    meter 34 %. (Two agents wrote 9 + 6 rows into IG-SEARCH-LOG.md directly.)
  - **MJ movie↔real format (his "fully go all out before we pick a topic for this format"): best topic THE FIRING, NO PICK, 70-85K**
    (`research/aw-mj-2026-11-17/format/SEQUENCE.md` v1.2; two cold reads). 8 beats alternate film and real in the film's own order, each
    real beat answering the film line before it: film "I need you to fire Joseph… Quickly" → 1979 "too strict?" "Yes… No, he's going to kill
    me" → film "fired me with a piece of paper" → card (the papers went to Joe's house; Michael: "It's not easy firing your father") → film
    Katherine "You can't whoop nobody" → Joe, Piers 2013 "I'm glad I was tough" → film "What kind of son does that?" → 1979 "Now I'll say
    it, yes". Proof: 2 viral beats, YouTube only (firing scene 6.51M / 4.12M / 4.01M / 2.67M; the 1979 line 3.79M); Instagram 0.
    Ranked below it: farewell (no HD; a 3.68M movie-vs-real exists), Pepsi (a 6.13M exists; our Burnt Hair), burn + Joe, nose, audition
    (minors), belt (repeats the Dad Short). Open: by-ear (the Piers audio was rated slurred in Sept), the 1979 vs 1983 firing year, BMI
    1990 (IG 163K, but YouTube only 480p). SLIP: an IG agent skipped pace.sh once (logged in format/IG-FILM.md). 39/42 searches; meter 37 %.
  - **He chose THE FIRING → raw build:** [mj-fired-father-build](local_27a7dec9-c04d-4524-87ce-8b67d8f54b52), started by aw-mj-beats,
    makes a new raw sequence in ABW11 (no save, no export). Two raw builds (this + GTA) share premiere.lock and the idle gate.
  - **00:57 (18 Nov) STOP 1: "Michael Jackson FIRED His Father - raw cut" placed in ABW11, READBACK PASS** (hub read `projects/mj-fired-his-father/
    premiere/READBACK.md` § Verdict: every span within 2 ms). 38.30 s (36.23 s without the optional B7b/B7c). Window 00:56:49-00:57:05
    behind GTA's lock, idle 161 s; his active Sequence 13 restored by id, playhead ticks identical, Sequence 02 untouched; no lock left.
    NOT saved: he needs Ctrl+S. His items: hear the Piers audio (-28.5 LUFS, +11-12 dB review gain); Lionsgate film audio (Content ID);
    beat 8 opens on 1.5 s of mixing-desk B-roll; beat 6 is a 296 % crop of an SD source (soft); a 0.1 s "And/I mean" lead-in on B1c;
    Joe's "Well," cut.
  - **~07:00 Speed: Affan REJECTED the £1.79 sequence** (per aw-speed-beats) and set PASS 3 there: map our viral MJ frameworks onto Speed
    and beat-mine each one, his test being ~12 viral beats per framework (`research/aw-speed-2026-11-17/pass3/PLAN.md`, `FRAMEWORK-MAP.md`).
    F1 "the loud clown vs the lonely real Darren" (the analogue of the MJ skin-misconception Short) has 5 beats: @unpaid_bro 482K likes /
    216K shares, @x0dryy 750K, @pubity 381K, @completingdailydose 286K, the Akon "Lonely" car clip 227K / 13K shares. F6 "humiliated"
    reads as comedy for Speed, so it's weak.
  - **07:20 memory alarm:** commit headroom 1.4 GB (78.7/80.2). Two 7 GB ASR jobs ran IN PARALLEL: CA-015's `fw_cut.py` (pid 38068) and the
    AffanWiz growth plan's `transcribe_en.py H3urx7pV840` (pid 17460). The hub asked both owners to serialize under .asr-lock (it never
    kills another session's process). Speed's Instagram froze again (07:20, tab closed); light work only until memory frees.
    07:22: CA-015 killed its own fw_cut.py (it had NOT held .asr-lock; its builder now runs ASR only with the lock). Headroom back to 8.2 GB;
    only the AffanWiz job (17460) is still running.
    The AffanWiz job HOLDS `projects/_onyx-batch9-2026-11/reactions/.asr-lock` (mkdir 07:13:02) and uses medium.en while Premiere runs;
    ~5 short files left, one at a time. Gap found: CA-015's `clips/*/work/cut/fw_cut.py` loads large-v3 without checking .asr-lock (its
    builder was told to use the lock). Speed cleared back onto Instagram at 07:22 (headroom 7.5 GB).
  - **Speed pass 3 milestone: F1 (the wrong belief corrected) carries over.** Strangers type the reversal themselves ("He's not a jerk,
    He's a childish person who has a kind heart" 586,824 likes on a 224.5M Short; "heart of gold" 159,822 on 75.9M; "way more mature
    than I thought" 86,027 on 28.8M). More than 12 distinct viral beats pooled (Amy 28.1M, mom-failed-him-still-kind 20.7M, disabled kid
    8.0M, KSI tears 4.1M, IG "Same person btw" 482K / 216K shares, IG "feeling alone" 381K, the Akon "Lonely" car 286K + 227K).
    Other frameworks: humiliated (weak), mom (saturated: nine Shorts 4.9-21.8M), dad (wholesome), mom missing the final (27K), dog
    death (nothing). Risk = freshness (F1 compilations are deagzzz's format), so OUR beat must be one no Short carries; loneliness
    proper is small on YouTube (≤ 920K), which is where the fresh join is. Next: 3 Instagram loads → an F1 sequence in text → Fable →
    cold read → stop for his OK. Asked: did his "even like 12 beats" mean twelve, or "1-2"? F1 passes either way. 9/30 searches; meter 27 %.
  - ~18:26 Speed: Instagram stopped after two "No results" keyword pages in a row (possible soft throttle; no challenge, no flag; tab
    closed). Correction: the 12+ beats / 586K proof sits on KINDNESS compilations; the loneliness draft (`pass3/SEQUENCE-alone.md`) uses
    none of them, ≈110K, NOT a pick. New F1 lead under check: his speech after the World Cup final performance (Jul 2026), clipped by
    ykwone as "I don't see myself alive in 5 more years..." 6.5M; top comments type the belief live ("nobody took him seriously when he
    was clearly saying he's not doing okay" 35,479 likes; "everyone in the room responds with 'w acting' 'w script'" 25,820).
    Self-harm-adjacent words: Affan's censor call (memory feedback-censor-sensitive-words). 12/30 searches; meter 27 %.
  - **Tue 19:11 SPEED PASS 3: NO PICK at his bar** (`research/aw-speed-2026-11-17/pass3/SEQUENCE-alone.md`, not built).
    - Correction: "I don't see myself alive in five more years" is from an Adin Ross "Finding Bae" stream (~2022), not the World Cup
      speech. ykwone's 6.5M is a 3:16 horizontal stitch, and our own 22 Jul Short (44K) already ran the World Cup speech.
    - F1 (the wrong belief corrected) holds for Speed as a frame: 12 viral moments (9 kindness on YouTube, 3 loneliness on Instagram);
      "He's not a jerk, He's a childish person who has a kind heart" 586,824 likes. Two of the 9 kindness hooks were checked and both
      are blocked (a distressed child fan; no first-party source or fresh why for the grandpa); 7 + the granny-death 16.0M unchecked.
    - Best card: "Speed's Message To Himself" (~23 s): his message filmed at 18 (posted 27 Sep 2026, 2.74M) "I really hope you're
      doing okay" → Keystone 2025 at 20 "I feel alone, I feel like nobody understands me" → "For the love of God, I really hope you're
      doing well". ~110K (15K-1.5M).
    - His calls: Keystone (he cut it 14 Nov); is ~110K worth a slot; A or B; a shirtless 18-year-old on frame; Lead 2 (the Adin moment)
      needs his censor call; did "12" mean twelve?
    - Fable ×5, two Sonnet cold reads; 17/30 searches; Instagram stopped ~18:25 (no block). Meter 28 %.
    - **His reply on that card (in aw-speed-beats):** "has potential but this sequence isnt it its too dry". Reworking it around a real
      scene: his 26 Sep 2026 stream where, at 21, he watches the message he filmed at 18 and talks back to it.
    - 19:38: a THIRD Instagram "No results" ("speed kai lonely", ~70 min after the first stop): a likely soft throttle on his
      account. No block page, no flag. Speed stopped Instagram for today. The hub told aw-gta5-farewell to skip keyword pages and use
      Reels tabs and hashtags, and to stop at the next "No results".
    - **~21:40 Speed rework (after "too dry"): still NO PICK, ≈130K (70-220K)** (`pass3/SEQUENCE-capsules.md`, not built). A real scene:
      Speed at 21 on his stream (late Sep 2026, his "I GOT A JOB AT KFC!" stream ~31:00) watching the message he filmed at 18 and talking
      back ("Now you have 60 million"; "You thought I was gonna quit YouTube, dumbass"; "I deadass believe(d) Ronaldo is gonna win this
      World Cup" + the Jul 2026 tears) → Keystone 2025 "I feel alone, nobody understands me" + a card with his 25 Sep 2026 X line
      "millions of people know speed, but not a lot of people really know darren" → the 18-year-old's "I really hope you're doing well".
      The scene's picture is unseen; the 6-min section pull waits behind GTA's downloads. His calls: Keystone (he cut it 14 Nov); is
      ~130K worth a slot; the shirtless 18-year-old; bleep "dumbass". 22/30 searches; meter ~29 %.
      Re-scored on his "at least 2 viral beats": PASSES with 3 as built: the message at 18 (his upload, 2,743,152), the Ronaldo tears
      cutaway (his Short 19.4M; IG 24.7M likes; our 368K already used it), the "millions know Speed, not Darren" card (@pubity 381,227,
      @rap 260,472 likes; Instagram only, its YouTube Short did 40K). Not proven: the live lines at 21, the Sep 2025 "I feel alone". Still
      ~130K; plan = stacked split (no AI upscale of his facecam).
    - **~23:10 CORRECTION: Instagram is NOT throttled.** A control load ("speed lonely", which returned tiles that morning) worked, and so
      did two more. The three "No results" were new three-word phrases with nothing behind them (METHOD.md already says "No results" is
      phrase-level). No flag. Lesson: run a control query before calling a throttle.
    - His new ask, "Millions know Speed, not Darren" (the sad angle): `pass3/SEQUENCE-darren.md`, not built. 3 proven beats (the "Old Speed
      almost came out" meme 13.5M; his 25 Sep line, IG 381K / 260K; the message at 18, 2.74M). The hook's speaker/date is unverified ("Darren,
      calm down" is said TO him, probably on Kai's August stream). ≈110K: every sad telling on Shorts so far did ≤ 16K. Cold read next.
    - **Darren FINAL (in chat for him): NO PICK at the bar**, ≈110K (~1 in 3 to pass 150K). Proof: the World Cup stage (FIFA 71.0M, his own
      11.3M; our own Short on it did 44K), the "Old Speed almost came out" meme 13.5M, his line as IG text posts 381K + 260K. Sequence: his
      line as hook text over the stage + Shannon's voice at 1 s → "Nobody ever asked me these questions" → the "Darren, calm down" joke
      → Sep 2025 "I feel alone" → back to the stage. Blocked: the joke's speaker is unknown until his own upload is found (variant D
      drops it and is buildable now); the Sep 2025 stream needs his OK (he cut it 14 Nov). Fable ×3, two cold reads. Meter ~29 %.
    - **Darren v3** (his notes: "too short ... 35 sec atleast", "more bits"): ~46 s (~39 s without the Sep 2025 tour stream), ≈120K, still NO
      PICK. New proven hook on disk: CBS Sports Golazo "What is IShowSpeed's real name?" (2XACBzE-GRs, 13.75M): Speed "...nobody knows my
      real name" → Carragher "Darren Watkins". New bits: a teen-Speed flash; Club Shay Shay "my whole life is just people trolling"; his Sep
      2026 stream "this feels so long for me, bro". His open call: the tour stream (his 14 Nov cut). Advisor + 3 cold reads. 20/30 searches.

## ▶ 16 Nov 04:35 PKT (hub): OVERNIGHT RUN, both builds run to the FINAL with no questions (his words, checked)
- **His words (to the Main Brain, ~04:30 PKT, checked in its transcript):** "when I wake up I want these videos done ... I don't want
  you to go like one 2 hours in and you're asking me for something ... All of these sessions will be running Opus as their main model
  and Fable as advisor". Both builds now read claude-opus-5-5 / xhigh.
- **Starts:**
  - Sirius: its own 07:03 cron.
  - Dad: its background wait (exits 02:00 UTC), plus a 02:05 UTC cron backup the hub asked for. Confirmation pending.
- **The hub's no-questions defaults (sent to both):**
  - a lock-held READ-ONLY FCP XML snapshot of his unsaved ABW11 trims first;
  - code build from his EDL on the house template, finals to Final Renders + X:\Claude Projects\Exports\, no Premiere writes;
  - no Demucs download without his OK (RAM is tight too), so use the afftdn beds;
  - no Higgsfield or paid credits; Topaz is allowed with a watermark check;
  - PoA BTS out; censor by the default;
  - log every call made without him in RUN.md "Decided without Affan".
- **Morning:** each RUN.md opens with the summary. The hub verifies each final (hashes, loudness, a contact sheet) when the builds report.
- **Usage cap (his words to the Main Brain, checked):** "I don't wanna wake up and see like some enormous amount already used entirely
  like 50% of the weekly limit ... keep everything in limits". The Main Brain set the number: 10 % of the weekly all-models meter for ALL
  overnight work. At 7 % a session finishes only the current deliverable; at 10 % it stops at a clean checkpoint with a morning summary.
  Opus works, Fable advises at decision points, Sonnet/Haiku/scripts do the mechanical work. The hub stays near idle overnight.
- **07:05 Dad:** the snapshot of his re-cut is done (57.3 → 36.2 s; beats 6 and 7 dropped; he ends on "Paris Jackson_ I Love My
  Daddy So Much.mp4", Paris as a small child on frame: HIS placement, kept and flagged in the morning summary).
  - The 07:05 backup cron landed mid-turn and ended the build turn. The hub nudged it at once to resume from RUN.md.
  - LESSON: a backup cron must say "if the build is running, carry on with it", not "do nothing and stop".
- **09:05 Dad v1 FINAL, hub-verified ~09:15:** `projects/mj-the-dad-he-never-had/outputs/The Dad Michael Never Had.mov`.
  - sha256 `c1be2701…d7fcedd` identical at outputs/, `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\` and `X:\Claude Projects\Exports\`.
  - ffprobe: h264 1080x1920, 60 fps, 2183 frames, 36.38 s; PCM s24le 48 kHz stereo. ebur128: -14.1 LUFS, LRA 2.5, peak -1.6 dBFS.
  - Contact sheet read (`proof/final_sheet.jpg`). The two dark samples (4.5 s, 19.5 s) are designed ~0.6 s dips (luma 72 → 20 → 70 over
    35 frames), not stray frames. 32-36 s is his child end clip (Paris small, on frame): his placement, flagged.
  - Decided without him (RUN.md morning summary): no Higgsfield on the young-Michael+Joseph still (Lanczos); the beating overlay in
    gentle slow motion (a test, real speed is one line); captions on one base cross Michael's lower face at 13.3-14.8 and 17.1-19.5 s.
  - v2 running: fixes two same-camera head hops (7.48 s 25 px, 27.65 s 69 px; gate 8 px). If v2 fails QA, v1 stands. Build usage 6 %.
- **09:59 Dad FINAL = v2, hub-verified ~10:05.** Same three paths, sha256 `2f0f7506…45454ecd` identical at all three; 2183 frames,
  60 fps, 36.38 s, -14.1 LUFS, LRA 2.5, peak -1.6 dBFS. v1 kept beside it as `outputs/The Dad Michael Never Had v1.mov` (`c1be2701…`).
  - Head hops (gate 8 px): 7.48 s dx 6.3 / dy 2.5 (v1 -13.2/24.8); 27.65 s dx -1.6 / dy 6.2 (v1 12.0/69.0). Fix: OPR pair at 183 %,
    Sunrise pair at 234 %, y locked; windows inside the source limits. Hub read `proof/v2_hops.jpg`: steady across both cuts, no watermark.
  - Topaz: Iris only on native-HD shots (S12, S15, S16, S18, all 1920x1080); none on the 2003 interview (P3), OPR or the child clip
    (the A/B showed plastic lips). Watermark checked on every Topaz segment by the build.
  - Build used ~6-7 % of the week. Waits for his review; a note = a finish re-render, not a rebuild.
- **10:22 Sirius FINAL, hub-verified ~10:40:** `projects/oldman-good-sirius/outputs/Was Oldman A Good Sirius.mov`, sha256 `b93763de…a63e47`
  identical at outputs/, Final Renders and `X:\Claude Projects\Exports\`. h264 1080x1920, 60 fps, 1919 frames, 31.98 s; PCM 48 kHz.
  ebur128: -14.1 LUFS, LRA 6.3 (crowd swells), peak -1.6 dBFS.
  - Hub read `proof/final_1s.jpg`. The dark sample at ~2 s is a designed dip (luma 58 → 20 → 54 over ~30 frames).
  - Decided without him (RUN.md, 16 items; no item 12): Sirius = Grimmauld family-tree close-up slowed; Rickman 2015; Hagrid then Ron at
    y≈1395 (not his 1520, safe floor); eased zoom; subscribe prompts at 30 % and 57 %; face scale 2.0; the OotP Death Chamber rehearsal
    band ON (Radcliffe ~16: OotP BTS is OK per REVIEW1 § 2.5 + the public-figure teen rule); no Iris/Proteus on faces.
  - Open (his): Sirius's lips open near the end of the slow slot; name-card sounds at -24 dB under the voice (brief 19-23); 1080p only;
    slides judged from stills, not watched at speed; the no-band variant is buildable. Build used 8 % of the week.

## ▶ 16 Nov 03:25 PKT (hub): Sirius review 1 (his Tella, to sirius-build directly); the hub's 07:00 order sent
- **His words in sirius-build (checked):** "https://www.tella.tv/video/affans-video-3a6k3dzz start at 7am not rn just read it ane
  everythign but start the build when my limit resets". He also set that session to Opus himself (`/model claude-opus-5-5`).
  From the guide: "full effort on it using Opus as fable as your advisor".
- **His edit:** he re-cut our v6 in ABW11 from 48.98 s to 31.98 s, unsaved at 02:51. The build ran one read-only read at 03:03. The
  brief, resolved to timecodes: `projects/oldman-good-sirius/review1/REVIEW1.md`. It starts at 07:03 (cron).
- **The hub's order:**
  - Finish in CODE from his EDL (snapshot the FCP XML read-only first), copying mj-son-step-outside as shipped. No Premiere writes.
  - YouTube one at a time, in order:
    - (a) 4K OotP Sirius, suited;
    - (b) Radcliffe + Oldman BTS in costume: OotP OK (his ask, his own teen-era footage under the 14 Nov ruling); PoA BTS (13-14)
      flagged for his OK;
    - (c) an HQ Ron film frame.
  - `yt_api.py` gained the caller `sirius-build` (12 searches). Pacific day 11-15 had 0 searches at 03:20 PKT.
- **At 07:00 both builds start.** Premiere reads and writes go under premiere.lock, GPU work under gpu.lock. RAM was tight yesterday.

## ▶ 16 Nov 03:08 PKT (hub): his Tella walkthrough for the Dad Short sent to the build; START AT 07:00, not before
- **His words:** "Give this video to the session which is building the Michael Jackson Prince Jackson story arc where Michael got
  beat a lot but then it transitions Prince in Paris talking very good about him and tell that session to start the actual build
  work when the limit resets which is at 7:00 AM 4:00 hours from now not right now".
- **Video:** https://www.tella.tv/video/affans-video-8fb42orl. Sent to dad-never-had-build (local_9b79077a-6239-4c8f-ba4f-56c4e43bea19,
  Sonnet xhigh). Delivered; its turn started, but its reply is not confirmed yet.
- **The build's instructions:**
  - Hold everything until the Mon 07:00 PKT reset (02:00 UTC), with one background wait to wake it.
  - Then check the meter, take in the walkthrough (never in a browser; curl the m3u8, then ffmpeg), and resolve it into the job's BRIEF.md.
  - Then read the live ABW11 cut and build to his notes. No save or export; quiet-gate status before each write.
- **Research lanes:** all idle, still on hold. He named only this build for 07:00.

## ▶ 15 Nov 17:55 PKT (hub): the deep-research run is CLOSED: no pick; ranked board written; stopped at 92 %
- **The board:** `research/deep-research-2026-11-14/HUB-BOARD.md` ▶ THE RANKED BOARD. All six finals say no pick.
  - The Dad Short built to STOP 1 in ABW11 is HIS eight-beat sequence ("build this in premiere" ~09:00, checked): ≈120K, under the bar.
    Its "swap" variant is ≈200K, borderline.
  - Next: the armband (≈140K), Back Home (≈140K), Felton (120K).
  - The Sirius lead (40-100K) is also at STOP 1, built on his word.
- **Late:** due 10:00, ~8 h late. Nothing woke the hub after 02:55, and the meter went 65 % → 92 % meanwhile.
- **Meter 92 % / Fable 85 % at 17:47, reset in 13 h:** past the hub's own 82 % stop line.
  - Every lane is idle and none was woken.
  - His rule is 100 % at the reset, so holding or spending the last 8 % is his call.
  - Owed after the reset: hp-cast's Rickman/Snape topic (his 01:20 ask) and Felton's 16 s stage clip `DAiOcdPh7wY`.
- **Model rule (his words to the Main Brain, ~17:45, checked in its transcript):** "inform all sessions and switch back to opus
  extra and editor sub sessions will now run on sonnet as well". The hub reads Opus xhigh; the lanes read Sonnet xhigh. Every
  `start_session` from this hub passes `model: claude-sonnet-5-5`. Memory: feedback-use-fable-allowance.
- **yt_api.py** gained an `affanwiz` caller at 09:32, edited by another session.
  - "His 15 Nov OK" rests on a code comment and a memory line; the hub has not seen his words.
  - Its cap of 0 blocks only `search`, so "listings only" is not enforced (videos/commentThreads still pass). Not changed.

## ▶ 15 Nov 02:22 PKT (hub): Sirius raw cut PLACED in ABW11 (his "build it in premiere"), STOP 1 nearly done
- **His words to hp-films:** "try the sirius angle but continue searching for better ideas also" (~02:00), then "build it in
  premiere" after seeing the v6 sequence. hp-films started build session local_73783eac-87f5-4409-8bbc-d8be66046fdb from
  `projects/oldman-good-sirius/BUILD-BRIEF.md`.
- **Placed:** "Was Oldman A Good Sirius - raw cut" (bin "Was Oldman A Good Sirius"): 1080x1920 at 59.94, 48.98 s, V1/A1 10 clips,
  V2 3 covers, 4 markers.
  - Window 02:20:11-02:20:23 (he had been idle 389 s); the project read ABW11 first.
  - His active sequence ("Speed Kicked Out - v2 mom bits") was restored by id, his playhead ticks are identical, and his Sequence 02
    is untouched. No save, no export.
  - The hub checked `premiere/READBACK.md` (end 48.98 s, every span with its words) and that the lock was released.
- **Hub approved** one ~5 s V2-only window to swap the Sirius placeholder for a real PoA Shrieking Shack shot from his own
  `E:\Bullshit Folder\Henry\Severus Snape scene pack 4K.mp4`, only if the frames are clean. The OotP veil stays a placeholder.
- **Offered to him, not applied:** the ~45 s filler-trim; the v4b order. Oldman sits at a +7 dB review level.
- **02:25 STOP 1 reported and hub-checked** (`projects/oldman-good-sirius/RUN.md` ▶ STATUS has his note; Premiere and GPU locks clear).
  - **ABW11 is NOT saved: the new sequence needs his Ctrl+S.**
  - **For his call:**
    - "have I been a good Sirius?" lands at 72-75 % with ~12 s of Radcliffe after it (HP-EXECUTION wants 60-70 % and the end within
      ~3 s of the payoff);
    - beat 3 ("they killed me off too early… it's me") is a second topic;
    - the ~45 s filler-trim and the v4b order are both on offer.
  - **By ear:**
    - a short sound inside the hook (408.7-409.0);
    - "Ron" vs "wrong";
    - the 17.68 s joint sits in a crowd swell.
  - **Placeholders:** Sirius (0-2.7 s) and the veil (beat 3). The pack's only Sirius shot (him shouting at Snape, dark) is offered, not applied.
  - **Disclosed:** WhisperX large-v3 on the GPU under lock.sh 01:50-01:54 (after a RAM check), plus a medium.en CPU pass outside the .asr-lock.
    No incident.
- **02:29 Sirius swap DONE** (V2 0-2.72 s = the real PoA Shrieking Shack shot from his Snape pack, 1106.81-1109.57 s: 66 frames, one continuous
  shot, no logo or subtitle, 240 % crop, no Iris). READBACK PASS, V1/A1 unchanged, lock released.
  - **Honest note:** QUIET-MODE has been absent since his "not editing" on 14 Nov evening (memory: delete it when he says so), and
    `quietgate.py run --` returns at once without the flag. So the 4 s V2-only write ran while he was at the machine (idle ~73 s).
  - No sequence switch and no playhead move: his active sequence id and playhead ticks are identical. No save, no export.
  - To honour an "idle only" ask without the flag: check `quietgate.py status` (idle_s ≥ 150) first (lab-notes, line ~1243).
  - If he is editing again, QUIET-MODE goes back on at his word.

## ▶ 15 Nov 00:20 PKT (hub): pace.sh overlap bug found (ig-mj) and fixed
- **Seen:** two YouTube downloads ran at once at 00:14 (ig-mj's and hp-cast's), and aw-speed's thumbnail curl got in at 00:18:22.
  No bot page, no 429, no flag.
- **Cause:**
  - pace.sh, like lock.sh, took over any lock older than 30 min, even from a live download. Speed's long section held it
    23:15 → 23:45, and ig-icons took over at exactly 23:45:27.
  - Every exit then removed the lock, even when it was no longer its own, so one take-over cascaded.
- **Fix (00:19:49, tested in a scratch lock dir, 4 cases):** a lock is taken over only when its owner process is gone (or no owner
  line for 30 min, or after 4 h), and an exit removes only its own lock. Old copy: scratchpad `pace.sh.before-fix`.
- **ig-mj:** 2 of its 4 downloads got HTTP 403 on DASH format 137 (ESeXvAeuokU, snMguJ8UuyI). Allowed one retry each with HLS 270+234,
  plain yt-dlp with the default clients, after the old instances exit. No more formats after that.
- **lock.sh has the same latent bug** (youtube 30 min, gpu 90 min take-over; an unconditional release). A GPU job over 90 min
  could be joined by a second one. It is shared tooling and still unfixed: his call.

## ▶ 14 Nov 23:14 PKT (hub): YouTube CLEARED; Speed review-2 fixes re-delivered (23:10), hub-verified
- **YouTube:** ONE probe (`yt-dlp --print` on the Son Short, 06cXi5cJXMQ: 459,747 views) answered normally at 23:13, under the
  lock. Flag renamed `youtube.BLOCKED.cleared-2026-11-14`. `pace.sh youtube` cool-down raised 45 → 180 s.
  - Download slots sent: Speed's stream → ig-icons (now) → hp-films 23:35 → ig-mj 23:50 → hp-cast 00:10; bolt-celeb and ig-sports download nothing.
  - Searches and numbers stay on the API.
- **Speed v2, his review-2 fixes** (his notes 22:40): the 2026 podium judder (30p doubled to 60p; Stage A dedup by flow
  interpolation; face jitter 24.6 → 10.0), and the "pasty AI-ish" letterboxes, re-cut on Speed alone with Topaz Chronos only, no Iris.
  - The hub checked: outputs, Final Renders and Exports are byte-identical (sha256 2cd73f67…); 1080x1920, 60 fps, 38.50 s;
    −14.0 LUFS, LRA 2.2, true peak −1.6 dBFS. The contact sheet shows the wides on Speed alone.
  - His review named the letterboxes, not the Higgsfield stills, so the stills stay (fix only what he named). The 22:08 flag is
    answered by his own review.
  - Lessons already in LESSONS.md (the build wrote them: the doubled-frame head lock; Iris on small faces reads pasty AI-ish).

## ▶ 14 Nov 22:08 PKT (hub): Speed "His Mom Kicked Him Out" v2 RE-DELIVERED (22:05), hub-verified
- **Files:** `projects/speed-kicked-out-three-peat/outputs/`, `E:\Shorts\Abudance Wisdom Shorts Exports\Final Renders\` and
  `X:\Claude Projects\Exports\` (`His Mom Kicked Him Out.mov`) are byte-identical (sha256 d2de3f8e…, 268 MB).
- **Probe:** 1080x1920, 60 fps, h264 + PCM 24-bit 48 kHz, 38.50 s. **Loudness** −14.0 LUFS integrated, LRA 2.2.
- **Contact sheet:**
  - captions just under the lips; the Streamer of the Year labels sit low;
  - two subscribe prompts, no end screen;
  - the fireworks stream carries its true label (JULY 4, 2022 / SPEED WAS 17).
- **Detroit beat** = his dad's Christmas photo (dad's own IG post, Sep 2021). Speed is about 14-15, which his 14 Nov teen-era ruling
  covers. The younger boy is cropped out (checked on frames 23.4-26 s).
- **FLAG for him:** both stills (the teen cap selfie and the Christmas photo) went through a Higgsfield 4K upscale with face checks.
  - The hub looked at `proof/v21/christmas_speed_compare.jpg`: same face, a little smoother skin, crisper hair.
  - His 14 Nov Katherine rule says a real person's face from a soft source gets Lanczos only. HP-EXECUTION v1.3's new suspect is
    the AI look.
  - Keep it, or swap in a Lanczos still: one still each, his call.
- **Open:** the Apr 2020 face-cam stream for S03 (`research/aw-speed-pick-2026-11-13/yt/batch19.sh`, after the unblock); the Mastro's
  original (17) if he prefers it for Detroit.

## ▶ 14 Nov ~21:40 PKT (hub): the YouTube Data API replaces yt-dlp for research searches and numbers (his key)
- Affan made a YouTube Data API v3 key for AW research (relayed by the GTA 6 watcher session, then his own words here: "once you set
  the api up tell all the research sessions to use this instead of their normal method"). Key file and how-to:
  `X:\Claude Projects\Abundance Wisdom\` (`YOUTUBE-API.md`). Never print or copy the key; it goes in the `X-goog-api-key` header.
- **One door:** `research/deep-research-2026-11-14/yt_api.py <slug> <endpoint> ...` (the hub's, tested 21:35): reads the key itself,
  12 searches per session per Pacific day (hub 20, all 95; 100 units each), 1-unit lookups, a 12 h cache, a log, a quota flag.
- The API can't download or read captions: yt-dlp stays for finalists' source files only, after the ~23:15 probe, in the hub's order.
- First answer (21:35, exact views): Son 455,396 (35 s) · Jermaine JEALOUS 63,839 (38 s) · Snape 24,045 (44 s, 978 likes).
- All six research sessions told at ~21:40 (README ▶ THE YOUTUBE DATA API).

## ▶ 14 Nov 18:50 PKT (hub): research PACED DOWN; bolt-celeb interim
- **Usage:** weekly 33 % at 18:47 (9 % at 16:45, ~1 % after the reset), about 12 points an hour against the ~3.5 the README planned.
  The 75 % line would have fallen ~22:30, before the interims and the YouTube probe. Fable meter 24 % (its value at the reset wasn't
  recorded; re-check for the slope). Sent to all six and written in the README § Budget: gate items only, park when blocked, one
  Sonnet subagent at a time, the advisor only at its two points, past 50 % before 23:00 → interim and park, finals ≤ 72 %, a counted
  YouTube queue (the hub orders it after the probe, Speed first). He can lift the pace with a word.
- **Instagram is fine:** "No results" = phrase refusals (health, death, minors words); the freezes = Chrome freezing background
  tabs. Grids kept loading through 18:46. No flag.
- **bolt-celeb interim** (`research/deep-research-2026-11-14/bolt-celeb.md`; NOT max effort yet: B, C, E, G/H/J):
  1. CARD Tony Bennett × Lady Gaga, "he forgot her name for weeks": IG @day.taught.me 20.9M views (187x its page). It is the 12 Nov
     runner-up to Amy (`projects/tony-gaga-remembered/RUN.md`, never pitched in full), and the card must say so. Non-MJ face gate first.
  2. LEAD Bieber booed 2013 → VMA tears 2015 → Fallon "I was just feeling judged": IG proof weak so far (68K).
  3. MJ narrated: no pick. Real MJ in HD exists only in 2009 and on 35 mm film.
- **Two questions for Affan (non-blocking; the sessions work the strict reading meanwhile):** under narration, may letterboxed SD
  archive be the main picture? May biopic shots (Jaafar, 4K) stand in for a real MJ event? Strict reading on record: HQ first-party on
  every beat; SD only as letterboxed archive overlays through the Topaz chain; biopic shots only where the beat is about the biopic
  (Son, Brother).
- ig-icons has no report file yet and ig-sports' is from 17:13: both told to write it now. Board: `research/deep-research-2026-11-14/HUB-BOARD.md`.

## ▶ 14 Nov 16:42 PKT: YOUTUBE BLOCKED ("not a bot" page)
- Set by aw-speed-research: about the 17th request of a batch spaced 60 s or more apart. The HUB'S OWN channel listing at 16:34 (yt-dlp
  `--sleep-requests 3`, about 10 page requests in 24 s) most likely helped trip it. Lesson: a channel listing is a burst. Space its pages
  15 s or more apart, or don't list.
- ONE probe due ~23:15 PKT (a background timer in the hub). Clear only if it answers normally. All six research sessions plus Speed were told.

## ▶ 14 Nov ~17:15 PKT (hub): SIX DEEP RESEARCH SESSIONS (his ask, max effort), final reports due Sun 15 Nov 10:00 PKT
- His ask: 5-6 Opus sessions with the Fable advisor, the deepest research possible, banger ideas. Two HP sessions because Snape went #1
  then #5-6 (~23K): the niche is right, the execution wrong. Each report must open with the max-effort statement, or "NOT max effort yet".
- **Gate:** `MAX-EFFORT-GATE.md` § Idea research runs, items A-K, the exact statement, no quota, one card format.
- **Run folder:** `research/deep-research-2026-11-14/`:
  - README.md: lanes, rules, clock, stop lines (75 % deliver, 82 % stop);
  - CLAIMS.md and IG-SEARCH-LOG.md: append-only ledgers;
  - AW-SHORTS-NOW.md: all 274 AW Shorts with views, one paced listing at 16:45. Son ~445K, Jermaine 51K, Snape 23K, Bieber 26K,
    Burnt Hair 83K.
- **Pacing:** `projects/_onyx-batch2-2026-10/pace.sh` (new; lock.sh is untouched):
  - youtube: the same lock and BLOCKED flag as lock.sh, 45 s cool-down;
  - instagram: one page load at a time, 30 s apart, flag `.locks/instagram.BLOCKED`. Only the hub clears either flag, after one spaced probe.
- **Sessions:**
  - hp-cast `local_c08edcc2-e13a-4777-aa9b-17e04e01c145`: owns `HP-EXECUTION.md`, the Snape diagnosis;
  - hp-films `local_aa5f066e-35d1-4f67-bb87-1a54ab7b5765`;
  - bolt-celeb `local_414229a9-68e9-4ab0-9774-024fe1a5577e`;
  - ig-mj `local_6dacb48e-3a7b-4097-8855-311015f0e999`;
  - ig-icons `local_2d0127a7-d1c0-4e5a-890c-7ba5a02e5e98`;
  - ig-sports `local_ad5aa18c-a10d-45d9-a4e3-b606978ac193`.
- **Clock:** interim shortlists Sat 23:00 PKT. The hub then verifies the reports and gives him ONE ranked board, not six relays.
- **Archived:** the HP research session and the Snape build ("snape is done"). Snape's result is in RESULTS.md (Nov 14 block).

## ▶ 14 Nov (hub): usage reset to ~1 %, lean LIFTED; second cleanup
- Affan used a usage reset (Sat 14 Nov). Goal: use the full 100 % by Mon 16 Nov ~02:00 UTC, at max effort. The Speed line was told to
  resume its Phase B if usage was the only blocker.
- **Archived (finished or abandoned; findings already in files):**
  - aw-two-new-shorts `local_f3f50832…`: Beyoncé rejected (`research/aw-pick-2026-11-12.md` § Verdict); Whitney "good enough" on
    paper only (`projects/whitney-good-enough/PITCH.md`).
  - bolt-format-test `local_eb1a2dc8…` (`research/bolt-format-test-2026-11-12.md`) and amy-grammy-raw `local_c7c1f5c1…`: Amy
    rejected, lesson in LESSONS.md + memory feedback-no-below-bar-pitches. Its unsaved raw sequence is still in ABW11.
  - instagram-beat-mining-ma `local_7bc581c4…`: IG run 4/4b, no pick (`research/instagram-beat-mining/2026-11-13-run4.md`).
  - aw-shorts-harry-potte-2 `local_7f87fba7…`: HP idea 3 (Hagrid) DROPPED by Affan on 12 Nov ("just 2 topics";
    `projects/harry-potter-idea3/RUN.md`; the lesson is in memory feedback-checklist-shape-is-a-gate).
- **Kept:** ig-beat-mining (the method + read dates 15-17 Nov); aw-speed-research + speed-kicked-out-build (building); aw-mj-son-method +
  build-mj-s-brother-saw-h (delivered, waiting on his review); jermaine-mocked-skin (v2 delivered, waiting on his review);
  aw-shorts-harry-potter-n + snape-prank-build (Snape v1 re-delivered 12 Nov after his review 1; done or not is his call).

## ▶ 14 Nov ~01:00 (hub): MJ brother DELIVERED, Speed at v8
- `Michael Jackson's Brother Saw Him AGAIN.mov`, checked by the hub: Final Renders and Exports are byte-identical, h264 1080x1920 60 fps,
  pcm_s24le, 33.3 s, -14.0 LUFS, -1.6 dBTP. Contact sheet: house style, 2 subscribe prompts, labels low. The group photo (~12 s) is the
  adult brothers on stage, no child. His calls: a 17 px head jump on La Toya, the softer brothers still, "his/her makeup" by ear.
- Speed v8 (`projects/speed-kicked-out-three-peat/PITCH.md`) adds his Sept 2025 stream "I need a therapist… I feel alone", NOT max
  effort (no re-read of v8, usage 90 %). Nothing built.
- **Speed BUILD started** on his "Yes, build v8" (said to aw-speed-research): `local_0a18dba6-8ce5-4b83-9f13-58f00c68202d`
  (speed-kicked-out-build, Sonnet, `projects/speed-kicked-out-three-peat/BUILD-BRIEF.md`). STOP 1 = raw cut in ABW11, STOP 2 = finish
  stills. Budget <= 4 %, stops at 98 % weekly. Never start a second one; the hub checks the delivery.

## ▶ 13 Nov evening (hub): Amy REJECTED
- Affan: "the amy winehouse short is absolute garbage its not gonna get even 10k views". All Amy work stopped (bolt-format-test told). Its unsaved raw sequence is still in ABW11.
  Lesson in LESSONS.md and memory feedback-no-below-bar-pitches: a narrated non-MJ Bolt-format idea whose centre sits near the 60K
  floor is below the bar, so it gets "no pick", not a raw build.

## ▶ 13 Nov ~16:00 (hub): MJ brother build STOPPED and held
- His "start it" meant the Instagram research, not the build. His order: research (max pass, in aw-mj-son-method), then the
  sequence in text, then his OK, then the raw build. The hub starts nothing for it. New standing rule: `MAX-EFFORT-GATE.md`
  (root, CLAUDE.md § Rules): no sequence reaches him without max effort, the Fable advisor and a cold read of the final.
  The hub passed it to aw-speed-research.

## ▶ 13 Nov ~11:30 (hub): Speed research started
- His ask: an IShowSpeed Streamer Awards Short, "the most painful version": family not supporting him, then his own mental-struggle
  lines, then every Streamer Awards win with the latest last, ending on a third-party "greatest streamer of all time". Research only,
  then the sequence: `local_f3ae46ec-1f30-4fc9-b1c8-d8b66e211f0b` (aw-speed-research, lean budget ~3-4 %, usage 81 %).
  Key flag in the brief: any footage of him before 21 Jan 2023 shows a minor.

## ▶ 13 Nov ~07:20 (hub): Jermaine DELIVERED
- `Jermaine Jealous.mov`, checked by the hub: Final Renders and X:\Claude Projects\Exports are byte-identical (cmp), h264 1080x1920 60 fps,
  pcm_s24le, 37.217 s, -14.1 LUFS, -1.6 dBTP. A contact sheet every 1.5 s plus two full frames: house style, 2 subscribe prompts, no
  watermark, no child on frame. His calls: the title (none set yet), SD Narita/courthouse overlays, 3.6 % repeated frames in the La Toya
  hook (1991 source), and the family line uses the detail's audio (it isn't in GGN). MJ brother build: STARTED on his own "start it now bruv" in aw-mj-son-method: `local_7f7e09b5-4016-40fc-bd63-6b5848cae89b`
  (Sonnet, BUILD-BRIEF.md). Never start a second one. Amy raw build running too: `local_c7c1f5c1-cfe5-4604-ad35-1def867cdfc2` (started by bolt-format-test). LEAN MODE: 80 % on 13 Nov, until the 16 Nov reset. aw-mj-son-method is running his "max pass" on the beats and feeds it in at STOP 1.

## ▶ 13 Nov ~05:10 (hub): two builds
- **Jermaine: FULL BUILD running** on his Tella 2 review, given in its own session ("start the full build now"). His cut is 37.27 s
  (`premiere/his_abw11.json`), the build spec is BRIEF.md § HIS REVIEW 2, and BUILD.md is the template. A Sonnet builder is on Phase 1 and
  stops at proof/r1 for a frame check. ~3 % of the week.
- **MJ "Brother Saw Him AGAIN": his YES** (given in aw-mj-son-method): order A, split from frame 1, Marlon out
  (`projects/mj-family-saw-him-again/BUILD-BRIEF.md`, Sonnet build, 3-5 %). The app's session cap blocked the start; the hub asked
  that session to retry after the archive. ONE build session only, and the hub starts none of its own.

## ▶ 13 Nov ~01:00 (hub): two pitches waiting on Affan, nothing built
- **MJ pick from the Son-method run** (`local_efbcf199-e703-401c-b80c-6b6b226f30be`, `research/aw-mj-pick-2026-11-13.md`):
  "Michael Jackson's Brother Saw Him AGAIN 🥹", ~29 s, `projects/mj-family-saw-him-again/PITCH.md` (v2, after an Opus cold read).
  Jackie's red-carpet tears → La Toya → Jaafar on his grandmother → the producer: Katherine in her wheelchair, "That's Michael."
  Prediction 60K-2M, centre 150-400K. Named risks: Jackie's tears already did 9.9M as a Short (May), and it's one idea said four
  ways. The hub checked: all 5 sources are 1080p broadcaster originals; the anchor tile has all four faces at or above Prince
  ABC (skin smoothing is his eye). No second MJ pick. Instagram hit a 429 at 00:53 (stopped for the day).
- **Bolt-format contender** (bolt-format-test, `local_eb1a2dc8…`): Amy Winehouse's 2008 Grammy by satellite,
  `projects/amy-grammy-satellite/PITCH.md`. 85 % narrator (his voice or one AI voice is his call), IG 3.8M, 1080p GRAMMYS
  source (checked). Centre ~70K against AW's 6-19K non-MJ base rate, so the hub leads with the MJ pick. Runner-up Tony × Gaga.
- Usage 56 % on 13 Nov 01:00, reset 16 Nov 07:00 PKT.
- **Jermaine Jealous raw cut re-laid in ABW11** (his ask, 13 Nov ~01:40: "resequence it inside the new premiere project"): sequence
  `Jermaine Jealous - raw cut`, bin `Jermaine Mocked Skin`, 47.15 s, unchanged v3. The hub checked: it is the active sequence in
  ABW11, and its read-back is identical to the ABW10 v3 read-back. Unsaved, lock released. Waiting on HIS REVIEW, then the house style.

- **14 finished sessions ARCHIVED on his ask** (13 Nov ~02:00: "too many, I'm getting confused"; archive, not delete): Harry Diana,
  Paris, MJ Outthink, Conrad, Patrick, Kane, Katherine, Owen Hart, Ronaldo, La Toya, Mother (Burnt Hair), Son, Bieber, Victory Tour.
  The session ids below still work: unarchive one to reopen an old ask. Kept: MJ research, both IG beat-mining sessions,
  Jermaine, the HP line (research, fork, Snape), and the 12 Nov two-Shorts research with its Bolt-format test (Amy).

## ▶ 12 Nov evening (hub)
- **Beyoncé pick REJECTED by Affan (12 Nov ~22:45: "not getting the vibe").** His direction instead: the Son Short proves MJ still works,
  "we just need to be better in finding moments": a NEW research session for MJ Shorts that copies how the Son moment was found
  (`research/instagram-beat-mining/2026-11-08-run2.md` § Evening: MJ replaced).
- **Son Short ("Saw His Dad AGAIN", pub 11-10) is a HIT, not a flop:** 179.5K at 2 d 11 h, #1 of the last 10, 89.9% APV, 94%
  Shorts feed, still climbing (RESULTS Nov 12 block). It was 5.3K at hours old. MJ family lane is alive; the house style is its build.
- **Two-new-Shorts research** (`local_f3f50832-3ca9-45e3-8c52-4ec408eb6845`, `research/aw-pick-2026-11-12.md`): ONE pick,
  "Why Beyoncé's Mother Couldn't Defend Her 💔" (`projects/beyonce-what-they-didnt-know/PITCH.md`, ~37 s, Tina ET 2025 1080p
  + Beyoncé 2013 film audio). Instagram gate OPEN (two 429s); everything else passes. The hub checked the anchor tiles: Tina is
  in the Prince class, and the 2013 webcam footage holds at 70% on blurred fill. No second pick (Will Smith killed, Emma Heming
  Willis benched). Usage 49 → 53%.
- **Snape Short delivered** by the HP line (`Harry Potter Thought Snape HATED Him.mov`): the hub verified 3 identical copies,
  1080x1920, 43.93 s, **30 fps** (the Jaafar template shipped at 60). His call on a 60 fps re-export is open.
- Still open from before: Whitney's censor call.

## ▶ STATUS: resume here (2026-11-10, written before a /compact)

**Nothing is running from the hub.** Every linked session was idle at the last status. Weekly usage: 76 % on 7 Nov, reset
Monday ~02:00 UTC (07:00 Pakistan time). The advisor is Fable 5.2 since 10 Nov (his `/advisor fable`, live after the compact).

**10 Nov strategy research (after Bieber and Son flopped):** `research/aw-strategy-2026-11-10.md`.
- Nothing broke: the 18-29 Oct MJ death-lane run was a hot streak, and it ended. Every other Short since early October (MJ or
  not) opened at 3-80K on day one, September's band, with viewers holding (stayed 68-78%).
- YouTube's 1 Oct "original content" Shorts change is a live risk (clip peers fell, narrated ones grew). Our feed columns show
  no sign of it: misses aged 5-13 days still get 79-94% of views from the Shorts feed.
- Oxygen chamber DROPPED (Gate 5: his manager confirmed the sleep plan to UPI in 1986).
- Pick run `research/aw-pick-2026-11-10.md`: nothing cleared every gate. Ranking: Whitney/Bobbi (best bet), Dolly (clipped at
  407K), Britney 2008 "jail" (2026 DUI undercuts it), MJ "Dangerous" in court.
- No guarantee line typed.
- Later the same day, the Instagram pass (all six names) found nothing stronger.
- Dolly is killed: the Walters beat was clipped right after her death (25 Aug: 407K, 175K, 91K Shorts dated 25 Aug-1 Sep).
- Whitney's sources top out at 720p re-uploads of 2012 TV.
- The proposed default is Jermaine first: the MJ cut already in ABW10, waiting on his direction. Whitney second; deeper
  Instagram mining goes to the ig-beat-mining session.
- Read dates: Burnt Hair 15 Nov, Bieber 16 Nov, Son 17 Nov.
- Evening: Whitney downloaded and checked (`projects/whitney-bobbi-last-day/PITCH.md`). After a re-test against the
  softest approved footage (Prince ABC, Bieber's Oslo), it **PASSES the checklist**. The earlier 'killed' read was a bad
  measurement.
- Pitched with one ask: his censor call on 'I would have went right with her'.
- Jermaine stays unpitched until its UCLA beat is replaced and its main beats get the same anchor test.

**Waiting on Affan:**
| Job | Session | What it needs from him |
|---|---|---|
| Jermaine Jealous (MJ's brother mocked his skin) | `local_0729b59b-cdba-451e-a976-e7b98a4410f4` | his direction on the 47.15 s raw cut in ABW10 (title + one word "out"/"up front" were also open) |
| Why MJ Gave Away 5 Million (Victory Tour) | `local_59aa922f-cf80-4fde-9047-81d1b48d98f8` | **REJECTED by him** on footage and audio quality (IDEAS.md); replaced by the Son Short. The unsaved sequence is still in ABW10 |
| Why Justin Bieber Walked Off His Own Stage | `local_12157f61-18f2-4fa8-a97b-dac32e70ace2` | the title pick; he already exported "Justin Final YT" |
| La Toya Betrayed | `local_d3f748df-e06e-4089-9b46-7c54053bd766` | his verdict on the Bolt Motivation look (decides the look for the rest) |
| Instagram method | `local_fd5de818-0d1c-43c9-98f2-673ea76852df` | view numbers once each Short's curve is flat (RESULTS-TRACKER.md); the method is unproven on YouTube until 4-6 flat rows |

**Finished on his side (his own "Final YT" export exists):** Harry Diana, Owen Hart Wife, La Toya Betrayed, Ronaldo Retires,
Bieber, Son Step Outside ("Jafaar"), and very likely What MJ Showed His Mother ("Burn"). Their sessions:
Harry `local_1836bd12-b423-40a8-9d24-caa48e312e5b` · Owen `local_dab7588d-f5fb-4c94-83f5-0b85a02aa394` ·
Ronaldo `local_40fe9e55-20a9-4f3c-937e-e429cb4a9ba9` · Mother `local_6dae492a-d521-4d43-9ca6-b6a0d7e2d839` ·
Son `local_60e694a4-3f6d-4d05-bd46-451642f9f0b7`.

**Older asks, NOT re-checked since 5 Nov** (read that job's RUN.md before acting; they may be done or dropped): Conrad's full
Topaz pass (`local_a9997639-1d78-42d0-b4d6-5d8f1a97c07e`); labels to the bottom on Patrick (`local_5e58eaf8-5db4-4d8d-87e4-c8a621b17b23`)
and Kane (`local_b76e56a5-15a2-4a68-a211-2effd951afca`); a dark backing behind Matt's label on MJ Outthink
(`local_9ba083d7-8d14-47e2-934a-d8599e2072dc`); reviews of Paris Shock Therapy (`local_028af0ae-f7b7-414b-9540-09cc14ff9bc1`)
and Katherine (`local_da5a006a-36b0-4117-aa32-ff0ceadb2381`). A third end-screen concept only if he asks.

The per-Short history is in memory `project-abundance-shorts-automation`; each job's own state is its `projects/<job>/RUN.md`.

## How the hub works
- **No idea is pitched until it passes [PITCH-CHECKLIST.md](PITCH-CHECKLIST.md)** (Affan, 10 Nov): facts and recent news, the downloaded sources checked by eye and ear, freshness, proof, shape, his rules. A fail is logged, not pitched.
- **A pasted locked brief = a new Short = its own session.** Offer it with a title alone; he has picked "New session" every
  time. Then send the brief verbatim plus the standing-rule conflicts. If he asks in words for a subsession, start it directly.
  Over Remote Control the offer card can't be shown, so ask in text or start it when he has asked.
- **Workstreams are linked subsessions of the hub** (his ask, 2026-11-07: "everything is in one main session"). The daily
  Instagram idea work runs on Code, not Cowork ([memory: project-instagram-beat-mining]).
- **Relay in one or two plain lines with the session link**: what happened, what is checked and what isn't, what he must do.
  He dictates by voice and is often on his phone.
- **A child's note is a report, not proof.** Check every delivery yourself before calling it done: `ffprobe` (1080x1920,
  fps, duration) and `cmp` the `X:\Claude Projects\Exports` copy against Final Renders.
- **Find deliveries by title.** The newest files in Final Renders are often his own Premiere exports (`Chop.mov`, `Push.mov`,
  `box37.mov`, `prince1.mov`: pcm_s16le plus a timecode stream), not ours. Ours are named after the title, with earlier
  versions kept as `(vN).mov`. His `<word> Final YT.mov` means he exported his final.
- **Notes arrive cut at 400 characters.** For detail, read the job's `RUN.md` STATUS block; `list_events` often returns
  almost nothing.
- **Phone copy, only when he asks** (he's outside and wants to review): two-pass libx264 3700k, maxrate 6000k, AAC 128k,
  `+faststart` gave 24 MiB for a 54 s Short. Write `<title> (phone).mp4` to the job's `outputs/`, check the size and loudness,
  send it with SendUserFile, and delete it once he has reviewed.
- **YouTube block flag (`projects/_onyx-batch2-2026-10/.locks/youtube.BLOCKED`), the hub's job:**
  - A 429 gets one spaced metadata probe about 25 min later. A real "not a bot" page gets ONE probe about 6-7 h later.
  - Clear only if the probe answers normally.
  - Every YouTube request (metadata and search too) is ≥60 s apart. No caption/timedtext fetches: transcribe locally.
  - Example: 11 Nov 00:17, the HP session's 15 s-spaced metadata probes hit a bot page. One probe at 06:48 answered
    normally, so the flag was cleared (`youtube.BLOCKED.cleared-2026-11-11`).
- **Before a new workstream, read usage** (`get_usage`) and say the cost. Lean mode: no new agents without his OK.
- **Quote his words when forwarding an approval** ("Yes to all") to a session, and say what it does not cover.

## Rules the hub enforces (owners in memory)
Subscribe CTA on every AW Short, end screen OFF (README § 12) · no minors on frame · source audio only, no music on code builds ·
censor drug/self-harm words (ask per Short) · labels low, captions just under the lips · never save or export his Premiere
projects · work in silence · no C: exports, copies to `X:\Claude Projects\Exports` · YouTube: one plain request when he says
"download them yourself", never a bypass · no Fable agents · never kill another session's processes · the shared Premiere lock.

- **22 Dec ~02:05 PKT, THOR UPLOADED, per Affan** ("I've uploaded the Thor video already"): "Doomsday Cast Cant Handle THOR v3" from Final Renders. Same message: re-Topaz the Speed teacher Short (her lips morph; v5 in progress), finish Mackie, Tucker, Kai, Dumbledore and Paris; the Tom Cruise Short is Damon v3 (Exports, hub PASS 21 Dec), not yet in Final Renders.
- **22 Dec 02:13 PKT, TOM CRUISE (Damon v3) + PARIS v2 + DUMBLEDORE v3 + MACKIE v3 -> FINAL RENDERS** on Affan's "Yes, all four" (md5 matched). Stand-ins ship as they are; he was told each one.
- 22 Dec 02:40: **HOLD, do not upload:** `Cruise Gets Another Safety Guy v3.mov`, `paris-earned-neverland v2.mov`, `Dumbledore Hardly Knew His Lines v3.mov`, `mackie-crashed-simu-set v3.mov` (still in Final Renders, not moved). Affan saw warps and blobs lasting 2-3 frames in Paris and Tom Cruise. The same flow in-betweens are in Dumbledore, Mackie, Humble and the HP trio (44-60 % of their face frames). Tucker v4 and Kai v2 are on hold too. Fixed versions come under new numbers.
