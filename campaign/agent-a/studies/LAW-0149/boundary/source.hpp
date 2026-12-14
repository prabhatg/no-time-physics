#include "operators.hpp"
using W=array<int,5>;
W E={0,0,0,0,2};
W weight(Key k){
 W a={};
 for(int i=0;i<4;i++){
   int x=k[3+i]+(k[0]==i+2)-(k[1]==i+2);
   int y=k[7+i]+(k[0]==i+6)-(k[1]==i+6);
   a[i]=(x-y+300)%3;
   if(!i)a[4]=(x+300)%3;
 }
 return a;
}
W add(W u,W v){
 for(int i=0;i<5;i++)u[i]=(u[i]+v[i])%3;
 return u;
}
void top(){
 piv.clear();
 ifstream f("top.txt");int m;f>>m;assert(m==90);
 for(int i=0;i<m;i++){
    Column im=readcol(f),pre=readcol(f);
    assert(i==0||piv.back().first[0].k<im[0].k);
    piv.emplace_back(move(im),move(pre));
 }
}
I residue(const Chain &z){
 I c=0;
 for(int j=0;j<13;j++){
   Key k={(int8_t)j,(int8_t)j,7,-1,-1,-1,-1,-1,-1,-1,-1,15,15};
   auto it=z.find(k);if(it!=z.end())c+=it->second.a*sg(degree(j));
 }
 return c;
}
using Id=vector<int>;
vector<int> ids={0,6,8,11,12,14,16,18,20,24};
map<Id,Chain> V,Z,C,H,L,N,T;
map<Id,W> weights;
void check(const Id& x,const Chain& z,W u={}){
 W q={};for(int i:x)q=add(q,weights.at({i}));
 for(auto &[k,v]:z)assert(weight(k)==add(q,u));
 weights[x]=q;
}
vector<Id> cases(int n){
 if(n==0)return {{}};
 vector<Id> q;
 for(auto a:cases(n-1))for(int i:ids)if(a.empty()||i>=a.back()){
   Id b=a;b.push_back(i);q.push_back(b);
 }
 return q;
}
using Split=pair<Id,Id>;
set<Split> cuts(const Id& x,int n){
 set<Split> out;for(int j=0;j<(1<<x.size());j++)if(pc(j)==n){
    Id a,b;for(int i=0;i<int(x.size());i++)(j&(1<<i)?a:b).push_back(x[i]);
    out.insert({a,b});
 }
 return out;
}
void closed(const Chain& w){
 Chain q;delta(q,w,1);cech(q,w,1);assert(q.empty());
}
