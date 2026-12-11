import sys,os,json,glob,torch
_l=os.path.join(os.path.dirname(torch.__file__),'lib'); os.add_dll_directory(_l); os.environ['PATH']=_l+os.pathsep+os.environ['PATH']
from faster_whisper import WhisperModel
import sys
pre=sys.argv[1] if len(sys.argv)>1 else 'T'; out=f'work/open_words_{pre}.json'
D=json.load(open(out,encoding='utf-8')) if os.path.exists(out) else {}
m=WhisperModel('medium.en',device='cuda',compute_type='int8_float16')
for w in sorted(glob.glob(f'work/open/{pre}*.wav')):
    k=os.path.basename(w)[:-4]
    if k in D: continue
    segs,_=m.transcribe(w,language='en',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    W=[(round(x.start,1),x.word.strip()) for s in segs for x in (s.words or [])]
    D[k]=' '.join(x for t,x in W if t<=7.5); json.dump(D,open(out,'w',encoding='utf-8'),indent=0)
print('OPEN ASR DONE',len(D))
