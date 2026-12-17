#include <initializer_list>
#include <cmath>
#include <cstdio>
using R=long double;
constexpr int J=19;
using Series=R[J+1];
inline R mul(Series a,Series b,int n){R x=0;for(int i=0;i<=n;i++)x+=a[i]*b[n-i];return x;}
void run(R step,R u,R seed,int prep){
    const R pi=acosl(-1.L),c=sqrtl(6.L)/(2*pi),lam=(sqrtl(21.L)-3)/2;
    Series z={},v={},r={},p={},H={},N={},B={},q={},d={},U={},K={},S={},a={},g={},k={},H2={};
    r[0]=seed-1; p[0]=seed*lam;
    R y0=4*(1-seed*seed)*(1-seed*seed)-4*p[0]*p[0]/3;
    z[0]=prep?0:4-y0;
    R M0=(1-seed*seed)*(1-seed*seed)+2*p[0]*p[0]/3;
    H[0]=sqrtl((M0+u*u*(z[0]+y0)*(z[0]+y0)/4)/(1+u*u*(z[0]+y0)));
    R xend=logl(1/seed)/(.79L*u)+40/(c*u)+200;
    int steps=ceill(xend/step);
    R dt=xend/steps;
    for(int j=0;j<steps;j++){
        for(int n=0;n<J;n++){
            q[n]=r[n]+(n==0);
            d[n]=-2*r[n]-mul(r,r,n);
            U[n]=mul(d,d,n); K[n]=2*mul(p,p,n)/3;
            S[n]=4*U[n]-2*K[n];
            g[n]=c*mul(q,q,n);
            k[n]=mul(q,d,n);a[n]=3*k[n]-3*mul(H,p,n)-mul(g,p,n);
            R Sp=-16*mul(k,p,n)-(8.L/3)*mul(p,a,n);
            R t=u/(n+1);
            z[n+1]=(v[n]-u*Sp)/(n+1);
            v[n+1]=(-z[n]-3*u*mul(H,v,n))/(n+1);
            r[n+1]=t*p[n];
            p[n+1]=t*a[n];
            H[n+1]=t*((z[n]+S[n])/2-2*mul(H,H,n));
            B[n+1]=t*(2*mul(g,K,n)-4*mul(H,B,n)); N[n+1]=t*H[n];
        }
        for(auto f : {z,v,r,p,H,B,N}){R x=f[J];for(int n=J-1;n>=0;n--)x=x*dt+f[n];f[0]=x;}
    }
    R R0=r[0]*(2+r[0]),M=R0*R0+2*p[0]*p[0]/3,y=4*(R0*R0-p[0]*p[0]/3)+z[0];
    R residual=(1+u*u*y)*H[0]*H[0]+u*H[0]*v[0]-M-B[0]-u*u*y*y/4;
    R amp=powl(u,1.25L)*sqrtl(z[0]*z[0]+v[0]*v[0]/(1+u*u*y))/powl(2*H[0],.75L);
    R envelope=powl(u,1.25L)*(4-y0)*expl(-1.5L*N[0])/powl(2*H[0],.75L);
    printf("%.4Lg %.4Lg %d %.3Lg %.11Lg %.11Lg %.11Lg %.8Lg %.4Lg %.4Lg\n",seed,u,prep,step,N[0],amp,envelope,amp/envelope,M/B[0],residual);fflush(stdout);
}
int main(){
    puts("seed u shifted step N amplitude endpointEstimate ratio fieldBath constraint");
    for(R seed : {1e-4L,1e-3L,1e-2L})
        for(R u : {.107L,.07L,.05L,.035L,.025L,.02L,.015L,.01L,.005L}){
            if(seed<.0002L || u<.04L){
                run(.65L,u,seed,0);run(.32L,u,seed,0);
                if(u<=.025L)run(.32L,u,seed,1);
            }
        }
}
