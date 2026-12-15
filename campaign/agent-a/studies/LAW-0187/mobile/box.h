#include <bits/stdc++.h>
using namespace std;
using C=complex<double>; using Z=array<C,2>;using U4=array<C,4>;using I=array<int,4>;
constexpr double pi=3.14159265358979323846,gCoupling=2,h=.25,m2=.01,d=m2+6*h*80/81;
C cis(double a){return C(cos(a),sin(a));}
C dot(Z a,Z b){return conj(a[0])*b[0]+conj(a[1])*b[1];}
double sq(Z z){return norm(z[0])+norm(z[1]);}
void add(Z&x,C a,const Z&y){x[0]+=a*y[0];x[1]+=a*y[1];}
struct B{
 int L,T,N,F;vector<I> up,dn,p;vector<int> level[5],mask; vector<U4> U;
 vector<Z>A,Bw;double wt[5];mt19937_64 rng;normal_distribution<double> gauss;
 B(int l,int t,int seed=187):L(l),T(t),N(l*l*l*t),F(N*16),up(F),dn(F),p(F),mask(F),U(F),A(F),Bw(F),rng(seed+10000*l+100*t){
  for(int i=0;i<=4;i++)wt[i]=6*h*(1<<i)/81;
  for(int x=0;x<F;x++){
   int r=1;
   for(int j=0;j<4;j++){
    int n=2*(j==3?T:L),q=p[x][j]=x/r%n;
    up[x][j]=x+r-(q+1==n?n*r:0);dn[x][j]=x-r+(q==0?n*r:0);r*=n;mask[x]|=(q%2)<<j;U[x][j]=1.;
   }
   level[__builtin_popcount(mask[x])].push_back(x);
  }
 }
 double uni(){return (rng()>>11)*0x1p-53;}
 Z noise(double a){Z z;for(auto&t:z){double r=gauss(rng),i=gauss(rng);t=C(r,i)*a;}return z;}
 C loop(int x,int i,int j){return U[x][i]*U[up[x][i]][j]*conj(U[up[x][j]][i]*U[x][j]);}
 C staple(int x,int i){
  C s=0;
  for(int j=0;j<4;j++)if(j!=i){int y=dn[x][j];s+=U[x][j]*U[up[x][j]][i]*conj(U[up[x][i]][j])+conj(U[y][j])*U[y][i]*U[up[y][i]][j];}return s;
 }
 void forward(int k){
  for(int x:level[k]){
   Z z={};
   for(int i=0;i<4;i++)if(mask[x]>>i&1){
    add(z,U[x][i],A[up[x][i]]);int y=dn[x][i];add(z,conj(U[y][i]),A[y]);
   }
   for(auto &t:z)t*=.5/k;
   A[x]=z;
  }
 }
 void adj(int k){
  for(int x:level[k])for(int i=0;i<4;i++)if(mask[x]>>i&1){
    int y=dn[x][i];add(Bw[up[x][i]],conj(U[x][i])*(.5/k),Bw[x]);add(Bw[y],U[y][i]*(.5/k),Bw[x]);
  }
 }
 void build(){for(int k=1;k<=4;k++)forward(k);}
 double action(){
  build();double z=0;for(int x:level[0])z+=d*sq(A[x]);
  for(int k=1;k<=4;k++)for(int x:level[k])z-=wt[k]*sq(A[x]);return z;
 }
 double plaquette(){double v=0;for(int x=0;x<F;x++)for(int i=0;i<4;i++)for(int j=0;j<i;j++)v+=real(loop(x,i,j));return v;}
 double sweep(bool reflect){
  // A is current at the entrance. Bw stores weighted Gaussian center and all suffix messages.
  for(int x:level[0])Bw[x]={};
  for(int k=4;k>=1;k--){
   for(int x:level[k]){Z z=noise(sqrt(wt[k]*.5));add(z,wt[k],A[x]);Bw[x]=z;}
  }
  for(int k=4;k>=1;k--)adj(k);
  for(int x:level[0]){A[x]=noise(1/sqrt(2*d));add(A[x],1/d,Bw[x]);}
  int acc=0;
  for(int k=1;k<=4;k++){
   for(int x:level[k])for(int i=0;i<4;i++)if(mask[x]>>i&1)for(int z:{x,dn[x][i]}){
    C j=(z==x?dot(A[up[x][i]],Bw[x]):dot(Bw[x],A[z]))/(double)k;
    C u=U[z][i],s=gCoupling*staple(z,i)+j;
    if(reflect){
     if(norm(s)>1e-22){C w=s*s*conj(u)/norm(s);U[z][i]=w/abs(w);}
    }else{
     C w=u*cis((uni()-.5)*(uni()<.05?2*pi:1.5));
     if(log(uni())<real(conj(s)*(w-u))){U[z][i]=w;acc++;}
    }
   }
   forward(k);
  }
  return acc/(4.*F);
 }
 // symmetric uniform field insertion through a spatial-time plane; integrate auxiliaries out
 void change(int i,int sign){
  double w=sign*2*pi/(4.*T*L);
  for(int x=0;x<F;x++){
   U[x][i]*=cis(w*p[x][3]);
   if(p[x][3]==2*T-1)U[x][3]*=cis(-w*2*T*p[x][i]);
  }
 }
 pair<double,int> twist(){
  int i=rng()%3,sign=uni()<.5?-1:1;double old=action()-gCoupling*plaquette();change(i,sign);
  double delta=action()-gCoupling*plaquette()-old;
  if(log(uni())<-delta)return {delta,sign*(i+1)};
  change(i,-sign);build();return {delta,0};
 }
};
