# pics.py - the ABW13 Seq 01 picture list: crop from assets/src -> assets/pics, mock each on the cut, write pics.json (what gets placed)
import json,os,subprocess,sys,glob
from PIL import Image,ImageDraw,ImageFont
J='projects/abw13-seq01-short'; S=J+'/assets/src/'; P=J+'/assets/pics/'; M=J+'/work/mock/'; os.makedirs(P,exist_ok=True); os.makedirs(M,exist_ok=True)
CAP_Y=1205; TOP_MIN=1290
# name, src, crop box or None, start frame, end frame (60 fps), displayed width, centre y
L=[('01b-doomsday','doom-third',(0,0,636,720),0,173,380,1510),
('02-ending-explained','yt-results',(0,0,862,252),539,748,760,1430),
('03-tony-stark','stark-endgame',None,995,1233,700,1510),
('04-superior-iron-man','superior-iron-man-1',None,1498,1574,280,1512),
('05-gladiator-cap','planet-hulk-1',(128,528,432,768),1574,1691,304,1440),
('06-rune-king-thor','rune-king-thor-looper',None,1691,1799,700,1510),
('07-endgame','endgame-portals',None,2443,2534,700,1510),
('08-doom-collection','doom-collection',None,2706,2970,700,1510),
('09-wanda','wanda-td',None,2970,3241,700,1510),
('10b-loki','loki-timelines',None,3536,3805,700,1510),
('11-cut-30-minutes','comicbook-headline',None,4021,4394,760,1410),
('12-doctor-doom','doom-ew',None,4610,4793,620,1512),
('13-odin-force-thor','thor-ew',None,5002,5098,620,1512),
('14-battleworld','thor-corps',None,6142,6416,580,1512),
('15-malice','malice',None,6416,6533,344,1512),
('16b-reed-richards','reed-confronts-doom',None,6533,6706,700,1510),
('17b-white-suit','god-emperor-funko',(0,0,382,372),6869,7026,382,1500)]
def capt(t):
    c=''
    for l in open(J+'/captions.txt',encoding='utf-8'):
        if l.startswith('@'):
            a,b=l[1:].split('|',1)
            if float(a)<=t: c=b.strip()
    return c
f=ImageFont.truetype(next(iter(glob.glob('C:/Users/affan/AppData/Local/Microsoft/Windows/Fonts/Ubuntu*L*.ttf')+glob.glob('C:/Windows/Fonts/Ubuntu*L*.ttf')+['C:/Windows/Fonts/segoeuil.ttf'])),48)
out=[]; sheet=[]
for n,s,box,a,b,dw,cy in L:
    im=Image.open(S+s+'.png').convert('RGB'); im=im.crop(box) if box else im; (os.path.exists(P+n+'.png') or im.save(P+n+'.png'))  # Premiere locks imported files: a changed crop needs a NEW name
    w,h=im.size; sc=100*dw/w; dh=h*dw/w; top=cy-dh/2; bot=cy+dh/2
    print(f'{n:22s} {a/60:7.3f}-{b/60:7.3f} {(b-a)/60:5.2f}s native {w}x{h} scale {sc:5.1f} y {top:.0f}-{bot:.0f}', '' if sc<=100 and top>=TOP_MIN and bot<=1768 else '<<< CHECK')
    out.append(dict(name=n,path=os.path.abspath(P+n+'.png').replace('\\','/'),start=a,end=b,w=w,h=h,scale=round(sc,3),cy=cy))
    t=(a+b)/120; fr=M+n+'.png'; subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',J+'/raw/abw13-seq01-short-cut.mp4','-frames:v','1','-vf','scale=1080:1920',fr],check=True)
    F=Image.open(fr).convert('RGB'); F.paste(im.resize((dw,round(dh)),Image.LANCZOS),(540-dw//2,round(top)))
    d=ImageDraw.Draw(F); d.text((540,CAP_Y),capt(t),font=f,fill='#FFD700',anchor='ms',stroke_width=1,stroke_fill='#000'); F.save(fr); sheet.append(F.resize((324,576),Image.LANCZOS))
json.dump(out,open(J+'/work/pics.json','w'),indent=1)
C=6; R=(len(sheet)+C-1)//C; Z=Image.new('RGB',(330*C,582*R),(25,25,25))
for i,x in enumerate(sheet): Z.paste(x,((i%C)*330+3,(i//C)*582+3))
Z.save(J+'/work/pictures-contact-sheet.png'); print(Z.size)
