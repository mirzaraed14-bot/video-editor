# Assemble SEQUENCES-2026-12-09.md: header.md + per show (show_notes/<show>.md + the verbatim text from seqtext.py).
import subprocess,sys,os
sys.stdout.reconfigure(encoding='utf-8')
order=["100q","trailblazers","weaponized","hyperfixated","ninjas","sartain","lexis"]
out=[open('show_notes/_header.md',encoding='utf-8').read()]
for i,s in enumerate(order,1):
    p=f'show_notes/{s}.md'
    if not os.path.exists(p): continue
    out.append(open(p,encoding='utf-8').read())
    txt=subprocess.run([sys.executable,'-I','seqtext.py','spec.json',s],capture_output=True,text=True,encoding='utf-8').stdout
    out.append("\n**The text, word for word (extracted by `seqtext.py` from words.json; times are in the source episode):**\n"+txt+"\n---\n")
open('SEQUENCES-2026-12-09.md','w',encoding='utf-8').write("\n".join(out))
print("wrote", sum(len(x) for x in out), "chars")
