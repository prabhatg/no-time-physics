// 4^4. Cache cosines between swaps. The state here consists entirely of curls.
#include "exact.cpp"
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cassert>
struct State {
 double P[1536]={},C[1536];
 int stage=0,pass=0;
 void set(int i,double d){P[i]+=d;C[i]=cos(P[i]);}
 void start(int hot){
   double A[1024];for(auto &x:A)x=hot*2*pi*(u()-.5);
   for(int p=0;p<1536;p++){
     auto e=edge[p];set(p,A[e[0]]+A[e[1]]-A[e[2]]-A[e[3]]);
   }
 }
 int update(double b,double m,int it){
   for(int i=0;i<1024;i++){
    double d=(u()-.5)*(u()<.035?2*pi:10*m),den=1.,num=1.,nc[6];int l=0;
    for(auto [j,s]:adj[i]){num*=b-C[j];den*=b-(nc[l++]=cos(P[j]+s*d));}
    if(den*u()<num){
     l=0;for(auto [j,s]:adj[i]){P[j]+=s*d;C[j]=nc[l++];}
    }
   }
   if(it%8)return 0;
   int p=gen()%6;
   double d=(gen()%2?1:-1)*2*pi/16,loss=0;
   for(int a=p;a<1536;a+=6)loss+=log((b-cos(P[a]+d))/(b-C[a]));
   if(log(u())>=-loss)return 0;
   for(int a=p;a<1536;a+=6)set(a,d);
   return 1;
 }
 void measure(double b){
   double h=0,flux=0,dev=0;
   for(int j=0;j<6;j++){
    double g=0,k=0,a[16]={};
    for(int x=0;x<V;x++){
      int l=x*6+j;
      double w=1/(b-C[l]),v=sin(P[l])*w;
      g+=v;k+=C[l]*w-v*v;
      a[plane[l]]+=remainder(P[l],2*pi)/(2*pi);
    }
    double s=0;for(double v:a){assert(abs(v-round(v))<1e-8);s+=round(v)/16;}
    for(double v:a)dev+=pow(round(v)-s,2);
    flux+=s*s;h+=k-g*g;
   }
   printf(" %.9g %.8g %.8g\n",h/1536,flux,dev);
 }
 static int plane[1536];
};
int State::plane[1536];
int main(int argc,char**argv){
 int hot=atoi(argv[1]),temper=atoi(argv[2]);init(183000+2*hot+temper);
 for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)for(int x=0;x<V;x++){
   int n=0;for(int k=0;k<4;k++)if(k!=i&&k!=j)n=4*n+x/sx[k]%4;
   State::plane[6*x+ind[i][j]]=n;
 }
 vector<double> a={.0668,.08,.10652,.14,.17,.2,.21,.215,.22,.23},m,b;
 vector<int> chosen;
 for(double y:a){
   if(m.size()&&temper){
    double z=m.back();int n=ceil(log(y/z)/(y>=.2?.014:.026));
    for(int j=1;j<n;j++)m.push_back(z*pow(y/z,double(j)/n));
   }
   chosen.push_back(m.size());m.push_back(y);
 }
 int n=m.size();vector<State>X(n);vector<int>id(n),ac(n),moves(n);
 for(int i=0;i<n;i++){id[i]=i;X[i].start(hot);b.push_back(cosh(8*asinh(m[i]/2)));}
 int trips=0,ends=0;
 for(int it=-2400;it<4800;it++){
   for(int i=0;i<n;i++)moves[i]+=X[id[i]].update(b[i],m[i],it);
   if(temper)for(int i=(it&1);i<n-1;i+=2){
     const double *A=X[id[i]].C,*B=X[id[i+1]].C;
     double l=b[i],r=b[i+1],ratio=1;
     for(int p=0;p<1536;p+=16){
       double num=1,den=1;
       for(int j=p;j<p+16;j++){num*=(l-A[j])*(r-B[j]);den*=(r-A[j])*(l-B[j]);}
       ratio*=num/den;
     }
     if(u()<ratio){swap(id[i],id[i+1]);ac[i]++;}
   }
   auto &cold=X[id[0]],&warm=X[id[n-1]];
   if(cold.stage==2)trips++;
   cold.stage=1;
   if(warm.stage==1){warm.stage=2;ends++;}
   if(it>=0 && it%6==0)for(int i:chosen){
     printf("%d %.7g %d %d",it,m[i],id[i],moves[i]);X[id[i]].measure(b[i]);
   }
 }
 fprintf(stderr,"%d %d count %d crossings %d returns %d min max %.5f %.5f\n",hot,temper,n,ends,trips,*min_element(ac.begin(),ac.end()-1)/3600.,*max_element(ac.begin(),ac.end()-1)/3600.);
}
