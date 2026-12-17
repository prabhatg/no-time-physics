// Homogeneous finite tower, Strang splitting drift and frozen-y exact rotations.
#include <cmath>
#include <vector>
#include <cstdio>
#include <algorithm>
using namespace std;
double sq(double x){return x*x;}
void run(double dx,int top,double h) {
 const double t0=-55.1436761402;int n=lround(top/dx);
 vector<double> C(n),S(n),w(n),c(n),s(n),a(n),b(n);
 for(int i=0;i<n;i++){
  double r=dx*(i+.5);
  w[i]=.6*dx/M_PI/(1+sq(r/100));
  c[i]=cos(r*h);s[i]=sin(r*h);
  a[i]=s[i]*w[i]/r;b[i]=(c[i]-1)*w[i]/r;
 }
 double y=.05,p=y*y*sqrt(2-sq(y*y))/4;
 double err=0,hit=-999,late=0,echo=0,peak=-999,res=0,pt=0,TT=0,ff=0;
 int steps=lround((150-t0)/h), stride=lround(.04/h);
 for(int j=1;j<=steps;j++){
  double F=.25*sq(y*y);
  y+=p*h/2;
  double mid=.25*sq(y*y),df=mid-F;
  double impulse=0;
  for(int i=0;i<n;i++){
   double X=C[i]+df,Y=S[i];
   impulse+=a[i]*X+b[i]*Y;
   C[i]=c[i]*X-s[i]*Y;
   S[i]=s[i]*X+c[i]*Y;
  }
  p+=y*y*y*(h*(.25-mid)-impulse);
  y+=p*h/2;
  double d2=.25*sq(y*y)-mid;
  for(double &v:C)v+=d2;
  if(j%stride&&j!=steps)continue;
  double t=t0+j*h,U=0,K=0;
  for(int i=0;i<n;i++){U+=w[i]*sq(C[i]);K+=w[i]*sq(S[i]);}
  res=16*p*p+sq(1-sq(y*y));pt=16*(K-U);TT=16*(K+U);ff=t;
  err=max(err,abs(res+TT-1));
  if(TT>.99&&hit<0)hit=t;
  if(t>30){
   late=max(late,res);
   if(abs(pt)>abs(echo)){echo=pt;peak=t;}
  }
 }
 printf("%.5g %d %d %.3g %.8g %.8g %.9g %.9g %.9g %.9g %.9g %.9g %.9g\n",dx,n,top,h,hit,ff,TT,res,pt,late,echo,peak,err);
}
int main(){
 puts("step_mass count cutoff dt onset99 t_end tower scalar pressure max_scalar_after30 largest_signed_pressure_after30 at max_error");
 for(double d:{.01,.03,.05})for(int cut:{30,60})for(double h:{.02,.01,.005})run(d,cut,h);
 run(.01,120,.005);
}
