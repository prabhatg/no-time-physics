#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
inline double sq(double x){return x*x;}
constexpr double mi=10.7819495619,V=1180484.28888,G=1500.,M=2.435e18;
const double H=G*G/(sqrt(3.)*M*mi),width=mi*mi/(64*M_PI*V*V);
extern "C" void evolve(int n,double dx,int sub,int ns,double* z,double* log){
 int l=n*n,s=n+2;
 vector<double> a((n+2)*s),b((n+2)*s);
 double *x=a.data()+s+1,*y=b.data()+s+1,*p=z+l,*q=z+3*l;
 for(int i=0;i<n;i++){
   copy_n(z+i*n,n,x+i*s);copy_n(z+2*l+i*n,n,y+i*s);
 }
 auto ghost=[&](){
  for(auto u:{x,y}){
   for(int i=0;i<n;i++){u[i*s-1]=u[i*s+n-1];u[i*s+n]=u[i*s];}
   copy_n(u+(n-1)*s-1,s,u-s-1);copy_n(u-1,s,u+n*s-1);
  }
 };
 double h=1/(dx*dx);
 auto kick=[&](double dt){
  ghost();
  for(int i=0;i<n;i++){
   double *__restrict X=x+i*s,*__restrict Y=y+i*s,*__restrict P=p+i*n,*__restrict Q=q+i*n;
   for(int j=0;j<n;j++){
    double r=sq(X[j])+sq(Y[j]),f=.25*r*(1-r*r),g=dt*.5*(3*H+width*r*r*r);
    double u=h*((X[j-1]+X[j+1])+(X[j-s]+X[j+s])-4*X[j])+X[j]*f;
    double v=h*((Y[j-1]+Y[j+1])+(Y[j-s]+Y[j+s])-4*Y[j])+Y[j]*f;
    P[j]=((1-g)*P[j]+dt*u)/(1+g);Q[j]=((1-g)*Q[j]+dt*v)/(1+g);
   }
  }
 };
 auto drift=[&](double dt){
  for(int i=0;i<n;i++){
   double *__restrict X=x+i*s,*__restrict Y=y+i*s,*__restrict P=p+i*n,*__restrict Q=q+i*n;
   for(int j=0;j<n;j++){X[j]+=dt*P[j];Y[j]+=dt*Q[j];}
  }
 };
 auto measure=[&](double* row){
  ghost();
  double E=0,K=0,C=0,U=0,D=0,ka=0,da=0,L=0,cut=0,tie=0,W=0,T=0,B=0,minr=10,S=0;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){
    int t=i*n+j,k=i*s+j;
    double r=sq(x[k])+sq(y[k]),v=sq(p[t])+sq(q[t]),ell=x[k]*q[t]-y[k]*p[t];
    U+=sq(1-r*r);K+=16*v;L+=ell;if(r>0)ka+=16*ell*ell/r;
    if(r>.64)C+=16*ell*ell/r;
    minr=min(minr,r);S+=r>.64;
    for(int a:{1,s}){
     int m=k+a;double d=16*h*(sq(x[k]-x[m])+sq(y[k]-y[m]));
     D+=d;double r2=sq(x[m])+sq(y[m]);double ch=d-16*h*sq(sqrt(r)-sqrt(r2));da+=ch; if(min(r,r2)>.64)C+=ch;
     cut+=x[m]*x[k]+y[m]*y[k]<0;
    }
    int w=0,bad=0;double mn=10;
    for(int a:{1,s,-1,-s}){
     int m=k+a;double u=x[k]*y[m]-y[k]*x[m],v=x[k]*x[m]+y[k]*y[m];
     if(u==0 && v<=0)bad=1;
     if(y[k]<=0 && y[m]>0 && u>0)w++;
     if(y[k]>0 && y[m]<=0 && u<0)w--;
     mn=min(mn,sq(x[k])+sq(y[k]));k=m;
    }
    tie+=bad;if(!bad){W+=abs(w);T+=w;B+=mn>.64?abs(w):0;}
  }
  E=U+K+D;
  double f[]={E/l,U/l,K/l,D/l,ka/E,da/E,L/l,cut/(2*l),tie,W,T,B,sqrt(minr),S/l,C/E};
  copy_n(f,15,row);
 };
 double dt=.5/sub,A=1/(2-cbrt(2.)),B=1-2*A;
 for(int step=0;step<=ns;step++){
   measure(log+step*15);if(step==ns)break;
   drift(dt*A/2);
   for(int u=0;u<sub*10;u++){
    kick(dt*A);drift(dt*(A+B)/2);kick(dt*B);drift(dt*(A+B)/2);kick(dt*A);
    drift(dt*A*(u+1==sub*10?.5:1.));
   }
 }
 for(int i=0;i<n;i++){
   copy_n(x+i*s,n,z+i*n);copy_n(y+i*s,n,z+2*l+i*n);
 }
}
