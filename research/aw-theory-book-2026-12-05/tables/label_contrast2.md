# Pass-2 labels against views (labels made from the TITLE ONLY, rows shuffled, no views shown to the labeller)

Sources: tables/labels2_A.tsv, labels2_B.tsv, labels2_C.tsv (labels); tables/label_sample_*.tsv (views, group, date). Competitors = best 30 and worst 30 matured Shorts of the last 180 d. AW = every matured Short from 2026-06-01, and every 2024 Short.

Fields: subject, fame, lane, event, feeling, outcome_told (does the title already say how it ended), watchable (an event that happened on camera vs something that has to be told), stranger (clear and interesting to someone who knows nobody in the title).

A title is not the video: these labels say what a Short PROMISES.

READING RULES (added 5 Dec after the advisor review): (1) Noise floor: a top-vs-bottom gap counts only at 8 or more for 30 vs 30, 13 or more for 90 vs 90, 19 or more for 180 vs 180. (2) The `event` label agreed only 75% between the two passes, so read event gaps with care. (3) Era confound: wendy's bottom 30 are 24 November + 6 October uploads (her November collapse), peakz's bottom 30 hold 14 June uploads, bolt's top 30 hold 16 November uploads, musicmedia's bottom 30 hold 13 November uploads: for those channels a top-vs-bottom gap can be an era, not a cause. (4) The mix table (section 4) is the share of each channel's 60 sampled Shorts (best 30 + worst 30), not of all its uploads.

## 1. Agreement between pass 1 (rows in views order) and pass 2 (shuffled)

| field | same label | of | share |
|---|---|---|---|
| subject | 524 | 566 | 93% |
| lane | 520 | 566 | 92% |
| event | 423 | 566 | 75% |
| feeling | 471 | 566 | 83% |
| stranger | 464 | 566 | 82% |

## 2. Competitors: top 30 vs bottom 30

### peakz: top 30 vs bottom 30

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 11 | 9 | +2 |
| subject | pronoun | 6 | 7 | -1 |
| subject | role | 7 | 8 | -1 |
| subject | thing | 6 | 5 | +1 |
| fame | - | 19 | 21 | -2 |
| fame | mega | 3 | 4 | -1 |
| fame | mid | 8 | 5 | +3 |
| lane | business | 7 | 5 | +2 |
| lane | film-tv | 3 | 4 | -1 |
| lane | history-news | 4 | 0 | +4 |
| lane | ordinary | 8 | 12 | -4 |
| lane | other | 3 | 4 | -1 |
| lane | sports | 5 | 5 | +0 |
| event | confront | 1 | 6 | -5 |
| event | feat | 15 | 3 | +12 |
| event | funny | 3 | 4 | -1 |
| event | kind-act | 1 | 2 | -1 |
| event | other | 2 | 9 | -7 |
| event | reveal | 8 | 5 | +3 |
| feeling | shock | 29 | 28 | +1 |
| feeling | touched | 1 | 2 | -1 |
| outcome_told | no | 18 | 15 | +3 |
| outcome_told | yes | 12 | 15 | -3 |
| watchable | no | 12 | 8 | +4 |
| watchable | yes | 18 | 22 | -4 |
| stranger | no | 1 | 3 | -2 |
| stranger | yes | 29 | 27 | +2 |

### bolt: top 30 vs bottom 30

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 3 | 3 | +0 |
| subject | pronoun | 13 | 16 | -3 |
| subject | role | 7 | 3 | +4 |
| subject | thing | 7 | 8 | -1 |
| fame | - | 27 | 27 | +0 |
| fame | mega | 3 | 1 | +2 |
| lane | film-tv | 1 | 4 | -3 |
| lane | ordinary | 10 | 16 | -6 |
| lane | other | 2 | 2 | +0 |
| lane | sports | 14 | 6 | +8 |
| event | confront | 4 | 1 | +3 |
| event | feat | 9 | 12 | -3 |
| event | funny | 2 | 2 | +0 |
| event | kind-act | 4 | 5 | -1 |
| event | other | 6 | 7 | -1 |
| event | wound | 2 | 2 | +0 |
| feeling | mixed | 5 | 4 | +1 |
| feeling | shock | 18 | 19 | -1 |
| feeling | touched | 5 | 6 | -1 |
| outcome_told | no | 24 | 22 | +2 |
| outcome_told | yes | 6 | 8 | -2 |
| watchable | no | 5 | 4 | +1 |
| watchable | yes | 25 | 26 | -1 |
| stranger | no | 1 | 2 | -1 |
| stranger | yes | 29 | 28 | +1 |

