// Simulator builds a transitive relation. Readout sees only inclusive diamond
// membership, probe relations and the strict order of randomized labels.
#include <array>
#include <cassert>
#include <vector>
#include <random>
#include <algorithm>
#include <iostream>
#include <numeric>
using namespace std;
using I=long long;
using Point=array<I,4>;
constexpr I B=100000000;
const Point start={-B},stop={B};
bool lessThan(const Point& a,const Point& b){
 I t=b[0]-a[0],v=t*t;
 if(t<=0)return false;
 for(int i=1;i<4;i++)v-=(b[i]-a[i])*(b[i]-a[i]);
 return v>0;
}
using Mask=vector<char>;
struct Order{
 int n;
 vector<Mask> c;
 vector<int> top;
 Order(const vector<Point>& x):n(x.size()),c(n,Mask(n)),top(n){
  vector<int> rank(n);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){
    c[i][j]=lessThan(x[i],x[j]);
    rank[j]+=c[i][j];
  }
  iota(top.begin(),top.end(),0);
  sort(top.begin(),top.end(),[&](int i,int j){return rank[i]<rank[j];});
 }
};
struct Probes{
 Mask p,q,r,s;
 Probes(const vector<Point>& x,Point a,Point b):p(x.size()),q(p),r(p),s(p){
  for(size_t i=0;i<x.size();i++){
   p[i]=lessThan(x[i],a);q[i]=lessThan(x[i],b);
   r[i]=lessThan(a,x[i]);s[i]=lessThan(b,x[i]);
  }
 }
};
int chain(const Order& o,const Mask& active){
 vector<int> h(o.n);int ans=0;
 for(int i:o.top)if(active[i]){
  int v=++h[i];ans=max(ans,v);
  for(int j=0;j<o.n;j++)if(o.c[i][j])h[j]=max(h[j],v);
 }
 return ans+1;
}
using Summary=array<int,20>;
Summary observe(const Order& o,const vector<Probes>& test){
 Summary u={};int k=0;
 u[k++]=chain(o,Mask(o.n,1));
 for(int a=0;a<2;a++){
  Mask m(o.n);
  for(int i=0;i<o.n;i++)m[i]=test[a].r[i]&&test[a].q[i];
  u[k++]=chain(o,m);
 }
 for(int a=2;a<4;a++){
  auto& t=test[a];
  Mask past(o.n);
  for(int i=0;i<o.n;i++){
   past[i]=(t.p[i]&&t.q[i]);
   u[k]+=t.p[i];u[k+1]+=t.q[i];u[k+2]+=past[i];
   u[k+3]+=t.r[i];u[k+4]+=t.s[i];u[k+5]+=t.r[i]&&t.s[i];
  }
  k+=6;
  if(u[k-4])for(int f:o.top)if(t.r[f]&&t.s[f]){
   bool link=true;
   for(int i=0;i<o.n;i++)if((t.r[i]||t.s[i])&&o.c[i][f]){link=false;break;}
   if(!link)continue;
   // Include the current two spacelike probes in chain lengths. Each
   // probe has a link to f and cannot lie in a chain with the other.
   vector<int> h(o.n);
   int best=o.n+3;
   for(auto it=o.top.rbegin();it!=o.top.rend();++it){
    int i=*it;
    if(!o.c[i][f])continue;
    int v=1+(t.p[i]||t.q[i]);
    for(int j=0;j<o.n;j++)if(o.c[i][j]&&h[j])v=max(v,h[j]+1);
    h[i]=v;
    if(past[i])best=min(best,v);
   }
   u[k]+=best;u[k+1]++;
  }
  k+=2;
 }
 assert(k==19);
 return u;
}
Summary read(const vector<Point>& x){
 return observe(Order(x),{Probes(x,{-35000000},{35000000}),Probes(x,{-60000000},{60000000}),
 Probes(x,{0,-30000000},{0,30000000}),Probes(x,{-10000000,-35000000},{10000000,45000000})});
}
int main(){
 int d,n,seed;
 while(cin>>d>>n>>seed){
  mt19937_64 rng(seed);
  auto pick=[&](I m){unsigned long long p=m,t=-p%p,b;do{b=rng();}while(b<t);return I(b%p);};
  vector<Point> x;
  while(int(x.size())<n){
   Point y={};
   for(int j=0;j<d;j++)y[j]=pick(2*B)-B;
   if(lessThan(start,y)&&lessThan(y,stop))x.push_back(y);
  }
  auto u=read(x);
  for(int i=n-1;i>0;i--)swap(x[i],x[pick(i+1)]);
  assert(u==read(x));
  for(int j=0;j<19;j++)cout<<u[j]<<(j==18?'\n':' ');
 }
}
