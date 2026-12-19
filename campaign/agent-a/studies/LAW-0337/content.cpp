// Enumerate exact multiplicities by n, number of components, cycle rank,
// spanning-tree product, comparable pairs and lower quadrant count.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
using namespace std;
using I=long long;
int main(){
 for(int n:{4,6,8,10}){
  int p[10]; iota(p,p+n,0);
  map<array<I,5>,int> freq;
  do{
   int root[10],e=0,rel=0,k=0;
   iota(root,root+n,0);
   I L[10][10]={};
   for(int i=0;i<n;i++){
    k+=(i<n/2 && p[i]<n/2);
    int lo=n;
    for(int j=i+1;j<n;j++)if(p[j]>p[i]){
     rel++;
     if(p[j]>=lo)continue; // strict interior point between i and j
     lo=p[j];e++;L[i][i]++;L[j][j]++;L[i][j]=L[j][i]=-1;
     int a=root[i],b=root[j];
     if(a!=b)for(int t=0;t<n;t++)if(root[t]==b)root[t]=a;
    }
   }
   int use[10],m=0;
   for(int i=0;i<n;i++)if(i!=root[i])use[m++]=i;
   I T=1;
   for(int s=0;s<m;s++){
    int h=use[s]; I pivot=L[h][h];assert(pivot>0);
    for(int a=s+1;a<m;a++)for(int b=s+1;b<m;b++){
     int i=use[a],j=use[b];
     __int128 z=(__int128)pivot*L[i][j]-(__int128)L[i][h]*L[h][j];
     assert(z%T==0 && z/T<(1LL<<60) && z/T>-(1LL<<60));
     L[i][j]=z/T;
    }
    T=pivot;
   }
   assert((e==m)==(T==1));
   freq[{n-m,e-m,T,rel,k}]++;
  }while(next_permutation(p,p+n));
  for(auto [key,c]:freq){
   cout<<n;for(auto j:key)cout<<' '<<j;
   cout<<' '<<c<<'\n';
  }
 }
}
