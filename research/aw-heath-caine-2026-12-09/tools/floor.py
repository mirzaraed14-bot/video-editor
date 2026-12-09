# floor.py <wav16k> <start> <end>: 50 ms RMS frames in dBFS -> p5 (floor), p50, p95. Silent, numbers only.
import sys, wave, numpy as np
f, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
w = wave.open(f); sr = w.getframerate(); w.setpos(int(a*sr)); x = np.frombuffer(w.readframes(int((b-a)*sr)), dtype=np.int16).astype(np.float32)/32768
n = int(0.05*sr); fr = x[:len(x)//n*n].reshape(-1, n); db = 20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
print(f"{f} {a}-{b}s  p5={np.percentile(db,5):.1f}  p50={np.percentile(db,50):.1f}  p95={np.percentile(db,95):.1f} dBFS (50 ms RMS)")
