# AW winner-hunt teardown (9 Dec 2026). Read-only on its inputs; writes only into ../work/.
# Run: python -I tools/teardown.py   (from the teardown folder)
import json, re, os, sys, csv, statistics as st
from collections import defaultdict, OrderedDict
sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
TD = os.path.dirname(HERE)
RS = os.path.abspath(os.path.join(TD, '..', '..'))  # research/
U9 = os.path.join(RS, 'aw-winner-hunt-2026-12-09', 'aw_uploads_2026-12-09.json')
U2 = os.path.join(RS, 'aw-mj-viral-2026-12-02', 'api', 'uploads.json')
U5 = os.path.join(RS, 'aw-theory-book-2026-12-05', 'tables', 'aw.tsv')
WORK = os.path.join(TD, 'work'); os.makedirs(WORK, exist_ok=True)
HIT = 500_000

def sec(s):
    m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', s)
    if not m: return 0  # 'P0D' (one 2024 upload, a live/premiere stub)
    h, mi, se = [int(x or 0) for x in m.groups()]
    return h * 3600 + mi * 60 + se

d9 = json.load(open(U9, encoding='utf-8'))
d2 = {x['id']: x for x in json.load(open(U2, encoding='utf-8'))}
d5 = {}
with open(U5, encoding='utf-8') as f:
    for line in f:
        if line.startswith('#') or line.startswith('id\t'): continue
        p = line.rstrip('\n').split('\t')
        if len(p) >= 7: d5[p[0]] = {'pub': p[1], 'sec': int(p[2]), 'views': int(p[3])}

