import sys, re
sys.stdout.reconfigure(encoding='utf-8')
D = 'X:/Claude Projects/video-editor-client/video-editor/research/aw-gta6-drama-2026-11-27/'

def rep(s, old, new, tag):
    if old not in s:
        print('MISS', tag)
        return s
    return s.replace(old, new)

# ---------------- FACTS
p = D + 'FACTS.md'
s = open(p, encoding='utf-8').read()
s = s.replace('| B1 | Alexa D\'Agostino is credited on GTA VI as one of three "Writers" (Narrative), with Elizabeth Gauvey-Kern and Michael Wiafe.',
              '| B1 | **PRIMARY (in-game opening credits, seen by us):** "Written By: Rupert Humphries, Alexa D\'Agostino, Elizabeth Gauvey-Kern, Michael Wiafe" (`src/lucia_intro_4k_mezz_67bMQXpy0As.mov` ~84-85 s; `proof/credit_written_by.png`). She is one of FOUR "Written By" credits, listed second. (The fan wiki\'s "one of three Writers" omitted Humphries, the SVP Narrative.)')
s = s.replace('| REPORTED (fan wiki with an "unverified" banner; IBTimes says the credits list the three). In-game credits not seen by us. |', '| CONFIRMED (in-game credit) |')
s = rep(s, '| B3 | "She played a major role in building GTA 6" / "she wrote Lucia" (alone): NOT supported. Supported wording: "a writer on GTA 6 who helped write Lucia". | Claim UNSUPPORTED | B1, B2 |',
        '| B3 | "She played a major role": she is one of the four credited "Written By" writers of the game, so a real writing role is CONFIRMED. NOT supported: "lead writer", "the writer", "wrote Lucia alone". Supported wording: "one of GTA 6\'s four credited writers, who helped write Lucia". | Partly supported | B1, B2 |', 'b3')
s = rep(s, '| B14 | Opening credits (in-game intro, `src/intro_credits_4_00-5_58_67bMQXpy0As.mp4`) show "Open World Writing: James Horton" among others; the story-writer card was not captured (the 2:00-4:00 pull hit a YouTube bot check). | PARTIAL | `proof/sheet_intro_credits_4_00-5_58_67bMQXpy0As.jpg` |',
        '| B14 | The rest of the opening credits (`src/intro_credits_4_00-5_58_67bMQXpy0As.mp4`) add "Open World Writing: James Horton" etc. The "Written By" card is in the 0:00-2:00 file (B1). | CONFIRMED | `proof/sheet_intro_1fps_50-125.jpg` |', 'b14')
s = rep(s, 'The credit is one of three "Writers" (B1): "lead" is NOT supported; never repeated.', 'The credit is one of four "Written By" (B1): "lead" is NOT supported; never repeated.', 'b10')
open(p, 'w', encoding='utf-8').write(s)
print('facts ok')

# ---------------- PITCH-writer
p = D + 'PITCH-writer.md'
s = open(p, encoding='utf-8').read()
s = rep(s, '''4. Her exact in-game credit was not seen first-hand. The opening-credits 2:00-4:00 pull is the one that hit the bot check; 4:00-5:58 shows
   "Open World Writing: James Horton" and no story-writer card.''', '''4. (CLOSED after the cold read) Her credit is now seen first-hand in the game's opening credits: "Written By: Rupert Humphries, Alexa
   D'Agostino, Elizabeth Gauvey-Kern, Michael Wiafe" (`proof/credit_written_by.png`): one of four, listed second.''', 'stmt4')
s = rep(s, '''| 4 | 18.5-21.5 | Official GTA 6 footage of Lucia (opening scene, 4K), card | **"So we read the blog. Every archived post we could find (13)."** Then: **The only advice post: "Do’s and Dont’s When Meeting His Friends" (2015)** |''',
        '''| 4 | 18.5-22.5 | GTA 6 footage of Lucia (the game's opening scene, 4K walkthrough capture), card | **"So we read the blog. Every archived post we could find (13)."** Then: **The only advice post: "Do’s and Dont’s When Meeting His Friends" (2015).** First line: "So you’ve just landed a new man and it’s finally time to meet his friends." |''', 'b4')
