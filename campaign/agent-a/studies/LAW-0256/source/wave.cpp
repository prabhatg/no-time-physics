#include <algorithm>
#include <vector>
#include <cmath>
using namespace std;
inline double sq(double x){return x*x;}
extern "C" int solve(int n,double r,double h,double cap,double t,double *z,double *log,double *sample){
 int d=7*n+3;
 vector<double> grad(3*(n+4)),stages(12*d),temp(d);
 double *k=stages.data(),*u=temp.data(),*y=grad.data()+2,*w=y+n+4,*v=w+n+4;
 auto pad=[&](const double *f,double *dest){
   copy(f,f+n,dest);
   dest[-2]=dest[n-2];dest[-1]=dest[n-1];dest[n]=dest[0];dest[n+1]=dest[1];
 };
 double c=r*r/12;
 auto lap=[&](const double *p,int j){
   return c*(16*((p[j+1]-p[j])+(p[j-1]-p[j]))-((p[j+2]-p[j])+(p[j-2]-p[j])));
 };
 auto edge=[&](int j){
   return .5*c*(16*(sq(y[j+1]-y[j])+sq(y[j-1]-y[j]))-sq(y[j+2]-y[j])-sq(y[j-2]-y[j]));
 };
 auto rhs=[&](double *__restrict s,double *__restrict a){
   pad(s,y);pad(s+2*n,w);pad(s+4*n,v);
   double work=0,loss=0,bound=0;
   for(int j=0;j<n;j++){
     double b=y[j],p=s[n+j],q=sq(b*b),l=lap(y,j),D=edge(j);
     double F=4*(1-sq(1-q))+32*(p*p-D);
     a[j]=p;a[n+j]=l+.25*b*b*b*(1-q)-h*p;
     a[2*n+j]=s[3*n+j];a[3*n+j]=lap(w,j)+F;
     a[4*n+j]=s[5*n+j];a[5*n+j]=lap(v,j)+4*q*q+32*h*b*p;
     a[6*n+j]=F;
     loss+=32*h*p*p;work+=F*s[3*n+j];bound+=F*F;
   }
   a[7*n]=loss/n;a[7*n+1]=work/n;a[7*n+2]=sqrt(bound/n);
 };
 int count=0;
 double E0=0,err=0,werr=0;
 for(int steps=0;steps<100000;steps++){
   rhs(z,k);
   double E=0,W=0,mx=0;
   for(int j=0;j<n;j++){
     E+=16*sq(z[n+j])+sq(1-sq(sq(y[j])))-16*y[j]*lap(y,j);
     W+=.5*(sq(z[3*n+j])-w[j]*lap(w,j));
     mx=max(mx,sq(y[j])+sqrt(abs(z[n+j])));
   }
   E/=n;W/=n;
   if(!steps)E0=E;
   err=max(err,abs(E+z[7*n]-E0));werr=max(werr,abs(W-z[7*n+1]));
   double stop=count*25.;
   if(t>=stop-1e-12){
     double rec[]={t,E,W,err,werr,z[7*n+2],double(steps)};
     copy(rec,rec+7,log+count*7);
     copy(z,z+7*n,sample+count*7*n);
     if(++count==37)return count;
     stop=count*25.;
   }
   double dt=min({cap/r,cap/(.035+mx),stop-t});
#include "advance.h"
 }
 return -1;
}
