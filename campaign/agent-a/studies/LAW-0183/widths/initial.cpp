#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;

int main(int argc,char**argv){
 const int N=atoi(argv[1]),F=atoi(argv[2]),start=atoi(argv[3]),T=256;
 int w=0,changes=0;
 const double a=8*asinh(.10652/2),q=exp(-2*a);
 mt19937_64 gen(1839000+N*1000+F*3+start);
 auto u=[&](){return (gen()>>11)*0x1p-53;};
 vector<int> h(T*N);
 for(auto &v:h)if(start)v=(gen()%101)-50;
 // Exact unnormalised one-sided mass for slopes 2a over l steps then 4a.
 double power[1024];
 for(int i=0;i<1024;i++)power[i]=pow(q,i);
 auto mass=[&](int l){
  assert(l>=0 && l<1024);
  return (1-power[l])*q/(1-q)+power[l]*q*q/(1-q*q);
 };
 auto tail=[&](int l,double z){
  for(int i=1;i<512;i++){
   z-=power[i+max(0,i-l)];
   if(z<=0)return i;
  }
  abort();
 };
 double cs[2][16],sn[2][16];
 for(int k=0;k<2;k++)for(int j=0;j<N;j++){
  double th=2*acos(-1.)*j*(k+1)/N;
  cs[k][j]=cos(th);sn[k][j]=sin(th);
 }
 // Time seam winding w. Reflection about conditional plateau with MH correction.
 for(int it=-4096;it<8192;it++){
  for(int t=0;t<T;t++)for(int j=0;j<N;j++){
   int b=h[t*N+(j+N-1)%N]-F,c=h[t*N+(j+1)%N]+F;
   int d=h[((t+T-1)%T)*N+j]-(t==0?w:0),e=h[((t+1)%T)*N+j]+(t==T-1?w:0);
   if(b>c)swap(b,c);
   if(d>e)swap(d,e);
   if(b>d)swap(b,d);
   if(c>e)swap(c,e);
   if(c>d)swap(c,d);
   int &x=h[t*N+j];
   if(it%4==0){
    double L=mass(c-b),R=mass(e-d),p=(L+R+d-c+1)*u();
    if(p<d-c+1)x=c+int(p);
    else if((p-=d-c+1)<L)x=c-tail(c-b,p);
    else x=d+tail(e-d,p-L);
   }else{
    int y=c+d-x;
    int cost=abs(y-b)+abs(y-e)-abs(x-b)-abs(x-e);
    if(cost<=0 || u()<exp(-a*cost))x=y;
   }
  }
  int shift=(gen()%2)*2-1,delta=0;
  for(int j=0;j<N;j++){
   int z=h[j]+w-h[(T-1)*N+j];
   delta+=abs(z+shift)-abs(z);
  }
  if(delta<=0 || u()<exp(-a*delta)){w+=shift;changes++;}
  if(it<0 || it%8!=7)continue;
  double row[3+4*T]={double(w),double(changes),0.};
  for(int t=0;t<T;t++){
   int chk=0;
   for(int j=0;j<N;j++){
    int el=F+h[t*N+j]-h[t*N+(j+N-1)%N];
    chk+=el;row[2]+=abs(el);
    for(int k=0;k<2;k++){
     row[3+(k*T+t)*2]+=el*cs[k][j];
     row[4+(k*T+t)*2]+=el*sn[k][j];
    }
   }
   assert(chk==N*F);
  }
  fwrite(row,sizeof(double),3+4*T,stdout);
 }
}
