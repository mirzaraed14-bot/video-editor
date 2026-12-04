# Abundance Wisdom: the hub session

The hub is the one main session that runs Affan's AW Shorts. It starts the build sessions, relays their reports to him,
checks every delivery, and saves his rules. Build how-to lives elsewhere: start a build at [SESSION-START.md](SESSION-START.md),
the look in [README.md](README.md), lessons in [LESSONS.md](LESSONS.md). Ideas and locked briefs come from the Cowork engine
files in `X:\Claude Projects\Abundance Wisdom\` (ENGINE, RESULTS, the newest HANDOFF), or from the Instagram method
(`research/instagram-beat-mining/`).

## ▶ HUB DELIVERY GATE (every version, the WHOLE Short; sync added 25 Nov)
1. **Style first:** the whole Short against the house kit (the Jafaar .mov, README § 13 and the job's BRIEF format rulings), never against its previous version. A build without the AW engine (Topaz, head lock, AE grade, glow bars, CapCut caption pass) fails on sight. **Check this list FIRST, before any measurement (2 Dec: the hub passed Buffett v1 on sync while it had no Topaz and no CapCut pass, and he had already rejected it). Also: README § 3 zoom depths, ease-out slides, nothing his walkthrough did not ask for.**
2. **Sync (since 25 Nov, Travis v7):** every third-party clip's audio is cross-correlated against its source file decoded from the claimed in-point (full decode, never input-seek), and must be within 1 frame. The build ships a caption sync table: each caption's first frame vs the word start in the FINAL mix, measured twice, by wav2vec2 alignment and by the 10 ms energy rise in the voice stem (wav2vec2 can misplace a start: Kai's "oh" came out 1.1 s late). A gap over 0.1 s fails. A caption whose two measures disagree by more than 0.1 s is flagged and checked by eye against the mouth. The hub re-measures the 3 worst on the final.
3. **His notes:** every row of the job's review BRIEF is checked by eye on the final, his main complaint first.
4. **Tech:** sha256 at every path, ffprobe, ebur128, the YAVG stray-frame scan, a contact sheet, detail frames, and a PSNR diff against the previous version plus an audio md5.

## ▶ HOUSE STYLE (Affan 2026-11-12 ~19:45)
**The build template is `projects/mj-son-step-outside/` ("Jafaar") exactly as shipped**: its Topaz, head tracks, zoom,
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
