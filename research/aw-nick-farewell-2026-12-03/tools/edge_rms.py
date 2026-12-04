# edge_rms.py : RMS check of every Nick VOD edge (silent: reads samples only). For an IN edge it looks for the lowest 20 ms RMS in
# [in-0.20, in+0.02]; for an OUT edge in [out-0.02, out+0.20]. Flags an edge whose own RMS is > 2x that dip AND whose dip is > 0.05 s away.
# Run: python -I tools/edge_rms.py > asr/edge_rms.txt   (VOD s -> asr/vodtail_30300.wav t = s - 30300)
import sys, wave, struct, math
sys.stdout.reconfigure(encoding='utf-8')
w = wave.open('asr/vodtail_30300.wav', 'rb'); sr = w.getframerate(); ch = w.getnchannels(); sw = w.getsampwidth()
assert sw == 2
def rms(t, win=0.02):
    a = int((t - 30300) * sr); n = int(win * sr)
    w.setpos(max(0, a)); raw = w.readframes(n)
    v = struct.unpack('<%dh' % (len(raw) // 2), raw)
    if ch > 1: v = v[::ch]
    return math.sqrt(sum(x * x for x in v) / max(1, len(v)))
E = [("1 in",31066.27,'i'),("1 out",31068.05,'o'),("2 in",31258.33,'i'),("2 out",31260.91,'o'),("4 in",31834.43,'i'),("4 out",31837.63,'o'),
     ("6 in",32307.50,'i'),("6 out",32310.53,'o'),("7 in",32897.20,'i'),("7 out1",32902.08,'o'),("7 in2",32904.68,'i'),("7 out2",32905.44,'o'),
     ("8a in",32929.06,'i'),("8b out",32938.00,'o'),("8c in",32949.42,'i'),("8c out",32956.31,'o'),("8d in",32957.79,'i'),("8d out",32959.15,'o'),
     ("12 in",33142.41,'i'),("12 out",33145.47,'o'),("13 in",33180.98,'i'),("13 out",33182.93,'o'),("14 in",33283.94,'i'),("14 out1",33284.41,'o'),
     ("14 in2",33285.38,'i'),("14 out2",33288.22,'o'),("C-Q in",31072.42,'i'),("C-Q out",31081.32,'o'),("10h in",33099.92,'i'),("10h out",33104.24,'o')]
print("edge      VOD s      rms@edge  dip_at     dip_rms  shift   flag")
for name, t, k in E:
    rng = [t - 0.20 + i * 0.01 for i in range(23)] if k == 'i' else [t - 0.02 + i * 0.01 for i in range(23)]
    vals = [(rms(x), x) for x in rng]
    dr, dt = min(vals); er = rms(t if k == 'o' else t - 0.02)
    flag = 'MOVE' if (er > 2 * dr and abs(dt - t) > 0.05) else ''
    print(f"{name:8s} {t:10.2f}  {er:8.0f}  {dt:10.2f}  {dr:7.0f}  {dt-t:+.2f}  {flag}")
