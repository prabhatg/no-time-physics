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
struct Jet{B f,d,h;};
int main(){
 assert(numeric_limits<double>::is_iec559&&fegetround()==FE_TONEAREST);
 int L,W,b,q;
 long long z,zt,mt,tt,ct,raw[2];
 while(cin>>W>>L>>b>>q>>z>>zt>>mt>>tt>>ct>>raw[0]>>raw[1]){
  bool doB=(b>0&&q*W<=2*L);
  B pole[2],rest[2],small[2],large[2],slope[2],vac;
  B mass[2]={B(1.5),B(199)/100};
  for(int r=0;r<2;r++){
   assert((raw[r]>0)==doB);pole[r]=B(raw[r]-10,raw[r]+10)/1e8;
  }
  B vol=read()/100000000,k=read(),Z,M,C,T=1e8,tw,K,H,pe,ph,res,mx;
  B trial=B(z-50,z+50)/1e8;
  B lo=trial.l,hi=trial.r;
  int n=L/2;
  vector<Jet> a(n+1);
  for(auto &u:a)u={read(),read(),read()};
  auto m=[&](int x){x%=L;return min(x,L-x);};
  auto g=[&](int i){return (i==0||i==n)?1:2;};
  for(int i=0;i<=n;i++)mx=maxi(mx,sq(a[i].d)/(4*(1+a[i].f)));
  for(int i=0;i<L;i++){
   int j=m(i+q),p=m(i);
   if(j<p)continue; // inversion around -q/2 pairs the two endpoints
   int mul=(i==(2*L-q-i)%L)?1:2;
   // p=j is a fixed point for q nonzero
   assert((j==p)==(mul==1));
   B r0b[2],s0b[2],l0b[2],d0b[2],v0b;
   B zz,mm,cc,ttw,kk,hh,pp,qq,rr;
   B diff=sq(a[p].f-a[j].f);
   for(int u=0;u<=n;u++)for(int v=0;v<=n;v++){
    B base=1+a[u].f+a[v].f;
    B x=root(base+a[p].f),y=root(base+a[j].f),s=x+y,xy=x*y,S=sq(s);
    B weight=g(u)*g(v)*mul*vol, d2=sq(a[u].d);
    T=mini(T,S);
    if(doB){
     v0b=v0b+weight*(1/(sq(x)*x)+1/(sq(y)*y))/8;
     B F=weight*s/(2*xy);
     for(int r=0;r<2;r++){
      B c=sq(mass[r]);
      r0b[r]=r0b[r]+weight*(1/(x*(4*sq(x)-c))+1/(y*(4*sq(y)-c)))/2;
      s0b[r]=s0b[r]+F/(S-pole[r].l);
      l0b[r]=l0b[r]+F/(S-pole[r].r);
      d0b[r]=d0b[r]+F/sq(S-pole[r]);
     }
    }
    B rho=weight*diff/(2*xy*s*S*k);
    zz=zz+rho;
    B R=weight*d2/(2*xy*s);
    B mag=R*diff*(S+xy)/(4*sq(xy)*S);
    mm=mm+mag;
    B r0=weight*d2/(8*sq(x)*x),r1=weight*d2/(8*sq(y)*y);
    cc=cc+r0+r1;
    ttw=ttw+weight*a[u].h*(1/x+1/y)/4-r0-r1;
    kk=kk+r0/(4*sq(x))+r1/(4*sq(y));
    hh=hh+5*sq(a[v].d)*(r0/(16*sq(sq(x)))+r1/(16*sq(sq(y))));
    pp=pp+R*lo/(S-lo);qq=qq+R*hi/(S-hi);
    rr=rr+R*S/sq(S-trial);
   }
   if(doB){
    vac=vac+v0b;
    for(int r=0;r<2;r++){
     rest[r]=rest[r]+r0b[r];small[r]=small[r]+s0b[r];
     large[r]=large[r]+l0b[r];slope[r]=slope[r]+d0b[r];
    }
   }
   Z=Z+zz;M=M+mm;C=C+cc;tw=tw+ttw;K=K+kk;H=H+hh;pe=pe+pp;ph=ph+qq;res=res+rr;
  }
  assert(M.l>0&&Z.l>0&&C.l>M.r&&pe.r<M.l&&ph.l>M.r&&T.l>hi.r);
  near(Z,zt);near(M,mt);near(C,ct);near(T,tt);
  cout<<W<<","<<L<<","<<b<<","<<q;
  for(B x:{trial,Z,M,T,C,tw,K,H,root(mx),Z/res,k*Z/M})emit(x);
  if(doB){
   emit(vac);
   for(int r=0;r<2;r++){
    assert(pole[r].r<T.l&&small[r].r<rest[r].l&&large[r].l>rest[r].r);
    assert(rest[r].l*0.98999>vac.r&&slope[r].l>0);
    emit(pole[r]);emit(rest[r]);emit(slope[r]);
   }
  }
  cout<<endl;
 }
}
