#include <algorithm>
#include <cmath>
#include <vector>
#include <cstdio>
using namespace std;
inline double sq(double x){return x*x;}

extern "C" int solve(int n,double c,double sigma,double cap,double H,double *z,double* log){
 double r=n/36.;
 int d=6*n+10,m=n+4;
 vector<double> stages(12*d),buf(d),fields(m*5);

 auto *k=stages.data();
 auto* u=buf.data();
 auto* y=fields.data()+2;
 auto* ex=y+m;auto* ey=ex+m;auto* fx=ey+m;auto* fy=fx+m;
 auto deriv=[&](double* v,int i){return r/12*(8*(v[i+1]-v[i-1])-(v[i+2]-v[i-2]));};
 auto lap=[&](int i){return r*r/12*(16*((y[i+1]-y[i])+(y[i-1]-y[i]))-((y[i+2]-y[i])+(y[i-2]-y[i])));};
 auto rhs=[&](double* __restrict a,double* __restrict b){
  double loss=0,heat=0,work=0,vir=0,y8=0,yp=0,abswork=0;
  for(int i=0;i<n;i++){
   double x=a[i],p=a[i+n],bx=a[i+2*n],by=a[i+3*n],s=c*x*x*x,L=s*x/4;
   y[i]=x;
   ex[i]=a[i+4*n]-L*bx; ey[i]=a[i+5*n]-L*by;
   fx[i]=L*ex[i]-bx;fy[i]=L*ey[i]-by;
   double force=s*(ex[i]*bx+ey[i]*by);
   b[i]=p;
   b[i+n]=.25*x*x*x*(1-sq(sq(x)))+force-3*H*p;
   loss+=96*H*p*p;heat+=32*sigma*(sq(ex[i])+sq(ey[i]));work-=32*force*p;vir+=32*force*x;y8+=sq(sq(sq(x)));yp+=32*x*p;abswork+=32*abs(force*p);
  }
  for(double *v:{y,ex,ey,fx,fy}){
   v[-2]=v[n-2];v[-1]=v[n-1];v[n]=v[0];v[n+1]=v[1];
  }
  double tr=0,grad=0,rad=0;
  for(int i=0;i<n;i++){
   double L=lap(i);
   b[i+n]+=L;
   b[i+2*n]=-deriv(ey,i); b[i+3*n]=deriv(ex,i);
   b[i+4*n]=-deriv(fy,i)-sigma*ex[i];b[i+5*n]=deriv(fx,i)-sigma*ey[i];
   grad-=16*y[i]*L;
   tr+=4*sq(1-sq(sq(y[i])))-32*sq(a[i+n]);
   rad+=16*(sq(ex[i])+sq(ey[i])+sq(a[i+2*n])+sq(a[i+3*n]));
  }
  b[6*n]=loss/n;b[6*n+1]=heat/n;b[6*n+2]=work/n;
  b[6*n+3]=(tr+2*grad)/n;b[6*n+4]=grad/n;b[6*n+5]=rad/n;b[6*n+6]=vir/n;b[6*n+7]=y8/n;b[6*n+8]=yp/n;b[6*n+9]=abswork/n;
 };
 double t=0.,E0=0,R0=0,dr=0,dg=0;
 // Constant time steps within each unit. At t=0 record the normalization.
 int steps=ceil(r/cap);
 for(int j=0;j<=steps*8;j++){
  rhs(z,k);
  double K=0,U=0,bx=0,by=0,X=0,Y=0,m4=0;
  for(int i=0;i<n;i++){
   K+=16*sq(z[n+i]);U+=sq(1-sq(sq(z[i])));m4+=sq(sq(z[i]));
   X+=ex[i];Y+=ey[i];bx+=z[2*n+i];by+=z[3*n+i];
  }
  K/=n;U/=n;m4/=n;X/=n;Y/=n;bx/=n;by/=n;
  double R=k[6*n+5],D=k[6*n+4],work=z[6*n+2],heat=z[6*n+1],loss=z[6*n];
  double E=K+U+D+R+heat+loss;
  if(!j){E0=E;R0=R;}
  dr=max(dr,abs(E-E0));dg=max(dg,abs(R+heat-work-R0));
  if(j%steps==0){
   double Q=0;
   for(int i=0;i<n;i++)Q+=16*(sq(ex[i]-X)+sq(ey[i]-Y)+sq(z[2*n+i]-bx)+sq(z[3*n+i]-by));
   double row[]={double(j/steps),R,Q/n,X,Y,m4,k[6*n+3],K,U,D,E,dr,dg,work,heat,loss,bx,by};
   copy_n(row,18,log+j/steps*18);
  }
  if(j==8*steps)break;
  double dt=1./steps;
#include "advance.h"
 }
 return steps;
}
