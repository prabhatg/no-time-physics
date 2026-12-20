#include <array>
#include <vector>
#include <random>
#include <algorithm>
#include <iostream>
#include <iomanip>
#include <cmath>
#include <cassert>
#include <cstdint>
using namespace std;
using Word=uint64_t;
constexpr double pi=3.14159265358979323846;
constexpr int coeff[4][5]={{1,3,2,3,5},{0,-4,-2,-7,-25},{0,0,0,4,36},{0,0,0,0,-16}};
struct Site {
 double t,x,y,z;
};
bool causal(Site a,Site b) {
 double dt=b.t-a.t,dx=b.x-a.x,dy=b.y-a.y,dz=b.z-a.z;
 return dt>0 && dt*dt>dx*dx+dy*dy+dz*dz;
}
using Pair=array<double,2>;
Pair source(Site a) {
 double b=a.t<.25 ? sin(pi*4*a.t):0;
 return {b*b,b*b*cos(6*a.x)};
}
int main(){
 cout<<setprecision(9);
 mt19937_64 gen(34218);
 uniform_real_distribution<double> U;
 for(int rho:{256,1024,4096}){
   poisson_distribution<int> count(rho*pi/3);
   const double j=1/(2*pi*sqrt(6.*rho));
   for(int draw=0;draw<96;draw++){
     int n=count(gen),words=(n+63)/64;
     vector<Site> p;
     for(int a=0;a<n;a++){
       double t=1-sqrt(sqrt(U(gen))),r=(1-t)*cbrt(U(gen));
       double z=2*U(gen)-1,theta=2*pi*U(gen),R=r*sqrt(1-z*z);
       p.push_back({t,R*cos(theta),R*sin(theta),r*z});
     }
     sort(p.begin(),p.end(),[](Site a,Site b){return a.t<b.t;});
     for(int h=1;h<=4;h++) p.push_back({h*.25,0,0,0});
     // Only sprinkled sites can be intermediate, independent of external probes.
     vector<Word> pred((n+4)*words),succ(n*words);
     vector<array<Pair,5>> effective(n);
     double out[5][2][2][4]={};
     int emitted=0;
     for(int i=0;i<n+4;i++){
        if(i<n && p[i].t<.25)emitted++;
        int top=min(i,n);
        Word* pre=pred.data()+i*words;
        for(int a=0;a<top;a++) if(causal(p[a],p[i])){
           pre[a/64]|=Word(1)<<(a%64);
           if(i<n)succ[a*words+i/64]|=Word(1)<<(i%64);
        }
        double acc[5][2]={};
        for(int l=0;l<words;l++){
          for(Word b=pre[l];b;b&=b-1){
            int a=l*64+__builtin_ctzll(b);
            const Word *su=succ.data()+a*words;
            int rank=0;
            for(int k=l;k*64<top && rank<4;k++) rank+=__builtin_popcountll(su[k]&pre[k]);
            if(draw==0 && ((i>=n && a%47==0)||(i%167==0 && a%13==0))){
               int m=0;
               for(int z=a+1;z<top;z++)m+=causal(p[a],p[z]) && causal(p[z],p[i]);
               assert(min(4,m)==min(4,rank));
            }
            if(rank>3)continue;
            for(int r=0;r<5;r++)for(int k=0;k<2;k++)
              acc[r][k]+=coeff[rank][r]*effective[a][r][k];
            if(i>=n){
              auto f=source(p[a]);
              for(int r=0;r<5;r++)for(int k=0;k<2;k++)
                 out[r][k][0][i-n]+=j*coeff[rank][r]*f[k];
            }
          }
        }
        if(i<n){
          auto f=source(p[i]);
          for(int r=0;r<5;r++)for(int k=0;k<2;k++)
            effective[i][r][k]=f[k]-9*j*acc[r][k];
        }else{
          for(int r=0;r<5;r++)for(int k=0;k<2;k++)out[r][k][1][i-n]=j*acc[r][k];
        }
     }
     cout<<rho<<' '<<draw<<' '<<n<<' '<<emitted;
     for(auto& r:out)for(auto& k:r)for(auto& m:k)for(double z:m)cout<<' '<<z;
     cout<<'\n';
   }
 }
}
