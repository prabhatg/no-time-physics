#include<bits/stdc++.h>
using namespace std;
#include "sparse.h"
constexpr int P=7;
mt19937 mt(548);
int inv[P];
bool ok(int *a){
 int A[14][15]={};assemble(a,A);
 for(auto& u:A)for(auto &v:u)v=(v+100*P)%P;
 int l=0;
 for(int j=0;j<15;j++){
   int i=l; while(i<14&&!A[i][j])i++;
   if(i>=14)continue;
   if(i>=12)return 0;
   if(i!=l)swap(A[i],A[l]);
   int s=inv[A[l][j]];
   for(int t=l+1;t<14;t++)if(A[t][j]){
      int d=(P-(s*A[t][j])%P);
      for(int r=j;r<15;r++)A[t][r]=(A[t][r]+d*A[l][r])%P;
   }
   l++;
 }
 return l==12;
}
int main(){
 for(int i=1;i<P;i++) for(int j=1;j<P;j++)if((i*j)%P==1)inv[i]=j;
 int a[21];for(int s=0;s<42000000;s++){
 for(auto &v:a)v=mt()%P;
 for(int j:{0,1,3,4,9,10,12,13})if(!a[j])a[j]=mt()%(P-1)+1;
 if(ok(a)){cout<<s<<" ";for(auto v:a)cout<<v<<" ";cout<<endl;}
 }
}
