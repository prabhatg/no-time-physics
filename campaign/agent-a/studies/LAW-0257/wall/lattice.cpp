// Periodic transverse rows, x boundary sign parity t=1 or -1.
// Fourth-order stencil and triple Verlet composition as in LAW-0256.
#include <vector>
#include <algorithm>
#include <cmath>
using namespace std;
inline double sq(double a){return a*a;}
extern "C" void run(int n,int t,int sub,double delta,double* src,double* log){
 int s=n+4,b=n*s,V=n*n*n;
 double h=60./n,c=1/(12*h*h),dt=1./sub;
 vector<double> field(n*b),vel(src+V,src+2*V);
 double* f=field.data()+2,*p=vel.data();
 for(int i=0;i<n*n;i++)copy_n(src+i*n,n,f+i*s);
 auto drift=[&](double d){
  for(int i=0;i<n*n;i++){
   double* __restrict a=f+i*s;
   const double* __restrict v=p+i*n;
   for(int j=0;j<n;j++)a[j]+=d*v[j];
  }
 };
 auto ghost=[&](){
  for(int i=0;i<n*n;i++){
   double* a=f+i*s;
   a[-2]=t*a[n-2];a[-1]=t*a[n-1];a[n]=t*a[0];a[n+1]=t*a[1];
  }
 };
 auto sec=[&](const double *a,int d,int e,int g,int j){
  return c*(16*(a[d]+a[e])-30*(*a)-(a[g]+a[j]));
 };
 auto kick=[&](double d){
   ghost();
   for(int i=0;i<n*n;i++){
    int y=i%n,z=i/n;
    double* __restrict v=p+i*n;
    const double* __restrict a=f+i*s;
    auto dy=[&](int e){return ((y+n+e)%n-y)*s;};
    auto dz=[&](int e){return ((z+n+e)%n-z)*b;};
    for(int j=0;j<n;j++){
     const double* u=a+j;double x=*u,r=x*x*x;
     double lap=sec(u,1,-1,2,-2)+sec(u,dy(1),dy(-1),dy(2),dy(-2))+sec(u,dz(1),dz(-1),dz(2),dz(-2));
     v[j]+=d*(lap+.25*r*(1-r*x)-7*delta/64*r*r*(x-1));
    }
   }
 };
 auto read=[&](double* out){
  double U=0,K=0,X=0,Y=0,Z=0,J=0,neg=0,deep=0,links=0,rows=0,A=0,D=0,flux=0,M=0;
  ghost();
  for(int i=0;i<n*n;i++){
   int y=i%n,z=i/n;bool cross=false;
   auto dy=[&](int e){return ((y+n+e)%n-y)*s;};
   auto dz=[&](int e){return ((z+n+e)%n-z)*b;};
   double rowMax=0;
   for(int j=0;j<n;j++){
    const double* u=f+i*s+j;double x=u[0],v=p[i*n+j],r=sq(sq(x));
    double dx=(8*(u[1]-u[-1])-(u[2]-u[-2]))/(12*h);
    double Xx=-16*x*sec(u,1,-1,2,-2);
    double Yy=-16*x*sec(u,dy(1),dy(-1),dy(2),dy(-2));
    double Zz=-16*x*sec(u,dz(1),dz(-1),dz(2),dz(-2));
    double potential=sq(1-r)+delta*(1-8*x*x*x*r+7*r*r)/16;
    double kinetic=16*v*v;
    U+=potential;K+=kinetic;X+=Xx;Y+=Yy;Z+=Zz;
    if(j>=n/2)J-=32*v*dx;
    if(j==0||j==n/2)flux+=(j==0?-1:1)*(kinetic+16*dx*dx-Yy-Zz-potential);
    neg+=x<0;deep+=x<-.8;
    auto jump=[](double a,double q){return (a<0)!=(q<0);};
    links+=jump(x,u[1])+jump(x,u[dy(1)])+jump(x,u[dz(1)]);
    cross|=jump(x,u[1]);
    rowMax=max(rowMax,abs(x));A=max(A,abs(x));D=max(D,abs(x-u[1]));
   }
   rows+=cross;M+=rowMax>=.84;
  }
  double vals[]={U/V,K/V,X/V,Y/V,Z/V,J*h/(n*n),neg/V,deep/V,links/(n*n),rows/(n*n),M/(n*n),A,D,flux/(n*n)};
  copy_n(vals,14,out);
 };
 double a=1/(2-cbrt(2.)),g=1-2*a;
 for(int k=0;k<=50;k++){
  read(log+14*k);
  if(k==50)break;
  drift(dt*a/2);
  for(int j=0;j<sub;j++){
   kick(a*dt);drift((a+g)*dt/2);kick(g*dt);drift((a+g)*dt/2);kick(a*dt);
   drift(dt*a*(j+1<sub?1:.5));
  }
 }
}
