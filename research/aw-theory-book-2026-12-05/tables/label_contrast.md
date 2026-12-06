# Do title-level labels separate winners from losers inside a channel?

**SUPERSEDED by tables/label_contrast2.md (5 Dec).** In this pass the rows were shown to the labellers in views order (top 30 then bottom 30), so rank could leak into the labels. The `form` and `stranger` columns here are NOT to be cited; the blind re-run replaced them.

Source: tables/labels_A.tsv, labels_B.tsv, labels_C.tsv (hand labels from the TITLE ONLY, by Sonnet workers who did not see the views; sample from tools/label_sample.py: competitors = best 30 and worst 30 matured Shorts of the last 180 d; AW = every matured Short from 2026-06-01 and every 2024 Short).

Labels: subject (named / pronoun / role / thing / none); fame (mega / mid, named only); lane; event (kind-act, feat, comeback, confront, loss, wound, reveal, funny, nostalgia, other); feeling (touched, sad, shock, funny, hype, curious, mixed); form (open, statement, why-how, question, fragment); stranger (yes = the situation is clear and interesting to someone who knows nobody in the title).

A title is not the video: these labels say what the Short PROMISES, not how it is cut.

## bolt: top 30 (median 11,327,730) vs bottom 30 (median 89,325)

| field | value | in top 30 | in bottom 30 | gap |
|---|---|---|---|---|
| subject | named | 4 | 2 | +2 |
| subject | pronoun | 15 | 19 | -4 |
| subject | role | 5 | 4 | +1 |
| subject | thing | 6 | 5 | +1 |
| fame | - | 26 | 28 | -2 |
| lane | film-tv | 1 | 4 | -3 |
| lane | ordinary | 8 | 15 | -7 |
| lane | other | 4 | 2 | +2 |
| lane | sports | 14 | 6 | +8 |
| lane | streamer | 2 | 2 | +0 |
| event | comeback | 2 | 2 | +0 |
| event | confront | 3 | 1 | +2 |
| event | feat | 10 | 9 | +1 |
| event | funny | 2 | 3 | -1 |
| event | kind-act | 2 | 2 | +0 |
| event | other | 7 | 10 | -3 |
| event | wound | 3 | 2 | +1 |
| feeling | mixed | 4 | 2 | +2 |
| feeling | shock | 17 | 19 | -2 |
| feeling | touched | 6 | 8 | -2 |
| form | open | 28 | 13 | +15 |
| form | statement | 0 | 14 | -14 |
| stranger | no | 5 | 4 | +1 |
| stranger | yes | 25 | 26 | -1 |

## peakz: top 30 (median 23,029,469) vs bottom 30 (median 145,760)

| field | value | in top 30 | in bottom 30 | gap |
|---|---|---|---|---|
| subject | named | 11 | 10 | +1 |
| subject | pronoun | 6 | 7 | -1 |
| subject | role | 6 | 8 | -2 |
| subject | thing | 7 | 4 | +3 |
| fame | - | 19 | 20 | -1 |
| fame | mega | 2 | 3 | -1 |
| fame | mid | 9 | 7 | +2 |
| lane | business | 7 | 6 | +1 |
| lane | film-tv | 3 | 4 | -1 |
| lane | history-news | 5 | 1 | +4 |
| lane | ordinary | 8 | 9 | -1 |
| lane | other | 2 | 3 | -1 |
| lane | sports | 5 | 5 | +0 |
| event | confront | 0 | 7 | -7 |
| event | feat | 17 | 6 | +11 |
| event | funny | 1 | 4 | -3 |
| event | kind-act | 1 | 3 | -2 |
| event | other | 2 | 5 | -3 |
| event | reveal | 8 | 5 | +3 |
| feeling | curious | 5 | 0 | +5 |
| feeling | mixed | 1 | 3 | -2 |
| feeling | shock | 22 | 25 | -3 |
| form | fragment | 2 | 3 | -1 |
| form | open | 3 | 4 | -1 |
| form | question | 4 | 3 | +1 |
| form | statement | 14 | 17 | -3 |
| form | why-how | 7 | 3 | +4 |
| stranger | no | 4 | 6 | -2 |
| stranger | yes | 26 | 24 | +2 |

