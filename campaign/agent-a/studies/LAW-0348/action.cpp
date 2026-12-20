#include <array>
#include <random>
#include <cmath>
#include <algorithm>
#include <iostream>
#include <iomanip>
#include <cstdint>
using namespace std;
constexpr int N=48;
using bits=uint64_t;
struct Order {
 int p[4][N],d;
 bits P[N],F[N];
 int hist[5],S;
 void update(){
  fill(P,P+N,0);fill(F,F+N,0);fill(hist,hist+5,0);
  for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){
    if(p[1][i]>p[1][j] || (d==4 && (p[2][i]>p[2][j] || p[3][i]>p[3][j])))continue;
    P[j]|=1ULL<<i;F[i]|=1ULL<<j;
  }
  for(int i=0;i<N;i++)for(bits v=F[i];v;v&=v-1){
   int j=__builtin_ctzll(v);
   ++hist[min(4,__builtin_popcountll(F[i]&P[j]))];
  }
  if(d==2) S=N-2*hist[0]+4*hist[1]-2*hist[2];
  else S=N-hist[0]+9*hist[1]-16*hist[2]+8*hist[3];
 }
 void print(int g,int chain,int i,int acc){
   int m=0,s=0;double v[N]={},J=1;
   for(int j=0;j<N;j++){
     m+=(j<24 && p[1][j]<24);
     s+=((j+.5)/N<.35 && (p[1][j]+.5)/N<.35);
     double q=1;
     for(bits b=P[j];b;b&=b-1)q-=v[__builtin_ctzll(b)]/N;
     v[j]=q; J-=q/N;
   }
   cout<<d<<','<<g<<','<<chain<<','<<i<<','<<acc<<','<<S;
   for(int v:hist)cout<<','<<v;
   cout<<','<<m<<','<<s<<','<<fixed<<setprecision(9)<<J<<'\n';
 }
};
int main(){
 cout<<"d,grid,chain,step,moves,S,b0,b1,b2,b3,b4,m,s,J\n";
 const double beta[]={0,.02,.08,.24,.60};
 for(int d:{2,4})for(int g=0;g<5;g++)for(int c=0;c<4;c++){
   mt19937_64 r(3481000+100*d+10*g+c);
   auto pick=[&](int n){uint64_t t=n,b=-t%t,x;do{x=r();}while(x<b);return int(x%t);};
   Order a{};a.d=d;
   for(int k=0;k<d;k++){
     for(int i=0;i<N;i++)a.p[k][i]=i;
     if(k && c<2)for(int i=N-1;i>0;i--)swap(a.p[k][i],a.p[k][pick(i+1)]);
     if(k && c==3)for(int i=0;i<N;i++)a.p[k][i]=(i/24)*24+23-i%24;
   }
   a.update();int acc=0;
   for(int i=-4095;i<=6144;i++){
     int k=1+pick(d-1),x=pick(N),y=pick(N-1);if(y>=x)y++;
     Order b=a;
     swap(b.p[k][x],b.p[k][y]); b.update();
     if((r()>>11)*0x1.0p-53 < exp(-beta[g]*(b.S-a.S))){a=b;acc++;}
     if(i==0)acc=0;
     if(i>0 && i%24==0){a.print(g,c,i,acc);acc=0;}
   }
 }
}
