#include <cmath>
#include <algorithm>
#include <cassert>
using namespace std;
// Columns: ln q, l, b, rolling Y,V, thermal Y,V, N.
extern "C" void evolve(double u, double dt,const double *A,const double *B,
                      const double *grid, const double *poly,int count,double *z){
 int i=0;
 constexpr int n=8;
 const double rate=sqrt(6.)/(2*acos(-1))*u;
 auto rhs=[&](const double *s,double *ds){
   double q=exp(s[0]),r=expm1(2*s[0]),l=s[1],b=s[2];
   double F=0;
   if(b>=grid[0]){
     if(b<grid[i]||b>=grid[i+1]){
       i=std::upper_bound(grid,grid+count,b)-grid-1;
       assert(i>=0 && i+1<count);
     }
     const double *a=poly+4*i;
     double t=b-grid[i];
     F=((a[0]*t+a[1])*t+a[2])*t+a[3];
   }
   double U=u*u*r*r, K=2*l*l/3,Y=s[3]+s[5],V=s[4]+s[6];
   double h=(sqrt(V*V+(1+Y)*(4*(U+K+b)+Y*Y))-V)/(2*(1+Y));
   double g=rate*q*q;
   ds[0]=l/q; ds[1]=-3*u*u*q*r-(3*h+g)*l;
   ds[2]=2*g*K-h*(4*b-F);
   ds[3]=s[4]; ds[4]=4*U-2*K-s[3]-3*h*s[4];
   ds[5]=s[6]; ds[6]=F-s[5]-3*h*s[6];ds[7]=h;
 };
 int steps=lround(3400/dt);
 double out[12][n],x[n];
 for(int p=0;p<steps;p++){
   for(int j=0;j<12;j++){
     copy(z,z+n,x);
     for(int k=0;k<j;k++) if(A[12*j+k]!=0){
       double a=dt*A[12*j+k];for(int h=0;h<n;h++)x[h]+=a*out[k][h];
     }
     rhs(x,out[j]);
   }
   for(int k=0;k<12;k++)if(B[k]!=0)for(int h=0;h<n;h++)z[h]+=dt*B[k]*out[k][h];
 }
}
