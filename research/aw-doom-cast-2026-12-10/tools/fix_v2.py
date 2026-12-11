import sys,re
sys.stdout.reconfigure(encoding="utf-8")
p="VERDICT.md"; s=open(p,encoding="utf-8").read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r('''TikTok was not searched;
Feige's line has 1 Instagram phrasing, not 3; rule 5 (the test slot) is the hub's call.''','''TikTok was not searched;
Feige's line has 2 YouTube phrasings and 1 Instagram phrasing, not 3 each; 4 of the 10 Instagram searches served "No results"; rule 5 (the test
slot) is the hub's call.''')
i=s.index("**Premise (one line):**"); j=s.index("**Arc:**")
s=s[:i]+'''**Premise (one line):** for the people who made it, Patrick Stewart's last film was a dream come true, and his last-day speech brought many
of them to tears.

'''+s[j:]
r("  - He drops a word himself","  - **It opens mid-thought** (\"And seeing ... again\"), because it's the second half of his answer. The first half (5:36.4-5:54.2) calls the\n    X-Men cast reunion \"one level of dream come true\". He says \"Charles Xavier\" and \"he\", never \"Stewart\", so it leans on Pugh's line and the\n    label. Check by ear that it reads cold.\n  - He drops a word himself")
i=s.index("  - Framing: 9:16 at scale 1.78"); j=s.index("- **Beat 3:** Joe is")
s=s[:i]+'''  - Framing: 1.25x on a blurred fill, following his face. It's clearly crisper than the full-height 1.78x (`proof/feige_zoom_compare.jpg`).
    ABS-CBN's logo and the film title fall outside that frame because of where he sits. He's on camera for the whole line.
  - 15.7 s on one face needs cover. The same file has moving Marvel footage of Stewart at 5:30.7-5:37.6 (`proof/feige_stewart_cutaway.jpg`).
    It carries "Courtesy: MARVEL STUDIOS" top left and ABS-CBN's logo top right.
'''+s[j:]
r("names him in the first half second","names him within 0.5 s")
r("Working with him was a dream → the same from the first X-Men set → his last day.","Childhood dream (Pugh) → a dream since the first X-Men set (Feige) → his last day (Joe). Feige's is the loosest fit: he's talking\n  about Xavier meeting the Avengers, not about working with Stewart.")
r('''Feige is a
    shade softer than Prince but a pass (`anchor_feige.jpg`).''','''Feige is a
    shade softer than Prince at full height (`anchor_feige.jpg`) and passes the zoom-out test at 1.25x (`feige_zoom_compare.jpg`).''')
r('"when I was 26 years old in Toronto on the set of the first X-Men film"; "brought a lot','"brought a lot')
r("under the 525K tribute copy DiODwf61k74","under the tribute copy DiODwf61k74 (544K, read 11 Dec)")
r("Instagram: 10 phrasings. No re-cut","Instagram: 10 phrasings, 4 of them empty. No re-cut")
r("per Marvel's upload iUmHyeNfcXo)","per the title of Marvel's upload iUmHyeNfcXo, `api/videos_stewart.json`)")
r("It needs an ~80 MB Demucs download (Affan's OK) and a clean result.","It needs a Demucs model download (~80 MB, `lanes/premiere/lab-notes.md`:1263), which the hub ruled out on 11 Dec.")
r("| C (v1, needs Affan's OK) |","| C (v1, blocked) |")
r("Feige 3 (2 API, 1 browser);","Feige 2 (the 10 Dec Doomsday search that surfaced the interview, and \"Kevin Feige Patrick Stewart\"; a third returned 0 hits);")
r("- **Instagram:** 29 loads, 10 phrasings","- **Instagram:** 30 loads, 10 phrasings")
r("**Cold read of v2 (Sonnet, 11 Dec): @@COLD@@**","**Cold read of v2 (Sonnet, 11 Dec):** no blockers. Beat 2's words and edges, the durations and the shares match the files. 6 fixes and 5 nits\n  (the 12th line was a confirmation), applied above. The zoom-out test it asked for was run and passed.")
open(p,"w",encoding="utf-8").write(s); print(re.findall(r"@@\w+@@",s))
