# builds CLAIMS.tsv + CLAIMS.md from the hand-written rows below; checks every quote against its transcript
import re,os,glob
SRC={ # key: (file, who, proof read 11 Dec 2026, date said, before/after the Sept view-count change + 1 Oct 2026 originality change)
'bolt':('transcripts/bolt_1of10.ASR.txt','Bolt','3.24M subs, 5.65B views','about autumn 2025','before'),
'joe':('transcripts/joe_tubetalk.txt','Joe Sbiti','NOT CHECKABLE: his Shorts channels are never named','Mar 2026','before'),
'seenath':('transcripts/seenath_tubetalk.txt','Deven Seenath','NOT CHECKABLE: about 40 channels claimed, his own has 6.5M views; sells a programme','Jun 2026','before'),
'danilov':('transcripts/danilov_tubetalk.txt','Tim Danilov','NOT CHECKABLE: channel "Art of War" not found','about Jan 2026','before'),
'h23':('transcripts/hoyos_creatorscience_2023.txt','Jenny Hoyos','12.4M subs, 9.59B views','Oct 2023','before'),
'h26':('transcripts/hoyos_tubetalk_2026.txt','Jenny Hoyos','12.4M subs, 9.59B views','Sep 2026','between'),
'flynn':('transcripts/flynn_creatorscience_2025.txt','Pat Flynn','3.22M subs, 3.14B views (Short Pocket Monster)','Sep 2025','before'),
'dylan':('transcripts/dylan_tubetalk.txt','Dylan Ayres','3.23M subs, 3.49B views','Jun 2026','before'),
'jb':('transcripts/jordan_belcaster_vidiq_2023.txt','Dylan Jordan + Henry Belcaster','Jordan 148K subs; their big channel not found','Dec 2023','before'),
'gal':('transcripts/galloway_thread_2023-04-14.txt','Paddy Galloway','study of 33 channels, 5,400 Shorts','Apr 2023','before'),
'js':('transcripts/johnscott_1of10.ASR.txt','John Scott','435K subs, 394M views; sells a hook tool','May 2026','before'),
'radstads':('transcripts/radstads_1of10.ASR.txt','Radstads','own channel 3.1K subs; edits for Ludwig (7.12M subs, 136 of 152 Shorts past 500K since 14 Jul)','Dec 2025','before'),
'maher':('transcripts/maher_1of10.ASR.txt','Max Maher (The Clean Girl)','21.2M subs, 17.25B views','Jul 2026','before'),
'ritchie':('transcripts/ritchie_1of10.ASR.txt','René Ritchie (YouTube)','YouTube staff','30 Nov 2026','after'),
'sprouht':('transcripts/sprouht_1of10.ASR.txt','Sprouht','1.32M subs, 389M views, but 0 of 71 Shorts past 500K since June','Aug 2024','before'),
}
exec(open('tools/claims_rows.py',encoding='utf8').read())  # ROWS
norm=lambda s:re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"')).strip().lower()
cache={}; bad=0; out=[]
for i,r in enumerate(ROWS,1):
    voices=[]
    for k,t,q in r['say']:
        f,who,proof,date,era=SRC[k]
        if f not in cache: cache[f]=norm(open(f,encoding='utf8').read()) if os.path.exists(f) else ''
        n=len(q.split())
        if norm(q) not in cache[f] or n>=15: bad+=1; print('BAD',i,k,t,n,'words |',q)
        if re.match(r'\d+:\d\d$',t) and f.endswith('.txt') and os.path.exists(f):
            raw=open(f,encoding='utf8').read(); st=[(m.start(),m.group(1)) for m in re.finditer(r'\[(\d+:\d\d)\]',raw)]
            if st:
                blk=[raw[a:(st[x+1][0] if x+1<len(st) else len(raw))] for x,(a,l) in enumerate(st) if l==t]; near=[raw[a:(st[x+2][0] if x+2<len(st) else len(raw))] for x,(a,l) in enumerate(st) if l==t]
                strip=lambda z:norm(re.sub(r'\[\d+:\d\d\]','',z))
                if not any(norm(q) in strip(b) for b in blk+near): print('STAMP',i,k,t,[l for x,(a,l) in enumerate(st) if norm(q) in strip(raw[a:(st[x+1][0] if x+1<len(st) else len(raw))])][:3],q)
        voices.append((who,t,q,proof,date,era))
    out.append((i,r,voices))
with open('CLAIMS.tsv','w',encoding='utf8',newline='\n') as w:
    w.write('\t'.join(['no','topic','claim','who','time','quote','their proof (API, 11 Dec 2026)','date said','before or after the Sep-Oct 2026 changes','who disagrees','do they do it themselves','our numbers','n and file','verdict','mark'])+'\n')
    for i,r,V in out:
        if r.get('also'): V=V+[('second-hand','',r['also'],'press or YouTube page, see TUTORIALS.md','','')]
        for who,t,q,proof,date,era in V:
            w.write('\t'.join([str(i),r['topic'],r['claim'],who,t,q,proof,date,era,r.get('against','nobody in this set'),r.get('do','not checked'),r['ours'],r['n'],r['verdict'],MARK[i]])+'\n')
with open('CLAIMS.md','w',encoding='utf8',newline='\n') as w:
    w.write('# The claim table: what they say, and what our numbers say (11 Dec 2026)\n\nOne block per claim. Quotes are checked by script against the transcripts in `transcripts/`. "hit" = 500K+ views. The same rows are in `CLAIMS.tsv`.\n')
    for i,r,V in out:
        w.write(f"\n## {i}. {r['claim']}\n- **Our numbers: {r['verdict']}.** *[{MARK[i]}]* {r['ours']} ({r['n']})\n- **Who says it:**\n")
        for who,t,q,proof,date,era in V: w.write(f'  - {who} [{t}], {date}: "{q}" ({proof})\n')
        if r.get('also'): w.write(f"  - Second-hand: {r['also']}\n")
        w.write(f"- **Who disagrees:** {r.get('against','nobody in this set')}\n- **Do they do it themselves:** {r.get('do','not checked')}\n")
print('claims',len(out),'quotes',sum(len(v) for _,_,v in out),'bad',bad)
