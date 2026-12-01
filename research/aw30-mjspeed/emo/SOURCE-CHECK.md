# SOURCE CHECK: the three ideas Affan semi-approved (30 Nov 2026, ~16:15 PKT)

**How this was checked:**
- **YouTube, read in Affan's signed-in Chrome on his instruction** ("use Claude in Chrome if you can't use the API"), while `youtube.BLOCKED` is up. That flag is for yt-dlp; nothing was downloaded.
- About 40 page fetches at 4-6 s gaps, all read-only, with no bot page. Each watch page's player data gives the formats served (max resolution, fps, bitrate, audio format).
- Videos and comments came through the API (uncapped endpoints), with raw files in `../api/v30_market.json`, `v31_bieber.json` and `cm_*`.
- **Pictures SEEN:** YouTube's own auto stills at 25 / 50 / 75 % of each clip (`../proof/stills/`, sheet `../proof/stills_sheet.jpg`), and full-size memorial frames from the disk file (`../proof/memorial_*.jpg`).
- **Nothing was heard.** The 129-130k audio is YouTube's standard encode, so the "audio" column says what sits under the voice instead.

## THE VERDICT (proof · on-camera spine · what's missing)
| Idea | Shorts proof | On-camera spine (own voice, real video) | Missing |
|---|---|---|---|
| **Stevie × Michael (grief)** | 14,293,074 · 10,421,502 · 9,478,554: three Shorts of the breakdown, Oct 2025 → Aug 2026 | ✅ Stevie at the memorial (on disk, 1080p, his face on camera at ≈ 70-74 min) + the breakdown on the **official Rock & Roll Hall of Fame upload** (1080p; stills show Stevie at the piano) | the exact second of the breakdown in the official clip; his memorial words by ear; Content ID (a song) |
| **Bieber: booed → cries → "Last time I was at an awards show, I was booed"** | bottle thrown at him on stage 17,229,098 · Fallon "why I cried" 9,774,105 · ET tears 7,561,415 · cries forgetting the "Purpose" lyrics 4,164,796 | ✅ all first-party TV: BBMA 2013 booing (720p), the VMA 2015 tears (720p ET + a 720p fan upload of the whole performance), **Fallon 1080p in his own words naming the booing** (UPI, Salon, Bustle, 3 Sep 2015) | ET's narration over part of the tears (prefer the fan upload `xmUwF7y5FxM` of the full performance); hear Fallon |
| **Bieber × Selena (heartbreak)** | "The Last Day Justin Bieber Selena Gomez Seen Together" 28,529,315 (top comment 101,425: Hailey comforting him while he cries over Selena) · phone call 12.7M Short / 10.2M · apology Short 5.06M | ⚠️ real video, but the biggest beats are **paparazzi** (no voice) or **360p** (the phone call); his best spoken beat is a 2015 award-show speech (in the apology Short; original not traced) | trace the originals; one 720p+ line from him; Selena's health (her 2018 hospital stay) is the subtext of the 28.5M: handle with care; Hailey is his wife now |

## 1. Stevie × Michael: details
| Beat | Source | Picture seen? | Video | Under the voice | Proof |
|---|---|---|---|---|---|
| Stevie at the memorial (7 Jul 2009): "This is a moment that I wished I didn't live to see" (CNN transcript) | ON DISK `E:\Bullshit Folder\Henry\Michael Jackson Memorial Service 1958-2009 (4K).mp4`, ≈ 70:30-74:00 | yes: close-ups in the sheet; a full-size wide shot at 4262 s is clean broadcast | 1920x1080, 60 fps (interpolated), 4.2 Mb/s. **The CBS lower-third sits at y ≈ 820-1010 throughout**, so crop above it | his speech, then his piano; AAC 128k, -14.5 LUFS | n/a (ours) |
| The breakdown, "The Way You Make Me Feel" with John Legend, Rock Hall 25th (2009) | official **Rock & Roll Hall of Fame** channel `JyPCD13-LPo` | yes: three stills, Stevie at the piano, broadcast-sharp | **1080p30** | the song, a band and a crowd (no clean dialogue) | 2,403,349 |
| (optional) Stevie on Michael after the memorial | `m_hdzX_Ab6o` | not seen | 480p | speech | 136,313 |

## 2. Bieber: booed → tears → his words: details
| Beat | Source | Picture seen? | Video | Under the voice | Proof |
|---|---|---|---|---|---|
| (opening option) a bottle thrown at him on stage as a teen, "ow… that didn't feel good" | Short `evwfT2eUKeY` (Celebrity Fails) | not seen | (unchecked) | concert noise | 17,229,098; comment "he started this life as a kid, people were throwing b[ottles]" 9,379. He is a teen in it (a public figure's own teen footage = OK per our rule) |
| Booed at the 2013 Billboard Music Awards (Milestone Award) | `1bxMsVOlZEA` (ABC broadcast, uploader JBiebercom) | yes: the award, the crowd, Bieber at the mic | 720p30 | his speech under crowd boos | 3,795,768 |
| The tears at the end of the 2015 VMA performance | fan upload `xmUwF7y5FxM` (full performance) or ET `uiIBBdAYgqo` | yes (both): Bieber on stage; ET cuts to Selena / Taylor B-roll | 720p30 (both) | the fan upload = the performance; **ET = a narrated package** | ET 7,561,415 |
| **His words:** "It was just so overwhelming… I just wasn't expecting them to support me in the way they did. Last time I was at an awards show, I was booed." | The Tonight Show `q_jckH81UlU` | yes: Bieber and Fallon, studio | **1080p30** | studio speech | 9,774,105 |

## 3. Bieber × Selena: details
- **Real video, mixed quality:**
  - Ellen 2012 (`mfkjI7PR0bg`, 720p, speech; a child in the audience shot, so avoid that frame).
  - The phone call (`tKwIi0BDThA`, **360p**).
  - Selena's 2017 Billboard speech (`bMrRN99DYKU`, 720p at 0.33 Mb/s, **soft**).
  - The apology Short (`Jf13LIUP9rc`): stills show Bieber in a suit at an award-show podium, with the Short's own caption bar. Original not traced.
  - "Iam sorry Selena" (`EAb79qx7Ur8`): **an edit of stills (wedding photo, Selena close-ups), not a source.**
- **The 28.5M "Last Day" is the biggest Bieber emotional Short**, but its comments are about **Hailey** comforting him. That is a different story (loyalty), and it is paparazzi footage with no voice.

## Also seen in the Chrome sweep (added to MOMENTS.md)
- **Stevie:** a third breakdown Short, 10,421,502 (`okSc7Sj_npk`, May 2026).
- **Speed:** "Cries After Leaving Amy" 28,108,628 (`QyygS1hHt-c`, deagzzzshorts edit, 1440p60). Who Amy is is unread.
- **Bieber:** the official "Seasons" episode "The Dark Season" 27,531,888 (2160p; his own story; drug and depression words to censor).
