"""The script as data. `python -I rows.py` prints the timing, the narration share and the seconds per speaker.
Clip times: seconds in the file (machine word times, NOT heard). A clip row lists its kept segments; each segment
has a speaker. 'est' = a chunk-level time (re-time by ear): the length given is an estimate.
Affan rows: words / 2.99 words per second (measured, projects/paris-jackson-both-versions) + 0.4 s breath."""
import sys
sys.stdout.reconfigure(encoding='utf-8')
WPS = 2.99

A = {
 'A1': "You've probably seen our Short about who Neverland was really for. But listen to what he actually told Oprah. Myself, and the children. Everybody knows the second half. This video is about the first one.",
 'A2': "And the first half starts with a little boy in a recording studio.",
 'A3': "When he grew up, the work never really stopped. And fame made it worse. The boy who couldn't go to the park became a man who still couldn't.",
 'A4': "So he did the only thing he could do. If he couldn't go to the park, he would build one, behind his own gates.",
 'A5': "He named it Neverland, after Peter Pan, the boy who never grew up. About twenty-seven hundred acres. A Ferris wheel, a zipper, bumper cars, a train with its own station, a zoo with giraffes and elephants, and his own movie theater.",
 'A6': "And everyone who went through those gates describes the same place.",
 'A7': "So was it for him, or for the kids? When Oprah asked, he said both. Then he told her how often they came.",
 'A8': "In our Short, we cut this next clip eight seconds early. Here's the whole thing. Listen to how he finishes it.",
 'A9': "And his own children were told, very clearly, that none of it was theirs.",
 'A10': "He said that in 2003. Two years later, he left Neverland, and he never lived there again. The rides were sold. And in 2020, the ranch was sold for a reported twenty-two million dollars, to a businessman who had known Michael.",
}

# (row, chapter, kind, source, [(in, out, speaker), ...], flags)   kind: CLIP | PULL | AFFAN-CAM | AFFAN-VO
R = [
 ('R1', 'COLD OPEN', 'CLIP', 'OPRAH', [(2385.15, 2393.21, 'Oprah')], ''),
 ('R2', 'COLD OPEN', 'CLIP', 'OPRAH', [(2393.47, 2394.97, 'Michael')], ''),
 ('R3', 'COLD OPEN', 'CLIP', 'CHD', [(500.59, 511.50, 'Paris')], ''),
 ('R4', 'COLD OPEN', 'CLIP', 'OPRAH', [(2441.69, 2443.03, 'Oprah'), (2443.55, 2446.85, 'Michael')], ''),
 ('R5', 'COLD OPEN', 'AFFAN-CAM', 'A1', [], ''),
 ('R6', '1 THE PARK', 'AFFAN-VO', 'A2', [], ''),
 ('R7', '1 THE PARK', 'CLIP', 'OPRAH', [(618.32, 646.06, 'Michael')], ''),
 ('R8', '1 THE PARK', 'CLIP', 'OPRAH', [(763.71, 780.91, 'Michael')], ''),
 ('R9', '1 THE PARK', 'CLIP', 'OPRAH', [(545.36, 551.60, 'Michael'), (552.10, 554.46, 'Oprah'), (554.92, 557.28, 'Michael')], ''),
 ('R10', '1 THE PARK', 'CLIP', 'KATPMH', [(470.04, 474.36, 'Katherine')], ''),
 ('R11', '1 THE PARK', 'AFFAN-VO', 'A3', [], ''),
 ('R12', '2 THE PRISON', 'CLIP', 'WALTERS97', [(214.71, 224.51, 'Michael')], 'RTL logo'),
 ('R13', '2 THE PRISON', 'CLIP', 'PHM', [(1299.70, 1320.0, 'Michael')], 'est'),
 ('R14', '2 THE PRISON', 'CLIP', 'PHM', [(1487.42, 1490.12, 'Michael'), (1494.10, 1499.76, 'Michael')], 'speaker check'),
 ('R15', '2 THE PRISON', 'CLIP', 'HOTBOX', [(1052.62, 1061.06, 'Prince'), (1064.07, 1070.40, 'Prince')], 'ad bar'),
 ('R16', '2 THE PRISON', 'AFFAN-VO', 'A4', [], ''),
 ('R17', '3 SO HE BUILT ONE', 'CLIP', 'WALTERS97', [(356.0, 366.0, 'Michael')], 'est; RTL logo'),
 ('R18', '3 SO HE BUILT ONE', 'CLIP', '60MIN', [(110.20, 113.48, 'Bradley'), (114.24, 137.60, 'Michael'), (149.04, 154.08, 'Michael')], 'Dec 2003'),
 ('R19', '3 SO HE BUILT ONE', 'AFFAN-VO', 'A5', [], ''),
 ('R20', '3 SO HE BUILT ONE', 'CLIP', 'BASH2', [(70.0, 85.52, 'Michael')], 'est; Bashir doc'),
 ('R21', '3 SO HE BUILT ONE', 'CLIP', 'OPRAH', [(2435.39, 2441.69, 'Michael'), (2447.85, 2448.79, 'Oprah'), (2449.33, 2450.49, 'Michael'), (2451.03, 2452.61, 'Oprah'), (2452.99, 2454.87, 'Michael')], ''),
 ('R22', '3 SO HE BUILT ONE', 'CLIP', 'PHM', [(2083.98, 2087.88, 'Michael')], ''),
 ('R23', '3 SO HE BUILT ONE', 'CLIP', 'TAKE2', [(405.0, 413.10, 'Michael')], 'est'),
 ('R24', '4 INSIDE THE GATES', 'AFFAN-VO', 'A6', [], ''),
 ('R25', '4 INSIDE THE GATES', 'CLIP', 'TUCKER-K', [(99.65, 111.12, 'Tucker')], ''),
 ('R26', '4 INSIDE THE GATES', 'PULL', 'Tucker Live (Netflix), YT copy Pop Flix 09FWf5TEPOQ 7:29-8:38', [(0, 20.0, 'Tucker')], 'pull; est'),
 ('R27', '4 INSIDE THE GATES', 'PULL', 'Kimmel 07hqWMcLWI8 5:11-5:27', [(0, 16.0, 'Eddie Murphy')], 'pull'),
 ('R28', '4 INSIDE THE GATES', 'PULL', 'pp9_rix7zqQ 2:28-3:09', [(0, 20.0, 'Steve Harvey')], 'pull; est; baked bleeps'),
 ('R29', '4 INSIDE THE GATES', 'CLIP', 'HOTBOX', [(4136.28, 4144.89, 'Prince'), (4148.05, 4157.28, 'Prince')], 'ad bar'),
 ('R30', '4 INSIDE THE GATES', 'CLIP', 'JAAFAR', [(103.30, 110.84, 'Jaafar')], ''),
 ('R31', '5 WHO IT WAS FOR', 'AFFAN-CAM', 'A7', [], ''),
 ('R32', '5 WHO IT WAS FOR', 'CLIP', 'OPRAH', [(2393.47, 2405.07, 'Michael'), (2405.31, 2405.85, 'Oprah'), (2405.95, 2410.21, 'Michael')], ''),
 ('R33', '5 WHO IT WAS FOR', 'AFFAN-CAM', 'A8', [], ''),
 ('R34', '5 WHO IT WAS FOR', 'CLIP', 'OPRAH', [(2571.53, 2587.83, 'Oprah'), (2589.07, 2595.91, 'Michael'), (2596.73, 2616.33, 'Michael')], ''),
 ('R35', '5 WHO IT WAS FOR', 'CLIP', 'OPRAH', [(2542.31, 2553.57, 'Michael')], ''),
 ('R36', '5 WHO IT WAS FOR', 'AFFAN-VO', 'A9', [], ''),
 ('R37', '5 WHO IT WAS FOR', 'CLIP', 'CHD', [(490.47, 500.55, 'Paris'), (544.53, 548.85, 'Cooper'), (549.45, 551.38, 'Paris')], 'bleep'),
 ('R38', '5 WHO IT WAS FOR', 'CLIP', 'HOTBOX', [(1888.34, 1890.29, 'Prince'), (1894.99, 1899.40, 'Prince'), (1900.98, 1912.11, 'Prince')], 'ad bar'),
 ('R39', '6 NEVERLAND IS ME', 'CLIP', 'PHM', [(1728.94, 1757.0, 'Michael'), (1768.0, 1785.42, 'Michael')], 'est'),
 ('R40', '6 NEVERLAND IS ME', 'AFFAN-VO', 'A10', [], ''),
 ('R41', '6 NEVERLAND IS ME', 'CLIP', 'HOTBOX', [(4167.18, 4169.0, 'Tyson'), (4170.90, 4174.02, 'Prince'), (4187.81, 4208.48, 'Prince')], 'ad bar; his claim'),
 ('R42', '6 NEVERLAND IS ME', 'CLIP', 'OPRAH', [(2620.53, 2633.23, 'Oprah'), (2633.23, 2636.33, 'Michael')], ''),
]