### wendy: top 30 vs bottom 30

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 15 | 4 | +11 |
| subject | pronoun | 7 | 9 | -2 |
| subject | role | 3 | 11 | -8 |
| subject | thing | 5 | 6 | -1 |
| fame | - | 15 | 26 | -11 |
| fame | mega | 13 | 3 | +10 |
| fame | mid | 2 | 1 | +1 |
| lane | music | 3 | 1 | +2 |
| lane | ordinary | 11 | 20 | -9 |
| lane | sports | 11 | 7 | +4 |
| lane | streamer | 3 | 0 | +3 |
| event | funny | 3 | 0 | +3 |
| event | kind-act | 13 | 19 | -6 |
| event | loss | 2 | 1 | +1 |
| event | other | 4 | 8 | -4 |
| event | reveal | 5 | 0 | +5 |
| feeling | curious | 4 | 0 | +4 |
| feeling | shock | 5 | 0 | +5 |
| feeling | touched | 16 | 30 | -14 |
| outcome_told | no | 12 | 12 | +0 |
| outcome_told | yes | 18 | 18 | +0 |
| watchable | no | 13 | 13 | +0 |
| watchable | yes | 17 | 17 | +0 |
| stranger | no | 11 | 3 | +8 |
| stranger | yes | 19 | 27 | -8 |

### hallofgame: top 30 vs bottom 30

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 16 | 13 | +3 |
| subject | none | 0 | 3 | -3 |
| subject | pronoun | 6 | 4 | +2 |
| subject | role | 6 | 4 | +2 |
| subject | thing | 2 | 6 | -4 |
| fame | - | 14 | 17 | -3 |
| fame | mega | 5 | 10 | -5 |
| fame | mid | 11 | 3 | +8 |
| lane | other | 1 | 6 | -5 |
| lane | sports | 26 | 23 | +3 |
| event | confront | 4 | 3 | +1 |
| event | feat | 1 | 7 | -6 |
| event | funny | 17 | 6 | +11 |
| event | nostalgia | 1 | 2 | -1 |
| event | other | 5 | 7 | -2 |
| event | reveal | 1 | 2 | -1 |
| feeling | curious | 2 | 2 | +0 |
| feeling | funny | 20 | 11 | +9 |
| feeling | hype | 0 | 5 | -5 |
| feeling | sad | 3 | 3 | +0 |
| feeling | shock | 3 | 4 | -1 |
| feeling | touched | 2 | 4 | -2 |
| outcome_told | no | 11 | 11 | +0 |
| outcome_told | yes | 19 | 19 | +0 |
| watchable | no | 6 | 9 | -3 |
| watchable | yes | 24 | 21 | +3 |
| stranger | no | 18 | 5 | +13 |
| stranger | yes | 12 | 25 | -13 |

### ilovebasketball: top 30 vs bottom 30

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 18 | 18 | +0 |
| subject | role | 10 | 6 | +4 |
| subject | thing | 2 | 4 | -2 |
| fame | - | 12 | 12 | +0 |
| fame | mega | 4 | 1 | +3 |
| fame | mid | 14 | 17 | -3 |
| lane | sports | 30 | 26 | +4 |
| event | confront | 2 | 2 | +0 |
| event | feat | 2 | 3 | -1 |
| event | funny | 12 | 12 | +0 |
| event | kind-act | 3 | 2 | +1 |
| event | other | 5 | 10 | -5 |
| event | reveal | 5 | 1 | +4 |
| feeling | curious | 4 | 1 | +3 |
| feeling | funny | 17 | 16 | +1 |
| feeling | sad | 1 | 4 | -3 |
| feeling | shock | 5 | 4 | +1 |
| feeling | touched | 3 | 2 | +1 |
| outcome_told | no | 11 | 11 | +0 |
| outcome_told | yes | 19 | 19 | +0 |
| watchable | no | 8 | 13 | -5 |
| watchable | yes | 22 | 17 | +5 |
| stranger | no | 14 | 19 | -5 |
| stranger | yes | 16 | 11 | +5 |

