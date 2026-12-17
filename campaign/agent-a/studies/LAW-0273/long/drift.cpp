#include <cstdio>
#include <vector>
#include <cmath>
#include <cstdlib>
#include <cstring>
using namespace std;
int main(int argc,char** argv){
    if(argc!=6)return 2;
    const int n=atoi(argv[1]),m=atoi(argv[2]),start=atoi(argv[3]),end=atoi(argv[4]);
    const double dt=1./m,C=pow(n/atof(argv[5]),2);
    int w=n+2,s=w*w,N=s*w;
    vector<double> a(4*N);
    double *__restrict__ x=a.data(), *__restrict__ y=x+N,*__restrict__ p=y+N,*__restrict__ q=p+N;
    auto io=[&](bool out){
        for(double* ptr:{x,y,p,q})for(int j=1;j<=n;j++)for(int k=1;k<=n;k++){
            auto b=ptr+j*s+k*w+1;
            if(int(out?fwrite(b,8,n,stdout):fread(b,8,n,stdin))!=n)exit(3);
        }
    };
    io(false);
    auto wrap=[&](double* b){
        for(int i=1;i<=n;i++){
            memcpy(b+i*s+1,b+i*s+n*w+1,8*n);memcpy(b+i*s+(n+1)*w+1,b+i*s+w+1,8*n);
            for(int l=1;l<=n;l++){
                int j=i*s+l*w;b[j]=b[j+n];b[j+n+1]=b[j+1];
            }
        }
        memcpy(b,b+s*n,8*s);memcpy(b+(n+1)*s,b+s,8*s);
    };
    auto kick=[&](double d,double step){
        wrap(x);wrap(y);
        for(int i=1;i<=n;i++)for(int j=1;j<=n;j++){
            int z=i*s+j*w;
            #pragma GCC ivdep
            for(int b=z+1;b<=z+n;b++){
                double X=x[b],Y=y[b],r=X*X+Y*Y,u=.25*r*(1-r*r);
                p[b]+=d*(C*(x[b-1]+x[b+1]+x[b-w]+x[b+w]+x[b-s]+x[b+s]-6*X)+u*X);
                q[b]+=d*(C*(y[b-1]+y[b+1]+y[b-w]+y[b+w]+y[b-s]+y[b+s]-6*Y)+u*Y);
            }
        }
        if(step>0)for(int j=0;j<N;j++){x[j]+=step*p[j];y[j]+=step*q[j];}
    };
    io(true);
    for(int t=start;t<end;t+=160){
        kick(.5*dt,dt);
        for(int j=1;j<160*m;j++)kick(dt,dt);
        kick(.5*dt,0);
        io(true);
    }
}
