#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
inline double sq(double x){return x*x;}
constexpr double mi=10.7819495619,V=1180484.28888,G=1500.,M=2.435e18;
const double H=G*G/(sqrt(3.)*M*mi),width=mi*mi/(64*M_PI*V*V);
extern "C" int march(int n,double k0,int order,double cap,double end,double t0,double damp,
 double* z,const double* A,const double* W,double* log,double* after){
 const int l=n*n*n, dim=2*l+2;
 vector<int> index(12*l);
 for(int i=0;i<l;i++){
   int stride=1;
   for(int j=0;j<3;j++,stride*=n)
    for(int a=0;a<4;a++){
     int u=i/stride%n,off=(a%2?-1:1)*(1+a/2);
     index[12*i+j*4+a]=i+stride*((u+n+off)%n-u);
    }
 }
 double dx2=sq(k0*n/(2*M_PI)),c1=(order==4?4./3.:1.)*dx2,c2=(order==4?-1./12.:0)*dx2;
 vector<double> buf(dim),der(12*dim);
 auto lap=[&](const double* y,int i){
   double a=0,b=0;
   for(int j=0;j<3;j++){
     auto u=&index[12*i+4*j];
     a+=(y[u[0]]-y[i])+(y[u[1]]-y[i]);b+=(y[u[2]]-y[i])+(y[u[3]]-y[i]);
   }
   return c1*a+c2*b;
 };
 auto rhs=[&](const double* y,double* f){
   double loss=0,heat=0;
   for(int i=0;i<l;i++){
    double p=y[i+l],q=y[i],b=q*q*q,g=width*b*b*damp;
    f[i]=p;f[i+l]=lap(y,i)+.25*b*(1-q*b)-(3*H+g)*p;
    heat+=32*g*p*p;loss+=96*H*p*p;
   }
   f[2*l]=heat/l;f[2*l+1]=loss/l;
 };
 int count=0;double t=t0,prev=0,next=t0;
 for(int steps=0;steps<50000;steps++){
  double maxy=0,ma=0;
  for(int i=0;i<l;i++){maxy=max(maxy,abs(z[i]));ma=max(ma,abs(z[i+l]));}
  double step=min(1.,cap/(.035+maxy*maxy+sqrt(ma)));
  bool hit=prev>.1 && z[0]<=.1 && t>0;
  if(t>=next||t>=end||hit){
    long double mu=0,k=0,u=0,g=0,y2=0,y4=0,mom=0,en=0,e2=0,corr=0,absneg=0;
    double over=0,neg=0,mi0=10;
    for(int i=0;i<l;i++){
     double y=z[i],v=z[i+l],b=sq(y*y),e=16*v*v+b*(b-2);
     mu+=y;y2+=y*y;y4+=b;mom+=v;k+=16*v*v;u+=sq(1-b);
     g-=16*y*lap(z,i);en+=e;e2+=e*e;over+=e>0;neg+=y<0;mi0=min(mi0,y);
     corr+=e*after[i];absneg+=y<0?y*y:0.;
    }
    if(count>=4096)return -1;
    if(hit)for(int i=0;i<l;i++)after[l+i]=16*sq(z[i+l])+sq(sq(z[i]))*(sq(sq(z[i]))-2);
    double v[]={t,double(mu/l),sqrt(max(0.,double(y2/l-sq(mu/l)))),double(mom/l),double(k/l),double(g/l),double(u/l),double(y4/l),z[2*l],z[2*l+1],double(en/l),sqrt(max(0.,double(e2/l-sq(en/l)))),over/l,neg/l,mi0,maxy,double(corr/l),double(absneg/l),double(hit)};
    copy(v,v+19,log+19*count++);
    next=t+(abs(t)<6?.04:(t<40?.25:1.));
  }
  prev=z[0];
  if(t>=end)return count;
  step=min(step,end-t);
  rhs(z,der.data());
  for(int s=1;s<=12;s++){
   auto co=s==12?W:A+s*12;
   copy(z,z+dim,buf.begin());
   for(int j=0;j<s;j++)if(co[j]!=0){
     double a=step*co[j];
     for(int i=0;i<dim;i++)buf[i]+=a*der[dim*j+i];
   }
   if(s<12)rhs(buf.data(),der.data()+dim*s);
  }
  copy(buf.begin(),buf.end(),z);t+=step;
 }
 return -2;
}
