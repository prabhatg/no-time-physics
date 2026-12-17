#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <algorithm>
#include <vector>
#include <random>
using namespace std;
struct Edge{int p,s;};
const double pi=acos(-1.);
int main(int argc,char**argv){
 int W=atoi(argv[1]),L=atoi(argv[2]),T=atoi(argv[3]),hot=atoi(argv[4]),mass=atoi(argv[5]);
 int N=atoi(argv[6]),warm=10000,vol=L*L*T,n=(W-1)*3+1;
 double b=cosh(8*asinh(.05326));
 mt19937_64 gen(18300000+W*100000+L*1000+T*10+hot+mass*2);
 auto unif=[&](){return (gen()>>11)*0x1p-53;};
 vector<double> A(vol*n),P,c;
 vector<vector<Edge>> E(A.size());
 vector<vector<Edge>> faces;
 vector<int> chan;
 if(hot)for(auto& a:A)a=2*pi*(unif()-.5);
 int dx[]={1,L,L*L},sz[]={L,L,T};
 auto next=[&](int x,int i){return x+dx[i]*((x/dx[i])%sz[i]==sz[i]-1?1-sz[i]:1);};
 auto link=[&](int x,int j,int i){return j<1||j>=W?-1:x*n+1+(j-1)*3+i;};
 auto index=[&](int x,int j,int i){return x*(6*W-3)+3*j+i;};
 int other[3][3]={};
 auto add=[&](int ch,vector<Edge> B){
  double v=0;
  for(auto [l,s]:B)if(l>=0){E[l].push_back({(int)P.size(),s});v+=s*A[l];}
  P.push_back(v);c.push_back(b-cos(v));chan.push_back(ch);faces.push_back(B);
 };
 for(int x=0;x<vol;x++){
  for(int j=0;j<W;j++)for(int i=0;i<3;i++){
   vector<Edge> B={{link(x,j+1,i),1},{link(x,j,i),-1}};
   if(j==W-1){B.push_back({x*n,1});B.push_back({next(x,i)*n,-1});}
   assert(index(x,j,i)==(int)P.size());add(i,B);
  }
  for(int j=1;j<W;j++)for(int i=0;i<3;i++)for(int k=i+1;k<3;k++){
   other[i][k]=P.size()-x*(6*W-3)-3*(j-1);
   add(-1,{{link(x,j,i),1},{link(next(x,i),j,k),1},{link(next(x,k),j,i),-1},{link(x,j,k),-1}});
  }
 }
 auto plaq=[&](int x,int j,int i,int k){return j==0||j==W?0.:P[x*(6*W-3)+3*(j-1)+other[i][k]];};
 FILE*f=fopen(argv[7],"wb");assert(f);
 int moves=0;
 for(int it=-warm;it<12*N;it++){
  int acc=0;
  for(int l=0;l<(int)A.size();l++){
   double d=(unif()-.5)*(unif()<.045?2*pi:(mass==1?.94:4.2)),old=1.,nn=1.,co[6];
   int a=0;
   assert(E[l].size()==6);
   for(auto [p,s]:E[l]){old*=c[p];nn*=(co[a++]=b-cos(P[p]+s*d));}
   if(unif()*nn<old){
    acc++;A[l]+=d;a=0;
    for(auto [p,s]:E[l]){P[p]+=d*s;c[p]=co[a++];}
   }
  }
  if(it%8==0){
   int i=gen()%3;
   double d=(gen()%2?1:-1)*2*pi/(W*sz[i]),cost=0;
   for(int p=0;p<(int)P.size();p++)if(chan[p]==i)cost+=log((b-cos(P[p]+d))/c[p]);
   if(log(unif())< -cost){
    moves++;
    for(int x=0;x<vol;x++){
     A[x*n]-=d*W*(x/dx[i]%sz[i]);
     for(int j=1;j<W;j++)A[link(x,j,i)]+=d*j;
    }
    for(int p=0;p<(int)P.size();p++)if(chan[p]==i){P[p]+=d;c[p]=b-cos(P[p]);}
   }
  }
  if(it<0||it%4)continue;
  if(it%12==0)fwrite(A.data(),sizeof(double),A.size(),f);
  double g[3]={},h[3]={},w[3]={},pl=0,mon=0;
  auto wrap=[](double q){return remainder(q,2*pi);};
  for(int p=0;p<(int)P.size();p++){
   double v=0; for(auto [l,s]:faces[p])if(l>=0)v+=s*A[l];
   assert(abs(wrap(v-P[p]))<1.e-9);
   pl+=b-c[p];int i=chan[p];
   if(i<0)continue;
   double q=sin(P[p])/c[p];g[i]+=q;h[i]+=(b-c[p])/c[p]-q*q;w[i]+=wrap(P[p]);
  }
  for(int x=0;x<vol;x++)for(int j=0;j<W;j++)for(int i=0;i<3;i++)for(int k=i+1;k<3;k++){
   double v=wrap(plaq(x,j+1,i,k))-wrap(plaq(x,j,i,k));
   v-=wrap(P[index(next(x,i),j,k)])-wrap(P[index(x,j,k)]);
   v+=wrap(P[index(next(x,k),j,i)])-wrap(P[index(x,j,i)]);
   assert(abs(v/(2*pi)-round(v/(2*pi)))<1.e-8);
   mon+=abs(round(v/(2*pi)));
  }
  printf("%d %.7g %.10g %.7g %d",it,acc/double(A.size()),pl/P.size(),mon/(3.*W*vol),moves);
  for(int i=0;i<3;i++)printf(" %.9g %.7g",(h[i]-g[i]*g[i])/(W*vol),w[i]*sz[i]/(2*pi*vol));
  printf("\n");
 }
 fclose(f);
}
