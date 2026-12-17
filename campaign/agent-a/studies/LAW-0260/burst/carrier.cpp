#include <algorithm>
#include <complex>
#include <iostream>
#include <iomanip>
#include <cmath>
using namespace std;
using C=complex<double>;
const double G=1552498.707,M=2.435e18,f=sqrt(M*.938272),W=G*G/f,L=9.906731731e-13,A=pow(2.,.25);
struct mode {
  double p,y;
  C a,b;
  double x(double w){return A/cosh(w);}
  double m(double r){return f*r*(L+y*r*r);}
  double D(double r){return 2*W*r*sqrt(1+(r/A)*(r/A));}
  void init(double r){
    double t=.5*atan2(p,m(r));
    a=-sin(t);b=cos(t);
  }
  void evolve(double j,double k){
    double t=hypot(j,k);
    double h=cos(t),u=sin(t)/t;
    C l=C(0,-u);
    C tmp=h*a+l*(j*a+k*b);
    b=h*b+l*(k*a-j*b);a=tmp;
  }
  double advance(double start,double stop,int res){
    double w=start,alpha=(3+2*sqrt(3.))/12,beta=.5-alpha,g=.5-sqrt(3.)/6;
    while(w<stop){
      double r=x(w);
      double h=min({stop-w,0.035/res,.9*D(r)/hypot(p,m(r))/res});
      double ra=x(w+h*g),rb=x(w+h*(1-g)),da=h/D(ra),db=h/D(rb);
      double ja=m(ra)*da,jb=m(rb)*db,ka=p*da,kb=p*db;
      evolve(alpha*ja+beta*jb,alpha*ka+beta*kb);
      evolve(beta*ja+alpha*jb,beta*ka+alpha*kb);
      w+=h;
    }
    double t=.5*atan2(p,m(x(stop)));
    return norm(cos(t)*a+sin(t)*b);
  }
};
int main(){
  cout<<setprecision(11);
  for(double y:{1e-3,1e-4,1e-5,1e-6,6000/f-L,3000/f-L})
  for(int res:{1,2,3}){
    int N=res==1?100:200;
    for(int i=0;i<=N;i++){
      double p=.1*pow(10.,6.*i/N);
      double r0=(res==3?.0001:.0002);
      mode z{p,y,0,0};z.init(r0);
      double w=-acosh(A);
      double one=z.advance(-acosh(A/r0),w,res);
      double end=z.advance(w,0,res);
      double trip=4*pow(imag(z.a*conj(z.b)),2);
      cout<<y<<" "<<res<<" "<<p<<" "<<one<<" "<<end<<" "<<trip<<" "<<abs(norm(z.a)+norm(z.b)-1)<<"\n";
    }
  }
}