s = rep(s, '''| 5 | 21.5-27.5 | Lucia footage, one card at a time (typewriter), in the post's own order, each line under its own heading | "DON’T get too drunk!" → "DO talk to the other girls … You never know, they could eventually become your best friends (and eyes on the inside)." (its sharpest line) → "DO be yourself!" |''',
        '''| 5 | 22.5-30.0 | Lucia footage, one card at a time (typewriter), in the post's own order, each line under its own heading | "DON’T get too drunk!" → "DO talk to the other girls. … It’s very likely some of your boytoy’s buddies will have girlfriends themselves… You never know, they could eventually become your best friends (and eyes on the inside)." (the "new man" / "boytoy" words the viral posts quote are both on screen) → "DO be yourself!" |''', 'b5')
s = rep(s, '| 6 | 27.5-31.0 |', '| 6 | 30.0-33.5 |', 'b6')
s = rep(s, '## 1. W2 (recommended): ~31 s', '## 1. W2 (recommended): ~34 s', 'len')
s = rep(s, 'small counters fly in: "X: 2.1M views · 707K · 674K" (text only; the ~2M post that calls her "Lucia Lead writer" is left out, FACTS B10)',
        'small counters fly in: "X: 707K views · 674K · 224K" (text only; the posts that carry the BLOG claim: Cheetos, Pirat_Nation, Gazz; the 2.1M Culture Vex post is about her leaving X, and the ~2M post calling her "Lucia Lead writer" is left out, FACTS B10)', 'b3')
s = rep(s, '- The 5 s of the 13 posts and her credit ("Writer, Rockstar Games") are optional end cards; the credit is the only fact AW states in its own voice.',
        '- Optional end card (+3 s): the game\'s own opening credit, "Written By" with four names (`proof/credit_written_by.png`, ~84-85 s in the mezzanine). It answers "lead writer" with the game itself, but it shows her name on screen: **the hub\'s call** (its rule says credit "as credited", and also "nothing pointing viewers at her").', 'endcard')
s = rep(s, '| **W2 (pick)** | Asmongold reading the claim | 1-6 above | the claim in his mouth first (proven: 2.52M), then the receipt; ~12 s of silent cards | silent turn; card picture | **25K** |',
        '''| **W2 (pick)** | Asmongold reading the claim | 1-6 above | the claim in his mouth first (his segment sits in a 2.52M upload that is half Mandy), then the receipt; ~15 s of silent cards | silent turn; card picture | **25K** |
| W2b | same | as W2, but Asmongold's beat-3 audio runs on under the first card | keeps a voice into the turn | puts his words over her post, so the card reads as a rebuttal of him mid-sentence: a manipulative join; it also only covers ~4 s of the silence | 25K, not recommended |''', 'w2')
s = rep(s, 'YellowFlash 2 `d70a4PXahYM` 115K; Geeks + Gamers `aBMso3OnrHw` 77K;', 'YellowFlash 2 `d70a4PXahYM` 115K; Geeks + Gamers `aBMso3OnrHw` 77K (these two not opened: format unchecked);', 'gg')
s = rep(s, '| G5 Facts | PASS pending the ear-check and the in-game credit |', '| G5 Facts | PASS pending the ear-check (credit now primary: B1) |', 'g5')
s = rep(s, 'credit as "Writer, Rockstar Games"', 'credit as the game credits it ("Written By", one of four)', 'g5b')
s = rep(s, "her credit only as credited;", "her credit only as credited (\"Written By\", one of four: the game's opening credits, FACTS B1);", 'hdr')
open(p, 'w', encoding='utf-8').write(s)
print('pitch-writer ok')

# ---------------- PITCH (Mandy) note
p = D + 'PITCH.md'
s = open(p, encoding='utf-8').read()
s = rep(s, 'Her credit is one of\n   three "Writers" (fan-wiki grade; LOVE prints "Writer, Rockstar Games"). "A major role in building GTA 6" is unsupported.',
        'Her credit (seen later in the game\'s opening\n   credits) is one of four "Written By" names; "lead writer" is unsupported.', 'mandy')
open(p, 'w', encoding='utf-8').write(s)
print('pitch ok')
