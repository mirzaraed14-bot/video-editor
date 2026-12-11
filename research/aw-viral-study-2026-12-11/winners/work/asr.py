import sys,os,json,glob,torch
_l=os.path.join(os.path.dirname(torch.__file__),'lib'); os.add_dll_directory(_l); os.environ['PATH']=_l+os.pathsep+os.environ['PATH']
from faster_whisper import WhisperModel
todo=[d for d in sorted(glob.glob('frames/S*')) if os.path.exists(d+'/a.wav') and os.path.getsize(d+'/a.wav')>50000 and not os.path.exists(d+'/words.txt')]
print(len(todo),flush=True)
if todo:
    m=WhisperModel('medium.en',device='cuda',compute_type='int8_float16')
    for d in todo:
        segs,_=m.transcribe(d+'/a.wav',language='en',word_timestamps=True,beam_size=5,condition_on_previous_text=False,vad_filter=False)
        W=[(round(w.start,2),round(w.end,2),w.word.strip()) for s in segs for w in (s.words or [])]
        json.dump(W,open(d+'/words.json','w'))
        L=[];cur=[]
        for w in W:
            if cur and (w[0]-cur[-1][1]>0.45 or len(cur)>=14 or cur[-1][2][-1:] in '.?!'): L.append(cur);cur=[]
            cur.append(w)
        if cur: L.append(cur)
        open(d+'/words.txt','w',encoding='utf-8').write('\n'.join(f"[{l[0][0]:.1f}] "+' '.join(x[2] for x in l) for l in L))
        print(os.path.basename(d),len(W),flush=True)
print('ASR DONE',flush=True)