# ---- shape tags (primary shape, one per Short) -------------------------------------------
# G grief / death aftermath as the family lived it   L family love (🥹, warm turn)
# I injustice / humiliation of MJ by outsiders (police, media, MTV, rumours about his skin)
# J abuse inside the family, told by the victim (Joe's cruelty; La Toya's forced marriage)
# C family conflict / feud / betrayal between relatives   R conspiracy / rumour / "FAKE?" / "REVEALED"
# M Murray / the trial   B the biopic / Jaafar   K his kids' own story (Paris, Prince, Bigi)
# T thin / generic sympathy, no single event (BEATS.md C47 group)   O other (trivia, fame, legacy, humour)
# kid = 1 when a file says Prince/Paris/Bigi speaks on camera (WINNERS.md § 3 coding; Son EXPOSED by title)
# fu = F first telling / U follow-up of an earlier 2026 AW Short's core event ("?" = judgment call)
MJ = OrderedDict([
 ('-7mDkjhQqPs', ('B', 0, 'F',  'Jaafar remakes Thriller (BEATS C13)')),
 ('hLMf30gMPHY', ('O', 0, 'F',  'aura, edit lane (BEATS C28)')),
 ('9rbVcBa8PDc', ('O', 0, 'F',  'funny story (BEATS C27)')),
 ('CbnF9k8GmnQ', ('B', 0, 'F',  'Jaafar vocal prep (BEATS C48)')),
 ('K9EVU1xwyv8', ('B', 0, 'F',  'Jaafar moonwalk (BEATS C9)')),
 ('J20Di_QubPw', ('O', 0, 'F',  'humour (BEATS C48)')),
 ('toe8_3ZwW3w', ('O', 0, 'F',  'money trivia (BEATS C48)')),
 ('zeqFwyCcf5Q', ('O', 0, 'F',  'Marvel trivia (BEATS C48)')),
 ('I_bKySyFe9M', ('O', 0, 'F',  'fame (title)')),
 ('Jd7STI2SpWM', ('J', 0, 'F',  "Joe's cruelty in MJ's voice (BEATS C5)")),
 ('-DTfrKDt1II', ('O', 0, 'F',  'Lisa Marie marriage (BEATS C43)')),
 ('gmZzmY_eTio', ('O', 0, 'F',  'fame (BEATS C48)')),
 ('--OkHNSCjt0', ('O', 0, 'F',  'charts (BEATS C48)')),
 ('J5lCdBLfFxA', ('O', 0, 'F',  'fame (BEATS C48)')),
 ('-AISqaD06Wg', ('J', 0, 'U',  "Joe's teasing (BEATS C17; WT: question about his father)")),
 ('GucTAOLPWLo', ('G', 0, 'F',  'parents avoided the casket (BEATS C6)')),
 ('CDLI_ff2AQc', ('I', 0, 'F',  'police humiliation (BEATS C4)')),
 ('M0AyiRBU_E8', ('I', 0, '?',  'allegations lane (BEATS C21)')),
 ('EquM84vmAnw', ('I', 0, 'F',  'Tupac misjudged him (title)')),
 ('7SKInIjU9-0', ('G', 0, 'F',  'siblings last spoke to him (title)')),
 ('DVp1dcrtClk', ('I', 0, 'F',  'MTV humiliation (BEATS C14)')),
 ('22S0jBfvrZ0', ('R', 0, 'F',  'crash "linked" (title)')),
 ('OJvwtaDtezE', ('L', 0, 'U?', "never hit his kids, contrast with Joe (BEATS C22)")),
 ('1Xpr2Lc1FfM', ('I', 0, 'F',  'skin rumour (BEATS C2)')),
 ('ZYPvG1fY6vY', ('T', 0, '?',  'BEATS C47 generic group; content not in files')),
 ('CtVdFw5ky_o', ('I', 0, 'U',  'skin misunderstanding, 6 days after Rumor BROKE (BEATS C1)')),
 ('6c1h0a_tyBA', ('T', 0, 'U?', 'BEATS C47 generic group')),
 ('zHNFMpIJlOg', ('J', 0, 'U',  "La Toya on Joe's abuse (BEATS C8); Joe's cruelty told in May")),
 ('5pAkl-XWGH0', ('L', 0, 'U?', 'Joe loved Michael, reversal of May (BEATS C18)')),
 ('-4mEWVBMhFI', ('J', 0, 'F',  "La Toya's forced marriage (BEATS C7)")),
 ('4GmpqVMlS6Y', ('M', 0, 'F',  'family vs Murray (BEATS C10)')),
 ('LM3_gboKx1Q', ('M', 0, 'U',  'Murray lane, next day (BEATS C16)')),
 ('6g8m8XD7RjU', ('G', 0, 'U',  'final call answered too late; same source as Joe LOVED (BEATS C18)')),
 ('bYDUNZVM1b0', ('M', 1, 'U',  'Prince exposes Murray (BEATS C16; Prince by title)')),
 ('5dnrtjCBTYk', ('J', 0, '?',  'title only; content not in files')),
 ('tyMqgx-pX1s', ('C', 0, 'F',  'family attacks La Toya, 1993 line (BEATS C12)')),
 ('ndXLV9e9p6A', ('T', 0, 'U?', 'BEATS C47 generic group')),
 ('P9M_X1KlugM', ('T', 0, 'U?', 'BEATS C47 generic group')),
 ('no4eGGzRwVM', ('T', 0, 'U?', 'BEATS C47 generic group')),
 ('7temtxHoIps', ('C', 0, 'U',  'family united vs La Toya, a week after FRAUD (BEATS C12)')),
 ('kSqBcv7nifs', ('M', 0, 'U',  'Murray lane (BEATS C16)')),
 ('U6sqmIs8MpI', ('T', 0, 'U?', 'BEATS C47 generic group')),
 ('OgS4StiaIuM', ('R', 0, 'F',  'kids fake (BEATS C46)')),
 ('wxyMtqYeTZw', ('M', 0, 'U',  'doctor behind his death (title); Murray lane')),
 ('uXrHk6U1g80', ('R', 0, 'U',  'addiction "REVEALED" (BEATS C45; WINNERS U)')),
 ('N8t8ur5m88k', ('K', 1, 'F',  'Paris on his fame (WINNERS)')),
 ('PlzfxM2CiXs', ('R', 0, 'F',  'decoy body (BEATS C44)')),
 ('JrjfUjzTrLk', ('K', 1, 'F',  'Paris: no birthdays (WINNERS)')),
 ('iT4Jcaml6eg', ('B', 1, 'F',  'Prince x Jaafar fist bump (WINNERS; no wound line)')),
 ('krUpzg9T4mM', ('I', 0, 'U',  'media montage (BEATS C20; WINNERS U)')),
 ('_sC3etwU4pY', ('K', 1, 'F',  "Paris x Debbie: the kids' mother (WINNERS)")),
 ('YTv-6vHP3G8', ('I', 0, '?',  'Walters "Wacko Jacko" (BEATS C19); WINNERS excluded it')),
 ('fbfm3-msPqI', ('R', 0, 'F',  'marriage fake? (BEATS C43)')),
 ('ALn3odsbf0c', ('I', 0, 'U',  'police (BEATS C21; WINNERS U)')),
 ('EJzQa6yGQIQ', ('K', 1, 'F',  'masks (WINNERS)')),
 ('BHklDG2Rezw', ('I', 1, 'U',  'Prince on vitiligo (WINNERS U)')),
 ('QUBA-89NAn4', ('K', 1, 'F',  "Paris's attempt (WINNERS)")),
 ('xuRARsLf-u4', ('G', 0, 'U',  'Katherine at the morgue (WINNERS U)')),
 ('gzsyvZBlEDg', ('G', 0, 'U',  'the day he died (WINNERS U)')),
 ('E8FXtFOFqoo', ('G', 0, 'U',  'his body (WINNERS U; kid "—")')),
 ('tj3xw2s3Q8Y', ('K', 1, 'U',  'birthdays again (WINNERS U)')),
 ('GYla78biPeU', ('G', 0, 'U',  "Joe's regret (WINNERS U)")),
 ('KML3cJzhD8w', ('G', 0, 'U',  "Katherine's grief (WINNERS U)")),
 ('KZBAJxAiEJw', ('G', 0, 'U',  'Janet after his death (WINNERS U)')),
 ('R1ZNCFa6MKo', ('M', 0, 'U',  'Murray accuses him, "?" title (WINNERS U)')),
 ('PnKTuSt61uY', ('R', 0, 'F',  '"Disguised GANGSTER?!" title; content is business savvy (BEATS C38)')),
 ('5AgNTUMFb_8', ('K', 1, 'U?', "Paris's mental health (WINNERS U?)")),
 ('VBONtrm6ovo', ('C', 0, 'U',  'La Toya betrayal (WINNERS U)')),
 ('y1U-1Q8zGas', ('O', 0, 'F',  'Pepsi burn (WINNERS F)')),
 ('06cXi5cJXMQ', ('B', 1, 'F',  'Prince saw the film (WINNERS F)')),
 ('51D9GtWzjv4', ('C', 0, 'F',  'Jermaine jealous (WINNERS F)')),
 ('yH4MlRcs_a4', ('B', 0, 'U',  'siblings saw the film (WINNERS U)')),
 ('b0y6iNlO9tg', ('L', 1, 'U?', 'Joe hook, new turn (WINNERS U?)')),
 ('3ds37Vc63L0', ('C', 0, 'U',  'Joe (WINNERS U)')),
 ('eSjmysltfiQ', ('L', 1, 'U',  'BEST Dad storyline again (WINNERS § 4: "spent")')),
 ('qTI72XJBUIU', ('L', 0, 'U',  'BEST Dad replica (RESULTS 30 Nov)')),
 ('WBnPAzFwzBI', ('O', 0, 'F',  'too young')),
 ('qn9SYkFhCJk', ('O', 0, 'F',  'too young (Speed x MJ)')),
 ('K9mWBa6bxes', ('L', 0, 'F',  'too young')),
])
SHAPE_NAME = OrderedDict([
 ('G', 'grief / death aftermath'), ('L', 'family love 🥹'), ('I', 'injustice / humiliation by outsiders'),
 ('J', 'abuse inside the family, told by the victim'), ('C', 'family feud / betrayal'),
 ('R', 'conspiracy / rumour'), ('M', 'Murray / the trial'), ('B', 'biopic / Jaafar'),
 ('K', "his kids' own story"), ('T', 'thin / generic sympathy'), ('O', 'other (trivia, fame, humour)')])

