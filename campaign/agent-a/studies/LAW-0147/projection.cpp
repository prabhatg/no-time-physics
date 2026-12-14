// C++20 / GMP. Project each cubic surface finitely to a projective plane.
// No calls to a previous geometry, elimination, or cohomology package.
#include <array>
#include <vector>
#include <iostream>
#include <cassert>
#include <map>
#include <string>
#include <gmpxx.h>
#include <bit>
using namespace std;
using Rat=mpq_class;
using X=array<int,8>;
using Phase=array<int,4>;
using Spec=array<int,3>;
struct Term {
  int src,dst,e;
  X x;
  auto operator<=>(const Term&)const=default;
};
int parity(int k){return k%2 ? -1 : 1;}
int layer(int i){return (i>=10)-(i<2);}
int degree(Term t){return layer(t.dst)-layer(t.src)-t.e;}
int twist(int i,int side){
  if (i<2) return 0;
  if (i<10) return int((i-2)/4==side);
  return (i==12 ? 1 : 3*(i==10+side));
}
Phase phase(Term t){
  if (layer(t.src)==0) ++t.x[t.src-2];
  if (layer(t.dst)==0) --t.x[t.dst-2];
  Phase p{};
  for(int i=0;i<4;++i)p[i]=((t.x[i]-t.x[i+4])%3+3)%3;
  return p;
}
int wt(Term t){auto p=phase(t);return (p[2]+2*p[3])%3;}
int neg(Term t){
  int n=0;
  for(int i=0;i<3;i++){
    n|=(t.x[i]<0)<<i;
    n|=(t.x[i+4]<0)<<(i+3);
  }
  return n;
}
int cd(int cell){return popcount((unsigned)cell)-2;}
using Matrix=vector<vector<Rat>>;
using Col=map<int,Rat>;
template<typename I> void plusv(map<I,Rat> &v, I i, Rat val){
  if(val==0)return;
  if((v[i]+=val)==0)v.erase(i);
}
struct Reduction {
  map<int,Col> pivot;
  bool insert(Col v){
    while(!v.empty()){
      auto [i,a]=*v.begin();auto it=pivot.find(i);
      if(it==pivot.end()){
        for(auto &[j,b]:v)b/=a;
        pivot.emplace(i,move(v));return true;
      }
      for(auto &[j,b]:it->second)plusv(v,j,-a*b);
    }
    return false;
  }
};
// The tensor Cech complex has at most 49 cells for each Laurent monomial.
// Solve its contraction by rational linear algebra on ALL pairs of faces.
struct Split {
  Col d[64],h[64],proj,inc;
  int q=-1;
  void build(int n){
    vector<int> cells;
    for(int c=0;c<64;++c)if((c&7)&&(c>>3)&&((c&n)==n)){
      cells.push_back(c);
      for(int bit=1;bit<64;bit*=2)if(!(c&bit))
        d[c][c|bit]=parity(popcount((unsigned)(c&(bit-1)))+(bit>=8));
    }
    Reduction r;vector<int> piv;
    for(int c:cells)if(r.insert(d[c]))piv.push_back(c);
    const int k=piv.size(),m=cells.size();
    if((n==0)||(n==7)||(n==56)||(n==63)){
      q=2*popcount((unsigned)n)/3;
      for(int c:cells)if(cd(c)==q)inc[c]=1;
    }
    assert(2*k+(q>=0)==m);
    Matrix A(m,vector<Rat>(2*m));
    for(int j=0;j<m;j++){
      int c=cells[j];A[j][m+j]=1;
      for(int i=0;i<k;i++){
        if(d[piv[i]].contains(c))A[j][i]=d[piv[i]].at(c);
        A[j][k+i]=(c==piv[i]);
      }
      if(inc.contains(c))A[j][m-1]=1;
    }
    for(int i=0;i<m;i++){
      int z=i;while(z<m&&A[z][i]==0)z++;
      assert(z<m);swap(A[i],A[z]);
      Rat a=A[i][i];for(int j=i;j<2*m;j++)A[i][j]/=a;
      for(int l=0;l<m;l++)if(l!=i&&A[l][i]!=0){
        Rat b=A[l][i];for(int j=i;j<2*m;j++)A[l][j]-=b*A[i][j];
      }
    }
    for(int j=0;j<m;j++){
      for(int i=0;i<k;i++)plusv(h[cells[j]],piv[i],A[i][m+j]);
      if(q>=0)plusv(proj,cells[j],A[m-1][m+j]);
    }
    for(int c:cells){
      Col v;
      for(auto &[j,a]:d[c])for(auto &[l,b]:h[j])plusv(v,l,a*b);
      for(auto &[j,a]:h[c])for(auto &[l,b]:d[j])plusv(v,l,a*b);
      if(proj.contains(c))for(auto &[j,a]:inc)plusv(v,j,a*proj.at(c));
      assert(v.size()==1&&v.at(c)==1);
    }
  }
};
Split face[64];
struct Arrow{int i,j; X x; int coef;};
vector<Arrow> arrows;
Spec dummy{};
Phase f;
X mon(int i,int p=1){X x{};x[i]=p;return x;}
void init(){
  arrows.clear();
  for(int i=0;i<8;i++){
    arrows.push_back({i/4,i+2,mon(i),1});
    arrows.push_back({i+2,10+i/4,mon(i,2),1});
    if(f[i%4])arrows.push_back({i+2,12,mon(i^4),f[i%4]});
  }
}
using Vec=map<Term,Rat>;
using Co=map<Term,Col>;
void fold(Vec &v,Term u,int a){
  for(int i:{3,7})if(u.x[i]>=3){
    u.x[i]-=3;
    for(int j=i-3;j<i;j++){
      u.x[j]+=3;fold(v,u,-a);u.x[j]-=3;
    }
    return;
  }
  plusv(v,u,Rat(a));
}
map<Term,Vec> mem;
// U + e W ; e is the degree -1 Koszul variable of F.
// End differential (commutator with curved matrix of the two Euler columns).
const Vec& internal(Term u){
  if(mem.contains(u))return mem.at(u);
  Vec out;
  auto mult=[&](int i,int j,int e,X x,int a){
    for(int t=0;t<8;t++) x[t]+=u.x[t];
    fold(out,{i,j,e,x},a);
  };
  int p=degree(u);
  for(auto &[i,j,x,a]:arrows){
    if(i==u.dst)mult(u.src,j,u.e,x,parity(u.e)*a);
    if(j==u.src)mult(i,u.dst,u.e,x,-parity(p)*a);
  }
  if(u.e==1){
    for(int i=0;i<4;i++)if(f[i]){
      X x=mon(i);x[i+4]=1;mult(u.src,u.dst,0,x,f[i]);
    }
  }else{
    if(u.dst<2)mult(u.src,12,1,{},-1);
    if(u.src==12)for(int j:{0,1})mult(j,u.dst,1,{},1);
  }
  for(auto &[t,a]:out)assert(phase(t)==phase(u)&&degree(t)==p+1);
  return mem.emplace(u,move(out)).first->second;
}
void axpy(Co &v,Term t,int c,Rat b){
  if(b==0)return;
  plusv(v[t],c,b);
  if(v[t].empty())v.erase(t);
}
Co applyInternal(const Co &w){
  Co v;
  for(auto &[t,col]:w)for(auto &[u,a]:internal(t))
    for(auto &[c,b]:col)axpy(v,u,c,a*b);
  return v;
}
Co total(const Co&w){
  Co v=applyInternal(w);
  for(auto &[t,col]:w)for(auto &[c,b]:col)for(auto &[j,z]:face[neg(t)].d[c])
    axpy(v,t,j,z*b*parity(degree(t)));
  return v;
}
pair<Co,Vec> descend(Term t){
  Co sum,v;Vec boundary;
  v[t]=face[neg(t)].inc;
  for(int step=0;!v.empty();step++){
    assert(step<=4);
    for(auto &[s,col]:v)for(auto &[c,b]:col)axpy(sum,s,c,b);
    auto z=applyInternal(v);
    v.clear();
    for(auto &[s,col]:z){
      auto &sp=face[neg(s)];
      for(auto &[c,b]:col){
        if(sp.proj.contains(c))plusv(boundary,s,sp.proj.at(c)*b);
        for(auto &[j,a]:sp.h[c])axpy(v,s,j,-parity(degree(s))*a*b);
      }
    }
  }
  return {sum,boundary};
}
vector<array<int,4>> powers(int d){
  vector<array<int,4>> ret;
  for(int r=0;r<3;r++){
    int x=d-r;
    bool negative=(x<0);
    int n=negative ? -3-x:x;
    for(int i=0;i<=n;i++)for(int j=0;j<=n-i;j++){
      auto g=[=](int a){return negative?-1-a:a;};
      ret.push_back({g(i),g(j),g(n-i-j),r});
    }
  }
  return ret;
}
struct Record{int q,weight,index;Co lift;Vec D;};
map<Term,Record> rec;
void enumerate(){
  int count=0;
  for(int i=0;i<13;i++)for(int j=0;j<13;j++)for(int e=0;e<2;e++){
    for(auto x:powers(twist(j,0)-twist(i,0)-e))
      for(auto y:powers(twist(j,1)-twist(i,1)-e)){
        Term t{i,j,e,{x[0],x[1],x[2],x[3],y[0],y[1],y[2],y[3]}};
        int q=degree(t)+face[neg(t)].q;
        assert(0<=q&&q<=3);
        auto [lift,D]=descend(t);
        rec.emplace(t,Record{q,wt(t),count++,move(lift),move(D)});
      }
  }
}
struct Stats{
  int dim[4]{},rk[4]{};
  Reduction R[4];
  void ingest(const Record& r,const Col& col){
    dim[r.q]++;rk[r.q]+=R[r.q].insert(col);
  }
  int h(int i)const{return dim[i]-rk[i]-(i?rk[i-1]:0);}
  void print()const{
    cout<<" dims";for(auto a:dim)cout<<" "<<a;
    cout<<" ranks";for(auto a:rk)cout<<" "<<a;
    cout<<" H";for(int i=0;i<4;i++)cout<<" "<<h(i);cout<<"\n";
  }
};
void evaluate(string c){
  for(int i=0;i<4;i++)f[i]=c[i]-'0';
  mem.clear();rec.clear();init();enumerate();
  cout<<"f="<<c<<" columns="<<rec.size()<<"\n";
  Stats W[3],P[2];Phase p1{1,1,2,2},p2{2,2,1,1};
  for(auto &[u,r]:rec){
    Co diff=total(r.lift);
    Col col;Vec sq;
    for(auto &[v,a]:r.D){
      auto &s=rec.at(v);
      assert(s.weight==r.weight&&s.q==r.q+1);
      col[s.index]=a;
      for(auto &[t,b]:s.D)plusv(sq,t,a*b);
      for(auto &[t,faces]:s.lift)for(auto &[j,b]:faces)axpy(diff,t,j,-a*b);
    }
    assert(sq.empty()&&diff.empty());
    W[r.weight].ingest(r,col);
    if(phase(u)==p1)P[0].ingest(r,col);
    if(phase(u)==p2)P[1].ingest(r,col);
  }
  for(int j=0;j<3;j++){
    cout<<"char "<<j;W[j].print();
    assert(W[j].h(1)==W[(3-j)%3].h(2));
  }
  for(int j=0;j<2;j++){
    cout<<"phase "<<(j?"2211":"1122");P[j].print();
  }
}
int main(){
  for(int n=0;n<64;n++)face[n].build(n);
  for(auto c:{"1111","2211","1110","0111"})evaluate(c);
}
