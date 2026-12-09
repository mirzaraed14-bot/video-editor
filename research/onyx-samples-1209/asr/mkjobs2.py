import json,glob,os
R=os.getcwd().replace(os.sep,'/')+'/'
def src(p): return R+glob.glob(p)[0].replace(os.sep,'/')
jobs=[
 {"src":src('100q/vB1Ri3Fy9XE/raw/*.mkv'),"out":R+"asr/100q-b.txt","slices":["327.0-331.0","326.4-332.2"]},
 {"src":src('trailblazers/vNo3P5pDJB8/raw/*.mkv'),"out":R+"asr/trailblazers-b.txt","slices":["1168.5-1172.6","1169.0-1171.5","1063.8-1069.9"]},
 {"src":src('hyperfixated/_DIOxH4muDU/raw/*.mkv'),"out":R+"asr/hyperfixated.txt","slices":["845.0-875.0","875.0-906.0","965.0-996.0"]},
]
json.dump(jobs,open('asr/jobs2.json','w'),indent=1)
