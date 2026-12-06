# ON-DISK: competitor material already on disk (5 Dec 2026)

Read-only inventory by a mechanical worker. Every duration, size, resolution and fps below is an `ffprobe` read of the file; every channel, title, view count and sub count is copied from a named file (API JSON, `sources.tsv`, or a text line). No network, no playback. Nothing was deleted or moved.

Tables (all in `research/aw-theory-book-2026-12-05/tables/`):
- `ondisk_competitor_videos.tsv`: one row per video file (1124 rows; columns include ffprobe fields, id, API channel/title, sheet and transcript paths).
- `ondisk_competitor_sheets.tsv`: 305 frame sheets / stills of competitor videos.
- `ondisk_own_finals.tsv`: AW-side final files (`projects/*/outputs/*.final.mp4` and `X:\Claude Projects\Exports\`).
- `peer_channels_seen.tsv`: 1284 channel ids; `peer_handles_without_id.tsv`: 1398 @handles with no matched channel id.

## 0. Scope and counts
Searched: all video files (`mp4 webm mkv mov`) under `research/` plus, under `projects/`, every `reference/`, `ref/`, `refs/`, `research/`, `ig/`, `seqref/` folder and `overlays/mmc`. Total probed: **1124** files.

| kind (my classification by path, see rules below) | files |
|---|---|
| competitor_ref: other channels' Shorts / long-form pulled as a style or format reference (Bolt, Cleo Abram, Wendy, Zack D., Music Media, doc channels (effects-catalog)) | 42 |
| prospect_or_client_ref: Onyx prospects' permitted Shorts and Scott Clary research clips (not AW-lane competitors) | 86 |
| source_footage: third-party footage downloaded to build AW Shorts or research a pick (interviews, premieres, other fan/clip channels) | 536 |
| own_build: our own demos, proofs, renders, IG builds, Scott client job files (not competitor material) | 460 |

Rules used for `kind` (path-based, so a few edge cases may sit in the wrong bucket): own_build = path contains `/demos/ /proof/ scratch_ /finish_ /renders/ /review1/ kit-demo /seqref/ _onyx-organic`, or a project `ig/` folder, or a Scott client job outside its `research/` and `ref/` folders; competitor_ref = `aw-style-upgrade/refs`, `bolt-story raw`, `projects/*/research/bolt`, `overlays/mmc`, `instagram-beat-mining`, `deep-research ig-*/src|dl|asr`, `effects-catalog/src`, `aw-speed-pick/ig`; prospect_or_client_ref = any `reference/` or `ref/` folder and Scott `research/`; the rest = source_footage.

**Caveats found while probing**
- 52 files have NO video stream (audio-only downloads saved as `.mp4`/`.webm`/`.mkv`), e.g. all 9 files in `research/bolt-story-2026-11-12/raw/` (`research/bolt-story-2026-11-12/STORY-FRAMEWORK.md:9`: "9 Shorts downloaded as audio only"), plus Onyx episode downloads. They are marked `has_video_stream=False` in the TSV.
- The long-form refs in `research/aw-style-upgrade-2026-12-05/refs/yt/` are only the first 2:00 of each video (`tools/pull_refs.sh:3-4`: "section 0:00-2:00").
- MrWood `mqb95FWRD5o` was NOT pulled (`research/aw-style-upgrade-2026-12-05/REFS.md:157`: "YouTube showed a bot page at 15:18:11 ... wrote `youtube.BLOCKED`").

## 1. Competitor reference videos on disk, grouped by channel (kind = competitor_ref)

| channel (as written in API/sources file) | files | with video stream | audio-only |
|---|---|---|---|
| BoltMotivation | 19 | 10 | 9 |
| MagnatesMedia | 3 | 3 | 0 |
| Music Media | 3 | 3 | 0 |
| Cleo Abram | 2 | 2 | 0 |
| Johnny Harris | 2 | 2 | 0 |
| (channel not recorded in any file I read) IG reel pulled for Speed pick | 1 | 1 | 0 |
| (channel not recorded in any file I read) Music Media (mmc) clips used as overlays/raw | 1 | 1 | 0 |
| Coffeezilla | 1 | 1 | 0 |
| ColdFusion | 1 | 1 | 0 |
| Dodford | 1 | 1 | 0 |
| JxmyHighroller | 1 | 1 | 0 |
| LEMMiNO | 1 | 1 | 0 |
| Moon | 1 | 1 | 0 |
| Patrick Cc: | 1 | 1 | 0 |
| Secret Base (Jon Bois) | 1 | 1 | 0 |
| SunnyV2 | 1 | 1 | 0 |
| Wholesome Wendy | 1 | 1 | 0 |
| Zack D. Films | 1 | 1 | 0 |

### BoltMotivation

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `projects/bieber-walked-off-stage/research/bolt/3ESXVGflnmk.mp4` | 3ESXVGflnmk | 57.42 | 26.0 MB | 1080x1920@60.0 | He Didn't Know His Bus Was On Fire…😱🔥 | 10577590 | `research/bolt-style-2026-11-12/3ESXVGflnmk_caps.jpg`; `research/bolt-style-2026-11-12/3ESXVGflnmk_cuts.jpg`; `research/bolt-style-2026-11-12/3ESXVGflnmk_motion.png` (+1) | none found |
| `projects/bieber-walked-off-stage/research/bolt/BZ-IBPeR2BA.mp4` | BZ-IBPeR2BA | 53.37 | 27.8 MB | 1080x1920@60.0 | Someone Broke In And Cleaned His Apartment…😳🚨 | 1263839 | `research/bolt-style-2026-11-12/BZ-IBPeR2BA_caps.jpg`; `research/bolt-style-2026-11-12/BZ-IBPeR2BA_cuts.jpg`; `research/bolt-style-2026-11-12/BZ-IBPeR2BA_motion.png` (+1) | none found |
| `projects/bieber-walked-off-stage/research/bolt/LvmhfahxDnY.mp4` | LvmhfahxDnY | 39.95 | 24.5 MB | 1080x1920@60.0 | She Fainted During Her Routine…😱💔 | 10031372 | `research/bolt-style-2026-11-12/LvmhfahxDnY_caps.jpg`; `research/bolt-style-2026-11-12/LvmhfahxDnY_cuts.jpg`; `research/bolt-style-2026-11-12/LvmhfahxDnY_motion.png` (+1) | none found |
| `projects/bieber-walked-off-stage/research/bolt/S1C7KVnzfDg.mp4` | S1C7KVnzfDg | 56.62 | 39.4 MB | 1080x1920@60.0 | They Banned Skateboarding And It Got Out Of Hand…😳🚫 | 9733791 | `research/bolt-style-2026-11-12/S1C7KVnzfDg_caps.jpg`; `research/bolt-style-2026-11-12/S1C7KVnzfDg_cuts.jpg`; `research/bolt-style-2026-11-12/S1C7KVnzfDg_motion.png` (+1) | none found |
| `projects/bieber-walked-off-stage/research/bolt/UcpSXSGBtjc.mp4` | UcpSXSGBtjc | 52.58 | 36.6 MB | 1080x1920@60.0 | He Tried To Walk Around The Earth…😳🌍 | 18914510 | `research/bolt-style-2026-11-12/UcpSXSGBtjc_caps.jpg`; `research/bolt-style-2026-11-12/UcpSXSGBtjc_cuts.jpg`; `research/bolt-style-2026-11-12/UcpSXSGBtjc_motion.png` (+1) | none found |
| `projects/bieber-walked-off-stage/research/bolt/zWe7WSLQ3dQ.mp4` | zWe7WSLQ3dQ | 31.98 | 15.1 MB | 1080x1920@60.0 | His Son Would Only Drink From ONE Cup…🥹🥤 | 3625990 | `research/bolt-style-2026-11-12/zWe7WSLQ3dQ_caps.jpg`; `research/bolt-style-2026-11-12/zWe7WSLQ3dQ_cuts.jpg`; `research/bolt-style-2026-11-12/zWe7WSLQ3dQ_motion.png` (+1) | none found |
| `research/aw-style-upgrade-2026-12-05/refs/yt/1E_vrFOxHYc.mkv` | 1E_vrFOxHYc | 43.02 | 30.5 MB | 1080x1920@60.0 | They Told Him Not To Shoot…😱⚽️ | 12101896 | `research/aw-style-upgrade-2026-12-05/refs/sheets/bolt_shoot/s00.jpg`; `research/aw-style-upgrade-2026-12-05/refs/sheets/bolt_shoot/s15.jpg`; `research/aw-style-upgrade-2026-12-05/refs/sheets/bolt_shoot/s30.jpg` | none found |
| `research/aw-style-upgrade-2026-12-05/refs/yt/Jto9GJpXdHM.mkv` | Jto9GJpXdHM | 54.02 | 39.0 MB | 1080x1920@60.0 | He Tried To Ride The Most Dangerous Bull…😱⚠️ | 19870412 | `research/aw-style-upgrade-2026-12-05/refs/sheets/bolt_bull/s00.jpg`; `research/aw-style-upgrade-2026-12-05/refs/sheets/bolt_bull/s15.jpg`; `research/aw-style-upgrade-2026-12-05/refs/sheets/bolt_bull/s30.jpg` (+1) | none found |
| `research/aw-style-upgrade-2026-12-05/refs/yt/Pfxp6mysc90.mkv` | Pfxp6mysc90 | 51.01 | 38.0 MB | 1080x1920@60.0 | Can You Beat The Fastest Mascot?😳🥶 | 21947428 | none found | none found |
| `research/aw-style-upgrade-2026-12-05/refs/yt/SRcoamQv-dE.mkv` | SRcoamQv-dE | 48.75 | 32.9 MB | 1080x1920@60.0 | The Day Angry Grandpa Stopped Being Angry…🥹❤️ | 7280630 | `research/bolt-style-2026-11-12/chrome/SRcoamQv-dE_grandpa_grid.png` | none found |
| `research/bolt-story-2026-11-12/raw/3ESXVGflnmk.mp4` | 3ESXVGflnmk | 57.47 | 0.9 MB | no video stream | He Didn't Know His Bus Was On Fire…😱🔥 | 10577590 | `research/bolt-style-2026-11-12/3ESXVGflnmk_caps.jpg`; `research/bolt-style-2026-11-12/3ESXVGflnmk_cuts.jpg`; `research/bolt-style-2026-11-12/3ESXVGflnmk_motion.png` (+1) | `research/bolt-story-2026-11-12/transcripts.txt:1`; `research/bolt-story-2026-11-12/transcript/words.json` |
| `research/bolt-story-2026-11-12/raw/LvmhfahxDnY.mp4` | LvmhfahxDnY | 40.01 | 0.6 MB | no video stream | She Fainted During Her Routine…😱💔 | 10031372 | `research/bolt-style-2026-11-12/LvmhfahxDnY_caps.jpg`; `research/bolt-style-2026-11-12/LvmhfahxDnY_cuts.jpg`; `research/bolt-style-2026-11-12/LvmhfahxDnY_motion.png` (+1) | `research/bolt-story-2026-11-12/transcripts.txt:26`; `research/bolt-story-2026-11-12/transcript/words.json` |
| `research/bolt-story-2026-11-12/raw/M1KVD2YaSBs.mp4` | M1KVD2YaSBs | 51.66 | 0.8 MB | no video stream | MrBeast Thought He Broke The Rules…😳🧠 | 195169 | none found | `research/bolt-story-2026-11-12/transcripts.txt:34`; `research/bolt-story-2026-11-12/transcript/words.json` |
| `research/bolt-story-2026-11-12/raw/S1C7KVnzfDg.mp4` | S1C7KVnzfDg | 56.68 | 0.9 MB | no video stream | They Banned Skateboarding And It Got Out Of Hand…😳🚫 | 9733791 | `research/bolt-style-2026-11-12/S1C7KVnzfDg_caps.jpg`; `research/bolt-style-2026-11-12/S1C7KVnzfDg_cuts.jpg`; `research/bolt-style-2026-11-12/S1C7KVnzfDg_motion.png` (+1) | `research/bolt-story-2026-11-12/transcripts.txt:54`; `research/bolt-story-2026-11-12/transcript/words.json` |
| `research/bolt-story-2026-11-12/raw/UcpSXSGBtjc.mp4` | UcpSXSGBtjc | 52.64 | 0.9 MB | no video stream | He Tried To Walk Around The Earth…😳🌍 | 18914510 | `research/bolt-style-2026-11-12/UcpSXSGBtjc_caps.jpg`; `research/bolt-style-2026-11-12/UcpSXSGBtjc_cuts.jpg`; `research/bolt-style-2026-11-12/UcpSXSGBtjc_motion.png` (+1) | `research/bolt-story-2026-11-12/transcripts.txt:64`; `research/bolt-story-2026-11-12/transcript/words.json` |
| `research/bolt-story-2026-11-12/raw/W3q6bLmMzIU.mp4` | W3q6bLmMzIU | 50.16 | 0.8 MB | no video stream | NFL Legend Tricks College Team…😳🏈 | 10283842 | none found | `research/bolt-story-2026-11-12/transcripts.txt:74`; `research/bolt-story-2026-11-12/transcript/words.json` |
| `research/bolt-story-2026-11-12/raw/dUwFqyprBH8.mp4` | dUwFqyprBH8 | 54.33 | 0.9 MB | no video stream | He Wouldn't Call Him Muhammad Ali…😳🥊 | 2695604 | none found | `research/bolt-story-2026-11-12/transcripts.txt:97`; `research/bolt-story-2026-11-12/transcript/words.json` |
| `research/bolt-story-2026-11-12/raw/u8kPemmGmHU.mp4` | u8kPemmGmHU | 56.61 | 0.9 MB | no video stream | He Made A Crazy Bet With IShowSpeed…😳🏁 | 507268 | none found | `research/bolt-story-2026-11-12/transcripts.txt:116`; `research/bolt-story-2026-11-12/transcript/words.json` |
| `research/bolt-story-2026-11-12/raw/zB78g8GajN0.mp4` | zB78g8GajN0 | 47.37 | 0.8 MB | no video stream | Ronaldo Played Football In Disguise…😳⚽ | 367057 | none found | `research/bolt-story-2026-11-12/transcripts.txt:132`; `research/bolt-story-2026-11-12/transcript/words.json` |

### MagnatesMedia

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/aw-style-upgrade-2026-12-05/refs/yt/A1zK48vHp3k.mkv` | A1zK48vHp3k | 31.51 | 7.8 MB | 1080x1920@30.0 | Funny Pricing Tactic 💸 | 2030029 | none found | none found |
| `research/aw-style-upgrade-2026-12-05/refs/yt/fNh_GyRbJDA.mkv` | fNh_GyRbJDA | 120.03 | 31.6 MB | 1920x1080@30.0 | Rockefeller: The World’s First Billionaire | 7807727 | `research/aw-style-upgrade-2026-12-05/refs/sheets/magnates_rock/sheet_00.jpg`; `research/aw-style-upgrade-2026-12-05/refs/sheets/magnates_rock/sheet_01.jpg`; `research/thumbs/popular/fNh_GyRbJDA.jpg` (+1) | none found |
| `research/effects-catalog/src/mm.mp4` | QpNJcAEI-Ts | 600.03 | 168.4 MB | 1920x1080@30.0 | The Nazi Brothers Who Started Rival Shoe Companies |  | none found | none found |

### Music Media

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `projects/gta6-reviews-compilation/overlays/mmc/mmc_-V7fzWgu3Fg.mp4` | -V7fzWgu3Fg | 57.45 | 13.4 MB | 1080x1920@23.98 | 🥹❤️ Goodbye GTA 5... | 1290577 | none found | none found |
| `projects/gta6-reviews-compilation/overlays/mmc/mmc_iLVjl8TT74Y.mp4` | iLVjl8TT74Y | 23.75 | 16.6 MB | 1080x1920@60.0 | 😮🎮 this is why GTA 6 took 13 years | 199119 | none found | none found |
| `projects/gta6-reviews-compilation/overlays/mmc/mmc_vcWryhX1sI0.mp4` | vcWryhX1sI0 | 14.47 | 5.1 MB | 1080x1440@24.0 | 🥹🔥 GTA 6 was made for our generation | 140044 | none found | none found |

### Cleo Abram

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/aw-style-upgrade-2026-12-05/refs/yt/kCD532ylVGc.mkv` | kCD532ylVGc | 52.04 | 16.4 MB | 1080x1920@24.0 | They Found Something In King Tut’s Tomb | 4353582 | none found | none found |
| `research/aw-style-upgrade-2026-12-05/refs/yt/nD-hGu_-raE.mkv` | nD-hGu_-raE | 56.06 | 15.5 MB | 1080x1920@23.98 | The Science Behind My Dog’s Food | 9985345 | none found | none found |

### Johnny Harris

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/aw-style-upgrade-2026-12-05/refs/yt/_FsJJGlT4uo.mkv` | _FsJJGlT4uo | 113.71 | 25.3 MB | 1080x1920@23.98 | How a nuclear bomb really works | 8541383 | none found | none found |
| `research/effects-catalog/src/jh.mp4` | -DDbYSg0Alw | 600.06 | 167.5 MB | 1920x1080@23.98 | The REAL reason the US can't beat Iran |  | none found | none found |

### (channel not recorded in any file I read) IG reel pulled for Speed pick

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/aw-speed-pick-2026-11-13/ig/dad-bday-video/DFFxlQKOd3n.mp4` | DFFxlQKOd3n | 49.2 | 6.3 MB | 1080x1920@29.27 |  |  | `research/aw-speed-pick-2026-11-13/ig/posts/DFFxlQKOd3n/NA_DFFxlQKOd3n.jpg`; `projects/speed-kicked-out-three-peat/assets/photos/ig/dad+speed~12-14_braces-smile-selfie_FRAME-dad-bday-video-2025_DFFxlQKOd3n_t16.9.png`; `projects/speed-kicked-out-three-peat/assets/photos/ig/dad+speed~12-14_bw-selfie_FRAME-dad-bday-video-2025_DFFxlQKOd3n_t20.2.png` (+1) | none found |

### (channel not recorded in any file I read) Music Media (mmc) clips used as overlays/raw

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `projects/travis-ch1-reactions/raw/mmc1/mmc1.mp4` |  | 13.19 | 6.1 MB | 1080x1920@23.91 |  |  | none found | none found |

### Coffeezilla

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/effects-catalog/src/cz.mp4` | OBJZw3bF0dg | 600.07 | 157.2 MB | 1920x1080@29.97 | UFC Fighter Accidentally Exposes a Huge Scam |  | none found | none found |

### ColdFusion

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/aw-style-upgrade-2026-12-05/refs/yt/PptRrzYY61w.mkv` | PptRrzYY61w | 120.05 | 28.3 MB | 1920x1080@29.97 | The NVIDIA Scandal Goes Deeper than You Think | 2931018 | `research/aw-style-upgrade-2026-12-05/refs/sheets/coldfusion/sheet_00.jpg`; `research/aw-style-upgrade-2026-12-05/refs/sheets/coldfusion/sheet_01.jpg` | none found |

### Dodford

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/effects-catalog/src/df.mp4` | K0HmeeENJcU | 600.04 | 178.5 MB | 1920x1080@25.0 | Jack Black Doesn't Fit In |  | none found | none found |

### JxmyHighroller

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/effects-catalog/src/jx.mp4` | O7IKUtbkJ6k | 600.06 | 188.1 MB | 1920x1080@23.98 | This Comeback Should Have Been Impossible |  | none found | none found |

### LEMMiNO

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/effects-catalog/src/lm.mp4` | CbUjuwhQPKs | 600.02 | 85.4 MB | 1920x1080@60.0 | The Search For D. B. Cooper |  | none found | none found |

### Moon

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/aw-style-upgrade-2026-12-05/refs/yt/0fC1uf1vYuA.mkv` | 0fC1uf1vYuA | 120.02 | 56.9 MB | 1920x1080@60.0 | Why Dying Civilisations Always Turn To Degeneracy | 3066448 | none found | none found |

### Patrick Cc:

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/effects-catalog/src/pc.mp4` | TtVrydVPcf8 | 600.03 | 151.5 MB | 1920x1080@30.0 | 50 Cent Was Right About Floyd Mayweather |  | none found | none found |

### Secret Base (Jon Bois)

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/effects-catalog/src/sb.mp4` | alcVZZuj_WE | 600.03 | 233.9 MB | 1920x1080@59.94 | Section 1: A short film from Dorktown |  | none found | none found |

### SunnyV2

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/aw-style-upgrade-2026-12-05/refs/yt/fwUnwrITse4.mkv` | fwUnwrITse4 | 120.02 | 45.0 MB | 1920x1080@60.0 | He Went On Joe Rogan... Then Killed Someone 38 Days Later | 9105949 | none found | none found |

### Wholesome Wendy

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/aw-style-upgrade-2026-12-05/refs/yt/Wn5wh7kz4AA.mkv` | Wn5wh7kz4AA | 42.52 | 31.4 MB | 1080x1920@60.0 | Ryan Reynolds Made His Year 🥹 | 3342421 | none found | none found |

### Zack D. Films

| file | id | duration s | size | format | title (API) | views as written (API) | frame sheets | transcript |
|---|---|---|---|---|---|---|---|---|
| `research/aw-style-upgrade-2026-12-05/refs/yt/XlN1Ms4T6NU.mkv` | XlN1Ms4T6NU | 30.77 | 11.3 MB | 1080x1920@29.97 | The Stray Bullet That Changed Direction 😰 | 30726719 | none found | none found |

## 2. Other channels' clips sitting in AW build/research folders (kind = source_footage), by channel
These were downloaded as footage for an AW Short or to test a pick; several are peer/clip-channel Shorts (e.g. Scene Arc, deagzzzshorts, SpeedShor7s). Listed by channel with count; paths are in the TSV.

| channel | files | folders (first 2 path parts) |
|---|---|---|
| (no channel found in any file read) | 367 | `projects/_onyx-doublecoverage-2026-11`, `projects/cbum-last-show`, `projects/goodnight-same-behavior`, `projects/lebatard-stuffing-draft` ... |
| IShowSpeed | 9 | `research/aw-gta6-story-2026-11-19`, `research/aw-speed-2026-11-17`, `research/aw-speed-pick-2026-11-13` |
| Harry Potter and the Cursed Child | 9 | `research/aw-hp-angle-2026-12-04`, `research/deep-research-2026-11-14` |
| NovaraKasem | 9 | `research/onyx-samples-1204` |
| Josh Horowitz | 6 | `research/aw-hp-2026-11-23`, `research/deep-research-2026-11-14` |
| Nogla & Terroriser React | 6 | `research/aw-nick-farewell-2026-12-03` |
| Club Shay Shay | 6 | `research/aw-speed-2026-11-17`, `research/aw-speed-pick-2026-11-13` |
| GYPSY TALES PODCAST | 4 | `research/onyx-samples-1204` |
| Rick Glassman | 4 | `research/onyx-samples-1204` |
| Triggernometry | 4 | `research/onyx-samples-1204` |
| DOUBLE COVERAGE CLIPS | 3 | `projects/_onyx-doublecoverage-2026-11` |
| WIRED | 3 | `research/aw-caine-tribute` |
| Josh Horowitz Clips | 3 | `research/aw-hp-2026-11-23`, `research/deep-research-2026-11-14` |
| Collider Behind the Scenes | 3 | `research/aw-hp-2026-11-26` |
| Two People, One Collective Breakdown | 3 | `research/aw-hp-2026-11-26`, `research/aw-hp-angle-2026-12-04` |
| 1918Lynne | 3 | `research/aw-hp-angle-2026-12-04` |
| NBC News | 3 | `research/aw-hp-angle-2026-12-04` |
| The Streamer Awards | 3 | `research/aw-speed-pick-2026-11-13` |
| @gabenovictim | 3 | `research/onyx-samples-1204` |
| LeBatardShow | 2 | `projects/lebatard-stuffing-draft` |
| The Tonight Show Starring Jimmy Fallon | 2 | `research/aw-hp-angle-2026-12-04` |
| JoBlo Movie Clips | 2 | `research/aw-mj-2026-11-17` |
| Abundance Wisdom | 2 | `research/aw-mj-2026-11-17`, `research/aw-speed-pick-2026-11-13` |
| Scene Arc | 2 | `research/aw-mj-2026-11-17` |
| the detail. | 2 | `research/aw-mj-viral-2026-12-02` |
| MJ Classified | 2 | `research/aw-mj-viral-2026-12-02` |
| deagzzzshorts | 2 | `research/aw-speed-2026-11-17` |
| Television Academy | 2 | `research/deep-research-2026-11-14` |
| Access Hollywood | 2 | `research/deep-research-2026-11-14` |
| DOUBLE COVERAGE PODCAST | 1 | `projects/_onyx-doublecoverage-2026-11` |
| Good Night with Ben Gleib | 1 | `projects/goodnight-same-behavior` |
| Bemore Hollywood Legends | 1 | `research/aw-caine-tribute` |
| Smooth Radio | 1 | `research/aw-caine-tribute` |
| GTA 6 Sonar Secrets | 1 | `research/aw-gta6-story-2026-11-19` |
| Hits Radio | 1 | `research/aw-hp-2026-11-23` |
| The Jonathan Ross Show | 1 | `research/aw-hp-2026-11-23` |
| Harry Potter Stuff | 1 | `research/aw-hp-2026-11-26` |
| Inside of You with Michael Rosenbaum | 1 | `research/aw-hp-2026-11-26` |
| ClevverTV | 1 | `research/aw-hp-2026-11-26` |
| XxlQueenOfHeartslxX | 1 | `research/aw-hp-2026-11-26` |
| Harry Potter | 1 | `research/aw-hp-2026-11-26` |
| kill04er | 1 | `research/aw-hp-2026-11-26` |
| HeyUGuys | 1 | `research/aw-hp-2026-11-26` |
| Cinema Intercourse | 1 | `research/aw-hp-2026-11-26` |
| GQ | 1 | `research/aw-hp-2026-11-26` |
| Tom Felton Edits | 1 | `research/aw-hp-angle-2026-12-04` |
| Laura Beal | 1 | `research/aw-hp-angle-2026-12-04` |
| Half Blood Mockingjay | 1 | `research/aw-hp-angle-2026-12-04` |
| SciFiChick7 | 1 | `research/aw-hp-angle-2026-12-04` |
| Potter pixies 🪄 | 1 | `research/aw-hp-angle-2026-12-04` |
| The Royal Family Channel | 1 | `research/aw-mj-2026-11-17` |
| Music Central | 1 | `research/aw-mj-2026-11-17` |
| TODAY | 1 | `research/aw-mj-2026-11-17` |
| mymjjtribute | 1 | `research/aw-mj-2026-11-17` |
| Nyvian | 1 | `research/aw-mj-2026-11-17` |
| Uylee's Boutique ®, 🎶plus music   | 1 | `research/aw-mj-2026-11-17` |
| Frontline by ITN | 1 | `research/aw-mj-2026-11-17` |
| Cbitz | 1 | `research/aw-mj-2026-11-17` |
| WavesFlix | 1 | `research/aw-mj-2026-11-17` |
| Jackson HD | 1 | `research/aw-mj-2026-11-23` |
| Moonwalker_09 | 1 | `research/aw-mj-2026-11-23` |
| Trouble Maker | 1 | `research/aw-mj-2026-11-23` |
| ATHINAMJJ KINGMJATHINA | 1 | `research/aw-mj-2026-12-04` |
| CNN | 1 | `research/aw-mj-viral-2026-12-02` |
| Tamir's Verse | 1 | `research/aw-nick-farewell-2026-12-03` |
| Nogla | 1 | `research/aw-nick-farewell-2026-12-03` |
| JBTclips | 1 | `research/aw-nick-farewell-2026-12-03` |
| Typical Gamer | 1 | `research/aw-nick-farewell-2026-12-03` |
| UnrealShortx | 1 | `research/aw-nick-farewell-2026-12-03` |
| Peak Bart | 1 | `research/aw-nick-farewell-2026-12-03` |
| YoRico | 1 | `research/aw-nick-farewell-2026-12-03` |
| Streamer Central | 1 | `research/aw-nick-farewell-2026-12-03` |
| xQc Clips | 1 | `research/aw-nick-farewell-2026-12-03` |
| JOE CLIPPER | 1 | `research/aw-nick-farewell-2026-12-03` |
| Joe Bart Files | 1 | `research/aw-nick-farewell-2026-12-03` |
| Ben Esherick | 1 | `research/aw-nick-farewell-2026-12-03` |
| Noctyric | 1 | `research/aw-nick-farewell-2026-12-03` |
| Denny | 1 | `research/aw-nick-farewell-2026-12-03` |
| Small Spinale | 1 | `research/aw-nick-farewell-2026-12-03` |
| CBS Sports Golazo | 1 | `research/aw-speed-2026-11-17` |
| monium | 1 | `research/aw-speed-2026-11-17` |
| Ishowclips | 1 | `research/aw-speed-2026-11-17` |
| SpeedShor7s | 1 | `research/aw-speed-2026-11-17` |
| @Streamzzzz | 1 | `research/aw-speed-2026-11-17` |
| Drupedits | 1 | `research/aw-speed-2026-11-17` |
| Cup Of Trending  | 1 | `research/aw-speed-2026-11-17` |
| ykwone | 1 | `research/aw-speed-2026-11-17` |
| SpeedNaldo7 | 1 | `research/aw-speed-2026-11-17` |
| Speedy Boykins | 1 | `research/aw-speed-2026-11-17` |
| Whistle On | 1 | `research/aw-speed-2026-11-17` |
| DaPlug | 1 | `research/aw-speed-2026-11-17` |
| The Hollywood Fix | 1 | `research/aw-speed-pick-2026-11-13` |
| The Iced Coffee Hour Clips | 1 | `research/aw-speed-pick-2026-11-13` |
| Entertainment Tonight | 1 | `research/deep-research-2026-11-14` |

## 3. Prospect / client references (kind = prospect_or_client_ref), by project

| project folder | files |
|---|---|
| `projects/_client-scott-clary/grylls-goggins` | 20 |
| `projects/_client-scott-clary/moshe-dobrik-coin-flip` | 4 |
| `projects/_client-scott-clary/research` | 25 |
| `projects/_onyx-batch-2026-10/reactions` | 1 |
| `projects/_onyx-batch3-2026-10/moonshots` | 1 |
| `projects/_onyx-batch3-2026-10/priestley` | 1 |
| `projects/_onyx-batch3-2026-10/spi` | 1 |
| `projects/barbell-logic-bench-shoulders` | 1 |
| `projects/breadbasket-dessert-draft` | 1 |
| `projects/brotherlylove-protein-average-joe` | 1 |
| `projects/creatorscience-mrbeast-train` | 1 |
| `projects/crewhasit-chappelle-dubai` | 1 |
| `projects/fashion-neurosis-petra-collins` | 7 |
| `projects/goodnight-same-behavior` | 1 |
| `projects/gta5-farewell` | 1 |
| `projects/heretics-drea-sopranos` | 2 |
| `projects/hpp-brad-pitt-f1` | 1 |
| `projects/jeremyminer-google-88k` | 1 |
| `projects/lebatard-stuffing-draft` | 1 |
| `projects/melanin-3-escalators` | 1 |
| `projects/mfm-nursery-rhymes` | 2 |
| `projects/mindsetmentor-23k-call` | 1 |
| `projects/onthatnote-john-legend` | 1 |
| `projects/prophecy-rapture-pattern` | 1 |
| `projects/riseabove-death-row-guard` | 1 |
| `projects/ron-spomer-9mm-bear` | 1 |
| `projects/spi-tofu-mofu-bofu` | 1 |
| `projects/successstory-vivian-5m` | 1 |
| `projects/twohottakes-weird-party` | 3 |
| `projects/victorantonio-marketing-first` | 1 |

## 4. Existing frame sheets / stills of competitor videos
Full list with sizes: `research/aw-theory-book-2026-12-05/tables/ondisk_competitor_sheets.tsv`.

| folder description | images |
|---|---|
| effects-catalog stills of premium reference channels | 137 |
| MJ format reference sheets | 64 |
| deep-research sheets (ig-*/hp-*) | 38 |
| Bolt Motivation frame/caption/cut/motion sheets | 29 |
| aw-style-upgrade competitor sheets (Bolt bull/shoot, ColdFusion, Magnates) | 12 |
| IG beat-mining run4b source sheets | 12 |
| Bolt Motivation Shorts frame sheets | 8 |
| effects-catalog contact sheets | 5 |

Key sheet locations by competitor:
- Bolt Motivation: `research/bolt-style-2026-11-12/<id>_caps.jpg`, `<id>_cuts.jpg`, `<id>_motion.png` for 3ESXVGflnmk, BZ-IBPeR2BA, LvmhfahxDnY, S1C7KVnzfDg, UcpSXSGBtjc (+ OURS); `projects/bieber-walked-off-stage/research/bolt/<id>_sheet.jpg` for the 6 downloaded Shorts; `research/aw-style-upgrade-2026-12-05/refs/sheets/bolt_bull/` (Jto9GJpXdHM, s00-s45), `.../bolt_shoot/` (1E_vrFOxHYc, s00-s30), `.../bolt_readouts_38s.png`; Chrome grids `research/bolt-style-2026-11-12/chrome/`.
- ColdFusion: `research/aw-style-upgrade-2026-12-05/refs/sheets/coldfusion/`; Magnates Rockefeller: `.../magnates_rock/`.
- Premium doc channels (Johnny Harris, MagnatesMedia, LEMMiNO, Patrick Cc:, Dodford, Coffeezilla, Jon Bois, JxmyHighroller): `research/effects-catalog/shots/` (137 stills) + `research/effects-catalog/_catalog_sheet_1..4.jpg` (`research/effects-catalog/README.md:3`: "80 named signature moves from 8 premium documentary channels").
- Wholesome Wendy, Zack D. Films, Cleo Abram (3 Shorts), Johnny Harris, SunnyV2, Moon: video files only; no sheet image was found by id (REFS.md says the 1.5-4 fps silent sheets were made by `tools/sheets.py`, but only the four folders above are on disk).
- Music Media (mmc): 3 mp4 in `projects/gta6-reviews-compilation/overlays/mmc/` and `projects/travis-ch1-reactions/raw/mmc1/mmc1.mp4`; no sheet found.

## 5. AW's own final files on disk (separate section)

- `projects/*/outputs/*.final.mp4`: **79** files (durations 27.4-727.9 s). These include Onyx prospect samples and Scott Clary jobs, not only AW-channel Shorts; the project name is in the TSV.
- `X:\Claude Projects\Exports\` (recursive): **382** video files (durations 4.5-173.9 s); 76 are `.mov`, 306 are `.mp4`; 377 are 75 s or shorter. AW's delivered Shorts are mostly named by title there (`Buffett Still Called For Charlie - STOP2 v3.mov`, `Michael Jackson Daughter Said THIS v8.mov`, ...); the file list with durations is in `ondisk_own_finals.tsv`.
- Matching a file to a YouTube id: `research/aw-style-upgrade-2026-12-05/REFS.md:67-73` maps six AW winners to job files ("The job -> video mapping is by title and date, and is *probable* for the first three").

Longest and shortest AW-side finals in `projects/*/outputs/*.final.mp4`: see TSV.


## 6. Coverage: which channels have at least one video file on disk

| channel (lane) | on-disk video files | notes |
|---|---|---|
| Bolt Motivation (motivation / narrated story) | **15 distinct Shorts**: 10 with picture (6 in `projects/bieber-walked-off-stage/research/bolt/`, 4 in `research/aw-style-upgrade-2026-12-05/refs/yt/`: Pfxp6mysc90, Jto9GJpXdHM, 1E_vrFOxHYc, SRcoamQv-dE), 5 more audio-only (M1KVD2YaSBs, W3q6bLmMzIU, dUwFqyprBH8, u8kPemmGmHU, zB78g8GajN0 in `research/bolt-story-2026-11-12/raw/`) | the 4 audio-only overlap ids also exist with picture. Transcripts of the 9 audio files: `research/bolt-story-2026-11-12/transcripts.txt` |
| Music Media (@musicmediaco) | 3 Shorts in `projects/gta6-reviews-compilation/overlays/mmc/` (`-V7fzWgu3Fg` 57.45 s, `iLVjl8TT74Y` 23.75 s, `vcWryhX1sI0` 14.47 s) + `projects/travis-ch1-reactions/raw/mmc1/mmc1.mp4` (13.19 s, id not recorded) | all GTA 6 content; no frame sheet, no transcript found |
| Wholesome Wendy | 1: `Wn5wh7kz4AA` (42.52 s, 1080x1920@60) | pulled as a reference; discussed in `research/aw-style-upgrade-2026-12-05/REFS.md` (line not verified) |
| Zack D. Films | 1: `XlN1Ms4T6NU` (30.77 s, 1080x1920@29.97) | discussed in `research/aw-style-upgrade-2026-12-05/REFS.md` (line not verified) |
| Cleo Abram | 2 ids on disk (`nD-hGu_-raE`, `kCD532ylVGc`); see the TSV for paths | |
| Magnates Media / Johnny Harris / SunnyV2 / Moon / ColdFusion | 1-3 each (refs/yt + effects-catalog) | long-form ones are the first 2:00 only |
| the detail. (MJ documentary) | 2 pulls from `uZnAGx457O8` (Fox News segment), 120 s each, as footage | not a Short |
| Scene Arc, Nyvian, deagzzzshorts, SpeedShor7s, Ishowclips, Tom Felton Edits, Potter pixies | 1-2 Shorts each, kept as footage/format samples in `research/aw-mj-2026-11-17/format/dl/`, `aw-speed-2026-11-17/src/`, `aw-hp-angle-2026-12-04/dl/` | |

**No video file on disk (only text / API numbers):** MrWood (pull blocked, see above), Hall of Game, Peakzmotivation, NBA STORY, NBA History on CLNS, Chaz NBA, NBA Impact, I Love Basketball, Frankie Basket, BZ Clips, Athletes Club, Lumos FX, MJ Forever, A Legend Called MJ, King Of Pop Edits, ReelCandy, CelebEra, EliteArc, Gaga Shorts / Gaga Daily, Golden Arrival, Billboard Nigeria. Their channel ids, subs and (for some) top-video lists are in `peer_channels_seen.tsv`. No sheet or transcript of any of them was found on disk by id.

## 7. Peers already studied (earlier research files with the most competitor analysis)

Ranking basis: count of lines naming Bolt, Wendy, Zack D., Music Media, MrWood, MJ Forever, the detail., Cleo Abram, Magnates, ColdFusion, SunnyV2, King of Pop Edits, ReelCandy, CelebEra, EliteArc (my regex count per file), then my read of each file. Only files OLDER than today's `aw-theory-book-2026-12-05` folder were counted.

| rank | file | lines naming those peers (regex count) |
|---|---|---|
| 1 | `research/aw-mj-2026-11-17/pass2/PEERS.md` | 75 |
| 2 | `research/aw-style-upgrade-2026-12-05/STYLE-LAYERS.md` | 22 |
| 3 | `research/aw-style-upgrade-2026-12-05/REFS.md` | 19 |
| 4 | `research/deep-research-2026-11-14/ig-icons.md` | 17 |
| 5 | `research/deep-research-2026-11-14/bolt-celeb.md` | 15 |
| 6 | `research/deep-research-2026-11-14/ig-mj.md` | 15 |
| 7 | `research/deep-research-2026-11-14/bolt-celeb/peers.md` | 15 |
| 8 | `presets/youtube-shorts/abundance-wisdom/LESSONS.md` | 9 |
| 9 | `research/premium-doc-channels.md` | 9 |
| 10 | `presets/youtube-shorts/abundance-wisdom/HUB.md` | 8 |
| 11 | `research/aw-strategy-2026-11-10.md` | 8 |

Files read in full or in the relevant lines are given with verbatim quotes. Files I only skimmed (headers) are marked.

### `research/bolt-story-2026-11-12/STORY-FRAMEWORK.md` (83 lines): how Bolt tells a story (words and structure)
Summary: eight rules read off 9 transcribed Bolt Shorts (5 biggest: 10M, 14M, 9.6M, 9.3M, 8.6M). Views are public, not age-matched (`:17`).
  - "The first sentence is the whole story's stakes, said by the narrator, about a ROLE, never a name." (`research/bolt-story-2026-11-12/STORY-FRAMEWORK.md:22`)
  - "The two weakest star Shorts open on the name: "Cristiano Ronaldo wanted to see what would happen…" (308K), "MrBeast brought back Squid Game's red light…" (192K)." (`research/bolt-story-2026-11-12/STORY-FRAMEWORK.md:28-31`)
  - "The narrator carries about two thirds to four fifths of the words; the real people get short bursts at the peaks." (`research/bolt-story-2026-11-12/STORY-FRAMEWORK.md:42-43`)
  - "The last line belongs to the person, and it's small." (`research/bolt-story-2026-11-12/STORY-FRAMEWORK.md:45`)
  - "The emotion is a rescue, a promise kept, a trick revealed, or a bully humbled. Not a wound." (`research/bolt-story-2026-11-12/STORY-FRAMEWORK.md:49-50`)
  - "Bolt's own star Shorts do worse than his ordinary-people Shorts. On this tab, 4 of his 5 named-star Shorts sit under the tab's median (805K across these 48)" (`research/bolt-story-2026-11-12/STORY-FRAMEWORK.md:54-55`)

### `research/bolt-motivation-look.md` (54 lines): Bolt's upscale, grade and shot placement (2 Nov-9 Nov, frames only)
Summary: Bolt Shorts read frame by frame (grade percentiles, one fixed 4:5 picture box, caption at y=50%). Frames only: "Motion on the footage was NOT measured" (`:53`).
  - "Skin keeps high-frequency luminance texture. It is never smoothed, and that's the whole "realistic" impression." (`research/bolt-motivation-look.md:21`)
  - "One fixed picture box. In all six, the sharp picture window is the SAME 4:5 box: y 284-1634 of 1920" (`research/bolt-motivation-look.md:48`)
  - "Cut = the words. Every phrase gets its own shot and the shot shows the noun or verb of the phrase, time-locked" (`research/bolt-motivation-look.md:52`)

### `research/bolt-style-2026-11-12/findings.md` (103 lines): Bolt vs AW measured on 6 downloaded Bolt Shorts
Summary: cadence, transitions, push-in, captions, layout compared in a table; the AW house style stays, Bolt differences are listed as "his call". Tables: `tables.md`, `chrome-newest.md`.
  - "| Cadence | 4.1 cuts / 10 s, median shot 1.9 s | 3.7 / 10 s, median 2.35 s | close | | Transitions | 119 of 119 hard cuts |" (`research/bolt-style-2026-11-12/findings.md:79-80`)
  - "linear 1.5-5 %/s (central ~2.5), 3-7 % per shot, no ease" (`research/bolt-style-2026-11-12/findings.md:81`)

### `research/deep-research-2026-11-14/bolt-celeb/api-findings.md` (188 lines): the YouTube Data API pass on Bolt and narrated-celebrity peers (14 Nov)
Summary: every upload of Bolt (803), MrWood (821), MJ Forever (568), the detail. (693), Michael Jackson Shorts (62) pulled by API, plus retelling cards (Tony Bennett x Gaga, favela shoot).
  - "**Median 2.02M per upload.** 2026: 292 uploads, median 1.67M. The latest 60 (17 Oct-13 Nov): median 663K." (`research/deep-research-2026-11-14/bolt-celeb/api-findings.md:9`)
  - "**2026 only:** named titles 698K (n 29), hidden names 1.87M (n 32)." (`research/deep-research-2026-11-14/bolt-celeb/api-findings.md:11-13`)
  - "Narrated MJ and celebrity Shorts are hit-driven: the typical one lands at 6-47K, with rare multi-million outliers." (`research/deep-research-2026-11-14/bolt-celeb/api-findings.md:32-33`)
  - "A repeat winner across languages and years. In 2025-26, two small channels (24K and 159K subs) did 4.8M and 6.95M with it, at 137x and 105x their averages." (`research/deep-research-2026-11-14/bolt-celeb/api-findings.md:82-83`)

### `research/deep-research-2026-11-14/bolt-celeb.md` (666 lines): Bolt-format (narrated) Shorts in the celebrity niche; final report 14 Nov
Summary: tests whether Bolt's narrator share, hidden-name and shape carry to MJ/Bieber; no lead cleared the 150K bar. Winners/losers hypotheses W1/L1-L3 at `:137-163`.
  - "Bolt's two star winners are about half narrator, measured in words" (`research/deep-research-2026-11-14/bolt-celeb.md:78-81`)
  - "In 2026, hidden names win:** 1.87M (n 32) against 698K for named titles (n 29)." (`research/deep-research-2026-11-14/bolt-celeb.md:86-88`)
  - "Narrated MJ Shorts elsewhere run low, with rare outliers" (`research/deep-research-2026-11-14/bolt-celeb.md:110-111`)
  - "On Instagram, the "narrator" is usually the caption. Text over the real moment carries:" (`research/deep-research-2026-11-14/bolt-celeb.md:118-119`)
  - "a held judgment about a famous person, reversed by that person or the family in their own voice → 1M+" (`research/deep-research-2026-11-14/bolt-celeb.md:138-139`)

### `research/deep-research-2026-11-14/bolt-celeb/peers.md` (68 lines): web-search peer evidence, 14 Nov (no YouTube access then)
Summary: vidIQ/WebSearch channel stats for Bolt, the detail., MJWE, MJ Forever, MJ Show and Tell, MrWood and others; it says plainly it could not get Shorts-level numbers. Superseded by `api-findings.md`.
  - "Implication, supported by the vidIQ page itself: Bolt's 70-119M hits are ordinary-person/emotional-twist stories." (`research/deep-research-2026-11-14/bolt-celeb/peers.md:26-27`)

### `research/shorts-style-radar.md` (56 lines): what other channels do that ours does not (5 and 9 Nov passes)
Summary: grade percentiles of Hormozi, Cleo Abram, Modern Wisdom, Johnny Harris, DOAC, MrBeast vs ours; pass 2 reads the Shorts-about-Shorts niche (KeeanSocial, vidIQ, SpactYT).
  - "**The read:** "bland" is measurable. Our blacks sat at 39 where every reference sits at 0-13, and our whites stopped at 193 where they reach 232-255." (`research/shorts-style-radar.md:23`)
  - "The niche's hits are ONE idea in 7-12 s. Ours is 44 s, so every beat needs its own picture" (`research/shorts-style-radar.md:53-54`)

### `research/aw-strategy-2026-11-10.md` (223 lines): why AW views stopped (10 Nov)
Summary: AW's own 30-Short table plus six peer channels' Shorts tabs; the Bolt row at `:60`. Correction header at `:3` says the Prince "Son" Short was not a flop (179.5K at 2 d 11 h).
  - "So "we're not progressing" is the channel's normal hit rate, with the one hot lane spent." (`research/aw-strategy-2026-11-10.md:38-39`)
  - "| Bolt Motivation (narrated stories, rotating subjects) | | | median 972K, 19 of 40 over 1M; posts ~3 a day |" (`research/aw-strategy-2026-11-10.md:60`)
  - "| ReelCandy (celebrity clip compilations, not MJ; in his audience's "also watch") | median 1.2M | 642K | 33K |" (`research/aw-strategy-2026-11-10.md:56`)

### `research/aw-style-upgrade-2026-12-05/REFS.md` (157 lines) and `ADOPT.md`, `STYLE-LAYERS.md` (5 Dec): reference Shorts stepped frame by frame
Summary: Bolt (Pfxp6mysc90, SRcoamQv-dE, Jto9GJpXdHM, 1E_vrFOxHYc), Wholesome Wendy, Cleo Abram, Magnates, Zack D., Johnny Harris, SunnyV2, Moon, ColdFusion read at 0.5-4 fps; AW's own 500K+ Shorts checked for layers. `ADOPT.md` / `STYLE-LAYERS.md` were read at the header level only.
  - "**Lesson:** the edit is near-invisible, so the story carries it. A colour gets a meaning and keeps it. One flash, saved for the payoff." (`research/aw-style-upgrade-2026-12-05/REFS.md:19`)
  - "**Finding:** AW's own winners are LOW-layer: a face, captions at the lips, letterbox inserts, name tags, 2 pills, at most one colour drain." (`research/aw-style-upgrade-2026-12-05/REFS.md:75`)
  - "The payoff is *shown as an artifact*, not narrated." (`research/aw-style-upgrade-2026-12-05/REFS.md:35-37`)

### `presets/youtube-shorts/abundance-wisdom/HUB.md:33` (the hub's check of the same data)
  - "AW latest 50 uploads = 6 >= 500K, Shorts median 54,035; Bolt latest 50 = 38 >= 500K, median 2,175,189; Cleo Abram 35 of 44 >= 500K, median 1,182,531." (`presets/youtube-shorts/abundance-wisdom/HUB.md:33`)
  - Source file: `research/aw-style-upgrade-2026-12-05/api/latest_shorts_500k.txt:2,9,18` (same numbers, `aw: 50 latest, 46 shorts<=180s, 6 >=500K; shorts median 54035`).

### `research/aw-mj-2026-11-27/TEARDOWN-v2.md` (261 lines): why AW's own "BEST Dad" won (27 Nov) with 17 controls
Summary: second-by-second table of the posted cut, then a controls table of 17 AW MJ Shorts. This is AW's own winner, not a competitor, but it is the only file that tests "why" against controls.
  - "Affan's arc reading ("abused, then the best dad") is not sufficient on its own, and its exact form rests on one verified case." (`research/aw-mj-2026-11-27/TEARDOWN-v2.md:103-104`)
  - "**Retention does not separate winners from controls.**" (`research/aw-mj-2026-11-27/TEARDOWN-v2.md:111`)

### `research/aw-mj-viral-2026-12-02/WINNERS.md` (144 lines; with `README.md`, `SEQ-balcony-berlin.md`, `SEQ-last-tour.md`): every AW 500K+ upload (2-3 Dec)
Summary: 106 of 294 AW uploads are at 500K+; coded first-telling vs follow-up and "his child speaks". The two SEQ files are text sequences for picks, not competitor analysis (header read only).
  - "**The lane is cooling, not dead:** two of eleven in November won, and both were stories the channel had never told." (`research/aw-mj-viral-2026-12-02/WINNERS.md:35`)
  - "first tellings won **5 of 12 (42 %)**; - follow-ups won **3 of 17 (18 %)**." (`research/aw-mj-viral-2026-12-02/WINNERS.md:85-86`)
  - "**first telling + his child speaking: 5 of 7 won**" (`research/aw-mj-viral-2026-12-02/WINNERS.md:89-91`)
  - "**first telling with no child speaking: 0 of 5**" (`research/aw-mj-viral-2026-12-02/WINNERS.md:91`)
  - Same file, `:83`: "(n is small and the coding is mine, so these are hypotheses, not rules)".

### `research/deep-research-2026-11-14/ig-sports.md` (sports lane; the only earlier file touching NBA/sports peers)
Summary: AW sports Shorts vs hypotheses H1-H6; peer channels NBA STORY, NBA History on CLNS, CelebScoop, Echoes Of Fame and Bolt pulled by API (`ig-sports/yt/ch_peers.json`). No NBA-Shorts-channel teardown exists before today.
  - "H2, the on-camera judgment answered:** winners show someone judging the athlete on camera" (`research/deep-research-2026-11-14/ig-sports.md:205-206`)
  - "H6, the swipe tax:** sports, WWE and bodybuilding hold 49-69 % vs MJ's 67-78 %" (`research/deep-research-2026-11-14/ig-sports.md:214-215`)

### Other files that name peers (skimmed at header level; no verbatim conclusion quoted)
- `research/aw-mj-2026-11-17/pass2/PEERS.md` (1289 lines): per-channel top-Shorts tables for A Legend Called MJ, Film Cafe, King Of Pop Edits, LEGENDS IN 4K REMASTERED, MJ Classified, pk updates, Royal Echoes, SLY, the detail., zozyblue, then cross-channel "Shorts at 1M+", "Joins already stitched", "Stories that go big" (sections at `:215-1277`). Numbers only; the "why" is in `research/aw-mj-2026-11-17/` reports.
- `research/instagram-beat-mining/FRAMEWORKS.md`: "The frameworks behind Abundance Wisdom's viral Shorts", 15 AW winners read word by word (AW's own, `:1-10`).
- `research/premium-doc-channels.md`, `research/longform-style-radar.md`, `research/effects-catalog/CATALOG.md`: premium documentary channel style references (Johnny Harris, MagnatesMedia, LEMMiNO, Patrick Cc:, Dodford, Coffeezilla, Jon Bois, JxmyHighroller).
- `research/aw30-mjspeed/COMPARE.md`, `research/aw-speed-2026-11-17/COLD-READ.md` (peer medians: "`peers.json`, median of the 50 newest: Nexxo 6.05M, SpeedShor7s 389K, Ftbl Lab 38.3K, Live Speedy 18.1K", `:28`).
- `research/bolt-format-test-2026-11-12.md` + `bolt-format-test-2026-11-12/yt_results.md`: the Bolt-format test on the 2009 VMAs; Chrome search results with public view counts, no teardown of competitors.

**Not studied before today (no file found):** Music Media / Peakzmotivation as peers (its clips are on disk only as overlay/raw files in GTA 6 jobs; I did not count text mentions), Hall of Game, the NBA Shorts channels (only NBA STORY and NBA History on CLNS appear in `ig-sports`), Wholesome Wendy and Zack D. beyond `REFS.md`.

## 8. The peer-channel tables (how they were built)
- `peer_channels_seen.tsv`: 1284 channel ids. Sources: (a) every channels.list record that carries `statistics.subscriberCount` in a `*.json` under `research/` or `presets/youtube-shorts/` (1130 ids), (b) every `UC...` id appearing in a `.md/.tsv/.txt` file (191 ids, some without stats). "subscribers_as_written" is the number in the file, "subs_file_date" is the date in the folder name of that file (else mtime). Files under `research/aw-theory-book-2026-12-05/` were excluded as they are today's work, not earlier research.
- The lane column is the lane of the folder the id appears in (top 3 folders by file count), NOT a verified label for the channel; comment/API files list every commenter's channel, so ids such as IShowSpeed carry several lanes. Hit-rate / median text lines were found by matching the channel name or @handle within 150 characters of the words median, hit rate, average, "of N over/at"; they are leads, check the line.
- Ids with `API cache only` in the lane column appear only in `research/deep-research-2026-11-14/yt_api_cache/*.json` (search results); nobody wrote analysis about them (Hall of Game, Chaz NBA, NBA Impact, Peakzmotivation are in this group).
- `peer_handles_without_id.tsv`: @handles found in `.md/.tsv/.txt` that matched no channel id (many are Instagram accounts from `IG-SEARCH-LOG.md`, or email/comment text); platform column is a guess from the same line.

Subscriber counts as written, by file date (selected peers from `peer_channels_seen.tsv`):

| channel | id | subs as written | date of that file | file |
|---|---|---|---|---|
| BoltMotivation (@boltmotivationyt) | UCy2vByAZhHucf8wV1Lr8hKw | 3220000 | 2026-12-05 (folder name) | `research/aw-style-upgrade-2026-12-05/api/ch_bolt.json` |
| Music Media (@musicmediaco) | UCWQrSQ0wJ3oZshXsZcl_Srg | 6680000 | 2026-11-14 (folder name) | `research/deep-research-2026-11-14/yt_api_cache/32a526e1fa63eabd65fd4ff0.json` |
| Wholesome Wendy (@wholesomewendy) | UCsDpzsxAwPej0RZqDDdrq9g | 2120000 | 2026-12-05 (folder name) | `research/aw-style-upgrade-2026-12-05/api/ch_wholesomewendy.json` |
| Zack D. Films (@zackdfilms) | UCvz84_Q0BbvZThy75mbd-Dg | 29900000 | 2026-12-05 (folder name) | `research/aw-style-upgrade-2026-12-05/api/ch_zackdfilms.json` |
| MrWood (@mrwood24) | UCo1XeCRQnjd9hpSobiL4hJQ | 155000 | 2026-12-05 (folder name) | `research/aw-style-upgrade-2026-12-05/api/ch_mrwood.json` |
| MJ Forever (@mjforever) | UCG_gCJGRqxK9HBAUzfy_ssA | 335000 | 2026-11-14 (folder name) | `research/deep-research-2026-11-14/yt_api_cache/0f411338f1fbb7fe561ebd54.json` |
| the detail. (@thedetail.) | UCmm6-VuugeKmgHmuneX1FGw | 791000 | 2026-11-17 (folder name) | `research/aw-mj-2026-11-17/pass2/peers/the_detail_.json` |
| A Legend Called MJ (@mjdlegend) | UCJ3yAfjvxR5vedAwDTwjMpA | 237000 | 2026-11-17 (folder name) | `research/aw-mj-2026-11-17/pass2/peers/a_legend_called_mj.json` |
| King Of Pop Edits (@kingpopedits) | UCvZuCs_n15U7eb7yuJXEi_w | 130000 | 2026-11-17 (folder name) | `research/aw-mj-2026-11-17/pass2/peers/king_of_pop_edits.json` |
| ReelCandy (@reelcandy) | UC-fCYnTqDZyRpm3lgKhhF_Q | 115000 | 2026-11-14 (folder name) | `research/deep-research-2026-11-14/ig-icons/yt-api/peer-ReelCandy.json` |
| Peakzmotivation (@peakzmotivation) | UC5QESDRf1F0v1Ig8KHpCVCQ | 3230000 | 2026-11-14 (folder name) | `research/deep-research-2026-11-14/yt_api_cache/6010a7fb00ac478d345e1d06.json` |
| Hall of Game (@hallofgameofficial) | UCp97k_gFlQn9EZHenRNYOqw | 266000 | 2026-11-14 (folder name) | `research/deep-research-2026-11-14/yt_api_cache/6010a7fb00ac478d345e1d06.json` |
| NBA STORY (@nbastoryc) | UCMa2ShPnyl-qZJA9LXjHXMg | 41300 | 2026-11-14 (folder name) | `research/deep-research-2026-11-14/ig-sports/yt/ch_peers.json` |
| NBA History on CLNS (@nbahistoryclns) | UCWJOKseXd--YsDaUsOt06gA | 36800 | 2026-11-14 (folder name) | `research/deep-research-2026-11-14/ig-sports/yt/ch_peers.json` |
| Chaz NBA (@chaznba) | UChgDp_uE5PVqnpdV05xKOOA | 679000 | 2026-11-14 (folder name) | `research/deep-research-2026-11-14/yt_api_cache/1b0a74cae3ea60f8f1bbb651.json` |
| NBA Impact (@nbaimpacts) | UCo1lGd7X2EPgpUcg-ha4i9A | 53500 | 2026-11-14 (folder name) | `research/deep-research-2026-11-14/yt_api_cache/1b0a74cae3ea60f8f1bbb651.json` |
| Cleo Abram (@cleoabram) | UC415bOPUcGSamy543abLmRA | 9180000 | 2026-12-05 (folder name) | `research/aw-style-upgrade-2026-12-05/api/ch_cleoabram.json` |
| Abundance Wisdom (@abundancewisdom) | UCbLhNRQjyvNTqluyjKiJ8jw | 543000 | 2026-12-05 (folder name) | `research/aw-style-upgrade-2026-12-05/api/ch_aw.json` |


## 9. Gaps (what is missing for a competitor study)
- No frame sheet, contact sheet or transcript of: Wholesome Wendy, Zack D. Films, Music Media, Cleo Abram, SunnyV2, Moon (video files only).
- Long-form refs are the first 0:00-2:00 only (`tools/pull_refs.sh:3-4`).
- Bolt: 9 transcripts exist (audio-only set); the 6 silent 60 fps picture files have sheets but no audio, so words and picture of the same Short are paired only for 4 ids (3ESXVGflnmk, LvmhfahxDnY, S1C7KVnzfDg, UcpSXSGBtjc).
- Nothing on disk for MrWood (blocked), NBA Shorts channels, celebrity-story peers, Peakzmotivation (see section 6).
- 52 files are audio-only; 536 files are third-party footage and 460 are own builds, so only 42 of 1124 are true competitor reference files.
- YouTube downloads are blocked now; no new pulls were attempted.
