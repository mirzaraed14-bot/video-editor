# timeline.py: SEQUENCE.md cut points (handles included, measured at each tight edge) -> timeline in/out. aw-gambon-felton, 8 Dec 2026. Cold-read fixes applied ~01:45.
REC = [("HOOK","A",239.63,243.09),("SET1","A",139.84,142.30),("SET2a","A",156.53,159.62),("SET2b","A",160.34,163.38),("RAD","B",26.37,32.53),
       ("WH1","A",21.13,26.75),("TEA","A",178.38,181.98),("SORRY","A",200.65,203.99),("STARE","A",209.79,212.74),
       ("CIG","A",229.01,231.56),("DEAR","A",236.33,238.04),("FERR","A",244.21,249.00),("RELAX","A",261.56,263.72),
       ("USED","A",264.21,266.30),("GAM1","C",196.47,198.17),("GAM2","C",200.42,204.59)]
LEAN = [c for c in REC if c[0] not in ("RAD","WH1")]
for name, cuts in (("REC", REC), ("LEAN", LEAN)):
    t = 0.0; print(f"== {name}")
    for b, s, a, z in cuts:
        print(f"{b:6s} {s} src {a:7.2f}-{z:7.2f}  timeline {t:5.2f}-{t+z-a:5.2f}"); t += z - a
    print(f"cut {t:.2f} s")
