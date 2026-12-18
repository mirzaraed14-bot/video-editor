# vidIQ test: the sample (AW hub test, 18 Dec 2026)

**Question:** does vidIQ's outlier data tell AW's winning Shorts from its flops? This file fixes the 20 Shorts and the keywords BEFORE any vidIQ call.

**Source:** `raw/aw_uploads_2026-12-18.json`: all 313 AW uploads (channel UCbLhNRQjyvNTqluyjKiJ8jw), views read 18 Dec 2026 through `yt_api.py aw-vidiq18` (playlistItems + videos, 15 units, 0 searches). Short = 3 minutes or less.

## How the 20 were picked
- **Window:** Shorts posted 1 Sep - 11 Dec 2026 (66 Shorts: MJ 33, other 25, HP 6, Speed 2). 11 Dec is the last day that leaves 7 full days. The window is narrow on purpose: AW's reach changed a lot over 2025-26, and vidIQ's Shorts search covers at most one year back with looser topic matching past three months, so older Shorts would be judged on thinner data than recent ones.
- **Winners:** the 10 biggest Shorts in the window. All are 500K+. The window has 11 at 500K+; the one left out is Son Saw His Dad AGAIN (574,689, MJ). Mix: 8 MJ, 1 HP, 1 other.
- **Flops:** the same mix, so pillar is not what separates the groups: the 8 lowest MJ, the lowest HP, and one 'other'. For 'other' we took Eminem (26 Sep, 9,962), next in date to the 'other' winner, Nick Walker (30 Sep). The lowest 'other' overall, NickEh30's Final Day In GTA VI (4 Dec, 3,198), would have put a GTA Short against a bodybuilding one.
- **Speed is out of both groups:** its 2 Shorts in the window are 74,663 and 28,869. With no Speed winner, a Speed flop would be unmatched.
- **Median post date:** winners 2026-10-21, flops 2026-11-04. **Median views:** winners 1,770,823, flops 32,280.

