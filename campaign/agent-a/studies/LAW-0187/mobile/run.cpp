#include "box.h"
int main(int argc,char**argv){
 int L=atoi(argv[1]),T=atoi(argv[2]),hot=atoi(argv[3]),warm=atoi(argv[4]),n=atoi(argv[5]),stride=atoi(argv[6]);B b(L,T,187000+hot);
 if(hot)for(auto &u:b.U)for(auto &z:u)z=cis(2*pi*b.uni());
 b.build();
 FILE *file=fopen(argv[7],"wb");assert(file);
 for(int t=-warm;t<n*stride;t++){
  double acc=b.sweep((t&1)!=0);
  if(t%stride==0){
   auto [delta,ok]=b.twist();if(t<0)continue;
   double rho=0,flux[6]={};for(int i:b.level[0])rho+=sq(b.A[i]);
   for(int x=0;x<b.F;x++){int o=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)
    flux[o++]+=arg(b.loop(x,i,j))*4*L*(j==3?T:L)/(2*pi*b.F);}
   printf("%d %.8g %.10g %.10g %.10g %.10g %d",t,acc,b.plaquette()/(6*b.F),rho/(2*b.N),b.action()/(2*b.N),delta,ok);
   for(auto z:flux)printf(" %.9g",z);puts("");
   assert(fwrite(b.U.data(),sizeof(U4),b.F,file)==b.F);
  }
 }
 fclose(file);
}
