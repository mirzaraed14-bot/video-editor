import sys
sys.stdout.reconfigure(encoding='utf-8')
D = 'X:/Claude Projects/video-editor-client/video-editor/research/aw-gta6-drama-2026-11-27/'

def rep(s, old, new, tag):
    if old not in s:
        print('MISS', tag)
        return s
    return s.replace(old, new)

p = D + 'PITCH-writer.md'
s = open(p, encoding='utf-8').read()
s = rep(s, '''| 1 | 0.0-9.4 | Asmongold's cam (box, labelled ASMONGOLD) over a REBUILT card of the X post he reads (text only, poster "@DrakeoutYT · translated", NO images: the original carries her photo) | Asmongold: "GTA 6 writer … people discovered that she had a blog where she wrote advice for women on manipulating, taking advantage of, and playing men" (stops BEFORE "and for sharing tweets…", FACTS B12). Hook card: **THE GTA 6 WRITER'S BLOG** |''',
        '''| 1 | 0.0-9.4 | Asmongold's cam (box, labelled ASMONGOLD) over a REBUILT card of the X post he reads, cut exactly like the audio: "GTA VI writer … people discovered that she had a blog where she wrote advice for women on manipulating, taking advantage of, and "playing" men". Text only: NO name, NO poster handle (source line "X post, translated from Spanish, 24 Nov"), NO images (the original carries her photo) | Asmongold: "GTA 6 writer … people discovered that she had a blog where she wrote advice for women on manipulating, taking advantage of, and playing men" (skips "and screenwriter [name] deletes her account after"; stops BEFORE "and for sharing tweets…", FACTS B12). Hook card: **THE GTA 6 WRITER'S BLOG** |''', 'b1')
s = rep(s, 'small counters fly in: "X: 2.1M views · 2M · 707K · 674K" (text only)', 'small counters fly in: "X: 2.1M views · 707K · 674K" (text only; the ~2M post that calls her "Lucia Lead writer" is left out, FACTS B10)', 'b3')
s = rep(s, '''| **"So we read the blog. Every archived post (13)."** Then: **The only one about dating: "Do's and Dont's When Meeting His Friends" (2 April 2015)** |''',
        '''| **"So we read the blog. Every archived post we could find (13)."** Then: **The only advice post: "Do’s and Dont’s When Meeting His Friends" (2015)** |''', 'b4')
s = rep(s, '''| 5 | 21.5-27.5 | Lucia footage, one card at a time (typewriter) | "DON'T get too drunk!" → "DO be yourself!" → its sharpest line: "…they could eventually become your best friends (and eyes on the inside)." |''',
        '''| 5 | 21.5-27.5 | Lucia footage, one card at a time (typewriter), in the post's own order, each line under its own heading | "DON’T get too drunk!" → "DO talk to the other girls … You never know, they could eventually become your best friends (and eyes on the inside)." (its sharpest line) → "DO be yourself!" |''', 'b5')
s = rep(s, '''| 6 | 27.5-31.0 | Lucia footage, last card held | "Most importantly, relax. If his friends are anything like him, they will love you too." |''',
        '''| 6 | 27.5-31.0 | Lucia footage, last card held (still under "DO be yourself!", where it sits in the post) | "Most importantly, relax. If his friends are anything like him, they will love you too." |''', 'b6')
s = rep(s, 'only dating post is "Do\'s and Dont\'s When Meeting His Friends"', 'only advice post is "Do’s and Dont’s When Meeting His Friends"', 'arc')
s = rep(s, '5. The Instagram count is partial: ~9 searches over 3 sessions; one agent stalled on Chrome.',
        '''5. The Instagram count is partial: ~9 searches over 3 sessions (one agent stalled on Chrome), ~7 writer posts opened.
6. "13 posts" and "the only advice post" rest on the Wayback CDX list plus the Dec 2015 author archive. Posts 9-13 are CDX-only, so an
   unarchived post can't be ruled out; the card says "we could find".
7. Pointing: the card shows the post's title (needed to show what it says), and the title is searchable. Her name, photo, handle and
   the blog's URL never appear. Whether the title alone is acceptable is the hub's call.''', 'stmt')
