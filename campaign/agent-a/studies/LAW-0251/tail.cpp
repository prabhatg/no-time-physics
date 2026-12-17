// DOP853 (fixed step) using scipy's 12-stage tableau. Keep both scalaron coordinates.
#include <cmath>
#include <algorithm>
using namespace std;
extern "C" double advance(const double *A,const double *B,const double *knot,
 const double *coeff,int n,double *z,double dt,double stop){
    int i=n-2;
    auto rhs=[&](const double* w,double *f){
        const double b=w[0],y=w[1],v=w[2];
        while(i>0 && b<knot[i]) --i;
        while(i<n-2 && b>knot[i+1]) ++i;
        const double *p=coeff+4*i;
        double t=b-knot[i],F=((p[0]*t+p[1])*t+p[2])*t+p[3];
        double h=(sqrt(v*v+(1+y)*(4*(b+w[3])+y*y))-v)/(2*(1+y));
        f[3]=-4*h*w[3];f[0]=-h*(4*b-F);f[1]=v;f[2]=F-y-3*h*v;
    };
    unsigned long count=0;
    while(z[0]>stop && count<100000000){
        double k[12][4],w[4];
        rhs(z,k[0]);
        for(int j=1;j<=12;++j){
            const double *a=j==12?B:(A+12*j);
            double d[4]={};
            for(int l=0;l<j;++l)
              for(int r=0;r<4;r++) d[r]+=a[l]*k[l][r];
            for(int r=0;r<4;r++)w[r]=z[r]+dt*d[r];
            if(j<12)rhs(w,k[j]);
        }
        copy(w,w+4,z);
        count++;
    }
    return count*dt;
}
