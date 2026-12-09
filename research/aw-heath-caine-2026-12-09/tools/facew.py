# facew.py <out.jpg> then triples: <label> <file> <sec> <vf>: grabs a frame, applies the delivery-layout filter, finds the biggest
# face (same Haar cascade and settings as projects/whitney-bobbi-last-day/qa_anchor_compare.py), prints its width, tiles 540x540 crops.
import sys, subprocess, cv2, pathlib
from PIL import Image, ImageDraw
casc = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
out = sys.argv[1]; a = sys.argv[2:]; tiles = []
for k in range(0, len(a), 4):
    lab, f, t, vf = a[k:k+4]; tmp = pathlib.Path('proof/_fw.png')
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',t,'-i',f,'-frames:v','1','-vf',vf,str(tmp)], check=True)
    img = cv2.imread(str(tmp)); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    fs = casc.detectMultiScale(g, 1.1, 5, minSize=(60,60))
    if len(fs) == 0: print(lab, 'no face', img.shape[1], 'x', img.shape[0]); continue
    x,y,w,h = max(fs, key=lambda r: r[2]*r[3]); cx, cy = x+w//2, y+h//2
    x0 = min(max(cx-270,0), img.shape[1]-540); y0 = min(max(cy-270,0), img.shape[0]-540)
    print(f'{lab}: frame {img.shape[1]}x{img.shape[0]}  face {w}px at ({cx},{cy})')
    im = Image.fromarray(cv2.cvtColor(img[y0:y0+540, x0:x0+540], cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    d.rectangle((0,0,540,22), fill='black'); d.text((6,5), f'{lab}  face {w}px', fill='yellow'); tiles.append(im)
sheet = Image.new('RGB', (540*len(tiles), 540)); [sheet.paste(im, (i*540, 0)) for i, im in enumerate(tiles)]; sheet.save(out, quality=92)
