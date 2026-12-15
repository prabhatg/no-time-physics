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
int L;
int m(int i){return (i+3*L)%L;}
B a,w[800],o[800],k[800],vel[800],Z[800],C[800],S[800],T[800],sn[3200],A[800];
B si(int j){return sn[(j+8*L)%(4*L)];}
B co(int j){return si(j+L);}
struct Vertex{B J,R;};
Vertex face(int i,int q,bool cross){
 int r=i>L/2?i-L:i,p=r-q,l=m(p);
 B x=co(2*p),u=co(2*r),v=T[i],y=T[l],n=3*Z[i]*Z[l];
 B J=si(p+r)*(x+u+(x*y+u*v)*(y+v))/n/co(q);
 int sign=cross?-1:1;
 B R=(S[i]*C[l]+sign*C[i]*S[l])*(y+v+(x*y+u*v)*(x+u))/n;
 if(cross||min(i,L-i)!=min(l,L-l)){
  B den=a*(w[i]-sign*w[l])/4;
  B num=S[i]*C[l]-sign*C[i]*S[l];
  R=den.l>0?R*num/den:R*(-num)/(-den);
 }
 return {J,R};
}
Vertex current(int i,int q){
 B v=q?(w[i]-w[m(i-q)])/(q>0?k[q]:k[-q]):vel[i];
 return {q<0?-v:v,1};
}
const int N=14;
struct Group{double top;B c[N];};
vector<Group> group[800];
double cap[800];
void prepare(){
 a=readb();
 for(int i=0;i<L;i++){
  w[i]=readb();o[i]=readb();k[i]=readb();vel[i]=readb();
  Z[i]=readb();C[i]=readb();S[i]=readb();T[i]=readb();
 }
 o[0]=k[0]=0;
 for(int i=0;i<4*L;i++)sn[i]=readb();
 B V=sq(a*L)*(a*L);
 auto d=[](int j){return j==0||j==L/2?1:2;};
 for(int j=0;j<=L/2;j++){
  double cost=0;
  for(int i=0;i<L;i++)cost=max(cost,(w[i]-w[m(i-j)]).r);
  cap[j]=cost+1e-10;
  auto &vec=group[j];
  for(int y=0;y<=L/2;y++)for(int z=y;z<=L/2;z++){
   if(!j&&!z)continue;
   B n=d(y)*d(z)*(y==z?1:2);
   B s=sq(k[y])+sq(k[z]),D=sq(k[j])+s;
   A[j]=A[j]+n/(8*V*D);
   if(!z)continue;
   B r=root(sq(o[j])+sq(o[y])+sq(o[z])),g=n*s/(16*V*D*r);
   assert(r.l>cap[j]);
   int b=ceil(log((r.r-cost)/.00001)/log(1.18));
   assert(b>0&&b<100);
   if(vec.size()<=size_t(b))vec.resize(b+1);
   auto &t=vec[b];t.top=cost+.00001*pow(1.18,b);
   B delta=t.top-r;
   assert(delta.l>=0&&delta.r<.16*dn(t.top-cap[j]));
   for(auto &v:t.c){v=v+g;g=g*delta;}
  }
  vec.erase(remove_if(vec.begin(),vec.end(),[](Group &g){return !g.top;}),vec.end());
  if(j)A[L-j]=A[j];
 }
}
B F(int j,B d){
 j=min(j,L-j);assert(d.l>=-cap[j]);
 double l=0,r=0;
 for(auto &b:group[j]){
  double u=1/up(b.top+d.r),v=1/dn(b.top+d.l),x=0,y=0;
  for(int h=N-1;h>=0;h--){
   x=(x+b.c[h].l)*u;y=(y+b.c[h].r)*v;
  }
  l+=x;r+=y;
 }
 return {dn(l*.99999999999),up(r*1.00000000003)};
}
B U[800][800],D[800][800];
void run(string dir,string name,string tag){
 double g=stod(tag);
 bool full=name=="face";
 auto normal=[&](int i,int q){return full?face(i,q,false):current(i,q);};
 ifstream in(dir+"/line-"+name+tag);
 vector<B> e(L);
 double worst=0;
 for(int i=0;i<L;i++){
  double x;in>>x;assert(in&&x<w[i].l);
  B r=w[i]-x;
  for(int l=0;l<L;l++){
   int j=m(i-l),q=j>L/2?j-L:j;
   B t=sq(normal(i,q).J);
   if(2*j==L)t=(t+sq(normal(i,-q).J))/2;
   r=r-g*t*F(j,w[l]-x);
  }
  worst=max(worst,max(abs(r.l),abs(r.r)));
  e[i]=x+B(-worst,worst);
 }
 cerr<<L<<" "<<name<<" "<<tag<<" line residual "<<worst<<endl;
 assert(worst<1e-8);
 for(int i=0;i<L;i++)for(int l=0;l<L;l++)if(i!=l)assert((e[i]-e[l]).r<o[m(i-l)].l);
 for(int P:{0,L/4,L/2}){
  ofstream out(dir+"/"+name+tag+"-"+to_string(P),ios::binary);
  for(int i=0;i<L;i++){
   int s=m(P-i);
   B kinetic=e[i]+e[s]+2*(1-e[0]);
   out.write((char*)&kinetic,sizeof(B));
   for(int l=0;l<L;l++){
    int t=m(P-l),j=m(i-l),q=j>L/2?j-L:j;
    B h,b;
    int n=2*j==L?2:1;
    for(int u=0;u<n;u++,q=-q){
     auto f=normal(i,q),z=normal(s,-q),c=face(i,q,true),d=face(s,-q,true);
     h=h+(-A[j]*f.R*z.R+f.J*z.J*(U[i][l]+U[l][i]+U[s][t]+U[t][s])/2);
     b=b+(-A[j]*c.R*d.R+c.J*d.J*(D[i][l]+D[s][t]));
    }
    h=h*g/n;b=b*g/n;
    if(i==l)h=h+kinetic;
    out.write((char*)&h,sizeof(B));out.write((char*)&b,sizeof(B));
   }
  }
  assert(out);
 }
}
int main(int argc,char**argv){
 assert(argc==3);L=atoi(argv[1]);assert(L==384||L==512||L==768);
 static_assert(sizeof(B)==16&&numeric_limits<double>::is_iec559);
 assert(fegetround()==FE_TONEAREST);prepare();
 for(int i=0;i<L;i++)for(int l=0;l<L;l++){
  U[i][l]=F(m(i-l),w[i]-w[l]);D[i][l]=F(m(i-l),w[i]+w[l]);
 }
 for(string name:{"append","face"})for(string tag:{"0.5","1.0","2.0"})
  if(L==384||tag=="1.0")run(argv[2],name,tag);
}
