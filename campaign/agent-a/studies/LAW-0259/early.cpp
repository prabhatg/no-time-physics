#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
inline double sq(double x){return x*x;}
constexpr double mi=10.7819495619,V=1180484.28888,G=1500.,M=2.435e18;
const double H=G*G/(sqrt(3.)*M*mi),width=mi*mi/(64*M_PI*V*V);
extern "C" int march(int n,double k0,int order,double cap,double end,double t0,double damp,
 double* z,const double* A,const double* W,double*,double*){
 const int l=n*n, dim=4*l;
 vector<int> index(12*l);
 for(int i=0;i<l;i++){
   int stride=1;
   for(int j=0;j<2;j++,stride*=n)
    for(int a=0;a<4;a++){
     int u=i/stride%n,off=(a%2?-1:1)*(1+a/2);
     index[12*i+j*4+a]=i+stride*((u+n+off)%n-u);
    }
 }
 double dx2=sq(k0*n/(2*M_PI)),c1=(order==4?4./3.:1.)*dx2,c2=(order==4?-1./12.:0)*dx2;
 vector<double> buf(dim),der(12*dim);
 auto lap=[&](const double* y,int i){
   double a=0,b=0;
   for(int j=0;j<2;j++){
     auto u=&index[12*i+4*j];
     a+=(y[u[0]]-y[i])+(y[u[1]]-y[i]);b+=(y[u[2]]-y[i])+(y[u[3]]-y[i]);
   }
   return c1*a+c2*b;
 };
 auto rhs=[&](const double* y,double* f){
   for(int i=0;i<l;i++){
    double q=y[i]*y[i]+y[i+2*l]*y[i+2*l],b=q*q,g=3*H+width*b*q*damp;
    for(int j:{0,2*l}){
      f[i+j]=y[i+j+l];
      f[i+j+l]=lap(y+j,i)+.25*q*(1-b)*y[i+j]-g*y[i+j+l];
    }
   }
 };
 int count=0;double t=t0;
 for(;count<50000;count++){
  if(t>=end)return count;
  double maxy=0,ma=0;
  for(int i=0;i<l;i++){
    maxy=max(maxy,sq(z[i])+sq(z[i+2*l]));ma=max(ma,sq(z[i+l])+sq(z[i+3*l]));
  }
  double step=min(1.,cap/(.035+maxy+sqrt(sqrt(ma))));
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
