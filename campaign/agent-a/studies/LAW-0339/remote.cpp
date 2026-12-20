// Independent Poisson strips and squares. Input units match remote-plan.md.
#include <cmath>
#include <algorithm>
#include <array>
#include <vector>
#include <random>
#include <cassert>
#include <cstdio>
using namespace std;
using Real=double;
using RNG=mt19937_64;
double uni(RNG& g){ return ((g()>>12)+.5)*0x1p-52; }
double J(double t){
    if(t<=0)return 0;
    if(t>=1)return 1;
    return 1/(1+exp(1/t-1/(1-t)));
}
double chi(double t){return 1-J(8*t-1);}
double b(double u){return J(16*u-8)*J(12-16*u);}
struct Point{double u,v; int idx;};
array<double,2> trial(RNG& g, int density, bool check){
    // In strip trials v is density times the null coordinate.
    bool strip=density==0;
    double uMax=strip?.75:.25,vMax=strip?512:.25,rate=uMax*(strip?1:density);
    vector<Point> a;
    for(double v=-log(uni(g))/rate;v<vMax;v-=log(uni(g))/rate)
        a.push_back(Point{uMax*uni(g),v,(int)a.size()+1});
    vector<int> tree(a.size()+1);
    vector<double> old;
    if(check)for(auto p:a)old.push_back(p.u);
    sort(a.begin(),a.end(),[](auto p,auto q){return p.u<q.u;});
    double w=0,c=0;
    double prev=-1;
    for(auto [u,v,i]:a){
        assert(u>prev);prev=u;
        int k=0;
        for(int j=i-1;j;j-=j&(-j))k+=tree[j];
        for(int j=i;j<=(int)a.size();j+=j&(-j))tree[j]++;
        if(check){
            int cnt=0;
            for(int j=0;j<i-1;j++)cnt+=old[j]<u;
            assert(cnt==k);
        }
        double field=strip?b(u):u*v*chi(u)*chi(v);
        c+=(!k)*field;
        w+=ldexp(field*(1-2*k+k*(k-1)/2),-k-1);
    }
    return {w,c};
}
int main(){
    RNG gs(339884),gl(339885);
    for(int d:{0,4096,16384,65536}){
        int M=d?32:1024;
        for(int batch=0;batch<32;batch++){
            for(int j=0;j<M;j++){
                auto [w,c]=trial(d?gl:gs,d,batch==0&&j<4);
                printf("%d %d %.16g %.16g\n",d,batch,w,c);
            }
        }
    }
}
