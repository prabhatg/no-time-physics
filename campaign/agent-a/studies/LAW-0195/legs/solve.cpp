// Floating proposals only. check.cpp verifies all levels independently.
#include <bits/stdc++.h>
using namespace std;
using V=vector<double>;
using I=long long;
constexpr I S=10000000000LL;
double precision=1e21;
int L,W,K,b,full;
double h,g,d[2],w[64];
int wrap(int i){return (i+4*L)%L;}
double table[64][64];
double F(int i,int q){return table[wrap(i)][wrap(i+q)];}
int A(int q,int i){return q*L+wrap(i);}
int B(int q,int r,int i){return A(q*L+r,i);}
void put(I x){cout.write((char*)&x,8);}
void dump(V const& a){
 double z=*max_element(a.begin(),a.end())*(precision/1e21);
 I unit=z<.008?1:z<.08?10:(z<.8?100:(z<8?1000:z<80?10000:100000));put(unit);
 for(double x:a){assert(x>0 && x<80); put(llround(x*(precision/unit)));}
}
double one(bool save){
 int n=full?2+b:b;
 V y(L,0),z(L*L),v(n==3?L*L*L:0);
 double D=w[K]+d[b],E=D-h*h/(w[K]+1);
 if(!n)E=D;
 for(int t=0;n;t++){
  assert(t<1500);
  if(n==3)for(int q=0;q<L;q++)for(int r=q;r<L;r++)for(int s=r;s<L;s++){
   double a=h*(F(K-q-r-s,s)*z[A(q,r)]+F(K-q-r-s,r)*z[A(q,s)]+F(K-q-r-s,q)*z[A(r,s)])/
    (w[wrap(K-q-r-s)]+d[0]+w[q]+w[r]+w[s]-E);
   v[B(q,r,s)]=v[B(q,s,r)]=v[B(r,q,s)]=v[B(r,s,q)]=v[B(s,q,r)]=v[B(s,r,q)]=a;
  }
  if(n>=2)for(int q=0;q<L;q++)for(int r=q;r<L;r++){
    double u=0;if(n==3)for(int s=0;s<L;s++)u+=F(K-q-r,-s)*v[B(q,r,s)];
    z[A(q,r)]=z[A(r,q)]=h*(F(K-q-r,r)*y[q]+F(K-q-r,q)*y[r]+u/L)/(w[wrap(K-q-r)]+d[b]+w[q]+w[r]-E);
  }
  double err=0;
  for(int q=0;q<L;q++){
   double a=0;if(n>=2)for(int r=0;r<L;r++)a+=F(K-q,-r)*z[A(q,r)];
   double f=h*(F(K,-q)+a/L)/(w[wrap(K-q)]+d[1-b]+w[q]-E);
   err=max(err,abs(f-y[q])); y[q]=f;
  }
  double f=D;for(int q=0;q<L;q++)f-=h/L*F(K,-q)*y[q];
  if(err<2e-12 && abs(f-E)<2e-12){E=f;break;}
  E+=0.62*(f-E);
 }
 if(save){
  put(llround(E*S));dump({1});if(n)dump(y);if(n>=2)dump(z);if(n==3)dump(v);
 }
 return E;
}
// (diag - g/L 11')^{-1} src
void block(double *out,double *src,double *inv){
 double c=g?g*inner_product(src,src+L,inv,0.)/(L-g*accumulate(inv,inv+L,0.)):0;
 for(int i=0;i<L;i++)out[i]=(src[i]+c)*inv[i];
}
struct Pair{
 V x,y,z,v,a,R,Q;
 double E,D[64],diag[64],src[64],inv[64];
 Pair():x(L),y(L*L),z(L*L),v(L*L*L),a(v.size()),R(y.size()),Q(y.size()){
  for(int i=0;i<L;i++)D[i]=w[i]+w[wrap(K-i)]+d[0]+d[1];
  E=*min_element(D,D+L)-d[0]-d[1]-0.04;
  for(int i=0;i<L;i++)x[i]=1/(D[i]-E-d[0]-d[1]);
  double avg=accumulate(x.begin(),x.end(),0.)/L;
  for(double &f:x)f/=avg;
 }
 void last(bool save){
  fill(a.begin(),a.end(),0.);
  V u(L);
  for(int q=0;q<L;q++)for(int r=q;r<L;r++)for(int s=r;s<L;s++){
   double c=w[q]+w[r]+w[s]+2*d[0]-E;
   int k=wrap(K-q-r-s);
   for(int i=0;i<L;i++){
    int j=wrap(k-i);
    src[i]=h*(F(i,s)*v[B(q,r,i+s)]+F(i,r)*v[B(q,s,i+r)]+F(i,q)*v[B(r,s,i+q)]
             +F(j,s)*v[B(q,r,j+s)]+F(j,r)*v[B(q,s,j+r)]+F(j,q)*v[B(r,s,j+q)]);
    inv[i]=1/(c+w[i]+w[j]);
   }
   block(u.data(),src,inv);
   if(save){dump(u);continue;}
   for(int i=0;i<L;i++){
    a[B(r,s,i+q)]+=F(i,q)*u[i];
    if(r!=q)a[B(q,s,i+r)]+=F(i,r)*u[i];
    if(s!=r)a[B(q,r,i+s)]+=F(i,s)*u[i];
   }
  }
 }
 void step(){
  if(full){
   last(false);
   fill(R.begin(),R.end(),0.);fill(Q.begin(),Q.end(),0.);
   for(int q=0;q<L;q++)for(int r=q;r<L;r++){
    for(int i=0;i<L;i++){
     int j=wrap(K-q-r-i);
     src[i]=h*(F(i,r)*y[A(q,i+r)]+F(i,q)*y[A(r,i+q)]+F(j,r)*z[A(q,i)]+F(j,q)*z[A(r,i)]+a[B(q,r,i)]/L);
     inv[i]=1/(w[i]+w[wrap(K-q-r-i)]+w[q]+w[r]+d[0]+d[1]-E);
    }
    block(&v[B(q,r,0)],src,inv);
    for(int i=0;i<L;i++){
     double f=v[B(q,r,i)];
     R[A(q,i+r)]+=F(i,r)*f; Q[A(q,i)]+=F(K-q-r-i,r)*f;
     if(q!=r){R[A(r,i+q)]+=F(i,q)*f; Q[A(r,i)]+=F(K-q-r-i,q)*f;}
    }
   }
  }
  fill(diag,diag+L,0.);
  for(int q=0;q<L;q++)for(int e=0;e<=full;e++){
   for(int i=0;i<L;i++){
    int j=wrap(K-q-i);
    V &t=e?Q:R;
    src[i]=h*(F(e?j:i,q)*x[wrap(i+(1-e)*q)]+F(e?i:j,q)*x[wrap(j+(1-e)*q)]+(t[A(q,i)]+t[A(q,j)])/L);
    inv[i]=1/(w[i]+w[j]+w[q]+2*d[e]-E);
    diag[wrap(i+(1-e)*q)]+=h*h/L*inv[i]*F(e?j:i,q)*F(e?j:i,q);
   }
   block(&(e?z:y)[q*L],src,inv);
  }
  double lo=0,hi=1e9;
  for(int i=0;i<L;i++){
   double s=0;for(int q=0;q<L;q++)s+=F(i,-q)*y[A(q,i-q)]+F(K-i,-q)*z[A(q,i)];
   src[i]=g+h/L*s-diag[i]*x[i]; assert(src[i]>0);
   hi=min(hi,D[i]-diag[i]);
  }
  for(int n=0;n<65;n++){
   double mid=(lo+hi)/2,t=0;
   for(int i=0;i<L;i++)t+=src[i]/(D[i]-diag[i]-mid);
   if(t>L)hi=mid;else lo=mid;
  }
  E=lo;for(int i=0;i<L;i++)x[i]=src[i]/(D[i]-diag[i]-E);
 }
 void solve(){
  for(int t=0;;t++){
   double e=E;V old=x;step();
   double err=abs(e-E);
   for(int i=0;i<L;i++)err=max(err,abs(old[i]/x[i]-1));
   if(t%100==99)cerr<<"slow "<<t<<" "<<err<<endl;
   assert(t<1000);
   if(err<(h==1?3e-13:3e-11)){
    for(int r=0;r<6;r++)step();
    cerr<<W<<" "<<L<<" "<<h<<" "<<full<<" "<<g<<" "<<K<<" "<<E<<" "<<t<<endl;
    put(llround(E*S)); dump(x);dump(y);if(full){
     dump(z);for(int q=0;q<L;q++)for(int r=q;r<L;r++)
      dump(V(v.begin()+B(q,r,0),v.begin()+B(q,r,0)+L));
     last(true);
    }
    return;
   }
  }
 }
};
#include "cluster.inc"
int main(){
 ios::sync_with_stdio(false);
 int j,weight;cin>>W>>L>>j>>full>>weight;h=1./j;if(j==16&&weight==4&&L==16)precision*=40;
 for(int i=0;i<L;i++){I t;cin>>t;w[i]=double(t)/S;}
 I scale[64];
 for(int i=0;i<L;i++)cin>>scale[i];
 for(int i=0;i<L;i++)for(int r=0;r<L;r++){
  I val=scale[i]*scale[r];if(weight==4)val=val*scale[wrap(i-r)]/100000;
  table[i][r]=double(val)/S;
 }
 K=0;
 for(int t=0;t<50;t++){
  b=0;double x=1-one(false);b=1;double y=1-one(false);
  d[0]+=x;d[1]+=y;if(max(abs(x),abs(y))<1e-12)break;
 }
 for(double &x:d){put(llround(x*S));x=llround(x*S)/double(S);}
 double lines[2][64];
 for(b=0;b<=1;b++)for(K=0;K<=L/2;K++)lines[b][K]=lines[b][wrap(-K)]=one(true);
 if(full)for(int p:{0,2}){
  int j=p*L/W,k=0; double best=100;
  for(int i=0;i<L;i++){double z=lines[1][i]+lines[0][wrap(j-i)];if(z<best){best=z;k=i;}}
  cluster(k,wrap(j-k),best);
 }
 for(int cap=0;cap<=(!weight && j!=16);cap++)for(int p:{0,2}){
  g=cap*2*h*h; K=p*L/W;Pair().solve();
 }
}
