import os
os.chdir(r"X:\Claude Projects\video-editor-client\video-editor\research\aw30-gta6")
p='PITCH.md'; s=open(p,encoding='utf-8').read()
R=[
("# AW GTA 6 Short, Mon 30 Nov 2026: NO PICK at the 150K bar; best below-bar lead \"Michael's Actor Spotted His Boat 🥹\" (locked 110K)",
 "# AW GTA 6 Short, Mon 30 Nov 2026: NO PICK at the 150K bar; best below-bar lead `\"That's NOT My Boat\" 😳` (Ned Luke, locked 110K)"),
("7. **The advisor's final call and the re-read of this v2** come after this file. They are not done yet at writing time.",
 "7. **The re-read of this v2 after the advisor's final call** was narrow (claims, first filter, title vs the fact box), not a full cold read."),
("- **Fable advisor:** one call, at the topic lock.",
 "- **Fable advisor:** two calls, at the topic lock and on v2 (its fixes applied: the first-filter row relabelled, the title and hook card made consistent with the fact box, the own-channel check run, the legacy reel checked).\n- **Own channel:** RESULTS.md and the GTA 5 farewell job have no Ned or boat beat (the farewell's posted speakers are Shawn, Slink, Jelly and TGG). No repeat."),
("| 1 | 0-4 s | Ned at the boat outside Jason's house, pointing at the screen. Hook card `MICHAEL SAW HIS BOAT` |",
 "| 1 | 0-4 s | Ned at the boat outside Jason's house, pointing at the screen. Hook card `HE SAYS IT'S NOT HIS` (a claim that matches his own words; no credit line) |"),
("| **Proof (Instagram first filter)** | **PASS for the gag, WEAK for the GTA 6 find** | **The \"my boat\" running gag is proven on Ned's own accounts:** TikTok",
 "| **Proof (Instagram first filter)** | **WEAK for the lead as built** | The lead's own beats (the denial, the GTA 6 find) are NOT proven on Instagram/TikTok: reposts with 9-84 likes; TikTok best 647 likes. **Background only, not the lead's beats:** the \"my boat\" gag on Ned's own TikTok (tile likes; the videos were not opened):"),
("- **S4 (worth testing at the build):** add 2 s of Ned's own TikTok \"Finally #MyBoat\" (Sep 2024, 2.2M likes, his real boat) before beat 3",
 "- **S4 (worth testing at the build):** add 2 s of Ned's own TikTok \"Finally #MyBoat\" (Sep 2024, 2.2M tile likes; what it shows is unknown until opened) before beat 3"),
("- **Not an ending:** Ned's \"we made your childhood\" message to fans moving to GTA 6 (Instagram `Df5rRuosI2o`, a Cameo collab, 18 Nov: 2M views, 235.8K likes, 75.8K shares). It is the strongest Ned number found anywhere, but it is a second topic (legacy, not the boat). It is noted as the seed of a separate legacy Short.",
 "- **Not an ending:** Ned's farewell message to the fans of GTA V moving on to GTA 6 (Instagram `Df5rRuosI2o`, a Cameo + ned_luke collab, posted 18 Nov 23:24 UTC: 2M views, 235.8K likes, 75.8K shares; opened). It is the strongest Ned number found anywhere, but it is a second topic (legacy, not the boat)."),
("**Titles (≤ 5 words):**\n- `Michael's Actor Spotted His Boat 🥹` (pick, 5 words, ~33 characters, true to what's shown);\n- `\"That's NOT My Boat\" 😳`;",
 "**Titles (≤ 5 words):**\n- `\"That's NOT My Boat\" 😳` (pick: his own words, a claim, nothing asserted beyond them);\n- `Michael's Actor Spotted His Boat 🥹` (dropped: \"his boat\" asserts what the fact box says we can't);"),
("- **Centre 110K.** 80 % band 30K-400K. P(≥ 150K) ≈ 35 %. P(≥ 500K) ≈ 7 %. The Instagram/TikTok pass lifted P(≥ 150K) by 2 points: the gag is proven at 2.2M likes. It did not move the centre, because the GTA 6 find itself is unproven.",
 "- **Centre 110K.** 80 % band 30K-400K. P(≥ 150K) ≈ 33 %. P(≥ 500K) ≈ 7 %. The Instagram/TikTok pass changed nothing: the lead's own beats are unproven there."),
("- **Bench:**\n  - Ned's \"career's already over\"",
 "- **Legacy vs boat, ranked:** Ned's farewell reel (2M views, 75.8K shares) is the bigger proven Ned beat. It ranks BELOW the boat today, because it is the 18 Nov farewell moment, the same lane our 369K \"Saying Goodbye To GTA 5\" already took that day, and it is 12 days old. Its seed is a separate legacy Short if Affan wants the GTA 5 cast again.\n- **Bench:**\n  - Ned's \"career's already over\""),
]
for a,b in R:
    if a not in s: print('MISSING:', a[:70])
    s=s.replace(a,b)
s=s.replace('the whole lead\'s','the lead\'s')
open(p,'w',encoding='utf-8').write(s)
r=open('README.md',encoding='utf-8').read()
r=r.replace("- **Best below-bar lead:** \"Michael's Actor Spotted His Boat 🥹\", locked at 110K (30K-400K), P(≥ 150K) ≈ 35 %.","- **Best below-bar lead:** `\"That's NOT My Boat\" 😳`, locked at 110K (30K-400K), P(≥ 150K) ≈ 33 %.")
r=r.replace("Next: the advisor's final call, a narrow re-read, one line to the hub, STOP for Affan's OK.**","Advisor x2 done, its fixes applied. Next: a narrow re-read, one line to the hub, STOP for Affan's OK.**")
r=r.replace("  - Instagram/TikTok partial (the gag is proven at 2.2M likes on his own TikTok; the GTA 6 find is not);","  - Instagram/TikTok partial; the lead's own beats are unproven there;")
r=r.replace("  - the advisor's final call and the re-read are not done yet.","  - the re-read is narrow, not a full cold read.")
r=r.replace("- `frames/`: GTA VI Trailer 2 contact sheets (the boat at 21.0-22.5 s).","- `frames/`: GTA VI Trailer 2 contact sheets (the boat enters at ~21.0 s and is still at the edge at 22.5 s, the last frame checked).")
open('README.md','w',encoding='utf-8').write(r)
print('done')
