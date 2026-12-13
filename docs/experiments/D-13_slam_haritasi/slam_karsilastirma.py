# Run from the root of the repository: python3 slam_karsilastirma.py FOLDER
import csv,math,sys,glob
import numpy as np
rd=lambda f:list(csv.DictReader(open(f)))
al={'map':[],'odom':[]}
for d in sorted(glob.glob(sys.argv[1]+'/seed_*')):
    T={r['victim']:(float(r['x']),float(r['y'])) for r in rd(d+'/victims_truth.csv')}
    for n,f in (('map','victims_found.csv'),('odom','victims_found_odom.csv')):
        e={r['victim']:math.hypot(float(r['x'])-T[r['victim']][0],float(r['y'])-T[r['victim']][1]) for r in rd(d+'/'+f)}
        al[n]+=e.values(); print(d[-6:],n,{k:round(v,2) for k,v in sorted(e.items())})
    r=np.array([[float(v) for v in q.values()] for q in rd(d+'/track.csv')])
    t,x,y,yw,tilt,ox,oy,oyw,mx,my,myw=r.T[:11]
    for n,a,b,c in (('map',mx,my,myw),('odom',ox,oy,oyw)):
        e=np.hypot(a-x,b-y); print('   robot %-4s RMS %.2f  en buyuk %.2f  son %.2f  yon en buyuk %.1f'%(n,np.sqrt(np.nanmean(e**2)),np.nanmax(e),e[-1],np.nanmax(np.abs((c-yw+180)%360-180))))
    h=np.radians(yw); ex,ey=mx-x,my-y
    fw,lt=ex*np.cos(h)+ey*np.sin(h),-ex*np.sin(h)+ey*np.cos(h)
    moving=np.gradient(x,t)**2+np.gradient(y,t)**2>.04
    print('   map hatasi robotun yonunde ort %+.2f  yana ort %+.2f (hareket halinde)'%(np.nanmean(fw[moving]),np.nanmean(lt[moving])))
    for k in range(0,len(t),len(t)//9): print('     t%4d gercek(%5.1f,%5.1f) map-gercek(%+.2f,%+.2f) odom-gercek(%+.2f,%+.2f)'%(t[k]-t[0],x[k],y[k],ex[k],ey[k],ox[k]-x[k],oy[k]-y[k]))
for n,v in al.items(): print(n,'sayi',len(v),'ortalama %.2f en buyuk %.2f'%(np.mean(v),max(v)))
