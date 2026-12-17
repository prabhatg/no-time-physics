#include <cmath>
#include <algorithm>
using namespace std;
double nb(double x){return x>700?0:1/expm1(x);}
double lf(double x){return log1p(exp(-x));}
double lb(double x){return log(-expm1(-x));}
extern "C" void kernel(double t,double a,double x,double c,double h,int n,double *out){
  double b=sqrt(max(0.,1-t*t)), k=4*.08*.08/(M_PI*M_PI);
  double l=sqrt(max(0.,1-4*(x*x+c*c*t*t)));
  double delta=log(1.e7)/n;
  double sum=0;
  for(int i=-1;i<n;i++){
    double p=i<0?0.:.001*exp((i+.5)*delta), E=sqrt(1+p*p);
    if(i>=0 && E>45*max(t,a))break;
    auto corr=[&](double B,bool bose){
      if(!B)return 0.;
      if(t<1.e-15)return B*B*B;
      double y=(E-p*B)/(2*t),z=(E+p*B)/(2*t);
      double occ=bose?(p==0?nb(y):(lb(z)-lb(y))/(z-y)):
        (p==0?-1/(1+exp(min(y,710.))):(lf(z)-lf(y))/(z-y));
      return B*B*B*(1+2*occ);
    };
    double g=k*corr(b,true)+8*x*x*h*h*corr(l,false);
    if(i<0){out[0]=g;continue;}
    sum+=p*p*p*g*(nb(E/max(t,1.e-30))-nb(E/max(a,1.e-30)));
  }
  out[1]=sum*delta/(2*M_PI*M_PI);
}
