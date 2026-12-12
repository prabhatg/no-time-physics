// Gauge-reduced Chebyshev propagation. The spin at bit 0 is rung zero.
#include <cmath>
#include <iostream>
#include <vector>
#include <iomanip>
#include <algorithm>
#include <cassert>
using namespace std;
using V=vector<double>;
int main(int argc,char**argv){
 int L,M,U,loop;cin>>L>>M>>U>>loop;
 int E=3*L+1,d=1<<(E+4),nt=29;
 vector<pair<int,double>> flips,terms;
 for(int j=0;j<M;j++){
    int x,z;double w;cin>>x>>z>>w;
    assert(!x||!z);
    (x?flips:terms).push_back({x+z,w*.01});
 }
 V diag(d),charges(d);
 auto Z=[](int s,int m){return 1-2*__builtin_parity(s&m);};
 for(int i=0;i<U;i++){
    int m,g;cin>>m>>g;
    for(int s=0;s<d;s++)charges[s]+=(1-g*Z(s,m))/2;
 }
 double radius=0;
 for(int s=0;s<d;s++){
    for(auto [m,c]:terms)diag[s]+=c*Z(s,m);
    radius=max(radius,abs(diag[s]));
 }
 for(auto [m,c]:flips)radius+=abs(c);
 radius*=atof(argv[1]);
 int order=ceil(14*radius+16*cbrt(14*radius)+25);
 cerr<<setprecision(14)<<"L "<<L<<" dimension "<<d<<" spectral bound "<<radius<<" polynomial order "<<order<<"\n";
 auto apply=[&](const V &q,V &out,double scale,double prev){
    for(int s=0;s<d;s++)out[s]=diag[s]*scale*q[s]+prev*out[s];
    for(auto [m,c]:flips){
       c*=scale;
       for(int s=0;s<d;s++)out[s]+=c*q[s^m];
    }
 };
 vector<V> a(4*nt,V(d));
 for(int b=0;b<2;b++){
    V v(d),p(d);
    for(int l=0;l<4;l++)v[(l<<E)|(b<<(L+1))]=sqrt(.125);
    for(int k=0;k<=order;k++){
      for(int i=0;i<nt;i++){
        double arg=.5*i*radius;
        double q=(k?2:1)*(k%4==1||k%4==2?-1:1)*(arg==0?double(k==0):cyl_bessel_j(k,arg));
        if(abs(q)<1e-18)continue;
        auto &r=a[4*i+2*b+k%2];
        for(int s=0;s<d;s++)r[s]+=q*v[s];
      }
      apply(v,p,(k?2.:1.)/radius,k?-1.:0.);p.swap(v);
    }
 }
 cout<<setprecision(15)<<"t,sign,norm,H,XA,XB,Zfar,loop,Menergy,return,XA_return,XB_return,Zfar_return,charges,parity_leak\n";
 for(int i=0;i<nt;i++)for(int sign:{1,-1}){
   V r(d),im(d),h(d);
   for(int s=0;s<d;s++){
     r[s]=a[4*i][s]-sign*a[4*i+3][s];
     im[s]=a[4*i+1][s]+sign*a[4*i+2][s];
   }
   double norm=0,Et=0,A=0,B=0,F=0,P=0,R=0,sel=0,sa=0,sb=0,sf=0,Q=0,bad=0;
   for(V *q:{&r,&im}){
     apply(*q,h,1,0);
     for(int s=0;s<d;s++)Et+=(*q)[s]*h[s];
   }
   for(int s=0;s<d;s++){
      auto flip=[&](int m){return r[s]*r[s^m]+im[s]*im[s^m];};
      double p=r[s]*r[s]+im[s]*im[s],xa=flip(1<<E),xb=flip(2<<E),f=p*Z(s,1<<L);
      norm+=p;A+=xa;B+=xb;F+=f;P+=flip(loop);
      R+=.33*flip(4<<E)+.16*p*Z(s,4<<E);
      if(!(s&(8<<E))){sel+=p;sa+=xa;sb+=xb;sf+=f;}
      Q+=p*charges[s];if(int(charges[s])%2)bad+=p;
   }
   cout<<.5*i<<","<<sign;
   for(double v:{norm,Et,A,B,F,P,R,sel,sa/sel,sb/sel,sf/sel,Q,bad})cout<<","<<v;
   cout<<"\n";
 }
}
