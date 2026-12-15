#include "box.h"
// Slab-wide harmonic shift at fixed corners, auxiliaries integrated out.
pair<int,double> harmonic(B& b){
 int j=b.rng()%4;double a=(2*b.uni()-1)*1.2; C w=cis(a/(2*(j==3?b.T:b.L)));
 double old=b.action();
 for(auto& u:b.U)u[j]*=w;
 double delta=b.action()-old;
 if(log(b.uni()) < -delta)return {j+1,a};
 for(auto& u:b.U)u[j]*=conj(w);
 b.build();return {0,0};
}
int main(int argc,char**argv){
 int l=atoi(argv[1]),n=atoi(argv[2]),hot=atoi(argv[3]);
 int T=16; B b(l,T,189000+hot+int(gCoupling)*200000);
 if(hot)for(auto& u:b.U)for(auto& z:u)z=cis(2*pi*b.uni());
 b.build();
 FILE* f=fopen(argv[4],"wb");assert(f);
 for(int t=-192;t<n*4;t++){
  double acc=b.sweep(t%2!=0);
  if(t%4==0){
   auto [cost,ok]=b.twist();
   auto [axis,angle]=harmonic(b);
   if(t<0)continue;
   double flux[6]={};
   for(int x=0;x<b.F;x++){int o=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)
     flux[o++]+=arg(b.loop(x,i,j))*4*l*(j==3?T:l)/(2*pi*b.F);}
   printf("%d %.10g %.10g %.10g %.10g %d %d %.10g",t,acc,b.plaquette()/(6*b.F),b.action()/(2*b.N),cost,ok,axis,angle);
   for(auto z:flux)printf(" %.10g",z);puts("");
   assert(fwrite(b.U.data(),sizeof(U4),b.F,f)==size_t(b.F));
  }
 }
 fclose(f);
}