### musicmedia: top 30 vs bottom 30

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 15 | 20 | -5 |
| subject | pronoun | 5 | 3 | +2 |
| subject | role | 3 | 3 | +0 |
| subject | thing | 6 | 3 | +3 |
| fame | - | 15 | 10 | +5 |
| fame | mega | 5 | 9 | -4 |
| fame | mid | 10 | 11 | -1 |
| lane | gaming | 0 | 3 | -3 |
| lane | music | 25 | 21 | +4 |
| lane | other | 3 | 2 | +1 |
| lane | streamer | 2 | 1 | +1 |
| event | confront | 5 | 3 | +2 |
| event | feat | 1 | 4 | -3 |
| event | funny | 4 | 6 | -2 |
| event | kind-act | 2 | 1 | +1 |
| event | nostalgia | 2 | 4 | -2 |
| event | other | 11 | 7 | +4 |
| event | reveal | 4 | 4 | +0 |
| feeling | curious | 2 | 2 | +0 |
| feeling | funny | 6 | 6 | +0 |
| feeling | hype | 2 | 5 | -3 |
| feeling | sad | 3 | 2 | +1 |
| feeling | shock | 12 | 8 | +4 |
| feeling | touched | 5 | 6 | -1 |
| outcome_told | no | 11 | 13 | -2 |
| outcome_told | yes | 19 | 17 | +2 |
| watchable | no | 18 | 18 | +0 |
| watchable | yes | 12 | 12 | +0 |
| stranger | no | 12 | 14 | -2 |
| stranger | yes | 18 | 16 | +2 |

### story channels pooled (bolt, peakz, wendy): top 90 vs bottom 90

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 29 | 16 | +13 |
| subject | pronoun | 26 | 32 | -6 |
| subject | role | 17 | 22 | -5 |
| subject | thing | 18 | 19 | -1 |
| fame | - | 61 | 74 | -13 |
| fame | mega | 19 | 8 | +11 |
| fame | mid | 10 | 8 | +2 |
| lane | business | 7 | 8 | -1 |
| lane | film-tv | 4 | 8 | -4 |
| lane | history-news | 7 | 0 | +7 |
| lane | music | 3 | 1 | +2 |
| lane | ordinary | 29 | 48 | -19 |
| lane | other | 5 | 6 | -1 |
| lane | sports | 30 | 18 | +12 |
| lane | streamer | 4 | 0 | +4 |
| event | comeback | 1 | 2 | -1 |
| event | confront | 5 | 7 | -2 |
| event | feat | 25 | 16 | +9 |
| event | funny | 8 | 6 | +2 |
| event | kind-act | 18 | 26 | -8 |
| event | loss | 2 | 2 | +0 |
| event | nostalgia | 3 | 0 | +3 |
| event | other | 12 | 24 | -12 |
| event | reveal | 14 | 5 | +9 |
| event | wound | 2 | 2 | +0 |
| feeling | curious | 4 | 0 | +4 |
| feeling | funny | 2 | 1 | +1 |
| feeling | hype | 3 | 0 | +3 |
| feeling | mixed | 5 | 4 | +1 |
| feeling | shock | 52 | 47 | +5 |
| feeling | touched | 22 | 38 | -16 |
| outcome_told | no | 54 | 49 | +5 |
| outcome_told | yes | 36 | 41 | -5 |
| watchable | no | 30 | 25 | +5 |
| watchable | yes | 60 | 65 | -5 |
| stranger | no | 13 | 8 | +5 |
| stranger | yes | 77 | 82 | -5 |

