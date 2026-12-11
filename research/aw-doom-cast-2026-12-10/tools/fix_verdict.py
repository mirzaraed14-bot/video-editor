import sys,re
sys.stdout.reconfigure(encoding="utf-8")
p="VERDICT.md"; s=open(p,encoding="utf-8").read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
a=s.index("# VERDICT"); b=s.index("---\n\n## 1.")
s=s[:a]+'''# VERDICT, aw-doom-cast: NO PICK clears the bar. Best candidate: "Patrick Stewart Made Them CRY 💔" (11 Dec 2026)

**NOT max effort yet:**
1. **The music bed under Hemsworth is not separated.** PITCH-CHECKLIST § 2 names music under the voice as a fail. Testing Demucs needs an
   ~80 MB model download, which needs Affan's OK (`lanes/premiere/lab-notes.md`:1263). Until it passes, beat 3 is OPEN.
2. Nothing has been checked by a human ear. Every line is WhisperX plus the burned-in captions.
3. TikTok was not searched.
4. @@FEIGE@@
5. @@SHANGHAI@@
6. Rule 5 (the test slot) is open, and it's the hub's call.

**Recommendation: no pick today. Hold for the 14 Dec LA premiere, with the sequence below as the standing candidate.** Why:
- p(500K+) = **5 %** (the Marvel base, no boost). AW's Marvel run is 0/7 at 500K (median 63,096), and AW's own Stewart Short did
  14,604 on 31 Oct.
- The speech is described, never shown in HD, and the payoff line carries a music bed.
- The premiere can fix exactly those two gaps: a clean HD Stewart line from the Russos, McKellen or Feige, or Marvel releasing the
  last-day film.
- If it brings nothing better, this candidate is still valid in release week. All its sources are on disk.

'''+s[b:]
r("**Lead = C: Pugh → Joe Russo → Hemsworth, 37.5 s.**","**Standing candidate = C: Pugh → Joe Russo → Hemsworth, 37.5 s.**")
r("- **Beat 2:** Joe is on camera the whole time; the 0.84 s hesitation in \"such a ... sweet\" stays.\n",
'''- **Beat 2:** Joe is on camera the whole time. The 0.48 s hesitation in "such a ... sweet" stays, and so does the 1.40 s pause after
  "crew" (27.48-28.88, under 2 s). **No tail pad:** AP's file ends at 34.90, 0.07 s after "him."
''')
r('''at most 3 s of Pop Base's capture of Marvel's tribute, over "speech to the crew". Label it
    "Marvel's tribute, screened at the London event, 7 Dec". It carries no spoken line, and its watermark is neither cropped nor
    blurred.''','''at most 3 s of Marvel's screened tribute, over "speech to the crew", labelled "Marvel's
    tribute, screened at the London event, 7 Dec". It carries no spoken line.
    - **Better copy found 11 Dec:** SFX magazine, https://www.youtube.com/watch?v=3rYcQyl2swI, 3:06-3:11 (Stewart with both arms
      raised, "LAST DAY ON SET", the crew applauding; `proof/sfx2_lastday.jpg`). It has no watermark. It's still a capture of a screen,
      so it's silent and cutaway-only. The ruling was written for Pop Base's copy; the hub confirms the swap.''')
a=s.index("- **Beat 3:** 0:46.62"); b=s.index("  - \"And I love\" follows TODAY's")
s=s[:a]+'''- **Beat 3:** TODAY's own cutaway (moving film footage of Stewart as Xavier) runs 0:46.34-0:54.64, measured by scene cuts
  (`proof/8OJU_windows.jpg`). So 8.0 s of this beat play under Stewart's picture. Hemsworth is on camera for the last 5.2 s, from
  "[And I've] had the alternative happen" to "want."
  - TODAY's burned captions read **"But he was, / he was everything"**; WhisperX writes one "he was" in both copies. Check by ear;
    nothing is cut inside the line either way.
'''+s[b:]
r('''**Premise (one line):** the stars of Patrick Stewart's last film say their childhood hero lived up to everything, right to the
last-day speech that left his crew in tears.''','''**Premise (one line):** the people who made Patrick Stewart's last film say he lived up to everything, right to the last-day speech
that brought many of them to tears.''')
r('''test: Ov8Ff8MM864, t70DxTOC1ns 43:38-47:38 and the Pop Base capture (`proof/QUALITY.md`).''','''test: Ov8Ff8MM864, t70DxTOC1ns 43:38-47:38 and SFX magazine 3rYcQyl2swI 0:00-2:00, found 11 Dec (`proof/QUALITY.md`).''')
r("only as the screened-tribute capture.","only in captures of the screened tribute. A search on 11 Dec found no official Marvel, Disney or cinema upload (`yt/LOADS.log`).")
a=s.index("| C+ | Pugh"); b=s.index("| B | Hemsworth (from")
s=s[:a]+'''| C+ | Pugh → Joe → TODAY host → Hemsworth from 0:44.78 | ~46.6 s | as C | the reversal | adds the host, on camera (Z5rJVC3jwL4 2:02.60-2:09.84): "And then you've got Sir Patrick Stewart. I mean, you wouldn't have known that would have been one of his last roles when you were working with him. But what's your fondest memory of getting to work with him?" Hemsworth then starts "It's just meeting him and spending time with him." It puts the "last role" in spoken words, but adds a non-famous voice and 9 s. **Affan's call** |
'''+s[b:]
r("**SOP first.** Rules 1, 3 and 5 are kills.","**SOP first.** Rules 1, 3 and 5 are kills. Rule 5 is OPEN.")
r("  - All three are native 1080x1920 first-party uploads, with every speaker on camera.\n","  - All three are native 1080x1920 first-party uploads of on-camera interviews. Pugh and Joe are on camera throughout.\n")
r("are at or above Prince (","are at Prince or better, with BBC's marks inside Pugh's reframe (")
r("  - Hemsworth's 46.6-54.3 runs under TODAY's own moving cutaway, which the rule allows.\n","  - Hemsworth is on camera for 5.2 of his 13.2 s. The rest runs under TODAY's own moving cutaway, which the rule allows.\n")
r("- **Rule 5 (niche 5/2): HUB.**","- **Rule 5 (niche 5/2): OPEN, kill-class, the hub decides.**")
r('''Frame 1 is inside "Being with Patrick Stewart". The last''','''The first word is "Being", cut in from the breath before it, and "Patrick
  Stewart" is spoken 0.4 s later. The last''')
