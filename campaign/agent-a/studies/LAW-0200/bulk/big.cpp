#include "interval.hpp"

int main(){
 int W;long long z,t;
 while(cin>>W>>z>>t){
  int L=16*W,n=L/2;
  vector<B> f(n+1);for(auto &v:f)v=read();
  auto m=[&](int i){return min(i%L,L-i%L);};
  auto g=[&](int i){return (i==0||i==n)?1:2;};
  B pole[]={B(z-20,z+20)/1e9,B(t-20,t+20)/1e9},c[]={2.25,B(39601)/10000};
  B threshold=1e6,rest[2],lo[2],hi[2],vac;
  for(int i=0;i<L;i++){
   int j=m(i+32),p=m(i);if(j<p)continue;
   B r[2],l[2],h[2],b;
   for(int u=0;u<=n;u++)for(int v=0;v<=u;v++){
    B a=1+f[u]+f[v],x=root(a+f[p]),y=root(a+f[j]),s=x+y,S=sq(s);
    B w=g(u)*g(v)*(u==v?1:2)*(p==j?1:2);
    B F=w*s/(2*x*y);
    threshold=mini(threshold,S);
    b=b+w*(1/(x*sq(x))+1/(y*sq(y)))/8;
    for(int k=0;k<2;k++){
     r[k]=r[k]+w*(1/(x*(4*sq(x)-c[k]))+1/(y*(4*sq(y)-c[k])))/2;
     l[k]=l[k]+F/(S-pole[k].l);h[k]=h[k]+F/(S-pole[k].r);
    }
   }
   vac=vac+b;
   for(int k=0;k<2;k++){rest[k]=rest[k]+r[k];lo[k]=lo[k]+l[k];hi[k]=hi[k]+h[k];}
  }
  cout<<W;emit(threshold);
  for(int k=0;k<2;k++){
   assert(lo[k].r<rest[k].l&&hi[k].l>rest[k].r&&threshold.l>pole[k].r);
   assert((rest[k]*99-vac*100).l>0);emit(pole[k]);
  }
  cout<<endl;
 }
}
