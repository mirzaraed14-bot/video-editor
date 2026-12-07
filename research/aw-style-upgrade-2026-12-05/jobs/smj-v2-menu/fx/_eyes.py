import cv2, sys, os
W='research/aw-style-upgrade-2026-12-05/jobs/smj-v2-menu/work/'
det=cv2.FaceDetectorYN.create('assets/models/face_detection_yunet_2023mar.onnx','',(1080,1920),0.5)
for n in (451,452):
    im=cv2.imread(W+'f%d.png'%n); _,f=det.detect(im)
    print(n, None if f is None else [ [round(float(v),1) for v in r] for r in f])