HPS = {  # HP and Speed
 'h7ze3Ckj830': ('HP', 'someone else hated me'), 'avDFJMLKFxw': ('HP', 'own verdict on own work'),
 'p8fIsS5PhJ4': ('HP', 'own verdict on own work'), 'DwYbWNWRewY': ('HP', 'own verdict on own work'),
 'C_omxYl_9N0': ('HP', 'on-set blooper'),
 'I883j8Wu1kw': ('Speed', 'loss / heartbreak (Ronaldo)'), 'MFBIqsJSocM': ('Speed', 'journey'),
 'j-5uXQ7cWxU': ('Speed', 'family conflict (mom)'), 'jXnd11_ZB_8': ('Speed', 'family conflict (mom)'),
}

rows = []
for x in d9:
    s = sec(x['dur'])
    if s > 180: continue
    r = dict(id=x['id'], date=x['date'], sec=s, v9=x['views'], title=x['title'])
    r['v2'] = d2.get(x['id'], {}).get('views')
    r['v5'] = d5.get(x['id'], {}).get('views')
    r['pub'] = d5.get(x['id'], {}).get('pub')
    r['month'] = x['date'][:7]
    if x['id'] in MJ:
        sh, kid, fu, why = MJ[x['id']]
        r.update(lane='MJ', shape=sh, kid=kid, fu=fu, why=why)
    elif x['id'] in HPS:
        r.update(lane=HPS[x['id']][0], shape=HPS[x['id']][1], kid=0, fu='', why='')
    else:
        r.update(lane='other', shape='', kid=0, fu='', why='')
    rows.append(r)

