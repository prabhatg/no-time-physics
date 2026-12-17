#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
using namespace std;
struct Side{int j,s;};
int main(int argc,char**argv){
 const double pi=acos(-1.);
 int X=atoi(argv[1]),L=atoi(argv[2]),T=atoi(argv[3]),V=X*L*L*T,hot=atoi(argv[4]),n=atoi(argv[5]),key=atoi(argv[6]);
 double m=atof(argv[7]),b=1+(cosh(8*asinh(m/2))-1)/4;
 mt19937_64 gen(18400000+key*1000+hot);
 auto u=[&](){return (gen()>>11)*0x1p-53;};
 int d[]={1,X,X*L,X*L*L},sz[]={X,L,L,T};
 auto wrap=[&](int x,int i){return (x/d[i])%sz[i]==sz[i]-1;};
 auto step=[&](int x,int i){return x+d[i]*(1-sz[i]*wrap(x,i));};
 vector<double>A(4*V),P(6*V),c(6*V);
 vector<vector<Side>> e(4*V);
 if(hot)for(double &v:A)v=2*pi*(u()-.5);
 for(int x=0;x<V;x++){
  int p=6*x;
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++,p++){
   int l[]={4*x+i,4*step(x,i)+j,4*step(x,j)+i,4*x+j};
   int s[]={1,i==0&&wrap(x,i)?-1:1,-1,-1};
   for(int k=0;k<4;k++){e[l[k]].push_back({p,s[k]});P[p]+=s[k]*A[l[k]];}
   c[p]=b-cos(P[p]);
  }
 }
 auto f=fopen(argv[8],"wb");
 for(int t=-10000;t<20*n;t++){
  int acc=0;
  for(int i=0;i<V*4;i++){
   double delta=(u()-.5)*(u()<.025?2*pi:m*4.5),num=1,den=1,nc[6];int k=0;
   for(auto [j,s]:e[i]){num*=c[j];den*=(nc[k++]=b-cos(P[j]+s*delta));}
   if(u()*den<num){k=0;acc++;A[i]+=delta;
    for(auto [j,s]:e[i]){P[j]+=s*delta;c[j]=nc[k++];}}
  }
  if(t%20)continue;
  double av=0,mx=0;
  for(double v:c){av+=b-v;mx=max(mx,v);}
  if(t>=0||t%500==0)printf("%d %.8g %.10g %.8g\n",t,acc/(4.*V),av/(6*V),mx);
  if(t<0)continue;
  // Random flat Z2 sheets. U^2 and principal plaquettes are unchanged.
  auto B=A;
  for(int i=1;i<4;i++)if(gen()&1)for(int x=0;x<V;x++)if(wrap(x,i))B[4*x+i]+=pi;
  fwrite(B.data(),sizeof(double),B.size(),f);
 }
 fclose(f);
}
