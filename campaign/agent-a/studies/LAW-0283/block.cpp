// Independent old-to-center contraction. Trace out loop currents exactly.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <sstream>
#include <vector>
using namespace std;
struct Block{
 int n,m,occ[8][2]{},links[8][4]{},deg[8]{},holes[8]{};
 int colour[8][4]{};
 long long totals[3][4]{};
 void close(){
   int par[32];for(int i=0;i<32;i++)par[i]=i;
   auto root=[&](int v){while(v!=par[v])v=par[v];return v;};
   int loops=0;
   for(int i=0;i<m;i++)for(int j=0;j<deg[i];j++){
      int x=colour[i][j],a=root(2*i+x),b=root(16+2*links[i][j]+x);
      if(a==b)loops++;else par[a]=b;
   }
   int pair=0;
   if(n<m){
      int y=-1;
      for(int i=0;i<m;i++)if(holes[i]>=0 && i%4==0)y=holes[i];
      for(int i=0;i<m;i++)if(holes[i]==y)pair+=i%4;
      assert(pair>=1 && pair<=3);
   }
   for(int k=1;k<=3;k++){
      long long t=n==m?1:4;
      for(int i=0;i<loops;i++)t*=k;
      totals[k-1][pair]+=t;
   }
 }
 void contract(int i){
   if(i==m){close();return;}
   int d=deg[i];
   for(int b=0;b<(1<<d);b++){
     int count=__builtin_popcount(b);
     if(count>2 || d-count>2)continue;
     holes[i]=d==4?-1:(count==1);
     int j=0;
     for(;j<d;j++){
        int a=links[i][j],q=(b>>j)&1;
        if(occ[a][q]==2)break;
        colour[i][j]=q;occ[a][q]++;
     }
     if(j==d)contract(i+1);
     for(int t=0;t<j;t++)occ[links[i][t]][colour[i][t]]--;
   }
 }
 void solve(const string &s,int M){
   m=M;n=s.size();
   for(int j=0;j<n;j++)for(int k=0;k<4;k++){
     int a=stoi(s.substr(j,1),nullptr,16);
     int v=k+4*((a>>k)&1);
     assert(v<m&&deg[v]<4);links[v][deg[v]++]=j;
   }
   contract(0);
   cout<<s;
   for(auto &row:totals)for(int k=n==m?0:1;k<(n==m?1:4);k++)cout<<" "<<row[k];
   cout<<"\n";
 }
};
int main(){
 Block().solve("000",4);Block().solve("0000",4);
 string s;
 while(getline(cin,s)){
    string key;istringstream(s)>>key;
    if(key.size()==7||key.size()==8)Block().solve(key,8);
 }
}