# sanity: every MJ-keyword Short is tagged
kw = re.compile(r"Michael Jackson|Jaafar|Conrad Murray|Murray|La Toya|\bMJ\b", re.I)
for r in rows:
    if r['date'] >= '2026-01-01' and kw.search(r['title']) and r['lane'] != 'MJ':
        print('UNTAGGED MJ-keyword Short:', r['date'], r['id'], r['title'])
for k in MJ:
    if not any(r['id'] == k for r in rows): print('TAG WITHOUT ROW:', k)

YOUNG = '2026-11-30'  # posted on/after this = under 10 days old on 9 Dec: left out of rates
def mature(r): return r['date'] < YOUNG
def hit(r): return r['v9'] >= HIT
def rate(rs):
    n = len(rs); h = sum(hit(r) for r in rs)
    return f"{h}/{n}" + (f" = {round(100*h/n)} %" if n else '')
def med(rs):
    return f"{int(st.median([r['v9'] for r in rs])):,}" if rs else '-'

P1 = lambda r: '2026-04-01' <= r['date'] < '2026-08-01'
P2 = lambda r: '2026-08-01' <= r['date'] < YOUNG
JJ = lambda r: '2026-06-01' <= r['date'] < '2026-08-01'
SN = lambda r: '2026-09-01' <= r['date'] < YOUNG

mj = [r for r in rows if r['lane'] == 'MJ' and mature(r)]
out = []
def P(*a): out.append(' '.join(str(x) for x in a))

P('## MJ by month (Shorts <= 180 s, MJ lane by tag)')
P('| month | MJ Shorts | hits | rate | median |'); P('|---|---|---|---|---|')
for m in ['2026-04','2026-05','2026-06','2026-07','2026-08','2026-09','2026-10','2026-11']:
    rs = [r for r in mj if r['month'] == m]
    P(f"| {m} | {len(rs)} | {sum(hit(r) for r in rs)} | {rate(rs)} | {med(rs)} |")

P('\n## Shape x period (MJ, matured)')
P('| shape | Apr-Jul | Jun-Jul | Aug-Nov | Sep-Nov | all Apr-Nov | hits (views) |'); P('|---|---|---|---|---|---|---|')
for k, name in SHAPE_NAME.items():
    rs = [r for r in mj if r['shape'] == k]
    hits = ', '.join(f"{r['title'][:38]} {r['v9']:,}" for r in rs if hit(r))
    P(f"| {k} {name} | {rate([r for r in rs if P1(r)])} | {rate([r for r in rs if JJ(r)])} | {rate([r for r in rs if P2(r)])} | {rate([r for r in rs if SN(r)])} | {rate(rs)} | {hits} |")

