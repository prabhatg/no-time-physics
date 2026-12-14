#include <iostream>
#include <vector>
#include <array>
#include <cstdlib>
using namespace std;
using V=array<int,3>;
using P=array<int,10>;
int main(int argc,char**argv){
 int p=atoi(argv[1]);
 auto id=[&](V a){return (a[0]*p+a[1])*p+a[2];};
 auto times=[&](V a,int r){for(int&x:a)x=x*r%p;return a;};
 auto add=[&](V a,V b){for(int i=0;i<3;i++)a[i]=(a[i]+b[i])%p;return a;};
 int M[10][10];for(auto& r:M)for(int& x:r)cin>>x;
 vector<V> pt; vector<P> cub(p*p*p);
 for(int i=0;i<p;i++)for(int j=0;j<p;j++)for(int k=0;k<p;k++){
  V a{i,j,k};
  if((i?i:j?j:k)==1)pt.push_back(a);
  int n=0;for(int x=0;x<3;x++)for(int y=x;y<3;y++)for(int z=y;z<3;z++)
   cub[id(a)][n++]=a[x]*a[y]*a[z]%p;
 }
 int N=pt.size();
 vector<vector<unsigned char>> test(p*p*p,vector<unsigned char>(p*p*p));
 vector<vector<V>> good(p*p*p);
 for(auto y:pt){
  P K{};for(int i=0;i<10;i++)for(int j=0;j<10;j++)K[i]+=M[i][j]*cub[id(y)][j];
  for(auto x:pt){
   int z=0;for(int j=0;j<10;j++)z+=K[j]*cub[id(x)][j];
   if(z%p)continue;
   good[id(y)].push_back(x);
   for(int r=1;r<p;r++)test[id(y)][id(times(x,r))]=1;
  }
 }
 for(int a=0;a<p;a++)for(int b=0;b<p;b++){
  vector<int> s;for(int t=0;t<p;t++)s.push_back(id({1,t,(a+b*t)%p}));
  for(auto x:good[s[0]])for(auto z0:good[id({0,1,b})])for(auto h0:good[s[1]]){
   int det=0;for(int j=0;j<3;j++)det+=x[j]*(z0[(j+1)%3]*h0[(j+2)%3]-h0[(j+1)%3]*z0[(j+2)%3]);
   if(det%p==0)continue;
   for(int r=1;r<p;r++)for(int l=1;l<p;l++){
    V z=times(z0,r),h=add(times(h0,l),times(add(x,z),p-1));
    bool ok=true;
    for(int t=2;t<p;t++)if(!test[s[t]][id(add(x,add(times(h,t),times(z,t*t))))]){ok=false;break;}
    if(!ok)continue;
    cout<<a<<" "<<b;
    for(auto u:{x,h,z})for(int t:u)cout<<" "<<t;
    cout<<"\n";
   }
  }
 }
}
