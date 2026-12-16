#include <cstdint>
#include <cstdlib>
#include <cassert>
using Z=long long;
using I=__int128;
I mag(I x){return x<0?-x:x;}
extern "C" void test(int n,Z d,Z* K,Z* R,Z* U,Z* out){
 assert(n>0&&n<2500&&d>0&&d<1000000);
 Z t=100000000000LL;
 for(int i=0;i<n;i++){
  I lower=R[n*i+i],sum=0;
  for(int j=0;j<n;j++){
   int a=n*i+j,b=n*j+i;
   assert(R[a]==R[b]&&U[a]==U[b]&&K[a]==K[b]);
   assert(mag(R[a])<100*t&&mag(U[a])<100*t&&mag(K[a])<1000000000);
   if(i!=j){lower-=mag(R[a]);assert(K[a]<=0);}
   sum+=K[a];
  }
  assert(lower*2>=t&&sum==d);
 }
 I A=0,B=0;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){
  I r=0,u=0;
  for(int k=0;k<n;k++){
   r+=I(R[i*n+k])*R[j*n+k];
   u+=I(R[i*n+k])*U[j*n+k];
  }
  I x=mag(r*d-I(K[i*n+j])*t*t), y=mag(u-I(i==j)*t*t);
  if(x>A)A=x;if(y>B)B=y;
 }
 A=A/(d*t)+1;B=B/t+1;assert(A<t&&B<t);
 out[0]=A;out[1]=B;
}
