import sys
sys.stdout.reconfigure(encoding='utf-8')
D = 'X:/Claude Projects/video-editor-client/video-editor/research/aw-gta6-drama-2026-11-27/'

def rep(s, old, new, tag):
    if old not in s:
        print('MISS', tag)
        return s
    return s.replace(old, new)

# ---------------- PITCH
p = D + 'PITCH.md'
s = open(p, encoding='utf-8').read()
s = rep(s, 'After watching the "super woke" clip,\n   Asmongold said', 'Closing a rant about her "openly anti-man… woke opinions",\n   Asmongold said', 'p03')
s = rep(s, 'Hasan answered on his own stream:', 'Hasan answered on his stream (as uploaded by a Hasan FAN channel; his own VOD is the build\'s pull):', 'p03b')
s = rep(s, "(`Ze1zg4zjHIc` 5:05.8-5:22.5, Hasan's own upload;", "(`Ze1zg4zjHIc` 5:05.8-5:22.5, Hasanabi Productions = a self-described FAN channel, 351K subs, not Hasan's own; \"What?\" is Hasan: the picture cuts to his cam at 46.4, `proof/who_speaks.jpg`;", 'b5')
s = rep(s, '| same file 59.68-60.44 + 63.12-67.64 + 71.53-75.31, D12 |', '| same file 59.68-60.44 + 63.12-67.64 + 71.53-75.31 (Hasan on screen at 59.5-61.0, `proof/who_speaks.jpg`; ear-check that "It\'s great, man" is his voice, else drop it and run 63.12-75.31 whole, the muted clause included), D12 |', 'b6')
s = rep(s, "Hasan's answer follows it directly in his own upload.", "Hasan's answer follows it directly in that upload.", 'ctx')
s = rep(s, '''- Base: our closest format ("Streamers Rated GTA 6", a streamer-compilation news Short) did 26.7K; every drama Short found is ≤ 15.9K;
  the X and IG reach says the audience exists, but it watched long-form reactions, not Shorts.''', '''- Base: our GTA 6 lane's news-type Short ("GTA 6 GOTY Confirmed?!", 26.7K; most likely the "Streamers Rated GTA 6" compilation, whose
  working read was ~100K: the mapping is not written anywhere, so unconfirmed) and every Short about the BACKLASH found (≤ 15.9K).
- Higher numbers that do NOT transfer: Hasan's own Short of her (1.02M) is warm, pre-backlash, and on his 2.06M-subscriber channel; the
  365K-view Instagram reel is the old-clips (pile-on) beat on a meme page, which A2 deliberately does not lead with; the 4.04M is long-form.''', 'base')
s = rep(s, '| Judgment | PASS | comments:', '| **Judgment (FAILED, named first)** | FAIL | Nobody reverses the viewers\' judgment of HER in her own voice (she has said nothing on the old clips; FACTS A10, A10b; `61vjwDKCLk8` comments checked: nothing). Hasan reverses ASMONGOLD\'s position, not hers. The judgments viewers hold, from comments:', 'judg')
s = rep(s, '| Source quality | OPEN |', '| Source quality | OPEN | beats 5-7 come from a FAN-channel upload (the first-party Twitch VOD is not pulled); her reveal Short carries her own burned-in "Surprise! I\'m in GTA 6" text + a Mandy inset at 7-10 s; ', 'sq')
s = rep(s, '## 6. Titles (≤ 5 words)', '''## 6. Cost to build (if he OKs A2)
On disk: every A2 span (`src/`), transcripts, frames. Build: one Sonnet session, ~1-1.5 % of the week (2-3 h): ear-check, the Hasan
Twitch VOD pull for beats 5-7 (or accept the fan upload), the beat-4 anchor test + blur (handle, commenters, chat), the house kit
(Topaz on cams, head lock, captions, labels, CTA x2, grade), then the HUB DELIVERY GATE. This research cost ≈ 2 % (81 → 83 %).

## 7. Titles (≤ 5 words)''', 'cost')
s = rep(s, '(5) Hasan\'s "truly psychotic" not found first-party, so it is not used.**', '(5) Hasan\'s "truly psychotic" not found first-party, so it is not used, (6) beats 5-7 come from a Hasan FAN channel, not his own upload or VOD.**', 'stmt6')
open(p, 'w', encoding='utf-8').write(s)
print('pitch ok')