def affan_len(k):
    w = len(A[k].split())
    return w, w / WPS + 0.4

def run(include_pulls=True):
    t = 0.0; spk = {}; src = {}; aff = 0.0; rows = []
    for r, ch, kind, source, segs, fl in R:
        if kind == 'PULL' and not include_pulls:
            continue
        if kind.startswith('AFFAN'):
            w, d = affan_len(source); aff += d; spk['Affan'] = spk.get('Affan', 0) + d
        else:
            d = sum(b - a for a, b, _ in segs) + 0.3 * (len(segs) - 1) + 0.25
            for a, b, s in segs:
                spk[s] = spk.get(s, 0) + (b - a)
            src[source.split(',')[0]] = src.get(source.split(',')[0], 0) + d
        rows.append((r, ch, kind, source, round(t, 1), round(d, 1), fl)); t += d
    return t, aff, spk, src, rows

if __name__ == '__main__':
    for inc in (True, False):
        t, aff, spk, src, rows = run(inc)
        print(f"\n=== {'WITH' if inc else 'WITHOUT'} the 3 pulls: total {t:.1f} s ({int(t//60)}:{t%60:04.1f}); Affan {aff:.1f} s = {100*aff/t:.1f} %")
        print('speakers (s):', ', '.join(f'{k} {v:.1f}' for k, v in sorted(spk.items(), key=lambda x: -x[1])))
        nm = sum(v for k, v in spk.items() if k not in ('Michael', 'Affan'))
        print(f'voices other than Michael and Affan: {nm:.1f} s; Michael {spk.get("Michael",0):.1f} s')
        if inc:
            for r in rows:
                print(f'{r[0]:>4} {r[4]:>6.1f} +{r[5]:>5.1f}  {r[1]:<20} {r[2]:<10} {r[3][:40]:<40} {r[6]}')
            # longest stretch of Michael-only clip time
            run_len = 0; best = 0; best_at = ''
            for r_, ch, kind, source, segs, fl in R:
                only_m = kind == 'CLIP' and all(s == 'Michael' for _, _, s in segs)
                if only_m:
                    run_len += sum(b - a for a, b, _ in segs)
                    if run_len > best: best, best_at = run_len, r_
                else:
                    run_len = 0
            print(f'longest Michael-only run: {best:.1f} s, ending at {best_at}')
    print('\nAffan words:', {k: len(v.split()) for k, v in A.items()}, 'total', sum(len(v.split()) for v in A.values()))
