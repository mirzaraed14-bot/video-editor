# TUTORIALS LANE: progress log (aw-study-tutorials)

## ▶ STATUS: report written (11 Dec, 16:55). Answer: [TUTORIALS.md](TUTORIALS.md). Claim table: [CLAIMS.md](CLAIMS.md) / [CLAIMS.tsv](CLAIMS.tsv)
- **Read in full:** 14 interviews (6 from our own speech-to-text in `transcripts/*_1of10.ASR.txt`, 8 from published transcripts), Galloway's 2023 thread, 2 YouTube Help pages, 2 YouTube blog posts.
- **Not read:** Joel Huc x Bolt and Sherman x Hoyos (YouTube froze twice in Chrome, 16:20 and 16:32; tabs closed, no bot page). Pulls used 0 of 6, searches 6 of 6. The GPU and speech-to-text locks are released.
- **Our tests:** `tools/awtests.py` -> `work/awtests.txt`. **Their numbers:** `tools/saydo.py` -> `api/up_*.json`, `work/owners_window.txt`. **Claim table:** edit `tools/claims_rows.py`, run `python -I -X utf8 tools/build_claims.py` (it fails loudly on any quote that isn't in the transcript or runs to 15+ words).
- **Final advisor check done and all its fixes are in** (stay rate = subject effect, the child split, Bolt checked on descriptions, how-sure marks, time stamps). Quote check: 65 quotes, 0 bad. Week read 86 % at about 16:54 (84 % at the start, all lanes together). Message sent to the hub 16:56. Lane closed.

## Route found (why YouTube is barely needed)
- **TubeTalk (vidIQ)** publishes full .srt transcripts in its feed (`https://feeds.buzzsprout.com/271511.rss`, the `podcast:transcript` tag). 100 downloaded.
- **Creator Science** prints full timed transcripts on the episode page (Jenny Hoyos #167, Pat Flynn #275).
- **1of10 podcast** (`https://anchor.fm/s/110bc6964/podcast/rss`) has audio only: local speech-to-text (medium.en, gpu.lock).
- **Galloway's April 2023 thread** reads in full on threadreaderapp.com.
- YouTube transcript panel only for what exists nowhere else (Joel Huc x Mathis Bolt, Todd Sherman).

## Planned sources (the plan as first written; several feed dates in it are re-stamps, the true dates are in CLAIMS.tsv)
| # | Who | Where | Route |
|---|---|---|---|
| 1 | Mathis Bolt (Bolt Motivation) | Joel Huc, published 11 Jun 2026, FILMED July 2025 | YouTube transcript panel |
| 2 | Mathis Bolt | 1of10 podcast, 8 May 2026 | feed audio, local ASR |
| 3 | Joe (Sbiti) | TubeTalk, 4 Mar 2026 | published transcript |
| 4 | Deven Seenath | TubeTalk, 26 Jun 2026 | published transcript |
| 5 | Tim Chesney | 1of10, 1 May 2026 | feed audio, local ASR |
| 6 | John Scott | 1of10, 19 May 2026 | feed audio, local ASR |
| 7 | Daniel Bitton | 1of10, 11 May 2026 | feed audio, local ASR |
| 8 | Max Maher (Clean Girl) | 1of10, 9 Jul 2026 | feed audio, local ASR |
| 9 | Sprouht | 1of10, 4 Feb 2026 | feed audio, local ASR |
| 10 | Jenny Hoyos | Creator Science 2023 + TubeTalk 30 Sep 2026 | published transcripts |
| 11 | Dylan Jordan + Henry Belcaster | vidIQ, Dec 2023 | transcript on rosetta.to |
| 12 | Paddy Galloway | thread, 14 Apr 2023 | READ IN FULL |
| 13 | Rene Ritchie (YouTube) | 1of10, 3 Dec 2026 | feed audio, local ASR |
| 14 | Todd Sherman (YouTube) | Creator Insider | YouTube transcript panel |
| 15 | YouTube's own pages | Help centre + the 1 Oct 2026 change | pages |

## Method
1. Save every transcript to `transcripts/` with times. Claims come only from these files.
2. Sonnet readers extract claims with a short exact quote + time. A script checks that every quote exists in its transcript.
3. Proof: channel totals and the last 50 uploads through the API (hit rate and median of matured Shorts), so "proof" = what the channel does NOW, not what the guest says.
4. Test each claim on AW's 301 uploads, the 29-Short Studio table (RESULTS.md) and TEARDOWN.md, with n. "Can't be tested" is a valid answer.
5. Rank advice by proof x AW fit; list what AW's own numbers contradict.
