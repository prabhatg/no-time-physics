#include <cmath>
#include <algorithm>
#include <vector>
using namespace std;
inline double sq(double x){return x*x;}
extern "C" void solve(int L,double D,int sub,double *data,double *out) {
 const int n=24*L;
 const double dx=D/L, c=1/(12*dx*dx), dt=dx/sub;
 vector<double> buf(n+4);
 double *__restrict y=buf.data()+2;
 double *__restrict p=data;
 auto ghost=[&](){y[-1]=y[n-1];y[-2]=y[n-2];y[n]=y[0];y[n+1]=y[1];};
 auto lap=[&](int i){return c*(16*(y[i-1]+y[i+1])-30*y[i]-y[i-2]-y[i+2]);};
 auto drift=[&](double s){for(int i=0;i<n;i++)y[i]+=s*p[i];};
 auto kick=[&](double s){
  ghost();
  for(int i=0;i<n;i++){
   double x=y[i],q=x*x*x;
   p[i]+=s*(lap(i)+.25*q*(1-q*x));
  }
 };
 int step=L*sub/20;
 const double A=1/(2-cbrt(2.)),B=1-2*A;
 for(int j=0;j<=120;j++){
  ghost();
  double K=0,G=0,V=0,N=0,Q=0;
  for(int i=0;i<n;i++){
   double t=y[i]*y[i],b=t*t;
   Q+=t;N+=b*b;V+=sq(1-b);K+=16*sq(p[i]);G-=16*y[i]*lap(i);
  }
  double a[]={(K+V+G)/n,(K-V-G/3)/n,N/n,Q/n};
  copy_n(a,4,out+4*j);
  if(j==120)break;
  drift(dt*A/2);
  for(int h=0;h<step;h++){
   kick(dt*A);drift(dt*(A+B)/2);kick(dt*B);drift(dt*(A+B)/2);kick(dt*A);
   drift(dt*A*(h+1==step?.5:1.));
  }
 }
}
