#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
extern "C" void line(int n,int steps,double h,double res,double k,double initial,double seed,double *a,double *out){
 int m=2*n+2;
 vector<double> u(m),v(m),p(m),r(m);
 u[0]=initial;
 for(int j=0;j<n;j++)u[2+j]=seed*cos(2*M_PI*j/n);
 double scale=k*k*n*n/(4*M_PI*M_PI);
 for(int j=0;j<steps;j++,a+=8){
  double c[4],d[4],b[4];
  for(int i=0;i<4;i++){
   b[i]=a[4+i]*h;
   double l=a[8+i]-a[i];
   c[i]=3*l-2*b[i]-a[12+i]*h;
   d[i]=-2*l+b[i]+a[12+i]*h;
  }
  auto eval=[&](int i,double t){return a[i]+t*(b[i]+t*(c[i]+t*d[i]));};
  int sub=1+int(h*res*sqrt(hypot(a[0],a[1])+6*scale*a[3]));
  double dt=h/sub;
  for(int l=0;l<sub;l++){
   for(int st=0;st<4;st++){
    double *z=st?v.data():u.data(),t=(l+(st==0?0:st==3?1:.5))/sub;
    double X=eval(0,t),Y=eval(1,t),g=eval(2,t),k2=eval(3,t)*scale;
    p[0]=z[1];p[1]=X*cos(z[0])-Y*sin(z[0])-g*z[1];
    auto y=[&](int i){return z[2+(i+n)%n];};
    for(int i=0;i<n;i++){
      double q=y(i),L=(16*((y(i-1)-q)+(y(i+1)-q))-((y(i-2)-q)+(y(i+2)-q)))/12;
      p[2+i]=z[2+n+i];p[2+n+i]=k2*L-g*p[2+i]-2*sin(q/2)*(X*sin(z[0]+q/2)+Y*cos(z[0]+q/2));
    }
    for(int i=0;i<m;i++){
      r[i]=(st?r[i]:0)+(st==0||st==3?1:2)*p[i];
      if(st<3)v[i]=u[i]+(st==2?dt:.5*dt)*p[i];else u[i]+=r[i]*dt/6;
    }
   }
  }
  double C=0,S=0,mx=0,E=0;
  for(int i=0;i<n;i++){
    double t=u[2+i],v0=u[1]+u[2+n+i],g=u[2+(i+1)%n]-t;
    mx=max(mx,abs(g));
    C+=cos(t);S+=sin(t);E+=.5*(v0*v0+a[11]*scale*g*g)+hypot(a[8],a[9])-a[8]*sin(u[0]+t)-a[9]*cos(u[0]+t);
  }
  out[4*j]=1-hypot(C,S)/n;out[4*j+1]=mx;out[4*j+2]=E/n;out[4*j+3]=u[0];
 }
}
