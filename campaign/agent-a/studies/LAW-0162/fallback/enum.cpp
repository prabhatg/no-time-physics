#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cmath>
#include <fstream>
using namespace std;
using V=array<int,4>;
V L={-1,-1,1,1};
int M,N,K,C,D,R,H;
V add(V a,V b,int s=1){for(int i=0;i<4;i++)a[i]+=s*b[i];return a;}
int chi2(V a){
 int s=0;for(int i=0;i<4;i++){int v=1;for(int j=0;j<4;j++)if(i!=j)v*=a[j]; s+=a[i]+v;}return s;
}
int x2(V a){return chi2(add(a,L))+chi2(add(a,L,-1));}
vector<V> rows;
V Z={};
long long cnt[6];
ofstream out("survivors.csv");
void rec(int i, int sk,int su,int sv,int U,int W,int a,int b,int q,bool bad){
 if(i==R){
 if(sk||su||sv||U<abs(2*N*b)||W<abs(2*M*a))return;
 cnt[0]++;
 if(q!=-3)return;
 cnt[1]++;
 if(bad)return;
 cnt[2]++;
 if(R+H==5){
  if(H&&chi2(add(rows[0],rows[0]))>0)return;
  for(int j=0;j<R;j++)for(int k=j+1;k<R;k++){
   V A=add(rows[j],rows[k]);if((H&&j==0?x2(A):chi2(A))>0)return;
  }
 }
 cnt[3]++;
 for(int j=H;j<R;j++)if(rows[j]==Z)return;
 cnt[4]++;
 out<<M<<","<<N<<","<<R+H<<","<<H;
 for(V v:rows)for(int x:v)out<<","<<x;out<<endl;return;
 }
 int num=(i==0&&H)?2:1;
 int lo=-K,hi=K;
 if(i>H)lo=rows[i-1][0]+rows[i-1][1], lo/=N;
 if(i==R-1){lo=max(lo,-sk);hi=min(hi,-sk);}
 for(int k=lo;k<=hi;k++){
 int ra=U-num*C*k*k,rb=W-num*D*k*k;
 if(ra<0)continue;int bound=rb-min(0,D)*(ra/C);if(bound<0)continue;
 int ux=floor(sqrt(ra/num)),vx=floor(sqrt(bound/num));
 for(int u=-ux;u<=ux;u++){
  if((N*k+u)%2|| (i==R-1&&u!=-su))continue;
  if(i>H&&N*k==rows[i-1][0]+rows[i-1][1]&&u<rows[i-1][0]-rows[i-1][1])continue;
  for(int v=-vx;v<=vx;v++){
   if((-M*k+v)%2||(i==R-1&&v!=-sv))continue;
   V r={(N*k+u)/2,(N*k-u)/2,(-M*k+v)/2,(-M*k-v)/2};
   if(i>H&&r[0]==rows[i-1][0]&&r[1]==rows[i-1][1]&&r[2]<rows[i-1][2])continue;
   int c=num==2?x2(r):chi2(r);
   rows.push_back(r);
   rec(i+1,sk+num*k,su+num*u,sv+num*v,ra-num*u*u,rb-num*v*v,a+num*k*u,b+num*k*v,q+c,bad||c>0);
   rows.pop_back();
  }
 }
 }
}
int main(){
 for(N=1;N<=3;N++)for(M=N+1;N*(2*M-N)<=20;M++){
  if(gcd(M,N)>1||M*N%2)continue;
  C=N*(2*M-N);D=M*(2*N-M);K=floor(sqrt(40/C));
  for(int n:{4,5})for(H=0;H<=1;H++){
   R=n-H;
   fill(cnt,cnt+6,0);
   rec(0,0,0,0,40,40,0,0,0,false);
   cout<<M<<' '<<N<<' '<<n<<' '<<H;
   for(int j=0;j<5;j++)cout<<' '<<cnt[j];cout<<endl;
  }
 }
}
