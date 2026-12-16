"""The script as data, v2 (after advisor call #2). `python -I rows.py` prints the timing, the narration share,
the seconds per speaker, per chapter and per source, for the two variants.
Clip times: seconds in the file (machine word times, NOT heard). A clip row lists its kept segments; each segment
has a speaker. 'est' = a chunk-level time (re-time by ear): the length given is an estimate.
Affan rows: words / 2.99 words per second (measured, projects/paris-jackson-both-versions) + 0.4 s breath.
Clip rows: kept seconds + 0.25 s per clip + 0.3 s per internal cut.
v1 (untrimmed, 251 Affan words) is kept in rows_v0_untrimmed.py."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
WPS = 2.99

A = {
 'A1': "Most people only know the second half of that answer. We even made a Short about it. This video starts with the first word. Myself.",
 'A2': "In that same interview, Oprah asked him if his childhood was really lost.",
 'A3': "So in 1988, he bought a ranch in California's Santa Ynez Valley. It was called Sycamore Valley Ranch. He gave it a new name.",
 'A4': "He named it after Peter Pan.",
 'A4full': "He named it after Peter Pan, the boy who never grew up.",
 'A5': "About twenty-seven hundred acres. A Ferris wheel, a roller coaster, arcades, a train, a zoo. And a movie theater, with something built into its walls. We'll come back to that.",
 'A6': "Not every guest was famous. Here's the rest of his answer to Oprah.",
 'A12': "Then he grew up. And the park got even further away.",
 'A13': "And here's what the people who went through those gates say.",
 'A7': "In our Short, we cut this next clip fourteen seconds early. We cut the most important part.",
 'A8': "So the rides weren't theirs. But his kids could earn a turn.",
 'A11': "Back in 1993, Oprah asked him about the childhood he lost.",
 'A9': "He said that in 2003. Two years later, he left Neverland, and he never lived there again. Most of the rides were sold. In 2009, he died. The ranch went back to its old name, Sycamore Valley Ranch, and it was listed for a hundred million dollars. In 2020, it sold for a reported twenty-two million.",
 'A10opt': "So both answers were true. He built it for the boy who cried at that park across the street. Then he opened the gates to children who couldn't go to a park either.",
 'A9v2': "He said that in 2003. In 2005, he was acquitted at his trial, and he left Neverland for good. Most of the rides were sold. In 2009, he died. The ranch went back to its old name, Sycamore Valley Ranch, and it was listed for a hundred million dollars. In 2020, it sold for a reported twenty-two million.",
}

# (row, chapter, kind, source, [(in, out, speaker), ...], flags)   kind: CLIP | PULL | AFFAN-CAM | AFFAN-VO
R = [
 ('R1', '0 COLD OPEN', 'CLIP', 'OPRAH', [(2385.15, 2393.21, 'Oprah')], ''),
 ('R2', '0 COLD OPEN', 'CLIP', 'OPRAH', [(2393.47, 2394.97, 'Michael')], ''),
 ('R3', '0 COLD OPEN', 'CLIP', 'CHD', [(500.59, 511.50, 'Paris')], ''),
 ('R4', '0 COLD OPEN', 'CLIP', 'OPRAH', [(2441.69, 2443.03, 'Oprah'), (2443.55, 2443.95, 'Michael'), (2445.69, 2446.85, 'Michael')], ''),
 ('R5', '0 COLD OPEN', 'AFFAN-CAM', 'A1', [], ''),
 ('R6', '1 THE PARK', 'AFFAN-VO', 'A2', [], ''),
 ('R7', '1 THE PARK', 'CLIP', 'OPRAH', [(615.76, 646.06, 'Michael')], ''),
 ('R8', '1 THE PARK', 'CLIP', 'OPRAH', [(763.71, 780.91, 'Michael')], ''),
 ('R9', '1 THE PARK', 'CLIP', 'OPRAH', [(545.36, 551.60, 'Michael'), (552.10, 554.46, 'Oprah'), (554.92, 557.28, 'Michael')], ''),
 ('R10', '1 THE PARK', 'CLIP', 'KATPMH', [(470.04, 474.36, 'Katherine')], ''),
 ('R10b', '2 THE PRISON', 'AFFAN-CAM', 'A12', [], ''),
 ('R11', '2 THE PRISON', 'CLIP', 'WALTERS97', [(214.71, 224.51, 'Michael')], 'RTL logo'),
 ('R12', '2 THE PRISON', 'CLIP', 'PHM', [(1299.70, 1311.02, 'Michael'), (1314.64, 1322.36, 'Michael')], 'chunk words: re-time by ear'),
 ('R13', '2 THE PRISON', 'CLIP', 'PHM', [(1487.42, 1490.12, 'Michael'), (1494.10, 1499.76, 'Michael')], 'speaker check'),
 ('R14', '2 THE PRISON', 'CLIP', 'HOTBOX', [(1052.62, 1061.06, 'Prince'), (1068.08, 1070.10, 'Prince')], 'ad bar'),
 ('R15', '3 SO HE BUILT ONE', 'AFFAN-VO', 'A3', [], ''),
 ('R16', '3 SO HE BUILT ONE', 'CLIP', 'WALTERS97', [(356.0, 366.0, 'Michael')], 'est; RTL logo'),
 ('R17', '3 SO HE BUILT ONE', 'CLIP', '60MIN', [(110.20, 113.48, 'Bradley'), (114.24, 128.48, 'Michael'), (135.34, 137.60, 'Michael'), (149.04, 154.08, 'Michael')], 'Dec 2003'),
 ('R18', '3 SO HE BUILT ONE', 'AFFAN-VO', 'A4', [], ''),
 ('R19', '3 SO HE BUILT ONE', 'CLIP', 'BASH2', [(71.80, 85.10, 'Michael')], 'chunk words; Bashir doc'),
 ('R20', '3 SO HE BUILT ONE', 'AFFAN-VO', 'A5', [], ''),
 ('R21', '3 SO HE BUILT ONE', 'CLIP', 'OPRAH', [(2435.39, 2441.69, 'Michael'), (2447.85, 2448.79, 'Oprah'), (2449.33, 2450.49, 'Michael'), (2451.03, 2452.61, 'Oprah'), (2452.99, 2454.87, 'Michael')], ''),
 ('R22', '3 SO HE BUILT ONE', 'CLIP', 'PHM', [(2083.98, 2087.88, 'Michael')], ''),
 ('R23', '3 SO HE BUILT ONE', 'CLIP', 'HOTBOX', [(4136.28, 4144.89, 'Prince'), (4148.05, 4157.28, 'Prince')], 'ad bar'),
 ('R24b', '4 INSIDE THE GATES', 'AFFAN-CAM', 'A13', [], ''),
 ('R25', '4 INSIDE THE GATES', 'CLIP', 'TUCKER-K', [(99.65, 111.12, 'Tucker')], ''),
 ('R26', '4 INSIDE THE GATES', 'PULL', 'Tucker Live (Netflix), YT copy Pop Flix 09FWf5TEPOQ 7:29-8:38', [(0, 20.0, 'Tucker')], 'pull; est'),
 ('R27', '4 INSIDE THE GATES', 'PULL', 'Kimmel 07hqWMcLWI8 5:11-5:27', [(0, 16.0, 'Eddie Murphy')], 'pull'),
 ('R28', '4 INSIDE THE GATES', 'PULL', 'pp9_rix7zqQ 2:28-3:09', [(0, 14.0, 'Steve Harvey')], 'pull; est; baked bleeps'),
 ('R29', '4 INSIDE THE GATES', 'CLIP', 'JAAFAR', [(103.30, 110.84, 'Jaafar')], ''),
 ('R30', '5 WHO IT WAS FOR', 'AFFAN-CAM', 'A6', [], ''),
 ('R31', '5 WHO IT WAS FOR', 'CLIP', 'OPRAH', [(2393.47, 2405.07, 'Michael'), (2405.31, 2405.85, 'Oprah'), (2405.95, 2406.60, 'Michael')], ''),
 ('R32', '5 WHO IT WAS FOR', 'AFFAN-CAM', 'A7', [], ''),
 ('R33', '5 WHO IT WAS FOR', 'CLIP', 'OPRAH', [(2571.53, 2587.60, 'Oprah'), (2593.07, 2595.91, 'Michael'), (2596.73, 2616.60, 'Michael')], ''),
 ('R34', '5 WHO IT WAS FOR', 'CLIP', 'OPRAH', [(2542.31, 2553.57, 'Michael')], ''),
 ('R34b', '5 WHO IT WAS FOR', 'AFFAN-OPT', 'A10opt', [], 'optional'),
 ('R35', '5 WHO IT WAS FOR', 'AFFAN-CAM', 'A8', [], ''),
 ('R36', '5 WHO IT WAS FOR', 'CLIP', 'CHD', [(490.47, 500.55, 'Paris'), (544.53, 548.85, 'Cooper'), (549.45, 551.38, 'Paris')], 'bleep'),
 ('R37', '5 WHO IT WAS FOR', 'CLIP', 'HOTBOX', [(1889.46, 1890.30, 'Prince'), (1894.99, 1897.90, 'Prince'), (1900.98, 1901.70, 'Prince'), (1902.54, 1910.50, 'Prince')], 'ad bar'),
 ('R38', '6 NEVERLAND IS ME', 'CLIP', 'PHM', [(1728.94, 1745.0, 'Michael'), (1772.84, 1785.42, 'Michael')], 'first part est (chunk)'),
 ('R39', '6 NEVERLAND IS ME', 'AFFAN-CAM', 'A9', [], ''),
 ('R40', '6 NEVERLAND IS ME', 'CLIP', 'HOTBOX', [(4167.18, 4170.88, 'Tyson'), (4170.90, 4174.02, 'Prince'), (4187.81, 4208.50, 'Prince')], 'ad bar; his claim'),
 ('R40b', '6 NEVERLAND IS ME', 'AFFAN-VO', 'A11', [], ''),
 ('R41', '6 NEVERLAND IS ME', 'CLIP', 'OPRAH', [(2620.53, 2633.23, 'Oprah'), (2633.23, 2636.33, 'Michael')], ''),
]

# Variant B: no downloads. The 3 pulls are dropped and the trims made to fit them are restored.
NOPULL = {
 'R17': [(110.20, 113.48, 'Bradley'), (114.24, 137.60, 'Michael'), (149.04, 154.08, 'Michael')],  # + "I was always on tour..."
 'R38': [(1728.94, 1757.0, 'Michael'), (1768.0, 1785.42, 'Michael')],    # est
}
# Decision 7 fallback: Prince keeps only what he saw himself (no "brings kids and families").
R40_FALLBACK = [(4167.18, 4170.88, 'Tyson'), (4170.90, 4174.02, 'Prince'), (4187.81, 4192.57, 'Prince'), (4204.60, 4208.50, 'Prince')]
# Decision 2 swap: 60 Minutes out -> Take Two 6:28.8-6:53.1 (question + whole answer) replaces R17.
TAKE2_SWAP = [(392.80, 413.10, 'Michael')]   # Michael only: the question is Bashir's voice (on-screen card "Voice Of Martin Bashir")
TT_PP = [(712.10, 730.10, 'Michael')]        # Take Two: Michael's own camera of the Bashir interview, chunk times, est


def affan_len(k):
    w = len(A[k].split())
    return w, w / WPS + 0.4


def clip_len(segs):
    return sum(b - a for a, b, _ in segs) + 0.3 * (len(segs) - 1) + 0.25


def run(pulls=True, alt=None, a9='A9', opt=False, a4='A4'):
    alt = alt or {}
    t = 0.0; spk = {}; src = {}; chap = {}; aff = 0.0; rows = []
    for r, ch, kind, source, segs, fl in R:
        if kind == 'PULL' and not pulls:
            continue
        if r in alt and alt[r] is None:
            continue
        if kind == 'AFFAN-OPT' and not opt:
            continue
        segs = alt.get(r, segs)
        c = chap.setdefault(ch, {'len': 0.0, 'affan': 0.0, 'michael': 0.0, 'other': 0.0})
        if kind.startswith('AFFAN'):
            key = a9 if source == 'A9' else (a4 if source == 'A4' else source)
            w, d = affan_len(key); aff += d; spk['Affan'] = spk.get('Affan', 0) + d; c['affan'] += d
        else:
            d = clip_len(segs)
            for a, b, s in segs:
                spk[s] = spk.get(s, 0) + (b - a)
                c['michael' if s == 'Michael' else 'other'] += (b - a)
            k = source.split(',')[0] if kind == 'CLIP' else 'PULLS'
            src[k] = src.get(k, 0) + d
        c['len'] += d
        rows.append((r, ch, kind, source, t, d, fl)); t += d
    return t, aff, spk, src, chap, rows


def mmss(x):
    return f'{int(x // 60)}:{x % 60:04.1f}'


def report(name, **kw):
    t, aff, spk, src, chap, rows = run(**kw)
    print(f'\n=== {name}: total {t:.1f} s ({mmss(t)}); Affan {aff:.1f} s = {100 * aff / t:.1f} %; clips {100 * (t - aff) / t:.1f} %')
    print('  speakers (s):', ', '.join(f'{k} {v:.1f}' for k, v in sorted(spk.items(), key=lambda x: -x[1])))
    other = sum(v for k, v in spk.items() if k not in ('Michael', 'Affan'))
    print(f'  every voice but Michael and Affan: {other:.1f} s; Michael {spk.get("Michael", 0):.1f} s')
    print('  per source (s):', ', '.join(f'{k} {v:.1f}' for k, v in sorted(src.items(), key=lambda x: -x[1])))
    print('  per chapter: start / length / Affan / Michael / other voices')
    st = 0.0
    for ch, c in chap.items():
        print(f'    {ch:<20} {mmss(st):>7} {c["len"]:6.1f} {c["affan"]:6.1f} {c["michael"]:6.1f} {c["other"]:6.1f}')
        st += c['len']
    return rows


if __name__ == '__main__':
    rows = report('A: default, with the 3 pulls')
    for r in rows:
        print(f'  {r[0]:>4} {mmss(r[4]):>7} +{r[5]:5.1f}  {r[1]:<20} {r[2]:<10} {r[3][:44]:<44} {r[6]}')
    report('B: no downloads, trims restored', pulls=False, alt=NOPULL)
    report('A with the Prince fallback (decision 7)', alt={'R40': R40_FALLBACK})
    report('A with 60 Minutes swapped for Take Two (decision 2)', alt={'R17': TAKE2_SWAP})
    report('A with bridge v2 (decision 1)', a9='A9v2')
    report('A with the optional on-camera line', opt=True)
    report('A with the Take Two Peter Pan answer (decision 3)', alt={'R19': TT_PP})
    report('A without Bashir (R19 out; A4 runs straight into A5)', alt={'R19': None}, a4='A4full')
    report('B without Bashir', pulls=False, alt=dict(NOPULL, R19=None), a4='A4full')
    # gaps: longest stretch with no Affan at all, and with no Affan on camera (default A)
    t, aff, spk, src, chap, rows = run()
    def gaps(test):
        last = 0.0; best = (0, 0, 0)
        for r in rows:
            if test(r[2]):
                if r[4] - last > best[0]: best = (r[4] - last, last, r[4])
                last = r[4] + r[5]
        if t - last > best[0]: best = (t - last, last, t)
        return best
    g = gaps(lambda k: k.startswith('AFFAN')); c = gaps(lambda k: k == 'AFFAN-CAM')
    print(f'\nlongest stretch with no Affan: {g[0]:.1f} s ({mmss(g[1])}-{mmss(g[2])}); with no Affan on camera: {c[0]:.1f} s ({mmss(c[1])}-{mmss(c[2])})')
    print('\nAffan words:', {k: len(v.split()) for k, v in A.items()}, 'total (v1 bridge)', sum(len(v.split()) for k, v in A.items() if k not in ('A9v2', 'A10opt', 'A4full')))
