#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <cassert>
using namespace std;
using R=long double;
const R G=1555850.L,f=sqrt(.938272L*2.435e18L),W=G*G/f,g=1100/W;
const R c=2*pow(W/G,4)/pow(acos(-1.L),2),x0=.025L;
R pot(R x){R a=1-x*x*x*x;return a*a;}
R mass(int p,R x){
 R z=x*x;
 if(p==-1)return g;
 if(p==0)return g*x;
 if(p==1)return g*x*z*(2-z);
 return g*x*z*z*(3-2*z);
}
R sec(int p,R x,R y){
 R a=x+y,b=x*x+y*y,d=a*b;
 if(p==-2)return d*(x*x*x*x+y*y*y*y-2);
 if(p==-1)return 0;
 if(p==0)return g;
 R u=x*y+b,v=u*x*x+y*y*y*a;
 if(p==1)return g*(2*u-v);
 return g*(3*v-2*(v*x*x+y*y*y*y*y*a));
}
double bin(double n){
 if(n<=0||n>=1)return 0;
 return -n*log(n)-(1-n)*log1p(-n);
}
struct spin{double u,v,w;};
struct mode{double k,d;bool shell;spin s;};
struct model{
 int p;R amp,x=x0,v=x0*x0*sqrt(4-2*pow(x0,4)),worst=0;
 vector<mode> m; vector<spin> nxt;
 model(int tag,int n,R A):p(tag),amp(A){
  double l=mass(p,x);
  auto band=[&](double a,double b,int num,bool shell){
   double h=(b-a)/num;
   for(int i=0;i<num;i++){
    double k=a+(i+.5)*h,o=sqrt(k*k+l*l);
    m.push_back({k,h*k*k,shell,{-l/o,0,-k/o}});
   }
  };
  band(.1,2.6,80*n,false);band(2.6,3,32*n,true);band(3,10,224*n,false);
  nxt.resize(m.size());
 }
 R E(double *shell=nullptr,double *diag=nullptr,double *mixed=nullptr){
  R e=0,u=0,s=0,r=0;
  double l=mass(p,x);
  for(auto j:m){
   double k=j.k,o=sqrt(k*k+l*l),a=j.s.u,b=j.s.v,h=j.s.w,d=l*a+k*h;
   double z=j.d*(o+d);
   e+=z;if(j.shell)u+=z;
   s+=j.d*bin((1+d/o)/2);
   r+=j.d*bin((1-sqrt(a*a+b*b+h*h))/2);
  }
  if(shell){*shell=c*u;*diag=s;*mixed=r;}
  return c*e;
 }
 void dephase(){
  double l=mass(p,x);
  for(auto &j:m){double d=(l*j.s.u+j.k*j.s.w)/(l*l+j.k*j.k);j.s={l*d,0,j.k*d};}
 }
 void reverse(){v=-v;for(auto &j:m)j.s.v=-j.s.v;}
 void step(R dt){
  R X=x+dt*v,V=v;
  double h=dt,l=mass(p,x);
  for(int q=0;;q++){
   R U=0;
   double L=mass(p,X),b=.5*(l+L);
   for(size_t i=0;i<m.size();i++){
    auto j=m[i];auto s=j.s;
    double k=j.k,o=sqrt(k*k+b*b),z=k/o,a=b/o;
    double D=a*s.u+z*s.w,F=z*s.u-a*s.w;
    double S=sin(2*h*o),C=cos(2*h*o);
    double F1=C*F-S*s.v;
    spin t{a*D+z*F1,C*s.v+S*F,z*D-a*F1};
    nxt[i]=t;
    U+=j.d*(.5*(s.u+t.u)+2*b/(sqrt(k*k+l*l)+sqrt(k*k+L*L)));
   }
   V=v-dt*(sec(-2,x,X)+amp*c*U*sec(p,x,X));
   R Y=x+dt*(v+V)/2;
   if(abs(Y-X)<1.e-19L||X==Y){X=Y;break;}
   if(q>12){assert(abs(Y-X)<1.e-16L);break;}
   X=Y;
  }
  x=X;v=V;
  double e=0,l1=mass(p,x);
  for(size_t i=0;i<m.size();i++){
   auto &j=m[i];j.s=nxt[i];
   e+=j.d*(sqrt(j.k*j.k+l1*l1)+l1*j.s.u+j.k*j.s.w);
  }
  worst=max(worst,abs(pot(x)+v*v/2-1+amp*c*e));
 }
};
void run(int p,int hz,int n,R A,bool erase,bool echo){
 model r(p,n,A); vector<R> path;
 R tau=0,dx=0,loss=0,dv=0,err=0;
 for(int i=0;i<2;i++){
  while(true){
   R h=1.L/hz;
   auto pre=r;
   r.step(h);
   bool turn=i==0?r.v<=0:r.v>=0;
   bool exit=i==1&&r.x<=x0;
   if(turn||exit){
    R a=0,b=h;
    for(int j=0;j<46;j++){
     h=(a+b)/2;
     r=pre;r.step(h);
     if(exit?r.x<=x0:(i==0?r.v<=0:r.v>=0))b=h;
     else a=h;
    }
    if(i==0&&erase){R before=r.E();r.dephase();assert(abs(before-r.E())<1e-20);}
    tau+=h;path.push_back(h);break;
   }
   tau+=h;path.push_back(h);assert(tau<80);
  }
 }
 double shell,Hd,Hv;
 R e=r.E(&shell,&Hd,&Hv);
 assert(r.worst<(A<=1?1.e-15L:1.e-9L));
 assert(Hd>=Hv-1e-8);
 if(!erase)assert(Hv<1e-7);
 if(p==-1)assert(abs(e)<1.e-20);
 printf("%d %d %d %.0Lf %d %.10Lf %.10Lf %.10Le %.10e %.10Le %.9g %.9g %.3Le",p,hz,n,A,erase,tau,r.x,e,shell,A*e,Hd,Hv,r.worst);
 if(echo){
  r.reverse();
  for(auto it=path.rbegin();it!=path.rend();++it)r.step(*it);
  dx=abs(r.x-x0);dv=abs(r.v+x0*x0*sqrt(4-2*pow(x0,4)));
  loss=r.E();err=max(dx,dv);
  printf(" %.3Le %.4Le",err,loss);
  if(!erase){assert(err<1.e-7);assert(abs(loss)<1.e-19);}
 }else printf(" - -");
 puts("");fflush(stdout);
}
int main(){
 puts("#p hz n amp dephase time x excess shell feedback Hdiag HvN maxerr echo_state_error echo_energy");
 run(-1,200,1,1,0,0);
 for(int p:{0,1,2}){
  run(p,200,1,0,0,0);
  run(p,200,1,1,0,1);
  run(p,200,1,1,1,1);
  run(p,400,1,1,0,0);
  run(p,400,2,1,0,0);
  run(p,200,1,1.e8,0,0);
  run(p,400,2,1.e8,0,0);
 }
}