## wendy: top 30 (median 17,204,345) vs bottom 30 (median 65,167)

| field | value | in top 30 | in bottom 30 | gap |
|---|---|---|---|---|
| subject | named | 15 | 3 | +12 |
| subject | pronoun | 7 | 9 | -2 |
| subject | role | 3 | 13 | -10 |
| subject | thing | 5 | 5 | +0 |
| fame | - | 15 | 27 | -12 |
| fame | mega | 14 | 3 | +11 |
| lane | music | 3 | 1 | +2 |
| lane | ordinary | 10 | 21 | -11 |
| lane | sports | 11 | 6 | +5 |
| event | kind-act | 15 | 21 | -6 |
| event | other | 5 | 6 | -1 |
| feeling | curious | 7 | 2 | +5 |
| feeling | hype | 2 | 2 | +0 |
| feeling | shock | 4 | 0 | +4 |
| feeling | touched | 15 | 26 | -11 |
| form | fragment | 12 | 15 | -3 |
| form | statement | 11 | 15 | -4 |
| form | why-how | 5 | 0 | +5 |
| stranger | no | 18 | 10 | +8 |
| stranger | yes | 12 | 20 | -8 |

## hallofgame: top 30 (median 4,891,728) vs bottom 30 (median 160,922)

| field | value | in top 30 | in bottom 30 | gap |
|---|---|---|---|---|
| subject | named | 23 | 13 | +10 |
| subject | none | 0 | 4 | -4 |
| subject | pronoun | 5 | 4 | +1 |
| subject | role | 1 | 4 | -3 |
| subject | thing | 1 | 5 | -4 |
| fame | - | 7 | 17 | -10 |
| fame | mega | 5 | 10 | -5 |
| fame | mid | 18 | 3 | +15 |
| lane | sports | 29 | 26 | +3 |
| event | confront | 6 | 3 | +3 |
| event | feat | 1 | 8 | -7 |
| event | funny | 12 | 5 | +7 |
| event | kind-act | 1 | 3 | -2 |
| event | other | 6 | 6 | +0 |
| feeling | funny | 19 | 10 | +9 |
| feeling | hype | 2 | 4 | -2 |
| feeling | sad | 3 | 3 | +0 |
| feeling | shock | 3 | 6 | -3 |
| feeling | touched | 2 | 5 | -3 |
| form | fragment | 3 | 2 | +1 |
| form | open | 4 | 0 | +4 |
| form | question | 3 | 2 | +1 |
| form | statement | 20 | 24 | -4 |
| stranger | no | 23 | 9 | +14 |
| stranger | yes | 7 | 21 | -14 |

## musicmedia: top 30 (median 7,187,660) vs bottom 30 (median 259,247)

| field | value | in top 30 | in bottom 30 | gap |
|---|---|---|---|---|
| subject | named | 15 | 18 | -3 |
| subject | none | 2 | 2 | +0 |
| subject | pronoun | 6 | 3 | +3 |
| subject | role | 1 | 3 | -2 |
| subject | thing | 6 | 4 | +2 |
| fame | - | 15 | 12 | +3 |
| fame | mega | 5 | 9 | -4 |
| fame | mid | 10 | 9 | +1 |
| lane | gaming | 0 | 4 | -4 |
| lane | music | 24 | 20 | +4 |
| lane | ordinary | 1 | 4 | -3 |
| event | confront | 5 | 3 | +2 |
| event | feat | 4 | 5 | -1 |
| event | funny | 7 | 6 | +1 |
| event | kind-act | 2 | 2 | +0 |
| event | nostalgia | 2 | 2 | +0 |
| event | other | 6 | 8 | -2 |
| event | reveal | 3 | 2 | +1 |
| feeling | funny | 11 | 7 | +4 |
| feeling | hype | 2 | 5 | -3 |
| feeling | sad | 3 | 3 | +0 |
| feeling | shock | 8 | 9 | -1 |
| feeling | touched | 5 | 5 | +0 |
| form | fragment | 2 | 4 | -2 |
| form | open | 7 | 6 | +1 |
| form | question | 5 | 2 | +3 |
| form | statement | 15 | 17 | -2 |
| stranger | no | 16 | 16 | +0 |
| stranger | yes | 14 | 14 | +0 |

