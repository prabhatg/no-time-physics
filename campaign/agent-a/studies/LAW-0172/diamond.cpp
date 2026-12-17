// Build a transitive order. Estimator sees only bitsets in linear extension order.
#include <array>
#include <vector>
#include <algorithm>
#include <random>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cassert>
using namespace std;
using V=array<double,4>;
using Bits=vector<uint64_t>;
bool prior(V a,V b){
 double q=b[0]-a[0];if(q<=0)return false;
 double r=0;for(int i=1;i<4;i++){double h=a[i]-b[i];r+=h*h;}
 return q*q>r;
}
void setbit(Bits& s,int i){s[i>>6]|=uint64_t(1)<<(i&63);}
bool at(const Bits& s,int i){return (s[i>>6]>>(i&63))&1;}
int num(const Bits& a,const Bits& b){
 int n=0;for(unsigned i=0;i<a.size();++i)n+=__builtin_popcountll(a[i]&b[i]);return n;
}
int height(const vector<Bits>& past,int i,int j){
 // Independent interval path audit, topological scan by increasing label.
 vector<int> l(j+1,-1);l[i]=0;
 for(int v=i+1;v<=j;v++)if((v==j||at(past[j],v))&&at(past[v],i)){
   for(int w=i;w<v;w++)if(l[w]>=l[v]&&at(past[v],w))l[v]=l[w]+1;
 }
 return l[j];
}
void observe(const vector<Bits>& P,const vector<Bits>& F,int x,int y,bool audit){
 int n=P.size(),B=P[0].size();
 // Cover graph by reverse scan. Discard predecessors of every accepted parent.
 vector<vector<int>> par(n);
 vector<int> h(n);
 vector<int> pre,post,tag(n,10);
 for(int v=1;v<n;v++){
   Bits s=P[v];int cnt=0;
   for(int i=(v-1)>>6;i>=0;i--)while(s[i]){
     int w=i*64+63-__builtin_clzll(s[i]);par[v].push_back(w);cnt=max(cnt,h[w]+1);
     s[i]^=uint64_t(1)<<(w&63);
     for(int b=0;b<=i;b++)s[b]&=~P[w][b];
   }
   h[v]=cnt;
 }
 // Reduce only the unanchored side to extremal common points.
 for(int i=0;i<n;i++){
  if(at(P[x],i)&&at(P[y],i)){
   tag[i]=max(num(F[i],P[x]),num(F[i],P[y]));
   bool last=true;for(int b=0;b<B;b++)if(F[i][b]&P[x][b]&P[y][b]){last=false;break;}
   if(last||tag[i]<=1)pre.push_back(i);
  }
  if(at(F[x],i)&&at(F[y],i)){
   tag[i]=max(num(P[i],F[x]),num(P[i],F[y]));
   bool first=true;for(int b=0;b<B;b++)if(P[i][b]&F[x][b]&F[y][b]){first=false;break;}
   if(first||tag[i]<=1)post.push_back(i);
  }
 }
 vector<int> L(n,n),C(n,n);
 int checked=0;
 for(int j:post){
   vector<int> d(j+1,-1);d[j]=0;
   for(int k=j;k>=0;k--)if(d[k]>=0)for(int i:par[k])d[i]=max(d[i],d[k]+1);
   for(int i:pre){
     int c=num(F[i],P[j]);
     assert(d[i]>=2&&c>=2);
     if(audit&&checked++<6)assert(height(P,i,j)==d[i]);
     for(int v:{i,j}){L[v]=min(L[v],d[i]);C[v]=min(C[v],c);}
   }
 }
 if(audit)assert(height(P,0,n-1)==h.back());
 double q=1./h.back(),w=1./pow(n-2,.25);
 printf(" %d %d %.9g %.9g",n,h.back(),*min_element(L.begin(),L.end())*q,pow(*min_element(C.begin(),C.end()),.25)*w);
 for(int k:{0,1}){
   int m=0;double u=0,v=0;
   for(int i=0;i<n;i++)if(tag[i]<=k){m++;u+=L[i];v+=pow(C[i],.25);}
   printf(" %d %.9g %.9g",m,m?u*q/m:-1,m?v*w/m:-1);
 }
}
int main(){
 mt19937_64 rng(172049);uniform_real_distribution<double> U(-1,1);
 puts("T trial separation N H minH minV links meanH meanV thick thickH thickV");
 for(int T:{12,16})for(int trial=0;trial<48;trial++){
   int n=poisson_distribution<int>(acos(-1)*pow(T,4)/24)(rng);
   vector<V> base={{-T*.5,0,0,0},{T*.5,0,0,0}};
   while((int)base.size()<n+2){
     V x;for(double& a:x)a=T*.5*U(rng);
     if(prior(base[0],x)&&prior(x,base[1]))base.push_back(x);
   }
   base.push_back({0,0,0,0});base.push_back({0,0,0,0});sort(base.begin(),base.end());
   int x=lower_bound(base.begin(),base.end(),V{})-base.begin(),y=x+1;
   n=base.size();vector<Bits> P(n,Bits((n+63)/64)),F=P;
   for(int j=0;j<n;j++)for(int i=0;i<j;i++)if(i!=x&&i!=y&&j!=x&&j!=y&&prior(base[i],base[j])){setbit(P[j],i);setbit(F[i],j);}
   for(int D:{3,5,7}){
    auto p=P,f=F; base[x][1]=-D*.5;base[y][1]=D*.5;
    for(int k:{x,y})for(int i=0;i<n;i++){
     if(prior(base[i],base[k])){setbit(p[k],i);setbit(f[i],k);}
     if(prior(base[k],base[i])){setbit(p[i],k);setbit(f[k],i);}
    }
    printf("%d %d %d",T,trial,D);
    observe(p,f,x,y,trial==0);puts("");fflush(stdout);
   }
 }
}
