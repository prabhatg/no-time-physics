#include <algorithm>
#include <cmath>
#include <random>
using namespace std;
static mt19937_64 gen;
const int L=4,V=256;
const double pi=acos(-1.);
int sx[]={1,4,16,64};
int step(int x,int i){return x+sx[i]*((x/sx[i])%L==L-1?1-L:1);}
int ind[4][4];
struct Side{int j,s;};
Side adj[1024][6];
int edge[1536][4];
extern "C" void init(int seed){
 gen.seed(seed);
 int deg[1024]={};
 for(int x=0;x<V;x++){
  int p=0;
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++,p++){
   ind[i][j]=p;
   int l[]={4*x+i,4*step(x,i)+j,4*step(x,j)+i,4*x+j};
   for(int k=0;k<4;k++){adj[l[k]][deg[l[k]]++]={6*x+p,k<2?1:-1};edge[6*x+p][k]=l[k];}
  }
 }
}
double u(){return (gen()>>11)*0x1p-53;}
extern "C" int proposal(double*A,double b,int n){
 double P[1536],c[1536];
 for(int p=0;p<1536;p++){
  auto e=edge[p];P[p]=A[e[0]]+A[e[1]]-A[e[2]]-A[e[3]];c[p]=b-cos(P[p]);
 }
 int flux=0;
 for(int it=0;it<n;it++){
  int z=gen()%8;
  if(!z){
   int i=gen()%4,j=(i+1+gen()%3)%4;
   if(j<i)swap(i,j);
   double d=(gen()%2?1:-1)*2*pi/16,loss=0;
   int p=ind[i][j];
   for(int a=p;a<1536;a+=6)loss+=log((b-cos(P[a]+d))/c[a]);
   if(log(u())< -loss){
    flux++;
    for(int x=0;x<V;x++){
     int a=6*x+p,xi=x/sx[i]%L,xj=x/sx[j]%L;
     A[4*x+j]+=d*xi;
     if(xi==L-1)A[4*x+i]-=d*L*xj;
     P[a]+=d;c[a]=b-cos(P[a]);
    }
   }
  }else if(z==1){
   int i=gen()%4; double d=2*pi*(u()-.5)/4;
   for(int x=0;x<V;x++)A[4*x+i]+=d;
  }else{
   int rev=gen()%2;
   for(int k=0;k<1024;k++){
    int i=rev?1023-k:k;
    double d=(u()-.5)*(u()<.035?2*pi:(b>1.25?3.:.92)),den=1.,num=1.,nc[6];int l=0;
    for(auto [j,s]:adj[i]){num*=c[j];den*=(nc[l++]=b-cos(P[j]+s*d));}
    if(den*u()<num){
     A[i]+=d;l=0;
     for(auto [j,s]:adj[i]){P[j]+=s*d;c[j]=nc[l++];}
    }
   }
  }
 }
 return flux;
}
