// c++17, GeV. Post-pivot radial field and linear vacuum fluctuations.
#include <cmath>
#include <cassert>
#include <vector>
#include <iostream>
#include <cstdio>
#include <algorithm>
using namespace std;
using L=long double;
const L pi=acosl(-1),M=2.435e18L,f=sqrtl(M*.938272L),G=1555850,
 W=G*G/f,m=sqrtl(32)*W,h0=f/(sqrtl(3)*M),gamma0=m*m*m/(32*pi*f*f*W);
L drag;
struct State{
 L lE,N,t,R;
 State operator+(State a)const{return {lE+a.lE,N+a.N,t+a.t,R+a.R};}
 State operator*(L s)const{return {lE*s,N*s,t*s,R*s};}
};
struct Phase{
 L E,h,s,c,x,v,d,fr,frdot;
 Phase(L p,State y){
  E=expl(y.lE);h=h0*sqrtl(E+y.R);s=sinl(p);c=cosl(p);
  L u=cosl(p/2);
  x=sqrtl(sqrtl(-expm1l(y.lE/2)+2*sqrtl(E)*u*u));
  v=-sqrtl(2*E)*s;fr=3*h+drag;
  frdot=-3*h0*h0*(3*E*s*s+2*y.R);
  d=1/(4*sqrtl(2)*x*x*x-fr*s*c);
  assert(d>0);
 }
 State rate(State y)const{return State{-2*fr*s*s,h,1,2*drag*E*s*s-4*h*y.R}*d;}
};
State advance(L p,State y,L dp){
 auto rate=[](L p,State y){return Phase(p,y).rate(y);};
 State a=rate(p,y),b=rate(p+dp/2,y+a*(dp/2)),c=rate(p+dp/2,y+b*(dp/2)),d=rate(p+dp,y+c*dp);
 return y+(a+b*2+c*2+d)*(dp/6);
}
struct Vec{
 double u,v,w,z; // two real mode columns
 void step(double dt,double wt){
  double q=sqrt(abs(wt/dt)),s=q*dt,a=wt>=0?cos(s):cosh(s),
    b=q==0?dt:(wt>=0?sin(s):sinh(s))/q,c=-wt/dt*b;
  double r=u,l=w;
  u=a*u+b*v;v=c*r+a*v;w=a*w+b*z;z=c*l+a*z;
 }
 double amp()const{return u*u+w*w;}
 double vel(double g)const{return (v-g*u)*(v-g*u)+(z-g*w)*(z-g*w);}
};
struct Mode{double k;Vec val[3];};
void run(int n,L cap,L damp,L x0){
 drag=damp*gamma0;
 L x4=powl(x0,4),lE=-(3*h0+drag)*2*x0*x0*x0/3;
 L p=-pi+2*asinl(sqrtl((x4+expm1l(lE/2))/(2*expl(lE/2))));
 State y{lE,0,0,0};Phase start(p,y);
 vector<Mode> modes;
 double dk=log(4/.003)/n;
 for(int i=0;i<=n;i++){
  double k=.003*exp(i*dk);
  Vec b={1,0,0,-k};modes.push_back({k,{b,b,b}});
 }
 Vec zero={1,double(start.v/start.x+start.fr/2),0,0};
 printf("run n=%d cap=%.7Lg drag0=%.5Lg x0=%.5Lg\n",n,cap,damp,x0);
 printf("j tau N x 1-E R rmsA/x rmsR/x angleEnergy controlRms zeroRelativeError peakK_A peakK_R\n");
 const L gc=sqrtl(3)/6,g[2]={.5L-gc,.5L+gc},a=.25L-gc,b=.25L+gc;
 for(int j=-1;j<=40;j++){
  L target=j*pi/2;
  while(p<target){
   Phase ph(p,y);
   L dp=min(target-p,cap/(ph.x*ph.d));
   double dt[2],A[2],B[2][3];
   for(int i=0;i<2;i++){
    State q=advance(p,y,g[i]*dp);Phase w(p+g[i]*dp,q);
    double x2=w.x*w.x,co=-w.fr*w.fr/4-w.frdot/2;
    dt[i]=dp*w.d;A[i]=dt[i]*exp(-2*q.N);
    B[i][0]=dt[i]*(co-8*x2*(1-x2*x2));
    B[i][1]=dt[i]*(co-8*x2*(3-7*x2*x2));
    B[i][2]=0;
   }
   for(int i=0;i<2;i++){
    double s=i==0?b:a,t=i==0?a:b,h=s*dt[0]+t*dt[1],r=s*A[0]+t*A[1];
    assert(h>0);
    zero.step(h,s*B[0][0]+t*B[1][0]);
    for(auto &q:modes){
     for(int l=0;l<3;l++)q.val[l].step(h,r*q.k*q.k+s*B[0][l]+t*B[1][l]);
    }
   }
   y=advance(p,y,dp);p+=dp;
  }
  Phase u(p,y);
  double scale=exp(-3*y.N-drag*y.t),tot[3]={},energy=0,peak[3]={},kh[3]={};
  for(auto &q:modes){
   double k=q.k;
   double w=dk*k*k*W*W/(4*pi*pi*f*f)*scale;
   if(&q==&modes.front()||&q==&modes.back())w/=2;
   for(int l=0;l<3;l++){
    double r=q.val[l].amp()*w;
    if(r>peak[l]){peak[l]=r;kh[l]=k;}
    tot[l]+=r;
   }
   energy+=w*.5*(q.val[0].vel(u.fr/2+u.v/u.x)+k*k*exp(-2*y.N)*q.val[0].amp());
  }
  double z=zero.u*sqrt(scale)*start.x/u.x-1;
  printf("%d %.11Lg %.7Lg %.9Lg %.7Lg %.7Lg %.8g %.8g %.8g %.8g %.5g %.7g %.7g\n",
   j,y.t,y.N,u.x,1-u.E,y.R,double(sqrt(tot[0])/u.x),double(sqrt(tot[1])/u.x),energy,sqrt(tot[2]),z,kh[0],kh[1]);
  if(sqrt(tot[1])/u.x>.1 || sqrt(tot[0])/u.x>.1){printf("linear flag %d\n",j);break;}
 }
}
int main(){
 printf("f W m H Gamma0 %.11Lg %.11Lg %.11Lg %.11Lg %.11Lg\n",f,W,m,W*h0,W*gamma0);
 run(300,.01,0,1e-4);
 run(600,.005,0,1e-4);
 run(1200,.0025,0,1e-4);
 run(600,.005,0,5e-5);
 for(L p:{1,100,10000,100000,1000000})run(600,.005,p,1e-4);
}
