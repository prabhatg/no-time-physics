#include <algorithm>
#include <cmath>
#include <vector>
#include <cstdio>
using namespace std;
inline double sq(double x){return x*x;}
inline constexpr int ns=29;
extern "C" int solve(int n,double k0,double c,double sigma,double cap,double t,double end,double *z,double* log,double* events){
 double r=n*k0/(2*M_PI),H=sq(1500.)/(sqrt(3.)*2.435e18*10.7819495619);
 int d=6*n+10,m=n+4;
 vector<double> stages(12*d),buf(d),fields(m*5);
 vector<int> state(n);
 auto *k=stages.data();
 auto* u=buf.data();
 auto* y=fields.data()+2;
 auto* ex=y+m;auto* ey=ex+m;auto* fx=ey+m;auto* fy=fx+m;
 auto deriv=[&](double* v,int i){return r/12*(8*(v[i+1]-v[i-1])-(v[i+2]-v[i-2]));};
 auto lap=[&](int i){return r*r/12*(16*((y[i+1]-y[i])+(y[i-1]-y[i]))-((y[i+2]-y[i])+(y[i-2]-y[i])));};
 auto rhs=[&](double* __restrict a,double* __restrict b){
  double loss=0,heat=0,work=0,vir=0,y8=0,yp=0,abswork=0;
  for(int i=0;i<n;i++){
   double x=a[i],p=a[i+n],bx=a[i+2*n],by=a[i+3*n],s=c*x*x*x,L=s*x/4;
   y[i]=x;
   ex[i]=a[i+4*n]-L*bx; ey[i]=a[i+5*n]-L*by;
   fx[i]=L*ex[i]-bx;fy[i]=L*ey[i]-by;
   double force=s*(ex[i]*bx+ey[i]*by);
   b[i]=p;
   b[i+n]=.25*x*x*x*(1-sq(sq(x)))+force-3*H*p;
   loss+=96*H*p*p;heat+=32*sigma*(sq(ex[i])+sq(ey[i]));work-=32*force*p;vir+=32*force*x;y8+=sq(sq(sq(x)));yp+=32*x*p;abswork+=32*abs(force*p);
  }
  for(double *v:{y,ex,ey,fx,fy}){
   v[-2]=v[n-2];v[-1]=v[n-1];v[n]=v[0];v[n+1]=v[1];
  }
  double tr=0,grad=0,rad=0;
  for(int i=0;i<n;i++){
   double L=lap(i);
   b[i+n]+=L;
   b[i+2*n]=-deriv(ey,i); b[i+3*n]=deriv(ex,i);
   b[i+4*n]=-deriv(fy,i)-sigma*ex[i];b[i+5*n]=deriv(fx,i)-sigma*ey[i];
   grad-=16*y[i]*L;
   tr+=4*sq(1-sq(sq(y[i])))-32*sq(a[i+n]);
   rad+=16*(sq(ex[i])+sq(ey[i])+sq(a[i+2*n])+sq(a[i+3*n]));
  }
  b[6*n]=loss/n;b[6*n+1]=heat/n;b[6*n+2]=work/n;
  b[6*n+3]=(tr+2*grad)/n;b[6*n+4]=grad/n;b[6*n+5]=rad/n;b[6*n+6]=vir/n;b[6*n+7]=y8/n;b[6*n+8]=yp/n;b[6*n+9]=abswork/n;
 };
 double next=t,E0=0,G0=0,peak=0,error=0,gwerr=0;
 int cnt=0;
 for(int steps=0;steps<50000;steps++){
  rhs(z,k);
  double mx=0,p=0,avg=0,y2=0,miny=2,maxy=-2,K=0,U=0,plus=0,minus=0;
  for(int i=0;i<n;i++){
   double x=z[i],v=z[i+n],q=abs(x);
   mx=max(mx,q);miny=min(miny,x);maxy=max(maxy,x);p=max(p,abs(v));
   avg+=x;y2+=x*x;K+=16*v*v;U+=sq(1-sq(sq(x)));
   plus+=x>.8;minus+=x<-.8;
   if(t>10){
    if(q<.4)state[i]=1;
    if(state[i]&&q>.8){
     int j=events[i]++;
     if(j<32){events[n*(2*j+1)+i]=t;events[n*(2*j+2)+i]=x>0?1:-1;}
     state[i]=0;
    }
   }
  }
  double *I=z+6*n;
  K/=n;U/=n;avg/=n;
  double D=k[6*n+4],R=k[6*n+5],T=k[6*n+3],E=U+K+D+R+I[0]+I[1];
  if(!steps){E0=E;G0=R;}
  peak=max(R+I[1],peak);error=max(error,abs(E-E0));gwerr=max(gwerr,abs(R+I[1]-I[2]-G0));
  double ymax=events[65*n];
  if(t>20 && !ymax && maxy>=.25){
   int i=max_element(z,z+n)-z;
   events[65*n]=t;events[65*n+1]=i;events[65*n+2]=-lap(i)/z[n+i];events[65*n+3]=z[i];
  }
  if(events[65*n]>0){
   int i=events[65*n+1];double x=z[i],v=z[n+i];
   if(!events[65*n+4]&&x>1){
     events[65*n+4]=t;
   }
   if(events[65*n+4]&&!events[65*n+5]&&x<=1){
     events[65*n+5]=t;
     events[65*n+6]=1-16*v*v-sq(1-sq(x*x));
   }
  }
  if(t>=next||t>=end){
   if(cnt>=4096)return -1;
   double rec[]={t,avg,sqrt(max(0.,y2/n-avg*avg)),miny,maxy,U,K,D,R,T,plus/n,minus/n,
                 I[0],I[1],I[2],I[3],I[4],I[5],peak,error,gwerr,E,G0,double(steps),I[6],I[7],I[8],I[9],k[6*n+8]};
   copy(rec,rec+ns,log+ns*cnt++);
   next=t+(t<30?.25:1.);
  }
  if(t>=end)return cnt;
  double dt=min({cap/r,cap/(.035+mx*mx+sqrt(p)),end-t});
#include "advance.h"
 }
 return -2;
}
