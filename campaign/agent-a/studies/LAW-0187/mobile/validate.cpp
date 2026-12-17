#define main othermain
#include "measure.cpp"
#undef main
int main(){
 M b(4,6);
 for(auto &u:b.U)for(C &z:u)z=cis(b.uni()*2*pi);
 V v(b.N),y(b.N),Y(b.F);
 for(int i=0;i<b.N;i++)b.A[b.level[0][i]]=v[i]=b.noise(.7);
 b.setup();b.H(v,y);double act=b.action();
 assert(abs(act-b.scalar(v,y))<1e-9);
 for(int k=1;k<=4;k++)for(int x:b.level[k])Y[x]=b.noise(.8);
 b.Bw=Y;for(int k=4;k>=1;k--)b.adj(k);
 auto score=[&](){b.build();double u=gCoupling*b.plaquette();
  for(int x=0;x<b.F;x++)u+=2*real(dot(Y[x],b.A[x]));return u;};
 double old=score();
 for(int k=1;k<=4;k++){
  int n=0;
  for(int x:b.level[k]){
   if(n++>=5)break;
   for(int i=0;i<4;i++)if(b.mask[x]>>i&1)for(int z:{x,b.dn[x][i]}){
    C j=(z==x?dot(b.A[b.up[x][i]],b.Bw[x]):dot(b.Bw[x],b.A[z]))/(double)k;
    C s=gCoupling*b.staple(z,i)+j,u=b.U[z][i],w=cis(2*pi*b.uni());
    b.U[z][i]=w;double exact=score()-old;assert(abs(exact-real(conj(s)*(w-u)))<1e-9);b.U[z][i]=u;b.build();
   }
  }
 }
 auto z=b.U;b.change(1,1);double r=2*pi/(4.*b.T*b.L);
 for(int x=0;x<b.F;x++)for(int j=0;j<3;j++){
   int o=b.up[x][3],p=b.up[x][j];C prior=z[x][3]*z[o][j]*conj(z[p][3]*z[x][j]);
   assert(abs(b.loop(x,3,j)-prior*cis(j==1?r:0))<1e-12);
 }
 b.change(1,-1);assert(abs(b.action()-act)<1e-9);
 auto D=b.measure(7);auto e=b.dress(7,r);
 // On flat links H sends a constant to m²; common mass, three live axes.
 for(auto &u:b.U)u.fill(1.);
 b.setup();for(auto& x:v)x.fill(1.);b.H(v,y);
 for(auto& x:y)for(C t:x)assert(abs(t-m2)<1e-11);
 cout<<"Schur action, 100 link conditionals, flux quantization, inverse and free zero mode passed\n";
}
