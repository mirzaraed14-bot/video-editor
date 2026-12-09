# Rubric cells for the hub: MJ Shorts, matured, by story family x first telling, both codings (mine and blind).
import sys, os, csv
sys.stdout.reconfigure(encoding='utf-8')
TD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = list(csv.DictReader(open(os.path.join(TD, 'work', 'shape_crosswalk.tsv'), encoding='utf-8'), delimiter='\t'))
def per(r, a, b): return a <= r['date'] < b
def rate(rs):
    n = len(rs); h = sum(int(r['hit']) for r in rs); return f"{h}/{n}" + (f" = {round(100*h/n)} %" if n else '')
FAM = {'1', '2', '8'}
for coding, shp, fu, isF, isU in [('mine', 'mine_brief9', 'mine_fu', lambda v: v == 'F', lambda v: v in ('U', 'U?')),
                                   ('blind', 'blind_brief9', 'blind_fu', lambda v: v == 'N', lambda v: v == 'Y')]:
    print(f'\n### coding: {coding}')
    print('| cell | Apr-Jul | Aug-Nov | Sep-Nov | Oct-Nov |'); print('|---|---|---|---|---|')
    cells = [
        ('family (grief, love, kids), first telling', lambda r: r[shp] in FAM and isF(r[fu])),
        ('family, follow-up', lambda r: r[shp] in FAM and isU(r[fu])),
        ('family, any', lambda r: r[shp] in FAM),
        ('biopic / Jaafar', lambda r: r[shp] == '7'),
        ('injustice, conflict, conspiracy, Murray, other', lambda r: r[shp] in {'3', '4', '5', '6', '9'}),
        ('any shape, first telling', lambda r: isF(r[fu])),
        ('any shape, follow-up', lambda r: isU(r[fu])),
        ('his child speaks on camera', lambda r: r['kid_speaks'] == '1'),
        ('first telling + his child speaks', lambda r: r['kid_speaks'] == '1' and isF(r[fu])),
        ('MJ lane, all', lambda r: True),
    ]
    for lab, f in cells:
        rs = [r for r in R if f(r)]
        print(f"| {lab} | {rate([r for r in rs if per(r,'2026-04-01','2026-08-01')])} | {rate([r for r in rs if per(r,'2026-08-01','2026-11-30')])} | {rate([r for r in rs if per(r,'2026-09-01','2026-11-30')])} | {rate([r for r in rs if per(r,'2026-10-01','2026-11-30')])} |")
print('\nAug-Nov family rows (mine):')
for r in R:
    if per(r, '2026-08-01', '2026-11-30') and r['mine_brief9'] in FAM:
        print(f"  {r['date']} shape {r['mine_brief9']} fu {r['mine_fu']:2} blindfu {r['blind_fu']} kid {r['kid_speaks']} {int(r['views_9dec']):>10,} {'HIT' if r['hit']=='1' else '   '} {r['title'][:50]}")
