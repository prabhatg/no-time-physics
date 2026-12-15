// All terms are positive. Add the two sign contributions explicitly.
#include <bits/stdc++.h>
using namespace std;
double low(double x){return nextafter(x,-INFINITY);}
double high(double x){return nextafter(x,INFINITY);}
struct I{double l,r;I(double a=0):l(a),r(a){} I(double a,double b):l(a),r(b){assert(a<=b);}};
I plusI(I x,I y){return I(low(x.l+y.l),high(x.r+y.r));}
I operator-(I x,I y){return I(low(x.l-y.r),high(x.r-y.l));}
I operator*(I x,I y){assert(x.l>=0&&y.l>=0);return {max(0.,low(x.l*y.l)),high(x.r*y.r)};}
I operator/(I x,I y){assert(x.l>=0&&y.l>0);return {max(0.,low(x.l/y.r)),high(x.r/y.l)};}
I floor0(I x){assert(x.r>=0);return {max(0.,x.l),x.r};}
I read(){long long n;cin>>n;assert(cin&&abs(n)<(1LL<<53));return {low((n-1)/1e14),high((n+1)/1e14)};}
struct Axis{
 I k2,o2,j2[3],delta[3];
 void load(){
  k2=floor0(read());o2=floor0(read());
  for(int j=0;j<3;j++){j2[j]=floor0(read());delta[j]=read();}
 }
};
struct Sum{
 I s[2];
 void add(int j,I x){s[j]=floor0(plusI(s[j],x));}
 void add(Sum t){for(int j=0;j<2;j++)add(j,t.s[j]);}
};
void combine(Sum &sum,I factor,I omega,const Axis &ax){
 auto W=[&](int j){return ax.j2[j]/(omega-ax.delta[j]);};
 sum.add(0,factor*W(0));
 sum.add(1,factor*floor0(plusI(W(1),W(2)))*.5);
}
void term(Sum &sum,I weight,const Axis& x,const Axis& y,const Axis& z,bool radial){
 I d=plusI(x.k2,plusI(y.k2,z.k2));
 I o=plusI(x.o2,plusI(y.o2,z.o2)); assert(o.l>0);
 I omega(low(sqrt(o.l)),high(sqrt(o.r)));
 I factor=weight/(d*omega);
 combine(sum,factor*floor0(plusI(y.k2,z.k2)),omega,x);
 if(radial)combine(sum,2*factor*floor0(plusI(x.k2,z.k2)),omega,y);
}
int main(){
 static_assert(numeric_limits<double>::is_iec559);
 assert(fegetround()==FE_TONEAREST);
 int l;cin>>l;
 Sum total;I base;
 if(l){
  assert(l==384||l==512||l==768);
  base=read()/(l ? l*l*l:1);
  int n=l/2+1;
  vector<Axis> a(n);
  for(auto &x:a)x.load();
  auto mult=[&](int j){return (j==0||j==n-1)?1:2;};
  for(int i=0;i<n;i++){
   Sum slice;
   for(int j=0;j<n;j++){
    Sum line;
    for(int k=j;k<n;k++){
      if(!j&&!k)continue; // dark or omitted
      term(line,mult(i)*mult(j)*mult(k)*(k==j?1:2),a[i],a[j],a[k],false);
    }
    slice.add(line);
   }
   total.add(slice);
  }
 }else{
  int n;cin>>n;assert(n==344);
  base=read()/(l ? l*l*l:1);
  vector<I> q(n);
  for(auto &w:q)w=read();
  for(int i=0;i<n;i++){
    Axis x;x.load();vector<Axis> a(n);
    for(auto &y:a)y.load();
    Sum slice;
    for(int j=0;j<n;j++){
     Sum line;
     for(int k=0;k<n;k++)term(line,q[i]*q[j]*q[k],x,a[j],a[k],true);
     slice.add(line);
    }
    total.add(slice);
  }
 }
 cout<<l;
 for(auto z:total.s){
  I e=base*z;
  assert(0<e.l&&e.r<.1);
  cout<<" "<<(long long)floor(low(e.l*1e13))<<" "<<(long long)ceil(high(e.r*1e13));
 }
 cout<<endl;
}
