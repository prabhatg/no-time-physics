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
using Series=array<Chain,6>;
Series U,V[22];
I d[22];
void solveCheck(Chain &rhs, Chain &u){
 assert(solve(rhs,u));
 delta(rhs,u,-1);cech(rhs,u,-1);assert(rhs.empty());
}
void readFree(ifstream &f, Series &u,I mult){
 for(int n=2;n<=3;n++)for(int j=0;j<26;j++){
    I a; f>>a;assert(f);
    if(a)axpy(u[n],A[j],{a*mult*(n==2?144:1728)});
 }
}
void step(Series &u,int n,Chain &s){
 for(int j=2;j<n;j++){
    if(u[j].empty())continue;
    cup(s,u[j],U[n-j],1,n==6);
    cup(s,U[n-j],u[j],1,n==6);
 }
 if(n==6)traces(s,1,6);
 else{
    for(auto &[k,v]:s)v=v*(-1);
    solveCheck(s,u[n]);
 }
}
void varyAt(Chain &s,int k,int n,Series &u,I m){
 if(k<13)return;
 int j=k-13;int r=(j==8?4:2);
 if(n<=r||u[n-r].empty())return;
 Chain g=vary(ops[j<4?j:(j==8?4:j+1)],u[n-r]);
 for(auto &[key,v]:g)put(s,key,v*(m*d[k]*(r==4?20736:144)));
}
int main(){
 init();setup();readbasis();Chain empty;traces(empty,1,0);
 ifstream f("combined.txt");
 axpy(U[1],A[16],{12});axpy(U[1],A[21],{36});axpy(U[1],A[24],{12});
 cout<<"base -1 -1 1"<<endl;
 for(int n=2;n<=6;n++){
    Chain s;for(int j=1;j<n;j++)cup(s,U[j],U[n-j],-1,n==6);
    if(n==6)traces(s,-1,6);
    else solveCheck(s,U[n]);
 }
 for(int k=0;k<22;k++){
    int j;f>>j>>d[k];assert(j==k);
    readFree(f,V[k],1);
    cout<<"linear "<<k<<" -1 "<<d[k]<<endl;
    for(int n=3;n<=6;n++){Chain s;varyAt(s,k,n,U,1);step(V[k],n,s);}
 }
 for(int i=0;i<22;i++)for(int j=i;j<22;j++){
    Series W;
    int r,t,m;f>>r>>t>>m;assert(r==i&&t==j);
    readFree(f,W,d[i]*d[j]);
    if(j<13)continue;cout<<"quadratic "<<i<<" "<<j<<" "<<m*d[i]*d[j]<<endl;
    for(int n=4;n<=6;n++){
        Chain s;
        varyAt(s,i,n,V[j],m);
        if(i!=j)varyAt(s,j,n,V[i],m);
        for(int k=2;k<=n-2;k++){
            cup(s,V[i][k],V[j][n-k],m,n==6);
            if(i!=j)cup(s,V[j][k],V[i][n-k],m,n==6);
        }
        step(W,n,s);
    }
 }
}
