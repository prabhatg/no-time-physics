// Deterministic two-component scalar, nearest-neighbour periodic differences.
// Integrator: modified midpoint extrapolation through order ten.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <vector>
#include <array>
#include <algorithm>
using namespace std;
const double f=sqrt(.938272*2.435e18), W=1555850.*1555850./f, H=f/(sqrt(3.)*2.435e18), k=.021;
const double pi=acos(-1.);
struct V {
    double x,y;
    V operator+(V v)const{return {x+v.x,y+v.y};}
    V operator-(V v)const{return {x-v.x,y-v.y};}
    V operator*(double a)const{return {x*a,y*a};}
    double norm()const{return x*x+y*y;}
    double cross(V v)const{return x*v.y-y*v.x;}
};
struct State {
    vector<V> q;
    State(int n):q(n){}
    V &operator[](int i){return q[i];}
    void madd(State &s,double a,State &d){
        for(int i=0;i<int(q.size());i++)q[i]=s[i]+d[i]*a;
    }
};
int main(int argc,char **argv){
    assert(argc==9);
    int d=atoi(argv[1]),N=atoi(argv[2]),vol=atoi(argv[3]),n=N;
    double ax=atof(argv[4]),ay=atof(argv[5]),probe=atof(argv[6]),ref=atof(argv[7]),shift=atof(argv[8]);
    assert(d==1||d==3);
    if(d==3)n=N*N*N;
    double dx=vol*2*pi/k/N;
    int m=2*n;
    vector<array<int,6>> ng(n);
    vector<double> sn(n),cs(n);
    State q(m+1),der(m+1),p(m+1),b(m+1),c(m+1);
    double w=2*sin(135*k*dx/2)/dx;
    double a=sqrt(2.)*W*k/(2*pi*f)/sqrt(d);
    double l=probe*sqrt(2.)*W*135*k/(2*pi*f);
    for(int i=0;i<n;i++){
        q[i]={.001,0}; q[i+n]={2e-6,0};
        for(int j=0,t=1;j<d;j++,t*=N){
            int r=i/t%N;
            ng[i][2*j]=r==N-1?i-(N-1)*t:i+t;
            ng[i][2*j+1]=r==0?i+(N-1)*t:i-t;
            double u=2*pi*r*vol/N+.3*j;
            q[i]=q[i]+V{ax*cos(u),ay*sin(u)}*a;
            q[i+n]=q[i+n]+V{ax*sin(u),-ay*cos(u)}*(a*k);
            if(!j){
                sn[i]=sin(u*135);cs[i]=cos(u*135);
                q[i].y+=l*cos(u*135+shift);
                q[i+n].y+=w*l*sin(u*135+shift);
            }
        }
    }
    double J=0;
    for(int i=0;i<n;i++)J+=q[i].cross(q[n+i])/n;
    for(int i=0;i<n;i++)q[n+i].y-=J/.001;
    double E=0,P=0,mx=0;
    auto rate=[&](State &r,State &dr){
        double a2=exp(-2*r[m].x)/(dx*dx),kin=0,pot=0,grad=0;
        mx=0;
        for(int i=0;i<n;i++){
            V v=r[i+n],x=r[i],z{};
            for(int j=0;j<2*d;j+=2){
                V dif=r[ng[i][j]]-x;
                z=z+dif+(r[ng[i][j+1]]-x);
                grad+=dif.norm();
            }
            double h=x.norm(),u=1-h*h;
            mx=max(mx,h);
            kin+=v.norm();pot+=u*u;
            dr[i]=v;
            dr[i+n]=x*(8*h*u)+z*a2;
        }
        E=(.5*(kin+grad*a2)+pot)/n;
        P=(.5*kin-grad*a2/6-pot)/n;
        double h=H*sqrt(E);
        for(int i=0;i<n;i++)dr[i+n]=dr[i+n]-r[i+n]*(3*h);
        dr[m]={h,h*(3*kin+grad*a2)/n};
    };
    vector<State> T(5,State(m+1));
    auto step=[&](double dt){
        rate(q,der);
        for(int i=0;i<5;i++){
            int s=2*i+2;double h=dt/s;
            b.madd(q,h,der);p=q;
            for(int j=1;j<s;j++){
                rate(b,c);p.madd(p,2*h,c);p.q.swap(b.q);
            }
            rate(b,c);
            for(int j=0;j<=m;j++)T[i][j]=(p[j]+b[j]+c[j]*h)*.5;
            for(int row=i-1;row>=0;row--){
                double z=double(row+1)/(i+1);
                double h=z*z/(1-z*z);
                for(int j=0;j<=m;j++)
                    T[row][j]=T[row+1][j]+(T[row+1][j]-T[row][j])*h;
            }
        }
        q.q.swap(T[0].q);
    };
    rate(q,der);
    double E0=E;
    double err=0,jerr=0,start=-1,small=2,low=1,Jhit=0,Yhit=0,peak=0,phit=0;
    double tau=0;
    int it=0;
    for(int obs=0;obs<=2483;obs++){
        while(tau<.25*obs-1e-12){
            // Higher frequencies near x=1 require a shorter step.
            double cap=.125/(ref*(1+15*mx+.13*d/dx));
            double dt=min(cap,.25*obs-tau);
            step(dt);tau+=dt;it++;
        }
        rate(q,der);
        err=max(err,abs(E+q[m].y-E0));
        double charge=0,neg=0,mean=0,minimum=1e9,amin=2,jmin=0,ymin=0;
        V orient{},four{},vel{};
        for(int i=0;i<n;i++){
            V x=q[i],v=q[i+n];
            double r=sqrt(x.norm());
            orient=orient+x*(1/max(r,1e-30));
            charge+=x.cross(v);mean+=x.x;
            if(x.x<0)neg++;
            if(x.x<minimum){minimum=x.x;ymin=x.y;jmin=x.cross(v);}
            amin=min(amin,r);
            four=four+V{cs[i],-sn[i]}*x.y;
            vel=vel+V{cs[i],-sn[i]}*v.y;
        }
        double coh=sqrt(orient.norm())/n;
        if(neg>0&&start<0){start=tau-499.75;Jhit=jmin;Yhit=ymin;}
        jerr=max(jerr,abs(exp(3*q[m].x)*charge/n));
        double en=probe?(vel.norm()+w*w*four.norm())/(.5*n*n*w*w*l*l):0;
        double mix=probe?2*w*abs(four.cross(vel))/(vel.norm()+w*w*four.norm()):0;
        if(en>peak){peak=en;phit=tau-499.75;}
        low=min(low,coh);small=min(small,amin);
        if(obs==1999||obs==2199||obs==2319||obs==2399||obs==2483)
            printf("sample %.3f %.8g %.8g %.8g %.8g %.8g %.8g %.8g\n",tau-499.75,mean/n,amin,neg/n,coh,P/E,en,mix);
    }
    printf("run %d %d %d %g %g %g %g %g %.6g %.6g %.6g %.6g %.6g %.6g %.6g %.6g %.6g %d\n",d,N,vol,ax,ay,probe,ref,shift,start,low,small,Jhit,Yhit,peak,phit,err,jerr,it);
    fflush(stdout);
    assert(err<1e-10&&jerr<1e-12);
}
