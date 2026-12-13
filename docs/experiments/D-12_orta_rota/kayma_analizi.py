# Where does the odometry drift? Run from the root of the repository: python3 drift.py FOLDER
import csv,math,sys,glob
import numpy as np
for f in sorted(glob.glob(sys.argv[1]+'/seed_*/track.csv')):
    r=np.array([[float(v) for v in q.values()] for q in csv.DictReader(open(f))])
    t,x,y,yw,tilt,ox,oy,oyw=r.T
    k=10; i=np.arange(0,len(t)-k,k)
    a=np.radians(yw[i]); b=np.radians(oyw[i])
    dx,dy=x[i+k]-x[i],y[i+k]-y[i]; ex,ey=ox[i+k]-ox[i],oy[i+k]-oy[i]
    fw,lat=dx*np.cos(a)+dy*np.sin(a),-dx*np.sin(a)+dy*np.cos(a)
    ofw,olat=ex*np.cos(b)+ey*np.sin(b),-ex*np.sin(b)+ey*np.cos(b)
    turn=np.abs((yw[i+k]-yw[i]+180)%360-180)/(t[i+k]-t[i])
    print(f.split('/')[-2],'yol gercek %.1f odom %.1f'%(np.abs(fw).sum(),np.abs(ofw).sum()),'en buyuk yon hatasi %.1f'%np.abs((oyw-yw+180)%360-180).max(), 'son kayma %.2f m'%math.hypot(ox[-1]-x[-1],oy[-1]-y[-1]))
    for n,m in (('duz <3 d/s',turn<3),('hafif 3-15',(turn>=3)&(turn<15)),('donus >15',turn>=15)):
        print('  %-11s n=%3d ileri hata toplam %+.2f  yanal hata toplam %+.2f  |yanal| %.2f  gercek yanal |%.2f| gercek ileri %.1f'%(n,m.sum(),(ofw-fw)[m].sum(),(olat-lat)[m].sum(),np.abs((olat-lat)[m]).sum(),np.abs(lat[m]).sum(),fw[m].sum()))
