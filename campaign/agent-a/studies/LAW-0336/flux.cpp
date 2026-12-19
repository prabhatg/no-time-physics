#include <cmath>
#include <complex>
using Z=std::complex<double>;
// Path amplitudes through second order. No paths retained outside the order.
extern "C" void jets(int n,const int *p,const int *j,const double *a,double g,double *out) {
    for(int i=0;i<n;i++){
        double s=0,t=0,u=0;
        for(int m=p[i];m<p[i+1];m++){
            int k=j[m]; double x=a[m];
            double b=(k==0)-g*out[k],c=-g*out[n+k],d=-g*out[2*n+k];
            s+=b;t+=c+x*b;u+=d+x*c+.5*x*x*b;
        }
        out[i]=s;out[n+i]=t;out[2*n+i]=u;
    }
}
extern "C" void full(int n,const int *p,const int *j,const double *a,double g,double charge,Z *out) {
    for(int i=0;i<n;i++){
        Z y=0;
        for(int m=p[i];m<p[i+1];m++){
            int k=j[m];
            y+=std::polar(1.,charge*a[m])*((k==0?1.:0.)-g*out[k]);
        }
        out[i]=y;
    }
}