## ilovebasketball: top 30 (median 11,682,154) vs bottom 30 (median 428,858)

| field | value | in top 30 | in bottom 30 | gap |
|---|---|---|---|---|
| subject | named | 18 | 18 | +0 |
| subject | role | 10 | 5 | +5 |
| subject | thing | 2 | 6 | -4 |
| fame | - | 12 | 12 | +0 |
| fame | mega | 4 | 3 | +1 |
| fame | mid | 14 | 15 | -1 |
| lane | sports | 29 | 27 | +2 |
| event | confront | 1 | 3 | -2 |
| event | feat | 4 | 5 | -1 |
| event | funny | 12 | 11 | +1 |
| event | kind-act | 3 | 1 | +2 |
| event | other | 3 | 5 | -2 |
| event | reveal | 6 | 1 | +5 |
| event | wound | 1 | 3 | -2 |
| feeling | curious | 4 | 0 | +4 |
| feeling | funny | 18 | 17 | +1 |
| feeling | sad | 1 | 5 | -4 |
| feeling | shock | 4 | 5 | -1 |
| feeling | touched | 3 | 2 | +1 |
| form | fragment | 3 | 2 | +1 |
| form | question | 3 | 2 | +1 |
| form | statement | 21 | 21 | +0 |
| form | why-how | 3 | 5 | -2 |
| stranger | no | 15 | 19 | -4 |
| stranger | yes | 15 | 11 | +4 |

## All competitors pooled: top 180 vs bottom 180

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 86 | 64 | +22 |
| subject | none | 2 | 8 | -6 |
| subject | pronoun | 39 | 42 | -3 |
| subject | role | 26 | 37 | -11 |
| subject | thing | 27 | 29 | -2 |
| fame | - | 94 | 116 | -22 |
| fame | mega | 32 | 29 | +3 |
| fame | mid | 54 | 35 | +19 |
| lane | business | 7 | 8 | -1 |
| lane | film-tv | 4 | 8 | -4 |
| lane | gaming | 2 | 5 | -3 |
| lane | history-news | 7 | 1 | +6 |
| lane | music | 27 | 22 | +5 |
| lane | ordinary | 28 | 50 | -22 |
| lane | other | 10 | 9 | +1 |
| lane | sports | 88 | 71 | +17 |
| lane | streamer | 7 | 6 | +1 |
| event | comeback | 3 | 4 | -1 |
| event | confront | 17 | 17 | +0 |
| event | feat | 38 | 34 | +4 |
| event | funny | 36 | 29 | +7 |
| event | kind-act | 24 | 32 | -8 |
| event | loss | 1 | 4 | -3 |
| event | nostalgia | 3 | 4 | -1 |
| event | other | 29 | 40 | -11 |
| event | reveal | 22 | 9 | +13 |
| event | wound | 7 | 7 | +0 |
| feeling | curious | 18 | 5 | +13 |
| feeling | funny | 49 | 35 | +14 |
| feeling | hype | 9 | 12 | -3 |
| feeling | mixed | 6 | 5 | +1 |
| feeling | sad | 9 | 12 | -3 |
| feeling | shock | 58 | 64 | -6 |
| feeling | touched | 31 | 47 | -16 |
| form | fragment | 22 | 29 | -7 |
| form | open | 44 | 23 | +21 |
| form | question | 17 | 9 | +8 |
| form | statement | 81 | 108 | -27 |
| form | why-how | 16 | 11 | +5 |
| stranger | no | 81 | 64 | +17 |
| stranger | yes | 99 | 116 | -17 |

## Story channels pooled (bolt, peakz, wendy): top 90 vs bottom 90

