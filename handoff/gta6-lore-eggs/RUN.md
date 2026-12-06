# RUN — gta6-lore-eggs (Affan Afterhours video 49, "Rockstar never forgot")

## ▶ STATUS: resume here (5 Dec ~02:40): REVIEW 1 REBUILD (v2) DONE, waiting for his review (step 7)
- THUMBNAIL (5 Dec, round 2 after his notes): r2 versions sent (bigger light-blue logo, black lettering, Topaz-enhanced clip, plain arrow); r2_v1 recommended. Build + record:
  `X:/Claude Projects/GTA 6/thumbnails/gta49-lore-eggs/README.md`; finals in `X:/Claude Projects/Exports/gta49-thumbnail/`.
- Title advice given in chat: "8 GTA 6 Easter Eggs With INSANE Lore" (not tested).
- His review (5 Dec): show the scooter bros clip; tighter pacing like previous videos; no sentimental opening, each egg its own music
  (UFO = creepy conspiracy beat); show the Mount Chiliad UFO clip; "identical people" cut abruptly; INVINCIBLE correction mark;
  "what the fuck are you doing in here" cut abruptly: censor the word instead. All seven handled; see DELIVERY.md.
- ABW11 sequence "GTA 49 - Rockstar Never Forgot v2" (id 0e4bc3bf-66f6-4bd5-ba26-09b54d7d3238), 483.9 s: V1/A1 241 (chain on all),
  S149 (bleeped word) A1 level 0, V6 86, A2 scoot + Lester holds, A3 SFX + bleep, A5 nine-piece bed. verify49: matches plan, 0 sync
  offsets, no sub-frame clips/overlaps. NOT SAVED, NOT EXPORTED. His active sequence + playhead unchanged.
- His v1 sequence: re-read after all writes into v2/premiere/his49_v1_after.tsv = identical to premiere/readback.tsv (492 rows).
  NEVER overwrite premiere/readback.tsv; never run the PARENT premiere/drive49.py readback.
- Shadow job v2/ (sources stay in this folder). Cut: v2/premiere/place_rows.json. Backup before v2 was created:
  v2/premiere/backup/ABW11_pre49v2_20261205-015446.prproj. Only downloads: broll/scooter2008, broll/chiliad (his yes).
- Review: graphics-qa 0 FAIL · 26 warn · 24 waived (v2/work/qa.log); frame scan; one Sonnet fresh-eyes pass (v2/hf-graphics/review/
  PACK.md, 22 sheets): 1 minor defect (CHT "2002" under the chip) fixed as CHT_v2.mov. Live file rule: paths49.scene_file.
- OPEN, in DELIVERY.md for him: corkboard source crops the "IDENTICAL PEOPLE" sheet; "ass" at 3:34.8 still cut not beeped; iFpsNick
  mark on the GTA III clip; spoiler tag over the back of a head (6:35-6:38, 6:51-6:52); placeholders; facts to check.
- NEXT (after his review): read HIS timeline diff first (copy readback49.js in v2/premiere, write to a new file), fix only what he
  names, append findings to presets/youtube/affan-afterhours/LESSONS.md (draft lessons: shared note video49-hub-row.md).
- v1 notes: work/RUN.v1_final.md, work/DELIVERY.v1.md.

## Facts
- Format: long-form 16:9 (auto-detected from the raw). Lane: premiere. Channel preset: `presets/youtube/affan-afterhours/` (+ `-facecam`).
- Finish surface: the live project is **ABW11** (checked read-only 19:33; videos 48/50 live there; EDITOR.md still says ABW10). His active sequence at that time: "Speed Bought Mom A House - raw cut" (not ours: never switch it).
- Research: `X:\Claude Projects\GTA 6\research\eggs-lore-2026-12-02\` (SCRIPT.md, READ-ALOUD.md, proof/, web-images/, frames/).
- Constraints: silent work; nothing on C:; no commits; Chrome read-only; no yt-dlp, no flag clearing; he exports himself; Sonnet helpers only.
- Note: the brief said `youtube.BLOCKED` is up; at 19:30 only dated `.cleared-` files exist (last cleared 12-04 17:57) and `instagram.BLOCKED` is up. No downloads either way.

## Steps
| # | step | state | produced / why skipped |
|---|---|---|---|
| 1 | intake | done | raw copy verified (size + first 1 MB) |
| 2 | rough cut | done (v2) | 241 pieces 483.9 s from his trimmed v1 timeline; retakes, dead air, one beeped swear |
| 3 | audio polish | done (v2) | clean voice in `raw/C1537_clean.mov`; chain on all 241 A1 clips (+7 dB, limiter -6) |
| 4 | colour grade | SKIPPED | Afterhours rule: no grade (the LED room is the look) |
| 5 | graphics | done (v2) | 86 clips on V6; gate 0 FAIL; one fresh-eyes pass, 1 minor fix (CHT_v2) |
| 6 | SFX | done (v2) | A3: v2/work/audio/full_sfx.wav (264 cues + beep) |
| - | music arc | done (v2) | A5: nine local Epidemic tracks, one per section, v2/work/audio/full_bed.wav |
| 7 | review | waiting on him | |
| 8 | export | SKIPPED | he exports himself |

## Request coverage (the brief)
cut with retakes out · cleaned voice (+ un-cleaned A/B) · face motion · graphics per SCRIPT cues (placeholders listed) · SFX · music arc · graphics-qa green · zero-defect review round · delivery note.
Review 1 (5 Dec): clip shown · tighter pacing (measured) · music per section · Chiliad UFO clip · "identical people" tail · correction mark · swear beeped. Open: corkboard sheet cropped in the only source picture.
