# raw/api20: YouTube Data API reads, 20 Dec 2026 (yt_api.py, key affanwiz-velio18)

Each file is the API's response only. The requests:

- First call: playlistItems with a wrong playlist ID (UUv2LBJ8OQAPdDe4pSZoGdZQ, misread from base64). Error 404, not saved.
  A second wrong try (UUv2L2BJ8OQAPdDe4pSZoGdZQ) was sent with its output thrown away. Up to 2 units wasted.
- `2026-12-20-uploads.json`: playlistItems, playlistId=UUvL2BJ8OQAPdDe4pSZoGdZQ (his uploads), maxResults=8.
- `2026-12-20-loved-hated-upload.json`: videos, id=dYoDibpDThY.
- `2026-12-20-candidates-videos.json`: videos, id=WTqUoZt4k8g,RFahjn6vfYY,NSlzb-vghNY,3QsnRIb5L-E,SJtwj_OwU-A,ZV-gTt2b6ms,kB-TIOZEI9I
  (7 IDs asked, 4 returned: RFahjn6vfYY, NSlzb-vghNY and 3QsnRIb5L-E came back missing, so removed or private).
- `2026-12-20-december-uploads.json`: videos, id=fvGit9ID56Q,VDXJzcmSWwo,w7XzpGMbSHU,gSPuX2xkxdA,NdcPmacwFq4.

## Pass 4 (20 Dec, later): 23 more units
- `2026-12-20-pass4-candidates.json`: videos, id=DvIwhNHkpDE,8NGG62VYSk8,bG60Y037mfk,wrMTMIVBCRE,jOBjnGKMO5Y,4yFXSp-V3E4,vPSpDpBTQAk,RvkrEcJF8d8,Bq_oDMEI6KY,GwyAOF_XN_I,UJzVW88kqvI,_tzY-dWuRy4 (12 of 12 returned). 1 unit.
- `2026-12-20-pass4-channels.json`: channels, id=UCPl4J2aYLeslW5oP_b8Le7g (Bramzi), UCFVG5PjaD65yWtbJd29luog (VOD Receipts), UCZ6c4DQWfelqLWQahCdG0-w, UCVUVfEhyh_uQLBwSzgPuZxA. 1 unit.
- `2026-12-20-pass4-tate-claude.json`: videos, id=3WFrf_71mvg,XGXbyArEpy4,aTx3M9s0tPM,41L2vGyv0z8,3D6yzcMFgcU,zc2hdgS10vc,Eb008g3ScZg,ZhvdAcGcdPU. 1 unit.
- `2026-12-20-his-all-uploads.json`: playlistItems, playlistId=UUvL2BJ8OQAPdDe4pSZoGdZQ, maxResults=50, 4 pages → all 199 of his uploads. 4 units.
- `2026-12-20-bramzi-uploads-stats.json`: playlistItems UUPl4J2aYLeslW5oP_b8Le7g (1 page, 43 IDs) + videos for those 43. 2 units.
- `2026-12-20-vodreceipts-uploads-stats.json`: playlistItems UUFVG5PjaD65yWtbJd29luog (1 page, 27 IDs) + videos for those 27. 2 units.
- `2026-12-20-his-famous-name-uploads.json`: videos (snippet,statistics) for 18 of his famous-name uploads. 1 unit.
- `2026-12-20-his-famous-name-durations.json` and `-durations2.json`: videos (contentDetails) for 15 of them. 2 units.
- `2026-12-20-tate-review-player.json`: videos (player, maxHeight=720), id=2imVodfJ_NA,pOzMZLdEZEA. 1 unit. 2imVodfJ_NA is 405x720 (vertical, a Short).
- `2026-12-20-streamerxposed-latest15.json` and `2026-12-20-davearonbergofficial-latest15.json`: playlistItems (15 latest) + videos for each. 4 units.
- `2026-12-20-his-all-uploads-stats.json`: videos (snippet,statistics,contentDetails) for all 199 uploads, 4 calls. 4 units.
- Pass 4 total: 23 units.

## Pass 5 (20 Dec, after "Skip Tate, find others"): 304 units, 3 of 3 searches for the day used
- `2026-12-20-pass5-search-streamer-money.json`: search q="streamers revealed how much money they make", order=viewCount, videoDuration=medium. 100 units. Only 3 results.
- `2026-12-20-pass5-search-streamer-money2.json`: search q="streamers showing how much they make", order=viewCount. 100 units.
- `2026-12-20-pass5-streamer-money-stats.json`: videos (stats) for both searches' IDs. 1 unit.
- `2026-12-20-pass5-search-times-streamers-dec.json`: search type=video q="times streamers", order=viewCount, publishedAfter=2026-12-01. 100 units (yt_api: affanwiz-velio18 3/3 today, all callers 60/90).
- `2026-12-20-pass5-times-streamers-dec-stats.json`: videos (snippet,statistics,contentDetails) for those 25 IDs. 1 unit.
- `2026-12-20-pass5-his-money-durations.json`: videos (contentDetails,player) for 4 of his money-titled uploads. All 4 are vertical Shorts (405x720, 32-81 s), so none of them counts as a long-form. 1 unit.
- `2026-12-20-pass5-times-channels.json`: channels for Nocty, SeanTalk, pratique du jour, Upstream, Just Casey. 1 unit.
- `2026-12-20-pass6-jupiter-videos.json`: videos (snippet,statistics,contentDetails) for opHe7ElRcI8, -UbdqzC3cEQ, 38Xah4Y8fyU, oEBsGeUdSIw, fVYjNPo8vQU, Nd3PSTh6aKU (the 2011 Jupiter Incident). 1 unit.
- `2026-12-20-pass6-jupiter-channels.json`: channels for AI Shenanigans, Ivan Kuria (@kashfaz), SilverClips. 1 unit.
- `2026-12-20-pass6-dafuqboom-channel.json`: channels forHandle=@DaFuqBoom: 0 results (the handle is wrong or not found; Skibidi was not pursued further). 1 unit.
- Pass 6 total: 3 units, 0 searches (searches were already 3/3 for the day).