### clip channels pooled (hallofgame, musicmedia, ilovebasketball): top 90 vs bottom 90

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 49 | 51 | -2 |
| subject | none | 1 | 6 | -5 |
| subject | pronoun | 11 | 7 | +4 |
| subject | role | 19 | 13 | +6 |
| subject | thing | 10 | 13 | -3 |
| fame | - | 41 | 39 | +2 |
| fame | mega | 14 | 20 | -6 |
| fame | mid | 35 | 31 | +4 |
| lane | gaming | 2 | 3 | -1 |
| lane | music | 26 | 23 | +3 |
| lane | other | 4 | 10 | -6 |
| lane | sports | 56 | 50 | +6 |
| lane | streamer | 2 | 2 | +0 |
| event | confront | 11 | 8 | +3 |
| event | feat | 4 | 14 | -10 |
| event | funny | 33 | 24 | +9 |
| event | kind-act | 5 | 4 | +1 |
| event | nostalgia | 4 | 6 | -2 |
| event | other | 21 | 24 | -3 |
| event | reveal | 10 | 7 | +3 |
| event | wound | 2 | 1 | +1 |
| feeling | curious | 8 | 5 | +3 |
| feeling | funny | 43 | 33 | +10 |
| feeling | hype | 2 | 12 | -10 |
| feeling | sad | 7 | 9 | -2 |
| feeling | shock | 20 | 16 | +4 |
| feeling | touched | 10 | 12 | -2 |
| outcome_told | no | 33 | 35 | -2 |
| outcome_told | yes | 57 | 55 | +2 |
| watchable | no | 32 | 40 | -8 |
| watchable | yes | 58 | 50 | +8 |
| stranger | no | 44 | 38 | +6 |
| stranger | yes | 46 | 52 | -6 |

### all six pooled: top 180 vs bottom 180

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 78 | 67 | +11 |
| subject | none | 1 | 7 | -6 |
| subject | pronoun | 37 | 39 | -2 |
| subject | role | 36 | 35 | +1 |
| subject | thing | 28 | 32 | -4 |
| fame | - | 102 | 113 | -11 |
| fame | mega | 33 | 28 | +5 |
| fame | mid | 45 | 39 | +6 |
| lane | business | 7 | 8 | -1 |
| lane | film-tv | 4 | 8 | -4 |
| lane | gaming | 3 | 4 | -1 |
| lane | history-news | 7 | 0 | +7 |
| lane | music | 29 | 24 | +5 |
| lane | ordinary | 29 | 50 | -21 |
| lane | other | 9 | 16 | -7 |
| lane | sports | 86 | 68 | +18 |
| lane | streamer | 6 | 2 | +4 |
| event | comeback | 1 | 3 | -2 |
| event | confront | 16 | 15 | +1 |
| event | feat | 29 | 30 | -1 |
| event | funny | 41 | 30 | +11 |
| event | kind-act | 23 | 30 | -7 |
| event | loss | 2 | 3 | -1 |
| event | nostalgia | 7 | 6 | +1 |
| event | other | 33 | 48 | -15 |
| event | reveal | 24 | 12 | +12 |
| event | wound | 4 | 3 | +1 |
| feeling | curious | 12 | 5 | +7 |
| feeling | funny | 45 | 34 | +11 |
| feeling | hype | 5 | 12 | -7 |
| feeling | mixed | 5 | 5 | +0 |
| feeling | sad | 9 | 9 | +0 |
| feeling | shock | 72 | 63 | +9 |
| feeling | touched | 32 | 50 | -18 |
| outcome_told | no | 87 | 84 | +3 |
| outcome_told | yes | 93 | 96 | -3 |
| watchable | no | 62 | 65 | -3 |
| watchable | yes | 118 | 115 | +3 |
| stranger | no | 57 | 46 | +11 |
| stranger | yes | 123 | 134 | -11 |

## 3. AW: each label value against views

### AW 2026, Jun-Jul (matured): n 42, 1M+ 9 (21%), 500K+ 16 (38%), median 163,690