s = rep(s, 'Instagram: keyword grids, 4 pages\' reel grids, ~10 posts opened.', 'Instagram: keyword grids, 3 pages\' reel grids, ~7 writer posts opened.', 'done')
s = rep(s, '- Writer REELS found: 3 (5,025 views; 192 likes; 27 likes). The pages that carried it posted images, not reels (their reel grids checked).',
        '- Writer REELS found: 2 (5,025 views; 27 likes); a third (192 likes) is a Dan Houser reel, not the writer. The pages that carried it posted images, not reels (their reel grids checked).', 'reels')
s = rep(s, 'writer IG reels ≤ 5K views', 'writer IG reels: 2, ≤ 5K views', 'lock')
s = rep(s, '| G5 Facts | PASS pending the ear-check |', '| G5 Facts | PASS pending the ear-check and the in-game credit |', 'g5')
s = rep(s, '**"Everyone shared that a GTA 6 writer taught women to manipulate men. We read the blog. It says \'DO be yourself.\'"**', '"Everyone shared that a GTA 6 writer taught women to manipulate men. We read the blog. It says \'DO be yourself.\'"', 'why')
s = rep(s, 'Cards are typed from `archive_raw/dos-and-donts_20151204.txt` verbatim, curly apostrophes as in the source.',
        'Cards are typed from `archive_raw/dos-and-donts_20151204.txt` verbatim, with curly apostrophes as in the source (Do’s, Dont’s, DON’T).', 'rules')
open(p, 'w', encoding='utf-8').write(s)
print('pitch ok')

p = D + 'FACTS.md'
s = open(p, encoding='utf-8').read()
s = rep(s, 'in "This explains everything about GTA 6.." `6MpLA3N8a6Q` (Asmongold Clips, 26 Nov) 2.45M; ARAKO TV "GTA 6 Writer Gets EXPOSED" `dhjdoBxH1g8` 514K (long-form).',
        'in "This explains everything about GTA 6.." `6MpLA3N8a6Q` (Asmongold Clips, official, 26 Nov) 2,520,796; ARAKO TV "GTA 6 Writer Gets EXPOSED" `dhjdoBxH1g8` 525,042 (faceless long-form) (`api/w_v.json`, 27 Nov).', 'b8')
s = rep(s, '"This explains everything" 2.45M (both);', '"This explains everything" 2.52M (both);', 'c1')
s = rep(s, 'ARAKO on the writer 514K; YellowFlash 2 84K + 114K;', 'ARAKO on the writer 525K; YellowFlash 2 84K (actor) + 115K (writer); Rev says desu 310K; Geeks + Gamers 77K; MR. OBVIOUS 35K;', 'c2')
s = rep(s, 'title + "April 2, 2015" in the page)', 'the title in the .html <title>, the date in its metadata `datetime="2015-04-02…"`; the .txt holds the body only)', 'b13')
open(p, 'w', encoding='utf-8').write(s)
print('facts ok')

p = D + 'notes/social-proof-writer.md'
s = open(p, encoding='utf-8').read()
s = s.replace('writer REELS found = 3 (5,025 views; 192 likes; 27 likes).', 'writer REELS found = 2 (5,025 views; 27 likes); the 192-like eric_occult reel is a Dan Houser reel, not the writer.')
s = s.replace('Reels on the writer: 2 found, both tiny (27 and 192 likes).', 'Reels on the writer: 1 found in this pass (27 likes); the 192-like reel is a Dan Houser reel (adjacent). With gaming_op_vibe below: 2 writer reels.')
open(p, 'w', encoding='utf-8').write(s)
print('notes ok')
