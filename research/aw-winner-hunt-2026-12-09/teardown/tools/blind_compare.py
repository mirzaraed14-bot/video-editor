# Compare the session's shape tags (crosswalked to the BRIEF's 9 shapes) with a blind Sonnet pass (views hidden).
import sys, os, csv, importlib.util, statistics as st
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__)); TD = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location('t', os.path.join(HERE, 'teardown.py')); t = importlib.util.module_from_spec(spec)
real = sys.stdout; sys.stdout = open(os.devnull, 'w', encoding='utf-8'); sys.stdout.reconfigure = lambda **k: None
spec.loader.exec_module(t); sys.stdout = real
X = {'G': 1, 'L': 2, 'I': 3, 'J': 4, 'C': 4, 'R': 5, 'M': 6, 'B': 7, 'K': 8, 'T': 9, 'O': 9}
NAME = {1: 'family grief / death aftermath', 2: 'family love 🥹', 3: 'injustice / humiliation of MJ', 4: 'family conflict / exposé',
        5: 'conspiracy / rumour', 6: 'Murray / trial', 7: 'biopic / Jaafar', 8: 'kids', 9: 'other'}
rows = sorted([r for r in t.rows if r['lane'] == 'MJ'], key=lambda r: r['date'])
blind = {}
with open(os.path.join(TD, 'work', 'blind_tags.tsv'), encoding='utf-8') as f:
    rd = csv.reader(f, delimiter='\t'); next(rd)
    for p in rd:
        if p and p[0].strip().isdigit(): blind[int(p[0])] = dict(shape=int(p[1]), second=p[2].strip(), fu=p[3].strip(), note=p[4] if len(p) > 4 else '')
for i, r in enumerate(rows, 1):
    r['mine9'] = X[r['shape']]; b = blind.get(i, {}); r['blind9'] = b.get('shape'); r['bsec'] = b.get('second', ''); r['bfu'] = b.get('fu'); r['bnote'] = b.get('note', '')
mj = [r for r in rows if t.mature(r) and r['date'] >= '2026-04-01']
agree = sum(r['mine9'] == r['blind9'] for r in mj)
print(f'shape agreement (matured Apr-Nov MJ): {agree}/{len(mj)}')
agree2 = sum(r['mine9'] == r['blind9'] or str(r['mine9']) == r['bsec'] for r in mj)
print(f'agreement counting the blind second shape: {agree2}/{len(mj)}')
fu_map = {'F': 'N', 'U': 'Y', 'U?': 'Y', '?': '?'}
fa = [r for r in mj if r['fu'] != '?' and r['bfu'] in ('Y', 'N')]
print(f"first/follow-up agreement (both decided): {sum(fu_map[r['fu']] == r['bfu'] for r in fa)}/{len(fa)}")
print('\nDisagreements (shape):')
for r in mj:
    if r['mine9'] != r['blind9']:
        print(f"  {r['date']} {r['v9']:>10,} mine {r['mine9']}({r['shape']}) blind {r['blind9']}/{r['bsec'] or '-'}  {r['title'][:48]}  | {r['bnote']}")
P1, P2, SN = t.P1, t.P2, t.SN
def rate(rs):
    n = len(rs); h = sum(t.hit(r) for r in rs); return f"{h}/{n}" + (f" = {round(100*h/n)} %" if n else '')
print('\n| shape (BRIEF list) | mine Apr-Jul | blind Apr-Jul | mine Aug-Nov | blind Aug-Nov |'); print('|---|---|---|---|---|')
for k in range(1, 10):
    print(f"| {k} {NAME[k]} | {rate([r for r in mj if r['mine9']==k and P1(r)])} | {rate([r for r in mj if r['blind9']==k and P1(r)])} | {rate([r for r in mj if r['mine9']==k and P2(r)])} | {rate([r for r in mj if r['blind9']==k and P2(r)])} |")
print('\nblind follow-up coding:')
for lab, v in [('N first telling', 'N'), ('Y follow-up', 'Y'), ('? unsure', '?')]:
    print(f"  {lab}: Apr-Jul {rate([r for r in mj if r['bfu']==v and P1(r)])} | Aug-Nov {rate([r for r in mj if r['bfu']==v and P2(r)])}")
print('\npooled (blind): family wound or warmth = 1+2+8, plus 4 shown apart')
for lab, ks in [('1+2+8', {1, 2, 8}), ('1+2+4+8', {1, 2, 4, 8}), ('3+6', {3, 6}), ('5+9', {5, 9}), ('7', {7})]:
    print(f"  {lab}: mine Aug-Nov {rate([r for r in mj if r['mine9'] in ks and P2(r)])}, blind Aug-Nov {rate([r for r in mj if r['blind9'] in ks and P2(r)])} | mine Apr-Jul {rate([r for r in mj if r['mine9'] in ks and P1(r)])}, blind Apr-Jul {rate([r for r in mj if r['blind9'] in ks and P1(r)])}")
with open(os.path.join(TD, 'work', 'shape_crosswalk.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(['date', 'id', 'views_9dec', 'hit', 'mine_code', 'mine_brief9', 'blind_brief9', 'blind_second', 'mine_fu', 'blind_fu', 'kid_speaks', 'title'])
    for r in rows: w.writerow([r['date'], r['id'], r['v9'], int(t.hit(r)), r['shape'], r['mine9'], r['blind9'], r['bsec'], r['fu'], r['bfu'], r['kid'], r['title']])
