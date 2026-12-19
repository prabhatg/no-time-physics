#include <bits/stdc++.h>
using namespace std;
using bits=__uint128_t;
int n;
double eps,weight[84];
bits below[84];
int pc(bits b){return __builtin_popcountll(b)+__builtin_popcountll(b>>64);}
struct State{
 int p[81],q[81],links,rels,id;
 double S;
 void init(){
  links=rels=0;S=4*eps*n;
  for(int i=0;i<n;i++){
   q[p[i]]=i;
   bits seen=0;
   for(int j=i+1;j<n;j++) if(p[j]>p[i]){
    int k=pc(seen&below[p[j]]);
    seen|=bits(1)<<p[j]; S+=weight[k];links+=!k;rels++;
   }
  }
 }
 void check(){
  int l=0,r=0;double e=4*eps*n;
  for(int i=0;i<n;i++){
   assert(q[p[i]]==i);
   for(int j=i+1;j<n;j++)if(p[i]<p[j]){
    int c=0;for(int k=i+1;k<j;k++)c+=p[i]<p[k]&&p[k]<p[j];
    r++;l+=!c;e+=weight[c];
   }
  }
  assert(abs(S-e)<1e-7&&l==links&&r==rels);S=e;
 }
};
mt19937_64 gen;
double U(){return (gen()>>11)*0x1p-53;}
int dice(int k){return uniform_int_distribution<int>(0,k-1)(gen);}
bool move1(State& s,double beta){
 int i=dice(n);if(dice(4)==0){
  int j=dice(n);if(i==j)return false;
  State t=s;swap(t.p[i],t.p[j]);t.init();
  if(t.S<=s.S||U()<exp(beta*(s.S-t.S))){s=t;return true;}
  return false;
 }
 if(i==n-1)return false;
 bool dual=dice(2);
 int *p=dual?s.q:s.p,*q=dual?s.p:s.q;
 int a=min(p[i],p[i+1]),b=max(p[i],p[i+1]),sign=p[i]==a?-1:1;
 double d=weight[0];int dl=1;
 bits seen=0;
 for(int k=i-1;k>=0;k--)if(p[k]<b){
  if(p[k]<a){int j=pc(seen&~below[p[k]]);d+=weight[j+1]-weight[j];dl-=!j;}
  seen|=bits(1)<<p[k];
 }
 seen=0;
 for(int k=i+2;k<n;k++)if(p[k]>a){
  if(p[k]>b){int j=pc(seen&below[p[k]]);d+=weight[j+1]-weight[j];dl-=!j;}
  seen|=bits(1)<<p[k];
 }
 if(sign*d<=0||U()<exp(-beta*sign*d)){
  swap(p[i],p[i+1]);swap(q[a],q[b]);s.S+=sign*d;s.rels+=sign;s.links+=sign*dl;return true;
 }
 return false;
}
constexpr int K=20;
double grid[K]={0,.4,.65,.75,.80,.85,.90,.925,.95,.975,1,1.025,1.05,1.075,1.1,1.15,1.2,1.3,1.5,1.8};
int main(){
 ofstream orders("orders.dat"),raw("blocks.dat"),stats("chains.dat");
 orders<<setprecision(14);raw<<setprecision(10);stats<<setprecision(10);
 for(auto par:vector<pair<int,double>>{{30,.5},{50,.5},{80,.5},{50,.25},{50,1}}){
 n=par.first;eps=par.second;
 for(int i=0;i<=n;i++){
  below[i]=(bits(1)<<i)-1;
  double u=1-eps;
  weight[i]=-8*eps*eps*(pow(u,i)-(i?2*i*eps*pow(u,i-1):0)+(i>1?eps*eps*i*(i-1)*.5*pow(u,i-2):0));
 }
 for(int h=0;h<3;h++){
  gen.seed(3370000+10000*n+int(eps*100)+h);
  State S[K];double beta[K];int trips=0,phase[K]={},ac[K]={},sw[K]={};vector<double> E[K];
  double L[K]={},O[K]={},L2[K]={};
  for(int j=0;j<K;j++){
   beta[j]=grid[j]*(1.66+(4.09/eps-27.77)/n)/(n*eps*eps);
   auto& s=S[j];s.id=j;iota(s.p,s.p+n,0);
   if(h==1||(h==2&&j>=K/2)){reverse(s.p,s.p+n/2);reverse(s.p+n/2,s.p+n);}
   else shuffle(s.p,s.p+n,gen);
   s.init();s.check();
  }
  for(int t=-2000;t<6000;t++){
   for(int j=0;j<K;j++)for(int m=0;m<16;m++){bool yes=move1(S[j],beta[j]);if(t>=0)ac[j]+=yes;}
   for(int j=t&1;j<K-1;j+=2)if(U()<exp((beta[j+1]-beta[j])*(S[j+1].S-S[j].S))){
    swap(S[j],S[j+1]);if(t>=0)sw[j]++;
   }
   if(t%200==0)for(auto& s:S)s.check();
   if(t<0)continue;
   if(phase[S[0].id]==2)trips++;
   phase[S[0].id]=1;
   if(phase[S[K-1].id]==1)phase[S[K-1].id]=2;
   for(int j=0;j<K;j++){
    auto& s=S[j];E[j].push_back(s.S);
    L[j]+=s.links;L2[j]+=s.links*s.links;O[j]+=s.rels;
    if(t%100==99){
     double sum=0,sq=0;
     for(int k=t-99;k<=t;k++){sum+=E[j][k];sq+=E[j][k]*E[j][k];}
     raw<<sum/100<<' '<<sq/100<<' '<<L[j]/100<<' '<<L2[j]/100<<' '<<O[j]/100<<'\n';
     L[j]=L2[j]=O[j]=0;
    }
    if(eps==.5&&j<2&&t%60==59){
     orders<<n<<' '<<beta[j]<<' '<<eps<<' '<<h<<' '<<t/60;
     for(int k=0;k<n;k++)orders<<' '<<s.p[k];
     orders<<'\n';
    }
   }
  }
  for(int j=0;j<K;j++){
   stats<<n<<' '<<eps<<' '<<h<<' '<<j<<' '<<beta[j]<<' '<<ac[j]/96000.<<' '<<sw[j]/3000.<<' '<<trips;
   auto z=E[j];
   for(int power=0;power<2;power++){
    double mean=accumulate(z.begin(),z.end(),0.)/6000;
    for(auto& y:z)y-=mean;
    double V=inner_product(z.begin(),z.end(),z.begin(),0.);
    double tau=1;
    for(int k=1;k<=1500;k+=2){
     double rho=(inner_product(z.begin()+k,z.end(),z.begin(),0.)+inner_product(z.begin()+k+1,z.end(),z.begin(),0.))/V;
     if(rho<=0)break;
     tau+=2*rho;
    }
    stats<<' '<<tau<<' '<<6000/tau;
    for(auto& y:z)y*=y;
   }
   stats<<'\n';
  }
  orders.flush();stats.flush();raw.flush();cout<<n<<" "<<eps<<" "<<h<<" "<<trips<<endl;
 }
 }
}
