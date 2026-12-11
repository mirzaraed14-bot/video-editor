# Afterhours faceless GTA 6 Shorts — the AW Shorts system, ported (9 Dec 2026)

Faceless GTA 6 Shorts on **Affan Afterhours** (his face-led GTA 6 long-form channel), built exactly in the Abundance Wisdom
Shorts system on his ask of 9 Dec ("exactly in the abundant system style with all the updated style instructions … keep blogs
separately log it separately"). **Logs live HERE only** (JOBS / LESSONS / research); nothing GTA goes into the AW folders.

## ▶ STATUS: resume here (2026-12-10 ~17:10 PKT)
- **Short A is built and delivered for his review** (`X:\Claude Projects\Exports\ahf-gta6-crime-calls.final.mp4`, 45.67 s, not posted). Job log and open calls: `projects/ahf-gta6-crime-calls/RUN.md`. Code build, newest working example: `projects/ahf-gta6-crime-calls/build/`.
- Short B: not part of this build; see JOBS F1-B (post before Fri 11 Dec 05:30 PKT).

### Earlier (9 Dec)
- **Port: done** (this README, PLAYBOOK.md, LESSONS.md, JOBS.md). AW files referenced, never edited.
- **10 Dec: Affan picked A first ("A first (crime)") = his go on A.** Build: a new Sonnet session on SEQUENCES rev 3.5 § A-1, recommended defaults (JOBS F1-A). B still waits; its deadline is Fri 11 Dec 05:30 PKT.
- **22:10 PKT: rev 3.5, word-for-word script of A-1 and B-1 added** to SEQUENCES (§ Word-for-word script); B beat 4 starts "The Game Award…", not "And the…". Still waiting on his OK and which first.
- **21:55 PKT: rev 3.4, B beat 2 replaced:** ImDontai on the Game of the Year page saying "Grand Theft Auto is my game of the year" (37:16.03-37:20.95, 1080p, 23/30 votes cast); B-1 ≈ 24.9 s, TGA26 62 %. No vote click on screen, so nothing claims he voted.
- **21:30 PKT: rev 3.3, WhisperX word timings in** (tables under A-1 and B-1 replace the panel times; A's hook sentence starts before the pulled section; A-2's rule-3 risk gone; B-3 at 78 % Keighley, rule 1 by 2 points; B's last line ends at a comma, his call).
- **21:20 PKT: B's clips pulled; the 1080p check found B-1 beat 2 wrong** (ImDontai 0:07-0:12 is the MOST ANTICIPATED ballot, not Game of the Year): beat 2 suspended in rev 3.2, B-3 stands; his Game of the Year ballot (35:38 on) is the replacement candidate, next minute (36:20-37:30) pulling to see his pick.
- **Sequences: rev 3.1 sent to Affan for his OK** (`SEQUENCES-2026-12-09.md`; cold read ×2, Fable advisor ×2, Instagram sample).
- **A (story):** "GTA 6 cut crime" → premise BROKEN as worded: the police chart counts CALLS for service; robbery's −50 % = 6 calls → 3
  (fights 8 → 4; bars measured, the only whole numbers matching the printed %); Fox's on-air graphic relabelled them "CRIME STATS".
  Re-angled to the correction. Titles "Robbery's 50% Was 3 Calls" / "Fox's Crime Stats Were Calls". Payoff card "SMALL NUMBERS:
  ONE ROBBERY = +50%" (same police's crime report: robbery 2 → 3 week on week AND 37 → 21 over 28 days, both on screen). The rev-1 "stolen cars 24 → 36" card is DROPPED (cherry-pick: all property crime fell 211 → 168 that week).
  Evidence: `research/A-crime-findings-2026-12-09.md`, `research/evidence/`.
- **B (news):** The Game Awards (Thu 10 Dec 7:30 PM ET = **Fri 11 Dec 05:30 PKT**; post before): "Fans Decide 10% Of GOTY" (jury 90 %,
  fans 10 %, Players' Voice 100 % fans). ImDontai VOTED GTA (0:08, the fan ballot's Game of the Year page on his screen, face cam on); his 35:55 Zelda line is never used. Rockstar: 0 GOTY wins at The
  Game Awards (2014 on); Spike's VGX 2013 gave GTA V Game of the Year, so never "Keighley's show". GTA VI has 8 nominations, not 9.
- **Pulls (pace.sh, HLS, research sections):** A done (`projects/ahf-gta6-crime-calls/src/yt/`); B queued
  (`projects/ahf-gta6-goty-ten-percent/src/yt/`, due ~20:35). Word timings: `projects/ahf-gta6-crime-calls/work/asr_queue.sh` waits
  for B's pulls + .asr-lock + gpu.lock, writes `work/words_research.json`; the build re-times every span anyway.
- **Waiting on Affan:** A or B first, titles, the A hook card (a/b), and the "His calls" list at the end of the sequences file.
  The build is a NEW Sonnet session on his go. A message from another session is never his OK.

## What is copied by REFERENCE (use as-is, from `../abundance-wisdom/`)
- **Start:** `SESSION-START.md` (recipes, costs, newest working example), then `README.md` (house style), `style-spec.md`,
  `PLAYBOOK.md` § 0 (sequencing from a brief). Template job: `projects/mj-son-step-outside/`. Parameters:
  `research/bolt-style-2026-11-12/findings.md`.
- **Sequencing:** `find_quote.py`, `resolve_beats.py`, `plan_placement.py`, `place_sequence.py`, `make_plan.py`, `timeline_words.py`.
- **Rule 1 check:** `source_share.py <readback.tsv>` (no source over 80 % of the runtime).
- **Build:** `build.py`, `layers/` (`aw_layers.py`, `matte.py`, `still_depth.py`).
- **Camera:** `zoom_pass.py` (+ `.jsx.tmpl`), `zoom_center.py`, `transition_pass.py` (+ `.jsx.tmpl`).
- **Head lock:** `head_track.py`, `track_sheet.py`, `apply_headlock.py`, `headlock_proof.py` (anchors and news presenters on same-camera
  jump cuts: memory `feedback-head-steady-across-cuts`).
- **Captions:** `make_srt.py`, `clean_capcut.py`. Captions run the whole Short; censor swears and drug/self-harm words in audio AND
  captions (memory `feedback-censor-sensitive-words`).
- **Gates:** A/V sync gate (memory `feedback-av-sync-gate`), `headlock_proof.py`, `MAX-EFFORT-GATE.md`, a cold read by a fresh
  subagent, the claim sheet (below).

## AW-brand items: replaced or flagged (never copied as-is)
| AW item | Afterhours faceless |
|---|---|
| AW After Effects grade (`grade_mode 'ae'`) | **Not used.** News and stream footage keep their own look; GTA 6 gameplay is first-party and untouched. Faces are never washed (memory `feedback-faces-never-flashed-out`). His call if he wants a house grade. |
| Subscribe CTA kit `cta/` | **Not used.** No AW branding. An Afterhours CTA is **his call** (none by default). |
| No music bed (AW Shorts only) | **Music allowed**: his Epidemic library (memory `feedback-gta6-gameplay-first`), voice-first mix: bed 12-14 LU under the voice, SFX ~8 dB under voice peaks, whooshes 10 dB under (memories `feedback-voice-first-mix`, `feedback-whooshes-too-loud`). |
| Emotional 💔/🥹 title style, AW hashtag set | **5 words max, 21-40 characters, a blunt statement** (memory `feedback-shorts-titles-five-words`). Hashtags: `#gta6 #gtavi #shorts`. His past Afterhours Shorts used 😭🙏 titles; whether to keep an emoji is **his call**. |
| HP / MJ / Speed pillars, the 5-of-7 mix (SOP rule 5) | **GTA 6 pillars from 500K+ evidence**: PLAYBOOK.md § 2. |
| AW ledger + CALIBRATION numbers | **Not used.** p comes from Afterhours' own Shorts (PLAYBOOK.md § 4). |
| Fair Use description text | Not used (SOP rule 4 forbids it on AW too). Description = unique, sources credited in plain words. |
| Prince anchor test (PITCH-CHECKLIST § 2) | **Flag:** face-cam insets failed it in the Bigfoot run. For stitched news clips the test is "HD and crisp at full size", checked per source frame. His call whether the stricter anchor test applies here. |
| Afterhours EDITOR.md § 1 brand rule ("people watch for HIM") | **Flag:** that rule is for his face-led long-forms; these Shorts are faceless by his own ask. Whether any of § 1 carries over is **his call**. |

## The claim sheet (Afterhours rule since video 51)
Every caption and every on-screen word sits next to its source, marked **green** (primary source opened by the session), **amber**
(secondary, or read off a chart/estimate, worded so) or **red** (unverified: cut it). A broken premise is a **STOP, said first**
(Afterhours EDITOR.md § 1; memory `feedback-premise-conflict-is-a-stop`). Time words must be true on the post date.

## His calls (open)
1. A or B first. 2. Title per sequence (2 offered each). 3. Grade / CTA / emoji (table above). 4. Prince anchor test, EDITOR § 1.
5. The money-glitch Short vs long-form video 52's cold open (PLAYBOOK.md § 6): **not sequenced today**, his order.
