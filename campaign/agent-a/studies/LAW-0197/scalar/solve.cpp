// Floating proposals. No conclusions about the spectrum until check.cpp accepts.
#include <bits/stdc++.h>
using namespace std;
using V=vector<double>;
using I=long long;
constexpr I S=10000000000LL;
int L,invh,R;
bool tight;
double shift;
double h,w[64],b[64],F[64][64];
int add[64][64];
int mod(int i){return (i+16*L)%L;}
void put(I i){cout.write((char*)&i,sizeof i);}
void dump(const V &v){cout.write((char*)v.data(),v.size()*sizeof(double));}
struct Config {
 double W;
 int u,p[7];
 unsigned char q[7],m[7],k;
};
vector<Config> cfg[8];
int choose[80][9];
void build(){
 choose[0][0]=1;
 for(int i=1;i<=L+7;i++){
  choose[i][0]=1;
  for(int j=1;j<=7;j++) choose[i][j]=choose[i-1][j]+choose[i-1][j-1];
 }
 cfg[0].push_back({});
 for(int n=1;n<=R;n++){
  for(int last=0;last<L;last++){
   for(int r=0;r<choose[last+n-1][n-1];r++){
    Config z{},y=cfg[n-1][r];
    z.u=mod(y.u+last);
    z.W=y.W+w[last];
    for(int j=0;j<y.k;j++){
     z.q[j]=y.q[j]; z.m[j]=y.m[j]; z.p[j]=y.p[j]+choose[last+n-2][n-1];
    }
    z.k=y.k;
    if(y.k && y.q[y.k-1]==last) ++z.m[y.k-1];
    else {z.q[y.k]=last;z.m[y.k]=1;z.p[y.k]=r;++z.k;}
    cfg[n].push_back(z);
   }
  }
 }
}
struct Cloud {
 int K,N;
 V v[8],a[8];
 double E;
 Cloud(int k):K(k),N(3),E(w[k]){
  for(int n=0;n<=N;n++){v[n].resize(cfg[n].size());a[n].resize(v[n].size());}
  v[0][0]=1;
 }
 double step(){
  fill(a[N].begin(),a[N].end(),0.);
  for(int n=N;n>=1;n--){
   fill(a[n-1].begin(),a[n-1].end(),0.);
   for(size_t r=0;r<cfg[n].size();r++){
    auto &z=cfg[n][r];
    int i=mod(K-z.u);
    double t=a[n][r]/L;
    for(int j=0;j<z.k;j++)t+=z.m[j]*F[i][z.q[j]]*v[n-1][z.p[j]];
    double x=v[n][r]=h*t/(z.W+w[i]-E-(n==N?shift:0));
    for(int j=0;j<z.k;j++)a[n-1][z.p[j]]+=F[i][z.q[j]]*x;
   }
  }
  double u=h*a[0][0]/L;
  return w[K]-u;
 }
 void solve(){
  int count=0;
  for(int t=0;;t++){
   double u=step();
   count=abs(u-E)<1e-13?count+1:0;
   E+=0.65*(u-E);
   assert(t<300);
   if(count==7)break;
  }
  put(llround(E*S)); for(int n=0;n<=N;n++) dump(v[n]);
 }
};
struct Pair {
 int K;
 V v[8],a[8];
 double E,D[64],diag[64],src[64];
 int stride(int n){return L;}
 Pair(int k):K(k){
  for(int n=0;n<=R;n++){v[n].resize(cfg[n].size()*stride(n));a[n].resize(v[n].size());}
  for(int i=0;i<L;i++) D[i]=w[i]+w[mod(K-i)];
  E=*min_element(D,D+L)-(invh==1?.69:.15);
  for(int i=0;i<L;i++)v[0][i]=1/(D[i]-E);
  double y=accumulate(v[0].begin(),v[0].end(),0.)/L;
  for(double&x:v[0])x/=y;
 }
 void sweep(int n){
  fill(a[n-1].begin(),a[n-1].end(),0.);
  for(size_t r=0;r<cfg[n].size();r++){
   auto &z=cfg[n][r];
   int k=mod(K-z.u);
   double *u=v[n].data()+L*r,*A=a[n].data()+L*r;
   double *x[7],*y[7];
   for(int l=0;l<z.k;l++){
    x[l]=v[n-1].data()+L*z.p[l];y[l]=a[n-1].data()+L*z.p[l];
   }
   for(int i=0,j=k;i<L;i++,j=j?j-1:L-1){
    double g=A[i]/L;
    for(int l=0;l<z.k;l++){
     int q=z.q[l];
     g+=z.m[l]*(F[i][q]*x[l][add[i][q]]+F[j][q]*x[l][i]);
    }
    g=u[i]=h*g/(z.W+w[i]+w[j]-E-(n==R?shift:0));
    for(int l=0;l<z.k;l++){
     int q=z.q[l];
     y[l][add[i][q]]+=F[i][q]*g;
     y[l][i]+=F[j][q]*g;
    }
   }
  }
 }
 void step(){
  for(int n=R;n>0;n--)sweep(n);
  double lo=0,hi=1e9;
  for(int i=0;i<L;i++){
   int j=mod(K-i);
   double z=0;
   for(int q=0;q<L;q++){
    int a=mod(i-q),b=mod(j-q);
    z+=F[a][q]*F[a][q]/(w[a]+w[j]+w[q]-E)
      +F[b][q]*F[b][q]/(w[i]+w[b]+w[q]-E);
   }
   diag[i]=z*h*h/L;
   src[i]=h*a[0][i]/L-diag[i]*v[0][i]; assert(src[i]>0);
   hi=min(hi,D[i]-diag[i]);
  }
  for(int t=0;t<58;t++){
   double m=(lo+hi)/2,s=0;
   for(int i=0;i<L;i++)s+=src[i]/(D[i]-diag[i]-m);
   if(s>L)hi=m;else lo=m;
  }
  E=lo;
  for(int i=0;i<L;i++)v[0][i]=src[i]/(D[i]-diag[i]-E);
 }
 void solve(){
  int count=0;
  for(int z=0;;z++){
   double e=E;
   V x=v[0];
   step();
   double err=abs(E-e);
   for(int i=0;i<L;i++)err=max(err,abs(x[i]-v[0][i]));
   count=err<2e-12?count+1:0;
   if(z%25==0)cerr<<z<<" "<<E<<" "<<err<<" "<<clock()/1e6<<"s\n";
   if(tight?z==32:count==7)break;
   assert(z<500);
  }
  put(llround(E*S));
  for(int n=0;n<=R;n++)dump(v[n]);
 }
};
int main(int argc,char **argv){
 tight=(argc==2&&string(argv[1])=="tight");
 ios::sync_with_stdio(false);
 int W,T,C;cin>>W>>L>>invh>>C>>T;assert(W==8&&T==2&&C==0);
 h=1./invh;
 for(int i=0;i<L;i++){I z;cin>>z; w[i]=double(z)/S;}
 for(int i=0;i<L;i++){I z;cin>>z; b[i]=double(z)/100000;}
 for(int i=0;i<L;i++)for(int q=0;q<L;q++){add[i][q]=mod(i+q);F[i][q]=b[i]*b[add[i][q]];}
 cin>>R;
 build();
 for(int k=0;k<=L/2;k++){
   I cut,s;cin>>cut>>s;
   if(!tight)for(I u:{s,0LL}){
    shift=double(u)/S;
    Cloud(k).solve();
   }
 }
 for(int k : {0,L/4}){
  I cut,s;cin>>cut>>s;
  for(I u:{s,0LL}){
   if(tight && bool(k)!=(!u))continue;
   shift=double(u)/S;
   Pair(k).solve();
  }
 }
}
