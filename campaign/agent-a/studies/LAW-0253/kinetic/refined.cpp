#include "parent.cpp"
#include <vector>
#include <random>
#include <cassert>
using F=long double;
struct Sum {
 F n=0, p=0;
 Sum operator+(Sum b)const{return{n+b.n,p+b.p};}
 Sum operator-(Sum b)const{return{n-b.n,p-b.p};}
};
struct Node{F x;Sum own,total;unsigned priority;int l,r;};
struct Tree{
 mt19937 rng{253};
 vector<Node> v{{}};
 int root=0;
 Sum all()const{return v[root].total;}
 void pull(int t){v[t].total=v[v[t].l].total+v[t].own+v[v[t].r].total;}
 int ins(int t,int j){
  if(!t)return j;
  bool left=v[j].x<v[t].x;
  int &ch=left?v[t].l:v[t].r;
  ch=ins(ch,j);
  if(v[ch].priority>v[t].priority){
   int s=ch;int &rev=left?v[s].r:v[s].l;ch=rev;rev=t;
   pull(t);pull(s);return s;
  }
  pull(t);return t;
 }
 void add(F x,F a){
  if(a<1e-19)return;
  Sum z{a,a*x};v.push_back({x,z,z,(unsigned)rng(),0,0});root=ins(root,(int)v.size()-1);
 }
 Sum prefix(F x)const{
  Sum s;int t=root;
  while(t){
   if(v[t].x<=x){s=s+v[v[t].l].total+v[t].own;t=v[t].r;}
   else t=v[t].l;
  }return s;
 }

