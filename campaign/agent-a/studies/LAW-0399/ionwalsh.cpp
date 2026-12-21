// Exact Pauli transform for 12 real SU(2)-invariant spins. Lowest bit is ion 18.
#include <vector>
#include <array>
#include <algorithm>
#include <cmath>
#include <utility>
using namespace std;
constexpr int L=12,n=1<<L,m=243;
inline int pop(int z){return __builtin_popcount(z);}
inline void had(double *a){
    for(int d=1;d<n;d*=2)
      for(int i=0;i<n;i+=2*d)
        for(int k=i;k<i+d;k++){
           double x=a[k], y=a[k+d];
           a[k]=x+y;a[k+d]=x-y;
        }
}
struct Index {
    vector<pair<int,int>> entries[n], paulis[n]; // row pair offset, transformed masks
    int len=0;
    int zaxis[m];
    Index(bool compress){
        // Store the blocks Sz>=0. Complement other bit strings by a global X flip.
        array<int,n> loc;
        array<int,L+1> start{}, cnt{};
        for(int i=0;i<n;i++)loc[i]=cnt[pop(i)]++;
        for(int j=0;j<=L/2;j++){ start[j]=len;len+=cnt[j]*cnt[j];}
        for(int i=0;i<n;i++){
            int a=pop(i)<=L/2 ? i : n-1-i;
            int r=pop(a);
            for(int b=0;b<n;b++)if(pop(b)==r)
                entries[a^b].emplace_back(i,start[r]+cnt[r]*loc[a]+loc[b]);
        }
        for(int k=0;k<m;k++){
            array<int,3> masks{};
            for(int i=0,u=k;i<L;i++,u/=3){
                if(i%5==0)u=k;
                masks[u%3]|=1<<i;
            }
            zaxis[k]=masks[2];
            for(int r=0;r<n;r++){
                array<int,3> b={masks[0]&r,masks[1]&r,masks[2]&r};
                if((pop(b[0])|pop(b[1])|pop(b[2]))&1) continue;
                // Scalar Gibbs states allow exact axis permutations, finite DMRG may differ slightly.
                if(compress){
                    if(b[0]>b[2])swap(b[0],b[2]);
                    if(b[1]>b[2])swap(b[1],b[2]);
                    if(b[0]>b[1])swap(b[0],b[1]);
                }
                int sign=pop(b[1])%4 ? -1:1;
                paulis[b[0]+b[1]].emplace_back(b[1]+b[2],sign*(1+n*k+r));
            }
        }
    }
} ix(true), plain(false);
extern "C" int nf(){return ix.len;}
extern "C" void transform(double *rho,double *p,int backward){
    auto &map=backward==2?plain:ix;
    backward=backward==1;
    if(backward)fill_n(rho,ix.len,0.);
    else fill_n(p,n*m,0.);
    double a[n];
    for(int f=0;f<n;f++)if(!map.paulis[f].empty()){
        fill_n(a,n,0.);
        if(backward) {
            for(auto u:map.paulis[f])a[u.first]+=u.second>0?p[u.second-1]:-p[-u.second-1];
            had(a);
            for(auto u:ix.entries[f])rho[u.second]+=a[u.first];
        }else{
            for(auto u:ix.entries[f])a[u.first]=rho[u.second];
            had(a);
            for(auto u:map.paulis[f])p[abs(u.second)-1]=(u.second>0?1:-1)*a[u.first];
        }
    }
}
extern "C" void channel(double *p,double p1,double p2,int backward){
    double xy=sqrt((1-.75*p1)*(1-.75*p1-p2))-.25*p1;
    for(int k=0;k<m;k++){
        double *a=p+n*k;
        for(int d=1;d<n;d*=2){
            bool z=d&ix.zaxis[k];
            double gain=z?1-p1-p2:xy;
            double offset=z?-p2:0.;
            for(int i=0;i<n;i+=2*d)for(int j=i;j<i+d;j++){
                if(backward){
                    a[j]+=offset*a[j+d];
                    a[j+d]*=gain;
                }else a[j+d]=gain*a[j+d]+offset*a[j];
            }
        }
    }
}
extern "C" void walsh(double *p){for(int k=0;k<m;k++)had(p+n*k);}