| field | value | in top | in bottom | gap |
|---|---|---|---|---|
| subject | named | 30 | 15 | +15 |
| subject | none | 0 | 1 | -1 |
| subject | pronoun | 28 | 35 | -7 |
| subject | role | 14 | 25 | -11 |
| subject | thing | 18 | 14 | +4 |
| fame | - | 60 | 75 | -15 |
| fame | mega | 18 | 7 | +11 |
| fame | mid | 12 | 8 | +4 |
| lane | business | 7 | 8 | -1 |
| lane | film-tv | 4 | 8 | -4 |
| lane | gaming | 1 | 1 | +0 |
| lane | history-news | 7 | 1 | +6 |
| lane | music | 3 | 1 | +2 |
| lane | ordinary | 26 | 45 | -19 |
| lane | other | 7 | 5 | +2 |
| lane | sports | 30 | 17 | +13 |
| lane | streamer | 5 | 4 | +1 |
| event | comeback | 3 | 3 | +0 |
| event | confront | 5 | 8 | -3 |
| event | feat | 29 | 16 | +13 |
| event | funny | 5 | 7 | -2 |
| event | kind-act | 18 | 26 | -8 |
| event | loss | 1 | 2 | -1 |
| event | other | 14 | 21 | -7 |
| event | reveal | 12 | 5 | +7 |
| event | wound | 3 | 2 | +1 |
| feeling | curious | 13 | 2 | +11 |
| feeling | funny | 1 | 1 | +0 |
| feeling | hype | 5 | 2 | +3 |
| feeling | mixed | 5 | 5 | +0 |
| feeling | sad | 2 | 1 | +1 |
| feeling | shock | 43 | 44 | -1 |
| feeling | touched | 21 | 35 | -14 |
| form | fragment | 14 | 21 | -7 |
| form | open | 33 | 17 | +16 |
| form | question | 6 | 3 | +3 |
| form | statement | 25 | 46 | -21 |
| form | why-how | 12 | 3 | +9 |
| stranger | no | 27 | 20 | +7 |
| stranger | yes | 63 | 70 | -7 |

## AW aw2026: n 112, 1M+ 14, 500K+ 27, median 98,245

| field | value | n | 1M+ | 500K+ | median views |
|---|---|---|---|---|---|
| subject | named | 108 | 14 (13%) | 27 (25%) | 103,559 |
| subject | pronoun | 3 | 0 (0%) | 0 (0%) | 57,149 |
| subject | role | 1 | 0 (0%) | 0 (0%) | 9,503 |
| fame | - | 4 | 0 (0%) | 0 (0%) | 38,422 |
| fame | mega | 85 | 10 (12%) | 21 (25%) | 103,014 |
| fame | mid | 23 | 4 (17%) | 6 (26%) | 104,105 |
| lane | business | 2 | 0 (0%) | 0 (0%) | 28,112 |
| lane | film-tv | 15 | 1 (7%) | 1 (7%) | 44,246 |
| lane | gaming | 3 | 0 (0%) | 0 (0%) | 119,815 |
| lane | history-news | 2 | 0 (0%) | 0 (0%) | 20,012 |
| lane | music | 65 | 11 (17%) | 23 (35%) | 134,054 |
| lane | ordinary | 2 | 0 (0%) | 0 (0%) | 38,422 |
| lane | other | 3 | 1 (33%) | 1 (33%) | 120,493 |
| lane | sports | 16 | 0 (0%) | 1 (6%) | 48,477 |
| lane | streamer | 4 | 1 (25%) | 1 (25%) | 220,774 |
| event | comeback | 3 | 0 (0%) | 1 (33%) | 211,350 |
| event | confront | 12 | 2 (17%) | 3 (25%) | 80,497 |
| event | feat | 6 | 0 (0%) | 0 (0%) | 47,089 |
| event | funny | 1 | 0 (0%) | 0 (0%) | 119,815 |
| event | kind-act | 8 | 1 (12%) | 4 (50%) | 459,998 |
| event | loss | 16 | 2 (12%) | 5 (31%) | 158,174 |
| event | other | 2 | 0 (0%) | 0 (0%) | 19,059 |
| event | reveal | 28 | 2 (7%) | 7 (25%) | 91,745 |
| event | wound | 36 | 7 (19%) | 7 (19%) | 78,662 |
| feeling | funny | 4 | 0 (0%) | 0 (0%) | 56,567 |
| feeling | hype | 4 | 0 (0%) | 0 (0%) | 147,074 |
| feeling | mixed | 13 | 1 (8%) | 5 (38%) | 49,010 |
| feeling | sad | 66 | 11 (17%) | 17 (26%) | 102,117 |
| feeling | shock | 13 | 1 (8%) | 1 (8%) | 90,257 |
| feeling | touched | 12 | 1 (8%) | 4 (33%) | 251,120 |
| form | fragment | 23 | 2 (9%) | 3 (13%) | 81,854 |
| form | open | 8 | 0 (0%) | 0 (0%) | 92,773 |
| form | question | 14 | 0 (0%) | 1 (7%) | 27,915 |
| form | statement | 48 | 11 (23%) | 19 (40%) | 178,137 |
| form | why-how | 19 | 1 (5%) | 4 (21%) | 101,220 |
| stranger | no | 77 | 8 (10%) | 17 (22%) | 93,234 |
| stranger | yes | 35 | 6 (17%) | 10 (29%) | 104,105 |

