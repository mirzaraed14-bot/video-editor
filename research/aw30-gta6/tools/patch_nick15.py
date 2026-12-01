import io,sys
p=r"X:\Claude Projects\video-editor-client\video-editor\research\aw30-gta6\nick\NICK-SEQUENCE.md"
s=io.open(p,encoding="utf-8").read()
R=[
("> The fortune-teller beats (old 4 and 5) are gone. The new payoff is Nick's own: his fire trail runs across a beach to a fuel tanker parked among umbrellas and sunbathers, it explodes, and he walks on past the bodies laughing, YourRage covering his face. The hook's card `\"FAMILY FRIENDLY GTA 6\"` comes back over the bodies as the bookend.",
 "> The fortune-teller beats (old 4 and 5) are gone. The new payoff is Nick's own: his fire trail runs across a beach to a fuel tanker parked next to people in beach chairs, it explodes, and he jogs on down the beach to a heap of people lying limp on the sand and steps over them, Nick crying with laughter on cam and YourRage covering his face. The hook's card `\"FAMILY FRIENDLY GTA 6\"` comes back over that heap as the bookend. Not in Part 1 (no clip id, tanker, beach or explosion beat in its RUN/BRIEF files)."),
("Then the finale is his own: \"Let's see where this trail is… you guys see the fire?\" The trail runs to a fuel tanker on a crowded beach, it blows, and he strolls past the bodies crying with laughter.",
 "Then the finale is his own: \"Let's see where this trail is… you guys see the fire?\" The trail runs to a fuel tanker parked by people in beach chairs, it blows, and he jogs down the beach and steps over a heap of people lying limp on the sand, crying with laughter."),
("- **Honest wording:** the trail in beat 1 (a path, 29 Nov) and the beach trail (26 Nov) are two different runs. Nothing says they are the same lane. Nothing claims a body count; the picture shows bodies on the sand after the blast.",
 "- **Honest wording:** the trail in beat 1 (a harbour-side path, Jason in a plain green shirt) and the beach trail (Jason in a teal floral shirt) are two different runs. Nothing says they are the same lane. Nothing claims a body count, and nothing says the blast hit the heap: it lies well away from the tanker and the frames do not show how they went down (`frames/rage_tanker_23-30_full.jpg`)."),
("## 2. The sequence (~38 s with every line whole; beat 3 is the cut if it runs long, to ~31 s;",
 "## 2. The sequence (~38 s with every line whole; beat 3 is the cut if it runs long, to ~31 s;"),
("| 4 | 23-28 s | YourRage's stream: Nick's character (teal shirt) on a bright beach, a fire trail in the sand;",
 "| 4 | 23-28 s | YourRage's stream: Nick's character (teal floral shirt) on a bright beach, a fire trail in the sand;"),
("**Nick:** \"Okay, let's see where this trail is… You guys see the fire? Is that even gonna work, though? Where is it… oh my god, it's catching up, it's catching up.\"",
 "**Nick:** \"Okay, let's see where this trail is… You guys see the fire? Is that even gonna work, though?\""),
("~0-7.2 s (ASR segments 0.00-4.68 + 4.68-7.16; the second runs on into \"look at this\", so the out point is measured at the build). The same words are in Nick's own clean clip `clips/nickeh30_1465967462.mp4` (0.00-12.28; the trail runs from ~1 s per `frames/nickeh30_1465967462.jpg`), the 1440p fallback for any frame YourRage's layout spoils",
 "ASR segment 0.00-4.68 (~4.7 s; the next segment, \"where is it… it's catching up\", runs on into \"look at this\" and is left out to fit the slot). The same words are in Nick's own clean clip `clips/nickeh30_1465967462.mp4` (1440p60, no reactor), the fallback for beat 4 and the blast only: it runs ~2 s behind YourRage's and ends at 30.0 s, so it **does not reach the heap shots**"),
("| 5 | 28-38 s | **The payoff.** The trail leads to a fuel tanker parked among blue beach tents, umbrellas and sunbathers (~14 s in) → it explodes (fireball ~19-21 s) → Nick walks on down the beach past the bodies lying on the sand (~26-29 s), Nick crying with laughter on cam, YourRage doubled over with his hand over his face. Card at ~26 s, over the bodies:",
 "| 5 | 28-38 s | **The payoff.** The trail leads to a fuel tanker parked by a red-and-white umbrella and ~6-8 people in beach chairs (~14-15 s in) → it explodes (fireball ~19-21 s) → Jason jogs on down the beach to a heap of people lying limp by a pink rubber ring and steps over them (~26-29.5 s), Nick crying with laughter on cam, YourRage doubled over with his hand over his face. Card at ~27 s, over the heap:"),
("~26-30 s (the bodies, row 4). Three jump cuts inside one continuous walk, ~10 s",
 "~26-30 s (the heap; full-size check `frames/rage_tanker_23-30_full.jpg`, 2 fps). Three jump cuts inside one continuous walk, ~10 s. YourRage's clip is the only source for the heap shots"),
("Bodies with no visible gore at 1 fps (check frame by frame).",
 "At full size: no gore and no nudity seen (swimwear), but a frame-by-frame look is still due. At ~28.5 s Jason lifts a leg over/onto the heap: describe it as stepping over, never as an attack."),
("| **Why it's interesting** | — | **A seven-year-old's favourite streamer sets a fire trail to a tanker on a crowded beach and walks past the bodies laughing, under his own \"FAMILY FRIENDLY\" title.** |",
 "| **Why it's interesting** | — | **A seven-year-old's favourite streamer blows up a tanker by people in beach chairs and steps over a heap of people on the sand laughing, under his own \"FAMILY FRIENDLY\" title.** |"),
("his own tanker blast and the bodies); the ending",
 "his own tanker blast and the heap on the sand); the ending"),
("The tanker payoff (26 Nov) is not seen in Part 1 or the clipper Shorts checked by title |",
 "The tanker payoff is not in Part 1 (grep of its RUN/BRIEF files and clip ids); the clipper Shorts were checked by title only |"),
("3. **A frame-by-frame look** at the blast and the bodies (~18-30 s) for gore before the cut.",
 "3. **A frame-by-frame look** at the blast and the heap (~18-30 s) for gore before the cut."),
("\"the Fortnite dad walks past the bodies laughing\" becomes",
 "\"the Fortnite streamer blows up a tanker and steps over the heap laughing\" becomes"),
("   - v1.5 (the new ending): frames checked at 1 fps by me; no cold read yet.",
 "   - v1.5 (the new ending): frames checked at 1 fps and at full size (2 fps, 13-16 s and 23-30 s); the Fable advisor read it once (its 5 fixes applied: the heap described as seen, the Part 1 overlap grepped, the fallback's reach, beat 4 trimmed to its slot, the two runs told apart by shirt and place). No cold read yet."),
]
for a,b in R:
    if a in s: s=s.replace(a,b)
    else: print("MISSING:",a[:70])
io.open(p,"w",encoding="utf-8").write(s)
