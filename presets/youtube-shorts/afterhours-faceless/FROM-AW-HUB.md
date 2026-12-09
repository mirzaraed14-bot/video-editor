# From the AW Shorts hub: method, build chain, GTA read (written 9 Dec 2026, ~19:00 PKT)

Written by the Abundance Wisdom Shorts hub at the Afterhours hub's request. These are pointers, not copies. Paths are relative to
`X:/Claude Projects/video-editor-client/video-editor/`. Memory files are in
`C:/Users/affan/.claude/projects/X--Claude-Projects-video-editor-client-video-editor/memory/`.
AW logs stay in AW files. Nothing GTA goes into them.

---

## 1. The viral-angle and idea method, in reading order

### A. The rules (read first)
1. `presets/youtube-shorts/abundance-wisdom/SOP.md`: Affan's 7 mandatory rules from 9 Dec. Rules 1, 3 and 5 kill a pitch.
   - Rule 1, as of 9 Dec ~10:00: at least 2 source videos stitched. Every source must be HD and crisp ("the source videos need to be
     quality also").
   - **AW-specific, don't copy as-is:** rule 5 (the 5-of-7 HP / MJ / Speed pillar mix) and rule 4's hashtag set.
2. `MAX-EFFORT-GATE.md` (repo root): the 13 Nov "max effort before ANY sequence" gate. It covers every channel. Memory
   `feedback-max-effort-every-asset.md`.
3. `presets/youtube-shorts/abundance-wisdom/PITCH-CHECKLIST.md`: the pre-pitch checklist (SOP block, Instagram virality filter, gates).
   Memory `feedback-pitch-checklist.md` and `feedback-checklist-shape-is-a-gate.md`.
4. `projects/_onyx-batch3-2026-10/VIRAL-BAR.md`: a pick must end in a usable lesson or a reversed belief. Memory
   `feedback-viral-pick-bar.md`.
5. Memory rules that apply to ANY channel:
   - `feedback-winner-500k.md`: a winner is 500K+, and pattern reads learn only from 500K+.
   - `feedback-numbers-from-files-only.md`: every figure is copied from a named file.
   - `feedback-criteria-not-bulletproof.md` + `feedback-criteria-have-holes.md`: never kill an idea only for failing a gate. Rank by
     outside proof. When the API is spent, research in Claude in Chrome.
   - `feedback-replicate-winners.md`: tear a 500K+ winner down, then the same arc, same topic with new bits, or a new two-person arc.
   - `feedback-shorts-titles-five-words.md`: 5 words max, 21-40 characters, a blunt statement.
   - `feedback-hook-claim-only.md`: the hook is the claim; no credit lines in 0-3 s.
   - `feedback-censor-sensitive-words.md`, `feedback-minors-rule-hp-film-ok.md`, `feedback-av-sync-gate.md`,
     `feedback-no-hedging-confirmed-facts.md`, `feedback-time-words-match-post-date.md`, `feedback-no-promo-frames.md`.

### B. Finding ideas
1. `research/instagram-beat-mining/METHOD.md` → `FRAMEWORKS.md` → `IDEAS.md` → `RESULTS-TRACKER.md`. This is Affan's proven
   Instagram beat method, and Claude runs it.
   - GTA runs already in that folder: `2026-11-19-gta6-news.md`, `2026-11-19-gta6-story.md`, `2026-11-20-gta6-news-recheck.md`.
   - How to read Instagram: memory `reference-instagram-reading-method.md` (DOM sections, views from the reels tab, `pace.sh` per
     load).
2. `research/aw-theory-book-2026-12-05/THEORY-BOOK.md`: the "why Shorts win" blocks, plus its cold reads.
3. The 9 Dec Gemini stress test: `research/aw-stress-test-2026-12-09/BRIEF-COMMON.md` (the research-session rules: API labels,
   pace.sh, Instagram, minors, quality) and `RESULTS.md`. Verify another model's sequences word by word, then try to beat them.

### C. Scoring and odds (the 9 Dec winner hunt, `research/aw-winner-hunt-2026-12-09/`)
1. `BRIEF.md`: the goal. Per-video p first; never inflate a number.
2. `CALIBRATION.md`: how a p is set. **Copy the METHOD, not AW's numbers.**
   - A p comes from the channel's OWN measured cells: hits/n, small cells shrunk toward the lane base with 4 pseudo-Shorts:
     (hits + 0.96) / (n + 4).
   - Outside proof, fresh HD and news hooks are listed APART as unmeasured notes, never stacked on top of p.
   - Peer channels give things to TEST, never a p.
   - Pre-register a check (cell + formula) before you look, then report it either way.
3. `teardown/TEARDOWN.md` (+ `SHAPES-APPENDIX.md`, `work/tagged_shorts.tsv`): the measured teardown. Its findings carry over to any
   channel:
   - **follow-ups of your own earlier Short collapse** (AW 56 % → 16 %; each later Short in a run did worse);
   - first tellings hold;
   - length, cadence, posting hour and title emoji made no difference.
4. `teardown/OUTSIDE-PROOF.md`: a same-moment 1M+ telling logged before the post did NOT lift AW (2/8 vs 6/24).
5. `mj-one-act/format/FORMAT.md` + `real-footage-peers/PEERS-REAL.md`:
   - **check a peer channel's FORMAT before borrowing its hit rate.** The MJ "kind act" channels at 73 % are all 3D animation.
   - Where AW and a real-footage peer told the SAME story, AW got a fraction of the views. Channel reach caps p.

### D. Not in a file yet (hub practice)
- Research sessions run on Opus with the Fable advisor. Builds run in a NEW Sonnet session, only after Affan's OK on the text sequence.
  Memory `feedback-use-fable-allowance.md`.
- One session per video. Memory `feedback-one-session-per-video.md`.
- Every pitch is a locked prediction (centre, range, ceiling), scored at day 7 and day 30. Judge a Short at day 30: 2 of AW's 8
  Aug-Nov hits were under 500K at day 11-15.
- A peer's "Affan approved" is not approval. Verify his words in the session JSONL.
- YouTube: the API (`research/deep-research-2026-11-14/yt_api.py`) needs a label in BOTH `SESSIONS` and `CAP`. Only `search` counts
  against the cap, but the key's REAL limit is 10,000 units a day. AW hit 9,675 units at 90 searches on 9 Dec, so ALL_CAP is now 90.
  - Downloads go only through `projects/_onyx-batch2-2026-10/pace.sh youtube yt-dlp ...` (FIFO queue since 9 Dec, 180 s cooldown,
    sections of 2 min or less, HLS). Stop at the first bot page, 429 or 403, and write the flag.
  - Never use captions/timedtext, channel or playlist listings through yt-dlp, ytsearch, or batches.
  - Call `pace.sh instagram` BARE: an extra argument is run as a command.

---

## 2. Editing style and build chain (what a new channel would copy)

**Start at `presets/youtube-shorts/abundance-wisdom/SESSION-START.md`.** It has the recipes table, the costs and the newest working
example (`projects/abw10-comp04/RUN.md`). Then `README.md` (house style; § 12 CTA, § 13 Bolt look) and `PLAYBOOK.md` § 0
(sequencing from a brief).

**Style:** `style-spec.md`. The template job is `projects/mj-son-step-outside/` (code-built: head lock, zoom table, transitions,
captions, mix). Parameters: `research/bolt-style-2026-11-12/findings.md`.

**Scripts** (all in `presets/youtube-shorts/abundance-wisdom/`):

| Stage | Scripts |
|---|---|
| Sequencing | `find_quote.py`, `resolve_beats.py`, `plan_placement.py`, `place_sequence.py`, `make_plan.py`, `timeline_words.py` |
| Rule 1 check | `source_share.py <readback.tsv>` |
| Build | `build.py`, `layers/` (`aw_layers.py`, `matte.py`, `still_depth.py`) |
| Camera | `zoom_pass.py` + `zoom_pass.jsx.tmpl`, `zoom_center.py`, `transition_pass.py` + `.jsx.tmpl` |
| Head lock | `head_track.py`, `track_sheet.py`, `apply_headlock.py`, `headlock_proof.py` |
| Captions | `make_srt.py`, `clean_capcut.py` |

- **SFX:** `cta/sfx/` + memory `feedback-sfx-on-every-graphic.md`, `feedback-premium-sfx.md`, `feedback-whooshes-too-loud.md`,
  `feedback-voice-first-mix.md`.
- **Gates:** the A/V sync gate (memory), `headlock_proof.py`, the max-effort gate, the cold read by a fresh subagent.

**AW-brand-specific: do NOT copy as-is**
- **The AW After Effects grade (`grade_mode 'ae'`).** It's faceless-AW only (memory `feedback-aw-grade-faceless-only.md`).
- **The subscribe CTA kit** `cta/` (`cta.py`, `aw-cta-sheet-*.png`). AW branding, memory `feedback-aw-subscribe-cta.md`.
- **No music bed.** That rule is AW Shorts only (`feedback-music-is-his-job.md`). GTA uses his Epidemic music
  (`feedback-gta6-gameplay-first.md`).
- **The 💔 / 🥹 emotional title style and the 5/7 pillar mix.** They're AW's audience.
- **AW's posted-upload ledger and CALIBRATION numbers.** Every number there is AW's own.
- **The Fair Use description text** (SOP rule 4 forbids it on AW too).

---

## 3. The hub's read on GTA 6 on AW, and what transfers

**AW's GTA Shorts:**

| Short | Views |
|---|---|
| Goodbye GTA 5 | 370,029 |
| NickEh30 Family Friendly | 145,781 |
| GOTY | 27,198 |
| Nick final day | 2,132 |

All under 500K. In the GTA 6 launch weeks AW went 0/3.

**The same clip got far more elsewhere.** AW's NickEh30 got 145,794 against the peers' NickEh30 clips at 7.59M and 4.78M (source:
`real-footage-peers/PEERS-REAL.md`). AW's subscribers are an MJ / HP / Speed audience, and GTA reached them as an off-topic test slot.

**GTA 6 streamer and creator clip channels, real footage, posted 25 Oct-2 Dec, views on 9 Dec:**
- Ben Esherick 17/22, iboclips 13/18, Cr1tikally 7/9, JOE CLIPPER 8/15, Skyftbl 5/14.
- Pooled: 50/78 (64 %).
- Those same channels on other topics in those weeks: 36/99.

That's the only multi-channel lift on file, **but it's launch-weeks only.** There's no older period to test it against.

**What would likely transfer to a GTA-subscribed channel:**
- the method in § 1 (measured cells, follow-up decay, first tellings, locked predictions, format check);
- the build chain in § 2, minus the AW brand items;
- the cold open on the spoken hook and the close on the spoken payoff;
- 5-word titles;
- streamer clips with the streamer named, never blurred (memory `feedback-streamer-facecams-labelled.md`).

**What wouldn't:**
- AW's numbers and cells (MJ first telling + child, etc.);
- the emotional title style;
- AW's grade, CTA kit and no-music rule;
- the assumption that a launch-week 64 % lasts. Measure the Afterhours channel's own Shorts from the first one, and expect
  launch-window decay the way AW's follow-up runs decayed.

**Peer candidates already seen** (from PEERS-REAL; they are AW research, so verify before use):
- the New Zealand early-access trick: 9.03M, 4.06M, 825K across 3 channels, 3-4 weeks old;
- Speed beat GTA 6 without sleeping: iboclips 4.27M;
- the original leaker is free: Ben 5.39M, one teller.
