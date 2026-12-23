# jitter_check.py <finished file> <first frame> <last frame>     CPU, needs numpy and opencv. Compare the new file with the last version on the same span: jerk must stay close to it (Paris S10: v2 0.93, held 24 fps 7.18, Topaz in-betweens 1.35)
import sys,subprocess,numpy as np,cv2
f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); W,H=540,960
p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss','%.5f'%((a-.5)/60),'-i',f,'-frames:v',str(b-a),'-an','-vf','scale=540:960:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
A=np.frombuffer(p,np.uint8).reshape(-1,H,W).astype(np.float32)
def mv(x,y,w,h):
    win=cv2.createHanningWindow((w,h),cv2.CV_32F); r=[]
    for i in range(1,len(A)): r.append(cv2.phaseCorrelate(A[i-1][y:y+h,x:x+w],A[i][y:y+h,x:x+w],win)[0])
    return 2*np.array(r)
for n,box in (('background',(0,120,130,330)),('head',(190,180,180,260))):
    m=mv(*box); v=np.hypot(m[:,0],m[:,1]); print('%-10s still frames %2.0f%%  mean step %.2f px  biggest %.1f px  jerk (rms change of step) %.2f'%(n,100*(v<.15).mean(),v.mean(),v.max(),np.sqrt((np.diff(m,axis=0)**2).sum(1).mean())),' first 24:',' '.join('%.1f'%x for x in v[:24]))
