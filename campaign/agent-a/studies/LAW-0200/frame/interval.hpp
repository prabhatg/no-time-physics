// Independent large-volume enclosure. Interval arithmetic endpoints expanded
// by adjacent binary64. Partial sums also have outward endpoints.
#include <bits/stdc++.h>
using namespace std;
double dn(double x){return nextafter(x,-INFINITY);}
double up(double x){return nextafter(x,INFINITY);}
struct B{
 double l,r;
 B(double a=0):l(a),r(a){}
 B(double a,double b):l(a),r(b){assert(a<=b);}
 B operator-()const{return {-r,-l};}
};
B operator+(B x,B y){return {dn(x.l+y.l),up(x.r+y.r)};}
B operator-(B x,B y){return x+-y;}
B operator*(B x,B y){
 double a=x.l*y.l,b=x.l*y.r,c=x.r*y.l,d=x.r*y.r;
 return {dn(min({a,b,c,d})),up(max({a,b,c,d}))};
}
B operator/(B x,B y){assert(y.l>0);return x*B(dn(1/y.r),up(1/y.l));}
B sq(B x){return x*x;}
B root(B x){assert(x.l>0);return {dn(sqrt(x.l)),up(sqrt(x.r))};}
B read(){long long u;cin>>u;assert(cin&&abs(u)<(1LL<<53));return B(u-1,u+1)/1e12;}
B mini(B a,B b){return {min(a.l,b.l),min(a.r,b.r)};}
B maxi(B a,B b){return {max(a.l,b.l),max(a.r,b.r)};}
void emit(B x){
 assert(isfinite(x.l)&&isfinite(x.r)&&x.r-x.l<1e-5);
 cout<<","<<(long long)floor(dn(x.l*1e10))<<","<<(long long)ceil(up(x.r*1e10));
}
void near(B x,long long n){
 assert((x*1e8).l>n-4&&(x*1e8).r<n+4);
}
