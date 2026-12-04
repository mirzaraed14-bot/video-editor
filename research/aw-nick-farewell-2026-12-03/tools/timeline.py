# timeline.py : every variant's timeline = the exact source durations of its in/out windows (pauses are written INTO the windows;
# the only other terms are 8c's three stated pause trims and B's held-"killing" trim). Run: python -I tools/timeline.py > asr/timeline.txt
import sys
sys.stdout.reconfigure(encoding='utf-8')
W7=[(32897.20,32902.08),(32904.68,32905.44)]            # 0.60 s of room tone kept after "spree." (ends 32901.48)
W8C=[(32949.42,32956.31)]; T8C=-(1.12-0.35)-(1.60-0.70)-(1.00-0.40)
W9=[(33118.68,33119.39),(33121.90,33124.46)]            # 0.25 s kept after "night" (ends 33119.14; "like" starts 33119.86)
W14=[(33283.94,33284.41),(33285.38,33288.22)]           # 0.25 s kept after "I" (ends 33284.16; "hope" starts 33285.38)
WTG=[(2.88,4.563),(8.475,9.635)]                         # in on the onset (2.87-2.91, cold-read 3 L3); 0.25 s kept after "a30" (ends 4.313; "and" starts 8.475)
WVP=[(1532.27,1537.30)]                                  # v0.7: Valkyrae's peace line from HER OWN Twitch VOD v2944715192 (VOD s; section clips/valkvod_2944715192_v1520-1580.mp4 t + 1520): in on the floor 1532.24-1532.28 before "I" (onset 1532.30), out on the floor after "cool." (tail to ~1537.22; "I just" onset 1537.36); words asr/lv3/valkvod1520.wav. TNN locator was `_s1390` 116.33 -> `_s1510` 1.27 (4.94 s)
WART=[(110.06,112.06)]                                  # TNN `_s1630`: "His arc is insane." (110.189-112.092); in after the 109.85-110.00 burst, out in the dip before "Now" (cold-read 3 L1)
WPT=[(16.60,19.75)]                                     # v0.8 fallback beat PT: `clips/nick_tw_nickCrazy_1730676914.mp4` "Yes! We did it. I don't care, we did it." (16.816-19.637); in/out on 20 ms RMS dips (-39.0 / -38.0 dBFS)
WK10=[(33128.66,33130.44)]                              # beat 10 (Kai's stream meme) under Nick's "...the black and white with the terror music."
VCUT=(24.294,26.06,28.175,29.515)                        # v0.8: V's section window, the cut to the kills (between "ever" and "and"), the cut buggy -> penthouse (between "insane" and "sh*t"), the out
WJOE=[(13.267,18.974)]; TJOE=-(18.494-16.551-0.50)       # the aligned "killing" (16.551-18.494) kept at 0.50 s
A=[("1",[(31066.27,31068.05)],0),("2",[(31258.33,31260.91)],0),("4",[(31834.43,31837.63)],0),("6",[(32307.50,32310.53)],0),
("V",[(24.294,29.515)],0),("Vp",WVP,0),
("7",W7,0),("8a",[(32929.06,32932.92)],0),("8b",[(32932.92,32938.00)],0),("8c",W8C,T8C),("8d",[(32957.79,32959.15)],0),
("12",[(33142.41,33145.47)],0),("13",[(33180.98,33182.93)],0),("TG",WTG,0),("14",W14,0)]
B=[("7",W7,0),("13",[(33180.98,33182.93)],0),("10h",[(33099.92,33104.24)],0),("V",[(24.294,29.515)],0),("Joe",WJOE,TJOE),
("Vp",WVP,0),("8a",[(32929.06,32932.92)],0),("8b",[(32932.92,32938.00)],0),("8c",W8C,T8C),("8d",[(32957.79,32959.15)],0),
("12",[(33142.41,33145.47)],0),("TG",WTG,0),("14",W14,0)]
C=[("Q",[(31072.42,31081.32)],0),("1",[(31066.27,31068.05)],0),("2",[(31258.33,31260.91)],0),("4",[(31834.43,31837.63)],0),
("6",[(32307.50,32310.53)],0),("7",W7,0),("8a",[(32929.06,32932.92)],0),("8b",[(32932.92,32938.00)],0),("8c",W8C,T8C),
("8d",[(32957.79,32959.15)],0),("12",[(33142.41,33145.47)],0),("14",W14,0)]
# add-back lengths (s): beat 9 = sum(W9), Nogla = 16.704-12.301, Jason 11b = 44.36-42.93, Vp whole line = 1546.04-1539.42 (her own VOD; TNN backup 10.001-3.50), ART (TNN's line, v0.7 add-back) = sum(WART), Nogla on TNN = 30.405-26.47
def run(name,L):
    t=0; print(name)
    for b,segs,ex in L:
        d=sum(o-i for i,o in segs)+ex
        print(f"  {b:4s} {t:6.2f}-{t+d:6.2f}  ({d:.2f})"); t+=d
    print(f"  TOTAL {t:.2f}")
F=[x for x in A if x[0] not in ("V","Vp")]; F[4:4]=[("10",WK10,0),("PT",WPT,0)]   # v0.8 no-Valkyrae fallback: beat 10 + PT in V's slot
for n,L in (("A",A),("B",B),("C",C),("A no-Valkyrae fallback (v0.8)",F)): run(n,L)
ft=sum(sum(o-i for i,o in sg)+ex for _,sg,ex in F)
print(f"fallback +ART {ft+sum(o-i for i,o in WART):.2f} s, +ART+Jason whole line {ft+sum(o-i for i,o in WART)+(44.36-40.16):.2f} s")
for n,v0 in (("A",10.59),("B",11.91)):
    a,c1,c2,e=VCUT; print(f"V cutaway in {n}: face {v0:.2f}-{v0+c1-a:.2f}, buggy {v0+c1-a:.2f}-{v0+c2-a:.2f} ({c2-c1:.3f} s = execMethod 2.60 -> {2.60+c2-c1:.3f}), penthouse {v0+c2-a:.2f}-{v0+e-a:.2f} ({e-c2:.3f} s = nickCrazy 16.44 -> {16.44+e-c2:.3f})")
print(f"add-backs: beat 9 {sum(o-i for i,o in W9):.2f} s, Nogla {16.704-12.301:.2f} s, Jason 11b {44.36-42.93:.2f} s, Vp whole line {1546.04-1539.42:.2f} s (own VOD; TNN {10.001-3.50:.2f}), ART {sum(o-i for i,o in WART):.2f} s, Nogla on TNN {30.405-26.47:.2f} s")
