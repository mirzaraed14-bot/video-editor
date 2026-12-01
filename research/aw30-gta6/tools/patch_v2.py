# One-off: align SOURCES.md and README.md with PITCH v2 (cold read applied).
import os
os.chdir(r"X:\Claude Projects\video-editor-client\video-editor\research\aw30-gta6")
p = 'SOURCES.md'; s = open(p, encoding='utf-8').read()
s = s.replace('# SOURCES: aw30-gta6 (30 Nov 2026)', "# SOURCES: aw30-gta6 (30 Nov 2026), for PITCH v2 (lead \"Michael's Actor Spotted His Boat 🥹\", below the bar)")
s = s.replace("## A. The pick's sources (\"Michael's Actor Found His BOAT 🥹\")", "## A. The lead's sources (PITCH v2 beat numbers)")
a = s.index('| Beat | What |'); b = s.index('**Pull plan')
new_table = """| v2 beat | What | ID / path | Status | Known quality | Window |
|---|---|---|---|---|---|
| 1, 4 | *Ned Luke Plays GTA 6* Ep 1 (20 Nov, 1:01:30, 770,630 views) and Ep 2 (21 Nov, 1:12:40, 122,738): at Jason's house Ned points at the boat: "Okay... that's NOT my boat" (per the Wasted Cinema description, which cites "episodes 1 and 2") | `m4IOrViTsAs`, `ipITiQkhpTQ` | TO PULL | unknown until pulled | unknown until pulled |
| 1 (locator only, never in the cut) | Wasted Cinema, "Michael from GTA 5 played GTA 6… \\"that's NOT my boat\\" 😭", 43 s, 22 Nov, 21,527 views | `eiGFUfLBPZU` | TO PULL (locator) | — | whole |
| 2 | GTA V mission "Father/Son": Michael's boat taken on a trailer | a 1080p60 mission capture | TO SOURCE | — | — |
| 3 | GTA VI Trailer 2 (Rockstar, May 2025): a white-and-blue boat on a trailer at the right edge of the yard shot | `projects/gta6-pc-release/broll/Grand Theft Auto VI Trailer 2.mp4` (copy `E:\\Bullshit Folder\\KIDS\\Grand Theft Auto VI Trailer 2.mp4`) | ON DISK | 1920x1080, 30 fps, 166.79 s, 2.43 Mb/s | enters at **~21.0 s**, still at the edge at 22.5 s (the last frame checked; the window's end is not found yet). Frames: `frames/t2_19-23s.jpg` (2 fps from 19 s), `frames/t2_sheet_01..06.jpg` (1 fps) |
| 3 (card) | Ned's reply to TGG's tweet about the boat: "I'm coming Jason…for my boat." (May 2025) | X post, URL not found yet | TO VERIFY on X; rebuild verbatim as a card | — | — |
| 5-6 | *Ned Luke Plays GTA 6* Ep 4 (27 Nov, 1:23:29, 57,241 views): he climbs aboard an old boat and sees a Los Santos map on its screen | `20GH3xjWuYY` | TO PULL | unknown until pulled (face-cam unknown) | unknown until pulled |
| 5 (locator only) | JamerJame, "Michael Finally Found His Boat In GTA 6", 26 s, posted 29 Nov 16:00 UTC, 482,047 views at ~12 h | `nvlVQNc6K0Q` | TO PULL (locator) | — | whole |
| bench (H3) | *The Final Mission: Finale* (17 Nov, 1:12:54, 486,714 views): "I'm pretty sure my career's already over" (per JamerJame); locator JamerJame `rlW4Mis70GA` (5,315,668) | `bLtAAoJ1YNc` | not needed for v2 | — | — |
| label art | Rockstar GTA V trailer (2011), Michael | `projects/gta5-farewell/sources/rockstar/QkkoHAzjnUs.mp4` | ON DISK | 1280x720, 29.97 fps, 84.2 s | to pick |

"""
s = s[:a] + new_table + s[b:]
s = s.replace("1. `rlW4Mis70GA` and `nvlVQNc6K0Q` in full (37 s and 26 s): locators only.\n2. The audio of `bLtAAoJ1YNc` and `20GH3xjWuYY`",
              "1. `eiGFUfLBPZU` and `nvlVQNc6K0Q` in full (43 s and 26 s): locators only.\n2. The audio of `m4IOrViTsAs`, `ipITiQkhpTQ` and `20GH3xjWuYY`")
s = s.replace("4. Then: transcribe and read around each line; contact sheets; LUFS + noise floor; anchor test against the Prince ABC panel; Ned's son's age on frame.",
              "4. Then: transcribe and read around each line; check whether the Ep 4 boat is the Ep 1/2 boat; contact sheets; LUFS + noise floor; anchor test against the Prince ABC panel; Ned's son's age on frame; geo-check from Pakistan.")