P('\n## Story groups (MJ, matured)')
groups = OrderedDict([
 ('family wound or warmth (G+L+J+K)', 'GLJK'), ('family conflict / exposé (J+C)', 'JC'),
 ('outside world (I+M)', 'IM'), ('low-yield (R+T+O)', 'RTO'), ('biopic (B)', 'B')])
P('| group | Apr-Jul | Aug-Nov | Sep-Nov |'); P('|---|---|---|---|')
for g, ks in groups.items():
    rs = [r for r in mj if r['shape'] in ks]
    P(f"| {g} | {rate([r for r in rs if P1(r)])} | {rate([r for r in rs if P2(r)])} | {rate([r for r in rs if SN(r)])} |")

P('\n## Mix: share of MJ Shorts per shape')
P('| shape | Apr-Jul n | Aug-Nov n |'); P('|---|---|---|')
for k, name in SHAPE_NAME.items():
    P(f"| {k} | {sum(1 for r in mj if r['shape']==k and P1(r))} | {sum(1 for r in mj if r['shape']==k and P2(r))} |")

P('\n## First telling vs follow-up (MJ, matured; ? = judgment call, counted as shown)')
P('| coding | Apr-Jul | Aug-Nov |'); P('|---|---|---|')
for lab, f in [('F (first telling)', lambda r: r['fu'] == 'F'), ('U (follow-up, incl. U?)', lambda r: r['fu'] in ('U', 'U?')),
               ('U only (no "?")', lambda r: r['fu'] == 'U'), ('? (unknown)', lambda r: r['fu'] == '?')]:
    rs = [r for r in mj if f(r)]
    P(f"| {lab} | {rate([r for r in rs if P1(r)])} | {rate([r for r in rs if P2(r)])} |")
P('| his child speaks (kid=1) | ' + rate([r for r in mj if r['kid'] and P1(r)]) + ' | ' + rate([r for r in mj if r['kid'] and P2(r)]) + ' |')
P('| F + child speaks | ' + rate([r for r in mj if r['kid'] and r['fu']=='F' and P1(r)]) + ' | ' + rate([r for r in mj if r['kid'] and r['fu']=='F' and P2(r)]) + ' |')
P('| F, no child | ' + rate([r for r in mj if not r['kid'] and r['fu']=='F' and P1(r)]) + ' | ' + rate([r for r in mj if not r['kid'] and r['fu']=='F' and P2(r)]) + ' |')

def lb(s):
    return '<=30' if s <= 30 else '31-35' if s <= 35 else '36-40' if s <= 40 else '41-50' if s <= 50 else '51-180'
P('\n## Length (MJ, matured)')
P('| seconds | Apr-Jul | Aug-Nov | all |'); P('|---|---|---|---|')
for b in ['<=30', '31-35', '36-40', '41-50', '51-180']:
    rs = [r for r in mj if lb(r['sec']) == b]
    P(f"| {b} | {rate([r for r in rs if P1(r)])} | {rate([r for r in rs if P2(r)])} | {rate(rs)} |")
P('median length, hits vs misses: Apr-Jul', st.median([r['sec'] for r in mj if P1(r) and hit(r)]), 'vs', st.median([r['sec'] for r in mj if P1(r) and not hit(r)]),
  '| Aug-Nov', st.median([r['sec'] for r in mj if P2(r) and hit(r)]), 'vs', st.median([r['sec'] for r in mj if P2(r) and not hit(r)]))
P('median length by period: Apr-Jul', st.median([r['sec'] for r in mj if P1(r)]), '| Aug-Nov', st.median([r['sec'] for r in mj if P2(r)]))
allm = [r for r in rows if mature(r) and r['date'] >= '2026-01-01']
P('\n## Length, all 2026 Shorts (matured)')
P('| seconds | Jan-Jul | Aug-Nov |'); P('|---|---|---|')
for b in ['<=30', '31-35', '36-40', '41-50', '51-180']:
    rs = [r for r in allm if lb(r['sec']) == b]
    P(f"| {b} | {rate([r for r in rs if r['date'] < '2026-08-01'])} | {rate([r for r in rs if r['date'] >= '2026-08-01'])} |")

