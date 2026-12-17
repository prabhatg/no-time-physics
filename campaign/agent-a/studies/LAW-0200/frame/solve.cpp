// Reuse the common adjacent-binary64 arithmetic, no floating proposal routines.
#include "interval.hpp"
using Row = array<B,7>;
B bubble(B x,B y,B z){return (x+y)/(2*x*y*(sq(x+y)-z));}
void bounds(B x){
    assert(isfinite(x.l)&&isfinite(x.r));
    assert(abs(x.l)<1000);
    cout<<" "<<(long long)floor(dn(x.l*1e9))<<" "<<(long long)ceil(up(x.r*1e9));
}
int main(){
 int W,L;
 while(cin>>W>>L){
    B a=read(); int n=L/2;
    vector<B> f(n+1),d(n+1);
    array<B,2> z;
    bool soft=L==4*W,pole=W==16;
    if(pole) for(B &t:z){long long u;cin>>u;t=B(u)/1e10;}
    for(int i=0;i<=n;i++){
       f[i]=read();
       d[i]=f[i]*(4-sq(a)*f[i]);
    }
    auto w=[&](int i){return i==0||i==n?1:2;};
    Row A{},R[2]{};
    for(int i=0;i<=n;i++)for(int j=0;j<=i;j++){
       Row X{},P[2]{};
       B g=1+f[i]+f[j],v=4*sq(f[i]-f[j]),c=2*(f[i]+f[j]),J=(d[i]+d[j])/2;
       for(int k=0;k<=n;k++){
          B t=g+f[k],r=root(t),w0=w(k);
          if(soft){
             B H=w0/(16*sq(t)*r),u=d[k]/(4*t);
             X[0]=X[0]+w0*r;
             X[1]=X[1]+w0*c/r;
             X[2]=X[2]+4*t*v*H;
             X[3]=X[3]+v*H;
             X[4]=X[4]+5*u*v*H;
             X[5]=X[5]+J*H;
             X[6]=X[6]+5*u*J*H;
          }
          if(!pole) continue;
          B x=root(g+f[abs(k-1)]),y=root(g+f[k==n?k-1:k+1]);
          B M=sq(x)+sq(y)-f[2]/2;
          for(int h=0;h<2;h++){
             B z0=sq(B(h?199:150)/100);
             B l=z[h]-B(5)/1e8,u=z[h]+B(5)/1e8,q(l.l,u.r);
             B m=bubble(r,r,z0),b=bubble(x,r,q),e=bubble(y,r,q);
             B sx=sq(x+r)-q,sy=sq(y+r)-q;
             assert(sx.l>0&&sy.l>0);
             // positive magnitude of minus the divided difference in x squared
             B D=(r*sy/(x*y)+(1+r/y)*(x+y+2*r))/(2*r*(x+y)*sx*sy);
             P[h][0]=P[h][0]+w0*((bubble(r,x,l)+bubble(r,y,l))/2-m);
             P[h][1]=P[h][1]+w0*((bubble(r,x,u)+bubble(r,y,u))/2-m);
             P[h][2]=P[h][2]+w0*(2*M*D-3*m);
             P[h][3]=P[h][3]+w0*q*(b/sx+e/sy);
             P[h][4]=P[h][4]+w0*m;
          }
       }
       B weight=w(i)*w(j)*(1+(i!=j));
       for(int k=0;k<7;k++){
          A[k]=A[k]+weight*X[k];
          for(int h=0;h<2;h++)R[h][k]=R[h][k]+weight*P[h][k];
       }
    }
    if(soft){
       cout<<"shear "<<W<<" "<<L;
       for(B b:A)bounds(b/(L*L*L));
       assert(A[1].l>A[2].r);
       bounds(root(A[4]/A[3]));bounds(root(A[6]/A[5]));
       cout<<endl;
    }
    if(pole){
       cout<<"lapse "<<W<<" "<<L;
       bounds(1-f[2]/(4*(1+f[1])));
       for(int h=0;h<2;h++){
          auto &b=R[h];
          assert(b[0].r<0&&b[1].l>0);
          bounds(z[h]+B(dn(-5e-8),up(5e-8)));
          bounds(b[2]/b[3]);
          bounds(b[4]/(L*L*L));
       }
       cout<<endl;
    }
 }
}
