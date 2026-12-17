#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
struct State {
 double p,u,x,w;
 State operator+(State b)const{return {p+b.p,u+b.u,x+b.x,w+b.w};}
 State operator*(double h)const{return {p*h,u*h,x*h,w*h};}
};
int main(){
 double M=2.435e18,v=1180484.28888,f=sqrt(M*.938272),chi=pow(.0755,4);
 int rows;
 scanf("%d",&rows);
 // Hermite polynomial of T,H,g,Y,a on equally spaced N intervals
 struct Cell{double A[5][4];double h;};
 auto cells=new Cell[rows];
 for(int i=0;i<rows;i++){
  scanf("%lf",&cells[i].h);
  for(auto &a:cells[i].A)for(auto &c:a)scanf("%lf",&c);
 }
 for(double kap:{0.,1e-6,1e-5,1e-4,.001,.01})for(int mid:{0,1})if(!mid||!kap)for(int s:{1,-1})for(int res:{12,24}){
  State z{};double N=0,kin=0,lag=0,at4=0,peak=0;
  bool hit=false;
  for(int i=0;i<rows&&!hit;i++){
   double h=cells[i].h;auto &A=cells[i].A;
   auto val=[&](int a,double t){auto c=A[a];return ((c[0]*t+c[1])*t+c[2])*t+c[3];};
   if(i==0){
    double Y=A[3][3],X=chi+A[4][3];
    z={2.61716e-6,0,-atan2(Y,X),(Y*A[4][2]-X*A[3][2])/(X*X+Y*Y)};
   }
   auto fun=[&](State y,double t){
    double H=val(1,t),g=val(2,t),Y=val(3,t),a=val(4,t);
    double D=s*.005*(1-(cos(7*y.p)+cos(8*y.p))/2),J=s*.0025*(7*sin(7*y.p)+8*sin(8*y.p));
    double L=mid?.5:1.,R=L-1;
    double F=a*sin(y.x+L*D),B=chi*sin(y.x+R*D);
    double T=val(0,t),drag=kap*T*T*T*(y.w+L*J*y.u)/(2*H);
    return State{y.u,-g*y.u-J*L*drag/(v*v)-J*(L*F+R*B)/(v*v*H*H),y.w,-g*y.w-drag/(f*f)-(F+B+Y*cos(y.x))/(f*f*H*H)};
   };
   double freq=max(sqrt(chi)/f,mid?sqrt(.2825*val(3,0)/2)/v:0.)/val(1,h);
   int m=ceil(res*h*freq); double dt=h/m;
   for(int j=0;j<m;j++){
    double t=j*dt;
    State a=fun(z,t),b=fun(z+a*(.5*dt),t+.5*dt),c=fun(z+b*(.5*dt),t+.5*dt),e=fun(z+c*dt,t+dt);
    double old=z.p;
    z=z+(a+(b+c)*2+e)*(dt/6);
    N+=dt;
    if(!at4 && val(0,t+dt)<=4)at4=z.p;
    peak=max(peak,abs(z.p));
    if(j%64==0||abs(z.p)>=.001){
      lag=max(lag,abs(z.x+atan2(val(3,t+dt),chi+val(4,t+dt))));
      kin=max(kin,(v*v*z.u*z.u+f*f*z.w*z.w)/(6*M*M));
    }
    if(abs(z.p)>=.001){
     double frac=(.001-abs(old))/(abs(z.p)-abs(old));
     printf("%.6g %d %d %d %.11g %.11g %.11g %.11g %.10g %.10g\n",kap,mid,s,res,at4,N-dt*(1-frac),val(0,t+frac*dt),peak,lag,kin);
     hit=true;break;
    }
    if(mid&&N>1.e-5){hit=true;break;}
   }
  }
  if(peak<.001)printf("%.6g %d %d %d %.11g %.11g -- %.11g %.10g %.10g\n",kap,mid,s,res,at4,N,peak,lag,kin);
 }
 delete[] cells;
}
