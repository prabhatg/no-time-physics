#include <cmath>
#include <vector>
#include <cstdio>
#include <algorithm>
#include <cassert>
using namespace std;
const double M=2.435e18,f=sqrt(M*.938272),eps=f/(sqrt(6)*M),m0=.0755*.0755/f;
struct B{double N,T,s,H,b,x,y;};
struct Y{double q,p,u,v,r,w;};
Y add(Y a,double t,Y d){
 return {a.q+t*d.q,a.p+t*d.p,a.u+t*d.u,a.v+t*d.v,a.r+t*d.r,a.w+t*d.w};
}
vector<B> a(90001);
double dN,ratio;
B at(double n){
 double z=n/dN;
 int j=clamp((int)z,1,int(a.size())-3);
 double h=z-j;
 auto interp=[&](double B::*k){
   double d=a[j+1].*k-a[j].*k, b=.5*(a[j+1].*k-a[j-1].*k),c=.5*(a[j+2].*k-a[j].*k);
   return a[j].*k+h*(b+h*((3*d-2*b-c)+h*(b+c-2*d)));
 };
 return {n,interp(&B::T),interp(&B::s),interp(&B::H),interp(&B::b),interp(&B::x),interp(&B::y)*ratio};
}
void run(double T0,double offset,int steps,double kappa=0,int spectator=0,double gain=1){
 ratio=gain;
 auto it=lower_bound(a.begin(),a.end(),T0,[](const B& b,double t){return b.T>t;});
 double n=it->N;
 if(T0<2500){double lo=n-dN,hi=n;for(int l=0;l<40;l++){double m=.5*(lo+hi);if(at(m).T>T0)lo=m;else hi=m;}n=hi;}
 B c=at(n);
 double n0=n,o0=sqrt(hypot(c.x,c.y)),H0=c.H,q=kappa*o0;
 Y y={offset-M_PI/2,0,1,0,0,q};
 double scale=q*H0/(2*M_PI*f);
 double peak=0,err=0,flag=0,F=0,mr=0,Max=0;
 long cnt=0;
 while(n<a.back().N-1e-14 && (q==0||c.T>160)){
   double o=sqrt(hypot(c.x,c.y));
   double k=q==0?0:q*H0*exp(n0-n)/c.H;
   double h=min(a.back().N-n,1./(steps*max({o+abs(y.p),k,30.})));
   if(q>0){
      double amp=scale*hypot(y.u,y.r);peak=max(peak,amp);
      if(amp>=1){flag=c.T;break;}
   }
   auto rate=[&](B g,Y z){
     double C=cos(z.q),S=sin(z.q);
     double W=0;
     if(q>0){double p=q*H0*exp(n0-g.N)/g.H; W=p*p+(spectator?0:g.x*C-g.y*S);}
     return Y{z.p,-g.b*z.p-g.x*S-g.y*C,z.v,-g.b*z.v-W*z.u,z.w,-g.b*z.w-W*z.r};
   };
   B m=at(n+h/2),e=at(n+h);
   Y A=rate(c,y),D=rate(m,add(y,h/2,A)),E=rate(m,add(y,h/2,D)),G=rate(e,add(y,h,E));
   y=add(add(add(add(y,h/6,A),h/3,D),h/3,E),h/6,G);
   c=e;n+=h;
   if(!(cnt++%100)){
     Max=max(Max,(.5*y.p*y.p+2*o*o)*f*f/(3*M*M));
   }
 }
 if(q>0){
   printf("mode %d %.4g %d %.7g %.7g %.7g\n",steps,kappa,spectator,scale,peak,flag);return;
 }
 B l=at(n-1.e-6),r=at(n+1.e-6);
 double o=sqrt(hypot(c.x,c.y)),delta=y.q+atan2(c.y,c.x),dp=y.p+(atan2(r.y,r.x)-atan2(l.y,l.x))/2.e-6;
 double u=pow(sin(delta/2),2)+pow(dp/(2*o),2);
 assert(u<1);
 // series for libration action relative error O(u^3); keep complete integrals for large amplitudes
 double J=u<1.e-4?2*u*(1+u/8+3*u*u/64):8/M_PI*(comp_ellint_2(sqrt(u))-(1-u)*comp_ellint_1(sqrt(u)));
 F=J*f*f*o*c.H*m0/(c.s*.44e-9);
 printf("cold %d %.9g %.8g %.3g %.8g %.8g %.8g %.8g %.8g\n",steps,T0,offset-M_PI/2,gain,o0,u,J,F,Max);
}
#ifndef LINE
int main(){
 puts("cold steps T_i theta_i traceFactor mEff/H_i sin2 action F envelope");
 puts("mode steps q spectator seed peak flagAtT");
 for(auto name:{"base.bin","high.bin","low.bin"}){
   FILE* in=fopen(name,"rb"); assert(in);
   assert(fread(a.data(),sizeof(B),a.size(),in)==a.size());fclose(in);
   puts(name);dN=a[1].N;
   for(int n:{32,64})run(2500,M_PI/2,n);
   if(name[0]!='b')continue;
   for(int n:{32,64}){
     for(double d:{0.,.1})run(2500,d,n);
     for(double q:{.12,.3,.45,.65})run(2500,M_PI/2,n,q);
     run(2500,M_PI/2,n,.3,1);
   }
   run(2500,M_PI/2,32,0,0,0);
   run(2500,M_PI/2+1,32,0,0,0);
   for(double T:{160.,10.,2.91})run(T,M_PI/2,64);
   for(double z:{-1.e-4,1.e-4})run(2500,M_PI/2+z,64);
 }
}
#endif
