#include "interval.hpp"
int main(){
 int W;long long z;
 while(cin>>W>>z){
  int L=16*W,n=L/2;
  B pole=B(z-30,z+30)/1e8,a2=read(),D=read();
  vector<B> f(n+1),d(n+1);
  for(int i=0;i<=n;i++){f[i]=read();d[i]=sq(read());}
  auto m=[&](int i){return min(i%L,L-i%L);};
  auto g=[&](int i){return (i==0||i==n)?1:2;};
  B T=1e6,Z,M,lo,hi,res;
  for(int i=0;i<L;i++){
   int j=m(i+32),p=m(i);if(j<p)continue;
   B zz,mm,l,h,rr;
   for(int u=0;u<=n;u++)for(int v=0;v<=u;v++){
    B a=1+f[u]+f[v],x=root(a+f[p]),y=root(a+f[j]),s=x+y,S=sq(s),xy=x*y;
    B w=g(u)*g(v)*(u==v?1:2)*(p==j?1:2);
    B F=w/(2*xy*s),R=F*((d[u]+d[v])/2),d2=sq(x-y);
    T=mini(T,S);
    zz=zz+F*d2/D;
    mm=mm+R*d2*(S+xy)/(4*sq(xy))+B(235164)/100000000*D*a2*F*S;
    l=l+R*pole.l/(S-pole.l);h=h+R*pole.r/(S-pole.r);
    rr=rr+R*S/sq(S-pole);
   }
   Z=Z+zz;M=M+mm;lo=lo+l;hi=hi+h;res=res+rr;
  }
  assert(lo.r<M.l&&M.r<hi.l&&T.l>pole.r);
  cout<<W;
  for(B x:{root(pole/4),root(f[32]/4),D*Z/M,Z/res})emit(x);
  cout<<endl;
 }
}
