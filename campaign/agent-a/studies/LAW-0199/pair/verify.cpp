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
B root(B x){assert(x.l>0);return {dn(sqrt(x.l)),up(sqrt(x.r))};}
int L;bool matched;
int m(int i){return (i+3*L)%L;}
B a,w[800],o[800],k[800],vel[800],sg[800],wt[800],A[800],G[800];
struct Vertex{B J,R;};
Vertex current(int i,int q,bool cross=false){
 int l=m(i-q);
 B d=2*root(w[i]*w[l]);
 B v=q?(w[i]-w[l])/(q>0?k[q]:k[-q]):vel[i];
 return {(q<0?-v:v)*(w[i]+w[l])/d,(w[i]+(cross?-w[l]:w[l]))/d};
}
const int N=14;
struct Group{double top;B c[N];};
vector<Group> group[800];
double cap[800],omin[800];
void prepare(){
 a=readb();
 for(int i=0;i<L;i++){
  w[i]=readb();o[i]=readb();k[i]=readb();vel[i]=readb();
  sg[i]=readb();wt[i]=readb();
 }
 o[0]=k[0]=0;

 B V=sq(a*L)*(a*L);
 auto d=[](int j){return j==0||j==L/2?1:2;};
 for(int j=0;j<=L/2;j++){
  double cost=0;
  for(int i=0;i<L;i++)cost=max(cost,(w[i]-w[m(i-j)]).r);
  omin[j]=1e6;cost=.5*(cost+sqrt(o[j].l*o[j].l+o[1].l*o[1].l));cap[j]=cost+1e-10;
  auto &vec=group[j];
  for(int y=0;y<=L/2;y++)for(int z=y;z<=L/2;z++){
   if(!j&&!z)continue;
   B n=d(y)*d(z)*(y==z?1:2)*wt[y]*wt[z];
   B s=sq(k[y])+sq(k[z]),D=sq(k[j])+s;
   A[j]=A[j]+n/(8*V*D);
   if(!z)continue;
   B r=root(sq(o[j])+sq(o[y])+sq(o[z])),g=n*s/(16*V*D*r);
   if(matched)g=g*sq(r)/D;
   omin[j]=min(omin[j],r.l);G[j]=G[j]+g;assert(r.l>cap[j]);
   int b=ceil(log((r.r-cost)/.00001)/log(1.18));
   assert(b>0&&b<100);
   if(vec.size()<=size_t(b))vec.resize(b+1);
   auto &t=vec[b];t.top=cost+.00001*pow(1.18,b);
   B delta=t.top-r;
   assert(delta.l>=0&&delta.r<.16*dn(t.top-cap[j]));
   for(auto &v:t.c){v=v+g;g=g*delta;}
  }
  vec.erase(remove_if(vec.begin(),vec.end(),[](Group &g){return !g.top;}),vec.end());
  if(j){A[L-j]=A[j];G[L-j]=G[j];}
 }
}
B F(int j,B d){
 j=min(j,L-j);assert(d.l>=-cap[j]);
 double l=0,r=0;
 for(auto &b:group[j]){
  double u=1/up(b.top+d.r),v=1/dn(b.top+d.l),x=0,y=0;
  for(int h=N-1;h>=0;h--){
   x=(x+max(0.,b.c[h].l))*u;y=(y+b.c[h].r)*v;
  }
  l+=x;r+=y;
 }
 return {dn(l*.99999999999),up(r*1.00000000003)};
}
B U[800][800],D[800][800];
double mag(B x){return max(abs(x.l),abs(x.r));}
// Upper bound for absolute derivative of Stieltjes sum at argument d.
double slope(int j,B d){
 j=min(j,L-j);assert(d.l>=-cap[j]);
 double r=0;
 for(auto &b:group[j]){
  double v=1/dn(b.top+d.l),y=0;
  for(int h=N-1;h>=0;h--)y=(y+(h+1)*b.c[h].r)*v;
  r+=y*v;
 }
 return up(r*1.00000001);
}
B d[800],base[800],J[800][800],slope0[800];
void charges(int g){
 B delta[800];
 for(int i=0;i<L;i++){
  for(int l=0;l<L;l++){
   int j=m(i-l);
   auto f=current(i,j);
   J[i][l]=f.J;
   B contact=A[j]*(sq(f.R)+sq(current(i,j,true).R))/2;
   B sg2=G[j]*(j?(sq(w[l])-sq(w[i]))/sq(k[j]):sg[i])/(2*w[i]);
   delta[i]=delta[i]+g*(contact+sg2-sq(f.J)*(U[l][i]+D[i][l]));
  }
  d[i]=w[i]+delta[i]-delta[0]/w[i];
  assert(d[i].l>.99 && (i==0||d[i].l>1));
 }
 assert(delta[0].r<.5);
 for(int i=0;i<L;i++){
  base[i]=slope0[i]=0;
  for(int l=0;l<L;l++){
   int j=m(i-l);
   if(j)assert((d[i]-d[l]).r<o[j].l);
   base[i]=base[i]+sq(J[i][l])*(F(j,d[l]-d[i])+F(j,d[l]+d[i]));
   slope0[i]=slope0[i]+sq(J[i][l])*(B(slope(j,d[l]-d[i]))+slope(j,d[l]+d[i]));
  }
 }
}
int main(int argc,char**argv){
 assert(argc==4||argc==5);
 L=atoi(argv[1]);int W=atoi(argv[2]);string dir=argv[3],id=argv[1];if(argc==5)id+=string("w")+argv[4];
 assert(L>=8&&L<=768&&L%W==0);
 static_assert(sizeof(B)==16&&numeric_limits<double>::is_iec559);
 assert(fegetround()==FE_TONEAREST);matched=true;prepare();
 for(int i=0;i<L;i++)for(int l=0;l<L;l++){
  U[i][l]=F(m(i-l),w[i]-w[l]);D[i][l]=F(m(i-l),w[i]+w[l]);
 }
 for(int r:{1,W/2,W/2+1}){
  B cost;
  for(int j=0;j<L;j++)cost=cost+A[j]*sq(k[(j*r)%L])*sq(a)/2;
  cout<<id<<" work "<<r<<" "<<(long long)floor(dn(cost.l*1e10))<<" "<<(long long)ceil(up(cost.r*1e10))<<endl;
 }
 ifstream in(dir+"/c"+id);
 int g,p,h,last=0;long long tt,ee;
 while(in>>g>>p>>h>>tt>>ee){
  if(g!=last)charges(g);last=g;
  int P=p*L/W;
  B T=B(tt)/1e10,E=B(ee)/1e10;
  B hi=T+1e-8;
  assert(E.r+1e-6<T.l);
  double rad=1e6,deriv=0,negDeriv=0;
  string key=id+"-"+to_string(g)+to_string(p)+to_string(h);
  ofstream out(dir+"/"+key,ios::binary);
  double tl=1e6,tr=1e6;
  for(int i=0;i<L;i++){
   int s=m(P-i);
   B kin=d[i]+d[s];
   tl=min(tl,kin.l);tr=min(tr,kin.r);
   double off=0;
   for(int l=0;l<L;l++){
    int j=m(i-l);
    B x=d[l]+d[s]-hi;
    rad=min(rad,dn(omin[min(j,L-j)]+x.l));
    int t=m(P-l);
    B slopeJ=J[i][l]*J[s][t]*(B(slope(j,x))+slope(j,d[t]+d[i]-hi));
    off=up(off+mag(slopeJ));
   }
   deriv=max(deriv,(g*(off+h*(slope0[i]+slope0[s]))).r);
   out.write((char*)&d[i],sizeof(B));
   B diagonal[2]={kin+h*g*(base[i]+base[s]),kin+h*g*(base[i]+base[s])};
   for(int l=0;l<L;l++){
    int j=m(i-l),t=m(P-l),q=j>L/2?j-L:j;
    auto v=current(i,q),u=current(s,-q);
    B prod=v.J*u.J;
    B V=g*(prod*(F(j,d[i]+d[l])+F(j,d[s]+d[t]))-A[j]*current(i,q,true).R*current(s,-q,true).R);
    out.write((char*)&V,sizeof(B));
    for(int b=0;b<2;b++){
     B left=d[s]+d[l]+(b?E:-E),right=d[i]+d[t]+(b?E:-E);
     B f=F(j,left),z=F(j,right);
     B H=g*(prod*(f+z)-A[j]*v.R*u.R);
     out.write((char*)&H,sizeof(B));
     if(h)diagonal[b]=diagonal[b]-g*(sq(v.J)*(f+F(j,left+2*d[i]))+sq(u.J)*(z+F(j,right+2*d[s])));
    }
   }
   out.write((char*)diagonal,2*sizeof(B));
  }
  assert(tl>T.r-5e-9&&tr<T.l+5e-9&&deriv<.7&&rad>0&&out);
  cout<<key<<" radiationDerivative "<<floor(rad*1e6)<<" "<<ceil(deriv*1e5)<<endl;
 }
}
