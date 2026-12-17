#include <array>
#include <vector>
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <cassert>
using namespace std;
double conductivity; int parity;
// y p Bx By Dx Dy. z is time. Third axis is spatial.
using Site=array<double,6>;
using Field=vector<Site>;
const double pi=acos(-1.),mi=10.7819495619,G=1500.;
double sq(double x){return x*x;}
double fourth(double x){return sq(x*x);}
struct Line {
 int N,L;
 double dx,c;
 Field u,w,a,b,d,e,F;
 Line(int n,int l,double g):N(n),L(l),dx(2*pi*l/n),c(g),u(N),w(N),a(N),b(N),d(N),e(N),F(N){}
 double invk(double k){return 6*dx/(8*sin(k*dx)-sin(2*k*dx));}
 int r(int i){return i&(N-1);}
 double dx4(const Field& v,int i,int j){
  return (8*(v[r(i+1)][j]-v[r(i-1)][j])-(v[r(i+2)][j]-v[r(i-2)][j]))/(12*dx);
 }
 void init(double seed,double phase,double noise){
  for(int i=0;i<N;i++){
   auto& f=u[i];double y=.2+noise*cos(i*dx*.4);
   f[0]=y;f[1]=sqrt(1-sq(1-fourth(y)))/4;
   double U=c*fourth(y)/4;
   for(int j=1;j<=L;j++)for(int s:{-1,1}){
    double k=j/double(L),angle=parity*i*dx*k+sqrt(2.)*j*j+s*sqrt(3.)*j;
    double scale=sqrt(seed*(fourth(k)-fourth(k-1./L))/32);
    double t=parity*(phase+sqrt(5.)*j);
    for(int l=0;l<2;l++){
     double mode=scale*(l==0?cos(angle):-s*sin(angle));
     f[2+l]+=mode*sin(t);f[4+l]+=mode*(cos(t)+U*sin(t));
    }
   }
  }
 }
 void rhs(const Field& v,Field& o){
  for(int i=0;i<N;i++){
   auto [y,p,bx,by,dx0,dy0]=v[i];double U=c*fourth(y)/4;
   double ex=dx0-U*bx,ey=dy0-U*by;
   F[i]={0,0,ex,ey,U*ex-bx,U*ey-by};
   o[i][0]=p;
   o[i][1]=(v[r(i+1)][0]+v[r(i-1)][0]-2*y)/sq(dx)+y*y*y*((1-fourth(y))/4+c*(ex*bx+ey*by));
  }
  for(int i=0;i<N;i++)for(int l:{2,4}){
   o[i][l]=-dx4(F,i,l+1);o[i][l+1]=dx4(F,i,l);
   if(l==4){
    o[i][4]-=conductivity*F[i][2];
    o[i][5]-=conductivity*F[i][3];
   }
  }
 }
 double heat=0;
 double work(){
  double sum=0;
  for(auto &v:F)sum+=sq(v[2])+sq(v[3]);
  return sum*32*conductivity/N;
 }
 void step(double h){
  rhs(u,a);heat+=h*work()*1/6;
  for(int i=0;i<N;i++)for(int j=0;j<6;j++)w[i][j]=u[i][j]+a[i][j]*h/2;
  rhs(w,b);heat+=h*work()*2/6;
  for(int i=0;i<N;i++)for(int j=0;j<6;j++)w[i][j]=u[i][j]+b[i][j]*h/2;
  rhs(w,d);heat+=h*work()*2/6;
  for(int i=0;i<N;i++)for(int j=0;j<6;j++)w[i][j]=u[i][j]+d[i][j]*h;
  rhs(w,e);heat+=h*work()*1/6;
  for(int i=0;i<N;i++)for(int j=0;j<6;j++)u[i][j]+=(a[i][j]+2*b[i][j]+2*d[i][j]+e[i][j])*h/6;
 }
 array<double,6> score(){
  double tot=0,ga=0,peak=0,mean=0,rate=0,eb=0;
  for(int i=0;i<N;i++){
   auto [y,p,bx,by,dx0,dy0]=u[i];double U=c*fourth(y)/4;
   double ex=dx0-U*bx,ey=dy0-U*by;
   double g=16*(sq(ex)+sq(ey)+sq(bx)+sq(by));
   double H=16*sq(p)+sq(1-fourth(y));
   double grad=16*sq((u[r(i+1)][0]-y)/dx);
   tot+=H+grad+g;ga+=g;peak=max(peak,H);mean+=y;
   rate=max(rate,abs(c*y*y*y*p));eb+=ex*bx+ey*by;
  }
  return {mean/N,tot/N,ga/N,peak,rate,eb/N};
 }
 double bias(){
  double plus=0,minus=0;
  for(int j=1;j<N/2;j++)for(int s:{-1,1}){
   double a=0,b=0;
   for(int i=0;i<N;i++){
    double ang=(2*pi*j*i)/N;
    a+=u[i][2]*cos(ang)-s*u[i][3]*sin(ang);
    b+=u[i][2]*sin(ang)+s*u[i][3]*cos(ang);
   }
   (s==1?plus:minus)+=sq(a)+sq(b);
  }
  return (plus-minus)/(plus+minus);
 }
};
void run(int N,int L,double h,double c,double seed,double phase,double noise){
 Line t(N,L,c);t.init(seed,phase,noise);
 auto init=t.score();assert(abs(init[2]/seed-1)<1e-12);
 double E0=init[1],maxErr=0,maxG=0,maxH=0,integ=0,prev=init[0],prevR=init[4];
 double preG=init[2],cross=-1,ratio=-1,hel=0,lastHel=t.bias();
 for(int j=1;j<=int(round(20/h));j++){
  t.step(h);
  auto [y,E,g,H,rate,eb]=t.score();
  maxH=max(H,maxH);maxG=max(g,maxG);maxErr=max(maxErr,abs(E+t.heat-E0));
  integ+=(rate+prevR)*h/2;prevR=rate;
  if(prev>=1&&y<1&&cross<0){
   double f=(prev-1)/(prev-y);cross=h*(j-1+f);ratio=(preG+(g-preG)*f)/seed;
   hel=lastHel+(t.bias()-lastHel)*f;
  }
  if(y>=1&&y<1.02&&cross<0)lastHel=t.bias();
  prev=y;preG=g;
 }
 printf("%d %.5g %.10g ",parity,conductivity,t.heat);
 printf("%d %d %.5g %.4g %.10g %.9g %.5g %.10g %.10g %.10g %.10g %.10g %.10g %.10g %.10g %.10g\n",
  N,L,h,c,seed,phase,noise,cross,ratio,hel,maxG/seed,preG/seed,maxH,integ,maxErr,prev);
}
int main(){
 puts("parity sigma heat N L dt c seed phase noise zreturn gainMagPlusElectric magneticBias peakRatio lastRatio maxScalar intRate drift meanY");
 for(double seed:{fourth(mi/G)/(8*pi*pi),.01})for(double phase:{0.,pi/2}){
  for(double sigma:{0.,.1,1.})for(int m:{1,-1}){
   conductivity=sigma;parity=m;
   run(256,5,.005,m,seed,phase,1e-6);
  }
 }
}
