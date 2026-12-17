#include <algorithm>
#include <cmath>
#include <array>
using namespace std;
using Z=array<double,6>;
// Y, Y', b, N in the parent Jordan convention, center t=0.
extern "C" void go(double w,double start,double dt,double stop,double u2,const double* A,
 const double* B,const double* grid,const double* poly,int count,double *out){
 int i=0;
 auto rhs=[&](const Z& x,double time){
   double y=x[0],v=x[1],b=x[2];
   double t=exp(-2*abs(time)/w);
   double L=u2*(time<0?1:t)/(1+t);
   double P=2*u2/w*t/((1+t)*(1+t));
   double h=(sqrt(v*v+(1+y)*(4*(b+L)+y*y))-v)/(2*(1+y));
   double F=0;
   if(count>0 && b>=grid[0]){
     if(b<grid[i]||b>=grid[i+1]) i=clamp(int(upper_bound(grid,grid+count,b)-grid)-1,0,count-2);
     const double* f=poly+4*i;
     double a=b-grid[i];
     F=((f[0]*a+f[1])*a+f[2])*a+f[3];
   }
   return Z{v,4*L+F-y-3*h*v,P-h*(4*b-F),h, x[5],F-x[4]-3*h*x[5]};
 };
 Z x{4*u2,0.,0.,0.}; double peak=0;
 double t=-start*w;
 int n=0;
 while(t<stop-1e-10){
   double step=min(dt,stop-t);
   if(t<25*w)step=min(step,w*.12);
   Z k[12];
   k[0]=rhs(x,t);
   for(int j=1;j<=12;j++){
     const double* p=j==12?B:A+12*j;
     Z dx{};double c=0;
     for(int m=0;m<j;m++){
       if(!p[m])continue;
       double d=step*p[m];c+=d;
       for(int l=0;l<6;l++)dx[l]+=d*k[m][l];
     }
     for(int l=0;l<6;l++)dx[l]+=x[l];
     if(j<12)k[j]=rhs(dx,t+c);else x=dx;
   }
   peak=max(x[2],peak);t+=step;++n;
 }
 copy(x.begin(),x.end(),out);out[6]=peak;out[7]=n;
}
