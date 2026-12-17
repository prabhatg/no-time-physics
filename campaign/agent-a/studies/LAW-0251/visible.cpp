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

struct Cell{double k,a,b,c,d;};
vector<Cell> table;
double tr(double Q){
 if(Q<table.front().k)return 0;
 auto t=upper_bound(table.begin(),table.end(),Q,[](double x,const Cell &c){return x<c.k;})-1;
 double z=Q-t->k;
 return ((t->a*z+t->b)*z+t->c)*z+t->d;
}
struct State{
 double heat=0;
 double q,l,Y,V,N,b,tau,D,L; // tau = integral exp(46-N) dx, L = integrated redshift loss
 State add(double s,const State &v) const {
 return {heat+s*v.heat,q+s*v.q,l+s*v.l,Y+s*v.Y,V+s*v.V,N+s*v.N,b+s*v.b,tau+s*v.tau,D+s*v.D,L+s*v.L};}
 double U()const{return u2*sq(1-q*q);}
 double K()const{return 2*l*l/3;}
 double H()const{return (sqrt(V*V+(1+Y)*(4*(U()+K()+b)+Y*Y))-V)/(2*(1+Y));}
 State flow()const{
  double h=H();double F=tr(heat);return {h*(F-4*heat),l,3*u2*q*(1-q*q)-3*h*l,V,4*U()-2*K()+F-Y-3*h*V,h,h*(F-4*b),exp(46-N),abs(l),h*(6*K()+4*b-F)};
 }
 void step(double dt){
 tau=0;
 auto a=flow(),d=add(dt/2,a).flow(),e=add(dt/2,d).flow(),g=add(dt,e).flow();
 *this=add(dt/6,a).add(dt/3,d).add(dt/3,e).add(dt/6,g);
 }
};
struct Curr{
 double a,b,c,d;
 Curr(double t,double o,double n){
  double h=.5*n,s=h*h-o*o,r=sqrt(abs(s)),x=t*r;
  double C,S;
  if(x<1e-6){C=exp(-t*h)*(1+s*t*t/2);S=exp(-t*h)*t*(1+s*t*t/6);}
  else if(s>0){double v=exp(-t*o*o/(h+r)),w=exp(-t*(h+r));C=(v+w)/2;S=(v-w)/(2*r);}
  else {C=exp(-t*h)*cos(x);S=exp(-t*h)*sin(x)/r;}
  a=C+h*S;b=-o*S;c=-b;d=C-h*S;
 }
 double apply(double &p,double &j)const{
   double e=p*p+j*j,q=a*p+b*j;
   j=c*p+d*j;p=q;return (e-p*p-j*j)/2;
 }
};
struct Hel{ double z[2]={1,0},v[2]={0,-1},j[2]={0,0};
 void rotate(double c,double d){
  for(int i=0;i<2;i++){double u=c*z[i]+d*v[i];v[i]=c*v[i]-d*z[i];z[i]=u;}
 }
};
struct Pair{ double p,w;Hel h[2];};
struct Bath{
 vector<Pair> modes;
 double E,B,J,W,Q=0,raw=0,err=0;
 Bath(int n,double top){
 double l=log(top/.003)/n;
 for(int i=0;i<n;i++){
 double p=.003*exp(l*(i+.5));
 modes.push_back({p,pow(p*m,4)*l/(C*2*pi*pi),{}});
 }}
 void read(State &s){
 double r=exp(4*(46-s.N));
 E=B=J=W=0;
 for(auto &k:modes){
 double e=0,b=0,j=0,w=0;
 for(int a=0;a<2;a++)for(int d=0;d<2;d++){
 auto &y=k.h[a];e+=sq(y.v[d]);b+=sq(y.z[d]);j+=sq(y.j[d]);w+=(a?-1:1)*y.v[d]*y.z[d];
 }
 E+=k.w*e;B+=k.w*b;J+=k.w*j;W+=k.w*w;}
 E*=r/2;B*=r/2;J*=r/2;W*=r;
 s.heat=Q;s.b=E+B+J+Q;
 }
 void damp(State &s,const Curr &c,bool heat){
 double loss=0;
 for(auto &k:modes)for(auto &h:k.h)for(int d=0;d<2;d++)loss+=k.w*c.apply(h.v[d],h.j[d]);
 if(heat)Q+=loss*exp(4*(46-s.N));
 read(s);
 }
 void kick(State &s,double dt,double a){
 double v=s.l,old=s.K()+s.b;
 // W here is half the total signed coefficient of l/r in b'.
 double theta=dt*a*sqrt(6*B);
 double sinc=theta==0?1.:sin(theta)/theta;
 double cosc=.5*sq(theta==0?1.:sin(.5*theta)/(.5*theta));
 double kick=2*dt*a*(v*sinc-1.5*a*dt*W*cosc);
 s.l=v*cos(theta)-1.5*dt*a*W*sinc;
 for(auto &k:modes)for(int d=0;d<2;d++){
 k.h[0].v[d]+=kick*k.h[0].z[d];
 k.h[1].v[d]-=kick*k.h[1].z[d];}
 read(s);
 err=max(err,abs(s.K()+s.b-old)/u2);
 }
 void propagate(State &s,double dt){

 s.step(dt);Q=s.heat;
 for(auto &k:modes){double x=k.p*s.tau,c=cos(x),d=sin(x);for(auto &h:k.h)h.rotate(c,d);}
 read(s);
 }
};
int main(int argc,char**argv){
 assert(argc==10);
 FILE *f=fopen(argv[9],"r"); Cell cell;
 while(fscanf(f,"%lf%lf%lf%lf%lf",&cell.k,&cell.a,&cell.b,&cell.c,&cell.d)==5)table.push_back(cell);
 fclose(f);assert(table.size()>50000);
 double r=atof(argv[1]),o=atof(argv[2]),nu=atof(argv[3]),top=atof(argv[4]),seed=atof(argv[5]),end=atof(argv[6]);
 int n=atoi(argv[7]);double step=atof(argv[8]);
 double a=r==0?0:1/r;
 State s={0,1.e-16,1.e-16*sqrt(u2)*(sqrt(21.)-3)/2,4*u2,0,0,0,0,0,0};
 double x=0;
 while(s.q<seed){double d=min(.02,step);if(s.add(d,s.flow()).q>seed*.998){
 double left=0,right=d;
 for(int i=0;i<50;i++){State b=s;b.step((left+right)/2);if(b.q<seed)left=(left+right)/2;else right=(left+right)/2;}
 if(right<d){s.step(right);x+=right;break;}}
 s.step(d);x+=d;assert(x<450);}
 assert(abs(s.q-seed)<1e-10);
 Bath bath(n,top);bath.read(s);
 double initial=s.b+s.U()+s.K()+s.L,first=s.b/u2,kmax=top*exp(46-s.N);
 double peak=0,ph=0,pc=0,tpeak=0,exit=-1,nexit=-1,err=0,next=x,wt=0,rt=0,maxq=0,prms=0,work=0,ct=0;
 double D=pow(170.,4)*106.75*pi*pi/(30*A),prev=0,best=0;
 int down=0;
 printf("x,N,q,l,Y,V,h,roll_A,E_A,B_A,current_A,heat_A,mixed_A,self_rms_A,trace_A,wave_proxy_A,work_A,return_A\n");
 auto logstate=[&](){
  double p=s.Y-(4*s.U()-2*s.K());
  printf("%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g\n",x,s.N,s.q,s.l,s.Y,s.V,s.H(),(s.K()+s.U())/u2,bath.E/u2,bath.B/u2,bath.J/u2,bath.Q/u2,bath.W/u2,sqrt(bath.E*bath.B/3)/u2,(4*s.U()-2*s.K())/u2,(sq(p)+sq(s.V))/(4*u2),wt/u2,rt/u2);};
 logstate();next+=.25;
 while(x<end-1e-9){
 double dt=min({step,step*15/max(o,top*exp(46-s.N)),end-x});
 Curr c(dt*.5,o,nu);
 auto kick=[&](){
 double before=s.b;
 bath.kick(s,dt*.5,a);
 wt+=max(0.,s.b-before);rt+=max(0.,before-s.b);
 };
 if(o)bath.damp(s,c,nu>0);
 kick();bath.propagate(s,dt);kick();
 if(o)bath.damp(s,c,nu>0);
 x+=dt;double h=s.H();
 assert(isfinite(h)&&s.Y>-.99 && bath.Q>=-1e-15);
 if(exit<0&&s.Y/2<h*h){exit=x;nexit=s.N;}
 if(s.b>peak){peak=s.b;tpeak=x;}
 ph=max(ph,bath.Q);pc=max(pc,bath.J);
 prms=max(prms,sqrt(bath.E*bath.B/3));
 work=max(work,abs(bath.W));
 ct=max(ct,abs(2*a*s.l));
 if(prev>D && bath.Q/u2<=D){++down;best=max(best,bath.Q/(s.U()+s.K()+s.b));}
 prev=bath.Q/u2;
 maxq=max(maxq,bath.Q/(s.U()+s.K()+s.b));
 err=max(err,abs((s.U()+s.K()+s.b+s.L-initial)/u2));
 if(x>=next){logstate();next+=.25;}
 }
 logstate();
 fprintf(stderr,"%.9g %.9g %.9g %.9g %.9g %.9g %.11g %.11g %.11g %.11g %.9g %.9g %.9g %d %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g\n",first,kmax,exit,nexit,tpeak,ct,peak/u2,pc/u2,ph/u2,170*pow(ph/(D*u2),.25),maxq,prms/u2,work/u2,down,best,s.b/u2,bath.Q/u2,(s.K()+s.U())/u2,wt/u2,rt/u2,err,bath.err,s.Y,s.V);
}
