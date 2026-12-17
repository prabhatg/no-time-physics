#include <cmath>
#include <algorithm>
using namespace std;
inline double sq(double a){return a*a;}
extern "C" void solve(double *z,int n,double k2,double frozen,double* out){
 const double H=1500.*1500./(sqrt(3.)*2.435e18*10.7819495619),width=sq(10.7819495619/1180484.28888)/(64*M_PI);
 double *v=z+n;
 auto mu=[&](){double r=0;for(int i=0;i<n;i++)r+=z[i];return r/n;};
 auto leap=[&](double d){
  for(int i=0;i<n;i++)z[i]+=.5*d*v[i];
  double m=mu();
  for(int i=0;i<n;i++){
   double x=z[i],b=x*x*x,h=d*.5*(3*H+width*b*b);
   v[i]=((1-h)*v[i]+d*(b*(1-b*x)/4-k2*(x-m)))/(1+h);
   z[i]+=.5*d*v[i];
  }
 };
 const double A=1/(2-cbrt(2.)),dt=.0625;
 for(int j=0;j<=1800;j++){
  double m=mu(),D=0,U=0,K=0,Q=0,N=0,W=0;
  for(int i=0;i<n;i++){
   double x=z[i],b=x*x;
   D+=16*k2*sq(x-m);U+=sq(1-b*b);K+=16*sq(v[i]);Q+=b;N+=sq(b*b);W+=x*v[i];
  }
  double vals[]={U/n,K/n,D/n+frozen,Q/n,N/n,W/n,m};
  copy_n(vals,7,out+7*j);
  if(j!=1800)for(int l=0;l<8;l++){leap(A*dt);leap((1-2*A)*dt);leap(A*dt);}
 }
}
