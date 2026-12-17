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
    assert(argc==6);
    int N=atoi(argv[1]),n=N*N*N,d=3,m=2*n;
    double box=atof(argv[2]),bath=atof(argv[3]),ref=atof(argv[4]),last=atof(argv[5]);
    double dx=box*2*pi/k/N;
    double eps=f/sqrt(6.)/2.435e18, trace=.003;
    vector<array<int,6>> ng(n);
    State q(m+2),der(m+2),p(m+2),b(m+2),c(m+2);
    double J=0;
    for(int i=0;i<n;i++){
        int ret=scanf("%lf%lf%lf%lf",&q[i].x,&q[i].y,&q[i+n].x,&q[i+n].y);
        assert(ret==4);
        J+=q[i].cross(q[i+n])/n;
        for(int j=0,t=1;j<d;j++,t*=N){
            int r=i/t%N;
            ng[i][2*j]=r==N-1?i-(N-1)*t:i+t;
            ng[i][2*j+1]=r==0?i+(N-1)*t:i-t;
        }
    }
    q[m+1].x=bath;
    double E=0,P=0,mx=0;
    auto rate=[&](State &r,State &dr){
        double a2=exp(-2*r[m].x)/(dx*dx),kin=0,pot=0,grad=0;
        mx=0; double sv=0,sx=0;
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
            sv+=v.y;sx+=x.x;dr[i]=v;
            dr[i+n]=x*(8*h*u)+z*a2;dr[i+n].y-=eps*trace*r[m+1].x;
        }
        E=(.5*(kin+grad*a2)+pot)/n;
        P=(.5*kin-grad*a2/6-pot)/n;
        double R=r[m+1].x;
        E+=R;P+=R*(1-trace)/3;
        double h=H*sqrt(E);
        for(int i=0;i<n;i++)dr[i+n]=dr[i+n]-r[i+n]*(3*h);
        dr[m]={h,h*((3*kin+grad*a2)/n+(4-trace)*R)};
        dr[m+1]={R*(eps*trace*sv/n-(4-trace)*h), -exp(3*r[m].x)*eps*trace*R*sx/n};
    };
    vector<State> T(5,State(m+2));
    auto step=[&](double dt){
        rate(q,der);
        for(int i=0;i<5;i++){
            int s=2*i+2;double h=dt/s;
            b.madd(q,h,der);p=q;
            for(int j=1;j<s;j++){
                rate(b,c);p.madd(p,2*h,c);p.q.swap(b.q);
            }
            rate(b,c);
            for(int j=0;j<=m+1;j++)T[i][j]=(p[j]+b[j]+c[j]*h)*.5;
            for(int row=i-1;row>=0;row--){
                double z=double(row+1)/(i+1);
                double h=z*z/(1-z*z);
                for(int j=0;j<=m+1;j++)
                    T[row][j]=T[row+1][j]+(T[row+1][j]-T[row][j])*h;
            }
        }
        q.q.swap(T[0].q);
    };
    rate(q,der);
    double E0=E,err=0,jerr=0,tau=0;
    for(int obs=0;obs<=int(last*4);obs++){
        while(tau<.25*obs-1e-12){
            double cap=.125/(ref*(1+15*mx+.13*d/dx));
            double dt=min(cap,.25*obs-tau);
            step(dt);tau+=dt;
        }
        if(obs!=0&&obs!=1999&&obs!=2319&&obs!=2399&&obs!=2483&&obs!=int(last*4))continue;
        rate(q,der);
        err=max(err,abs(E+q[m].y-E0));
        double charge=0,u=0,z=0,kr=0,ka=0,gr=0,ga=0;
        V mean{},orient{};
        auto da=[&](int i,int j){
            V a=q[i],b=q[j];
            return atan2(a.cross(b),a.x*b.x+a.y*b.y);
        };
        int strings=0,net=0;
        int sheets[2]={0,0};
        double minR=2,sin2=0,y2=0;
        auto hit=[&](int i,int j,int sign){
            V A=q[i],B=q[j];
            if(A.x*B.x>=0)return 0;
            double y=(A.x*B.y-A.y*B.x)/(A.x-B.x);
            if(sign*y<=0)return 0;
            return sign*(A.x>0?1:-1);
        };
        for(int i=0;i<n;i++){
            V x=q[i],v=q[i+n];
            double r=sqrt(x.norm());
            sin2+=x.y*x.y/(r*r); y2+=x.y*x.y; minR=min(minR,r);mean=mean+x;orient=orient+x*(1/r);
            u+=x.norm();charge+=x.cross(v);
            double a=x.cross(v)/r;
            ka+=a*a;kr+=v.norm()-a*a;
            for(int t=0;t<3;t++){
                int j=ng[i][2*t],next=2*((t+1)%3),kk=ng[j][next],l=ng[i][next];
                double dr=r-sqrt(q[j].norm());
                gr+=dr*dr;ga+=(q[j]-x).norm()-dr*dr;
                int wind=lround((da(i,j)+da(j,kk)+da(kk,l)+da(l,i))/(2*pi));
                for(int sign:{1,-1}){
                    int a=hit(i,j,sign);
                    assert(a+hit(j,kk,sign)+hit(kk,l,sign)+hit(l,i,sign)==wind);
                    sheets[sign==1?0:1]+=abs(a);
                }
                strings+=abs(wind);net+=wind;
            }
        }
        assert(net==0);
        jerr=max(jerr,abs(exp(3*q[m].x)*charge/n-J-q[m+1].y));
        double B=exp(q[m].x);
        double ang=.5*(ka+ga/(dx*dx*B*B))/n;
        double rad=.5*(kr+gr/(dx*dx*B*B))/n;
        printf("sample %.2f %.7g %.7g %d %.7g %.7g %.7g %.7g %.7g %.7g %.7g %.7g %.7g %.7g %.7g %.7g %.7g %.7g\n",tau-499.75,mean.norm()/n/u,sqrt(orient.norm())/n,strings,strings/(n*B*B*dx*dx),ang,rad,E-ang-rad-q[m+1].x,q[m+1].x,P/E,E,err,jerr,minR,sheets[0]/(n*B*dx),sheets[1]/(n*B*dx),sin2/n,y2/u);
    }
    fflush(stdout);
    assert(err<1.e-9&&jerr<1.e-12);
}
