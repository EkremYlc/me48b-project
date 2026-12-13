import csv,sys,numpy as np
r=np.array([[float(v) for v in q.values()] for q in csv.DictReader(open(sys.argv[1]))])
t,x,y,yw,tilt,ox,oy,oyw=r.T[:8]; t=t-t[0]; a=np.radians(yw)
print(' t    x     y    yaw  | gercek hiz  odom hiz | gercek yanal odom yanal | donus d/s')
for k in range(0,min(len(t)-10,int(sys.argv[2])*10),10):
    j=k+10; dt=t[j]-t[k]; m=np.radians((yw[k]+ ((yw[j]-yw[k]+180)%360-180)/2)); mo=np.radians((oyw[k]+((oyw[j]-oyw[k]+180)%360-180)/2))
    f=lambda dx,dy,h:((dx*np.cos(h)+dy*np.sin(h))/dt,(-dx*np.sin(h)+dy*np.cos(h))/dt)
    g=f(x[j]-x[k],y[j]-y[k],m); o=f(ox[j]-ox[k],oy[j]-oy[k],mo)
    print('%3d %5.2f %5.2f %6.1f | %5.3f %5.3f | %+.3f %+.3f | %+6.1f'%(t[k],x[k],y[k],yw[k],g[0],o[0],g[1],o[1],((yw[j]-yw[k]+180)%360-180)/dt))
