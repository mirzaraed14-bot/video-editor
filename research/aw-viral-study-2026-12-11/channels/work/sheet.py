# contact sheets: 2 fps for 0-5 s, then 1 fps. usage: sheet.py <video> <outprefix> [cols] [w]
import subprocess,sys,io,os
from PIL import Image,ImageDraw,ImageFont
v,out=sys.argv[1],sys.argv[2];cols=int(sys.argv[3]) if len(sys.argv)>3 else 10;w=int(sys.argv[4]) if len(sys.argv)>4 else 190
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
ts=[i*.5 for i in range(10)]+[float(t) for t in range(5,int(dur)+1) if t<dur-.1]+[dur-.12]
ims=[]
for t in ts:
    p=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',v,'-frames:v','1','-an','-vf',f'scale={w}:-2','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    if not p: continue
    im=Image.open(io.BytesIO(p)).convert('RGB');d=ImageDraw.Draw(im);f=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',20)
    d.rectangle([0,0,58,24],fill=(0,0,0));d.text((4,1),f'{t:.1f}',fill=(255,255,0),font=f);ims.append(im)
H=ims[0].height;per=cols*3
for k in range(0,len(ims),per):
    c=ims[k:k+per];rows=(len(c)+cols-1)//cols;S=Image.new('RGB',(cols*w,rows*H),(40,40,40))
    for i,im in enumerate(c): S.paste(im,((i%cols)*w,(i//cols)*H))
    S.save(f'{out}_{k//per+1}.jpg',quality=82)
print(out,dur,len(ims))
