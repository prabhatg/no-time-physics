#include <array>
#include <cmath>
#include <algorithm>
using namespace std;
using Vec=array<double,3>;
Vec operator+(Vec a,Vec b){for(int i=0;i<3;i++)a[i]+=b[i];return a;}
Vec operator-(Vec a,Vec b){for(int i=0;i<3;i++)a[i]-=b[i];return a;}
Vec operator*(double x,Vec a){for(auto &v:a)v*=x;return a;}
double dot(Vec a,Vec b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
double norm(Vec a){return dot(a,a);}
constexpr double g=.3,pi=3.14159265358979323846;
const double D=106.75*pi*pi*pow(170.,4)/30,scale=sqrt(D),k=sqrt(2.)*1500*1500/(2*.005*2.435e18);
struct Cell{
 Vec e[2],b[2];double n[2]={},heat=0,birth=0;
 void grow(double dt){
  double a=cosh(dt),s=sinh(dt);
  for(int i=0;i<2;i++){
   Vec v=e[i],w=b[1-i];e[i]=a*v+s*w;b[1-i]=a*w+s*v;
  }
 }
 void back(double dt,double anomaly,double m){
  for(int i=0;i<2;i++){
    auto &v=e[i];auto w=b[i];
    double E=norm(v),B=norm(w),S=dot(v,w);
    if(anomaly>0 && B>0){
      v=v+(expm1(-dt*anomaly*B)*S/B)*w;
      heat+=(E-norm(v))/2;continue;
    }
    if(m<=0||E<1e-32)continue;
    double delta=E-B,F=hypot(delta,2*S),el=delta>0?(F+delta)/2:(F>0?2*S*S/(F-delta):0);
    if(el>0){
      double arg=pi*m*m/(g*scale*sqrt(el));
      if(arg<300){
       double r=pi*abs(S)/el;
       double dn=dt*2*g*g*g*scale*el/(4*pi*pi*pi*k*k)*(r<1e-6?1:r/tanh(r))*exp(-arg);
       double cost=dn*m*k/(g*scale);
       if(2*cost>E)dn*=E/(2*cost);
       n[i]+=dn;cost=min(cost,E/2);birth+=cost;
       v=sqrt(max(0.,1-2*cost/E))*v;
      }
    }
    E=norm(v);
    // Scattering response evaluated with frozen RMS scale over this step.
    v=exp(-dt*n[i]/sqrt(E+B+1.e-4))*v;
    heat+=(E-norm(v))/2;
  }
 }
};
extern "C" void run(int count,int steps,double anomaly,double mass,double*data,double*out){
 for(int j=0;j<count;j++){
  Cell c;
  for(int i=0;i<2;i++)for(int l=0;l<3;l++)
    c.e[i][l]=c.b[1-i][l]=data[6*j+3*i+l]*exp(-6.)/sqrt(6.);
  for(int t=0;t<=6*steps;t++){

   double *p=out+3*t;
   p[0]+=dot(c.e[0],c.b[1])+dot(c.e[1],c.b[0]);
   p[2]+=c.heat+c.birth;
   for(int i=0;i<2;i++){
    double S=dot(c.e[i],c.b[i]);p[1]+=6*S*S;p[2]+=(norm(c.e[i])+norm(c.b[i]))/2;
   }
   if(t==6*steps)break;
   c.grow(.5/steps);c.back(1./steps,anomaly,mass);c.grow(.5/steps);
  }
 }
}
