import sys
sys.stdout.reconfigure(encoding='utf-8')
D = 'X:/Claude Projects/video-editor-client/video-editor/research/aw-gta6-drama-2026-11-27/'

def rep(s, old, new, tag, all_=False):
    if old not in s:
        print('MISS', tag)
        return s
    return s.replace(old, new) if all_ else s.replace(old, new, 1)

p = D + 'PITCH.md'
s = open(p, encoding='utf-8').read()
s = rep(s, '''**About 46 s.** A 41 s cut ends beat 4 at "…it's not real?" (29.69) and starts beat 2 at "I play Mandy" (5.85).''',
        '''**About 46 s**, including two deliberate holds: ~1.0 s of the hook card before Mandy speaks in beat 1 (her words are 3.3 s), and ~1.0 s on
Mandy in game after "game" in beat 7 (his words are 1.6 s). Tightest honest cut ≈ 44 s (beat 2 from "I play Mandy" 5.85, no holds). Beat 4
keeps the fuller line through "justice to me" (FACTS D3); it is never cut to "…it's not real?".''', 'len')
s = rep(s, '| 1 | 0.0-4.3 | Mandy in game at her door (Pipework), 9:16 crop of the 4K mezzanine |', '| 1 | 0.0-4.3 | Mandy in game at her door (Pipework), 9:16 crop of the 4K mezzanine (D0) |', 'd0')
s = rep(s, 'the mezzanine starts at an earlier keyframe than 2:26, so find the line by its in-game subtitle, ~5-11 s into the file)',
        'words at 4.97-10.83 in the ASR of the first 2:26 pull; the mezzanine starts at an earlier keyframe, so find the line by its in-game subtitle, ~5-12 s in)', 'mezz')
s = rep(s, 'Instagram 16\n  searches, ~30 posts read, 2 reel view counts;', 'Instagram 16\n  searches, ~30 posts read, 1 reel view count (the second target was an image post);', 'ig')
s = rep(s, "GTA 6's most-loved side character", "one of GTA 6's most viral side characters", 'most1', True)
s = rep(s, '"Mandy is the most-loved side character in GTA 6,', '"Mandy is one of the most viral characters in GTA 6,', 'most2')
s = rep(s, 'said "I want the male loneliness epidemic to be\n   real…" in old TikToks.', 'said "I want the male loneliness epidemic to be\n   real…" in an old video (her Instagram post of June 3, 2025, as shown in Asmongold\'s stream; outlets call the clips TikToks).', 'tt0')
s = rep(s, 'her old TikToks\nand a "super woke" clip surface', 'her old clips\nand a "super woke" clip surface', 'tt1')
s = rep(s, 'the PROVEN beat (4.04M, a 22K-share IG reel) is Asmongold on her TikToks,', 'the PROVEN beat (4.04M, a 22K-share IG reel) is Asmongold on her old clips,', 'tt2')
s = rep(s, '| A3 | Her TikTok first:', '| A3 | Her old clip first:', 'tt3')
s = rep(s, 'her TikTok clip 1.0M views', 'her old clips 1.0M views', 'tt4')
s = rep(s, '| G2 On screen | PARTIAL | Mandy in game (real footage) + on-stream cams; the TikTok is a screen re-air inside Asmongold\'s video |',
        '| G2 On screen | PARTIAL | Mandy in game (real footage) + on-stream cams; her old clip is a screen re-air inside Asmongold\'s video |', 'tt5')
open(p, 'w', encoding='utf-8').write(s)
print('pitch ok')

p = D + 'FACTS.md'
s = open(p, encoding='utf-8').read()
s = rep(s, 'Said to be from 2025. Original upload, date and context: NOT found by anyone.',
        'Outlets say 2025 and name no original upload. For the "male loneliness epidemic" clip, the original IS visible: Asmongold\'s stream shows her own Instagram post page dated June 3, 2025 (A6a). For the other clips, upload and context stay NOT found.', 'a6')
s = rep(s, '| D3 | Lexie, old TikTok (date labels burned in by whoever compiled the clips) |', '| D3 | Lexie, old video (her own Instagram post, June 3, 2025, as shown on screen in `asmon_mandy_b` @22-28; A6a) |', 'd3')
s = rep(s, '| `pipework_mandy_4k_mezz` ~6-9 (in-game subtitle confirms the wording) | OK |', '| 4.97-10.83 in the ASR of the first 2:26 pull; in `pipework_mandy_4k_mezz` find it by the in-game subtitle (~5-12 s; that file starts at an earlier keyframe) | OK |', 'd0')
open(p, 'w', encoding='utf-8').write(s)
print('facts ok')