| field | value | n | 1M+ | 500K+ | median views |
|---|---|---|---|---|---|
| subject | named | 40 | 9 (22%) | 16 (40%) | 248,937 |
| subject | pronoun | 2 | 0 (0%) | 0 (0%) | 76,209 |
| fame | - | 2 | 0 (0%) | 0 (0%) | 76,209 |
| fame | mega | 39 | 8 (21%) | 15 (38%) | 168,323 |
| fame | mid | 1 | 1 (100%) | 1 (100%) | 1,686,407 |
| lane | film-tv | 3 | 0 (0%) | 0 (0%) | 79,880 |
| lane | music | 29 | 8 (28%) | 15 (52%) | 521,791 |
| lane | other | 1 | 0 (0%) | 0 (0%) | 95,270 |
| lane | sports | 5 | 0 (0%) | 0 (0%) | 34,236 |
| lane | streamer | 4 | 1 (25%) | 1 (25%) | 212,654 |
| event | confront | 6 | 3 (50%) | 5 (83%) | 941,568 |
| event | feat | 1 | 0 (0%) | 0 (0%) | 13,852 |
| event | kind-act | 2 | 0 (0%) | 1 (50%) | 396,431 |
| event | loss | 5 | 1 (20%) | 2 (40%) | 128,398 |
| event | other | 3 | 0 (0%) | 0 (0%) | 329,552 |
| event | reveal | 11 | 2 (18%) | 5 (45%) | 168,323 |
| event | wound | 14 | 3 (21%) | 3 (21%) | 99,142 |
| feeling | hype | 1 | 0 (0%) | 0 (0%) | 439,652 |
| feeling | mixed | 9 | 0 (0%) | 3 (33%) | 168,323 |
| feeling | sad | 21 | 6 (29%) | 9 (43%) | 329,552 |
| feeling | shock | 7 | 2 (29%) | 2 (29%) | 93,234 |
| feeling | touched | 4 | 1 (25%) | 2 (50%) | 396,431 |
| outcome_told | no | 19 | 3 (16%) | 6 (32%) | 93,234 |
| outcome_told | yes | 23 | 6 (26%) | 10 (43%) | 431,849 |
| watchable | no | 38 | 7 (18%) | 14 (37%) | 163,690 |
| watchable | yes | 4 | 2 (50%) | 2 (50%) | 636,867 |
| stranger | no | 39 | 9 (23%) | 16 (41%) | 329,552 |
| stranger | yes | 3 | 0 (0%) | 0 (0%) | 57,149 |

### AW 2026, Aug - 28 Nov (matured): n 70, 1M+ 5 (7%), 500K+ 11 (16%), median 75,416

| field | value | n | 1M+ | 500K+ | median views |
|---|---|---|---|---|---|
| subject | named | 68 | 5 (7%) | 11 (16%) | 80,121 |
| subject | pronoun | 2 | 0 (0%) | 0 (0%) | 14,599 |
| fame | - | 2 | 0 (0%) | 0 (0%) | 14,599 |
| fame | mega | 51 | 3 (6%) | 8 (16%) | 82,799 |
| fame | mid | 17 | 2 (12%) | 3 (18%) | 50,069 |
| lane | business | 2 | 0 (0%) | 0 (0%) | 28,112 |
| lane | film-tv | 12 | 1 (8%) | 1 (8%) | 41,197 |
| lane | gaming | 3 | 0 (0%) | 0 (0%) | 119,815 |
| lane | history-news | 2 | 0 (0%) | 0 (0%) | 20,012 |
| lane | music | 36 | 3 (8%) | 8 (22%) | 104,707 |
| lane | ordinary | 1 | 0 (0%) | 0 (0%) | 19,696 |
| lane | other | 2 | 1 (50%) | 1 (50%) | 646,668 |
| lane | sports | 11 | 0 (0%) | 1 (9%) | 50,069 |
| lane | streamer | 1 | 0 (0%) | 0 (0%) | 73,389 |
| event | comeback | 4 | 0 (0%) | 1 (25%) | 159,692 |
| event | confront | 8 | 0 (0%) | 0 (0%) | 25,575 |
| event | feat | 1 | 0 (0%) | 0 (0%) | 50,069 |
| event | funny | 1 | 0 (0%) | 0 (0%) | 119,815 |
| event | kind-act | 6 | 0 (0%) | 2 (33%) | 251,120 |
| event | loss | 7 | 1 (14%) | 2 (29%) | 187,951 |
| event | other | 1 | 0 (0%) | 0 (0%) | 27,116 |
| event | reveal | 21 | 1 (5%) | 2 (10%) | 54,035 |
| event | wound | 21 | 3 (14%) | 4 (19%) | 44,246 |
| feeling | angry | 1 | 0 (0%) | 0 (0%) | 19,696 |
| feeling | funny | 4 | 0 (0%) | 0 (0%) | 56,567 |
| feeling | hype | 3 | 0 (0%) | 0 (0%) | 82,799 |
| feeling | mixed | 10 | 0 (0%) | 2 (20%) | 33,013 |
| feeling | sad | 34 | 4 (12%) | 6 (18%) | 82,524 |
| feeling | shock | 10 | 1 (10%) | 1 (10%) | 97,181 |
| feeling | touched | 8 | 0 (0%) | 2 (25%) | 251,120 |
| outcome_told | no | 34 | 1 (3%) | 3 (9%) | 63,712 |
| outcome_told | yes | 36 | 4 (11%) | 8 (22%) | 80,121 |
| watchable | no | 61 | 5 (8%) | 11 (18%) | 73,389 |
| watchable | yes | 9 | 0 (0%) | 0 (0%) | 87,605 |
| stranger | no | 64 | 4 (6%) | 10 (16%) | 80,121 |
| stranger | yes | 6 | 1 (17%) | 1 (17%) | 55,769 |

