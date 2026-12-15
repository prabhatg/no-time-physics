#include <algorithm>
#include <cassert>
#include <array>
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
const double pi=acos(-1.);
struct Side{int j,s;};
int main(int argc,char**argv){
 int L=atoi(argv[1]),hot=atoi(argv[2]),V=L*L*L*L;
 double m=atof(argv[3]),b=cosh(8*asinh(m/2));
 mt19937_64 gen(1810000+L*100+hot*10+int(m*10));
 auto rand01=[&](){return (gen()>>11)*0x1p-53;};
 vector<double> A(4*V),P(6*V),c(6*V);
 vector<vector<Side>> edges(4*V);
 int dx[]={1,L,L*L,L*L*L};
 auto step=[&](int x,int i){return x+dx[i]*((x/dx[i])%L==L-1?1-L:1);};
 int ix[4][4]={};
 if(hot)for(auto& a:A)a=2*pi*(rand01()-.5);
 for(int x=0;x<V;x++){
  int p=0;
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++,p++){
   ix[i][j]=p;
   int l[]={4*x+i,4*step(x,i)+j,4*step(x,j)+i,4*x+j};
   for(int k=0;k<4;k++){
    int s=k<2?1:-1;edges[l[k]].push_back({6*x+p,s});
    P[6*x+p]+=s*A[l[k]];
   }
   c[6*x+p]=b-cos(P[6*x+p]);
  }
 }
 int extra=argc>5?atoi(argv[5]):0;int accepted=0;
 FILE *f=fopen(argv[4],"wb");
 int warm=L<=6?1200:800, ns=L<=6?2400:1600;
 for(int it=-warm;it<ns;it++){
  int accept=0;
  for(int i=0;i<4*V;i++){
   double delta=(rand01()-.5)*(rand01()<.035?2*pi:(m>.2?4.:.86));
   double den=1.,num=1.,nc[6];int k=0;
   for(auto [j,s]:edges[i]){
    num*=c[j];den*=(nc[k++]=b-cos(P[j]+s*delta));
   }
   if(den*rand01()<num){
    k=0;accept++;A[i]+=delta;
    for(auto [j,s]:edges[i]){P[j]+=s*delta;c[j]=nc[k++];}
   }
  }
  if((extra==2 || (extra==3 && it>=-400)) && it%8==0){
   int i=gen()%4,j=(i+1+gen()%3)%4;
   if(j<i)swap(i,j);
   double delta=(gen()%2?1:-1)*2*pi/(L*L),loss=0;
   int p=ix[i][j];
   for(int x=0;x<V;x++){
    int a=6*x+p;
    loss+=log((b-cos(P[a]+delta))/c[a]);
   }
   if(log(rand01())< -loss){
    accepted++;
    for(int x=0;x<V;x++){
     int a=6*x+p,xi=x/dx[i]%L,xj=x/dx[j]%L;
     A[4*x+j]+=delta*xi;
     if(xi==L-1)A[4*x+i]-=delta*L*xj;
     P[a]+=delta;
     c[a]=b-cos(P[a]);
    }
   }
  }
  if(it<0||it%4)continue;
  if(it%(ns/(extra?100:20))==0 && L<=4 && m<.2){
   auto B=A;
   if(extra)for(int i=0;i<4;i++){
    double v=2*pi*rand01()/L;
    for(int x=0;x<V;x++)B[4*x+i]+=v;
   }
   fwrite(B.data(),sizeof(double),B.size(),f);
  }
  double q=0,mon=0,H=0,corr[3]={};
  for(int j=0;j<6;j++){
   double g=0,k=0;
   for(int x=0;x<V;x++){
    int l=6*x+j;
    q+=b-c[l];double a=sin(P[l])/c[l];
    g+=a;k+=(b-c[l])/c[l]-a*a;
   }
   H+=k-g*g;
  }
  vector<complex<double>> v(L);
  for(int x=0;x<V;x++){
   v[x/dx[3]]+=polar(1.,2*pi*(x%L)/L)*sin(P[6*x]);
   for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int k=j+1;k<4;k++){
    auto d=[&](int i,int j,int k){
     int a=ix[j][k];return remainder(P[6*step(x,i)+a],2*pi)-remainder(P[6*x+a],2*pi);
    };
    mon+=abs(round((d(i,j,k)-d(j,i,k)+d(k,i,j))/(2*pi)));
   }
  }
  for(int i=0;i<3;i++)for(int t=0;t<L;t++)corr[i]+=real(v[t]*conj(v[(t+i)%L]));
  if(extra){
   double flux=0;
   for(int j=0;j<6;j++){
    double sum=0;
    for(int x=0;x<V;x++)sum+=remainder(P[6*x+j],2*pi);
    flux+=pow(sum/(2*pi*L*L),2);
   }
   printf("%.7g %d ",flux,accepted);
  }
  printf("%d %.7g %.10g %.10g %.10g %.10g %.10g %.10g\n",it,accept/(4.*V),q/(6*V),mon/(4*V),H/(6*V),corr[0]/V,corr[1]/V,corr[2]/V);
 }
 fclose(f);
}
