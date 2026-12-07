"""usage: python _frames.py clip.mp4 out.jpg idx[,idx...]  -> side-by-side full frames (scaled 0.5)"""
import subprocess, sys, numpy as np
from PIL import Image
clip, out, idx = sys.argv[1], sys.argv[2], [int(i) for i in sys.argv[3].split(',')]
sel = '+'.join('eq(n\,%d)' % i for i in idx)
raw = subprocess.run(['ffmpeg','-v','error','-i',clip,'-vf','select=%s,scale=540:960:flags=area'%sel,'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fb = 540*960*3; n = len(raw)//fb
S = Image.new('RGB',(540*n,960))
for i in range(n): S.paste(Image.frombytes('RGB',(540,960),raw[i*fb:(i+1)*fb]),(540*i,0))
S.save(out, quality=90)
