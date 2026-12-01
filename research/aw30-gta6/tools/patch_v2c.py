import os, re
os.chdir(r"X:\Claude Projects\video-editor-client\video-editor\research\aw30-gta6")
p='PITCH.md'; s=open(p,encoding='utf-8').read()
R=[
("A week later he climbed aboard an old boat, saw a map of Los Santos on its screen, and claimed it.",
 "A week later he climbed aboard an old boat, saw a map of Los Santos on its screen, and (per JamerJame's description) said he thinks it might be Michael's. His exact words, and whether it's the same boat, are unknown until pulled."),
("- **Arc:** a running joke → his own denial → his own reversal.",
 "- **Arc:** a running joke → his own denial → a possible reversal in his own voice (unknown until heard)."),
("- **The viewer gets:** the man who played Michael still treats Michael's boat as his own, 13 years on, and the new game gave him one more reason to.",
 "- **The viewer gets:** the man who played Michael still treats Michael's boat as his own, 13 years on."),
("The viewer's judgment (\"it IS his boat\") is answered by Ned himself in Ep 4",
 "The viewer's judgment (\"it IS his boat\") may be answered by Ned himself in Ep 4 (unknown until pulled)"),
("**Michael's actor told everyone \"that's NOT my boat\", then a week later climbed aboard and changed his mind.**",
 "**Michael's actor said \"that's NOT my boat\", and a week later climbed aboard an old boat and may have changed his mind (unknown until heard).**"),
("Card `13 YEARS AGO, MICHAEL LOST IT`", "Card `IN GTA 5, MICHAEL'S BOAT WAS TAKEN`"),
("| his words about it being his boat (JamerJame: he \"thinks it might be Michael's\"; comments quote \"my boat\"). Exact line unknown until pulled |",
 "| his reaction (JamerJame: he \"thinks it might be Michael's\"; comments quote \"my boat\"). Exact line unknown until pulled |"),
("   - YouTube is blocked (flag since 27 Nov 07:58), and every Ned Luke source is on YouTube only. His Twitch has 1 old VOD and no GTA 6 streams.",
 "   - YouTube is blocked (flag since 27 Nov 07:58), and every GTA 6 playthrough source of Ned's is on YouTube only. His Twitch has 1 old VOD and no GTA 6 streams."),
("   - All his quoted words come from uploaders' descriptions (JamerJame, Wasted Cinema) and from comments.",
 "   - His quoted playthrough words come from uploaders' descriptions (JamerJame, Wasted Cinema) and from comments; his May 2025 reply comes from RockstarINTEL."),
]
for a,b in R:
    if a not in s: print('MISSING:', a[:80])
    s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s)
r=open('README.md',encoding='utf-8').read()
r=r.replace("A week later (Ep 4) he climbs aboard an old boat, sees Los Santos on its screen, and claims it.","A week later (Ep 4) he climbs aboard an old boat, sees Los Santos on its screen, and (per an uploader) thinks it might be Michael's; his words are unknown until pulled.")
r=r.replace("Advisor x2 done, its fixes applied. Next: a narrow re-read, one line to the hub, STOP for Affan's OK.**","Advisor x2 done; narrow re-read done, 9 fixes applied. Next: one line to the hub, then STOP for Affan's OK.**")
r=r.replace("  - the re-read is narrow, not a full cold read.","  - the re-read of v2 was narrow, not a full cold read.")
open('README.md','w',encoding='utf-8').write(r)
print('ok')
