// The simulator provides one topological schedule and a strict-order oracle.
// Only endpoint membership, cardinality, and predecessor queries reach the clock.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
using I=long long;
using Pt=array<I,4>;
constexpr I B=100000000;
bool before(const Pt& a,const Pt& b){
 I dt=b[0]-a[0],x=b[1]-a[1],y=b[2]-a[2],z=b[3]-a[3];
 return dt>0 && dt*dt>x*x+y*y+z*z;
}
template<class Query>
int height(const vector<int>& ids,Query pred){
 vector<vector<int>> layers;
 for(int i:ids){
  int m=layers.size();
  while(m && none_of(layers[m-1].begin(),layers[m-1].end(),[&](int j){return pred(j,i);})) --m;
  if(m==int(layers.size()))layers.emplace_back();
  layers[m].push_back(i);
 }
 return int(layers.size())+1;
}
int main(){
 int n; unsigned long long seed; bool test;
 while(cin>>test>>seed>>n){
  mt19937_64 g(seed);
  auto draw=[&](){unsigned long long m=2*B,v; do v=g();while(v<(-m)%m); return I(v%m)-B;};
  vector<Pt> p;
  while(int(p.size())<n){
   Pt x={draw(),draw(),draw(),draw()};
   if(before({-B},x)&&before(x,{B})) p.push_back(x);
  }
  sort(p.begin(),p.end());
  auto pred=[&](int i,int j){return before(p[i],p[j]);};
  auto read=[&](int a,int b){
   vector<int> ids;
   for(int i=0;i<n;i++)if(before({a*(B/100)},p[i])&&before(p[i],{b*(B/100)}))ids.push_back(i);
   int H=height(ids,pred);
   if(ids.size()<1000){ // second readout, direct recurrence
    int m=0; vector<int> h(n,1);
    for(int i:ids){
     for(int j:ids)if(pred(j,i))h[i]=max(h[i],h[j]+1);
     m=max(m,h[i]);
    }
    assert(m+1==H);
   }
   cout<<","<<ids.size()<<","<<H;
  };
  cout<<seed;
  read(-100,100);
  if(test){read(-100,-30);read(-100,20);read(-35,35);read(-60,60);}
  cout<<'\n';
 }
}
