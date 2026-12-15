#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <cmath>
#include <complex>
#include <array>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
using C=complex<double>;
const double pi=acos(-1.),m=.1,h=.25,coupling=2,d=8*h+m*m;
struct Box{
 int L,T,N,V;
 vector<array<int,4>> up,dn;
 vector<array<C,4>> U;
 Box(int l,int t):L(l),T(t),N(l*l*l),V(N*t),up(V),dn(V),U(V){
    for(int x=0;x<V;x++)for(int i=0,k=1;i<4;i++,k*=L){
        int n=i==3?T:L,j=x/k%n;
        up[x][i]=x+(j==n-1?1-n:1)*k;
        dn[x][i]=x+(j==0?n-1:-1)*k;
    }
 }
 C loop(int x,int i,int j){
    return U[x][i]*U[up[x][i]][j]*conj(U[up[x][j]][i]*U[x][j]);
 }
 C corner(int x,int i){
    C a=0;
    for(int j=0;j<4;j++)if(i!=j){
        int y=dn[x][j];
        a+=U[x][j]*U[up[x][j]][i]*conj(U[up[x][i]][j]);
        a+=conj(U[y][j])*U[y][i]*U[up[y][i]][j];
    }
    return a;
 }
};