r("| G1 Quotable image | WEAK-PASS |","| G1 Quotable image | PARTIAL |")
r("YouTube: 14 API searches today + 3 browser search pages. Instagram: 7 phrasings.","YouTube: 14 API searches on 10 Dec + 6 browser search pages. Instagram: 9 phrasings. Views are from `api/videos_beats.json`, read 10 Dec 23:36.")
r("| Source quality | PASS with 2 flags | Pictures as in rule 3.","| Source quality | **OPEN** (a fail until the bed is separated) | Pictures PASS, as in rule 3.")
r("The build has to separate it (Demucs, untested).","Demucs is untested and needs Affan's OK for the download. If it fails, the payoff fails and there is no Short.")
r("No Instagram post for Joe's or Hemsworth's Stewart lines (2 phrasings each).","Joe's, Hemsworth's and Duke's lines were not found on Instagram. Most of those searches served \"No results\", so that's a thin check, not proof of absence.")
r("say their hero lived up to everything, and that on his last day he made the crew cry","say he lived up to everything, and that his last-day speech brought many of them to tears")
r("timed to the release (in cinemas 17-18 Dec).","timed to the release (17 Dec in Australia per TODAY's host; \"In Theaters December 18\" per Marvel's upload iUmHyeNfcXo).")
r("2. **Music under Hemsworth's payoff** (Flag 1). If separation leaves artefacts, the payoff line is the weak spot.","2. **Music under Hemsworth's payoff** (Flag 1). If separation leaves artefacts, there's no payoff line and no Short.")
r("6. **The Shanghai event (10 Dec) may hold a better Feige or cast line.** Re-check on 11 Dec.","6. **The last-day story is already everywhere:** Pop Base 1.1M on Instagram, DiODwf61k74 544K on YouTube, and 10+ re-uploads.")
r("## 7. Prediction: NOT LOCKED (Shanghai re-check first, per the hub)","## 7. Prediction: NOT LOCKED (no pick; lock it only if Affan takes the candidate)")
r("  - Demucs on beat 3, with a check;","  - Demucs on beat 3, with a check (Affan's OK first);")
r("  - the optional capture cutaway (the Pop Base file is on disk: H-zpoYC8ZT0_s0-70, O09HEkfSZX0 not pulled).","  - the optional cutaway (SFX's copy is on disk: 3rYcQyl2swI_s120-240).")
r("  - 14 API searches today:","  - 14 API searches on 10 Dec (`api/READ.md`):")
r("  - 3 browser search pages for Pugh's ITV telling;","  - 6 browser search pages: Pugh's ITV telling ×3, Shanghai + Feige, SFX's stage footage, an official HD upload of the tribute;")
r("- **Instagram:** 26 loads, 7 phrasings","- **Instagram:** 28 loads, 9 phrasings")
r("joe russo patrick stewart),\n","joe russo patrick stewart\n  · winston duke patrick stewart · hemsworth sir patrick stewart doomsday; the last three served no results),\n")
r("13 videos, 19\n  sections; every beat window was transcribed (H-zpoYC8ZT0, a reaction re-up, was checked for picture only).","@@COUNT@@")
r("  - MlqYTDCCw50.\n","  - MlqYTDCCw50 ×2, 3rYcQyl2swI ×2, XGTAafyzLYw.\n")
r("the Russos (stage: fails)","the Russos (stage: fails in all 3 copies)")
r("  - On the final: PENDING.\n- **Cold read: PENDING.**","  - On the final: @@ADV@@\n- **Cold read (Sonnet, 11 Dec 03:37):** no blockers. All 3 quotes, the timings and the shares match the files. It listed 12 fixes and 8\n  nits; the ones that held up are applied above.")
open(p,"w",encoding="utf-8").write(s); print(re.findall(r"@@\w+@@",s))
