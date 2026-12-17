#include <cmath>
#include <complex>
#include <vector>
#include <iostream>
#include <iomanip>
#include <algorithm>
#include <cassert>
using namespace std;
using C=complex<double>;
const double G=1555850,f=sqrt(.938272*2.435e18),W=G*G/f,g=1100/W;
double profile(int p,double x){
 if(p==-1)return 1;
 if(!p)return x;
 if(p==4)return pow(x,5)*(3-2*x*x);
 return x*(1-pow(1-x*x,p));
}
struct state{double y,v;};
state rhs(state q){return {q.v,4/pow(q.y,5)};}
state add(state q,state r,double h){return {q.y+h*r.y,q.v+h*r.v};}
state rk(state q,double h){
 auto a=rhs(q),b=rhs(add(q,a,h/2)),c=rhs(add(q,b,h/2)),d=rhs(add(q,c,h));
 return add(add(add(add(q,a,h/6),b,h/3),c,h/3),d,h/6);
}
struct spin{
 C u,v;
 void step(double k,double m,double h){
  double w=sqrt(k*k+m*m),a=cos(h*w); C b(0,-sin(h*w)/w);
  auto t=a*u+b*(k*u+m*v);
  v=a*v+b*(m*u-k*v);u=t;
 }
 void basis(double t){
  auto x=cos(t)*u+sin(t)*v;
  v=-sin(t)*u+cos(t)*v;u=x;
 }
};
int main(){
 cout<<setprecision(12);
 cout<<"p T steps_per_unit nodes lo hi rho_over_G4 n_integral phase_scrambled max_norm_error background_error\n";
 for(auto cfg:vector<vector<int>>{{20,100,160},{40,100,160},{40,200,160},{40,200,320},{80,200,320}})
 for(int p:{-1,0,1,2,3,4}){
  int T=cfg[0],r=cfg[1],n=cfg[2];
  double h=1./r,err=0; vector<double> m;
  state q{pow(2.,-.25),0};
  for(int j=0;j<T*r;j++){
   q=rk(q,h/2);m.push_back(g*profile(p,1/q.y));q=rk(q,h/2);
   err=max(err,abs(q.v*q.v+2/pow(q.y,4)-4));
  }
  for(auto [lo,hi]:vector<pair<double,double>>{{.1,10},{2.6,3}}){
   double den=0,inc=0,s=0,worst=0;
   for(int i=0;i<n;i++){
    double k=lo+(i+.5)*(hi-lo)/n,me=g*profile(p,1/q.y),t=.5*atan2(me,k);
    spin a{-sin(t),cos(t)};
    for(auto j=m.rbegin();j!=m.rend();++j)a.step(k,*j,h);
    spin b=a;b.basis(.5*atan2(g*profile(p,pow(2.,.25)),k));
    double P=norm(b.u);
    for(double d:m)a.step(k,d,h);
    a.basis(t);
    double z=norm(a.u),de=k*k*hypot(k,me)*(hi-lo)/n;
    worst=max(worst,abs(z+norm(a.v)-1));
    assert(z<=4*P*(1-P)+1e-9 && z>=0);
    if(p==-1)assert(z<1e-19);
    den+=de*z;inc+=de*2*P*(1-P);s+=k*k*z*(hi-lo)/n;
    if(T==40&&r==200&&n==320&&lo>2&&i%40==0&&p>=0)
       cerr<<setprecision(11)<<p<<" "<<k<<" "<<z<<" "<<real(a.u*conj(a.v))<<" "<<imag(a.u*conj(a.v))<<" "<<P<<"\n";
   }
   double coef=4*pow(W/G,4)/pow(acos(-1.),2);
   assert(worst<1e-9&&err<1e-5);
   cout<<p<<" "<<T<<" "<<r<<" "<<n<<" "<<lo<<" "<<hi<<" "<<coef*den<<" "<<s<<" "<<coef*inc<<" "<<worst<<" "<<err<<endl;
  }
 }
}
