#include <array>
#include <cmath>
#include <algorithm>
#include <cassert>
using namespace std;
using Z=array<double,9>;
// logit of lost roll fraction, bath, q, v, log Einstein scale,
// integrated dilution, entropy, two Duhamel quadratures
constexpr double beta0=.408248290463863016, M=2.435e18,m=5e-12,C=M*M*m*m;
double sq(double x){return x*x;}
struct Problem{
 const double *knot,*tab,*kin;
 int n,ng,last;
 double B,gam,block,d;
 void bath(double b,double &F,double &T,double &Fp){
  if(b<knot[0]){F=Fp=0;T=.005*sqrt(sqrt(max(0.,b/knot[0])));return;}
  if(b<knot[last]||b>=knot[last+1])last=upper_bound(knot,knot+n,b)-knot-1;
  assert(last>=0&&last+1<n);
  double t=b-knot[last];auto p=tab+8*last;
  F=((p[0]*t+p[1])*t+p[2])*t+p[3];Fp=(3*p[0]*t+2*p[1])*t+p[2];
  T=((p[4]*t+p[5])*t+p[6])*t+p[7];
 }
 void moments(double l,double &K,double &D){
  if(l>=25){K=D=.5;return;}
  double t=(l+34)/59*(ng-1);
  int i=max(0,min(ng-2,int(t)));t-=i;
  auto p=kin+8*i;
  K=((p[0]*t+p[1])*t+p[2])*t+p[3];
  D=((p[4]*t+p[5])*t+p[6])*t+p[7];
 }
 void rhs(const Z&z,Z&out,double x,double *aux=nullptr){
  auto [l,b,q,v,N,L,S,W1,W2]=z;
  double rho=d/(1+exp(min(l,700.))), F,T,Fp,K,D;
  bath(b,F,T,Fp);moments(l,K,D);
  double a=exp(beta0*q+B*q*q/2),a4=sq(sq(a)),alpha=beta0+B*q;
  double R=expm1(2*beta0*q),pot=B==0?.75*R*R:.5*q*q,grad=B==0?3*beta0*(1+R)*R:q;
  double tot=a4*(rho+b)+pot+.5*sq(v),h=sqrt(tot/3),j=h+alpha*v;
  double scale=block>0?pow(max(0.,1-sq(T/block)),1.5):1.;
  // Negative input flag selects an equal-mean two-stage cascade.
  double rate=fabs(gam),u=2*rate*W1;
  double decay=2*a*rate*scale*D*(gam<0?2*u/(1+u):1.);
  double theta=rho*(4-6*K)+F;
  double acc=-grad-alpha*a4*theta-3*h*v;
  double diss=3*h*(v*v+a4*(2*rho*K+(4*b-F)/3));
  double jac=1+exp(-l);
  double dr=(6*j*K+decay);
  double heat=rho*decay;
  double bp=heat-j*(4*b-F);

  // Integrating factor relative to the unit-frequency vacuum oscillator.
  out={dr*jac,bp,v,acc,h,diss,pow(a*exp(N),3)*heat/max(T,1e-20),
       a,0.};
  if(aux){
    double phipp=B==0?(1+R)*(1+2*R):1;
    double nu2=phipp+(B+4*alpha*alpha)*a4*theta;
    double aJ=h+alpha*v;
    double ajacc=h*aJ-diss/(6*h)+B*v*v+alpha*acc;
    double vals[]={rho,T,F,K,D,theta,tot,h,alpha,nu2,aJ,ajacc,heat,Fp,bp,grad};
    copy(vals,vals+16,aux);
  }
 }
};
extern "C" int traceRun(const double*A,const double*weights,const double*knot,const double*tab,const double*kin,
 int n,int ng,double B,double gam,double block,double cap,double goal,double limit,double d,double *initial,double *out,double*log){
 Problem model{knot,tab,kin,n,ng,0,B,gam,block,d};
 Z z,w,k[12];
 copy(initial,initial+9,z.begin());
 double x=0,aux[16],nex=0,peak=0,prev=0,up=-1,down=-1,frac=-1,Sd=0,err=0,eta=0,initialEnergy=-1,
      exit=-1,ne=-1,prevf=0,dt=0,neg=0,minj=1e6,heat=0,minNu=1e6,peakTime=0,ceiling=0,x90=-1,x10=-1,etaLate=0;
 int count=0,steps=0,ndown=0;
 while(true){
   model.rhs(z,k[0],x,aux);
   auto [rho,T,F,K,D,theta,tot,h,alpha,nu2,j,acc,source,Fp,bp,grad]=aux;
   if(initialEnergy<0)initialEnergy=tot;
   if(T>peak){peak=T;peakTime=x;}
   err=max(err,abs(tot+z[5]-initialEnergy)/d);
   double freq=sqrt(max(1e-12,nu2));
   if(prevf>0&&nu2>0)eta=max(eta,abs(freq-prevf)/dt/(freq*prevf));
   if(prevf>0&&nu2>0&&x>.01)etaLate=max(etaLate,abs(freq-prevf)/dt/(freq*prevf));
   if(rho<=.9*d&&x90<0)x90=x;
   if(rho<=.1*d&&x10<0)x10=x;
   prevf=freq;minNu=min(minNu,nu2);minj=min(j,minj);
   if(nu2<0)neg+=dt;
   if(acc<0&&exit<0){exit=x;ne=z[4]+beta0*(z[2]-initial[2])+.5*B*(sq(z[2])-sq(initial[2]));}
   bool event=false;
   if(prev<170 && T>=170){up=x;event=true;}
   if(prev>=170 && T<170){down=x;frac=z[1]/(z[1]+rho);Sd=z[6];event=true;ndown++;}
   if((prev<.155&&T>=.155)||(prev>.155&&T<=.155))event=true;
   if(prev>0&&T<=goal&&prev>goal&&x>10.)event=true;
   prev=T;
   bool stop=(x>=limit||((x>10.)&&T<=goal&&peak>goal&&rho<1.e-16*z[1]));
   if((x>=nex||stop||event)&&count<2000){
    double *dest=log+count++*22;
    double vals[]={x,z[4],rho,z[1],T,z[2],z[3],h,j,alpha,nu2,theta,F,source,acc,z[6],z[7],z[8],tot,z[0],K,D};
    copy(vals,vals+22,dest);
    if(x>=nex)nex=x+max(.05,.018*x);
   }
   if(stop)break;
   dt=min({cap/sqrt(1+abs(nu2-1)),.12/(abs(k[0][0])*(z[0]<35)+.001),limit-x});
   if(source>0)dt=min(dt,.05*max(z[1],1.e-24)/source);
   if(block>0&&T>.8*block && rho>1e-5*z[1])dt=min(dt,.05*max(1e-8,z[1]/rho)/(1+gam));
   if(!(dt>0.)||!isfinite(tot)||++steps>22000000)return -1;
   for(int i=1;i<=12;i++){
     w=z;double dx=0;
     for(int a=0;a<i;a++){
       double f=dt*(i==12?weights[a]:A[12*i+a]);dx+=f;
       if(f!=0)for(int l=0;l<9;l++)w[l]+=f*k[a][l];
     }
     if(i<12)model.rhs(w,k[i],x+dx);
   }
   z=w;x+=dt;heat+=dt*source;
   ceiling=max(ceiling,abs(z[2]));
 }
 double r[]={x,peak,peakTime,up,down,double(ndown),frac,Sd,err,eta,minNu,neg,minj,exit,ne,double(steps),ceiling,heat};
 copy(r,r+18,out);copy(z.begin(),z.end(),out+18);copy(aux,aux+16,out+27);
 out[43]=x90;out[44]=x10;out[45]=etaLate;return count;
}
