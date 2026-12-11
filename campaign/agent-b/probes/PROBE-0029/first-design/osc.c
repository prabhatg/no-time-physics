/* Scratch check for PROBE-0029 (not frozen, not a study): a self-sustained oscillator with linear damping gamma
   in a bath at temperature T, kept at amplitude A by a noiseless saturating drive.  Units m = k = omega0 = 1.
   Checks u^2 * M * Q^2 = 1/2 with u^2 = Var(phase)/mean(phase)^2, M = work of the drive / T, Q = 1/gamma. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t next(void){uint64_t s0=s[0],s1=s[1],r=s0+s1;s1^=s0;s[0]=rotl(s0,55)^s1^(s1<<14);s[1]=rotl(s1,36);return r;}
static inline double uni(void){return ((next()>>11)+0.5)*(1.0/9007199254740992.0);}
static double gauss(void){static int have=0;static double keep;if(have){have=0;return keep;}
  double u1=uni(),u2=uni(),r=sqrt(-2.0*log(u1));keep=r*sin(6.283185307179586*u2);have=1;return r*cos(6.283185307179586*u2);}
int main(int argc,char**argv){
  double gamma=atof(argv[1]),T=atof(argv[2]),tmax=atof(argv[3]);int ntraj=atoi(argv[4]);uint64_t seed=strtoull(argv[5],0,10);
  double A=1.0,dt=0.005;long nstep=(long)(tmax/dt);
  s[0]=seed*0x9E3779B97F4A7C15ULL+1;s[1]=seed^0xD1B54A32D192ED03ULL;for(int i=0;i<20;i++)next();
  double sphi=0,sphi2=0,sW=0,sig=sqrt(2.0*gamma*T*dt);
  for(int k=0;k<ntraj;k++){
    double x=A,v=0,phi=0,W=0,prev=atan2(-v,x);
    for(long i=0;i<nstep;i++){
      /* midpoint (Heun) step for the deterministic part, additive noise on v */
      double r2=x*x+v*v,g=gamma*(A*A/r2-1.0);
      double ax=v,av=-x+g*v;
      double xm=x+0.5*dt*ax,vm=v+0.5*dt*av;
      double r2m=xm*xm+vm*vm,gm=gamma*(A*A/r2m-1.0);
      W+=gamma*(A*A/r2m)*vm*vm*dt;
      x+=dt*vm;v+=dt*(-xm+gm*vm)+sig*gauss();
      double cur=atan2(-v,x),d=cur-prev;if(d>M_PI)d-=2*M_PI;else if(d<-M_PI)d+=2*M_PI;phi+=d;prev=cur;
    }
    sphi+=phi;sphi2+=phi*phi;sW+=W;
  }
  double mphi=sphi/ntraj,var=sphi2/ntraj-mphi*mphi,M=sW/ntraj/T,Q=1.0/gamma;
  double u2=var/(mphi*mphi);
  printf("gamma=%.4f Q=%.1f T=%.1e t=%.0f traj=%d  cycles=%.2f  var_phase=%.5f (theory %.5f)  M=%.4e  u2*M=%.4e  u2*M*Q^2=%.4f\n",
    gamma,Q,T,tmax,ntraj,mphi/(2*M_PI),var,gamma*T*tmax/(A*A),M,u2*M,u2*M*Q*Q);
  return 0;}
