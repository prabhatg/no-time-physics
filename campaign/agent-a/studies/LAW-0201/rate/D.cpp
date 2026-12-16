#include "interval.hpp"
int main(){
 int w;
 while(cin>>w){
  int n=2*w;
  B V=read()/1e8;
  vector<B> f(n+1),d(n+1);
  for(int i=0;i<=n;i++){f[i]=100*read();d[i]=sq(read());}
  auto m=[&](int i){return (i==0||i==n)?1:2;};
  B K;
  for(int i=0;i<=n;i++){
   B k;
   for(int j=0;j<=i;j++){
    B base=1+f[i]+f[j],u=d[i]+d[j];
    for(int l=0;l<=j;l++){
     int copies=(i==l?1:(i==j||j==l?3:6))*m(i)*m(j)*m(l);
     B X=base+f[l];
     k=k+copies*(1-5*(u+d[l])/(12*X))/(sq(X)*root(X));
    }
   }
   K=K+k;
  }
  cout<<w;emit(K*V*w*w/16);cout<<endl;
 }
}
