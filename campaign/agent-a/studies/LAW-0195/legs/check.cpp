// Independent integer checker. No solver headers. 128-bit bounds in README.
#include <cassert>
#include <cstdlib>
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;
using I=long long;
using Z=__int128;
using V=vector<Z>;
constexpr I S=10000000000LL,baseeps=100;
I eps=baseeps;
int L,F;
I bfac[64];
int weight;
I vertex(int p,int r){
 I val=bfac[p]*bfac[r];
 return weight==4 ? val*bfac[(r-p+L)%L]/100000 : val;
}
I w[64],d[2],h;
I get(I bound=100*S){
 I x=0;cin.read((char*)&x,8);assert(cin && 0<=x && x<=bound);return x;
}
V readvec(int n){
 V v(n);I unit=get(L==16&&weight==4&&h==1?100000:10000);for(auto &x:v){x=Z(unit)*get(8500000000000000000LL);assert(x>0);}return v;
}
int md(int i){return (i+5*L)%L;}
void test(I E,I D,Z amp,Z rhs){
 Z t=Z(D-E)*amp*L*16-rhs,err=Z(eps)*amp*L*16;
 if(t>err||t< -err){cerr<<"rejected at "<<E<<" "<<D<<" "<<(double)amp<<endl;std::exit(2);}
}
int powL(int n){int v=1;while(n--)v*=L;return v;}
// A charge and its private photon cloud, optionally with a second such cluster.
// Enumerate ordered photon lists. Read only sorted representatives.
I separated(int a,int k,int l=-1){
 I E=get(20*S);int n=F?2+a:a;
 V v[4][3];
 for(int j=0;j<=n;j++)v[j][0]=readvec(powL(j));
 if(l>=0)for(int i=0;i<2;i++)for(int j=1;j<=2;j++)v[i][j]=readvec(powL(i+j));
 auto call=[&](int i,int j,int *x,int *y){
  int ind=0;for(int r=0;r<i;r++)ind=L*ind+x[r];for(int r=0;r<j;r++)ind=L*ind+y[r];
  return v[i][j][ind];
 };
 for(int i=0;i<=n;i++)for(int j=0;j<=2;j++)if(v[i][j].size())
 for(int index=0;index<powL(i+j);index++){
  int x[4],y[3],tmp=index,p=k,r=l;I D=0;
  for(int u=j-1;u>=0;u--){y[u]=tmp%L;tmp/=L;r-=y[u];D+=w[y[u]];}
  for(int u=i-1;u>=0;u--){x[u]=tmp%L;tmp/=L;p-=x[u];D+=w[x[u]];}
  if(!is_sorted(x,x+i)||!is_sorted(y,y+j))continue;
  D+=w[md(p)]+d[(a+i)%2];if(l>=0)D+=w[md(r)]+d[j%2];
  Z sum=0;
  for(int side=0;side<=(l>=0);side++){
   int pos=md(side?r:p);
   int count=side?j:i,*src=side?y:x;
   auto val=[&](int t,int *z){return side?call(i,t,x,z):call(t,j,z,y);};
   for(int u=0;u<count;u++){
    int z[4],t=0;for(int f=0;f<count;f++)if(f!=u)z[t++]=src[f];
    sum+=Z(L)*val(t,z)*vertex(pos,md(pos+src[u]));
   }
   if(i+j<3 && j+side<3 && !v[i+!side][j+side].empty())for(int q=0;q<L;q++){
    int z[4],u=0;while(u<count&&src[u]<q){z[u]=src[u];u++;}
    z[u]=q;for(;u<count;u++)z[u+1]=src[u];
    sum+=Z(val(count+1,z))*vertex(pos,md(pos-q));
   }
  }
  test(E,D,call(i,j,x,y),h*sum);
 }
 return E;
}
// For equal labels use the smaller momentum index. Otherwise use excited momentum.
#include "source.inc"
I pairlevel(int K,I g){
 Record stat;
 I E=get(20*S);
 V x=readvec(L),y=readvec(L*L),z;
 vector<V> v(L*L),u(L*L*L);
 if(F){
  z=readvec(L*L);
  for(int q=0;q<L;q++)for(int r=q;r<L;r++)v[q*L+r]=readvec(L);
  for(int q=0;q<L;q++)for(int r=q;r<L;r++)for(int s=r;s<L;s++)
   u[(q*L+r)*L+s]=readvec(L);
 }
 auto amp=[&](int a,int b,int i,int j,int n,int q,int r,int s)->Z{
  i=md(i);j=md(j);
  int t=a==b?min(i,j):(a?i:j);
  if(!n)return x[t];
  if(n==1)return (a?z:y)[q*L+t];
  if(q>r)swap(q,r);
  if(n==2)return v[q*L+r][t];
  if(r>s)swap(r,s);
  if(q>r)swap(q,r);
  return u[(q*L+r)*L+s][t];
 };
 for(int n=0;n<=(F?3:1);n++)
 for(int a=0;a<=1;a++)for(int b=0;b<=a;b++){
  if((a+b+n)%2==0 || a+b+n>(F?3:1))continue;
  for(int q=0;q<(n?L:1);q++)for(int r=n>=2?q:0;r<(n>=2?L:1);r++)
  for(int s=n==3?r:0;s<(n==3?L:1);s++){
   int total=md(K-q-r-s);
   I D=d[a]+d[b]+(n?w[q]:0)+(n>=2?w[r]:0)+(n==3?w[s]:0);
   Z sum=0;for(int i=0;i<L;i++)sum+=amp(a,b,i,total-i,n,q,r,s);
   for(int i=0;i<L;i++){
    int j=md(total-i);Z links=0,lower=0;
    for(int side=0;side<=1;side++){
     int A=a^(!side),B=b^side;
     auto flip=[&](int shift,int m,int l,int o,int p){
      int pos=side?j:i;
      return Z(amp(A,B,i+(!side)*shift,j+side*shift,m,l,o,p))*vertex(pos,md(pos+shift));
     };
     Z old=links;
     if(n>=1 && A+B+n-1<=(F?3:1)){
      links+=Z(L)*flip(q,n-1,r,s,0);
      if(n>=2)links+=Z(L)*flip(r,n-1,q,s,0);
      if(n==3)links+=Z(L)*flip(s,2,q,r,0);
     }
     lower+=links-old;
     if(A+B+n+1<=(F?3:1))for(int p=0;p<L;p++)links+=flip(-p,n+1,p,q,r);
    }
    if(h==16)stat.row(n,a,b,q,r,s,amp(a,b,i,j,n,q,r,s),amp(a,b,i+1,j-1,n,q,r,s),lower,links-lower);
    test(E,D+w[i]+w[j],amp(a,b,i,j,n,q,r,s),16*g*sum+h*links);
   }
  }
 }
 if(h==16){
  cout<<" |";
  stat.finish();
  int k=K/2;
  for(int i=0;i<L;i++){
   cout<<" ";show(x[i]);cout<<" ";show(amp(0,0,K-k,K-i,1,md(i+k-K),0,0));
  }
  cout<<" |";
 }
 return E;
}
int main(int argc,char**argv){
 ios::sync_with_stdio(false);assert(argc>=5);
 int W=stoi(argv[1]);L=stoi(argv[2]);int j=stoi(argv[3]);F=stoi(argv[4]);
 assert((W==8||W==16)&&L>=16&&L<=64&&L%16==0&&(j==1||j==2||j==4||j==16)&&(F==0||F==1)&&argc==6+2*L);
 h=16/j;weight=stoi(argv[5]);assert(weight>=2&&weight<=4);
 for(int i=0;i<L;i++){w[i]=stoll(argv[i+6]);assert(w[i]>=S&&w[i]<=7*S);}
 for(int i=0;i<L;i++){bfac[i]=stoll(argv[6+L+i]);assert(bfac[i]>0&&bfac[i]<=100000);Z u=bfac[i];if(weight==2)assert(u*u*w[i]<=Z(S)*S && (u+1)*(u+1)*w[i]>Z(S)*S);}
 d[0]=get(S);d[1]=get(S);
 cout<<d[0]<<" "<<d[1]<<" "<<eps;
 for(int a=0;a<=1;a++)for(int k=0;k<=L/2;k++)cout<<" "<<separated(a,k);
 if(F)for(int p:{0,2}){int k=get(L-1);cout<<" "<<k<<" "<<separated(1,k,md(p*L/W-k));}
 for(int cap=0;cap<=(!weight&&j!=16);cap++)for(int p:{0,2})cout<<" "<<pairlevel(p*L/W,cap*2*S/(j*j));
 assert(cin.peek()==EOF);
 cout<<endl;
}
