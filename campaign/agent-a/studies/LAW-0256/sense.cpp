#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
inline double sq(double x){return x*x;}
// Six numbers per time. State includes nonlinear (y,p) and optional linear (D,V).
extern "C" int evolve(int L,int lin,double* z,double* out,double* sense){
 int n=40*L,m=n*(lin?6:2),steps=52*L;
 double h=1./L,dt=h/4;
 vector<double> wt(n),b(4*n),u(m),k(m),next(m);
 vector<int> off(4*n);
 int cuts[]={2*L,5*L,n};
 double flux[3]={},residual[3]={},init[3]={};
 for(int i=0;i<n;i++){
   double r=(i+.5)*h;
   wt[i]=r*r;
   for(int t=0;t<4;t++){
     int j=i+(t<2?1:2)*(t%2?-1:1);
     off[4*i+t]=min(n-1,j<0?-j-1:j);
     b[4*i+t]=j>=n?0.:(t<2?4./3.:-1./12.)*(j+.5)/(i+.5)/(h*h);
   }
 }
 auto center=[](double* y){return (9*y[0]-y[1])/8;};
 auto lap=[&](int i,double *a){
   int j=4*i;
   return b[j]*(a[off[j]]-a[i])+b[j+1]*(a[off[j+1]]-a[i])+
          b[j+2]*(a[off[j+2]]-a[i])+b[j+3]*(a[off[j+3]]-a[i]);
 };
 for(int a=0;a<=steps;a++){
  for(int b=0;b<3;b++){
   int j=(2+3*b)*L;
   sense[a*6+2*b]=(z[n+j-1]+z[n+j])/2;
   sense[a*6+2*b+1]=(z[j]-z[j-1])/h;
  }
  double row[]={center(z),center(z+n),lin?center(z+2*n):0.,lin?center(z+3*n):0.,flux[0],flux[1],lin?center(z+4*n):0.,lin?center(z+5*n):0.};
  copy(row,row+8,out+8*a);
  if(a%L==0){
   double E=0;
   for(int i=0,c=0;i<n;i++){
    double e=16*sq(z[i+n])+sq(1-sq(sq(z[i])));
    for(int t=0;t<4;t++){
     int j=4*i+t;
     e+=8*b[j]*sq(z[off[j]]-z[i]);
    }
    E+=wt[i]*e*h;
    if(i+1==cuts[c]){
     if(a==0)init[c]=E;
     residual[c]=max(residual[c],abs(E-init[c]-flux[c])/init[c]);
     c++;
    }
   }
  }
  if(a==steps)break;
  for(int s=0;s<4;s++){
   double *y=s?u.data():z,*p=y+n;
   for(int i=0;i<n;i++){
    double r=sq(y[i]),q=r*r;
    k[i]=p[i];k[i+n]=lap(i,y)+.25*y[i]*r*(1-q);
    if(lin){
     k[i+2*n]=y[3*n+i]; k[i+3*n]=lap(i,y+2*n)+.25*r*(3-7*q)*y[2*n+i];
     k[i+4*n]=y[5*n+i]; k[i+5*n]=lap(i,y+4*n)+.25*r*(3-7*q)*y[4*n+i]+.25*y[i]*(6-42*q)*sq(y[2*n+i]);
    }
   }
   double w=(s==0||s==3?1:2)*dt/6;
   for(int c=0;c<2;c++){
    for(int i=cuts[c]-2;i<cuts[c];i++)for(int t:{0,2}){
     int j=off[4*i+t];
     if(j>=cuts[c])flux[c]+=16*w*h*wt[i]*b[4*i+t]*(p[i]+p[j])*(y[j]-y[i]);
    }
   }
   double d=s==2?dt:dt/2;
   for(int i=0;i<m;i++){
    next[i]=(s?next[i]:z[i])+w*k[i];
    u[i]=z[i]+d*k[i];
   }
  }
  copy(next.begin(),next.end(),z);
 }
 copy(residual,residual+3,out+8*(steps+1));
 copy(init,init+3,out+8*(steps+1)+3);
 return steps;
}
