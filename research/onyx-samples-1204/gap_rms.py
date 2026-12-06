# gap_rms.py <raw media> <words.json> <from> <to> : RMS (dBFS) inside word GAPS >= 0.25 s vs inside words -> a music bed shows as a high gap floor
import sys,json,subprocess,numpy as np
src,wj,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
pcm=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss',str(a),'-t',str(b-a),'-i',src,'-map','0:a:0','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
x=np.frombuffer(pcm,dtype=np.int16).astype(np.float32)/32768
ws=[w for w in json.load(open(wj,encoding='utf-8'))['clips'][0]['words'] if 'start' in w and a<=w['start']<=b]
def db(seg): return 20*np.log10(np.sqrt(np.mean(seg**2))+1e-9) if len(seg) else float('nan')
gaps=[];inw=[]
for i in range(len(ws)-1):
    g0,g1=ws[i]['end'],ws[i+1]['start']
    if g1-g0>=0.25: gaps.append(x[int((g0-a+0.05)*16000):int((g1-a-0.05)*16000)])
    inw.append(x[int((ws[i]['start']-a)*16000):int((ws[i]['end']-a)*16000)])
G=np.concatenate(gaps) if gaps else np.array([]); W=np.concatenate(inw) if inw else np.array([])
print(f"{a:.0f}-{b:.0f}s: words {db(W):.1f} dBFS, gaps {db(G):.1f} dBFS over {len(G)/16000:.1f}s in {len(gaps)} gaps")
