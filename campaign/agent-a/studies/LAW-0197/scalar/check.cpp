// Independent checker. Build each physical row directly in sorted occupation coordinates.
// No use of solve's sparse multiply, recursion over parent maps or its iteration.
#include <bits/stdc++.h>
using namespace std;
using I=long long;
using Z=__int128;
constexpr I S=10000000000LL;
I err=100;
int L,C,J,R;
I shift;
I w[64],b[64],comb[80][9];
int mod(int i){return (i+16*L)%L;}
I get(){I x; assert(cin.read((char*)&x,8));return x;}
struct State {
 int K,tag,N;
 bool pair;
 I e;
 vector<Z> v[8];
 int stride(int n){return pair?L:1;}
 State(int k,int t):K(k),tag(t),N(t==2?R:3),pair(t==2){
  e=get();assert(e>0&&e<10*S);
  for(int n=0;n<=N;n++){
   v[n].resize(comb[L+n-1][n]*stride(n));
   for(auto &z:v[n]){
    double x;
    assert(cin.read((char*)&x,8)&&x>0&&x<100000);
    z=Z(x*1e19);
    assert(z>0 && z<Z(11)*1000*S*S);
   }
  }
  for(int n=0;n<=N;n++){
   int q[7];
   auto loop=[&](auto &&self,int m,int start)->void{
    if(m==n){check(n,q);return;}
    for(int u=start;u<L;u++){q[m]=u;self(self,m+1,u);}
   };
   loop(loop,0,0);
  }
 }
 void check(int n,const int*q){
  I W=0;
  int k=K;
  auto rank=[&](int omit,int extra){
   int a=0,r=0;
   for(int j=0;j<n;j++)if(j!=omit){
    if(extra<q[j]){r+=comb[extra+a][a+1];a++;extra=L;}
    r+=comb[q[j]+a][a+1];a++;
   }
   if(extra<L)r+=comb[extra+a][a+1];
   return r;
  };
  int cur=rank(-1,L)*stride(n),anc[7],des[64];
  if(n<N)for(int u=0;u<L;u++)des[u]=rank(-1,u)*stride(n+1);
  for(int l=0;l<n;l++){anc[l]=rank(l,L)*stride(n-1);k=mod(k-q[l]);W+=w[q[l]];}
  for(int r=0;r<stride(n);r++){
   int i=pair?r%L:k,j=mod(k-i);
   I cost=W+w[i]+(pair?w[j]:0)-(n==N?shift:0);
   Z x=v[n][cur+r],rhs=0;
   for(int emitter=0;emitter<=pair;emitter++){
    int p=emitter?j:i;
    auto index=[&](int dp){return pair?mod(i+(!emitter)*dp):0;};
    for(int l=0;l<n;l++)
     rhs+=Z(L)*b[p]*b[mod(p+q[l])]*v[n-1][anc[l]+index(q[l])];
    if(n<N)
     for(int l=0;l<L;l++)rhs+=Z(b[p])*b[mod(p-l)]*v[n+1][des[l]+index(-l)];
   }
   Z z=Z(L)*J*x;
   if(!((cost-e-err)*z<=rhs && rhs<=(cost-e+err)*z)){
    cerr<<"bad "<<K<<" "<<tag<<" "<<n<<" "<<r<<" "<<e<<" "<<double((cost-e)*z-rhs)/double(z)<<" ticks\n";abort();
   }
  }
 }
};
// Independent verification with ten guard decimals per quotient.
// Under the validated input limits all products fit signed 128-bit integers.
void envelope(int t,I E){
 assert(0<E && E<6*S && shift>=0 && shift<4*S);
 int m=1+(t==2),cap=24;
 I loss=8*S;
 for(int n=cap;n>(t==2?R:3);n--){
  I gap=(n+m)*S-E-loss;
  assert(gap>0);
  Z worst=0;
  for(int i=0;i<L;i++){
   Z z=0;
   for(int q=0;q<L;q++){
    int k=mod(i-q);
    I D=gap+n*(w[q]-S)+m*(w[k]-S);
    Z F=Z(b[i])*b[k];
    z+=(S*F*F+D-1)/D;
   }
   worst=max(worst,z);
  }
  int emit=m;
  Z den=Z(L)*J*J*S;
  Z cost=(worst*n*m*emit+den-1)/den;
  assert(cost<10*S);loss=I(cost);
 }
 assert(shift>=loss);
}
int main(int argc,char**argv){
 ios::sync_with_stdio(false);
 ifstream f(argv[1]);int W,T;
 assert(f>>W>>L>>J>>C>>T);
 assert(W==8&&L<=64&&L%8==0&&L>=8&&(J==1||J==2)&&(C==0)&&T==2);
 for(int i=0;i<L;i++)assert(f>>w[i]&&w[i]>=S&&w[i]<=5*S);
 for(int i=0;i<L;i++)assert(f>>b[i]&&b[i]>0&&b[i]<=100000);
 for(int i=0;i<L;i++)assert(b[i]==b[mod(-i)]&&w[i]==w[mod(-i)]);
 assert(f>>R && (R==3||R==4));
 for(int i=0;i<=L+7;i++){
  comb[i][0]=1;
  if(i)for(int j=1;j<=7;j++)comb[i][j]=comb[i-1][j]+comb[i-1][j-1];
 }
 assert(comb[L+R-1][R]*L*2<INT_MAX);
 bool tight=(argc==3&&string(argv[2])=="tight");
 pair<I,I> line[64];
 auto solve=[&](int k,int t){
  I cut;
  assert(f>>cut>>shift);
  envelope(t,cut);
  if(tight){
   if(!t)return pair<I,I>(0,0);
   err=2000000;
   if(k)shift=0;
   I x=State(k,t).e;
   assert(k||x-err<cut);
   return pair<I,I>(x-err,x+err);
  }
  I a=State(k,t).e-err;
  assert(a<=cut);
  shift=0;
  I b=State(k,t).e+err;
  assert(a<b);
  return pair<I,I>(a,b);
 };
 for(int k=0;k<=L/2;k++)line[k]=line[mod(-k)]=solve(k,0);
 auto x=solve(0,2),y=solve(L/4,2);
 assert(cin.peek()==EOF);
 cout<<L<<','<<J<<','<<R;
 if(tight){cout<<','<<x.first<<','<<y.second<<endl;return 0;}
 for(int k:{0,L/8,L/4})cout<<','<<line[k].first<<','<<line[k].second;
 for(int k:{0,L/4}){
  I a=20*S,c=20*S;int split=-1;
  for(int i=0;i<L;i++){
   auto g=line[mod(k-i)],e=line[i];
   if(i&&k==0)assert(g.first+e.first>2*line[0].second);
   if(g.first+e.first<a){a=g.first+e.first;split=i;}
   c=min(c,g.second+e.second);
  }
  auto z=k?y:x;
  cout<<','<<z.first<<','<<z.second<<','<<a<<','<<c<<','<<split;
 }
 cout<<endl;
}
