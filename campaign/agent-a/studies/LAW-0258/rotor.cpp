#include <cmath>
#include <algorithm>
using namespace std;
extern "C" void run(int n, double h, double resolution, double *a, double *out){
  // x = theta + pi/2, v=dx/dN. Coefficients are X/(fH)^2,Y/(fH)^2,3+H'/H
  double x=out[0],v=out[1];
  long long steps=0;
  for(int j=0;j<n;j++,a+=6){
    double c[3],d[3],b[3];
    for(int i=0;i<3;i++){
      b[i]=a[3+i]*h;
      double r=a[6+i]-a[i];
      c[i]=3*r-2*b[i]-a[9+i]*h;
      d[i]=-2*r+b[i]+a[9+i]*h;
    }
    auto eval=[&](int i,double t){return a[i]+t*(b[i]+t*(c[i]+t*d[i]));};
    auto rhs=[&](double t,double y,double w){return eval(0,t)*cos(y)-eval(1,t)*sin(y)-eval(2,t)*w;};
    double w=sqrt(max(hypot(a[0],a[1]),hypot(a[6],a[7])));
    int sub=max(1,int(ceil(h*max(w,abs(v))*resolution)));
    double dt=h/sub;
    for(int i=0;i<sub;i++){
      double t=double(i)/sub,m=(i+.5)/sub;
      double p=v,q=rhs(t,x,v);
      double r=v+dt*q/2,s=rhs(m,x+p*dt/2,r);
      double u=v+dt*s/2,z=rhs(m,x+r*dt/2,u);
      double l=v+dt*z,g=rhs((i+1.)/sub,x+u*dt,l);
      x+=dt*(p+2*(r+u)+l)/6; v+=dt*(q+2*(s+z)+g)/6;
    }
    steps+=sub;
    out[3*j+3]=x;out[3*j+4]=v;out[3*j+5]=steps;
  }
}