# cadence
import datetime as dt
def days_in(m):
    y, mo = map(int, m.split('-')); a = dt.date(y, mo, 1); b = dt.date(y + (mo == 12), mo % 12 + 1, 1); return (b - a).days
P('\n## Cadence by month (all Shorts <= 180 s posted; rates on matured)')
P('| month | Shorts | per week | MJ Shorts | MJ per week | all-Shorts hit rate | MJ hit rate | non-MJ hit rate |'); P('|---|---|---|---|---|---|---|---|')
for m in ['2026-04','2026-05','2026-06','2026-07','2026-08','2026-09','2026-10','2026-11']:
    a = [r for r in rows if r['month'] == m]
    mm = [r for r in a if r['lane'] == 'MJ']
    nd = days_in(m)
    P(f"| {m} | {len(a)} | {len(a)*7/nd:.1f} | {len(mm)} | {len(mm)*7/nd:.1f} | {rate([r for r in a if mature(r)])} | {rate([r for r in mm if mature(r)])} | {rate([r for r in a if mature(r) and r['lane']!='MJ'])} |")

# per-Short spacing: MJ Shorts in the 7 days before, days since previous MJ Short
mjall = sorted([r for r in rows if r['lane'] == 'MJ'], key=lambda r: (r['pub'] or r['date']))
def D(r): return dt.date.fromisoformat(r['date'])
for i, r in enumerate(mjall):
    prev = [q for q in mjall[:i] if 0 <= (D(r) - D(q)).days <= 7 and q is not r]
    r['mj7'] = len(prev)
    r['gap'] = (D(r) - D(mjall[i-1])).days if i else None
P('\n## Spacing: MJ Shorts posted in the 7 days before (MJ, matured)')
P('| MJ Shorts in prior 7 days | Apr-Jul | Aug-Nov |'); P('|---|---|---|')
for lab, f in [('0-1', lambda r: r['mj7'] <= 1), ('2', lambda r: r['mj7'] == 2), ('3+', lambda r: r['mj7'] >= 3)]:
    P(f"| {lab} | {rate([r for r in mj if f(r) and P1(r)])} | {rate([r for r in mj if f(r) and P2(r)])} |")
P('\n## Spacing: days since the previous MJ Short')
P('| gap | Apr-Jul | Aug-Nov |'); P('|---|---|---|')
for lab, f in [('0-1 days', lambda r: r['gap'] is not None and r['gap'] <= 1), ('2-3 days', lambda r: r['gap'] is not None and 2 <= r['gap'] <= 3), ('4+ days', lambda r: r['gap'] is not None and r['gap'] >= 4)]:
    P(f"| {lab} | {rate([r for r in mj if f(r) and P1(r)])} | {rate([r for r in mj if f(r) and P2(r)])} |")

# title features
EMO = re.compile('[\U0001F300-\U0001FAFF☀-➿⭐⬆↔-⇿]')
def emo(t): return EMO.findall(t)
for r in rows:
    e = emo(r['title']); r['n_emoji'] = len(e); r['emo'] = ''.join(e)
    r['whyhow'] = bool(re.match(r'(Why|How|What)\b', r['title']))
    r['caps'] = bool(re.search(r'\b[A-Z][A-Z*]{2,}\b', re.sub(r'\b(MJ|TV|MTV|IMAX|GTA|CBum|WWE|NPC|USA|GOTY)\b', '', r['title'])))
    r['q'] = '?' in r['title']
    r['chars'] = len(EMO.sub('', r['title']).strip())
P('\n## Title features (MJ, matured)')
P('| feature | Apr-Jul share | Apr-Jul rate with / without | Aug-Nov share | Aug-Nov rate with / without |'); P('|---|---|---|---|---|')
feats = [('two emoji', lambda r: r['n_emoji'] >= 2), ('💔 present', lambda r: '💔' in r['title']), ('💔 is the only emoji', lambda r: r['emo'] == '💔'),
         ('😭 or 😢 present', lambda r: ('😭' in r['title'] or '😢' in r['title'])), ('🥹 present', lambda r: '🥹' in r['title']),
         ('starts Why/How/What', lambda r: r['whyhow']), ('a CAPS word', lambda r: r['caps']), ('a question mark', lambda r: r['q'])]
