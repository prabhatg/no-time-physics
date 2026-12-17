#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
inline double sq(double x){return x*x;}
extern "C" void integrate(int n,int stride,int steps,double h,double *ini,double *samples,double *hist){
 // Uniform spherical volumes, no flux at 0 or outer wall
 vector<double> wt(n),left(n),right(n),u(2*n),k(2*n),z(2*n);
 double dt=.5/stride;int cuts[]={8,24,48,96,144,200,840};
 double flux[7]={};
 for(int i=0;i<n;i++){
   wt[i]=(i*i+i+1./3)*h*h;
   left[i]=i*i/wt[i];right[i]=(i==n-1?0:(i+1)*(i+1)/wt[i]);
 }
 for(int j=0;j<=steps;j++){
  int b8=8*stride;
  double row8[]={ini[0],ini[n],ini[b8],ini[b8]-ini[b8-1],ini[n+b8]+ini[n+b8-1],right[0]*(ini[1]-ini[0])};
  copy(row8,row8+6,hist+6*j);
  if(j%stride==0){
   double E=0,D=0,U=0,K=0,vol=0,mx=-INFINITY,mn=INFINITY;
   double *dest=samples+j/stride*7*10;
   for(int i=0,c=0;i<n;i++){
     K+=16*wt[i]*sq(ini[n+i]);U+=wt[i]*sq(1-sq(sq(ini[i])));vol+=wt[i];
     if(i<n-1)D+=8*sq((i+1)*(ini[i+1]-ini[i]));
     if(i>0) D+=8*sq(i*(ini[i]-ini[i-1]));
     mx=max(mx,ini[i]);mn=min(mn,ini[i]);
     if(i+1==cuts[c]*stride){
       E=K+D+U;
       double row[]={E/vol,(K-D/3-U)/vol,K/vol,D/vol,U/vol,flux[c]/vol,mn,mx,ini[i],ini[n+i]};
       copy(row,row+10,dest+c*10);c++;
     }
   }
  }
  if(j==steps)break;
  for(int s=0;s<4;s++){
    double *y=s?u.data():ini,*p=y+n;
    k[0]=p[0];
    for(int i=0;i<n;i++){
      double l=left[i]*(y[max(0,i-1)]-y[i])+right[i]*(y[min(n-1,i+1)]-y[i]),cube=y[i]*y[i]*y[i];
      k[i]=p[i];k[i+n]=l+.25*cube*(1-cube*y[i]);
    }
    double a=dt*(s==0||s==3?1:2)/6.;
    for(int c=0;c<6;c++){
      int i=cuts[c]*stride;
      flux[c]+=a*16.*i*i*(p[i-1]+p[i])*(y[i]-y[i-1]);
    }
    double b=s==2?dt:dt/2;
    for(int i=0;i<2*n;i++){
      z[i]=(s?z[i]:ini[i])+a*k[i];
      u[i]=ini[i]+b*k[i];
    }
  }
  copy(z.begin(),z.end(),ini);
 }
}
