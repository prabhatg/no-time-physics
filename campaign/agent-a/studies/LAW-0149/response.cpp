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
 return out;
}
void solveCheck(Chain &rhs,Chain &u){
 assert(solve(rhs,u));delta(rhs,u,-1);cech(rhs,u,-1);assert(rhs.empty());
}
int main(){
 init();readbasis();setup();Chain empty;traces(empty,1,0);
 Chain U[6];
 axpy(U[1],A[16],{12});axpy(U[1],A[21],{36});axpy(U[1],A[24],{12});
 for(int n=2;n<=5;n++){
   Chain s;for(int j=1;j<n;j++)cup(s,U[j],U[n-j],-1);
   solveCheck(s,U[n]);
 }
 ifstream f("columns.txt");
 for(int j:{0,1,2,3,5,6,7,8,4}){
   Chain V[6];I d;f>>d;assert(f);
   cout<<"op "<<ops[j].name<<" "<<d<<endl;
   for(int i=0;i<26;i++){I x;f>>x;if(x)axpy(V[3],A[i],{x*1728});}
   int m=j==4?4:3;
   for(int n=4;n<=6;n++){
     Chain s;
     if(n>m){
       Chain a=vary(ops[j],U[n-m]);for(auto &[k,v]:a)put(s,k,v*(d*(m==3?1728:20736)));
     }
     for(int i=3;i<n;i++){
        cup(s,U[n-i],V[i],1,n==6);
        cup(s,V[i],U[n-i],1,n==6);
     }
     if(n==6)traces(s,1,6);
     else {for(auto &[k,v]:s)v=v*(-1); solveCheck(s,V[n]);}
   }
 }
}
