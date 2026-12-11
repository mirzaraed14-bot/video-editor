"""join_test.py: cut the props sequence's audio spans (silent, files only), join with 8 ms fades, print lengths. Usage: python tools/join_test.py"""
import subprocess, json
I,G,F,A='src/DSPQWQ1tVn8_s706-794.mkv','src/omAPwd7RnoA_s360-465.mkv','src/zL7nU_8lI9c_s0-60.mkv','src/j3VhApcnDVU_s810-928.mkv'
B={'i1':(I,3.90,7.76),'i1L':(I,3.90,9.54),'i2':(I,15.54,21.48),'i3':(I,21.56,30.14),'i4a':(I,34.72,42.05),'i4b':(I,43.48,44.66),
   'g':(G,37.38,46.72),'g2':(G,38.90,46.72),'f':(F,42.58,45.28),'fL':(F,41.05,45.30),'n':(A,46.41,48.02),'b':(A,37.08,43.58),'bs':(A,38.84,43.58)}
V={'v1_noFelton':['i1','i2','i3','i4a','i4b','g','n'],'v2_Felton':['i1','i2','i3','i4a','i4b','g','f','n'],'v3_FeltonFirst':['fL','i1','i2','i3','i4a','i4b','g','n'],'v5_GrintFirst':['g2','i1','i2','i3','i4a','i4b','f','n'],'v6_GrintFirst_noFelton':['g2','i1','i2','i3','i4a','i4b','n'],'v7_FeltonLox':['g2','i1','i2','i3','i4a','i4b','f','b','n'],'v8_noFelton_broom':['g2','i1','i2','i3','i4a','i4b','bs','n'],'v9_story_Grint_yet':['i1','i2','i3','i4a','i4b','g','n'],'v10_story_Felton_yet':['i1','i2','i3','i4a','i4b','f','n'],'v11_story_yet':['i1','i2','i3','i4a','i4b','n'],'v12_story_Grint2_yet':['i1','i2','i3','i4a','i4b','g2','n'],'v13_story_Grint2_Felton_yet':['i1','i2','i3','i4a','i4b','g2','f','n'],'v4_endGrint':['i1','i2','i3','i4a','i4b','g']}
for k,(s,a,b) in B.items():
    d=b-a
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a}','-t',f'{d}','-i',s,'-vn','-ac','1','-ar','16000','-af',f'afade=t=in:d=0.008,afade=t=out:st={d-0.008}:d=0.008',f'proof/r4/t/{k}.wav'],check=True)
for v,ks in V.items():
    open('proof/r4/t/l.txt','w').write(''.join(f"file '{k}.wav'\n" for k in ks))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','proof/r4/t/l.txt','-c','copy',f'proof/r4/t/{v}.wav'],check=True)
    t=sum(B[k][2]-B[k][1] for k in ks); iz=sum(B[k][2]-B[k][1] for k in ks if B[k][0]==I)
    c=0; print('  '+' | '.join([f'{k} {B[k][1]:.2f}-{B[k][2]:.2f}' for k in ks]))
    print(v,round(t,2),'s; Isaacs share',round(iz/t*100))
