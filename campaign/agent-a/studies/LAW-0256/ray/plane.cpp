#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
double sq(double x){return x*x;}
extern "C" void plane(int n,int steps,double dt,double h,double* y,double* p,double *out){
 const int m=n+4,l=m*m;
 vector<double> Y(l),P(l),a(l),b(l),c(l),d(l),u(l),v(l);
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
  int k=(i+2)*m+j+2;
  Y[k]=y[i*n+j];P[k]=p[i*n+j];
 }
 auto ghost=[&](double *z){
  for(int i=2;i<m-2;i++)for(int k=1;k<=2;k++){
   z[i*m+2-k]=z[i*m+2+k];z[i*m+m-3+k]=z[i*m+m-3-k];
   z[(2-k)*m+i]=z[(2+k)*m+i];z[(m-3+k)*m+i]=z[(m-3-k)*m+i];
  }
 };
 double dx=1/(12*h*h);
 auto lap=[&](double *x){return dx*(16*((x[1]+x[-1])+(x[m]+x[-m]))-60*x[0]-(x[2]+x[-2]+x[2*m]+x[-2*m]));};
 for(int r=0;r<=steps;r++){
  ghost(Y.data());
  int mid=2*m+2;
  double z=Y[mid],w=P[mid],e=0;
  if(!r||r==steps)for(int i=2;i<m-2;i++)for(int j=2;j<m-2;j++){
   int q=i*m+j;
   double weight=(i==2||i==m-3?.5:1.)*(j==2||j==m-3?.5:1.);
   e+=weight*(16*(sq(P[q])-Y[q]*lap(&Y[q]))+sq(1-sq(sq(Y[q]))));
  }
  out[4*r]=z;out[4*r+1]=w;out[4*r+2]=lap(&Y[mid]);out[4*r+3]=e/sq(n-1);
  if(r==steps)break;
  double *x=Y.data(),*t=P.data();
  for(int phase=0;phase<4;phase++){
    if(phase)ghost(x);
    double f=phase==2?dt:dt*.5,ds=phase==0||phase==3?dt/6:dt/3;
    auto *o=phase%2?c.data():a.data(),*q=phase%2?d.data():b.data();
    for(int i=2;i<m-2;i++)for(int j=2;j<m-2;j++){
     int k=i*m+j;
     double g=x[k]*x[k]*x[k],r=lap(x+k)+.25*g*(1-x[k]*g);
     u[k]=(phase?u[k]:Y[k])+ds*t[k];v[k]=(phase?v[k]:P[k])+ds*r;
     o[k]=Y[k]+f*t[k];q[k]=P[k]+f*r;
    }
    x=o;t=q;
  }
  swap(Y,u);swap(P,v);
 }
}