### AW 2026, all from 1 Jun (matured): n 112, 1M+ 14 (12%), 500K+ 27 (24%), median 98,245

| field | value | n | 1M+ | 500K+ | median views |
|---|---|---|---|---|---|
| subject | named | 108 | 14 (13%) | 27 (25%) | 103,559 |
| subject | pronoun | 4 | 0 (0%) | 0 (0%) | 38,422 |
| fame | - | 4 | 0 (0%) | 0 (0%) | 38,422 |
| fame | mega | 90 | 11 (12%) | 23 (26%) | 105,524 |
| fame | mid | 18 | 3 (17%) | 4 (22%) | 77,087 |
| lane | business | 2 | 0 (0%) | 0 (0%) | 28,112 |
| lane | film-tv | 15 | 1 (7%) | 1 (7%) | 44,246 |
| lane | gaming | 3 | 0 (0%) | 0 (0%) | 119,815 |
| lane | history-news | 2 | 0 (0%) | 0 (0%) | 20,012 |
| lane | music | 65 | 11 (17%) | 23 (35%) | 134,054 |
| lane | ordinary | 1 | 0 (0%) | 0 (0%) | 19,696 |
| lane | other | 3 | 1 (33%) | 1 (33%) | 120,493 |
| lane | sports | 16 | 0 (0%) | 1 (6%) | 48,477 |
| lane | streamer | 5 | 1 (20%) | 1 (20%) | 73,389 |
| event | comeback | 4 | 0 (0%) | 1 (25%) | 159,692 |
| event | confront | 14 | 3 (21%) | 5 (36%) | 95,855 |
| event | feat | 2 | 0 (0%) | 0 (0%) | 31,960 |
| event | funny | 1 | 0 (0%) | 0 (0%) | 119,815 |
| event | kind-act | 8 | 0 (0%) | 3 (38%) | 251,120 |
| event | loss | 12 | 2 (17%) | 4 (33%) | 158,174 |
| event | other | 4 | 0 (0%) | 0 (0%) | 186,831 |
| event | reveal | 32 | 3 (9%) | 7 (22%) | 72,932 |
| event | wound | 35 | 6 (17%) | 7 (20%) | 79,880 |
| feeling | angry | 1 | 0 (0%) | 0 (0%) | 19,696 |
| feeling | funny | 4 | 0 (0%) | 0 (0%) | 56,567 |
| feeling | hype | 4 | 0 (0%) | 0 (0%) | 147,074 |
| feeling | mixed | 19 | 0 (0%) | 5 (26%) | 54,035 |
| feeling | sad | 55 | 10 (18%) | 15 (27%) | 103,014 |
| feeling | shock | 17 | 3 (18%) | 3 (18%) | 93,234 |
| feeling | touched | 12 | 1 (8%) | 4 (33%) | 251,120 |
| outcome_told | no | 53 | 4 (8%) | 9 (17%) | 75,190 |
| outcome_told | yes | 59 | 10 (17%) | 18 (31%) | 119,815 |
| watchable | no | 99 | 12 (12%) | 25 (25%) | 101,220 |
| watchable | yes | 13 | 2 (15%) | 2 (15%) | 87,605 |
| stranger | no | 103 | 13 (13%) | 26 (25%) | 104,105 |
| stranger | yes | 9 | 1 (11%) | 1 (11%) | 57,149 |

### AW 2024: n 94, 1M+ 40 (43%), 500K+ 51 (54%), median 690,589