## AW aw2024: n 94, 1M+ 40, 500K+ 51, median 690,589

| field | value | n | 1M+ | 500K+ | median views |
|---|---|---|---|---|---|
| subject | named | 30 | 14 (47%) | 18 (60%) | 904,935 |
| subject | pronoun | 2 | 2 (100%) | 2 (100%) | 6,059,120 |
| subject | role | 57 | 23 (40%) | 29 (51%) | 521,544 |
| subject | thing | 5 | 1 (20%) | 2 (40%) | 228,703 |
| fame | - | 64 | 26 (41%) | 33 (52%) | 584,415 |
| fame | mega | 17 | 6 (35%) | 10 (59%) | 772,529 |
| fame | mid | 13 | 8 (62%) | 8 (62%) | 1,287,816 |
| lane | business | 81 | 34 (42%) | 42 (52%) | 647,286 |
| lane | history-news | 3 | 2 (67%) | 3 (100%) | 2,027,689 |
| lane | ordinary | 1 | 1 (100%) | 1 (100%) | 7,945,662 |
| lane | other | 2 | 1 (50%) | 1 (50%) | 643,908 |
| lane | sports | 6 | 2 (33%) | 3 (50%) | 400,715 |
| lane | streamer | 1 | 0 (0%) | 1 (100%) | 950,126 |
| event | confront | 17 | 9 (53%) | 11 (65%) | 1,129,741 |
| event | feat | 20 | 10 (50%) | 12 (60%) | 1,324,254 |
| event | funny | 5 | 2 (40%) | 2 (40%) | 323,062 |
| event | kind-act | 2 | 0 (0%) | 1 (50%) | 595,812 |
| event | other | 9 | 5 (56%) | 6 (67%) | 2,018,242 |
| event | reveal | 39 | 14 (36%) | 19 (49%) | 445,249 |
| event | wound | 2 | 0 (0%) | 0 (0%) | 130,835 |
| feeling | curious | 40 | 19 (48%) | 24 (60%) | 853,330 |
| feeling | funny | 6 | 2 (33%) | 2 (33%) | 302,724 |
| feeling | hype | 25 | 10 (40%) | 13 (52%) | 859,745 |
| feeling | sad | 1 | 0 (0%) | 0 (0%) | 20,055 |
| feeling | shock | 21 | 9 (43%) | 11 (52%) | 677,306 |
| feeling | touched | 1 | 0 (0%) | 1 (100%) | 698,229 |
| form | fragment | 41 | 14 (34%) | 18 (44%) | 282,581 |
| form | open | 2 | 0 (0%) | 0 (0%) | 256,551 |
| form | statement | 44 | 22 (50%) | 28 (64%) | 1,064,091 |
| form | why-how | 7 | 4 (57%) | 5 (71%) | 1,174,294 |
| stranger | no | 18 | 8 (44%) | 10 (56%) | 824,177 |
| stranger | yes | 76 | 32 (42%) | 41 (54%) | 680,128 |

