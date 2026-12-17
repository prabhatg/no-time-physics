// Independent large-volume enclosure. Interval arithmetic endpoints expanded
// by adjacent binary64. Positive dot sums use a separate relative allowance.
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
B readb(){long long i;cin>>i;assert(cin&&abs(i)<(1LL<<53));return B(i-1,i+1)/1e14;}
int L,Nt,mass; B a,scale,contact,mumin,kt[1024],ot[1024],low[1024],bare[1024];
void send(B x){cout<<" "<<(long long)floor(dn(x.l*1e12))<<" "<<(long long)ceil(up(x.r*1e12));}

int m(int i){return (i+L*3)%L;}
int dist(int j){return min(m(j),L-m(j));}
B k[1024],w[1024],d[1024],co[1024],om[1024],A[1024],J[1024][1024];
struct Mode{B o,g;};
vector<Mode> modes[1024];
double Umin;
void setup(){
 a=readb(); B V=(L*a)*(Nt*a)*(Nt*a),mu=B(mass)/(L*a);
 for(int j=0;j<L;j++){
  co[j]=readb();k[j]=readb();w[j]=readb();om[j]=readb();d[j]=readb();
 }
 om[0]=k[0]=B(0);
 for(int j=2;j<L-1;j++)assert(om[j].l>om[1].r);
 for(int j=0;j<L;j++)for(int p=0;p<L;p++)
  J[j][p]=j?(w[p]-w[m(p-j)])/k[j]:d[p];
 readb();
 for(int j=0;j<Nt;j++){
  readb();kt[j]=readb();readb();ot[j]=readb();readb();
 }
 kt[0]=ot[0]=0;
 for(int j=2;j<Nt-1;j++)assert(ot[j].l>ot[1].r);
 mumin=mass?mu:ot[1];
 auto deg=[](int j){return j==0||j==Nt/2?1:2;};
 for(int j=0;j<=L/2;j++){
  const int N=8192;
  vector<B> sums(N); vector<double> omax(N),omin(N,100);
  for(int y=0;y<=Nt/2;y++)for(int z=y;z<=Nt/2;z++){
   bool zero=!j&&!y&&!z;if(zero&&!mass)continue;
   B n=deg(y)*deg(z)*(y==z?1:2);
   B s=sq(kt[y])+sq(kt[z]),D=sq(k[j])+s;
   if(!zero)bare[j]=bare[j]+n/(8*V*D); A[j]=A[j]+n/(8*V*(D+sq(mu)));
   if(!z&&!zero)continue;
   B R=sq(om[j])+sq(ot[y])+sq(ot[z])+sq(mu);
   B o(dn(sqrt(R.l)),up(sqrt(R.r)));
   int b=int(o.l*1024);
   assert(b>0&&b<N&&o.l>=b/1024.);omin[b]=min(omin[b],o.l);omax[b]=max(omax[b],o.r);
   sums[b]=sums[b]+(zero?n/(16*V*o):n*s/(16*V*D*o));
  }
  for(int b=1;b<N;b++)if(sums[b].r>0){assert(sums[b].l>1e-24);modes[j].push_back({B(omin[b],omax[b]),sums[b]});}
  B z=sq(om[j])+sq(mu); low[j]=j?B(dn(sqrt(z.l)),up(sqrt(z.r))):mumin;
  if(j){low[L-j]=low[j];bare[L-j]=bare[j];modes[L-j]=modes[j];A[L-j]=A[j];}
 }
 int r=1+(int)sqrt(L/2);
 B force,work,unreg,reg;
 for(int i=0;i<L;i++){
  B f=co[m(i*r%L)]-co[m(i*(r+1)%L)];
  unreg=unreg+bare[i]*f; reg=reg+A[i]*f;
 }
 scale=mass?unreg/reg:B(1);
 if(mass)for(int i=0;i<L;i++)contact=contact+(bare[i]-scale*A[i])*(1-co[i]);
 for(int i=0;i<L;i++){
  A[i]=A[i]*scale+contact/L;assert(A[i].l>0);
  for(auto &v:modes[i])v.g=v.g*scale;
 }
 double floor=0;
 for(int i=0;i<L;i++){
  work=work+A[i]*(1-co[i]);
  force=force+A[i]*(co[m(i*r%L)]-co[m(i*(r+1)%L)])/a;
  B v;
  for(int j=0;j<L;j++)v=v+A[j]*co[(j*i)%L];
  floor=min(floor,v.l);
 }
 Umin=floor;
 B ratio=force*r*(r+1)*a*a*128*a;
 assert(work.l>0&&force.l>0);
 cout<<L<<" "<<Nt<<" "<<mass;send(scale);send(contact);send(work);send(force);send(ratio);cout<<endl;
 cerr<<"L "<<L<<" work "<<work.l<<" force "<<force.l<<" ratio "<<ratio.l<<" minU "<<floor<<endl;
}
B sumres(int j,B x, B *norm=nullptr){
 double n=0;
 double l=0,r=0;
 for(auto &m:modes[j]){
  assert(m.o.l+x.l>1e-6&&m.o.r+x.r<32);
  l+=m.g.l/(m.o.r+x.r);
  double t=m.o.l+x.l;
  r+=m.g.r/t;
  if(norm)n+=m.g.r/(t*t);
 }
 if(norm)*norm=B(0,up(n*1.00000000001));
 return {dn(l*0.99999999999),up(r*1.00000000001)};
}
#include "large.inc"
#include "moving.inc"
#include "charge.inc"
#include "trial.inc"
int main(int argc,char**argv){
 assert(argc==9);
 L=Nt=atoi(argv[1]);mass=atoi(argv[2]);
 assert(L==384||L==512||L==768);assert(mass==0||mass==2);
 static_assert(numeric_limits<double>::is_iec559);assert(fegetround()==FE_TONEAREST);
 cerr<<setprecision(10);
 setup();
 B step=B(8)/L,rb=step*(mass?B(3)/10:B(6)/10);
 vector<B> rm(L);
 for(int j=0;j<L;j++){assert(low[j].l>rb.r);B c=sumres(j,-rb);for(int i=0;i<L;i++)rm[i]=rm[i]+sq(J[j][i])*c;}
 double floor=mass?1.994255:(L==384?1.994398:L==512?1.994375:1.994351);
 rest(rm,floor,rb);
 double raised=L==768?2.81770:2.81905;
 moving(2.8149,step*B(15)/100,B(raised));
 send(floor);send(raised);send(2*B(atof(argv[3])));send(2*B(atof(argv[4])));send(2*B(atof(argv[5])));send(2*B(atof(argv[6])));cout<<endl;
 B p=line(0,atof(argv[3]),atof(argv[4]));
 B q=line(L/8,atof(argv[5]),atof(argv[6]));
 pairTrial(0,atof(argv[7]));pairTrial(L/8,atof(argv[8]));
 assert(p.l>0&&q.l>0);
}
