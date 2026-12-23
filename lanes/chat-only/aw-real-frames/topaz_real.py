# topaz_real.py <job/build_v2> <stageA_real.mov> <out dir for the parts> <stageT out.mov> [--tl timeline.json] [--smooth S13,S17] [--only S04,S10]     plain python, NOT inside gpuq (it queues each GPU shot itself)
# Face shots in the job's own IRIS_SETUPS: gentle Iris (540 px wide, 35 % of the input kept), no Chronos. Every other shot passes through untouched.
# --smooth: every video shot under about 50 real fps, 30 fps footage included (README, corrected 22 Dec). Topaz makes the in-betweens from real frames; look at the made frames at 1:1 and run jitter_all.py.
import sys,os,re,json,subprocess,shutil,importlib.util,tempfile
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')).replace('\\','/'); sp=importlib.util.spec_from_file_location('tz',R+'/workflows/topaz-iris.py'); tz=importlib.util.module_from_spec(sp); sp.loader.exec_module(tz)
PR=['-an','-c:v','prores_ks','-profile:v','3','-pix_fmt','yuv422p10le','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-r','60']
def grid(src):
    # 30 fps footage that lost frames and repeated the one before (a hold of 4 every 12 ticks): every picture change sits on the same parity of the 60 fps ticks.
    # Returns that parity, or None for everything else. Found on Dumbledore S06: plain smoothing left a stall at every lost frame (jerk 4.63, this way 1.56, v3 1.50).
    o=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',src,'-an','-vf','scale=216:384:flags=area,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-','-f','null','-'],capture_output=True,text=True,check=True).stdout
    d=[float(x) for x in re.findall(r'YAVG=([\d.]+)',o)]; off=tz.probe(src)[3]-len(d); st=[i+off for i,v in enumerate(d) if v>=.08 and i+off>0]
    if len(st)<8: return None
    big=sum(b-a>=4 for a,b in zip(st,st[1:])); odd=sum(x%2 for x in st)/len(st)
    return int(odd>.5) if big>=2 and max(odd,1-odd)>=.95 else None
def one(src,dst,n,iris,fi):
    env=dict(os.environ,TVAI_MODEL_DATA_DIR=tz.MODELS,TVAI_MODEL_DIR=tz.MODELS); ph=grid(src) if fi else None; f=[tz.FI] if fi else []; inp=src
    if ph is not None:   # the shot on its own 30 fps grid: Topaz fills the lost frame and doubles 30 to 60 in one pass
        inp=dst[:-4]+'_30.mkv'; subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-an','-vf',"select='%s',setpts=N/30/TB"%('eq(n,0)+mod(n,2)' if ph else 'not(mod(n,2))'),'-c:v','ffv1','-r','30',inp],check=True)
        f=[tz.FI.replace('rdt=0.01:','rdt=0.01:fps=60:')]+(['trim=start_frame=1','setpts=PTS-STARTPTS'] if ph else [])
    ch=f+(['scale=540:-2',tz.IRIS.replace(':device=0',':blend=0.35:device=0'),'scale=1080:1920:flags=lanczos'] if iris else [])+['tpad=stop_mode=clone:stop=4','scale=out_color_matrix=bt709']
    tz.run([tz.TFFMPEG,'-hide_banner','-nostdin','-y','-nostats','-i',inp,*tz.SWS,'-filter_complex',','.join(ch),*PR,'-frames:v',str(n),dst],env)
    if inp!=src: os.remove(inp)
    print(os.path.basename(dst),'in-betweens:','none' if not fi else 'plain' if ph is None else '30 fps grid, phase %d'%ph,flush=True)
if sys.argv[1]=='--one': one(sys.argv[2],sys.argv[3],int(sys.argv[4]),sys.argv[5]=='1',sys.argv[6]=='1'); sys.exit(0)
J,A,OUT,T=[x.replace('\\','/') for x in sys.argv[1:5]]; opt=lambda k,d: sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
TL=json.load(open(opt('--tl',J+'/build/timeline.json'),encoding='utf-8')); smooth=[x for x in opt('--smooth','').split(',') if x]; only=[x for x in opt('--only','').split(',') if x]
m=re.search(r'^IRIS_SETUPS\s*=\s*(\([^)]*\))',open(J+'/build/topaz.py',encoding='utf-8').read(),re.M); IR=eval(m.group(1),{'__builtins__':{}}); os.makedirs(OUT,exist_ok=True); tmp=tempfile.mkdtemp(prefix='awreal-',dir=OUT); parts=[]
Q=os.environ.get('AW_Q') or R+'/lanes/chat-only/gpuq.sh'; job=os.path.basename(os.path.dirname(J.rstrip('/'))); bash=shutil.which('bash') or 'C:/Program Files/Git/bin/bash.exe'
for s in TL['shots']:
    a,b=round(s['t0']*60),round(s['t1']*60); n=b-a; sid=s['id']; dst='%s/%s.mov'%(OUT,sid); parts.append(dst)
    if only and sid not in only:
        if not os.path.exists(dst) or tz.probe(dst)[3]!=n: sys.exit('%s: part missing or wrong length, run it too'%sid)
        continue
    raw='%s/%s.mkv'%(tmp,sid); subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss','%.5f'%max(a/60-.004,0),'-i',A,'-frames:v',str(n),'-an','-c:v','ffv1','-r','60',raw],check=True)
    if tz.probe(raw)[3]!=n: sys.exit('%s: cut %d frames, wanted %d'%(sid,tz.probe(raw)[3],n))
    vid=s['kind'] not in ('still','pending') and s.get('topaz') is not False; iris=vid and s['setup'] in IR; fi=vid and sid in smooth
    if iris or fi: subprocess.run([bash,Q,'%s-topaz-%s'%(job,sid),sys.executable,'-I',os.path.abspath(__file__),'--one',raw,dst,str(n),str(int(iris)),str(int(fi))],check=True,stdout=subprocess.DEVNULL)
    else: subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',raw,'-vf','scale=out_color_matrix=bt709',*PR,dst],check=True)
    got=tz.probe(dst)[3]; os.remove(raw); print(sid,s['setup'],n,'frames','Iris' if iris else 'untouched','+ Topaz in-betweens' if fi else '','ok' if got==n else 'WRONG LENGTH %d'%got,flush=True)
    if got!=n: sys.exit(1)
os.rmdir(tmp); lst=OUT+'/parts.txt'; open(lst,'w').write(''.join("file '%s'\n"%p for p in parts)); subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',T],check=True)
got=tz.probe(T)[3]; print('stageT',got,'frames','ok' if got==TL['frames'] else 'WRONG, wanted %d'%TL['frames'])
sys.exit(0 if got==TL['frames'] else 1)
