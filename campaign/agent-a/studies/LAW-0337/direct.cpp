#include <bits/stdc++.h>
using namespace std;
using Mask=__uint128_t;
constexpr int K=14;
double copies[K]={0,.25,.5,.75,1,1.25,1.5,1.75,2,2.5,3,4,6,8};
int n;
double wt[81],beta0;
struct Host{
 int p[80],q[80],id,R,E,H,C;
 double S,L;
 void eval(){
  int root[80],height[80]={};
  double M[80][80]={};
  iota(root,root+n,0);R=E=H=0;S=2*n;
  for(int i=0;i<n;i++){
   q[p[i]]=i;H=max(H,++height[i]);Mask seen=0;
   for(int j=i+1;j<n;j++)if(p[i]<p[j]){
    Mask b=Mask(1)<<p[j],a=seen&(b-1);seen|=b;R++;
    S+=wt[__builtin_popcountll(a)+__builtin_popcountll(a>>64)];
    if(a)continue;
    height[j]=max(height[j],height[i]);E++;
    M[i][i]++;M[j][j]++;M[j][i]=-1;
    int u=root[i],v=root[j];
    if(u!=v)for(int k=0;k<n;k++)if(root[k]==v)root[k]=u;
   }
  }
  C=0;L=0;
  for(int i=0;i<n;i++)C+=root[i]==i;
  if(E==n-C)return;
  // Grounded graph Laplacian via Schur complements.
  for(int i=0;i<n;i++)if(root[i]!=i){
   double d=M[i][i];assert(d>1e-8);L+=log(d);
   for(int j=i+1;j<n;j++)if(M[j][i]!=0){
    double f=M[j][i]/d;
    for(int k=i+1;k<=j;k++)M[j][k]-=f*M[k][i];
   }
  }
 }
};
int main(int argc,char** argv){
 n=atoi(argv[1]);assert(n==10||n==30||n==50||n==80);
 beta0=n==10?0:1.6*(1.66-19.59/n)/n;
 for(int k=0;k<=n;k++)wt[k]=-2*ldexp(1.-2*k+k*(k-1)*.5,-k);
 cout<<setprecision(10);
 for(int h=0;h<4;h++){
  mt19937_64 gen(3379000+10*n+h);
  auto dice=[&](int m){return uniform_int_distribution<int>(0,m-1)(gen);};
  auto accept=[&](double z){return z>=0||(gen()>>11)*0x1p-53<exp(z);};
  Host s[K]={};int mark[K]={},trip=0;
  for(int j=0;j<K;j++){
   auto &a=s[j];a.id=j;iota(a.p,a.p+n,0);
   if(!h)shuffle(a.p,a.p+n,gen);
   if(h==2){reverse(a.p,a.p+n/2);reverse(a.p+n/2,a.p+n);}
   if(h==3)reverse(a.p,a.p+n);
   a.eval();
  }
  for(int t=-500;t<2000;t++){
   for(int j=0;j<K;j++)for(int u=0;u<10;u++){
    Host a=s[j];int i=dice(n),k=dice(2)?dice(n):min(n-1,i+1);
    if(i==k)continue;
    if(dice(2))swap(a.p[i],a.p[k]);else swap(a.p[a.q[i]],a.p[a.q[k]]);
    a.eval();
    if(accept(beta0*(s[j].S-a.S)+.5*copies[j]*(s[j].L-a.L)))s[j]=a;
   }
   for(int j=t&1;j<K-1;j+=2)
    if(accept(.5*(copies[j+1]-copies[j])*(s[j+1].L-s[j].L)))swap(s[j],s[j+1]);
   if(t<0)continue;
   if(mark[s[0].id]==2)trip++;
   mark[s[0].id]=1;
   if(mark[s[K-1].id]==1)mark[s[K-1].id]=2;
   for(int j:{0,4,8,11,13}){
    auto &a=s[j];
    cout<<n<<' '<<h<<' '<<t<<' '<<copies[j]<<' '<<a.R<<' '<<a.E<<' '<<a.H<<' '<<a.C<<' '<<a.L<<' '<<trip;
    if(t%500==499)for(int i=0;i<n;i++)cout<<' '<<a.p[i];
    cout<<'\n';
   }
  }
 }
}
