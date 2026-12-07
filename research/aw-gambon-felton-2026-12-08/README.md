# aw-gambon-felton (8 Dec 2026): Michael Gambon × Tom Felton, "the Ferrari take": research + TEXT SEQUENCE only

## ▶ STATUS: resume here (rewritten at every milestone)
- **Stage (8 Dec ~01:55, machine clock):**
  - `SEQUENCE.md` is final text.
  - The Sonnet cold read is done ("ship after fixes"), and all 9 fixes are applied (list at the end of SEQUENCE.md).
  - Next: the second ASR pass on the single-pass rows (running), then the final advisor call, then the hand-off.
  - Nothing is built, and nothing is in Premiere.
- **Recommended cut:** his sheet's order, trimmed to **52.89 s**:
  - the hook "do you have any idea how much they pay me per day";
  - the setup, with its pause tightened under a Draco cover;
  - Radcliffe (GQ), handing to Felton's whisper "who am I playing again?" (a split edit at its out);
  - the tea break, "I went out and just apologised", the stare, the cigarette;
  - "dear boy... new Ferrari";
  - "just relax"; "next take, that's the one they used";
  - Gambon on Ross: "the greatest years of my acting life, really. They've been fantastic."
- **Runner-up:** the lean 41.11 s cut, without Radcliffe and the whisper.
- **Lock:** centre 140K, range 30K-1.1M, P(≥500K) 0.14 (judgment, anchored on the base rates).
- **Verified:**
  - Source A = `4Jbm-PimVL0` (HSC, about Apr 2026). B = GQ `J4TfbOV7pLE`. C = The Jonathan Ross Show `dDGyEsj4vls` (ITV S3E6, 22 Sep 2012).
  - Beat-7 quote: C 196.47-204.59.
  - Felton was 20 at HBP, not 17 (`FACTS.md`).
- **Open:**
  - **Instagram pass 2 is WAITING ON THE IG PROBE.** The hub probes at ~02:00. On its GO, run pass 2's 7 unrun searches (paced, read-only).
  - Nothing has been heard by ear (we work silent).
  - The real Gambon stills for rows 9-10 are a build-step source.
  - At the build, row 5 needs its split edit: picture out at A 26.69, audio out at 26.75, and row 6's picture in at A 178.32.
- **Advisor:** this session's .jsonl reads `"advisorModel":"claude-fable-5-2"`. The first call (~01:30) was to commit to his sheet, trimmed. The final call is next.

## Files
- `SEQUENCE.md`: **the deliverable**: both cuts, hooks and orders compared, defaults, gate statement, prediction.
- `SEQUENCE-words.txt`: every span exactly as `tools/words_span.py` printed it.
- `VARIANTS.md`: the beat bank before the advisor call.
- `TEARDOWN.md`: the winners of this story (1.76M Fabian, 1.2M dns, the whisper half at ~300K, sibling proof).
- `IG.md` and `IG2.md`: Instagram passes 1 and 2.
- `FACTS.md`: the G5 web check (Codex) and ages.
- `anchor/sheet_anchor.jpg`: the anchor test, top row Prince ×2 and Felton; bottom row Gambon, Radcliffe, and the press-conference SD (fail).
- `api/`: YouTube Data API reads (lane `aw-gambon`, 25 of 25 searches used).
- `dl/`: paced pulls (11 files).
- `asr/`: large-v3 word files.
- `frames/`: contact sheets.
- `tools/`: `pull.sh`, `ysearch.sh`, `asr_run.sh`, `asr_words.py`, `words_span.py`, `timeline.py`.
- `BRIEF.md` and `ref/`: the hub brief and his edit sheet.
