// Finite-band transverse Gaussian state, Jordan proper time in units of m^-1.
#include <cmath>
#include <vector>
#include <array>
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <string>
using namespace std;
constexpr double m=5e-12,M=2.435e18,A=1500.*1500*1500*1500,C=3*M*M*m*m,
 u2=A/C,pi=3.14159265358979323846;
double sq(double x){return x*x;}
struct State{
 double q,l,Y,V,N,b,tau,D,L; // tau = integral exp(46-N) dx, L = integrated redshift loss
 State add(double s,const State &v) const {
 return {q+s*v.q,l+s*v.l,Y+s*v.Y,V+s*v.V,N+s*v.N,b+s*v.b,tau+s*v.tau,D+s*v.D,L+s*v.L};}
 double U()const{return u2*sq(1-q*q);}
 double K()const{return 2*l*l/3;}
 double H()const{return (sqrt(V*V+(1+Y)*(4*(U()+K()+b)+Y*Y))-V)/(2*(1+Y));}
 State flow()const{
  double h=H();return {l,3*u2*q*(1-q*q)-3*h*l,V,4*U()-2*K()-Y-3*h*V,h,-4*h*b,exp(46-N),abs(l),h*(6*K()+4*b)};
 }
 void step(double dt){
 tau=0;
 auto a=flow(),d=add(dt/2,a).flow(),e=add(dt/2,d).flow(),g=add(dt,e).flow();
 *this=add(dt/6,a).add(dt/3,d).add(dt/3,e).add(dt/6,g);
 }
};
struct Mode{
 double a=1,b=0,c=0,d=-1; // z=a+ib, P=c+id
 void rotate(double co,double si){
  double aa=a,bb=b;
  a=co*a+si*c; b=co*b+si*d; c=co*c-si*aa; d=co*d-si*bb;
 }
 double n()const{return (sq(a+d)+sq(b-c))*.25;}
 double w()const{return a*c+b*d;}
 double Z()const{return a*a+b*b;}
 void kick(double v){c+=v*a;d+=v*b;}
};
struct Pair{double p,weight;Mode h[2];};
struct Band{
 vector<Pair> a;
 double cutoff=1e100; int active=0;
 double W=0,Z=0,plus=0,minus=0,workerr=0,totalwork=0,returned=0;
 Band(int n,double low,double high){
 double dl=log(high/low)/n;
 for(int i=0;i<n;++i){
 double p=low*exp((i+.5)*dl);
 a.push_back({p,pow(p*m,4)*dl/(C*2*pi*pi),{}});
 }}
 void rotate(double tau){
 for(int i=0;i<active;++i){auto &k=a[i];
 double co=cos(k.p*tau),si=sin(k.p*tau);
 for(auto &h:k.h)h.rotate(co,si);
 }}
 void read(State &s){
 double R=exp(4*(46-s.N)); W=Z=plus=minus=0;
 for(int i=0;i<active;++i){auto &k=a[i];
 auto &x=k.h[0],&y=k.h[1];
 W+=k.weight*(x.w()-y.w());Z+=k.weight*(x.Z()+y.Z());
 plus+=k.weight*x.n();minus+=k.weight*y.n();
 }
 W*=R;Z*=R;plus*=R;minus*=R;s.b=plus+minus;
 }
 void kick(State &s,double dt,double inv,bool passive){
 double v=s.l,old=s.K()+s.b,bb=s.b;
 double theta=dt*inv*sqrt(1.5*Z);
 double sinc=theta==0?1.:sin(theta)/theta;
 double cosc=.5*sq(theta==0?1.:sin(.5*theta)/(.5*theta));
 double kick=2*dt*inv*v;
 if(!passive){
 kick=2*dt*inv*(v*sinc-.75*inv*dt*W*cosc);
 s.l=v*cos(theta)-.75*dt*inv*W*sinc;
 }
 for(int i=0;i<active;++i){auto &k=a[i];k.h[0].kick(kick);k.h[1].kick(-kick);}
 read(s);workerr=max(workerr,abs(s.K()+s.b-old)/u2);
 if(s.b>bb)totalwork+=s.b-bb;else returned+=bb-s.b;
 }
};
double temp(double b){return pow(b*C*30/(106.75*pi*pi),.25);}
int main(int argc,char **argv){
 assert(argc==10 || argc==11);string name=argv[1];double r=atof(argv[2]);int n=atoi(argv[3]);
 double step=atof(argv[4]),top=atof(argv[5]),seed=atof(argv[6]),end=atof(argv[7]);
 int passive=atoi(argv[8]);double lo=atof(argv[9]);
 double inv=r==0?0:1/r;
 State s={1.e-16,1.e-16*sqrt(u2)*(sqrt(21.)-3)/2,4*u2,0,0,0,0,0,0};
 double x=0;
 while(s.q<seed){double d=min(.02,step);if(s.add(d,s.flow()).q>seed*.998){
 double a=0,b=d;
 for(int i=0;i<50;++i){State tmp=s;tmp.step((a+b)/2);if(tmp.q<seed)a=(a+b)/2;else b=(a+b)/2;}
 if(b<d){s.step(b);x+=b;break;}}
 s.step(d);x+=d;assert(x<450);}
 assert(abs(s.q-seed)<1e-10);
 Band band(n,lo,top);band.cutoff=argc==11?atof(argv[10]):1e100;band.active=n;band.read(s);
 FILE *f=fopen((name+".csv").c_str(),"w");assert(f);
 fprintf(f,"x,N,q,l,Y,V,h,field_A,vector_A,positive_A,negative_A,trace_A,Teq,work_A,return_A,absdq,balance\n");
 double initial=s.U()+s.K()+s.b+s.L,peak=0,xpeak=0,maxfrac=0,lastfrac=-1,bestfrac=-1,exit=-1,nexit=-1,first=-1,prev=0,check=0,maxerr=0,x0=x,N0=s.N;
 int cool=0;long count=0;
 auto record=[&](){
 double e=s.U()+s.K(),er=(s.b+e+s.L-initial)/u2;
 fprintf(f,"%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g,%.11g\n",x,s.N,s.q,s.l,s.Y,s.V,s.H(),e/u2,s.b/u2,band.plus/u2,band.minus/u2,(4*s.U()-2*s.K())/u2,temp(s.b),band.totalwork/u2,band.returned/u2,s.D,er);
 };
 record();double next=ceil(x*4)*.25;
 while(x<end-1e-8){
 if(argc==11){
  double K=band.cutoff*exp(s.N-46);
  int prevact=band.active;
  band.active=upper_bound(band.a.begin(),band.a.end(),K,[](double k,const Pair &z){return k<z.p;})-band.a.begin();
  if(prevact!=band.active)band.read(s);
 }
 double dt=min({step,step*15/min(band.cutoff,top*exp(46-s.N)),end-x});
 // Strang composition. The free rotations commute with redshift in conformal variables.
 band.kick(s,dt*.5,inv,passive);
 s.step(dt);band.rotate(s.tau);band.read(s);
 band.kick(s,dt*.5,inv,passive);
 x+=dt;++count;
 double E=s.b+s.U()+s.K(),h=s.H(),T=temp(s.b);
 assert(isfinite(h)&&s.Y>-.99&&s.b>=0);
 if(exit<0 && s.Y/2<h*h){exit=x;nexit=s.N;}
 if(s.b>peak){peak=s.b;xpeak=x;}
 if(first<0 && s.b>u2*1e-4)first=x;
 maxfrac=max(maxfrac,s.b/E);
 if(prev>170 && T<=170){lastfrac=s.b/E;bestfrac=max(bestfrac,lastfrac);++cool;}
 prev=T;maxerr=max(maxerr,abs((E+s.L-initial)/u2));
 if(x>=next){record();next+=.25;}
 if(passive&&s.b>u2*.01)break;
 if(s.q<=1. && exit<0)check=max(check,2*s.D);
 }
 record();fclose(f);
 f=fopen((name+".spec").c_str(),"w");assert(f);
 fprintf(f,"k_over_m_a46,nplus,nminus\n");
 for(auto &k:band.a)fprintf(f,"%.11g,%.11g,%.11g\n",k.p,k.h[0].n(),k.h[1].n());
 fclose(f);
 printf("%s %.9g %d %.6g %.6g %.6g %.6g %.8g %.8g %.8g %.8g %.8g %.8g %.10g %.8g %.8g %d %.8g %.8g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %ld\n",name.c_str(),r,n,step,lo,top,seed,x0,N0,exit,nexit,first,xpeak,peak/u2,temp(peak),maxfrac,cool,bestfrac,lastfrac,x,s.b/u2,(s.U()+s.K())/u2,band.totalwork/u2,band.returned/u2,s.D,maxerr,band.workerr,count);
}
