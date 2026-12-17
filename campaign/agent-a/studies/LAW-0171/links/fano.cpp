#include <cmath>
#include <algorithm>
using namespace std;
constexpr double pi=3.14159265358979323846;
double cap(double t,double x){return pi/48*pow(t-x,3)*(5*t+3*x);}
double lens(double u,double v,double r){
    if(r>=u+v)return 0;
    if(r<=abs(u-v))return pi*min(u*u,v*v);
    auto angle=[](double x){return acos(clamp(x,-1.,1.));};
    return u*u*angle((r*r+u*u-v*v)/(2*r*u))+v*v*angle((r*r+v*v-u*u)/(2*r*v))
    -0.5*sqrt(max(0.,(u+v+r)*(u+v-r)*(r+u-v)*(r-u+v)));
}
// All Gauss nodes z and weights w refer to [0,1].
extern "C" double variance(int n,double* z,double* w){
    double sum=0,G=tgamma(3.5),H=tgamma(2.5);
    for(int i=0;i<n;i++){
        double h=z[i],V=pi/3*(1+pow(h,4));
        for(int m=0;m<n;m++){
            double x=2*z[m]-1,a=cap(1,x);
            double splits[]={-h,clamp(x-1+h,-h,h),clamp(x+1-h,-h,h),h};
            for(int part=0;part<3;part++){
                double lo=splits[part],span=splits[part+1]-lo;
                if(span<=1e-15)continue;
                for(int l=0;l<n;l++){
                    double y=lo+z[l]*span,b=cap(h,y),D=abs(x-y),d0=max(D,1-h);
                    // Integrate the negative product over all overlapping pairs.
                    double pair=-G*a*b/pow(V,3.5)*0.5*((1+h)*(1+h)-D*D);
                    for(int j=0;j<n;j++){
                        // Positive joint probability only for spacelike bases.
                        double d=d0+(1+h-d0)*z[j],r=sqrt(max(0.,d*d-D*D)),k=1+h-d;
                        // Full overlap I, then good overlap J via transverse disk lenses.
                        double I=pi/(24*d)*((d*d-(1-h)*(1-h))*k*k*k+d*pow(k,4)/2);
                        double J=0,L=min(1-x,h-y),S=min(k,L)/2;
                        for(int p=0;p<n;p++){
                            double s=z[p]*S;
                            for(int q=0;q<n;q++){
                                double X=s-L+(L-2*s)*z[q];
                                double u=sqrt(max(0.,(1-s)*(1-s)-(X-x)*(X-x)));
                                double v=sqrt(max(0.,(h-s)*(h-s)-(X-y)*(X-y)));
                                J+=w[p]*w[q]*S*(L-2*s)*lens(u,v,r);
                            }
                        }
                        J=min({J,I,a,b});
                        pair+=w[j]*(1+h-d0)*d*(G*(a-J)*(b-J)/pow(V-I,3.5)+H*J/pow(V-I,2.5));
                    }
                    sum+=2*pi*span*w[i]*w[m]*w[l]*pair;
                }
            }
        }
    }
    return sum;
}
