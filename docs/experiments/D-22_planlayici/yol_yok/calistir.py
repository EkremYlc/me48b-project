import numpy as np,glob,subprocess,sys
for f in sorted(glob.glob(sys.argv[1]+"/*/*.npz")):
    z=np.load(f); g=z["global"]; r,ox,oy=z["global_info"]; c=np.where(g<0,255,np.where(g==100,254,np.where(g==99,253,np.where(g==0,0,1+(251*(g-1))//97)))).astype(np.uint8); c.tofile("m.bin")
    s=(z["map_pose"][:2]-[ox,oy])/r; e=(z["plan"][-1]-[ox,oy])/r
    print(f.split("/")[-2],"robot in cell at",np.round(s%1,2),"goal",np.round(e,1)); print(subprocess.run(["./yol_yok","m.bin",str(g.shape[1]),str(g.shape[0]),*map(str,[*s,*e])],capture_output=True,text=True).stdout.replace("\x1b[0m",""),flush=True)
