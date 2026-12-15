#include <algorithm>
#include <cmath>
#include <cstdio>
#include <random>
#include <vector>
struct Side{int row,s;};
int main(int argc,char**argv){
 int E,P,seed; if(scanf("%d%d%d",&E,&P,&seed)!=3)return 1;
 std::vector<std::vector<Side>> touching(E);
 std::vector<double> w(P),R(P),I(P),angle(E);
 int minimal=0;
 for(int r=0;r<P;r++){
   int n; if(scanf("%d",&n)!=1)return 1;
   w[r]=pow(.75,n-2);
   minimal+=n==2;
   for(int i=0;i<4;i++){
     int a;if(scanf("%d",&a)!=1)return 1;
     touching[a].push_back({r,i<2?1:-1});
   }
 }
 for(int pass=0;pass<=1;pass++){
   std::mt19937_64 gen(185000+2*seed+pass);
   auto u=[&](){return (gen()>>11)*0x1p-53;};
   for(double&x:angle)x=pass?0:2*M_PI*u();
   std::vector<double> sum(P);
   for(int j=0;j<E;j++)for(auto [r,s]:touching[j])sum[r]+=s*angle[j];
   for(int r=0;r<P;r++){R[r]=cos(sum[r]);I[r]=sin(sum[r]);}
   for(int n=1;n<=16;n++){
     int h=pass?17-n:n;
     double b=h/16.;
     for(int it=-64;it<128;it++){
       for(int j=0;j<E;j++){
         auto &t=touching[(it%2)?j:E-1-j];
         if(t.empty())continue;
         double a=0,c=0;
         for(auto [r,s]:t){a+=w[r]*R[r];c-=s*w[r]*I[r];}
         double cap=sqrt(a*a+c*c),x,y;
         do{
           double p=2*M_PI*u();x=cos(p);y=sin(p);
         }while(u()>exp(b*(a*x+c*y-cap)));
         for(auto [r,s]:t){
           double z=R[r];R[r]=z*x-I[r]*(s*y);I[r]=I[r]*x+z*(s*y);
         }
       }
       if(it>=0){
         double C=0,V=0,U=0;
         for(int r=0;r<P;r++){
           C+=w[r]*R[r];
           if(w[r]==1){V+=R[r];U+=2*R[r]*R[r]-1;}
         }
         printf("%d %d %d %.11g %.11g %.11g\n",pass,h,it,C,V/minimal,U/minimal);
       }
     }
   }
 }
}
