import numpy as np,sys
from PIL import Image,ImageDraw
z=np.load(sys.argv[1]); print({k:(z[k].shape if z[k].ndim else float(z[k])) for k in z.files})
print('map pose',z['map_pose'],'odom',z['odom_pose'])
for p in('plan','dwa_plan'):
    if p in z.files and len(z[p]): print(p,len(z[p]),'first',z[p][0],'last',z[p][-1],'nearest to robot %.2f'%np.min(np.hypot(*(z[p]-z['map_pose'][:2]).T)))
for g in('global','local','map'):
    if g not in z.files: continue
    a=z[g]; r,ox,oy=z[g+'_info']; k=8 if g=='local' else 3
    im=np.full(a.shape+(3,),200,np.uint8); im[a==0]=255
    m=(a>0)&(a<99); im[m]=np.stack([255-a[m]]*3,1)*[1,1,1]; im[a==99]=[255,150,150]; im[a==100]=[200,0,0]
    I=Image.fromarray(im[::-1].astype(np.uint8)).resize((a.shape[1]*k,a.shape[0]*k),0); d=ImageDraw.Draw(I)
    pose=z['odom_pose'] if g=='local' else z['map_pose']
    P=lambda x,y:((x-ox)/r*k,(a.shape[0]-(y-oy)/r)*k)
    if g!='local' and 'plan' in z.files and len(z['plan']): d.line([P(*q) for q in z['plan']],fill=(0,0,255),width=2)
    x,y,t=pose; c,s=np.cos(t),np.sin(t)
    d.polygon([P(x+c*u-s*v,y+s*u+c*v) for u,v in((.5,.33),(.5,-.33),(-.5,-.33),(-.5,.33))],outline=(0,150,0)); d.line([P(x,y),P(x+.6*c,y+.6*s)],fill=(0,150,0),width=2)
    if g!='local':
        X,Y=P(5,4); W=14/r*k/2; H=8/r*k
    I.save(sys.argv[2]+'_'+g+'.png'); print(g,a.shape,ox,oy)
