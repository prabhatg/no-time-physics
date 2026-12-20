// One full order per trial. No independent interval sampling.
#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
using word=unsigned long long;
struct Event {
    double t,x,y,z,f,g;
    bool operator<(Event other) const {return t<other.t;}
};
double bump(double x) {return abs(x)<1? exp(1-1/(1-x*x)):0.;}
double dsq(double a) {a=abs(a); a=min(a,1-a); return a*a;}
double tau2(const Event& p,const Event& q) {
    double d=p.t-q.t;
    return d*d-dsq(p.x-q.x)-dsq(p.y-q.y)-dsq(p.z-q.z);
}
struct Weights {
    double k,fac;
    vector<double> c;
    Weights(double k,double rho,int n): k(k),c(n+1) {
        double eps=1/(rho*pow(k,4));
        fac=eps/(sqrt(6.)*k*k); // L^2 beta
        double p[]={1,0,0,0};
        for(int i=0;i<=n;i++){
            c[i]=p[0]-9*p[1]+16*p[2]-8*p[3];
            for(int j=3;j>=0;j--) p[j]=(1-eps)*p[j]+(j?eps*p[j-1]:0);
        }
    }
    double avg(double x) const {
        double t=x/(k*k),s=M_PI/24*t*t;
        return exp(-s)*(1+s*(-9+s*(8-4*s/3)));
    }
};
int main(int argc,char **argv){
    double integral=stod(argv[1]);
    mt19937_64 rng(34164);
    uniform_real_distribution<double> U(0,1);
    cout << "# rho trial n k aperture early oracle probe sumsq gmass\n" << setprecision(8);
    for(int rho: {1800,3600}){
        poisson_distribution<int> count(rho/2.);
        for(int d=0;d<384;d++){
            int n=count(rng),nw=(n+63)/64;
            array<Weights,3> w={Weights(.16,rho,n),Weights(.20,rho,n),Weights(.25,rho,n)};
            vector<Event> E;
            for(int i=0;i<n;i++){
                double t=U(rng)*.5;
                E.push_back({t,U(rng),U(rng),U(rng),bump(10*t-1),bump(10*t-4)/integral});
            }
            sort(E.begin(),E.end());
            int ns=0,ng=n;
            while(ns<n&&E[ns].t<.2) ns++;
            while(ng>0&&E[ng-1].t>.3) ng--;
            // Future bitsets of sources, past bitsets of receivers.
            vector<word> F(ns*nw),P((n-ng+1)*nw);
            E.push_back({.4,0,0,0,0,0});
            double T[3]={},A[3]={},O[3]={},S[3]={},V[3]={},mass=0;
            for(int j=1;j<ng;j++){
                for(int i=0;i<min(j,ns);i++) if(tau2(E[i],E[j])>0)
                    F[i*nw+(j>>6)]|=1ULL<<(j&63);
            }
            for(int j=ng;j<=n;j++){
                word *past=P.data()+(j-ng)*nw;
                vector<pair<int,double>> pairs;
                for(int i=0;i<j;i++){
                    if(E[j].t<=E[i].t) break;
                    double h=tau2(E[i],E[j]);
                    if(h<=0) continue;
                    past[i>>6]|=1ULL<<(i&63);
                    if(j!=n&&i<ns) F[i*nw+(j>>6)]|=1ULL<<(j&63);
                    if(i<ns) pairs.emplace_back(i,h);
                }
                double row[3]={};
                double g=E[j].g/rho;
                mass+=g;
                for(auto [i,h]:pairs){
                    int rank=0;
                    for(int l=i>>6;l<min(nw,(j>>6)+1);l++)
                        rank+=__builtin_popcountll(F[i*nw+l]&past[l]);
                    if(d==0&&j%51==0){
                        int brute=0;
                        for(int l=i+1;l<j;l++)
                            if(E[l].t<E[j].t&&tau2(E[i],E[l])>0&&tau2(E[l],E[j])>0) brute++;
                        if(rank!=brute) return 2;
                    }
                    for(int a=0;a<3;a++){
                        row[a]+=E[i].f*w[a].c[rank];
                        O[a]+=g*E[i].f*w[a].avg(h)*w[a].fac;
                    }
                }
                for(int a=0;a<3;a++){
                    double r=row[a]*w[a].fac;
                    if(j==n){S[a]=r;continue;}
                    T[a]+=r*g;
                    if(E[j].t<.4) A[a]+=r*g;
                    V[a]+=r*r*g*g;
                }
            }
            for(int a=0;a<3;a++) cout <<rho<<" "<<d<<" "<<n<<" "<<w[a].k<<" "<<T[a]<<" "<<A[a]<<" "<<O[a]<<" "<<S[a]<<" "<<V[a]<<" "<<mass<<"\n";
        }
    }
}
