// Preparation only. Reduce coordinates to exact minimal-past counts and pair overlaps.
// A bounding box can accept or reject an entire branch. Every undecided leaf uses the order.
#include <vector>
#include <algorithm>
#include <cmath>
struct E { double x[4]; };
bool before(const E& a,const E& b){
 double t=b.x[0]-a.x[0],s=0;
 for(int k=1;k<4;k++){ double d=a.x[k]-b.x[k];s+=d*d; }
 return t>0 && s<t*t;
}
struct Node{
 int a,b,l=-1,r=-1;
 E low,high;
};
struct Tree{
 std::vector<E> P;
 std::vector<Node> T;
 int build(int a,int b){
  int ix=T.size();Node v{a,b};v.low=v.high=P[a];
  for(int i=a+1;i<b;i++)for(int k=0;k<4;k++){
    v.low.x[k]=std::min(v.low.x[k],P[i].x[k]);v.high.x[k]=std::max(v.high.x[k],P[i].x[k]);
  }
  T.push_back(v);
  if(b-a>48){
    int k=1;
    for(int j=2;j<=3;j++)if(v.high.x[j]-v.low.x[j]>v.high.x[k]-v.low.x[k])k=j;
    int h=(a+b)/2;
    std::nth_element(P.begin()+a,P.begin()+h,P.begin()+b,[k](auto& x,auto& y){return x.x[k]<y.x[k];});
    int l=build(a,h),r=build(h,b);T[ix].l=l;T[ix].r=r;
  }
  return ix;
 }
 int count(const E& y,int ix=0) const {
  const auto& v=T[ix];double u=y.x[0]-v.low.x[0],w=y.x[0]-v.high.x[0];
  if(u<=0)return 0;
  double near2=0,far2=0;
  for(int j=1;j<4;j++){
    double a=v.low.x[j]-y.x[j],b=y.x[j]-v.high.x[j];
    double p=std::max(0.,std::max(a,b));
    near2+=p*p;far2+=std::max(a*a,b*b);
  }
  if(near2>=u*u)return 0;
  if(w>0 && far2<w*w)return v.b-v.a;
  if(v.l>=0)return count(y,v.l)+count(y,v.r);
  int n=0;for(int i=v.a;i<v.b;i++)n+=before(P[i],y);
  return n;
 }
};
extern "C" int counts(int n,E* a,int m,E* b,int* out,int* overlaps){
 if(n==0)return 0;
 std::sort(a,a+n,[](auto&x,auto&y){return x.x[0]<y.x[0];});
 Tree t;
 for(int i=0;i<n;i++){
   bool keep=true;
   for(auto& p:t.P)if(before(p,a[i])){keep=false;break;}
   if(keep)t.P.push_back(a[i]);
 }
 t.build(0,t.P.size());
 for(int j=0;j<m;j++)out[j]=t.count(b[j]);
 for(int j=0;j<2;j++)
   for(auto &p:t.P)overlaps[j]+=before(p,b[5+2*j])&&before(p,b[6+2*j]);
 return t.P.size();
}
