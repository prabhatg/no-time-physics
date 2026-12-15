#include "interval.hpp"
int main(){
 int W,p;
 while(cin>>W>>p){
  int L=4*W,n=L/2,q=4*p;
  B vol=read()/1e8;
  vector<B> f(n+1),d(n+1);
  for(int i=0;i<=n;i++){f[i]=read();d[i]=sq(read());}
  auto m=[&](int i){return min(i%L,L-i%L);};
  auto g=[&](int i){return (i==0||i==n)?1:2;};
  B A[2],H[2];
  for(int i=0;i<L;i++){
   int j=m(i+q),t=m(i);
   B a[2],h[2];
   for(int u=0;u<=n;u++)for(int v=0;v<=u;v++){
    B b=1+f[u]+f[v],x=root(b+f[t]),y=root(b+f[j]),s=x+y,S=sq(s);
    B R=g(u)*g(v)*(u==v?1:2)*vol/(2*x*y*s);
    for(int r=0;r<2;r++){
     B D=S+(1+3*r)/16.0-p*p;
     a[r]=a[r]+R*((d[u]+d[v])/2)/D;
     if(p)h[r]=h[r]+R*sq(f[t]-f[j])/(D*(p*p));
    }
   }
   for(int r=0;r<2;r++){A[r]=A[r]+a[r];H[r]=H[r]+h[r];}
  }
  cout<<W<<","<<p;
  for(B x:{A[0],H[0],A[1],H[1]})emit(x);
  cout<<endl;
 }
}