## The 20 Shorts
| # | Group | Pillar | id | Title | Topic | Posted (UTC) | Views 18 Dec |
|---|---|---|---|---|---|---|---|
| 1 | WIN | MJ | JrjfUjzTrLk | Michael Jackson BANNED His Own Birthdays 💔😭 | MJ never celebrated his birthdays (Jehovah's Witness upbringing) | 2026-09-05 09:43 | 6,061,567 |
| 2 | WIN | HP | avDFJMLKFxw | Gary Oldman Called His Sirius Black MEDIOCRE 💔 | Oldman calls his own Sirius Black mediocre | 2026-11-17 01:53 | 2,447,037 |
| 3 | WIN | MJ | q-v2cPjYTvM | Only Time Michael Jackson SWORE 🤣 | the one time MJ swore on camera | 2026-12-11 04:00 | 2,079,694 |
| 4 | WIN | MJ | xuRARsLf-u4 | Michael Jackson’s Mother Refused To See His Body 💔 | Katherine Jackson would not view MJ's body | 2026-10-20 23:11 | 2,022,339 |
| 5 | WIN | MJ | K9mWBa6bxes | Why Michael Jackson ACTUALLY Built Neverland 🥹 | why MJ built Neverland | 2026-12-08 03:36 | 1,992,660 |
| 6 | WIN | MJ | QUBA-89NAn4 | Why Michael Jackson's Daughter Attempted S**CIDE 💔 | Paris Jackson's suicide attempt | 2026-10-18 23:50 | 1,548,986 |
| 7 | WIN | MJ | b0y6iNlO9tg | Michael Jackson Became The BEST Dad 🥹 | MJ as a dad (vs Joe Jackson) | 2026-11-16 22:16 | 1,256,780 |
| 8 | WIN | other | 9O8nvnKFf4E | Nick Walker Got HUMILIATED Before His Win 💔🏆 | Nick Walker mocked before his Mr. Olympia win | 2026-09-30 20:40 | 645,333 |
| 9 | WIN | MJ | _sC3etwU4pY | Why Michael Jackson's Kids Didn't Know Their MOM 💔 | MJ's kids didn't know Debbie Rowe | 2026-09-12 15:33 | 639,851 |
| 10 | WIN | MJ | gzsyvZBlEDg | How Michael Jackson’s Family Found Out He Was Gone 💔 | how the Jackson siblings learned MJ died | 2026-10-22 10:39 | 601,093 |
| 11 | FLOP | MJ | ALn3odsbf0c | The Police Did THIS To Michael Jackson 💔😭 | how police treated MJ (arrest / 1993 statement) | 2026-09-24 02:34 | 12,768 |
| 12 | FLOP | MJ | fbfm3-msPqI | Michael Jackson's Marriage To Lisa Marie FAKE? 💔 | was the Lisa Marie marriage fake | 2026-09-21 08:10 | 18,297 |
| 13 | FLOP | MJ | VBONtrm6ovo | Why Michael Jackson’s Sister BETRAYED Him 💔 | La Toya turned on MJ (Jack Gordon years) | 2026-11-05 21:32 | 22,149 |
| 14 | FLOP | MJ | R1ZNCFa6MKo | Michael Jackson’s Doctor Accuses Him Of S**CIDE? 😳💔 | Conrad Murray claims MJ took his own life | 2026-10-31 19:25 | 29,354 |
| 15 | FLOP | MJ | qTI72XJBUIU | Michael Jackson Broke His Father's Cycle 🥹 | MJ didn't repeat Joe's parenting | 2026-11-29 08:44 | 35,205 |
| 16 | FLOP | MJ | 5AgNTUMFb_8 | Why Michael Jackson’s Daughter Was ELECTROCUTED 💔 | Paris Jackson's shock therapy (ECT) | 2026-11-03 09:03 | 35,715 |
| 17 | FLOP | MJ | WBnPAzFwzBI | The Tour Michael Jackson Never Played 💔 | This Is It, the tour MJ never played | 2026-12-04 12:24 | 36,455 |
| 18 | FLOP | MJ | 3ds37Vc63L0 | Why Michael Jackson FIRED His Own Father 💔 | MJ fired Joe Jackson as manager | 2026-11-20 14:59 | 55,938 |
| 19 | FLOP | HP | h7ze3Ckj830 | Radcliffe Thought Snape HATED Him 💔😅 | Radcliffe thought Rickman hated him | 2026-11-12 17:59 | 37,875 |
| 20 | FLOP | other | j4yidTH_r9M | Eminem Was HOMELESS When Hailie Was Born 💔 | Eminem homeless when Hailie was born | 2026-09-26 09:06 | 9,962 |

## vidIQ method, fixed before the first call
- **Tool:** `vidiq_outliers`, one call per Short, 5 credits each, 100 in all. Same settings on all 20: `contentType: "short"`, `limit: 50`, `language: "en"`, `publishedWithin: "oneYear"`, default sort.
- **Keyword, not seedVideoId:** a pitch has no video id yet, so the test uses what we would type before posting. The rule: the person plus the specific event, in plain words, with hype caps, emoji and teasers like 'Said THIS' removed. A keyword is story-specific, never only 'Michael Jackson'. These were written knowing the outcome, which is a known bias, so they are fixed here before any result is seen.

| # | id | keyword sent to vidIQ |
|---|---|---|
| 1 | JrjfUjzTrLk | Michael Jackson never celebrated his own birthdays |
| 2 | avDFJMLKFxw | Gary Oldman says his Sirius Black performance was mediocre |
| 3 | q-v2cPjYTvM | the time Michael Jackson swore on camera |
| 4 | xuRARsLf-u4 | Michael Jackson's mother refused to see his body |
| 5 | K9mWBa6bxes | why Michael Jackson built Neverland Ranch |
| 6 | QUBA-89NAn4 | Paris Jackson suicide attempt |
| 7 | b0y6iNlO9tg | Michael Jackson as a father to his kids |
| 8 | 9O8nvnKFf4E | Nick Walker mocked by Bob Cicherillo before winning Mr. Olympia |
| 9 | _sC3etwU4pY | Michael Jackson's kids did not know their mother Debbie Rowe |
| 10 | gzsyvZBlEDg | how Michael Jackson's family found out he died |
| 11 | ALn3odsbf0c | Michael Jackson on how police treated him during his arrest |
| 12 | fbfm3-msPqI | was Michael Jackson's marriage to Lisa Marie Presley fake |
| 13 | VBONtrm6ovo | La Toya Jackson turned against Michael Jackson |
| 14 | R1ZNCFa6MKo | Conrad Murray claims Michael Jackson took his own life |
| 15 | qTI72XJBUIU | Michael Jackson broke the cycle of his father Joe Jackson's abuse |
| 16 | 5AgNTUMFb_8 | Paris Jackson electroconvulsive shock therapy |
| 17 | WBnPAzFwzBI | Michael Jackson This Is It tour he never performed |
| 18 | 3ds37Vc63L0 | Michael Jackson fired his father Joe Jackson as his manager |
| 19 | h7ze3Ckj830 | Daniel Radcliffe thought Alan Rickman hated him |
| 20 | j4yidTH_r9M | Eminem was homeless when his daughter Hailie was born |

## Analysis, fixed before the first call
- **Kept:** only results published BEFORE our Short's publish time, and never AW's own channel.
- **Recorded per Short:** results returned, their oldest and newest dates, how many came earlier, best breakout score, best views, median breakout score, any earlier result at 1M+ views. The same numbers again with a fixed 90-day look-back, so every Short gets the same window length.
- **Primary metrics (two):** (A) best earlier breakout score, rule = above the median of the 20 → call it a winner; (B) any earlier result at 1M+ views → call it a winner. (B) is the closest match to CALIBRATION's one measured lift, a same-story 1M+ telling that existed.
- **Chance check:** a 10,000-round label shuffle gives how often random labels score as well as each rule. Every other metric or threshold is exploratory, and its 'best threshold' score is shuffled the same way, because a free threshold on 20 Shorts will find 14-15/20 by luck.
- **Overlap check:** how many result ids the MJ calls share. Heavy overlap means the keywords acted as one MJ lane search.
