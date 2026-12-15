import pickle,numpy as np,sys,math; sys.path.insert(0,sys.argv[2])
from slope import filter_scans
L=pickle.load(open(sys.argv[1],"rb")); deg=float(sys.argv[3]); top=5+0.6/math.tan(math.radians(deg)); end=top+2.5+0.6/math.tan(math.radians(deg))
n=0; lost=[]
for D,st,_ in L:
    x,y,yaw,z,p=D["pose"]; t,r,a0,da,rm=D["/front/scan"]; a=-(a0+np.arange(len(r))*da); r=np.where(r<30,r,np.inf)
    with np.errstate(invalid="ignore"): P=np.column_stack([.22+r*np.cos(a),r*np.sin(a)])
    P[~np.isfinite(r)]=np.nan; pairs=[]
    f=lambda k:np.where((D[k][1]<10)&(D[k][1]>.05),D[k][1],np.inf)
    for e,o,w in (("/front",(.5,0.),0.),("/rear",(-.5,0.),np.pi)):
        pairs.append((o,w,np.linspace(-1.5,1.5,181),f(e+"/scan_low"),f(e+"/scan_middle"),f("/rear/scan_high") if e=="/rear" else None))
    s,out=filter_scans(pairs,P); out|=r<0.25
    if np.degrees(2*p)>3: out[:]=True
    gx=x+P[:,0]*np.cos(yaw)-P[:,1]*np.sin(yaw); gy=y+P[:,0]*np.sin(yaw)+P[:,1]*np.cos(yaw)
    leak=(~out)&np.isfinite(r)&(np.abs(gy)<1.2)&(gx>4.9)&(gx<end+.1); n+=leak.any()
    if leak.any() and n%3==1: print("t%.1f x%.2f z%.2f yaw%.0f n%d gx %s gy %s d %s"%(st,x,z,np.degrees(yaw),leak.sum(),np.round(gx[leak][:4],2),np.round(gy[leak][:4],2),np.round(r[leak][:4],2)))
    wall=(np.abs(np.abs(gy)-1.5)<.1)&(r<9); lost.append((wall&out).sum()/max(1,wall.sum()))
print("frames with a leak",n,"of",len(L),"side wall lost %.1f %%"%(100*np.mean(lost)))
