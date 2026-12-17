#define LINE
#include "evolve.cpp"
const int maxN=128;
struct State{double x,v,u[maxN],z[maxN];};
void lattice(int m,int steps,double p,int shape,double drag=0){
 double n=0;ratio=1.;
 B b=at(0);
 double T=0,H=b.H,q=p*sqrt(b.y),amp=q*H/(2*M_PI*f),k=q*m/(2*M_PI),dmax=0,back=0,amax=0;
 State y{};
 for(int i=0;i<m;i++) y.u[i]=amp*cos(i*2*M_PI/m);
 auto plus=[&](const State& x,double dt,const State& r){
   State z{};
   z.x=x.x+dt*r.x;z.v=x.v+dt*r.v;
   for(int i=0;i<m;i++){z.u[i]=x.u[i]+dt*r.u[i];z.z[i]=x.z[i]+dt*r.z[i];}
   return z;
 };
 auto rate=[&](const B& b,const State& y){
   double X=sin(y.x),Y=cos(y.x),k2=pow(k*H*exp(-b.N)/b.H,2);
   State z{};
   double mu=b.b+drag*pow(b.T,3)/(b.H*f*f);z.x=y.v;z.v=-mu*y.v-b.x*X-b.y*(shape?1+2*y.x/M_PI:Y);
   for(int i=0;i<m;i++){
     double u=y.u[i],dx=y.u[(i+1)%m]+y.u[(i+m-1)%m]-2*u;
     double S=sin(u),C=-2*pow(sin(.5*u),2);
     z.u[i]=y.z[i];
     z.z[i]=-mu*y.z[i]-b.x*(X*C+Y*S)-b.y*(shape?2*u/M_PI:Y*C-X*S)+k2*dx;
   }
   return z;
 };
 while(b.T>1200){
    double dt=.5/steps/hypot(sqrt(b.y),2*k*H*exp(-n)/b.H);
    B mid=at(n+dt/2),end=at(n+dt);
    State s1=rate(b,y),s2=rate(mid,plus(y,dt/2,s1)),s3=rate(mid,plus(y,dt/2,s2)),s4=rate(end,plus(y,dt,s3));
    y=plus(plus(plus(plus(y,dt/6,s1),dt/3,s2),dt/3,s3),dt/6,s4);
    n+=dt;b=end;
    double sx=0,sy=0,E=0;
    for(int i=0;i<m;i++){
       sx+=sin(y.u[i]);sy+=cos(y.u[i]);
       E+=.5*pow(y.v+y.z[i],2)+.5*pow(k*H*exp(-n)/b.H*(y.u[i]-y.u[(i+1)%m]),2)+2*(b.x+b.y);
       amax=max(amax,abs(y.x+y.u[i]+M_PI/2));
    }
    back=max(back,E/m*f*f/(3*M*M));
    dmax=max(dmax,1-hypot(sx,sy)/m);
    if(dmax>.1){T=b.T;break;}
 }
 if(shape)assert(amax<.8*M_PI);
 printf("%d %d %.2f %d %.9g %.9g %.9g %.9g %.8g\n",m,steps,p,shape,T,dmax,back,amax,drag);
}
int main(){
 FILE* in=fopen("base.bin","rb");assert(in&&fread(a.data(),sizeof(B),a.size(),in)==a.size());fclose(in);
 dN=a[1].N;
 puts("sites steps q harmonic temperatureAtFlag maxDisp backEnvelope maxAngleFromHot kappa");
 for(int z:{16,32,64,128}) lattice(z,5,.30,0);
 lattice(64,10,.30,0);lattice(32,5,.3,1);lattice(32,5,.65,0);
 for(double drag:{.0001,.001,.01,.03,.1})lattice(32,5,.3,0,drag);
}
