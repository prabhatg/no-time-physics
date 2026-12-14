#include "cochain.hpp"
using W=array<int,5>;
using Blocks=map<W,Chain>;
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
W add(W u,W v,int s=1){
 for(int i=0;i<5;i++)u[i]=(u[i]+s*v[i]+3)%3;
 return u;
}
Blocks split(Chain &z){
 Blocks b;
 for(auto &[k,v]:z)put(b[weight(k)],k,v);
 return b;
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
struct Shape {string name;int row; vector<int> ps; W wt;};
vector<Shape> ops;
void setup(){
 for(auto [n,r,p]:vector<tuple<string,int,vector<int>>>{{"X0",10,{0,2,3}},{"X1",10,{1,2,3}},{"Y0",11,{4,6,7}},{"Y1",11,{5,6,7}},
 {"b00",12,{0,4}},{"b01",12,{0,5}},{"b10",12,{1,4}},{"b22",12,{2,6}},{"b33",12,{3,7}}}){
    Key k={};k[1]=r;
    for(int i:p)bump(k,i,1);
    ops.push_back({n,r,p,weight(k)});
 }
}
// Shape variation of both the Koszul contraction and the monad gradient.
Chain vary(Shape op,const Chain& z){
 Chain out; int t=op.row, bit=1<<(t-10);
 for(auto &[k,val]:z){
    R r=val*sg(pc(k[11])+pc(k[12]));
    int m=k[2];
    if(m&bit){
        Key a=k;a[2]^=bit;
        for(int i:op.ps)bump(a,i,1);
        put(out,a,r*sg(pc(m&(bit-1))));
    }
    for(int i:op.ps){
        int s=i+2;
        if(k[1]!=s&&k[0]!=t)continue;
        Key a=k;
        for(int j:op.ps)if(i!=j)bump(a,j,1);
        R u=(bit==4?r:r/3);
        if(k[1]==s){ Key b=a;b[1]=t;put(out,b,u*sg(pc(m))); }
        if(k[0]==t){ Key b=a;b[0]=s;put(out,b,u*(-sg(internal(k)))); }
    }
 }
 for(auto &[k,v]:out)assert(weight(k)==add(weight(z.begin()->first),op.wt));
 return out;
}
R residue(const Chain &z){
 R ret{};
 for(int j=0;j<13;j++){
   Key k={(int8_t)j,(int8_t)j,7,-1,-1,-1,-1,-1,-1,-1,-1,15,15};
   auto it=z.find(k);if(it!=z.end())ret.inc(it->second*sg(degree(j)));
 }
 return ret;
}
void print(R r){cout<<r.a<<","<<r.b<<","<<r.c;}
Blocks Aseries[6];
void jet(){
 ifstream f("jet.txt");
 Chain U[5];
 for(int n=1;n<=4;n++){
    Chain rhs;
    for(int i=1;i<n;i++)cup(rhs,U[i],U[n-i],n==4?-55:-1);
    assert(solve(rhs,U[n]));
    for(int j=0;j<26;j++){
        I x;f>>x;assert(f);if(x)axpy(U[n],A[j],{x});
    }
    delta(rhs,U[n],-1);cech(rhs,U[n],-1);assert(rhs.empty());
    Aseries[n]=split(U[n]);
    cout<<"MC "<<n<<" verified "<<U[n].size()<<" weights "<<Aseries[n].size()<<endl;
 }
}
set<W> support[6];
map<int,set<W>> goals(Shape op){
 map<int,set<W>> want;
 for(int i=1;i<=4;i++)
    if(support[i].count(add(E,op.wt,-1)))want[i].insert(E);
 cout<<op.name<<" possible";for(auto &[i,u]:want)cout<<" "<<i;
 cout<<endl;
 for(int n=4;n>1;n--)for(W w:want[n]){
    for(int k=1;k<n;k++)for(auto &[u,b]:Aseries[k]){
       W q=add(w,u,-1);
       if(support[n-k].count(add(q,op.wt,-1)))want[n-k].insert(q);
    }
 }
 return want;
}
void supports(){
 for(int n=1;n<=4;n++){
    for(int i=1;i<=n;i++){
       for(auto &[u,x]:Aseries[i]){
          for(auto &[v,y]:Aseries[n+1-i])support[n].insert(add(u,v));
          for(W v:support[n-i])support[n].insert(add(u,v));
       }
    }
 }
}
#include "controls.inc"

void check(Shape op, const map<int,set<W>>& want, bool reverse){
 Blocks T[6];
 for(int n=1;n<=4;n++){
    if(!want.count(n)||want.at(n).empty())continue;
    Chain rhs;
    auto &ws=want.at(n);
    for(int i=1;i<=n;i++){
        int j=n+1-i;
        for(auto &[u,a]:Aseries[i])for(auto &[v,b]:Aseries[j]){
            if(!ws.count(add(add(u,v),op.wt)))continue;
            Chain w=vary(op,b);
            cup(rhs,reverse?w:a,reverse?a:w,i*(n==4 && i!=4 && j!=4?55:1),n==4);
        }
    }
    R bare=residue(rhs);
    for(int i=1;i<n;i++){
        for(auto &[u,a]:Aseries[i])for(auto &[v,b]:T[n-i]){
            if(!ws.count(add(u,v)))continue;
            cup(rhs,a,b,n==4?-55:-1,n==4);cup(rhs,b,a,n==4?55:1,n==4);
        }
    }
    for(auto &[k,v]:rhs)assert(ws.count(weight(k)));
    R r=residue(rhs);
    cout<<op.name<<" rev "<<reverse<<" n "<<n<<" size "<<rhs.size()<<" bare ";print(bare);cout<<" corrected ";print(r);cout<<endl;
    if(n==4)continue;assert(r.zero());
    Chain z;
    assert(solve(rhs,z));
    delta(rhs,z,-1);cech(rhs,z,-1);assert(rhs.empty());
    T[n]=split(z); for(auto &[k,v]:T[n])assert(ws.count(k));
 }
}

#include <sys/wait.h>
#include <unistd.h>
int main(){
 for(int i=0;i<13;i++){
    Key k={(int8_t)i,(int8_t)i,7,-1,-1,-1,-1,-1,-1,-1,-1,15,15};
    needed.insert(k);
 }

 init();readbasis();setup();jet();top();supports();controls();
 int count=0;
 for(auto op:ops){
    auto pid=fork();assert(pid!=-1);
    if(pid>0) {
       if(++count%3==0){
          for(int j=0;j<3;j++){
             int status; assert(wait(&status)>0 && WIFEXITED(status) && WEXITSTATUS(status)==0);
          }
       }
       continue;
    }
    freopen((op.name+".part").c_str(),"w",stdout);

    auto w=goals(op);
    check(op,w,false);check(op,w,true);exit(0);
 }

 for(auto op:ops){ifstream f(op.name+".part");cout<<f.rdbuf();}
 cout<<"Both orders checked at all nine operators."<<endl;return 0;
}
