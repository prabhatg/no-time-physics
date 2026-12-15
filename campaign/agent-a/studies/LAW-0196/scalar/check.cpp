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
I w[64],b[64],d[2],comb[80][9];
int mod(int i){return (i+16*L)%L;}
I get(){I x; assert(cin.read((char*)&x,8));return x;}
struct State {
 int K,tag,N;
 bool pair;
 I e;
 vector<Z> v[8];
 int stride(int n){return pair?L*(1+int(n%2&&n<C)):1;}
 State(int k,int t):K(k),tag(t),N(t==2?R:(R==C?C-1+t:3)),pair(t==2){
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
   int s=pair?(!(n%2)||r>=L):(tag^(n%2)),t=r>=L;
   I cost=W+w[i]+d[s]+(pair?w[j]+d[t]:0)-(n==N?shift:0);
   Z x=v[n][cur+r],rhs=0;
   for(int emitter=0;emitter<=pair;emitter++){
    int p=emitter?j:i;
    int u=s^(!emitter),a=t^emitter;
    auto index=[&](int dp){
     if(!pair)return 0;
     int y=mod(i+(!emitter)*dp),z=mod(j+emitter*dp);
     if(u==a)return u*L+y;
     return u?y:z;
    };
    for(int l=0;l<n;l++)
     rhs+=Z(L)*b[p]*b[mod(p+q[l])]*v[n-1][anc[l]+index(q[l])];
    if(n<N&&n+1+u+a<=C)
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
void envelope(int t,I E,I radius){
 assert(0<E && E<6*S && shift>=0 && shift<4*S);
 int m=1+(t==2),cap=(t==2?C:C-1+t);
 I loss=0;
 for(int n=cap;n>(t==2?R:3);n--){
  I gap=(n+m)*S + m*(d[0]-radius)-E-loss;
  assert(gap>0);
  Z worst=0;
  for(int i=0;i<L;i++){
   Z z=0;
   for(int q=0;q<L;q++){
    int k=mod(i-q);
    I D=gap+n*(w[q]-S)+w[k]-S;
    Z F=Z(b[i])*b[k];
    z+=(S*F*F+D-1)/D;
   }
   worst=max(worst,z);
  }
  int emit=(m==2&&n==C)?1:m;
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
 assert(W==8&&L<=64&&L%8==0&&L>=8&&(J==1||J==2)&&(C==3||C==5||C==7)&&T==2);
 for(int i=0;i<L;i++)assert(f>>w[i]&&w[i]>=S&&w[i]<=5*S);
 for(int i=0;i<L;i++)assert(f>>b[i]&&b[i]>0&&b[i]<=100000);
 for(int i=0;i<L;i++)assert(b[i]==b[mod(-i)]&&w[i]==w[mod(-i)]);
 I radius=0;
 R=(L>=32&&C>3)?3:C;
 if(R<C){
  f>>d[0]>>radius>>R;d[1]=d[0];assert((R==3||R==4)&&radius>0&&d[0]>radius&&d[0]+radius<S);
 }else for(auto &z:d){z=get();assert(0<z&&z<S);}
 for(int i=0;i<=L+7;i++){
  comb[i][0]=1;
  if(i)for(int j=1;j<=7;j++)comb[i][j]=comb[i-1][j]+comb[i-1][j-1];
 }
 assert(comb[L+R-1][R]*L*2<INT_MAX);
 if(argc==3&&string(argv[2])=="tight"){
  assert(C==7&&R==4&&J==1&&L>=48);
  err=2000000;
  I cut;
  for(int i=0;i<2+L;i++)assert(f>>cut>>shift);
  assert(f>>cut>>shift&&shift>=0&&shift<4*S);
  envelope(2,cut,radius);
  I a=State(0,2).e-err;
  assert(a<cut);shift=0;
  I b=State(L/4,2).e+err;
  assert(cin.peek()==EOF);
  cout<<L<<','<<d[0]<<','<<radius<<','<<a-2*radius<<','<<b+2*radius<<endl;
  return 0;
 }
 auto levels=[&](int k,int t){
  if(R==C){
   I z=State(k,t).e;
   if(t<2&&!k)assert(abs(z-S)<=1);
   return pair<I,I>(z-err,z+err);
  }
  I cut;
  assert(f>>cut>>shift && shift>=0&&shift<4*S);
  envelope(t,cut,radius);
  if(k==0&&t<2){
   I z=d[t],a=shift;
   d[t]=z+radius; d[1-t]=z-radius;
   I above=State(0,t).e-err;
   shift=0;
   d[t]=z-radius; d[1-t]=z+radius;
   I below=State(0,t).e+err;
   assert(above>S && above<=cut && below<S);
   d[t]=d[1-t]=z;shift=a;
  }
  I lo=State(k,t).e-err;
  assert(lo<=cut);shift=0;
  I hi=State(k,t).e+err;
  assert(lo<hi);
  I bump=(1+(t==2))*radius;
  return pair<I,I>(lo-bump,hi+bump);
 };
 if(argc==3&&string(argv[2])=="lines"){
  cout<<L<<','<<J<<','<<C<<','<<d[0]<<','<<d[1]<<','<<radius<<','<<w[L/4];
  for(int t=0;t<=2;t++)for(int k=0;k<=(t==2?1:L/2);k++){
   if(t<2&&(k==0||k==L/4)){
    auto x=levels(k,t);cout<<','<<x.first<<','<<x.second;
   }else if(R<C){
    I cut;assert(f>>cut>>shift);envelope(t,cut,radius);
   }
  }
  assert(cin.peek()==EOF);
  cout<<endl;
  return 0;
 }
 pair<I,I> line[2][64];
 for(int t=0;t<2;t++)for(int k=0;k<=L/2;k++)
  line[t][k]=line[t][mod(-k)]=levels(k,t);
 cout<<W<<','<<L<<','<<J<<','<<C<<','<<T<<",0,"<<d[0]<<','<<d[1]<<','<<radius<<','<<R;
 for(int k:{0,L/4}){
  I a=20*S,c=20*S;int split=-1;
  for(int i=0;i<L;i++){
   auto g=line[0][mod(k-i)],e=line[1][i];
   if(g.first+e.first<a){a=g.first+e.first;split=i;}
   c=min(c,g.second+e.second);
  }
  auto z=levels(k,2);
  cout<<','<<z.first<<','<<z.second<<','<<a<<','<<c<<','<<split;
 }
 assert(cin.peek()==EOF);
 cout<<endl;
}
