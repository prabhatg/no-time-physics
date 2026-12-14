// Matrix-free real Chebyshev vectors for both real components of a conjugate pair.
#include <cmath>
#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
#include <algorithm>
using namespace std;
using C=complex<double>;
using V=vector<double>;
int main(int argc,char**argv){
 int n,L;cin>>n>>L;
 int d=1<<n,nt=n==20?25:5;
 double extra=atof(argv[1]);
 V x(n),z(n),diag(d);
 for(auto *v:{&x,&z})for(auto &q:*v){cin>>q;q/=100;}
 vector<int> mask;
 V w;
 for(int k=0;k<L;k++){int a,b,p;cin>>a>>b>>p;mask.push_back((1<<a)|(1<<b));w.push_back(.01*p);}
 auto spin=[](int s,int i){return 1-2*((s>>i)&1);};
 int mode=argc>2?atoi(argv[2]):0;
 double center=0;
 if(n==20){
   for(int i=0;i<n;i++)if(i!=15)center+=z[i];
   for(int i=0;i<L;i++)if(!(mask[i]&(1<<15)))center+=w[i];
 }
 if(mode==1){x[16]*=1.01;z[16]*=1.01;}
 double radius=0;
 for(int s=0;s<d;s++){
   for(int i=0;i<n;i++)diag[s]+=spin(s,i)*z[i];
   for(int k=0;k<L;k++)diag[s]+=w[k]*(1-2*__builtin_parity(s&mask[k]));
   radius=max(radius,abs(diag[s]));
 }
 for(double q:x)radius+=abs(q);
 radius*=extra;
 int order=ceil(radius*(nt-1)/2+16*cbrt(radius*(nt-1)/2)+24);
 vector<C> coeff;
 if(mode>=2){
   order=mode==2?int(order*1.45):order;
   int nodes=2048;
   coeff.resize((order+1)*nt);
   for(int j=0;j<nodes;j++){
     double theta=M_PI*(j+.5)/nodes;
     double E=radius*cos(theta);
     if(mode==2)E+=.01*(E-center)*(E-center);
     vector<C> unit(nt);
     for(int i=0;i<nt;i++)unit[i]=polar(1./nodes,-.5*i*E);
     for(int k=0;k<=order;k++){
       double factor=(k?2.:1.)*cos(k*theta);
       for(int i=0;i<nt;i++)coeff[k*nt+i]+=factor*unit[i];
     }
   }
   cerr<<"mode "<<mode<<" center "<<center<<" DCT nodes "<<nodes<<"\n";
 }
 cerr<<setprecision(14)<<"spins "<<n<<" dimension "<<d<<" radius "<<radius<<" degree "<<order<<"\n";
 auto act=[&](const V &v,V &target,double factor,double prev){
   for(int s=0;s<d;s++)target[s]=diag[s]*factor*v[s]+prev*target[s];
   for(int i=0;i<n;i++){
     double c=x[i]*factor;
     int m=1<<i;
     for(int j=0;j<d;j+=2*m)
      for(int s=j;s<j+m;s++){
       target[s]+=c*v[s+m];target[s+m]+=c*v[s];
      }
   }
 };
 // Four tables per time, real and imaginary amplitudes of each propagated basis state.
 vector<V> a(nt*4,V(d));
 for(int b=0;b<2;b++){
   V v(d),p(d);
   if(n==20)for(int l=0;l<4;l++)v[(1<<10)|(l<<15)|(b<<8)]=sqrt(.125);
   else v[b<<8]=sqrt(.5);
   for(int k=0;k<=order;k++){
     for(int i=0;i<nt;i++){
       if(mode>=2){
         if(i==0 && k>0)continue;
         C c=coeff[k*nt+i];
         if(abs(c)<2.e-14)continue;
         auto &a0=a[4*i+2*b],&a1=a[4*i+2*b+1];
         for(int s=0;s<d;s++){a0[s]+=c.real()*v[s];a1[s]+=c.imag()*v[s];}
         continue;
       }
       double arg=.5*radius*i;
       double q=(k?2:1)*(k%4==1||k%4==2?-1:1)*(arg==0?double(k==0):cyl_bessel_j(k,arg));
       if(abs(q)<1.e-18)continue;
       auto &r=a[4*i+2*b+k%2];
       for(int s=0;s<d;s++)r[s]+=q*v[s];
     }
     act(v,p,(k?2.:1.)/radius,k?-1.:0.);p.swap(v);
   }
 }
 cout<<setprecision(15);
 if(n==20)cout<<"t,sign,norm,H,XA,XB,site,connected,battery,walls,p0,p15,real,imag,overlap,accept,XA_given,XB_given,site_given,flux3,mean_volume_bit\n";
 for(int i=0;i<nt;i++)for(int sign:{1,-1}){
   V r(d),im(d),h(d);
   for(int s=0;s<d;s++){
     r[s]=a[4*i][s]-sign*a[4*i+3][s];
     im[s]=a[4*i+1][s]+sign*a[4*i+2][s];
     if(n<20)cout<<i<<","<<sign<<","<<s<<","<<r[s]<<","<<im[s]<<"\n";
   }
   if(n<20)continue;
   double norm=0,E=0,A=0,B=0,P=0,AP=0,U=0,M=0,F=0,Vbit=0,p0=0,p1=0,sel=0,sa=0,sb=0,sp=0;
   C cross=0;
   for(V *v:{&r,&im}){
    act(*v,h,1.,0.);
    for(int s=0;s<d;s++)E+=(*v)[s]*h[s];
   }
   for(int s=0;s<d;s++){
    auto flip=[&](int bit){int j=s^(1<<bit);return r[s]*r[j]+im[s]*im[j];};
    double p=r[s]*r[s]+im[s]*im[s],a1=flip(15),b1=flip(16);
    int light=(s>>14)&1;
    A+=a1;B+=b1;P+=p*light;AP+=a1*light;norm+=p;
    U+=x[8]*flip(8)+z[8]*spin(s,8)*p;
    if(s&512){sel+=p;sa+=a1;sb+=b1;sp+=p*light;}
    F+=((s>>3)&1)*p;Vbit+=.25*__builtin_popcount((s>>4)&15)*p;
    M+=p*__builtin_popcount((s^(((s&15)>>1)|((s&1)<<3)))&15);
    if((s&15)==0){p0+=p;cross+=C(r[s],im[s])*C(r[s+15],-im[s+15]);}
    if((s&15)==15)p1+=p;
   }
   if(mode==1){
     double hb=0;
     for(int s=0;s<d;s++){
       int j=s^(1<<16);
       hb+=x[16]*(r[s]*r[j]+im[s]*im[j])+z[16]*spin(s,16)*(r[s]*r[s]+im[s]*im[s]);
     }
     E-=hb*(.01/1.01);
   }
   if(sel<1e-15)sa=sb=sp=0;
   else {sa/=sel;sb/=sel;sp/=sel;}
   cout<<.5*i<<","<<sign;
   for(double q:{norm,E,A,B,P,AP-A*P,U,M,p0,p1,cross.real(),cross.imag(),p0*p1>1e-28?abs(cross)/sqrt(p0*p1):0.,sel,sa,sb,sp,F,Vbit})cout<<","<<q;
   cout<<"\n";
 }
}
