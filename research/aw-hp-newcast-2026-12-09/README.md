# aw-hp-newcast: an AW Short on the NEW HBO Harry Potter cast (research only), 9 Dec 2026

## ▶ STATUS: resume here
- **9 Dec ~21:15 PKT:** started. Rules read (SOP, PITCH-CHECKLIST, MAX-EFFORT-GATE, BRIEF-COMMON, CALIBRATION). HP background read.
- **API:** label `aw-hp-newcast`, 20 searches, usable only from 13:00 PKT 10 Dec. Until then: browser YouTube (Chrome, own tab, one `pace.sh youtube` slot per load) + WebSearch.
- **p = 15 %** (AW HP lane value, CALIBRATION.md). Hype, premiere and outside proof are notes, never added.
- **9 Dec ~21:55 PKT:** `SHORTLIST.md` drafted (not yet sent to the hub). #1 = C1, the new trio on the original cast's advice
  ("be nice to the crew", from Radcliffe's letter) joined to Radcliffe's "truly in the business of not giving Dominic advice" (AP,
  Nov 2026, `jo9Pcia-YuQ`). #2 = C4 (Frost + Coltrane), by elimination; C2 (McTeer's Maggie Smith blouse) is OPEN pending a pull of `b7SHSyB5FIg`.
- **Measured so far:** ET reel `Dgs-TFyJbVR` 4.4m IG views; ET Short `F10Zl6Gp3gc` 501K at 18 h; trailer 36m IG in a day.
  Fabian holds the same pair (Radcliffe to new Harry, 720,778, 19 Nov). Detail: `CANDIDATES.md`, `web/FABIAN-14D.md`.
- **In flight (22:01):** the bare slot was spent at 21:57 on the McTeer title search (`yt/LOADS.log`). Pull 1 queued with
  `tools/pull.sh` (HLS, sections <= 2:00): `F10Zl6Gp3gc` 0:00-2:00. Then, one at a time: `b7SHSyB5FIg` 0:00-2:00 (C2 check),
  `jo9Pcia-YuQ` 0:00-2:00 (C1 source B). `Zm-uhRPFYF0` (C1 payoff) needs its timestamp first. ASR: `tools/asr_run.sh`
  (medium.en under gpu.lock).
- **Advisor (22:00):** hold the hub message until `F10Zl6Gp3gc` is heard; C2 is OPEN, not failed; C4 is #2 by elimination only;
  truth-check the order of dates in C1 before any sequence.
- **22:12 PKT, C1 source A HEARD + PROBED** (`asr/F10Zl6Gp3gc.wav.lines.txt`): Dominic, 6.46-21.09 s: "Daniel Radcliffe sent me
  a letter when I was first cast ... he just sort of said to have fun and enjoy it and make friends and be nice to the crew because
  they're people that you'll spend so much of your life with." 1080x1920, 29.97 fps, 2.57 Mb/s; -18.3 LUFS, floor -42 dB.
  PROBLEM: ET's captions + logo + photo inserts burned in (`proof/sheet_*.jpg`). A clean upload is still wanted.
- **22:18 PKT:** shortlist sent to the hub ("NOT max effort yet": B and C unheard). Pull 2 queued: `jo9Pcia-YuQ` 0:00-2:00.
  Then `b7SHSyB5FIg` (C2), then the `Zm-uhRPFYF0` timestamp.
- **22:31 PKT, C1 source B HEARD + PROBED:** AP's own upload, 1920x1080; -29.1 LUFS (needs about +12 dB); lines in SHORTLIST.md.
- **22:33 advisor:** A's burn-ins are the blocking ruling; uPG3VFH0JD0 is probably beat B again; don't gate on C; drop "one thing" and
  "his letter said"; keep B 10.14-15.38 and the ET question in every order. Hub told (2nd message, 22:35).
- **22:38 `VERDICT.md` DRAFT written** (O1: AP refusal + reason → ET question → Dominic; 30.39 s; title "Daniel Radcliffe Predicted
  This"). Opens with "NOT max effort yet" and the source-A ruling.
- **22:39-22:58:** `uPG3VFH0JD0` = Yahoo's re-cut of B (not a source). YouTube search 22:49: no clean ET long-form. Sonnet cold read
  22:41 (9 defects, all fixed). Final advisor (3 blocking, all fixed): cut 3 = ET window y0-1000 (the photo card starts at
  y1016), the crew advice is UNDATED, no "in public / every interview". Title "What Radcliffe Told New Harry"; 3 cuts, 25.70 s.
- **22:58 VERDICT.md is the hand-off version** (two choices for Affan up front: order, and ET's burn-ins). Delta cold read:
  0 blocking, 4 minor, fixed. Hub ruling (about 22:56) answered in VERDICT (its premise wording not used: it places the advice in the
  letter). **22:58 hub messaged** (that message gave the advisor and delta read as 22:58 and 23:08: wrong clock, corrected in the next one). Waiting on Affan's OK; no build.
- **About 23:00, hub rulings:** Option 1; the ET crop is OK on conditions. These are now in VERDICT § Hub rulings, with the frame proof
  `tools/window_proof.py`: the card is never above y1012 across 417 frames, and the logo box is x896-987, y170-263.
- **FOUND:** ET's edit cuts to Arabella and Alastair listening at ET 12.71-14.37, so "Dominic on camera for every word" was wrong.
  Hub ruling: KEEP them (the source's own silent cutaway); the condition is amended in VERDICT. The out-point is now 21.08 (Arabella from 21.081); the runtime is 25.68 s.
- **C2 McTeer `b7SHSyB5FIg`:**
  - 0:00-2:00 was heard: no blouse line, and the picture is a soft three-shot at 868 kb/s.
  - Hub ruling at about 23:12: C2 is dead on rule 3; C4 stays #2, as weak.
  - The 2:00-4:00 pull is still queued (a pace.sh is never killed). It will not be transcribed.
- **Hub ruling at about 23:12: hub hunts are stopped. C1 is with Affan.**

## ✅ 10 Dec 14:51-15:00 PKT: API checks DONE (5 of 20 searches, `api/`). No collision.
- **Fabian since 15:59 on 9 Dec:** clean (7 uploads, none on the new Harry), but he posts Radcliffe almost daily.
- **No join of the two halves found.** Yahoo's B re-cut is at 1,671,969 and ET's A at 965,109: the opening is the most seen half.
- VERDICT G4, Proof, Risks and a note under Biggest failure are updated. The hub has been sent one line.
- **Nothing else open for research.** C1's raw cut is in ABW11 (hub), waiting for Affan.

## (done) the API checks at 13:00 PKT on 10 Dec
- **Who triggers it:** this session cannot wake itself, so the hub or Affan sends a message after 13:00.
- **The checks** (label `aw-hp-newcast`, ≤ 20 searches; never print the key):
  1. Fabian's uploads since 15:59 on 9 Dec: any Radcliffe → new Harry, or crew line?
  2. The freshness of the join: a search for "Radcliffe Dominic advice crew" and "new Harry Radcliffe letter" this week, with view counts. Do ET's Short `F10Zl6Gp3gc` and Yahoo's `uPG3VFH0JD0` now have new re-cuts carrying both halves?
- **Then:** add the results to VERDICT (G4 and Risks) and send the hub one line.
- **Open (10 Dec):** C's timestamp in `Zm-uhRPFYF0` (upgrade ending); API from 13:00 PKT (Fabian since 15:59, join freshness with
  views); C2 `b7SHSyB5FIg` for the #2 rank. Tabs closed.

## Files
- `web/`: news-search notes.
- `yt/LOADS.log`: every browser YouTube load (time PKT | URL | what was read).
- `ig/LOADS.log`: every Instagram load.
- `src/`: downloads (pace.sh only). `proof/`: frames, probes, audio levels.
