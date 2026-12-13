# Renders the generated DAE with a pinhole camera (640x480, 60 deg) and detects the tags with OpenCV.
import cv2, numpy as np, re, sys, xml.etree.ElementTree as ET
m='me48b_worlds/models/victim_box_0/meshes/'
t=ET.parse(m+'tags.dae'); ns={'c':'http://www.collada.org/2005/11/COLLADASchema'}
arr={e.get('id'):np.array(e.text.split(),float) for e in t.iterfind('.//c:float_array',ns)}
P=arr['tags-pos-a'].reshape(-1,3);N=arr['tags-nrm-a'].reshape(-1,3);U=arr['tags-uv-a'].reshape(-1,2)
tri=np.array(t.find('.//c:p',ns).text.split(),int)[::3].reshape(-1,3)
for a in tri: assert np.dot(np.cross(P[a[1]]-P[a[0]],P[a[2]]-P[a[0]]),N[a[0]])>0,'winding'
img=cv2.imread(m+'tags.png',0);H,W=img.shape;f=320/np.tan(np.pi/6);SS=4
det=cv2.aruco.ArucoDetector(cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11))
def view(d,ang,z=0.6):
    c=np.array([d*np.cos(ang),d*np.sin(ang),z]);fw=np.array([0,0,.15])-c;fw/=np.linalg.norm(fw)
    r=np.cross(fw,[0,0,1]);r/=np.linalg.norm(r);dn=np.cross(fw,r);R=np.array([r,dn,fw])
    out=np.full((480*SS,640*SS),90,np.uint8)
    for q in range(4):
        k=slice(4*q,4*q+4)
        if np.dot(N[4*q],c-P[4*q])<=0: continue
        X=(P[k]-c)@R.T; px=np.c_[f*X[:,0]/X[:,2]+320,f*X[:,1]/X[:,2]+240]*SS
        uv=np.c_[U[k,0]*W,(1-U[k,1])*H]
        M=cv2.getPerspectiveTransform(uv.astype(np.float32),px.astype(np.float32))
        w=cv2.warpPerspective(img,M,(640*SS,480*SS),flags=cv2.INTER_AREA)
        mask=np.zeros_like(out);cv2.fillConvexPoly(mask,np.round(px).astype(int),255);out[mask>0]=w[mask>0]
    return cv2.resize(out,(640,480),interpolation=cv2.INTER_AREA)
for d in (2,3,5):
    print(d,'m:',{a:sorted((det.detectMarkers(view(d,np.radians(a)))[1] if det.detectMarkers(view(d,np.radians(a)))[1] is not None else np.array([])).ravel().tolist()) for a in (0,90,180,270,20,45)})
cv2.imwrite(sys.argv[1],np.hstack([view(1.2,np.radians(20)),view(5,0)]))
