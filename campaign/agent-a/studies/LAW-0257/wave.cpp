#include <algorithm>
#include <vector>
#include <cmath>
using namespace std;
inline double sq(double a){return a*a;}
// Three-dimensional stress, fields varying in only one spatial direction.
// z = (y, p, W, W_t), W the normalized retarded scalaron field.
extern "C" void run(int n,int L,int sub,int frames,int grav,int linear,double* z,double* table){
 int d=n*(grav?4:2), D=n+4, skip=L*sub/5;
 vector<double> scratch(2*D),buf(d),der(d),next(d);
 double *y=scratch.data()+2,*w=y+D;
 const double c=double(L)*L/12,dt=1./(L*sub);
 auto pad=[&](double *a,double* u){
  copy_n(a,n,u);
  u[-1]=u[n-1];u[-2]=u[n-2];u[n]=u[0];u[n+1]=u[1];
 };
 auto lap=[&](double *u,int i){return c*(16*((u[i+1]-u[i])+(u[i-1]-u[i]))-((u[i+2]-u[i])+(u[i-2]-u[i])));};
 auto edge=[&](int i){return 8*c*(16*(sq(y[i+1]-y[i])+sq(y[i-1]-y[i]))-(sq(y[i+2]-y[i])+sq(y[i-2]-y[i])));};
 auto rhs=[&](double *__restrict a,double *__restrict r){
  pad(a,y);
  for(int i=0;i<n;i++){
   double b=y[i],s=b*b;
   r[i]=a[n+i];r[i+n]=lap(y,i)+(linear?0.:.25*b*s*(1-s*s));
  }
  if(grav){
   pad(a+2*n,w);
   for(int i=0;i<n;i++){
    double q=sq(sq(y[i]));
    r[i+2*n]=a[i+3*n];r[i+3*n]=lap(w,i)+4*q*(2-q)+32*sq(a[i+n])-2*edge(i);
   }
  }
 };
 for(int step=0;step<=frames*skip;step++){
  if(!(step%skip)){
   pad(z,y);if(grav)pad(z+2*n,w);
   double K=0,G=0,U=0,N=0,Q=0,W=0,V=0,DW=0,H=0,hi=-2,lo=2;
   for(int i=0;i<n;i++){
    double b=y[i],q=sq(b*b);
    K+=16*sq(z[n+i]);G+=edge(i);U+=sq(1-q);N+=q*q;Q+=b*b;H+=b*z[n+i];
    hi=max(hi,b);lo=min(lo,b);
    if(grav){
     W+=w[i];V+=z[3*n+i];DW+=sq(z[3*n+i])-w[i]*lap(w,i);
    }
   }
   double a[]={K/n,G/n,U/n,N/n,Q/n,H/n,W/n,V/n,DW/n,lo,hi};
   copy_n(a,11,table+11*(step/skip));
  }
  if(step==frames*skip)break;
  for(int s=0;s<4;s++){
   rhs(s?buf.data():z,der.data());
   double h=s==2?dt:dt*.5,wt=(s==0||s==3?1:2)*dt/6;
   for(int i=0;i<d;i++){
    next[i]=(s?next[i]:z[i])+wt*der[i];
    buf[i]=z[i]+h*der[i];
   }
  }
  copy_n(next.data(),d,z);
 }
}