s = s.replace("| `npVDIxX5eyo` GTA 6's Jason Has Michael's Boat From GTA 5 | ByteTalkYT | 360,031 | 20 Nov | boat lore |",
              "| `npVDIxX5eyo` GTA 6's Jason Has Michael's Boat From GTA 5 | ByteTalkYT | 360,031 | 20 Nov | boat lore |\n| `59YG_UFDBL8` Michael Dasanta Boat In Gta 6 | TGamerz Editz | 471,676 | 20 Nov | boat lore |\n| `eiGFUfLBPZU` Michael from GTA 5 played GTA 6… \"that's NOT my boat\" 😭 | Wasted Cinema | 21,527 | 22 Nov | beat 1 locator (the denial) |")
s = s.replace("Comments read (`api/cm_*.json`): on `rlW4Mis70GA`, `nvlVQNc6K0Q`, `AoLf2xB4CMU`, `JBZwhHLfxgs`, `GkTUtOyTa_U` and `uhf4qRY5-00`; the key lines are quoted in PITCH § 3.",
              "Comment threads read (8, `api/cm_*.json`): `rlW4Mis70GA`, `nvlVQNc6K0Q`, `AoLf2xB4CMU`, `JBZwhHLfxgs`, `GkTUtOyTa_U`, `uhf4qRY5-00`, `eiGFUfLBPZU`, and the runner-up's `xkVqc7-6ZiQ`. Key lines are quoted in PITCH § 3. Boat-lore spread: of 50 results for s18 \"Ned Luke boat GTA 6\", 42 are under 100K.")
s = s.replace("- Dexerto: https://jamtest.dexerto.com/gta/gta-6-fans-discover-michael-connection-in-trailer-the-voice-actor-is-on-board-3193455\n", "")
s = s.replace("| 1 | **Ned Luke: career fear → finds \"my boat\" (PICK)** | 5.32M / 482K / boat lore 1.32M | fear → warm reversal | — |",
              "| 1 | **Ned Luke: \"that's NOT my boat\" → a week later he claims it (LEAD, below the bar, 110K)** | 482K / 21.5K / boat lore 1.32M | denial → reversal | below the bar; nothing heard |")
s = s.replace("| 28 | \"Michael will be the last person in LS\" alone (Part 2 of JamerJame) | 5.32M | bittersweet | Folded into the pick as the hook |",
              "| 28 | \"Michael will be the last person in LS\" / \"career's already over\" | 5.32M | bittersweet | Bench: a second topic next to the boat (cold read); no turn on its own |")
s = s.replace("## D. Searches run (YouTube Data API, label aw30-gta6, 23 of 25)", "## D. Searches run (YouTube Data API, label aw30-gta6, 23 of 25; 2 left for Pacific 29 Nov)")
open(p, 'w', encoding='utf-8').write(s)

r = open('README.md', encoding='utf-8').read()
a = r.index('## ▶ STATUS'); b = r.index('## Files')
r = r[:a] + """## ▶ STATUS: resume here
- **30 Nov ~11:00 PKT: PITCH v2 WRITTEN (cold read applied). Waiting on the Instagram/TikTok proof pass, then the advisor's final call, a narrow re-read, one line to the hub, and STOP for Affan's OK.**
- **Verdict: NO PICK at the 150K bar.**
- **Best below-bar lead:** "Michael's Actor Spotted His Boat 🥹", locked at 110K (30K-400K), P(≥ 150K) ≈ 33 %.
  - It is Ned Luke (GTA 5's Michael) in his own GTA 6 playthrough. First, at Jason's house: "Okay… that's NOT my boat". A week later (Ep 4) he climbs aboard an old boat, sees Los Santos on its screen, and claims it.
  - Full text: [PITCH.md](PITCH.md) (v1, with the 160K lock the cold read rejected, is in `PITCH.v1.md`). Sources, pull plan and kill log: [SOURCES.md](SOURCES.md).
- **Runner-up:** "They Called NickEh30 EVIL 💀", 70K, its risks named (PITCH § 6).
- **NOT max effort yet:** the full list is in PITCH, items 1-7. In short:
  - nothing heard or pulled (YouTube blocked, Ned's sources YouTube-only);
  - no frames, levels or anchor test on Ned's sources;
  - Ned's son is likely on frame, age unknown;
  - Instagram proof pending;
  - other tellings and voices not searched;
  - facts rest on secondary outlets;
  - the advisor's final call and the re-read are not done yet.
- **Next, after his OK (a NEW Sonnet session):** the pull plan in SOURCES § A. Locate the windows with the locator Shorts plus xcorr, pull only those windows, hear them, check frames, then re-lock. If the words don't hold by ear, the lead dies.

""" + r[b:]
r = r.replace("- `SOURCES.md`: per-beat sources, proof table, kill log (28 candidates), searches run.",
              "- `SOURCES.md`: per-beat sources, proof table, kill log (28 candidates), searches run.\n- `PITCH.v1.md`: the first version (160K lock; career→boat join), superseded after the cold read.\n- `IG-LOG.md`: the Instagram/TikTok proof pass (when it lands).")
open('README.md', 'w', encoding='utf-8').write(r)
print('ok')
