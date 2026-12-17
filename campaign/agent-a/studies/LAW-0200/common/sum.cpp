#include "../bulk/interval.hpp"
int main(){
 int w,b;
 while(cin>>w>>b){
  int n=2*w;
  B V=read()/1e8;
  vector<B> f(n+1),d(n+1);
  for(int i=0;i<=n;i++){f[i]=100*read();d[i]=sq(read());}
  auto m=[&](int i){return (i==0||i==n)?1:2;};
  B K,H,mx;for(int i=0;i<=n;i++)mx=maxi(mx,3*d[i]/(4+12*f[i]));
  for(int i=0;i<=n;i++){
   B k,h;
   for(int j=0;j<=i;j++){
    B base=1+f[i]+f[j],pair=d[i]*d[j],u=d[i]+d[j];
    for(int l=0;l<=j;l++){
     int copies=(i==l?1:(i==j||j==l?3:6))*m(i)*m(j)*m(l);
     B X=base+f[l];
     B weight=copies/(sq(X)*root(X));
     k=k+weight*(u+d[l]);
     h=h+weight*(pair+u*d[l])/X;
    }
   }
   K=K+k;H=H+h;
  }
  K=K*V/48;H=H*V*5/192;
  cout<<w<<","<<b;emit(K);emit(H);emit(root(H/K));emit(root(mx));cout<<endl;
 }
}
