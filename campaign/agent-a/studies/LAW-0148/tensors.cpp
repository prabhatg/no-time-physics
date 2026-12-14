#include "cochain.hpp"
using Series=array<Chain,6>;
Series U,V[13];
I d[13];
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
int main(){
 init();readbasis();Chain empty;traces(empty,1,0);
 ifstream f("vectors.txt");
 axpy(U[1],A[16],{12});axpy(U[1],A[21],{36});axpy(U[1],A[24],{12});
 cout<<"base -1 -1 1"<<endl;
 for(int n=2;n<=6;n++){
    Chain s;for(int j=1;j<n;j++)cup(s,U[j],U[n-j],-1,n==6);
    if(n==6)traces(s,-1,6);
    else solveCheck(s,U[n]);
 }
 for(int k=0;k<13;k++){
    int j;f>>j>>d[k];assert(j==k);
    readFree(f,V[k],1);
    cout<<"linear "<<k<<" -1 "<<d[k]<<endl;
    for(int n=3;n<=6;n++){Chain s;step(V[k],n,s);}
 }
 for(int i=0;i<13;i++)for(int j=i;j<13;j++){
    Series W;
    int r,t,m;f>>r>>t>>m;assert(r==i&&t==j);
    readFree(f,W,d[i]*d[j]);
    cout<<"quadratic "<<i<<" "<<j<<" "<<m*d[i]*d[j]<<endl;
    for(int n=4;n<=6;n++){
        Chain s;
        for(int k=2;k<=n-2;k++){
            cup(s,V[i][k],V[j][n-k],m,n==6);
            if(i!=j)cup(s,V[j][k],V[i][n-k],m,n==6);
        }
        step(W,n,s);
    }
 }
}
