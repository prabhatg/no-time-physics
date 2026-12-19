// Classical heat bath in relative coordinates. Bottom is 0 and top is 1.
#include <array>
#include <algorithm>
#include <complex>
#include <iomanip>
#include <iostream>
#include <random>
#include <vector>
#include <cmath>
using namespace std;
using C=complex<double>;
int main(){
 cout<<setprecision(15);
 for(int L: {0,1,8,32})for(int j=0;j<4;j++){
  int N=2+3*(2*L+2),t0=L==0?10000:L==1?20000:30000;
  int block=L==0?15000:L==1?3000:1000;
  mt19937_64 g(338000+100*L+j);normal_distribution<double> z;
  int state=array<int,4>{0,7,2,5}[j];
  vector<C>x(N);
  const double shift=log(4.*sqrt((2.*L+1)/(2.*L+3)));
  array<array<int,4>,3> box;
  vector<pair<int,int>> fixed;
  auto id=[&](int arm,int k){return k==0?0:k==2*L+3?1:1+arm*(2*L+2)+k;};
  vector<vector<pair<int,int>>> edges(8);
  vector<vector<vector<int>>> adj(8,vector<vector<int>>(N));
  double slope=j==2?4:j==3?-4:0;
  for(int a=0;a<3;a++){
   for(int i=0;i<4;i++)box[a][i]=id(a,L+i);
   for(int k=0;k<2*L+3;k++){
    if(k<L||k>=L+3)fixed.push_back({id(a,k),id(a,k+1)});
    x[id(a,k+1)]=C(slope,slope)*((k+1.)/(2*L+3));
   }
  }
  for(int b=0;b<8;b++){
   edges[b]=fixed;
   for(int a=0;a<3;a++){
    auto [l,p,q,r]=box[a];
    edges[b].push_back({l,p});edges[b].push_back({q,r});
    if(b>>a&1){edges[b].push_back({l,q});edges[b].push_back({p,r});}
    else edges[b].push_back({p,q});
   }
   for(auto [u,v]:edges[b]){adj[b][u].push_back(v);adj[b][v].push_back(u);}
  }
  for(int k=-1;k<100;k++){
   int changes=0;double V=0,Q=0,H=0,J=0;
   array<int,8> count={};
   for(int t=0;t<(k<0?t0:block);t++){
    for(int i=1;i<N;i++){
     int u=(j&1)?N-i:i;
     C mu=0;auto &v=adj[state][u];for(int h:v)mu+=x[h];
     double d=v.size(),r=z(g),s=z(g);
     x[u]=mu/d+C(r,s)/sqrt(2*d);
    }
    for(int i=0;i<3;i++){
     int a=(j&1)?2-i:i;auto [l,p,q,r]=box[a];
     double dh=norm(x[l]-x[q])+norm(x[p]-x[r])-norm(x[p]-x[q]);
     bool on=(g()>>11)*0x1p-53<1/(1+exp(dh-shift));
     if(on!=bool(state>>a&1)){changes++;state^=1<<a;}
    }
    count[state]++;double v=norm(x[1]);V+=v;Q+=v*v;
    double h=0;for(auto [u,w]:edges[state])h+=norm(x[u]-x[w]);
    H+=h;J+=h*h;
   }
   if(k>=0){cout<<L<<' '<<j<<' '<<k<<' '<<changes;
    for(int c:count)cout<<' '<<c;
    cout<<' '<<V/block<<' '<<Q/block<<' '<<H/block<<' '<<J/block<<'\n';}
  }
 }
}
