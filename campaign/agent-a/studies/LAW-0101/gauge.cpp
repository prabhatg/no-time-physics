#include <array>
#include <random>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <cassert>
using namespace std;
constexpr int V=256;
struct Q {
 double r=1,x=0,y=0,z=0;
 Q inv()const{return {r,-x,-y,-z};}
 Q operator*(Q b)const{
  return {r*b.r-x*b.x-y*b.y-z*b.z,r*b.x+x*b.r+y*b.z-z*b.y,
          r*b.y+y*b.r+z*b.x-x*b.z,r*b.z+z*b.r+x*b.y-y*b.x};
 }
 Q unit()const{double a=sqrt(r*r+x*x+y*y+z*z);return {r/a,x/a,y/a,z/a};}
};
struct Sim {
 int mode,N=0,up[V][4],dn[V][4],s[V]; Q U[V][4];mt19937_64 rng;
 int accepted=0,flips=0;
 double unif(){return (rng()>>11)*0x1p-53;}
 Q haar(){while(true){
  Q a{2*unif()-1,2*unif()-1,2*unif()-1,2*unif()-1};
  double r=(a*a.inv()).r;if(r>1e-16&&r<=1)return a.unit();
 }}
 Sim(int b,int k):mode(b),rng(101+100*b+k){
  for(int i=0;i<V;i++){
   s[i]=(i&1);N+=s[i];
   for(int j=0;j<4;j++){
    int p=1<<(2*j),q=i/p%4;
    up[i][j]=i+(q==3?-3:1)*p;dn[i][j]=i+(q==0?3:-1)*p;
    U[i][j]=k%2?haar():Q{};
   }
  }
 }
 double a(int i){return .9+.2*s[i];}
 double face(int i,int d,int e){
  return (U[i][d]*U[up[i][d]][e]*U[up[i][e]][d].inv()*U[i][e].inv()).r;
 }
 double bond(int i,int d){
  int j=up[i][d];
  return -.45*a(i)*a(j)*U[i][d].r+.06*(s[i]!=s[j]);
 }
 double link(int i,int d){
  double w=bond(i,d);
  for(int e=0;e<4;e++)if(e!=d)w-=1.45*(face(i,d,e)+face(dn[i][e],d,e));
  return w;
 }
 double penalty(){return mode==1?.04*(N-128)*(N-128):0;}
 double site(int i){
  double w=penalty();
  for(int d=0;d<4;d++)w+=bond(i,d)+bond(dn[i][d],d);
  return w;
 }
 double flip(int i){
  double w=site(i);N+=1-2*s[i];s[i]^=1;return site(i)-w;
 }
 double total(bool transform=false){
  Q G[V];if(transform)for(auto &g:G)g=haar();
  double w=penalty();
  auto L=[&](int i,int d){return G[i]*U[i][d]*G[up[i][d]].inv();};
  for(int i=0;i<V;i++)for(int d=0;d<4;d++){
   int j=up[i][d];w+=-.45*a(i)*a(j)*(G[i].inv()*L(i,d)*G[j]).r+.06*(s[i]!=s[j]);
   for(int e=0;e<d;e++)w-=1.45*(L(i,d)*L(j,e)*L(up[i][e],d).inv()*L(i,e).inv()).r;
  }
  return w;
 }
 void check(){
  double old=total();assert(abs(total(true)-old)<1e-8);
  int i=rng()%V,d=rng()%4;Q q=U[i][d];double v=link(i,d);U[i][d]=haar();
  assert(abs(total()-old-link(i,d)+v)<1e-8);U[i][d]=q;
  int j=up[i][d];double x=flip(i);x+=flip(j);
  assert(abs(total()-old-x)<1e-8);flip(j);flip(i);
 }
 void sweep(){
  accepted=flips=0;
  for(int i=0;i<V;i++)for(int d=0;d<4;d++){
   Q trial=haar();trial.r=0;trial=trial.unit();
   trial={.8,.6*trial.x,.6*trial.y,.6*trial.z};
   Q q=U[i][d];double v=link(i,d);
   U[i][d]=(trial*q).unit();
   if(unif()>exp(v-link(i,d)))U[i][d]=q;else accepted++;
  }
  for(int l=0;l<V;l++){
   int i=rng()%V,j=rng()%V;
   if(mode==2&&s[i]==s[j])continue;
   double x=flip(i);if(mode==2)x+=flip(j);
   if(unif()>exp(-x)){if(mode==2)flip(j);flip(i);}else flips++;
  }
  assert(mode!=2||N==128);
 }
 void record(int k,int t){
  double P=0,H=0;int slice=0;
  for(int i=0;i<V;i++){
   if(i<64)slice+=s[i];
   for(int d=0;d<4;d++){
    H+=a(i)*a(up[i][d])*U[i][d].r;
    for(int e=0;e<d;e++)P+=face(i,d,e);
   }
  }
  cout<<mode<<" "<<k<<" "<<t<<" "<<N<<" "<<slice<<" "<<P/(6*V)<<" "<<H/(4*V)<<" "<<accepted<<" "<<flips<<"\n";
 }
};
int main(){
 cout<<setprecision(14);
 for(int b=0;b<3;b++)for(int k=0;k<4;k++){
  Sim sim(b,k);sim.check();
  for(int t=-400;t<1600;t++){
   sim.sweep();if(t==0||t==1599)sim.check();if(t>=0)sim.record(k,t);
  }
 }
}
