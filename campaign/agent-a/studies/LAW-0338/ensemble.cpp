// Direct, unprojected M determinants. No absolute-value clipping or empirical floor.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <random>
#include <vector>
#include <numeric>
using namespace std;
const int N=80,K=24;
const double S[K]={0,0,0,0,0,0,.25,.5,.75,1,1.25,1.5,1.75,2,2.25,2.5,2.75,3,3.5,4,5,6,7,8};
const int target[]={5,9,13,19,23};
bool damp;
double temp[K];
int n;
double wt[N],beta0;
using mask=__uint128_t;
struct Host{
 int p[N],id;
 double action,ld,rel,link,height;
 void eval(){
  // Build exact dyadic entries. A permutation always orders the lower triangle.
  double A[N][N];int h[N]={};action=2*n;rel=link=height=0;
  for(int i=0;i<n;i++){
   mask seen=0;A[i][i]=-.5625;
   height=max(height,double(++h[i]));
   for(int j=i+1;j<n;j++){
    double a=0;
    if(p[j]>p[i]){
     h[j]=max(h[j],h[i]);rel++;
     mask b=mask(1)<<p[j],q=seen&(b-1);seen|=b;
     int k=__builtin_popcountll(q)+__builtin_popcountll(q>>64);
     a=.25*wt[k];action-=2*wt[k];link+=k==0;
    }
    A[i][j]=A[j][i]=a;
   }
  }
  if(damp){
   // M^2 + I/4, Cholesky factorization followed by log of diagonal pivots.
   double G[N][N]={};ld=0;
   // A is symmetric, so this is the same k order as row dot products.
   for(int i=0;i<n;i++)for(int k=0;k<n;k++){
    double f=A[i][k];if(!f)continue;
    for(int j=0;j<=i;j++)G[i][j]+=f*A[k][j];
   }
   for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
    double v=G[i][j];
    if(i==j)v+=.25;
    for(int k=0;k<j;k++)v-=G[i][k]*G[j][k];
    if(i==j){assert(v>0);G[i][i]=sqrt(v);ld+=log(G[i][i]);}
    else G[i][j]=v/G[j][j];
   }
   return;
  }
  // Partial row pivoting with no determinant regularization.
  ld=0;
  for(int i=0;i<n;i++){
   int k=i;
   for(int j=i+1;j<n;j++)if(abs(A[j][i])>abs(A[k][i]))k=j;
   if(k!=i)for(int j=i;j<n;j++)swap(A[k][j],A[i][j]);
   if(abs(A[i][i])<1e-14){
    cerr<<"inspect pivot "<<i<<" "<<A[i][i]<<" n="<<n<<" host ";
    for(int j=0;j<n;j++)cerr<<p[j]<<' ';
    cerr<<endl;
    if(A[i][i]==0)abort();
   }
   ld+=log(abs(A[i][i]));
   for(int j=i+1;j<n;j++){
    double f=A[j][i]/A[i][i];
    if(f)for(int l=i+1;l<n;l++)A[j][l]-=f*A[i][l];
   }
  }
  assert(isfinite(ld));
 }
};
mt19937_64 g,control;
double U(mt19937_64 &r){return (r()>>11)*0x1p-53;}
int draw(int m){return uniform_int_distribution<int>(0,m-1)(g);}
bool accept(double d){return d>=0||U(g)<exp(d);}
bool proposal(Host& a,double s,double temp0){
 Host b=a;int k=draw(8);
 if(!k)shuffle(b.p,b.p+n,g);
 else{
  int i=draw(n),j=k<=3?draw(n):min(i+1,n-1);
  if(i==j)return false;
  if(draw(2)){i=find(b.p,b.p+n,i)-b.p;j=find(b.p,b.p+n,j)-b.p;}
  swap(b.p[i],b.p[j]);
 }
 b.eval();
 if(accept(temp0*(a.action-b.action)+.5*s*(a.ld-b.ld))){a=b;return true;}
 return false;
}
bool isB(const Host &h){
 for(int i=0;i<n;i++)if(h.p[i]!=(i<n/2?n/2-1-i:n+n/2-1-i))return false;
 return true;
}
void escape(Host& a,double s,double temp0){
 Host b=a;iota(b.p,b.p+n,0);
 if(draw(1000)==0){reverse(b.p,b.p+n/2);reverse(b.p+n/2,b.p+n);}
 else shuffle(b.p,b.p+n,g);
 if(isB(a)&&isB(b))return;
 double shift=log1p(tgamma(n+1.)/999.);
 b.eval();
 if(accept(temp0*(a.action-b.action)+.5*s*(a.ld-b.ld)+(int(isB(a))-int(isB(b)))*shift))a=b;
}
void ranktest(const int *p,double *y){
 double u[N],v[N];
 for(int i=0;i<n;i++){u[i]=U(control);v[i]=U(control);}
 sort(u,u+n);sort(v,v+n);
 for(int i=0;i<n;i++){
  int j=p[i];
  double a=(i+.5)/n,b=(j+.5)/n,c=a-(i+1.)/(n+1),d=b-(j+1.)/(n+1);
  a-=u[i];b-=v[j];
  y[0]+=(a+b)*(a+b)/n;y[1]+=(a-b)*(a-b)/n;
  y[2]+=(c+d)*(c+d)/n;y[3]+=(c-d)*(c-d)/n;
 }
 y[2]+=1./(3*(n+1));y[3]+=1./(3*(n+1));
}
int main(int argc,char **argv){
 assert(argc==4);int mode=atoi(argv[3]);damp=mode>0;int bottom=damp?0:5; n=atoi(argv[1]);int run=atoi(argv[2]);assert(n==50||n==80);
 const int seed=338100+100000*mode+10*n+run;g.seed(seed);control.seed(1000000+seed);
 beta0=1.6*(1.66-19.59/n)/n;
 for(int i=0;i<n;i++)wt[i]=ldexp(1.-2*i+.5*i*(i-1),-i);
 Host H[K]={};int marked[K]={},trips=0,local[K]={},sw[K]={};
 for(int k=bottom;k<K;k++){
  temp[k]=beta0*min(1.,k/5.);auto &a=H[k];a.id=k;iota(a.p,a.p+n,0);
  bool special=(mode==3?k!=0:k==K-1);
  if(run==0||(mode>=2&&!special))shuffle(a.p,a.p+n,g);
  if(run==2&&(mode<2||special)){reverse(a.p,a.p+n/2);reverse(a.p+n/2,a.p+n);}
  a.eval();
 }
 cout<<setprecision(13);
 double low[K],high[K];
 for(int j=0;j<K;j++){low[j]=1e6;high[j]=-1e6;}
 int burn=mode==3?100:mode==2?1000:500,total=mode==3?0:mode==2?2000:1500;
 int melt[K]={},refresh[K]={};
 for(int t=-burn;t<total;t++){
  if(damp){
   auto &h=H[0];if(refresh[h.id]==0)refresh[h.id]=t+burn+1;shuffle(h.p,h.p+n,g);h.eval();
   local[0]+=t>=0?3:0;
  }
  if(mode>=2&&t%10==0)for(int k=1;k<K;k++)escape(H[k],S[k],temp[k]);
  for(int k=(damp?1:bottom);k<K;k++)for(int q=0;q<3;q++){
   bool moved=proposal(H[k],S[k],temp[k]);
   if(t>=0)local[k]+=moved;
  }
  for(int k=bottom+(t&1);k<K-1;k+=2)if(accept((temp[k+1]-temp[k])*(H[k+1].action-H[k].action)+.5*(S[k+1]-S[k])*(H[k+1].ld-H[k].ld))){
   swap(H[k],H[k+1]);sw[k]+=t>=0;
  }
  if(mode>=2)for(int k=0;k<K;k++){
   int id=H[k].id;
   if(melt[id]==0&&H[k].link<.25*n*(n-1)/2)melt[id]=t+burn+1;
  }
  if(t<0)continue;
  if(marked[H[bottom].id]==2)trips++;
  marked[H[bottom].id]=1;
  if(marked[H[K-1].id]==1)marked[H[K-1].id]=2;
  for(int k:target){
   auto &a=H[k];double r[4]={};ranktest(a.p,r);
   cout<<"D "<<S[k]<<' '<<a.action<<' '<<a.ld<<' '<<a.rel<<' '<<a.link<<' '<<a.height;
   for(double v:r)cout<<' '<<v;
   cout<<'\n';
   low[k]=min(low[k],a.ld);high[k]=max(high[k],a.ld);
  }
  int p[N];iota(p,p+n,0);shuffle(p,p+n,control);double u[4]={};ranktest(p,u);
  cout<<"U";for(double v:u)cout<<' '<<v;cout<<'\n';
 }
 if(mode>=2&&run==2){
  for(int i=mode==3?1:K-1;i<K;i++)cout<<"M "<<i<<' '<<melt[i]<<' '<<refresh[i]<<'\n';
 }
 if(mode==3)return 0;
 cout<<"T "<<n<<' '<<run<<' '<<trips<<'\n';
 for(int k=bottom;k<K;k++)cout<<"A "<<S[k]<<' '<<local[k]<<' '<<sw[k]<<'\n';
 for(int k:target){
  cout<<"P "<<S[k]<<' '<<low[k]<<' '<<high[k];
  for(int i=0;i<n;i++)cout<<' '<<H[k].p[i];
  cout<<'\n';
 }
}
