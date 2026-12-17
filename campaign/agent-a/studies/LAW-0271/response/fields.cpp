// Periodic Hamiltonian lattice. No random number generation in the evolution.
#include <cmath>
#include <fstream>
#include <iostream>
#include <vector>
#include <iomanip>
#include <algorithm>
#include <stdexcept>
using namespace std;
struct Grid {
    int n,w,s; double h,ef=0,hub=0,loga=0;
    vector<double> X,Y,P,Q;
    Grid(int n,double L):n(n),w(n+2),s(w*w),h(L/n),X(s*w),Y(s*w),P(s*w),Q(s*w){}
    void io(fstream& f,bool out){
        for (auto V:{&X,&Y,&P,&Q})
            for(int k=1;k<=n;k++)for(int j=1;j<=n;j++){
                char *p=reinterpret_cast<char*>(&(*V)[s*k+w*j+1]);
                if(out)f.write(p,8*n);else f.read(p,8*n);
            }
        if(!f)throw runtime_error("state I/O");
    }
    void wrap(vector<double>& a){
        for(int i=1;i<=n;i++)for(int j=1;j<=n;j++){
            int t=i*s+j*w; a[t]=a[t+n];a[t+n+1]=a[t+1];
            t=i*s+j;a[t]=a[t+n*w];a[t+(n+1)*w]=a[t+w];
            t=i*w+j;a[t]=a[t+n*s];a[t+(n+1)*s]=a[t+s];
        }
    }
    void drift(double d){
        for(size_t i=0;i<X.size();i++){X[i]+=d*P[i];Y[i]+=d*Q[i];}
    }
    void kick(double d){
        wrap(X);wrap(Y);
        const double ih=exp(-2*loga)/(h*h);
        for(int k=1;k<=n;k++)for(int j=1;j<=n;j++){
            int b=k*s+j*w;
            for(int i=b+1;i<=b+n;i++){
                double x=X[i],y=Y[i],r=x*x+y*y;
                double u=.25*r*(1-r*r);
                P[i]+=d*(ih*(X[i-s]+X[i+s]+X[i-w]+X[i+w]+X[i-1]+X[i+1]-6*x)+u*x);
                Q[i]+=d*(ih*(Y[i-s]+Y[i+s]+Y[i-w]+Y[i+w]+Y[i-1]+Y[i+1]-6*y)+u*y);
            }
        }
    }
    void expand(double dt){
        double r=exp(-3*hub*dt);
        loga+=dt*hub;
        for(size_t i=0;i<X.size();i++){P[i]*=r;Q[i]*=r;}
    }
    void step(double dt){
        expand(dt/2);
        const double a=1/(2-cbrt(2.)),b=1-2*a;
        drift(.5*a*dt);kick(a*dt);drift(.5*(a+b)*dt);kick(b*dt);
        drift(.5*(a+b)*dt);kick(a*dt);drift(.5*a*dt);expand(dt/2);
    }
    void measure(double t){
        wrap(X);wrap(Y);
        double K=0,D=0,V=0,A=0,B=0,M=0,U=0,J=0,C=0,F=0,Z=0,L=0,E=0,H=0,R=0;
        double norm=double(n)*n*n;
        for(int k=1;k<=n;k++)for(int j=1;j<=n;j++)for(int ii=1;ii<=n;ii++){
            int i=s*k+w*j+ii;
            double x=X[i],y=Y[i],p=P[i],q=Q[i],r=x*x+y*y,z=r*r;
            double v=(1-z)*(1-z),ke=16*(p*p+q*q),de=0;
            for(int o:{1,w,s}){
                double a=X[i+o],b=Y[i+o],l=x-a,m=y-b;
                de+=16*(l*l+m*m)/(h*h);
                double dr=sqrt(r)-sqrt(a*a+b*b);
                B+=16*((l*l+m*m)-dr*dr)/(h*h);
            }
            double e=v+ke+de;
            K+=ke;D+=de;V+=v;A+=r==0?0:16*(x*q-y*p)*(x*q-y*p)/r;
            M+=z*z;U+=x*p+y*q;J+=x*q-y*p;C+=x;F+=y;Z+=r;
            L+=e*e;E=max(E,e);H+=r<.01;R+=z<3./7;
        }
        double inv=exp(-2*loga);
        D*=inv; B*=inv;
        ef=(K+D+V)/norm;
        hub=6.335476420e-11*sqrt(ef);
        cout<<t;
        for(double item:{K,D,V,A,B,M,U,J,C,F,Z,L,H,R})cout<<" "<<item/norm;
        cout<<" "<<E<<" "<<loga<<"\n";
    }
};
#ifndef LAW_GRID_ONLY
int main(int argc,char **argv){
    if(argc!=8)return 1;
    int n=stoi(argv[1]),mul=stoi(argv[3]),end=stoi(argv[4]);Grid g(n,stod(argv[2]));
    fstream f(argv[5],ios::binary|ios::in);g.io(f,false);f.close();
    f.open(argv[5],ios::binary|ios::out|ios::trunc);
    cout<<setprecision(15);
    for(int j=0;j<=end*mul;j++){
        if(j%(mul/4)==0)g.measure(double(j)/mul);
        if(j>=atoi(argv[7])&&j%atoi(argv[6])==0)g.io(f,true);
        if(j<end*mul)g.step(1./mul);
    }
}
#endif
