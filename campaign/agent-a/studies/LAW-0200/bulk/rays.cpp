#include "interval.hpp"
int main(){
 int W,n,p,v;long long z;
 while(cin>>W>>n>>p>>v>>z){
  int L=4*W,q=4*p;
  B a2=read(),k=read(),D=n*sq(k),r=B(z-20,z+20)/1e8;
  vector<B> f(L),d(L),g(L),t(L);
  for(int i=0;i<L;i++){f[i]=read();d[i]=read();}
  for(int i=0;i<L;i++){g[i]=f[(i+q)%L];t[i]=(g[i]-f[i])/k;}
  B Z,M,T=1e9,lo,hi,slope,ward;
  for(int i=0;i<L;i++){
   B ZZ,MM,ll,hh,ss,ww;
   for(int j=0;j<L;j++)for(int h=0;h<L;h++){
    B x=root(1+f[i]+f[j]+f[h]),y=root(1+g[i]+g[j]+(n==3?g[h]:f[h]));
    B s=x+y,S=sq(s),u=1/(2*x*y*s);
    T=mini(T,S);
    B J=v?sq(d[h]):sq(t[i]-t[j])/2;
    B C=v?J/(4*x*sq(x)):t[i]*(1/x-1/y)/(2*k);
    B R=J*u;
    MM=MM+C-R+B(235164)/100000000*a2*D/x;
    ll=ll+r.l*R/(S-r.l);hh=hh+r.r*R/(S-r.r);
    ss=ss+R*S/sq(S-r);ZZ=ZZ+u*sq(x-y)/D;
    B sum=t[i]+t[j]+(n==3?t[h]:B(0));
    ww=ww+t[i]*((1/x-1/y)/(2*k)-sum*u);
   }
   Z=Z+ZZ;M=M+MM;lo=lo+ll;hi=hi+hh;slope=slope+ss;ward=ward+ww;
  }
  assert(M.l>lo.r&&M.r<hi.l&&T.l>r.r&&lo.l>0);
  assert(ward.l<=0&&ward.r>=0&&ward.r-ward.l<1e-5*M.l);
  cout<<W<<","<<n<<","<<p<<","<<v;
  for(B a:{root(r/(n*p*p)),root(r/(n*f[q])),D*Z/M,Z/slope})emit(a);
  cout<<endl;
 }
}