for lab, f in feats:
    a = [r for r in mj if P1(r)]; b = [r for r in mj if P2(r)]
    P(f"| {lab} | {sum(f(r) for r in a)}/{len(a)} | {rate([r for r in a if f(r)])} / {rate([r for r in a if not f(r)])} | {sum(f(r) for r in b)}/{len(b)} | {rate([r for r in b if f(r)])} / {rate([r for r in b if not f(r)])} |")
P('median title length (chars, no emoji): Apr-Jul', st.median([r['chars'] for r in mj if P1(r)]), '| Aug-Nov', st.median([r['chars'] for r in mj if P2(r)]))
P('\n## Emoji pattern by month (MJ)')
for m in ['2026-04','2026-05','2026-06','2026-07','2026-08','2026-09','2026-10','2026-11']:
    rs = [r for r in mj if r['month'] == m]
    from collections import Counter
    P(m, dict(Counter(r['emo'] or '(none)' for r in rs).most_common()))

# posting hour (UTC, from the 5 Dec pull)
P('\n## Posting hour (UTC from aw.tsv; PKT = UTC+5) by month, MJ')
for m in ['2026-04','2026-05','2026-06','2026-07','2026-08','2026-09','2026-10','2026-11']:
    hs = [int(r['pub'][11:13]) for r in mj if r['month'] == m and r['pub']]
    P(m, 'n', len(hs), 'median UTC hour', st.median(hs) if hs else '-', 'hours', sorted(hs))
def hb(h): return '00-05' if h < 6 else '06-11' if h < 12 else '12-17' if h < 18 else '18-23'
P('| UTC hour | Apr-Jul MJ | Aug-Nov MJ |'); P('|---|---|---|')
for b in ['00-05', '06-11', '12-17', '18-23']:
    P(f"| {b} | {rate([r for r in mj if r['pub'] and hb(int(r['pub'][11:13]))==b and P1(r)])} | {rate([r for r in mj if r['pub'] and hb(int(r['pub'][11:13]))==b and P2(r)])} |")
P('weekday (Mon=0) MJ hit rate:')
for wd in range(7):
    rs = [r for r in mj if D(r).weekday() == wd]
    P(' ', wd, 'Apr-Jul', rate([r for r in rs if P1(r)]), 'Aug-Nov', rate([r for r in rs if P2(r)]))

# age effect
P('\n## Age effect: growth 2 Dec -> 9 Dec by age on 2 Dec (all Shorts with both reads)')
ref2 = dt.date(2026, 12, 2)
buckets = [(0, 7), (8, 14), (15, 30), (31, 60), (61, 120), (121, 400)]
P('| age on 2 Dec (days) | n | median growth % | mean growth % | max growth (Short) | Shorts that crossed 500K in the week |'); P('|---|---|---|---|---|---|')
for lo, hi in buckets:
    rs = [r for r in rows if r['v2'] and lo <= (ref2 - D(r)).days <= hi and r['date'] >= '2025-01-01']
    if not rs: continue
    g = [(r['v9'] - r['v2']) / r['v2'] * 100 for r in rs]
    mx = max(rs, key=lambda r: (r['v9'] - r['v2']) / r['v2'])
    crossed = [r['title'][:40] for r in rs if r['v2'] < HIT <= r['v9']]
    P(f"| {lo}-{hi} | {len(rs)} | {st.median(g):.2f} | {st.mean(g):.2f} | {(mx['v9']-mx['v2'])/mx['v2']*100:.0f} % {mx['title'][:36]} ({mx['v2']:,} -> {mx['v9']:,}) | {crossed or 'none'} |")
P('\nNov Shorts under 500K: views 2 Dec / 5 Dec / 9 Dec and weekly growth')
for r in sorted([r for r in rows if '2026-11-01' <= r['date'] < YOUNG and not hit(r)], key=lambda r: r['date']):
    g = (r['v9'] - r['v2']) / r['v2'] * 100 if r['v2'] else None
    P(f"  {r['date']} {r['title'][:45]:45} {r['v2'] or '-':>9} {r['v5'] or '-':>9} {r['v9']:>9,}  {'' if g is None else f'{g:.1f} %'}")
