#include <cmath>
#include <algorithm>
using namespace std;
// All energies in m units. Loss of a zero mode, massive scalar power into gas.
// Isotropic E, bosonic detailed balance. Outputs divided by A and A*m^4.
double nb(double x){return x>700?0:1/expm1(x);}
double lf(double x){return log1p(exp(-x));}
double lb(double x){return log(-expm1(-x));}
extern "C" void kernel(double t,double a,double x,double h,double c,double j,
                       double edge,double stim,int n,double *out){
  double u=x*x-1, v=4*c*c*t*t, d=max(0.,u*u-v), r=sqrt(d);
  double b=sqrt(max(0.,1-v)), k=4*.08*.08/(M_PI*M_PI);
  double scale=12*h*h*x*x*r*(u+v/2)*pow(min(1.,d/(edge*u*u)),2);
  double delta=log(1.e7)/n;
  double sum=0;
  for(int i=-1;i<n;i++){
    double p=i<0?0.:.001*exp((i+.5)*delta), E=sqrt(1+p*p);
    if(i>=0 && E>45*max(t,a))break;
    auto glu=[&](double B){
      if(!B)return 0.;
      if(t<1.e-15||!stim)return B*B*B;
      double y=(E-p*B)/(2*t),z=(E+p*B)/(2*t);
      double occ=p==0?nb(y):(lb(z)-lb(y))/(z-y);
      return B*B*B*(1+2*occ);
    };
    double g=k*((1-j)*glu(b)+j*glu(1));
    double L=0.;
    if(scale && t>1.e-15){
      double l=(E*u-p*r)/(2*t), w=p*r/t, e=E/t;
      if(w<1.e-6)L=1/(1+exp(min(710.,l)))-1/(1+exp(min(710.,l+e)));
      else L=(lf(l)-lf(l+w)-lf(l+e)+lf(l+e+w))/w;
    }
    if(i<0){out[0]=g+scale*L;continue;}
    sum+=p*p*p*(g+scale*max(0.,L))*(nb(E/max(t,1.e-30))-nb(E/max(a,1.e-30)));
  }
  out[1]=sum*delta/(2*M_PI*M_PI);
}