| field | value | n | 1M+ | 500K+ | median views |
|---|---|---|---|---|---|
| subject | named | 35 | 18 (51%) | 23 (66%) | 1,174,294 |
| subject | pronoun | 2 | 2 (100%) | 2 (100%) | 6,059,120 |
| subject | role | 52 | 19 (37%) | 25 (48%) | 480,327 |
| subject | thing | 5 | 1 (20%) | 1 (20%) | 50,732 |
| fame | - | 59 | 22 (37%) | 28 (47%) | 467,259 |
| fame | mega | 17 | 7 (41%) | 11 (65%) | 859,745 |
| fame | mid | 18 | 11 (61%) | 12 (67%) | 1,418,327 |
| lane | business | 79 | 31 (39%) | 39 (49%) | 493,396 |
| lane | history-news | 4 | 3 (75%) | 4 (100%) | 2,186,252 |
| lane | other | 7 | 4 (57%) | 5 (71%) | 1,287,816 |
| lane | sports | 3 | 2 (67%) | 2 (67%) | 1,530,220 |
| lane | streamer | 1 | 0 (0%) | 1 (100%) | 950,126 |
| event | comeback | 1 | 0 (0%) | 0 (0%) | 74,722 |
| event | confront | 16 | 9 (56%) | 11 (69%) | 1,270,871 |
| event | feat | 18 | 10 (56%) | 11 (61%) | 1,822,823 |
| event | funny | 2 | 0 (0%) | 0 (0%) | 275,882 |
| event | kind-act | 2 | 0 (0%) | 1 (50%) | 490,308 |
| event | other | 11 | 5 (45%) | 7 (64%) | 998,442 |
| event | reveal | 40 | 15 (38%) | 20 (50%) | 483,396 |
| event | wound | 4 | 1 (25%) | 1 (25%) | 204,247 |
| feeling | curious | 48 | 19 (40%) | 27 (56%) | 680,128 |
| feeling | funny | 2 | 0 (0%) | 0 (0%) | 275,882 |
| feeling | hype | 30 | 13 (43%) | 16 (53%) | 904,935 |
| feeling | sad | 2 | 0 (0%) | 0 (0%) | 130,835 |
| feeling | shock | 11 | 7 (64%) | 7 (64%) | 2,027,689 |
| feeling | touched | 1 | 1 (100%) | 1 (100%) | 13,606,545 |
| outcome_told | no | 52 | 20 (38%) | 26 (50%) | 483,396 |
| outcome_told | yes | 42 | 20 (48%) | 25 (60%) | 992,079 |
| watchable | no | 52 | 16 (31%) | 23 (44%) | 442,912 |
| watchable | yes | 42 | 24 (57%) | 28 (67%) | 1,459,649 |
| stranger | no | 12 | 5 (42%) | 6 (50%) | 490,308 |
| stranger | yes | 82 | 35 (43%) | 45 (55%) | 727,739 |

## 4. Mix: what share of each sample carries each label

| event | peakz | bolt | wendy | hallofgame | ilovebasketball | musicmedia | AW 2026, Jun-Jul | AW 2026, Aug - 28 Nov | AW 2026, all from 1 Jun | AW 2024 |
|---|---|---|---|---|---|---|---|---|---|---|
| comeback | 2% | 2% | 2% | 2% | 0% | 0% | 0% | 6% | 4% | 1% |
| confront | 12% | 8% | 0% | 12% | 7% | 13% | 14% | 11% | 12% | 17% |
| feat | 30% | 35% | 3% | 13% | 8% | 8% | 2% | 1% | 2% | 19% |
| funny | 12% | 7% | 5% | 38% | 40% | 17% | 0% | 1% | 1% | 2% |
| kind-act | 5% | 15% | 53% | 2% | 8% | 5% | 5% | 9% | 7% | 2% |
| loss | 0% | 2% | 5% | 2% | 0% | 0% | 12% | 10% | 11% | 0% |
| nostalgia | 0% | 2% | 3% | 5% | 2% | 10% | 0% | 0% | 0% | 0% |
| other | 18% | 22% | 20% | 20% | 25% | 30% | 7% | 1% | 4% | 12% |
| reveal | 22% | 2% | 8% | 5% | 10% | 13% | 26% | 30% | 29% | 43% |
| wound | 0% | 7% | 0% | 2% | 0% | 3% | 33% | 30% | 31% | 4% |