 F median()const{
   F left=all().n/2;
   int t=root;
   while(t){
     F h=v[v[t].l].total.n;
     if(left<=h)t=v[t].l;
     else if(left<=h+v[t].own.n)return v[t].x;
     else {left-=h+v[t].own.n;t=v[t].r;}
   }
   assert(false);return 0;
 }
 F U(F x)const{auto z=prefix(x);Sum q=z+z-all();return x*q.n-q.p;}
};
struct State{
 double q,l,y,v,N,L;
 State adv(double dt,State b)const{return{q+dt*b.q,l+dt*b.l,y+dt*b.y,v+dt*b.v,N+dt*b.N,L+dt*b.L};}
 double K()const{return 2*l*l/(3*u2);}
 double pot()const{return sq(1-q*q);}
 State drift(double Q,F R)const{
   double a=exp(N-46),u=Q/sq(a*a),w=R/(a*a*a),rho=u+w+K()+pot();
   double h=(sqrt(v*v+(1+y)*(4*u2*rho+y*y))-v)/(2*(1+y));
   return {l,3*u2*q*(1-q*q)-3*h*l,v,u2*(4*pot()-2*K()+w)-y-3*h*v,h,h*(6*K()+4*u+3*w)};
 }
 void step(double dt,double Q,F R){
   auto a=drift(Q,R),b=adv(dt/2,a).drift(Q,R),c=adv(dt/2,b).drift(Q,R),d=adv(dt,c).drift(Q,R);
   *this=adv(dt/6,a).adv(dt/3,b).adv(dt/3,c).adv(dt/6,d);
 }
};
struct Run{
 State z{1.e-16,sqrt(u2)*1.e-16*(sqrt(21.)-3)/2,4*u2,0,0,0};
 Tree T;
 double r=.005,k,mass,d;
 F X,D;
 double a;
 double Ksum=0,Kseg=0,lastE=0,xmax=0;int nseg=0;
 double e()const{return D/sq(a);}
 double b()const{return k*X/sq(a);}
 double n()const{return T.all().n/(a*a*a);}
 double Q()const{return .5*(D*D+k*k*X*X)+T.U(X);}
 double P()const{return (X*T.all().n-T.all().p)/sq(sq(a));}
 double U()const{return T.U(X)/sq(sq(a))+d*n();}
 void kick(double dt){
   double w=sqrt(3*u2),theta=w*b()/r*dt,c=cos(theta),s=sin(theta),v=e();
   D=(v*c+2*z.l*s/w)*sq(a);z.l=z.l*c-.5*w*v*s;
 }
 double source()const{
   double E=abs(e())*G2/sqrt(2.),B=abs(b())*G2/sqrt(2.);
   if(E==0)return 0;
   double h=pi*sq(mass)/(g*E),f=pi*B/E;
   if(h+f>200)return 0;
   return 4*sq(g*E)/(8*pi*pi*pi)*(f<1e-6?1-f*f/6:f/sinh(f))*exp(-h)/(m*den);
 }
 void inject(double dt){
   if(lastE*e()<0){
     if(Kseg>0)nseg++;
     Ksum+=Kseg;Kseg=0;
   }
   lastE=e();
   if(e()!=0)Kseg=max(Kseg,a*a*source()/abs(e()));
   xmax=max(xmax,(double)abs(X));
   double dn=source()*dt;
   if(dn<1e-48)return;
   assert(2*dn*d<sq(e()));
   D*=sqrt(1-2*dn*d/sq(e()));
   T.add(X,dn*a*a*a);
 }
 void maxwell(double dt){
   F t=dt/a,K=k*k,H=t*t/2,A=1+H*K/2,L=t*D-H*K*X;
   Sum base=T.prefix(X);
   F slope=2*base.n-T.all().n;
   F dx=(L-H*slope)/A;
   for(int i=0;i<32;i++){
     Sum extra=T.prefix(X+dx)-base;
     F add=dx==0?0:2*(extra.n*(X+dx)-extra.p)/dx;
     F slope2=slope+add;
     F residual=A*dx-L+H*slope2;
     if(fabsl(residual)<1.e-16L*(fabsl(L)+H*T.all().n))break;
     F dr=dx==0?0:(2*extra.n-add)/dx;
     dx-=residual/(A+H*max(0.L,dr));
   }
   X+=dx;D=2*dx/t-D;
 }
 void solve(int id,int level){
   double x=0;
   while(z.q<.1-1e-14){
    double dt=min(.01,(.1-z.q)/z.l);
    if(z.q+dt*z.l>.0999){
     double lo=0,hi=dt;
     for(int j=0;j<48;j++){auto y=z;y.step((lo+hi)*.5,0,0);if(y.q<.1)lo=(lo+hi)*.5;else hi=(lo+hi)*.5;}
     dt=hi;
    }z.step(dt,0,0);x+=dt;
   }
   a=exp(z.N-46);X=1.e-27*sq(a)/k;D=1.e-27*sq(a);d=mass*den/(G2*G2);
   double dt0=.002/level,maxU=0,maxn=0,pre=0,err=0,first=-1,mad=0,nfirst=0,cost=0,miss=0,denfirst=0;
   int i=0,turns=0;double minimum=0,variance=0;int next=430;double fieldpre=0,fieldpeak=0;
   for(;i<4000000&&x<480&&n()*den<1;i++){
    double ref=.003+abs(e()),S=source(),dt=min({dt0,480-x,.03*ref/(n()+1.e-20)/level,.05*sqrt(ref/(S+1.e-20))/level});
    if(dt<1e-16)break;
    double px=P(),x0=x,an=n();
    F xold=X;
    z.step(.5*dt,Q(),d*T.all().n);a=exp(z.N-46);
    kick(.5*dt);inject(.5*dt);
    maxwell(dt);
    if(P()*px<0&&an>.01){
     turns++;
     if(first<0){
       auto s=T.all();F center=s.p/s.n;
       first=x0+dt*double((center-xold)/(X-xold));
       double f=T.prefix(center).n/s.n;variance=4*f*(1-f);minimum=T.U(T.median())/sq(sq(a));mad=T.U(center)/sq(sq(a));nfirst=n()*den;denfirst=T.U(center)/s.n/a/d;
     }
    }
    inject(.5*dt);kick(.5*dt);z.step(.5*dt,Q(),d*T.all().n);
    a=exp(z.N-46);x+=dt;
    double q=Q()/sq(sq(a))+d*n();
    err=max(err,abs(q+z.L+z.pot()+z.K()-1));
    maxU=max(maxU,U());maxn=max(maxn,n()*den);
    double field=.5*(sq(e())+sq(b()));fieldpeak=max(fieldpeak,field);
    if(first<0){pre=max(pre,q);fieldpre=max(fieldpre,field);}
    cost+=dt*den*den*sq(n())/(64*pi*mass*m*sq(G2));
    miss=max(miss,(double)(d*n()));
    if(level==16&&x>next){
      fprintf(stderr,"%d %d %.11g %.11g %.11g %.11g %.11g %.11g %.11g %.11g %.11g %.11g %.11g\n",id,next,x,z.q,z.l,z.y,z.v,z.N,b(),e(),n()*den,U(),P());next++;
    }
   }
   printf("%d %d %d %.10g %d %.11g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %.9g %d %.9g %.9g\n",id,level,i,x,turns,first,mad,nfirst,denfirst,pre,maxn,maxU,cost,miss,err,fieldpre,fieldpeak,Ksum+Kseg,xmax,nseg+(Kseg>0),minimum,variance);fflush(stdout);
 }
};
int main(){
 printf("id refinement steps stop turns firstReturn absoluteSpread_A returnGeV3 spreadOverRest prePeak_A peakNumberGeV3 peakU_A sampledCeiling_A maxMass_A err fieldpre_A fieldpeak_A Ksum xmax nseg minimumU_A signVariance\n");
 for(int i:{8,14})for(int j:{4,8,16}){
   Run s;s.k=i==14?6:3;s.mass=i==7?200:i==9?600:400;s.solve(i,j);
 }
}
