#include <cmath>
#include <complex>
#include <random>
#include <vector>
using namespace std;
using C=complex<double>;
struct M {C a[3][3];};
M adj(const M&x){
 M y;
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)y.a[j][i]=conj(x.a[i][j]);
 return y;
}
M operator*(const M&x,const M&y){
 M z;
 for(int i=0;i<3;i++)for(int j=0;j<3;j++){
    z.a[i][j]=x.a[i][0]*y.a[0][j]+x.a[i][1]*y.a[1][j]+x.a[i][2]*y.a[2][j];
 }
 return z;
}
C tr(const M&x){return x.a[0][0]+x.a[1][1]+x.a[2][2];}
mt19937_64 gen;
normal_distribution<double> normvar;
M haar(){
 M x;
 auto&u=x.a;
 for(int i=0;i<2;i++){
   for(int j=0;j<3;j++){double a=normvar(gen);double b=normvar(gen);u[i][j]=C(a,b);}
   if(i==1){
     C t=0;
     for(int j=0;j<3;j++)t+=conj(u[0][j])*u[1][j];
     for(int j=0;j<3;j++)u[1][j]-=t*u[0][j];
   }
   double n=0;for(int j=0;j<3;j++)n+=norm(u[i][j]);
   for(int j=0;j<3;j++)u[i][j]/=sqrt(n);
 }
 for(int j=0;j<3;j++){
   int k=(j+1)%3,l=(j+2)%3;
   u[2][j]=conj(u[0][k]*u[1][l]-u[0][l]*u[1][k]);
 }
 return x;
}
extern "C" double run(int seed,int hot,int n,int p,int* q,int* kind,double*beta,int steps,double*out){
 gen.seed(seed);normvar.reset();
 M I={};for(int i=0;i<3;i++)I.a[i][i]=1;
 vector<M> links(2*n);vector<vector<int>> occ(n);
 for(int i=0;i<n;i++){links[i]=hot?haar():I;links[i+n]=adj(links[i]);}
 for(int f=0;f<4*p;f++)occ[q[f]%n].push_back(f);
 auto plaquette=[&](int f){return tr((links[q[f]]*links[q[f+1]])*(links[q[f+2]]*links[q[f+3]]));};
 double action=0;
 for(int f=0;f<p;f++)action+=beta[f]*real(plaquette(4*f))/3;
 for(int t=-128;t<steps;t++){
    double accept=0;
    for(int i=0;i<n;i++)if(!occ[i].empty()){
       M next=haar(); M h={};
       for(int f:occ[i]){
          int* u=&q[f/4*4];int j=f%4;
          M b=(links[u[(j+1)%4]]*links[u[(j+2)%4]])*links[u[(j+3)%4]];
          if(q[f]>=n)b=adj(b);
          double w=beta[f/4]/3;
          for(int a=0;a<3;a++)for(int k=0;k<3;k++)h.a[a][k]+=w*b.a[a][k];
       }
       double delta=real(tr(next*h)-tr(links[i]*h));
       if(log((gen()>>11)*0x1p-53)<delta){
          links[i]=next;links[i+n]=adj(next);accept++;action+=delta;
       }
    }
    if(t<0)continue;
    double*row=out+t*7;
    row[0]=accept;
    for(int j=0;j<p;j++)if(kind[j]>=0){
        auto z=plaquette(4*j);
        row[2*kind[j]+1]+=real(z)/3;
        row[2*kind[j]+2]+=(norm(z)-1)/8;
    }
 }
 for(int f=0;f<p;f++)action-=beta[f]*real(plaquette(4*f))/3;
 return action;
}
