#include <cmath>
#include <algorithm>
using namespace std;
struct State{ double x,v,b[4]; };
inline State next(const State& a,const State& b,double h){
 State s{a.x+h*b.x,a.v+h*b.v,{}};
 for(int i=0;i<4;i++)s.b[i]=a.b[i]+h*b.b[i];
 return s;
}
extern "C" void grow(int n,double h,double res,double k,double initial,double *a,double *out){
 double freq=sqrt(hypot(a[0],a[1])+k*k);
 State s{initial,0,{1,0,0,freq}};
 double amp=0,loss=0;
 for(int j=0;j<n;j++,a+=8){
  double c[4],d[4],b[4];
  for(int i=0;i<4;i++){
   b[i]=a[4+i]*h;
   double r=a[8+i]-a[i];
   c[i]=3*r-2*b[i]-a[12+i]*h;
   d[i]=-2*r+b[i]+a[12+i]*h;
  }
  auto eval=[&](int i,double t){return a[i]+t*(b[i]+t*(c[i]+t*d[i]));};
  auto rhs=[&](double t,const State& p){
   double X=eval(0,t),Y=eval(1,t),g=eval(2,t),cs=cos(p.x),sn=sin(p.x),r=X*sn+Y*cs+k*k*eval(3,t);
   return State{p.v,X*cs-Y*sn-g*p.v,{p.b[1],-g*p.b[1]-r*p.b[0],p.b[3],-g*p.b[3]-r*p.b[2]}};
  };
  double w=sqrt(max(hypot(a[0],a[1])+k*k*a[3],hypot(a[8],a[9])+k*k*a[11]));
  int sub=max(1,int(ceil(h*max(w,abs(s.v))*res)));
  double dt=h/sub;
  for(int i=0;i<sub;i++){
   double t=double(i)/sub,m=(i+.5)/sub;
   State p=rhs(t,s),q=rhs(m,next(s,p,dt/2)),r=rhs(m,next(s,q,dt/2)),l=rhs((i+1.)/sub,next(s,r,dt));
   s.x+=dt*(p.x+2*(q.x+r.x)+l.x)/6;
   s.v+=dt*(p.v+2*(q.v+r.v)+l.v)/6;
   for(int e=0;e<4;e++)s.b[e]+=dt*(p.b[e]+2*(q.b[e]+r.b[e])+l.b[e])/6;
  }
  double mag=hypot(s.b[0],s.b[2]);
  if(mag>1e60){for(auto& z:s.b)z*=1e-60;mag*=1e-60;loss+=60;}
  amp=log10(mag)+loss;
  out[3*j]=amp;out[3*j+1]=s.x;out[3*j+2]=s.v;
 }
}