## Mix: share of each sample by event and by feeling

| event | bolt | peakz | wendy | hallofgame | musicmedia | ilovebasketball | aw2026 | aw2024 |
|---|---|---|---|---|---|---|---|---|
| comeback | 7% | 2% | 2% | 2% | 0% | 0% | 3% | 0% |
| confront | 7% | 12% | 3% | 15% | 13% | 7% | 11% | 18% |
| feat | 32% | 38% | 5% | 15% | 15% | 15% | 5% | 21% |
| funny | 8% | 8% | 3% | 28% | 22% | 38% | 1% | 5% |
| kind-act | 7% | 7% | 60% | 7% | 7% | 7% | 7% | 2% |
| loss | 2% | 0% | 3% | 2% | 0% | 2% | 14% | 0% |
| nostalgia | 0% | 0% | 0% | 5% | 7% | 0% | 0% | 0% |
| other | 28% | 12% | 18% | 20% | 23% | 13% | 2% | 10% |
| reveal | 2% | 22% | 5% | 3% | 8% | 12% | 25% | 41% |
| wound | 8% | 0% | 0% | 3% | 5% | 7% | 32% | 2% |

| feeling | bolt | peakz | wendy | hallofgame | musicmedia | ilovebasketball | aw2026 | aw2024 |
|---|---|---|---|---|---|---|---|---|
| curious | 2% | 8% | 15% | 5% | 2% | 7% | 0% | 43% |
| funny | 2% | 0% | 2% | 48% | 30% | 58% | 4% | 6% |
| hype | 2% | 3% | 7% | 10% | 12% | 2% | 4% | 27% |
| mixed | 10% | 7% | 0% | 0% | 2% | 0% | 12% | 0% |
| sad | 2% | 2% | 2% | 10% | 10% | 10% | 59% | 1% |
| shock | 60% | 78% | 7% | 15% | 28% | 15% | 12% | 22% |
| touched | 23% | 2% | 68% | 12% | 17% | 8% | 11% | 1% |

| subject | bolt | peakz | wendy | hallofgame | musicmedia | ilovebasketball | aw2026 | aw2024 |
|---|---|---|---|---|---|---|---|---|
| named | 10% | 35% | 30% | 60% | 55% | 60% | 96% | 32% |
| none | 0% | 2% | 0% | 7% | 7% | 2% | 0% | 0% |
| pronoun | 57% | 22% | 27% | 15% | 15% | 0% | 3% | 2% |
| role | 15% | 23% | 27% | 8% | 7% | 25% | 1% | 61% |
| thing | 18% | 18% | 17% | 10% | 17% | 13% | 0% | 5% |

| stranger | bolt | peakz | wendy | hallofgame | musicmedia | ilovebasketball | aw2026 | aw2024 |
|---|---|---|---|---|---|---|---|---|
| no | 15% | 17% | 47% | 53% | 53% | 57% | 69% | 19% |
| yes | 85% | 83% | 53% | 47% | 47% | 43% | 31% | 81% |

| form | bolt | peakz | wendy | hallofgame | musicmedia | ilovebasketball | aw2026 | aw2024 |
|---|---|---|---|---|---|---|---|---|
| fragment | 5% | 8% | 45% | 8% | 10% | 8% | 21% | 44% |
| open | 68% | 12% | 3% | 7% | 22% | 0% | 7% | 2% |
| question | 3% | 12% | 0% | 8% | 12% | 8% | 12% | 0% |
| statement | 23% | 52% | 43% | 73% | 53% | 70% | 43% | 47% |
| why-how | 0% | 17% | 8% | 3% | 3% | 13% | 17% | 7% |

