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
void run(int p0,double lb,double ub,double bottom,double top){
 B step=B(8)/L;
 B v=p0?B(706)/1000:B(0);
 B b=step*(p0?B(27)/100:(mass?B(3)/10:B(3)/5));
 vector<B>M(L);
 for(int j=0;j<L;j++){
  B c=v*min(dist(j),L/4)*step;
  assert(low[j].l>(c+b).r);
  B F=sumres(j,-c-b);
  for(int i=0;i<L;i++)M[i]=M[i]+sq(J[j][i])*F;
 }
 double margin=1e9,star=1e9;
 int bad=-1;
 for(int i=0;i<L;i++){
  B x=lb+v*step*(min(dist(i),L/4)-p0);
  margin=min(margin,(w[i]-M[i]+2*b-x).l);
  if((w[i]-M[i]-x).l>0)continue;
  B f=w[i]-x;
  for(int j=0;j<L;j++){
   int p=m(i-j);
   B q=w[p]-M[p]-x;
   assert((q+low[j]).l>0);
   f=f-sq(J[j][i])*sumres(j,q);
  }
  if(f.l<star){star=f.l;bad=i;}
 }
 B f=w[p0]-ub;
 for(int j=0;j<L;j++)f=f-sq(J[j][p0])*sumres(j,w[m(p0-j)]-ub);
 cerr<<"p "<<p0<<" tail "<<margin<<" lower "<<star<<" worst "<<bad<<" upper "<<f.r<<endl;
 assert(margin>b.r&&star>0&&f.r<0);
 int size=L/2-1;
 if(!p0)rest(M,bottom,b);else moving(bottom);
 vector<B>u(L);
 vector<long long> vals(L/2+1);
 for(auto &x:vals) {cin>>x;assert(cin&&abs(x)<1000000000);}
 B norm,ray,cloud;
 for(int i=-size;i<=size;i++){
  B y=B(vals[abs(i)])/1e8;
  u[m(p0+i)]=y;
  norm=norm+sq(y);
  ray=ray+sq(y)*(w[m(p0+i)]+w[m(p0-i)]-top);
  for(int t=-size;t<=size;t++)ray=ray-y*A[m(i-t)]*(B(vals[abs(t)])/1e8);
 }
 for(int j=0;j<L;j++){
  set<int> slots;
  for(int t=-size;t<=size;t++){
   slots.insert(m(p0+t-j));slots.insert(m(p0+t));
  }
  for(int i:slots){
   B amp=J[j][m(i+j)]*u[m(i+j)]-J[j][m(2*p0-i)]*u[i];
   B delta=w[i]+w[m(2*p0-j-i)]-top-Umin;
   assert((delta+low[j]).l>0);
   B R;ray=ray-sq(amp)*sumres(j,delta,&R);cloud=cloud+sq(amp)*R;
  }
 }
 B floor=2*v;
 double minimum=10;
 for(int i=0;i<L;i++){
  floor=floor-A[i];
  minimum=min(minimum,(w[i]-2*M[i]-v*step*min(dist(i),L/4)).l);
 }
 floor=floor+2*B(minimum);
 cerr<<"coarse "<<floor.l<<" cloud "<<(cloud/norm).r<<endl;
 B moment;
 for(int i=0;i<L;i++){
  B amp;
  for(int j=-size;j<=size;j++)amp=amp+co[m(i*j%L)]*u[m(p0+j)];
  moment=moment+sq(amp)*sq(dist(i)*a)/L;
 }
 B sigma=scale/(16*sq(Nt*a));
 B image=sigma*(moment+cloud*sq(L*a/2))/(L*a*norm);
 cerr<<"image "<<image.r<<" norm "<<norm.l<<" ray "<<(ray/norm).r<<endl;
 assert(norm.l>0&&ray.r<0&&cloud.r/norm.l<.02);
 cerr<<"pair residual "<<(ray/norm).r<<endl;
 auto cut=[](double x){return llround(x*100000000);};
 auto safe=[&](double x){assert(fabs(x*100000000-cut(x))<.001);return cut(x);};
 cout<<L<<" "<<(p0?2:0)<<" "<<safe(2*lb)-1<<" "<<safe(2*ub)+1<<" "<<safe(bottom)-1<<" "<<safe(top)+1;send(image);send(cloud/norm);cout<<endl;
}
int main(int argc,char**argv){
 cerr<<setprecision(10);
 assert(argc==11||argc==12);
 L=atoi(argv[1]);Nt=atoi(argv[2]);mass=atoi(argv[3]);assert(L==384||L==512||L==768);assert(Nt==L||Nt==192||(Nt>=8&&Nt<=128&&Nt%2==0));assert(mass==2||mass==0);
 static_assert(numeric_limits<double>::is_iec559);assert(fegetround()==FE_TONEAREST);
 setup();
 run(0,atof(argv[4]),atof(argv[5]),atof(argv[6]),atof(argv[7]));
 run(L/8,atof(argv[8]),atof(argv[9]),argc==11?2.815:atof(argv[11]),atof(argv[10]));
}
