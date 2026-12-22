// Integrate in natural logarithms. GeV, non-GUT hypercharge. No observed top mass.
#include <cmath>
#include <algorithm>
#include <cassert>
using namespace std;
constexpr double pi=3.14159265358979323846, h=1/(16*pi*pi), By=41./6, v=246.22, ref=173.;
struct P {
  double x,y;
  P operator+(P p)const{return {x+p.x,y+p.y};}
  P operator*(double s)const{return {x*s,y*s};}
};
template<class Function> P rk(P state,double start,double stop,int n,Function f){
  const double step=(stop-start)/n;
  for(int i=0;i<n;i++){
    double t=start+i*step;
    P a=f(t,state),b=f(t+step/2,state+a*(step/2)),c=f(t+step/2,state+b*(step/2)),d=f(t+step,state+c*step);
    state=state+(a+(b+c)*2+d)*(step/6);
  }
  return state;
}
// a=alpha_s/(4 pi); gamma=-d log m / d log mu^2. RunDec conventions.
P qcd(P p,double mu,double end,int nf,int n){
  const double b0=11-2.*nf/3,b1=102-38.*nf/3,b2=2857./2-5033.*nf/18+325.*nf*nf/54;
  const double g1=202./3-20.*nf/9,g2=1249-(2216./27+160.*1.202056903159594/3)*nf-140.*nf*nf/81;
  return rk(p,0,2*log(end/mu),n,[=](double,P z){
    double a=z.x;return P{-a*a*(b0+a*(b1+a*b2)),-a*(4+a*(g1+a*g2))};});
}
// Exact one-loop QCD path below crossover, or implicit two-loop pure QCD control.
double inv3(double initial,double logk,bool extra){
  double r=initial+14*h*logk;
  if(!extra)return r;
  const double e=26*h/7,base=r;
  for(int j=0;j<9;j++)r=base+e*log((r+e)/(initial+e));
  return r;
}
// z=(gY, g2, alpha5, mb, log10 crossover, delta ln g3, delta ln yb,
// delta ln top matching mass, GeV pole remainder, delta ln theory, f_t-f_b).
extern "C" void run(double* z,double* out,int n,int fine,int extra){
 for(int i=0;i<n;i++,z+=11,out+=16){
   const double gy=z[0],g2=z[1],as=z[2],mb=z[3],L=z[4]*log(10.)-log(ref),split=z[10];
   auto b0=qcd({as/(4*pi),0},91.1876,mb,5,64*fine);
   auto b1=qcd({b0.x,log(mb)},mb,ref,5,80*fine);
   double bobs=sqrt(2.)/v*exp(b1.y+z[6]),g3=4*pi*sqrt(b1.x)*exp(z[5]);
   double X=1/(1/(gy*gy)-2*h*By*L), fg=By*h*X, D=split/h;
   double ic2=1/(g2*g2)+19./3*h*L,ic3=inv3(1/(g3*g3),L,extra);
   double T=0,B=1.3e-5,F=0;
   P cross{},low{};
   int it;
   // Shoot in B, the square distance from the quark branch boundary.
   for(it=0;it<9;it++){
    T=B+(X+D)/3; F=6*B+X/12+D/2;
    assert(T>0 && B>0 && fg>0);
    auto slope=[&](P l,double x,double u,double w,bool uv){
      double t=exp(2*l.x),b=exp(2*l.y),g=2.25*u+8*w;
      if(extra && !uv)g+=108*h*w*w;
      return P{h*(4.5*t+1.5*b-17*x/12-g-(uv?F+D:0)),
               h*(4.5*b+1.5*t-5*x/12-g-(uv?F:0))};};
    // s=log(1+log(k/kc)/20) resolves UV tail and crossover.
    cross=rk({.5*log(T),.5*log(B)},log(1+(fine==1?1400.:1800.)/20),0,160*fine,
      [&](double s,P l){
       double m=20*exp(s),e=exp(-2*fg*(m-20));
       return slope(l,X,e/(ic2+19./6*h/fg*(1-e)),e/(ic3+7*h/fg*(1-e)),true)*m;});
    low=rk(cross,L,0,100*fine,[&](double t,P l){
       return slope(l,1/(1/(gy*gy)-2*h*By*t),1/(1/(g2*g2)+19./3*h*t),
                    1/inv3(1/(g3*g3),t,extra),false);});
    double err=log(bobs)-low.y;
    if(abs(err)<1e-10)break;
    B*=exp(2*err);
   }
   assert(it<9);
   double mass=exp(low.x+z[7])*v/sqrt(2.),mt=mass;
   P end{};
   for(int j=0;j<16;j++){
     end=qcd({g3*g3*h,log(mass)},ref,mt,6,8*fine);
     mt=exp(end.y);
   }
   double a=4*end.x;
   // MSbar at itself to pole. Five lighter flavors massless.
   double r1=4./3*a,r2=(13.4434-1.04137*5)*a*a,r3=(190.595-26.655*5+.65269*25)*a*a*a;
   double pole=mt*(1+r1+r2+r3)+z[8];
   double row[16]={pole*exp(z[9]),pole,mt,exp(low.x),exp(low.y),fg,h*F,g3,B,T,
                   exp(cross.x),exp(cross.y),it+1.,mt*r1,mt*r2,mt*r3};
   copy(row,row+16,out);
 }
}
