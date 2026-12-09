# mj-family lane (AW winner hunt, 9 Dec 2026)

## ▶ STATUS: resume here

**LANE CLOSED (9 Dec): the hub coded C3 a follow-up and benched it at ~20 %; C1 is benched at ~20-25 %.** This session moved on to the MJ ONE ACT hunt: `../mj-one-act/SHORTLIST-scenes.md` (scenes from his life). Everything below is the record.

**9 Dec evening:** the C3 verdict is written in `c3-gary-house/VERDICT.md`, at the hub's request (its message: "If Prince's lines hold and a second source video pays off... C3 goes to full phase 2").
- **The verdict: not a 70 % pick.** The cell p is 50 % (first telling + child) or 15 % (follow-up); my judgment, below the cell, is about 20 %.
- **Cold read:** done by a fresh Sonnet subagent. Its fixes are applied: cell-only scoring, the 17 Nov read corrected, rule 3 made conditional on beat 1's speaker, one in-sync picture per beat. The pre-fix copy is `work/VERDICT.c3.pre-coldread.md`.
- **Open:** a human listen, the music-removal test (a music bed sits under every ET and Lionsgate line), and beat 1's speaker.
- **C1 probes: done.** `Z_mIw_530sw` is 1080p, with the uploader's logo burned in; no child of his speaks about Janet's tribute. Details are in SHORTLIST.md, C1.

**Shortlist v3 is in `SHORTLIST.md`** (v2 is kept at `work/SHORTLIST.v2.md`). v1 and v2 went to the hub on 9 Dec; v3 is in the message sent after the cold read.

**Headline: nothing in this lane reaches 70 %.**
- C3: cell 50 % or 15 %; my judgment is about 20 %.
- C1: cell 10 % or 15 %; the hub's figure is about 20-25 %.
- C2, C4, C5 and C6 are benched.
- Lane-only batch: about 36-40 %.

- **Re-aim result:** kid-voice first tellings about the wider family or the death are dry beyond C3 ("Leads that failed" in SHORTLIST). The best unproven lead is Paris with her aunt La Toya (`xuaOG9Dxw_0` 1,288,265), but no spoken story has been found.
- **Ownership:** mj-kids' SHORTLIST hands the Gary house to this lane ("already their C3").
- **Not done for C3:** a human listen, the music-removal test, beat 1's speaker, and the 2 s face test render (see VERDICT.md § 2 and § 5). Prince at 159-172 s is confirmed by frames (gesturing, mouth moving), not by ear.
- **Rubric:** CALIBRATION.md (measured) + `../teardown/TEARDOWN.md`, both read 9 Dec.
- **API, label `aw-hunt-mj-family`, Pacific day 9 Dec:**
  - **15 of 16 searches used** (`s01`-`s07`, `k01`-`k08`; `s07` = HD copies of the VMA tribute). 1 is left today; the cap resets at Pacific midnight.
  - Free calls: 96 videos, 80 playlistItems, 29 commentThreads; 1,605 units in total. Counted from `research/deep-research-2026-11-14/yt_api_log.jsonl`.
- **Downloads (pace.sh, one at a time):** Lionsgate `_bIWKbh6C2g` 0:00-1:15 (done), then VMA `Z_mIw_530sw` 6:00-8:00 (the probe).
- **ASR:** large-v3 under gpu.lock, run 3 times, one job at a time: ET full, Extra 0-45 s, Lionsgate.
- **Instagram:** 3 paced loads in its own tab, now closed.

## Phase 2 checklist (per pick the hub names)

1. Re-read `SHORTLIST.md` for that candidate, `../BRIEF.md` and BRIEF-COMMON.
2. Instagram: Affan's signed-in Claude in Chrome, own tab, `pace.sh instagram` before every load, read-only. Search the moment and the held belief; copy the counts into `VERDICT.md`.
3. Find the sources and probe their resolution.
   - C3's ET file and Michael 2003 are already on disk.
   - Downloads go only through `pace.sh youtube`: one section of 2:00 or less, HLS only.
4. Transcribe under `gpu.lock`, one ASR job at a time (large-v3 for the final read). Hear and time every line.
5. Variants: at least two hook/payoff orders. For C3, compare Prince-framed against brothers-led. Run the advisor before committing.
6. Write `VERDICT.md`: the SOP rule 7 format plus the PITCH-CHECKLIST gate statement. Then the advisor on the final, then a cold read.

## Files

| Path | What |
|---|---|
| `SHORTLIST.md` | v3: 6 candidates with cell p and the notes shown apart, the C3 summary (full verdict in `c3-gary-house/`), the C1 probe results, leads that failed, kill log |
| `c3-gary-house/VERDICT.md` | C3, phase 2: the cell p, the evidence, the SOP rule 7 sequence with word times, variants, the gate statement, the locked prediction |
| `api/v05_gary.json`, `api/s07_vmahd.json`, `api/v_s07_vmahd.json` | 49 Gary uploads with views; the VMA HD search |
| `work/c3/`, `work/c1/` | large-v3 word files, contact sheets, face and speaker frames |
| `work/dl/` | Lionsgate `_bIWKbh6C2g` (full) and VMA `Z_mIw_530sw` 6:00-8:00 |
| `work/tools/` | `asr_run.sh`, `asr_words.py`, `pull.sh` (forked with this lane's labels) |
| `api/v03_cite.json`, `api/v04_kidfamily.json` | fresh 9 Dec counts: v1 IDs, and the re-aim leads |
| `api/s01`-`s06_*.json`, `api/k01`-`k08.json` (+ `v_*.json`) | the 14 searches, each `publishedAfter=2025-12-09`, Shorts, by views |
| `api/cm_*.json`, `api/cm100_*.json` | comment threads read for the held belief |
| `api/peers_videos.json` | 22 peer channels × 4 pages of uploads |
| `work/search_kids.py` | the re-aim searches (search + videos per query). Run from the repo root |
| `work/peers_refresh.py`, `work/peers_family.md`, `work/bank_family_scan.txt` | v1 peer refresh and BANK-mj family scan |
