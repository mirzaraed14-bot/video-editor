import os
os.chdir(r"X:\Claude Projects\video-editor-client\video-editor\research\aw30-gta6\nick")
p='NICK-SEQUENCE.md'; s=open(p,encoding='utf-8').read()
R=[
("# NickEh30 Part 2, text sequence v1.3 (30 Nov 2026)","# NickEh30 Part 2, text sequence v1.4 (30 Nov 2026)"),
("   - A narrow re-read of v1.3 follows; a full cold read of v1.3 was not run.",
 "   - A narrow re-read of v1.3 found 14 small defects; all are fixed in v1.4. No full cold read was run on v1.3/v1.4."),
("shell a crowded beach with a tank on Thanksgiving, and dangle a dead driver's car off a bridge (\"what if we got someone who's actually alive\"). And when he sits down with a fortune teller, she breaks the fourth wall and backs away screaming \"Get away from me!\"**",
 "shell a beach full of umbrellas with a tank on Thanksgiving, and dangle a dead driver's car off a bridge (\"what if we got someone who's actually alive\"). Then, in an NPC scene from his run, a fortune teller breaks the fourth wall and backs away screaming \"Get away from me!\"**"),
("## 2. The sequence (~36-38 s; beat 3 is the cut if it runs long;","## 2. The sequence (~40 s with every line whole; beat 3 is the cut if it runs long, to ~33 s;"),
("| 1 | 0-10.5 s | Jynxzi's stream: Nick's character chases a man down a path as a fire trail burns behind him;",
 "| 1 | 0-10.5 s | Jynxzi's stream: Nick's character runs down a path with a fire trail burning behind him (seen at 0-2.5 s on `frames/jynxzi_2402300969.jpg`), then climbs into a black 4x4 (the \"Scooter Bros 4x4 delivered\" notice);"),
("\"you're setting up a lane to burn people to death\" ~12.0-15.0. The captions trail speech by an unknown amount; measure at the build",
 "\"you're setting up a lane to burn people to death\" ~12.0-15.4 (\"you're\" shows from 11.0 and the swear caption holds to 12.5, so the cut-in may carry the tail of \"bro?\"; \"death\" is still on screen at 15.0 and \"all\" appears at 15.5). The captions trail speech by an unknown amount; measure at the build"),
("| 2 | 10.5-16 s | Jynxzi's stream: at sunset Nick's tank shells a beach crowded with umbrellas; explosions;",
 "| 2 | 10.5-16 s | Jynxzi's stream: at sunset Nick's tank shells a beach full of umbrellas (no people visible; the ASR has \"There's no one on the beach\" earlier); explosions;"),
("Proof: \"Jynxzi Checks NickEh30's Stream on Thanksgiving\" 1.04M `pk9ub6Jfws8` and 523K `2coP621eSBs` (titles; likely this beat)",
 "Proof by title match only: \"Jynxzi Checks NickEh30's Stream on Thanksgiving\" 1.04M `pk9ub6Jfws8` and 523K `2coP621eSBs` (whether they show this beach is unseen)"),
("| 3 | 16-22 s (cut first if long) | Jynxzi's stream: a dead driver's car dangles off the bridge on Jason's winch (on screen until ~13 s), then Jason walks on through a building; Nick laughing on cam |",
 "| 3 | 16-23 s (cut first if long) | Jynxzi's stream: a dark car hangs off the bridge side on Jason's winch (seen at 0-5 s on `frames/jynxzi_4244798413.jpg`; \"on my winch… dead in their car\" per the ASR), then Jason walks on through a building; Nick laughing on cam |"),
("→ **Jynxzi** (mouth): \"Is this not just hanging someone?\" | `clips/jynxzi_4244798413.mp4` (29 Nov, clip title \"family friendly btw\"): 10.50-15.14 + 18.60-~20.5 + 26.84-29.42 |",
 "→ **likely Jynxzi** (both cams laugh at 26-29 s): \"Is this not just hanging someone?\" | `clips/jynxzi_4244798413.mp4` (29 Nov, clip title \"family friendly btw\"): 10.50-15.14 + 26.84-29.42 (~7.2 s; \"we gotta do that again\" 18.6-20.5 added only if time allows) |"),
("| **YourRage:** \"…the first time in NickEh30's GTA 6 run, an NPC broke the fourth wall. Wait, wait, what?\" | `clips/yourragegaming_3662949519.mp4`: voice 0.72-6.10 over the scene from ~8 s |",
 "| **YourRage** (reading the X post; \"in\" reconstructed from the ASR's \"they could 30\"): \"…the first time in NickEh30's GTA 6 run, an NPC broke the fourth wall. Wait, wait, what?\" | `clips/yourragegaming_3662949519.mp4`: voice 0.72-6.10 (5.4 s; on his screen at that moment is the X screenshot) laid as a voice-over on the scene from ~8 s, so the voice and the picture come from different moments, labelled as his voice |"),
("| same clip: \"connecting\" (~2 s from 8-23 s), \"Wait!\"/\"you good?\" 23-29 s, the scream 32-37 s (`frames/rage_npc_8-44s.jpg`) |",
 "| same clip: \"connecting\" ~2 s taken from 14-16 s (beat 4's picture runs 8-13 s, so no frame is used twice), \"Wait!\"/\"you good?\" ~26-28 s, the scream ~34-37 s (`frames/rage_npc_8-44s.jpg`) |"),
("- **5M pre-mortem:** the scream after \"he's like seven\" becomes the clip people send.",
 "- **5M pre-mortem:** the escalation plus a GTA 6 NPC breaking the fourth wall in his run becomes the clip people send."),
("| YouTube proof | PASS for the format, OPEN per beat | Jynxzi on Nick (clipper uploads): `KyrsKQAh2dE` 4.51M, `E5oCohy69RE` 2.65M,",
 "| YouTube proof | PASS for the format, OPEN per beat | Jynxzi on Nick (clipper uploads): `KyrsKQAh2dE` 4.51M, `E5oCohy69RE` 2.65M (in `../api/s24_nickvillain.json` / `s25_streamersnick.json`),"),
("The fortune-teller scare: `HNWP1xcqqlQ` \"GTA 6 NPC's are AWARE of NickEh30\" 286K (likely this beat; unseen)",
 "The fortune-teller scare: `HNWP1xcqqlQ` \"GTA 6 NPC's are AWARE of NickEh30\" 286K (title match only; unseen)"),
]
miss=0
for a,b in R:
    if a not in s: print('MISSING',a[:70]); miss+=1
    s=s.replace(a,b)
s=s.replace("- **The scare is scripted for every player**","- **The scare is scripted for every player** (Affan's call whether the card adds a small \"scripted\" note; it is honest but blunts the payoff)")
open(p,'w',encoding='utf-8').write(s); print('done, missing',miss)
