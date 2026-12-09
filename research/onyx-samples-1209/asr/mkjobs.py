import json,glob,os
R=os.getcwd().replace(os.sep,'/')+'/'
def src(p): return R+glob.glob(p)[0].replace(os.sep,'/')
jobs=[
 {"src":src('100q/vB1Ri3Fy9XE/raw/*.mkv'),"out":R+"asr/100q.txt","slices":["453.5-461.2","455.8-458.8","324.9-329.3","356.0-362.3","411.6-415.4"]},
 {"src":src('trailblazers/vNo3P5pDJB8/raw/*.mkv'),"out":R+"asr/trailblazers.txt","slices":["1064.5-1075.3","1259.5-1264.5","1165.2-1172.6"]},
 {"src":src('weaponized/fw5IpKa1KKk/raw/*.mkv'),"out":R+"asr/weaponized.txt","slices":["421.2-430.1","468.3-474.5","572.0-580.7"]},
]
json.dump(jobs,open('asr/jobs1.json','w'),indent=1)
