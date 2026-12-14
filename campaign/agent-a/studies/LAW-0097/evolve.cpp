#include <algorithm>
#include <array>
#include <cmath>
#include <complex>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using C=complex<double>;
const C I(0,1);
struct State {
    C p[2],v[2]; double x,y;
    State plus(double d,const State& k) const {
        return {{p[0]+d*k.p[0],p[1]+d*k.p[1]},{v[0]+d*k.v[0],v[1]+d*k.v[1]},x+d*k.x,y+d*k.y};
    }
};
struct Aux {
    double grad,charge,V,U,invZ,kin,m,Q,f,delta,A,c,red;
    C slope[2]; double dx;
};
int main(int argc,char** argv){
    if(argc!=10) return 1;
    string base=argv[1]; int l=atoi(argv[2]),n=48*l;
    double h=1./l,dt=h/4;
    double amp[2]={atof(argv[3]),atof(argv[4])},k[2]={atof(argv[5]),atof(argv[6])};
    double mu[2]={.65,.65*atoi(argv[7])},s=atof(argv[8]),b=atof(argv[9]);
    vector<State> u(n+1),w(n+1),K(n+1),avg(n+1);
    vector<Aux> z(n+1);
    for(int i=0;i<=21*l;i++)for(int j=0;j<2;j++){
        double width=j?1.4:1.15;
        for(double sign:{1.,-1.}){
            double d=sign*i*h-(j?11:7);
            u[i].p[j]+=amp[j]*exp(C(-.5*d*d/(width*width),k[j]*d));
        }
        u[i].v[j]=-I*hypot(k[j],mu[j])*u[i].p[j];
    }
    ofstream out(base+".bin",ios::binary),rad(base+".rad",ios::binary);
    auto rhs=[&](const vector<State>& a,int step){
        double peak=0,ratio=0,em=0,scalar=0;
        for(int i=0;i<=n;i++){
            const auto& v=a[i]; auto& g=z[i]; double r=i*h;
            int ip=min(n,i+1),im=i?i-1:1;
            g.dx=(a[ip].x-a[im].x)/(2*h);
            g.kin=v.y*v.y+g.dx*g.dx;g.charge=g.V=0;
            g.U=exp(-2*s*v.x);g.invZ=exp(-2*b*v.x);
            for(int j=0;j<2;j++){
                g.slope[j]=(a[ip].p[j]-a[im].p[j])/(2*h);
                g.kin+=norm(v.v[j])+norm(g.slope[j]);
                g.charge+=r*r*2*mu[j]*imag(conj(v.p[j])*v.v[j]);
                g.V+=mu[j]*mu[j]*g.U*norm(v.p[j]);
            }
            if(!i){g.m=g.Q=g.grad=0;g.f=1;continue;}
            auto& prev=z[i-1];g.Q=prev.Q+.5*h*(prev.charge+g.charge);
            double E2=g.Q*g.Q*g.invZ/(r*r);
            double src=.5*(r*r*(g.kin+g.V)+E2);
            g.m=(prev.m+.5*h*(prev.grad+src))/(1+.5*h*r*g.kin);
            g.grad=src-r*g.kin*g.m;g.f=1-2*g.m/r;
            peak=max(peak,1-g.f);
            if(!(g.f>.1)){cerr<<"stop at r "<<r<<" f "<<g.f<<endl;exit(2);}
            if(step>=0){
                double cell=(i==n?.5:1)*h*.5;
                em+=cell*E2;scalar+=cell*r*r*g.f*(v.y*v.y+g.dx*g.dx);
                ratio=max(ratio,abs(v.x));
            }
        }
        z[n].delta=z[n].A=0;
        for(int i=n;i>=0;i--){
            auto& g=z[i];double r=i*h;
            if(i<n){auto &o=z[i+1];g.delta=o.delta+.5*h*(r*g.kin+(r+h)*o.kin);}
            g.red=exp(-g.delta);g.c=g.f*g.red;
            if(i<n){
                auto &o=z[i+1];
                g.A=o.A-.5*h*((i?g.red*g.invZ*g.Q/(r*r):0)+o.red*o.invZ*o.Q/((r+h)*(r+h)));
            }
        }
        if(step>=0){
            int d=4*l; auto& g=z[d];const auto& v=a[d];
            double flux=g.dx*v.y,current=0;
            for(int j=0;j<2;j++){
                flux+=real(conj(g.slope[j])*v.v[j]);
                current+=2*mu[j]*imag(conj(v.p[j])*g.slope[j]);
            }
            double obs[]={step*dt,z[n].m,z[n].Q,peak,ratio,z[0].red,g.red*sqrt(g.f),
                g.invZ,g.U,g.m,g.Q,16*g.c*g.f*flux,16*g.c*current,em,scalar,
                v.x,g.A,norm(v.p[0]),norm(v.p[1]),g.f};
            out.write((char*)obs,sizeof obs);
            for(int i=0;i<=8*l;i++)out.write((char*)&z[i].c,8);
            if(step%(4*l)==0)for(int i=0;i<=24*l;i+=l/10){
                double r=i*h;
                double q[]={r,z[i].m,z[i].Q,z[i].red,z[i].f,a[i].x,norm(a[i].p[0]),norm(a[i].p[1]),z[i].grad};
                rad.write((char*)q,sizeof q);
            }
        }
        for(int i=0;i<n;i++){
            auto& g=z[i]; auto& t=K[i]; const auto& v=a[i];double r=i*h;
            int im=i?i-1:1;
            double hi=.5*(g.c+z[i+1].c)/(h*h),lo=.5*(g.c+z[im].c)/(h*h);
            if(i){ hi*=pow(1+.5/i,2);lo*=pow(1-.5/i,2); }
            else {hi*=6;lo=0;}
            t.x=g.c*v.y;
            double electric=i?g.Q*g.Q*g.invZ/(r*r*r*r):0;
            t.y=hi*(a[i+1].x-v.x)+lo*(a[im].x-v.x)+g.red*(s*g.V+b*electric);
            for(int j=0;j<2;j++){
                C rot=-I*(2*mu[j]*g.A);
                t.p[j]=g.c*v.v[j]+rot*v.p[j];
                t.v[j]=hi*(a[i+1].p[j]-v.p[j])+lo*(a[im].p[j]-v.p[j])
                    -g.red*mu[j]*mu[j]*g.U*v.p[j]+rot*v.v[j];
            }
        }
    };
    for(int step=0;step<96*l;step++){
        rhs(u,step);
        for(int i=0;i<n;i++){avg[i]=K[i];w[i]=u[i].plus(dt*.5,K[i]);}
        for(int phase=0;phase<2;phase++){
            rhs(w,-1);
            for(int i=0;i<n;i++){avg[i]=avg[i].plus(2,K[i]);w[i]=u[i].plus(phase?dt:dt*.5,K[i]);}
        }
        rhs(w,-1);
        for(int i=0;i<n;i++)u[i]=u[i].plus(dt/6,avg[i].plus(1,K[i]));
    }
    rhs(u,96*l);
    return !(out && rad);
}