| feeling | peakz | bolt | wendy | hallofgame | ilovebasketball | musicmedia | AW 2026, Jun-Jul | AW 2026, Aug - 28 Nov | AW 2026, all from 1 Jun | AW 2024 |
|---|---|---|---|---|---|---|---|---|---|---|
| angry | 0% | 0% | 0% | 2% | 0% | 2% | 0% | 1% | 1% | 0% |
| curious | 0% | 0% | 7% | 7% | 8% | 7% | 0% | 0% | 0% | 51% |
| funny | 0% | 2% | 3% | 52% | 55% | 20% | 0% | 6% | 4% | 2% |
| hype | 0% | 2% | 3% | 8% | 3% | 12% | 2% | 4% | 4% | 32% |
| mixed | 0% | 15% | 0% | 0% | 2% | 0% | 21% | 14% | 17% | 0% |
| sad | 0% | 2% | 2% | 10% | 8% | 8% | 50% | 49% | 49% | 2% |
| shock | 95% | 62% | 8% | 12% | 15% | 33% | 17% | 14% | 15% | 12% |
| touched | 5% | 18% | 77% | 10% | 8% | 18% | 10% | 11% | 11% | 1% |

| subject | peakz | bolt | wendy | hallofgame | ilovebasketball | musicmedia | AW 2026, Jun-Jul | AW 2026, Aug - 28 Nov | AW 2026, all from 1 Jun | AW 2024 |
|---|---|---|---|---|---|---|---|---|---|---|
| named | 33% | 10% | 32% | 48% | 60% | 58% | 95% | 97% | 96% | 37% |
| none | 2% | 0% | 0% | 5% | 3% | 3% | 0% | 0% | 0% | 0% |
| pronoun | 22% | 48% | 27% | 17% | 0% | 13% | 5% | 3% | 4% | 2% |
| role | 25% | 17% | 23% | 17% | 27% | 10% | 0% | 0% | 0% | 55% |
| thing | 18% | 25% | 18% | 13% | 10% | 15% | 0% | 0% | 0% | 5% |

| fame | peakz | bolt | wendy | hallofgame | ilovebasketball | musicmedia | AW 2026, Jun-Jul | AW 2026, Aug - 28 Nov | AW 2026, all from 1 Jun | AW 2024 |
|---|---|---|---|---|---|---|---|---|---|---|
| - | 67% | 90% | 68% | 52% | 40% | 42% | 5% | 3% | 4% | 63% |
| mega | 12% | 7% | 27% | 25% | 8% | 23% | 93% | 73% | 80% | 18% |
| mid | 22% | 3% | 5% | 23% | 52% | 35% | 2% | 24% | 16% | 19% |

| outcome_told | peakz | bolt | wendy | hallofgame | ilovebasketball | musicmedia | AW 2026, Jun-Jul | AW 2026, Aug - 28 Nov | AW 2026, all from 1 Jun | AW 2024 |
|---|---|---|---|---|---|---|---|---|---|---|
| no | 55% | 77% | 40% | 37% | 37% | 40% | 45% | 49% | 47% | 55% |
| yes | 45% | 23% | 60% | 63% | 63% | 60% | 55% | 51% | 53% | 45% |

| watchable | peakz | bolt | wendy | hallofgame | ilovebasketball | musicmedia | AW 2026, Jun-Jul | AW 2026, Aug - 28 Nov | AW 2026, all from 1 Jun | AW 2024 |
|---|---|---|---|---|---|---|---|---|---|---|
| no | 33% | 15% | 43% | 25% | 35% | 60% | 90% | 87% | 88% | 55% |
| yes | 67% | 85% | 57% | 75% | 65% | 40% | 10% | 13% | 12% | 45% |

| stranger | peakz | bolt | wendy | hallofgame | ilovebasketball | musicmedia | AW 2026, Jun-Jul | AW 2026, Aug - 28 Nov | AW 2026, all from 1 Jun | AW 2024 |
|---|---|---|---|---|---|---|---|---|---|---|
| no | 7% | 5% | 23% | 38% | 55% | 43% | 93% | 91% | 92% | 13% |
| yes | 93% | 95% | 77% | 62% | 45% | 57% | 7% | 9% | 8% | 87% |

