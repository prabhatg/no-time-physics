#include <array>
#include <algorithm>
#include <cmath>
#include <cstdio>
using namespace std;
constexpr double pi=3.14159265358979323846,m=5e-12,G=1500.,g=.3,M=2.435e18,
 G2=G*G,u2=(G2/m/M)*(G2/m/M)/3, den=sqrt(2.)*m*G2/g;
using Z=array<double,15>;
// ln q,l,Y,V,N,e,b,n,P,(U^2-P^2),Q,L,visible-comoving proxy,birth work,integrated pump
double sq(double a){return a*a;}
struct Model{
 double r,k,mass,lambda,suppress;
 void flow(const Z& z,Z& d,double *c=nullptr)const{
  auto [a,l,Y,V,N,e,b,n,P,w,Q,L,Ht,cost,pump]=z;
  double q=exp(a),K=2*l*l/(3*u2),pot=sq(1-q*q),rad=(e*e+b*b)/2;
  double U=sqrt(P*P+max(0.,w)),v=U>0?P/U:0, tr=U*(1-v*v);
  double rho=K+pot+rad+U+Q;
  double h=(sqrt(V*V+(1+Y)*(4*u2*rho+Y*Y))-V)/(2*(1+Y));
  double p=k*exp(46-N),mu=2*l/r;
  double E=abs(e)*G2/sqrt(2.),B=abs(b)*G2/sqrt(2.),S=0;
  if(E>0 && mass>0){
    double exponent=pi*sq(mass)/(g*E),zeta=pi*B/E;
    if(exponent+zeta<350){
     double f=zeta<1.e-6?1.-zeta*zeta/6:zeta/sinh(zeta);
     S=4*sq(g*E)/(8*pi*pi*pi)*f*exp(-exponent)/(m*den)*suppress;
    }
  }
  double ep=mass*den/(G2*G2),coef=sq(lambda)+.04;
  double invenergy=U>0&&n>0?min(1./max(mass,1.),n*den/(G2*G2*U)):0;
  double gamma=max(0.,n)*den/m*coef*sq(invenergy)/(64*pi);
  double work=mu*e*b;
  d={l/q,3*u2*q*(1-q*q)-3*h*l-1.5*u2*e*b/r,V,u2*(4*pot-2*K+tr)-Y-3*h*V,h,
     (mu-p)*b-2*h*e-n*v-(S>0?ep*S/e:0),p*e-2*h*b,
     S-(3*h+gamma)*n,n*e-(4*h+gamma)*P,2*ep*S*U-(6*h+2*gamma)*w,
     gamma*U-4*h*Q,h*(6*K+4*(rad+Q)+4*U-tr),gamma*U*sq(lambda)/coef,ep*S,work};
  if(c){
   double zz[]={h,rho,rad,U,tr,S,v,gamma,rho+L,work,p,mu};
   copy(zz,zz+12,c);
  }
 }
};
extern "C" int solve(double r,double k,double mass,double lambda,double sup,double seed,
 double tol,double stop,const double*A,const double*B,const double*err,double*out,double*path){
 Model model{r,k,mass,lambda,sup};
 Z z={log(1.e-16),sqrt(u2)*1.e-16*(sqrt(21.)-3)/2,4*u2,0,0};
 long double t=0;double dt=.05,next=400,init=1,exit=-1,peak=0,maxN=0,maxU=0,maxQ=0,maxHot=0,maxErr=0,arrival=-1,birth=-1,maxP=0;
 double f=sq(lambda)/(sq(lambda)+.04);
 // Absolute thresholds scaled by tol.
 Z floor={1.,1e-8,1e-8,1e-8,1.,1e-31,1e-31,1e-14,1e-19,1e-36,1e-40,1e-12,1e-40,1e-30,1e-12};
 bool on=false;
 int count=0,row=0,rejects=0;
 while(t<stop && ++count<2000000){
  Z d[13],tmp;
  double c[12];model.flow(z,d[0],c);
  if(!on && z[0]>=log(.1)-1e-13){
    z[5]=seed*1e-27;z[6]=1e-27;on=true;model.flow(z,d[0],c);init=c[8];dt=min(dt,.001);
  }
  if(!on)dt=min(dt,(log(.1)-z[0])/d[0][0]);
  dt=min({dt,double(stop-t),on?.045:.25});
  if(!(dt>1e-22))return -1;
  for(int i=1;i<=12;i++){
   tmp=z;
   for(int j=0;j<i;j++){
    double h=dt*(i==12?B[j]:A[12*i+j]);
    if(h!=0)for(int a=0;a<15;a++)tmp[a]+=h*d[j][a];
   }
   model.flow(tmp,d[i]);
  }
  double e=0;
  for(int a=0;a<15;a++){
    double q=0;
    for(int j=0;j<13;j++)q+=err[j]*d[j][a];
    e=max(e,abs(q)*dt/(floor[a]+max(abs(z[a]),abs(tmp[a])))/tol);
  }
  if(!isfinite(tmp[0]+tmp[5]+tmp[7]+tmp[9]+tmp[12])||tmp[9]<-1e-36*tol||tmp[7]<-1e-14*tol)e=1e8;
  if(e<=1){
    z=tmp;t+=dt;
    model.flow(z,tmp,c);
    if(z[2]/2<c[0]*c[0]&&exit<0)exit=t;
    if(c[2]+c[3]+z[10]>.005793980426&&arrival<0)arrival=t;
    if(z[7]>.01&&birth<0)birth=t;
    maxErr=max(maxErr,abs(c[8]-init));
    peak=max(peak,c[2]);maxN=max(maxN,z[7]);maxU=max(maxU,c[3]);maxQ=max(maxQ,z[10]*f);
    maxHot=max(maxHot,c[2]+c[3]+z[10]);maxP=max(maxP,abs(z[5]));
    if(z[7]*den>=1)break;
    if(t>=next&&row<1000){
      double *dst=path+row++*14;
      double vals[]={double(t),z[4],exp(z[0]),z[1],z[2],z[3],z[5],z[6],z[7],z[8],c[3],z[10]*f,c[0],c[5]};
      copy(vals,vals+14,dst);next+=.25;
    }
  }else rejects++;
  dt*=clamp(.86*pow(max(e,1e-24),-1./6),.15,3.);
 }
 double vals[]={double(t),(double)count,(double)rejects,exit,birth,arrival,peak,maxN,maxN*den,maxU,maxQ,maxHot,z[12],z[13],z[14],maxErr,z[2],z[3],maxP};
 copy(vals,vals+19,out);
 return count>=2000000?-2:row;
}
