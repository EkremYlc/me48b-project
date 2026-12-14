// usage: yol_yok MAP.bin W H startx starty goalx goaly (cells, fraction = place inside the cell)  -> failures for 20x20 places in the cell
#include <global_planner/dijkstra.h>
#include <global_planner/quadratic_calculator.h>
#include <global_planner/grid_path.h>
#include <cstdio>
#include <cstdlib>
#include <string>
using namespace global_planner;
int main(int c, char** a){
  int w=atoi(a[2]),h=atoi(a[3]); double sx=atof(a[4]),sy=atof(a[5]),gx=atof(a[6]),gy=atof(a[7]);
  std::vector<unsigned char> m(w*h); FILE*f=fopen(a[1],"rb"); if(fread(m.data(),1,w*h,f)!=(size_t)w*h) return 1; fclose(f);
  for(int i=0;i<w;i++) m[i]=m[(h-1)*w+i]=254; for(int i=0;i<h;i++) m[i*w]=m[i*w+w-1]=254; // outlineMap
  std::vector<float> pot(w*h);
  for(int old=0;old<2;old++){
    int fail=0,illegal=0; std::string pic; double off=old?0:0.5;
    for(int j=19;j>=0;j--){ for(int i=0;i<20;i++){
      double x=(int)sx+(i+.5)/20, y=(int)sy+(j+.5)/20, X=x-off,Y=y-off,GX=gx-off,GY=gy-off;
      if(old){X=(int)x;Y=(int)y;GX=(int)gx;GY=(int)gy;}
      QuadraticCalculator q(w,h); DijkstraExpansion d(&q,w,h); d.setSize(w,h); d.setPreciseStart(!old); d.setHasUnknown(true);
      d.setLethalCost(253); d.setNeutralCost(50); d.setFactor(3.0); GridPath g(&q); g.setSize(w,h); g.setLethalCost(253);
      m[(int)y*w+(int)x]=0;
      bool ok=d.calculatePotentials(m.data(),X,Y,GX,GY,w*h*2,pot.data());
      if(!old) d.clearEndpoint(m.data(),pot.data(),(int)gx,(int)gy,2);
      std::vector<std::pair<float,float>> p; bool got=ok&&g.getPath(pot.data(),X,Y,GX,GY,p);
      illegal+=!ok; fail+=ok&&!got; pic+=!ok?'?':got?'.':'X'; } pic+='\n'; }
    printf("old_navfn_behavior=%s: NO PATH %d of 400, not legal %d\n%s",old?"true":"false",fail,illegal,old?"":pic.c_str());
  }}
