import datetime
p="README.md"; s=open(p,encoding="utf-8").read()
a="## ▶ STATUS: resume here\n"; b="- **~21:00 PKT 10 Dec: SHORTLIST.md written"
assert s.count(a)==1 and s.count(b)==1
new=f"""- **{datetime.datetime.now():%H:%M} PKT 11 Dec: VERDICT.md is v3. NO PICK, hold for the 14 Dec LA premiere.**
  - **Standing candidate F, 31.3 s:** Pugh (BBC) → Joe Russo (AP) → Ian McKellen (ET FHaMtscPJOM 1:04.08-1:07.62 + 1:09.88-1:13.27, "A good man ...
    and he achieved that"). Title "Patrick Stewart Made Them CRY 💔". Proof: ET's reel DfiOTk2G58G 65.2K likes / 2,913 shares.
  - **The hub's two calls:** McKellen's soft music bed (~20 dB under him, a named fail in PITCH-CHECKLIST § 2) and rule 5 (the test slot).
    If the bed is a no → **E-short** (Pugh → Joe, 24.4 s, every voice clean).
  - **Older versions:** `VERDICT-v2-feige.md` (Feige in the middle, 40.0 s), `VERDICT-v1-hemsworth.md` (TODAY's loud bed; hub: no Demucs download).
  - **Hub ruling 11 Dec:** SFX magazine's copy of the screened tribute (3rYcQyl2swI 3:06-3:11) may replace Pop Base's: silent, <= 3 s,
    labelled as a screening.
  - **Closed:** Feige heard in full; McKellen heard (0:00-4:00); Shanghai (nothing); no official HD upload of the tribute; the Russos' stage
    lines fail in all 3 copies.
  - **Open:** a human ear; TikTok; Romijn; Duke's zoom-out. Counts: API 4/14 on 11 Dec; IG 34 loads, 12 phrasings; YouTube browser 6 loads.
  - **If the premiere (14 Dec) brings a new HD Stewart line:** look first for the Russos and McKellen, and for a Marvel upload of the last-day
    film. Swap it in for beat 2 or 3 and re-run the gates.
"""
i=s.index(a)+len(a); j=s.index(b)
open(p,"w",encoding="utf-8",newline="\n").write(s[:i]+new+s[j:])
