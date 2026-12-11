import sys
from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1]; cs=sys.argv[2:]; W=1000
f=ImageFont.truetype('arialbd.ttf',28); ims=[]
for c in cs:
    im=Image.open(f'frames/{c}/mini.jpg').convert('RGB'); im=im.resize((W,int(im.height*W/im.width)))
    ImageDraw.Draw(im).text((W-90,im.height-40),c,fill='red',font=f); ims.append(im)
cols=2; rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
H=[max(i.height for i in r) for r in rows]; S=Image.new('RGB',(W*cols,sum(H)),'white'); y=0
for r,h in zip(rows,H):
    for k,i in enumerate(r): S.paste(i,(k*W,y))
    y+=h
S.save(f'work/quad/{out}.jpg',quality=88); print(S.size)
