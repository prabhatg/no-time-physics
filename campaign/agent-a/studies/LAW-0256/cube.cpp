#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
inline double sq(double a){return a*a;}
constexpr double mi=10.7819495619,V=1180484.28888,G=1500.,M=2.435e18;
const double H=G*G/(sqrt(3.)*M*mi),width=mi*mi/(64*M_PI*V*V);
// Periodic fourth-order space. Kick with centered linear drag at frozen field.
extern "C" void evolve(int n,double dx,int sub,int ns,double* data,double* log){
 const int l=n*n*n,stride=n+4,plane=n*stride;
 vector<double> field(stride*(n*n+4)),vel(data+l,data+2*l);
 double *y=field.data()+2*stride+2,*p=vel.data();
 for(int i=0;i<n*n;i++)copy_n(data+i*n,n,y+stride*i);
 auto ghost=[&](){
  for(int i=0;i<n*n;i++){
   double *a=y+i*stride;
   a[-2]=a[n-2];a[-1]=a[n-1];a[n]=a[0];a[n+1]=a[1];
  }
 };
 const double c=1/(12*dx*dx);
 auto lap=[&](const double *a,int i){
  int u=i%n,v=i/n;
  return c*(16*((a[-1]+a[1])+(a[((u+1)%n-u)*stride]+a[((u-1+n)%n-u)*stride])+ (a[((v+1)%n-v)*plane]+a[((v-1+n)%n-v)*plane]))-90*a[0]
      -((a[-2]+a[2])+(a[((u+2)%n-u)*stride]+a[((u-2+n)%n-u)*stride])+(a[((v+2)%n-v)*plane]+a[((v-2+n)%n-v)*plane])));
 };
 auto drift=[&](double s){
  for(int i=0;i<n*n;i++){
    double *__restrict a=y+stride*i, *__restrict b=p+n*i;
    for(int j=0;j<n;j++)a[j]+=s*b[j];
  }
 };
 auto kick=[&](double s){
  ghost();
  for(int i=0;i<n*n;i++){
   double *__restrict a=y+stride*i, *__restrict b=p+n*i;
   for(int j=0;j<n;j++){
    const double v=a[j],u=v*v*v,drag=s*.5*(3*H+width*u*u);
    b[j]=((1-drag)*b[j]+s*(lap(a+j,i)+.25*u*(1-u*v)))/(1+drag);
   }
  }
 };
 const double d=.5/sub,A=1/(2-cbrt(2.)),B=1-2*A;
 for(int step=0;step<=ns;step++){
  ghost();
  double u=0,k=0,g=0,q=0,e=0,m=0,w=0,minus=0,plus=0,active=0,high=0,lo=2,hi=-2,drag=0,heat=0;
  for(int i=0;i<n*n;i++)for(int j=0;j<n;j++){
   const double *a=y+i*stride+j;
   const double x=*a,v=p[i*n+j],z=x*x,b=z*z,h6=b*z;
   u+=sq(1-b);k+=16*v*v;g-=16*x*lap(a,i);q+=z;e+=b*b;w+=x*v;m+=x;
   drag+=(3*H+width*h6)*x*v;heat+=32*width*h6*v*v;
   minus+=x<-.8;plus+=x>.8;active+=abs(x)>.5;high+=abs(x)>1.3;
   lo=min(lo,x);hi=max(hi,x);
  }
  double vals[]={u/l,k/l,g/l,q/l,e/l,w/l,m/l,minus/l,plus/l,active/l,high/l,lo,hi,drag/l,heat/l};
  copy_n(vals,15,log+15*step);
  if(step==ns)break;
  drift(d*A/2);
  for(int h=0;h<sub;h++){
   kick(d*A);drift(d*(A+B)/2);kick(d*B);drift(d*(A+B)/2);kick(d*A);
   drift(d*A*(h+1==sub?.5:1.));
  }
 }
 for(int i=0;i<n*n;i++)copy_n(y+i*stride,n,data+i*n);
 copy_n(p,l,data+l);
}
