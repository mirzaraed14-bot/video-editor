import csv,json
from count import R
F={r['code']:r for r in csv.DictReader(open('tags/formats.tsv',encoding='utf-8-sig'),delimiter='\t')}
K={c:k for k,c in json.load(open('work/open_key.json')).items()}
O={r['code']:r for r in csv.DictReader(open('tags/openings.tsv',encoding='utf-8-sig'),delimiter='\t')}
cols=['result','views','read','date','group','code','id','title','length_s','first_face','first_voice','first_words','asked_to_face','promise_3s','voices','speakers','sources','old_or_new_footage','speakers_about_each_other(unreliable)','story','format','one_event','villain','who_hurt','flip','flip_s','last_voice','last_line','ending','end_mood','cuts_per_10s(floor)','shots(tagger)','cutaway_share','captions']
rows=[]
for c,r in R.items():
    res='CLIMBING' if c=='S72' else 'WINNER' if r['w'] else 'under 500K'
    rows.append([res,r['v'],'11 Dec' if c=='S72' else '9 Dec',r['date'],{'MJ-early':'MJ Apr-Jul','MJ-late':'MJ Aug-Nov','MJ-dec':'MJ Dec','other':'other people'}[r['g']],c,r['id'],r['t'],round(r['dur'],1),r['first_face'],r['first_voice'],r['first_words'],O.get(K.get(c,''),{}).get('to_face','?'),r['promise_3s'],r['voices'],r['speakers'],r['sources'],r['eras'],r['link'],r['story'],F[c]['format'] if c in F else '?',F[c]['one_event'] if c in F else '?',r['villain'],r['who_hurt'],r['turn'],r['turn_s'],r['last_voice'],r['last_line'],r['ending'],r['end_mood'],r['cuts10'],r['shots'],r['broll'],'burned in'])
J={'result':'WINNER','views':15652098,'read':'9 Dec','date':'2026-01-17','group':'other people','code':'S61','id':'FKr-ntxhCXA','title':"Jonah Hill Shouldn't Be Treated Like This (my row, not the blind reader's)",'length_s':68.0,'first_face':'SUBJECT','first_voice':'INTERVIEWER','first_words':'First of all, you smell good, which is surprising.','asked_to_face':'YES','cuts_per_10s(floor)':3.67,'captions':'burned in'}
rows.append([J.get(x,'') for x in cols])
rows.sort(key=lambda r:(['MJ Dec','MJ Aug-Nov','MJ Apr-Jul','other people'].index(r[4]),-r[1]))
with open('WINNERS-TABLE.tsv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter='\t'); w.writerow(cols); w.writerows(rows)
print(len(rows),sum(r[0]=='WINNER' for r in rows),sum(r[0]=='under 500K' for r in rows),set(len(r) for r in rows),len(cols))
