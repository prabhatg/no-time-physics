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
int L;int mode;bool keep(int i){return mode==201||mode<100||min(i,L-i)<=120;}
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
 o[0]=k[0]=0;if(mode>=100&&mode!=200)for(int i=1;i<L;i++)o[i]=k[i]*(mode==201?10000:mode)/10000;

 B V=sq(a*L)*(a*L);
 auto d=[](int j){return j==0||j==L/2?1:2;};
 for(int j=0;j<=L/2;j++){
  double cost=0;
  for(int i=0;i<L;i++)if(keep(i))cost=max(cost,(w[i]-w[m(i-j)]).r);
  omin[j]=1e6;cost=(cost+sqrt(o[j].l*o[j].l+o[1].l*o[1].l))/2;cap[j]=cost+1e-10;
  auto &vec=group[j];
  for(int y=0;y<=L/2;y++)for(int z=y;z<=L/2;z++){
   if(!j&&!z)continue;
   B n=d(y)*d(z)*(y==z?1:2)*wt[y]*wt[z];
   B s=sq(k[y])+sq(k[z]),D=sq(k[j])+s;
   A[j]=A[j]+n/(8*V*D);
   if(!z)continue;
   B r=root(sq(o[j])+sq(o[y])+sq(o[z])),g=n*s/(16*V*D*r);
   if(mode==200||mode==2||(mode==3&&z<=48)||(mode==4&&z<=L/4)||(mode==5&&z>L/4)||(mode==6&&z>48))g=g*sq(r)/D;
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
void run(string dir,int W,string name,string tag){
 double g=stod(tag);
 vector<B> e(L),delta(L);
 for(int i=0;i<L;i++){
  if(!keep(i))continue;
  B gauss,seagull,normal,pair;
  for(int l=0;l<L;l++){
   int j=m(i-l);
   auto v=current(i,j);
   gauss=gauss+A[j]*(sq(v.R)+sq(current(i,j,true).R))/2;
   seagull=seagull+G[j]*(j?(sq(w[l])-sq(w[i]))/sq(k[j]):sg[i])/(2*w[i]);
   normal=normal-sq(v.J)*U[l][i];
   pair=pair-sq(v.J)*D[i][l];
  }
  delta[i]=g*(gauss+seagull+normal+pair);
  if(name=="tree")delta[i]=0;
  e[i]=w[i]+delta[i]-delta[0]/w[i];
  if(name!="tree" && i%(L/4)==0 && i<=L/2){
   cout<<tag<<" "<<i;
   for(B v:{gauss,seagull,normal,pair,delta[i],e[i]}){
    assert(v.r-v.l<1e-8);
    cout<<" "<<(long long)floor(dn(v.l*1e8))<<" "<<(long long)ceil(up(v.r*1e8));
   }
   cout<<endl;
  }
 }
 assert(2*delta[0].r<1);
 for(int i=0;i<L;i++)for(int l=0;l<L;l++)if(i!=l&&keep(i)&&keep(l))assert((e[i]-e[l]).r<o[m(i-l)].l);
 ifstream cases(dir+"/256");
 string row;
 while(getline(cases,row)){
  replace(row.begin(),row.end(),',',' ');
  istringstream ss(row);
  int l0,w0,b0,p;string nm,gt,style,lt;
  double threshold,forward,pole;
  ss>>l0>>w0>>b0>>nm>>gt>>p>>style>>lt>>threshold>>forward>>pole;
  assert(ss&&l0==L&&w0==W);
  if(nm!=name||gt!=tag)continue;
  int P=p*L/W;
  B lam=round(1000*stod(lt));lam=sq(lam/1000);
  bool ret=style=="ret";
  B E=round(1e10*pole);E=E/1e10;
  ofstream out(dir+"/"+name+tag+"-"+to_string(p)+style+lt,ios::binary);
  double deriv=0;

  for(int i=0;i<L;i++){
   int s=m(P-i);if(!keep(i)||!keep(s))continue;
   B kinetic=e[i]+e[s];double sumder=0;
   out.write((char*)&kinetic,sizeof(B));
   for(int l=0;l<L;l++){
    int t=m(P-l),j=m(i-l),q=j>L/2?j-L:j;
    if(!keep(l)||!keep(t))continue;B h,b;
    int n=2*j==L?2:1;
    for(int u=0;u<n;u++,q=-q){
     auto f=current(i,q),z=current(s,-q),c=current(i,q,true),d=current(s,-q,true);
     B exchange;
     if(ret){
       B x=w[i]+w[t]-E,y=w[s]+w[l]-E;
       B left=F(j,x),right=F(j,y);
       exchange=left+right;
       // For all real trial energies up to T, bound by softest-weight ratio.
       auto bound=[&](B val,B arg){
         double bot=dn(omin[min(j,L-j)]+arg.l);
         B dist=threshold+1e-7-E;
         assert(dist.l>0 && bot>dist.r);
         return val*bot/sq(bot-dist);
       };
       B db=g*f.J*z.J*lam*(bound(left,x)+bound(right,y))/n;
       sumder=up(sumder+max(abs(db.l),abs(db.r)));
     }else exchange=(U[i][l]+U[l][i]+U[s][t]+U[t][s])/2;
     h=h+(-A[j]*f.R*z.R+lam*f.J*z.J*exchange);
     b=b+(-A[j]*c.R*d.R+lam*c.J*d.J*(D[i][l]+D[s][t]));
    }
    h=h*g/n;b=b*g/n;
    if(i==l)h=h+kinetic;
    out.write((char*)&h,sizeof(B));out.write((char*)&b,sizeof(B));
   }
   deriv=max(deriv,sumder);
  }
  if(ret)cout<<"derivative "<<p<<" "<<lt<<" "<<ceil(deriv*10000)<<endl;
  double limits[]={.03,.11,.30,.45};assert(out&&deriv<limits[p]);

 }
}
int main(int argc,char**argv){
 assert(argc==5);int W=atoi(argv[3]);L=atoi(argv[1]);assert(L==384||L==576||L==512||L==768);
 static_assert(sizeof(B)==16&&numeric_limits<double>::is_iec559);
 assert(fegetround()==FE_TONEAREST);mode=atoi(argv[4]);prepare();
 for(int r:{1,W/2,W}){
  B E;
  for(int j=0;j<L;j++)E=E+A[j]*sq(k[(j*r)%L])*sq(a)/2;
  cout<<"work "<<r<<" "<<(long long)floor(dn(E.l*1e10))<<" "<<(long long)ceil(up(E.r*1e10))<<endl;
 }
 for(int i=0;i<L;i++)for(int l=0;l<L;l++){
  if(keep(l))U[i][l]=F(m(i-l),w[i]-w[l]);D[i][l]=F(m(i-l),w[i]+w[l]);
 }
 for(string name:{"line"})for(string tag:{"1.0","2.0"})
  if((mode>=100)||tag=="1.0")run(argv[2],W,name,tag);
}
