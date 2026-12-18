#include <cmath>
#include <iostream>
#include <algorithm>
#include <iomanip>
using namespace std;
constexpr double D=.25, B=.70, b=.05, r=.125, rad=.30/3400, m=1e6, alpha=4*B*r/D;
double sq(double x){return x*x;}
struct State { double a,x,p,y,z,u,w; };
struct Force { double H,T,P,Q,E,F; };
Force eval(const State &S, double mu) {
 auto [a,x,p,y,z,u,w]=S;
 double d=1/(a*a*a), omega=1+alpha*x*x, s=sq(y)+sq(z);
 double pot=B*sq(1-x*x), kin=2*B*p*p, dust=D*d, radiation=rad*d/a;
 double energy=b*d+radiation+pot+kin+.5*dust*(sq(u)+sq(w)+omega*s);
 double A=1-1.125*dust*s/(m*m), C=.75*dust*(y*u+z*w)/m;
 double H=(sqrt(C*C+A*energy)-C)/A;
 double v2=sq(u-1.5*H*y/m)+sq(w-1.5*H*z/m);
 double P=.5*dust*(v2-omega*s), E=.5*dust*(v2+omega*s);
 double pressure=radiation/3+kin-pot+P;
 return {H, -3*H*p+mu*x*(1-sq(x)-r*d*s),pressure,P/E,E/dust,omega+2.25*pressure/(m*m)};
}
// Evolve Y'' + m² F Y=0 exactly at frozen force and advance other variables.
State advance(State S, const State &mid, const Force &g,double mu,double dt){
 double f=sqrt(g.F), c=cos(f*m*dt), si=sin(f*m*dt);
 auto [a,x,p,y,z,u,w]=S;
 return {a+dt*mid.a*g.H,x+dt*mu*mid.p,p+dt*g.T,
         c*y+si*u/f,c*z+si*w/f,c*u-si*f*y,c*w-si*f*z};
}
double U(double a){return sqrt(B+(.30+rad/a)/(a*a*a));}
int main(){
 cout<<setprecision(14);
 for(auto [mu,seed]: {pair<double,double>{2,0}, {2,1e-4},{20,1e-4},{60,1e-4},{20,.01}}){
  for(int refine: {1,2}) {
   State S={1./1091,seed,0,1,0,0,1};
   double logratio=0,Hhalf=0,H0=0,peak=0,dq=0;
   for(double goal:{1./1091,.5,1.,1.5}){
    while(S.a<goal){
     Force G=eval(S,mu);
     double dt=min(.5/m, 1./(128*(G.H+mu*sqrt(1+r/(S.a*S.a*S.a)))))/refine;
     dt=min(dt,(goal-S.a)/(G.H*S.a));
     State mid=advance(S,S,G,mu,.5*dt);
     Force J=eval(mid,mu);
     if(S.a+dt*mid.a*J.H>goal){
       dt=(goal-S.a)/(mid.a*J.H);
       mid=advance(S,S,G,mu,.5*dt);
       J=eval(mid,mu);
     }
     logratio-=1.5*dt*(J.H+J.P/J.H);
     S=advance(S,mid,J,mu,dt);
     if(abs(goal-S.a)<1e-13) S.a=goal;
     peak=max(peak,abs(S.x)); dq=max(dq,abs(S.y*S.w-S.z*S.u-1));
    }
    Force G=eval(S,mu);
    if(goal<.01)logratio+=log(G.H);
    if(goal==.5)Hhalf=G.H;
    if(goal==1)H0=G.H;
    double drift=(goal>=1)?2*H0-Hhalf:0;
    cout<<mu<<" "<<seed<<" "<<refine<<" "<<goal<<" "<<S.x<<" "<<G.H/U(S.a)<<" "
        <<drift<<" "<<G.Q<<" "<<G.E<<" "<<G.P/sq(G.H)<<" "<<peak<<" "<<dq
        <<" "<<logratio-log(G.H)<<"\n";
   }
  }
 }
}
