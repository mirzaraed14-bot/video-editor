"""Usage: python -I tools/rms40.py <wav> <from_s> <to_s> <offset_s>  -> dBFS every 40 ms (time printed = file time + offset)."""
import wave,array,math,sys
w=wave.open(sys.argv[1]); sr=w.getframerate(); a,b,off=map(float,sys.argv[2:5])
w.setpos(int(a*sr)); x=array.array('h',w.readframes(int((b-a)*sr))); step=int(0.04*sr)
print(' '.join(f"{a+i/sr+off:.2f}:{20*math.log10((math.sqrt(sum(v*v for v in x[i:i+step])/step) or 1)/32768):.0f}" for i in range(0,len(x)-step,step)))
