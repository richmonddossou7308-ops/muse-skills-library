import os, time, sys
os.environ["U2NET_HOME"]="~/workspace/tools"
T="~/workspace/tools/tests-image"
import cv2, numpy as np
print("opencv", cv2.__version__)
t=time.time(); img=cv2.imread(f"{T}/test-sujet.png"); gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
edges=cv2.Canny(gray,50,150); contours,_=cv2.findContours(edges,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
cv2.imwrite(f"{T}/opencv-contours.png",edges)
circles=cv2.HoughCircles(cv2.medianBlur(gray,5),cv2.HOUGH_GRADIENT,1,50,param1=100,param2=60,minRadius=30,maxRadius=80)
print(f"opencv: shape={img.shape} contours={len(contours)} pixels_contour={int((edges>0).sum())} cercles_hough={0 if circles is None else len(circles[0])} Haar=CascadeClassifier absent en OpenCV5 (FaceDetectorYN dispo) temps={time.time()-t:.2f}s")

import onnxruntime as ort
print("onnxruntime", ort.__version__, "providers:", ort.get_available_providers())

t=time.time()
from rembg import new_session, remove
from PIL import Image
sess=new_session("u2netp")
out=remove(Image.open(f"{T}/test-sujet.png"), session=sess)
out.save(f"{T}/rembg-detoure.png")
a=np.asarray(out)[:,:,3]
print(f"rembg u2netp: mode={out.mode} alpha_min={a.min()} alpha_max={a.max()} px_transparents={(a<10).mean()*100:.1f}% px_opaques={(a>245).mean()*100:.1f}% temps_total={time.time()-t:.1f}s")
