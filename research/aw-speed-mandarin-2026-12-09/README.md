# aw-speed-mandarin (9 Dec 2026): IShowSpeed Mandarin, Gemini stress test. Research only, nothing built.

## ▶ STATUS: resume here (9 Dec 06:35 shell clock, UTC+5)
- **Verdict: BEAT GEMINI. See `VERDICT.md`, first line.** No pick at the 500K bar: locked 85K, P(≥500K) ≈ 6 %.
  - Title: "Speed Refused Translation In Chinese 😤", ~39.2 s, 9 cuts, all from Speed's ORIGINAL streams.
  - 7 Dec Shanghai FWJVFJXMqPU: 0:53 the tower speech; 25:03-25:53, where Unc gets his phone out, Speed says 不用翻译 "No translating!", and Unc asks for "Ing-ge-li-shi".
  - 31 Mar 2025 Chengdu g4TDjwPRArg: 2:09:03.95 the translation glasses; 2:10:50.3 "it's working … Hi bro! I speak Chinese!".
  - Rule 1 by clip length: 77.1 % / 22.9 %. With the optional line it is 78.9 %, and the 2025 clips must then stay whole (80.4 % FAILS if they are trimmed) (`beats_FINAL.tsv`, `tools/share.py`).
- **Files:**
  - `VERIFY.md`: Gemini's cuts, one verdict each (1, 3, 6B CLOSE; 4 CLOSE but overstated; 5 PARAPHRASED/STITCHED; 2 and 6A NOT FOUND).
  - `HEARD.md`: every heard line with confidences and speakers.
  - `VARIANTS.md`: B pick, A runner-up, C Gemini-fixed. Its banner is superseded by VERDICT.
  - `CHECKS.md`: freshness and prior tellings.
  - `IG-LOG.md`: 33 searches.
  - `frames/minors/FINAL_*.jpg`: 1 fps on every final window.
  - `asr/beat/LEVELS_FINAL.tsv`: audio on the exact cut windows (`tools/levels_final.sh`).
- **Process:**
  - 30 API calls under the label, 9 of 25 searches.
  - YouTube pulls: queue 6 done, no flag written.
  - Two Sonnet cold reads (13 defects, then 7 + 1 on the final), all fixed.
  - The advisor, before committing and on the final.
- **Open (named in VERDICT):** no native-resolution minors pass; no Instagram proof for the twist.
- **Nothing built**, no Premiere, no export.
