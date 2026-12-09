# Measure each main-version beat's source audio: speech level (active-speech RMS dBFS), floor (10th pct of 50 ms RMS), peak. python -I audio_meas.py <show> <version>
import json,sys,subprocess,glob,numpy as np
sys.stdout.reconfigure(encoding='utf-8')
spec=json.load(open('spec.json',encoding='utf-8')); show,ver=sys.argv[1],sys.argv[2]
sv=spec[show]; 
def src_media(words_path):
    d=words_path.rsplit('/transcript/',1)[0]
    return sorted(glob.glob(d+'/raw/*.mkv')+glob.glob(d+'/raw/*.mp4'))[0]
def pcm(f,t0,t1):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ss',f'{t0:.3f}','-to',f'{t1:.3f}','-map','0:a:0','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
for b in sv['versions'][ver]:
    f=src_media(sv['src'][b['src']])
    x=np.concatenate([pcm(f,t0,t1) for t0,t1,_ in b['spans']])
    if len(x)<800: print(b['beat'],'no audio'); continue
    w=800; n=len(x)//w; r=np.sqrt((x[:n*w].reshape(n,w)**2).mean(1)+1e-12); db=20*np.log10(r)
    act=db[db>np.percentile(db,60)]
    print(f"{b['beat'][:38]:<38} speech {act.mean():6.1f} dBFS  floor {np.percentile(db,10):6.1f}  peak {20*np.log10(np.abs(x).max()+1e-9):6.1f}  ({len(x)/16000:.1f}s)")
