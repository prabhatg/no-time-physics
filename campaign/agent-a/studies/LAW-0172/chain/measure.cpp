#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <random>
using namespace std;
struct P {double t,x,y,z; int h=0; unsigned r=0;};
inline double sq(double x){return x*x;}
inline bool before(const P& a,const P& b){return a.t<b.t && sq(b.x-a.x)+sq(b.y-a.y)+sq(b.z-a.z)<sq(b.t-a.t);}
struct Node {
 int h=0,l=0,r=0;
 double t,x,y,z,dx,dy,dz;
};
struct Calc {
 vector<P> ps;vector<int> idx,leaf;vector<Node> tree;
 void build(int k,int l,int r) {
    Node& n=tree[k];n.l=l;n.r=r;
    double u[4]={1e10,1e10,1e10,1e10},v[4]={-1e10,-1e10,-1e10,-1e10};
    for(int j=l;j<r;j++){P a=ps[idx[j]];double as[]={a.t,a.x,a.y,a.z};for(int b=0;b<4;b++){u[b]=min(u[b],as[b]);v[b]=max(v[b],as[b]);}}
    n.t=u[0];n.x=u[1];n.y=u[2];n.z=u[3];n.dx=v[1];n.dy=v[2];n.dz=v[3];
    if(r-l<=24){for(int j=l;j<r;j++)leaf[idx[j]]=k;return;}
    int b=0;double D=1.5*(v[0]-u[0]);
    for(int i=1;i<4;i++)if(v[i]-u[i]>D){D=v[i]-u[i];b=i;}
    auto coord=[&](int i){const P& p=ps[i];return b==0?p.t:b==1?p.x:b==2?p.y:p.z;};
    int m=(l+r)/2;
    nth_element(idx.begin()+l,idx.begin()+m,idx.begin()+r,[&](int i,int j){return coord(i)<coord(j);});
    build(2*k,l,m);build(2*k+1,m,r);
 }
 inline static double range(double x,double a,double b){return max(0.,max(a-x,x-b));}
 int find(const P& p,int h,int k){
    const Node& n=tree[k];
    if(n.h<=h || p.t<=n.t)return h;
    if(sq(p.t-n.t)<=sq(range(p.x,n.x,n.dx))+sq(range(p.y,n.y,n.dy))+sq(range(p.z,n.z,n.dz)))return h;
    if(n.r-n.l<=24){
      for(int j=n.l;j<n.r;j++){const P& q=ps[idx[j]];if(q.h>h && before(q,p))h=q.h;}
      return h;
    }
    int c=k*2+(tree[2*k+1].h>tree[2*k].h);
    h=find(p,h,c);
    return find(p,h,c^1);
 }
 void run(int T,int it){
    mt19937_64 gen(172000000ull+T*10000ull+it);uniform_real_distribution<double> U;
    int N=poisson_distribution<int>(3.141592653589793*sq(sq(T))/24)(gen);
    ps.resize(N+1);idx.resize(N+1);leaf.resize(N+1);tree.resize(8*(N/24+2));
    for(int i=0;i<N;i++){
      double a=T*.5*sqrt(sqrt(U(gen))), t=U(gen)<.5?a:T-a;
      double x,y,z;
      do{x=U(gen)*2-1;y=U(gen)*2-1;z=U(gen)*2-1;}while(sq(x)+sq(y)+sq(z)>1);
      ps[i]={t,x*a,y*a,z*a,0,(unsigned)gen()};
    }
    ps[N]={(double)T,0,0,0};
    sort(ps.begin(),ps.end(),[](P a,P b){return a.t<b.t;});
    for(int i=0;i<=N;i++)idx[i]=i;
    build(1,0,N+1);
    vector<vector<int>> rows(N+2);
    for(int i=0;i<=N;i++){
      P& p=ps[i];int h=find(p,0,1);
      if(it<4 && T<=14){
        int g=0;
        for(int j=0;j<i;j++)if(before(ps[j],p))g=max(g,ps[j].h);
        assert(g==h);
      }
      rows[h].push_back(i);p.h=h+1;
      for(int k=leaf[i]; k && tree[k].h<=h;k>>=1)tree[k].h=h+1;
    }
    double W[3]={},X[3]={};
    for(int b=0;b<3;b++){
      int k=N;double error=T;
      for(int h=ps[N].h-2;h>=0;--h){
        int l=-1;
        for(int j:rows[h])if(before(ps[j],ps[k])&&(l<0||b==1||(b==2&&ps[j].r<ps[l].r)))l=j;
        assert(l>=0);k=l;
        P p=ps[k];if(abs(p.t-.5*T)<error){error=abs(p.t-.5*T);W[b]=sqrt(sq(p.x)+sq(p.y)+sq(p.z));X[b]=p.x;}
      }
    }
    printf("%d %d %d %d %.8f %.8f %.8f %.8f %.8f %.8f\n",T,it,N,ps[N].h,W[0],W[1],W[2],X[0],X[1],X[2]);fflush(stdout);
 }
};
int main(int argc,char** argv){
 int T=atoi(argv[1]),i0=atoi(argv[2]),n=atoi(argv[3]);
 #pragma omp parallel for schedule(dynamic)
 for(int i=i0;i<i0+n;i++)Calc().run(T,i);
}