# ---------------- FACTS
p = D + 'FACTS.md'
s = open(p, encoding='utf-8').read()
s = rep(s, 'the AI line after he watched the Hasan "super woke" clip)', 'the AI line closing his rant about her "openly anti-man… woke opinions", as aired in a Hasan fan-channel upload)', 'a7')
s = rep(s, '| FIRST-PARTY `hasan_ai_answer_Ze1zg4zjHIc` 35.8-52.6 (= `Ze1zg4zjHIc` 5:05.8-5:22.6); preceded there by his rant about "openly anti-man… woke opinions" (0.1-10.9) | OK |',
        "| `hasan_ai_answer_Ze1zg4zjHIc` 35.8-52.6 (= `Ze1zg4zjHIc` 5:05.8-5:22.6, Hasanabi Productions: a self-described FAN channel, so NOT first-party; Hasan's own 24 Nov VOD is not on his YouTube uploads of 22-26 Nov (`api/pl_hasanabi.json`): the build pulls his Twitch VOD if still up); preceded by the rant about \"openly anti-man… woke opinions\" (0.1-10.9) | OK, source flagged |", 'd9')
s = rep(s, '| `hasan_ai_answer` 75.6-77.1; `locator` 47.7-54.8 | first line OK; second NOT used (third-party only) |', '| `hasan_ai_answer` 75.6-77.1 (fan upload, see D9); `locator` 47.7-54.8 | first line OK (source flagged); second NOT used (re-cut only) |', 'd11')
s = rep(s, '| `hasan_ai_answer` 63.1-75.3 (his upload already mutes the swear) | OK |', '| `hasan_ai_answer` 63.1-75.3 (the fan upload mutes the swear; Hasan on screen, `proof/who_speaks.jpg`) | OK, source flagged |', 'd12')
s = rep(s, '| A10b |', '| A10c | `61vjwDKCLk8` (Hasan Reactions, 25 Nov) says "Mandy\'s voice actress speaking up": its comments mention no statement; no outlet to 27 Nov reports one. Treated as no statement. | CHECKED | `api/c_61vjwDKCLk8.json` |\n| A10b |', 'a10c')
open(p, 'w', encoding='utf-8').write(s)
print('facts ok')

# ---------------- SOURCES
p = D + 'SOURCES.md'
s = open(p, encoding='utf-8').read()
s = rep(s, '| native 9:16, sharp face; no overlays seen |', '| `proof/sheet_lexie_reveal.jpg` + `proof/face_crops_1to1.jpg`: native 9:16, sharp face; HER OWN burned-in text "Surprise! I\'m in GTA 6" at the top all through, and a Mandy picture inset ~7-10 s (crop or cover in the build); audio Opus: PCM copy `lexie_reveal_own_JSJwQthWrZs.pcm.mov` |', 'rev')
s = rep(s, '(Hasanabi Productions, "Asmongold Has A MELTDOWN After Hasan Had On Mandy From GTA 6")', '(Hasanabi Productions, "Asmongold Has A MELTDOWN After Hasan Had On Mandy From GTA 6": a self-described FAN channel, 351K subs, NOT Hasan\'s own; first-party = his 24 Nov Twitch VOD, not pulled)', 'fan')
s = rep(s, '## Quality gate summary', '''## Full-size checks (1:1, `proof/face_crops_1to1.jpg`)
Her reveal and Hasan's VOD: sharp. Mandy (4K crop): clean, dim interior. Asmongold and Hasan in the fan upload: usable, mild softness on
Asmongold (a stream inside a stream). Her old clip (beat 4): her face is ~250 px tall at 1:1 inside the Instagram page = SOFT; her handle and
commenters' names sit right beside it (blur). Speaker check: `proof/who_speaks.jpg` (Asmongold at 45.9, Hasan's cam from 46.4 and at 59.5-64).

## Quality gate summary''', 'full')
open(p, 'w', encoding='utf-8').write(s)
print('sources ok')

# ---------------- social proof: replace her own reel URL
p = D + 'notes/social-proof.md'
s = open(p, encoding='utf-8').read()
n = s.count('instagram.com/p/Df7j-caMesq/')
s = s.replace('instagram.com/p/Df7j-caMesq/', '(her own announcement post; URL withheld)')
open(p, 'w', encoding='utf-8').write(s)
print('social ok', n)
