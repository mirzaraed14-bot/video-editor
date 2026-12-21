# Pictures under the captions (@affanwizu talks)

He asked for this on 2026-12-21: pictures of what he is saying, placed right below the captions in his Premiere sequence.
First job: `projects/abw13-seq01-short` (17 pictures). The scripts here are that job's copies: change the job name, sequence id, clip count and list.

## Placement (measured on his own past sequences)
- V2, hard cut in and out, no animation. Centre y about 1510 for photos, 1410-1430 for wide banners and headlines.
- Photos 700 px wide (16:9), portraits about 430 px tall, banners 760 px wide. Top at y1290 or lower, about 90 px+ under the caption baseline.
- Scale stays at 100 % or less of native; 119 % is the most he has used himself.
- Edges sit on V1 cuts, or on the word that names the thing when no cut is close. Neighbours butt with no gap; otherwise leave 0.8 s or more.

## What gets a picture
- Only things he names: a character, a film, a show, a headline. Not every line.
- The page's own caption must say the picture is that thing. No fan art, no AI images, no concept art, no toy renders, no leaked film frames, no site stickers. Article HEADER images are often composites: read the alt text and look at full size.

## Steps
1. `list-imgs.mjs <article url>...` lists each picture with its caption. `cap.mjs list.tsv` screenshots them at native size.
2. `pics.py` crops, mocks each one on the cut with its caption, and writes `pics.json` and a contact sheet. LOOK at the sheet.
3. `place_pics.py 0 0` as a pilot, then the rest. `snap_check.py` snaps ends to exact frames and reads everything back.
4. Premiere locks imported files: a changed crop needs a new file name. `swap.py` replaces clips only if the timeline is untouched.
5. Render a few real frames with QE `exportFramePNG` (backslash path) and compare with the mocks. The bridge can report "not running" while the grabs still finish: check the folder and Premiere before retrying.

## Sources
- Work headless: The Direct (best, every picture captioned), Nerdist, EW, Yahoo/Looper.
- Refuse headless (403): marvel.com, marvel.fandom.com. Don't disguise the browser. marvel.com covers can be screenshotted in Chrome: open the image, move the pointer away, `zoom` on it with save_to_disk = native PNG.
