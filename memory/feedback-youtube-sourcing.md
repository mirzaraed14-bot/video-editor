---
name: feedback-youtube-sourcing
description: Claude fetches YouTube b-roll itself (yt-dlp is installed and the repo ships it for this); the user does not have to download and bin clips first
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e83a5461-9372-426b-acd3-91eb82cfebd1
  modified: 2026-09-22T07:40:45.066Z
---

Claude downloads the YouTube source clips for a job itself and imports them straight into the Premiere bin. The
user does not have to fetch anything first. Asked on 2026-09-22 while the GTA 6 PC-release job was waiting on
game-footage overlays. This **supersedes** the older "the user downloads, Claude works from the files" split
recorded in [[project-abundance-shorts-automation]] for that channel.

**Why:** `yt-dlp` is installed on this machine and `check-setup.sh` lists it as a project tool for "downloading
reference clips + YouTube research"; `lanes/premiere/lab-notes.md` already carries the format flag for downloads
headed into Premiere. The system was built expecting this. The material in question is official publisher footage
(Rockstar trailers, the Extended Look, old-GTA gameplay) used as short clips under commentary, which is the normal
b-roll diet of this channel per `presets/youtube/affan-afterhours-facecam/`. Downloading is contrary to YouTube's
terms of service, which is the user's call about their own channel, not a reason to hand the task back.

**How to apply:** fetch into `projects/<job>/broll/`, then import into the job's bin the same way the synced master
went in. Premiere cannot read AV1, so always force H.264:
`-f "bv*[vcodec^=avc1]+ba[ext=m4a]/b[vcodec^=avc1]"`. Name what is being pulled before pulling it, so the user can
redirect. When a source is another creator's own video (a podcast, a reaction, a video essay) rather than a
publisher's, say so and keep the clip short — that is a flag, never a refusal. See
[[project-gta-documentary-channel]].

**Rate limit (2026-10-12):** four parallel research agents hitting YouTube got this IP blocked outright (watch pages, captions,
yt-dlp all "Sign in to confirm you're not a bot"; browser sent to Google's /sorry CAPTCHA). Only ONE session pulls from YouTube
at a time, spaced out; never bypass a block (no cookies, client switching, proxies, transcript sites). Recorded in the Onyx
PLAYBOOK batch-mode section.

**Still blocked 2026-10-21** (429 + "confirm you're not a bot" on the first plain `yt-dlp -F`): when he says "download them
yourself", try ONE plain request, then hand back. He pulls with SnapDownloader into `E:\Bullshit Folder` (often `Henry\`),
and those uploads are often 360p/480p with no higher option.

**Search his drives FIRST (Affan 2026-10-24: "have you checked in my machine before suggesting? I dont want to download twice"):** before asking him to download anything, `find` E:\, X:\ and C:\Users\affan by title words (~15 s); his pulls live in `E:\Bullshit Folder\` (often `Henry\`). A local copy can be BETTER than the briefs link (Pariss original vertical IG video vs the news package wrapping it). When he must download, give him the highest-quality upload of each (the original channels) and say which part of a long video is needed.

**2026-11-06 (Ronaldo Retires, his words: "download them yourself"):** the one plain try worked, whatever the brief's standing "BLOCKED, do not run" line said: try it once when he says so. Through `lock.sh youtube`, >= 60 s apart, no cookies/proxies. FOX Soccer's upload answers "Video unavailable" here and foxsports.com 403: left alone, found another upload of the same feed, said so. `-S res,vcodec:h264` can bring 1440p VP9: fine, because `seq_src/` transcodes to H.264 before Premiere. Fan uploads can carry a warped "sad face" edit: look at close-ups at full size.

**Quality pulls (Affan 2026-11-23/24: "crisp 4K Travis overlays", "make sure the video quality is good for all source material"):**
the H.264-only fetch exists because Premiere cannot read AV1. When quality matters, pulling the VP9/AV1 stream (up to 2160p,
sections only, through `pace.sh`) is OK, as long as it is transcoded locally to an H.264 crf ~12 + PCM mezzanine (the MJ method's
`make_mezz.py`) before anything goes into Premiere. Premiere never meets the yt-dlp file. Precedents: the Oldman/Sirius winner (AV1
2160p), the HP build brief (24 Nov). Keep whichever copy is sharper by a full-size face crop. Measured on the HP job (24 Nov): yt-dlp's default
pick AV1 399 was WAXIER than the old avc1 (~27 % less face detail). VP9 "Premium" 616/617 won on HSC and Garfield, and on Ross the old
avc1 beat both. Never assume the newer codec is better. VP9 mkv timestamps are rounded to ms, so conform with `fps=60:round=near`
(`round=up` duplicated 9-12 frames at each clip head).

**His own IDM downloads (23 Dec 2026):** he grabs blocked YouTube videos himself with IDM, and they land in `E:\Bullshit Folder\Henry\` under the
video's title, not in Downloads. The hub told him "none of the six Doomsday videos are here" 17 hours after he had saved five of them there.
Before saying a clip isn't on disk, look in that folder again AND in IDM's own list (registry `HKCU\Software\DownloadManager\<id>`: `owWPage` = the
page address, `Status` 3 = finished). Print only those fields: the other values hold cookies.
