L="**PARKED by Affan, 11 Dec. Reopen only if the 14 Dec LA premiere brings a clean HD Stewart moment with strong outside proof.**"
p="VERDICT.md"; s=open(p,encoding="utf-8").read()
assert s.count("@@ADV@@")==1 and "PARKED" not in s
s=L+"\n\n"+s.replace("On v3: @@ADV@@","On v3: not run (the hub skipped it when Affan parked the idea).")
open(p,"w",encoding="utf-8",newline="\n").write(s)
p="README.md"; s=open(p,encoding="utf-8").read(); a="## ▶ STATUS: resume here\n"
assert s.count(a)==1
s=s.replace(a,a+"- "+L+" He had seen v1 (Pugh → Joe → Hemsworth), not v2 or v3. His reason, via the hub: the last Patrick Stewart Short didn't\n  do well. No more downloads, searches or advisor calls on this lane.\n")
open(p,"w",encoding="utf-8",newline="\n").write(s)