P('\nNear the line (400K-650K) by period (MJ, matured):')
for r in sorted([r for r in mj if 400_000 <= r['v9'] < 650_000], key=lambda r: r['date']):
    P(f"  {r['date']} {r['v9']:>10,} {'HIT' if hit(r) else 'miss'} {r['title'][:50]}")

open(os.path.join(WORK, 'tables.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
with open(os.path.join(WORK, 'tagged_shorts.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t')
    w.writerow(['date', 'pub_utc', 'id', 'sec', 'views_2dec', 'views_5dec', 'views_9dec', 'hit', 'lane', 'shape', 'kid_speaks', 'first_or_followup', 'mj_in_prior_7d', 'days_since_prev_mj', 'n_emoji', 'tag_note', 'title'])
    for r in sorted(rows, key=lambda r: r['date']):
        if r['date'] < '2026-01-01': continue
        w.writerow([r['date'], r['pub'] or '', r['id'], r['sec'], r['v2'] or '', r['v5'] or '', r['v9'], int(hit(r)), r['lane'], r['shape'], r['kid'], r['fu'], r.get('mj7', ''), r.get('gap', ''), r['n_emoji'], r['why'] if r['lane']=='MJ' else '', r['title']])
print('\n'.join(out))

# ---- appended: core-shape first/follow-up split, lanes by period, HP/Speed rows ----
out2 = []
def Q(*a): out2.append(' '.join(str(x) for x in a))
CORE = set('GLIJCMBK')
Q('\n## First telling vs follow-up, core story shapes only (G L I J C M B K; R T O left out)')
Q('| coding | Apr-Jul | Aug-Nov |'); Q('|---|---|---|')
for lab, f in [('F first telling', lambda r: r['fu'] == 'F'), ('U follow-up (incl. U?)', lambda r: r['fu'] in ('U', 'U?'))]:
    rs = [r for r in mj if r['shape'] in CORE and f(r)]
    Q(f"| {lab} | {rate([r for r in rs if P1(r)])} | {rate([r for r in rs if P2(r)])} |")
Q('share of MJ Shorts that were follow-ups (U or U?): Apr-Jul', sum(1 for r in mj if P1(r) and r['fu'] in ('U','U?')), 'of', sum(1 for r in mj if P1(r)),
  '| Aug-Nov', sum(1 for r in mj if P2(r) and r['fu'] in ('U','U?')), 'of', sum(1 for r in mj if P2(r)))
Q('\nfollow-ups, core shapes, listed:')
for r in sorted([r for r in mj if r['shape'] in CORE and r['fu'] in ('U','U?')], key=lambda r: r['date']):
    Q(f"  {r['date']} {r['shape']} {r['fu']:2} {r['v9']:>10,} {'HIT' if hit(r) else '   '} {r['title'][:52]}")
Q('\n## Lanes by period (all Shorts <= 180 s, matured)')
Q('| lane | Jan-Mar | Apr-Jul | Aug-Nov | Sep-Nov |'); Q('|---|---|---|---|---|')
for ln in ['MJ', 'HP', 'Speed', 'other']:
    rs = [r for r in rows if r['lane'] == ln and mature(r) and r['date'] >= '2026-01-01']
    Q(f"| {ln} | {rate([r for r in rs if r['date'] < '2026-04-01'])} | {rate([r for r in rs if P1(r)])} | {rate([r for r in rs if P2(r)])} | {rate([r for r in rs if SN(r)])} |")
Q('\nHP and Speed rows (all, incl. young):')
for r in sorted([r for r in rows if r['lane'] in ('HP', 'Speed')], key=lambda r: r['date']):
    Q(f"  {r['date']} {r['lane']:5} {r['shape']:28} {r['sec']:>3}s {r['v2'] or '-':>9} -> {r['v9']:>10,} {r['title'][:50]}")
Q('\nother-lane hits Aug-Nov:', [(r['date'], r['title'][:40], r['v9']) for r in rows if r['lane']=='other' and P2(r) and hit(r)])
open(os.path.join(WORK, 'tables.md'), 'a', encoding='utf-8').write('\n'.join(out2) + '\n')
print('\n'.join(out2))
