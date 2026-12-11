import sys
sys.stdout.reconfigure(encoding="utf-8")
def sub(p,pairs):
    s=open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,"w",encoding="utf-8",newline="\n").write(s); print(p,len(pairs))
Q=('Being with Patrick Stewart for the portion of the shoot, and','Being with Patrick Stewart for, you know, the portion of the shoot, and')
sub("VERDICT-v1-hemsworth.md",[Q]); sub("VERDICT-v2-feige.md",[Q])
sub("VERDICT.md",[Q,
 ("ours go over them (hub ruling 2). Face-centred\n  scale-up ~1.25x; no crop is aimed at BBC's marks.",
  "ours go over them (hub ruling 2). Face-centred\n  scale-up ~1.25x; no crop is aimed at BBC's marks. BBC's white title box (\"'Magical' - Florence Pugh on working with Sir Patrick Stewart\") sits over\n  her hairline until ~5 s of the file, so for about the first 3 s of this beat, and her name strap follows it (`proof/MOOV_sheet.jpg`). WhisperX\n  dropped her \"you know\"; BBC's captions show it."),
 ("The 0.48 s hesitation","The ~0.5 s hesitation"),
 ("0.07 s after \"him.\", so go straight into McKellen.","0.07 s after \"him.\", so go straight into McKellen. AP's \"Dec. 7 London\" dateline is burned in top right."),
 ("5:30.7-5:37.6, \"Courtesy: MARVEL STUDIOS\" burned in). No stills.","5:30.7-5:37.6, \"Courtesy: MARVEL STUDIOS\" and ABS-CBN's logo burned in): 1-2 s around the join only. No stills."),
 ("Florence Pugh, director Joe Russo and his friend Sir Ian McKellen\n  remember","Florence Pugh, director Joe Russo and Stewart's friend Sir Ian McKellen\n  remember"),
 ("True to Joe's \"brought a lot of us to tears\".","It rests on Joe's line alone (\"brought a lot of us to tears\")."),
 ("\n  compete for it.\n","\n  compete for it. AW's last 7 (read 9 Dec): Draco 25,958, MJ Neverland 65,036, Speed & MJ 33,393, Speed's mom 27,230, MJ tour 24,009, Nick Eh 30 GTA\n  2,132, Caine 42,485 (uploads after 9 Dec not read).\n"),
 ("6. **The last-day story is everywhere:**","6. **Beat 3 never says \"Stewart\".** \"A good man\" relies on the two beats before it and the label.\n7. **The last-day story is everywhere:**"),
 ("12 phrasings (`ig/LOADS.log`), plus the Pop Base and Marvel Studios profiles.","12 phrasings on this lane (`ig/LOADS.log`); the loads include the Pop Base and Marvel Studios profiles."),
 ("v3: @@COLD@@","v3 (11 Dec): no blockers; one wrong quote (Pugh's dropped \"you know\") and the factual fixes are applied."),
])
s=open("asr/HEARD.md",encoding="utf-8").read()+"\n### Correction, 11 Dec: MOOVyP9d5eY, Pugh says \"for, YOU KNOW, the portion of the shoot\"\nWhisperX dropped it and stretched \"for\" over 3.35-4.01. BBC's burned captions show it (`proof/MOOV_sheet.jpg`, 4th tile). Fixed in all three verdicts.\n"
open("asr/HEARD.md","w",encoding="utf-8",newline="\n").write(s)
