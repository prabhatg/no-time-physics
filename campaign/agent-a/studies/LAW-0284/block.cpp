// Integrate n-2 doubled volume hubs and two mixed hubs.
// A path between two coherent corners is traced jointly with the square.
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
const int modes[][2]={{2,2},{2,3},{0,2},{1,2},{2,0},{2,1},{0,1},{1,0}};
struct Forest {
 int parent[24],deg[24],loops=0;
 Forest(){for(int i=0;i<24;i++)parent[i]=i,deg[i]=0;}
 int root(int i)const{while(i!=parent[i])i=parent[i];return i;}
 int add(int u,int v){
    deg[u]++;deg[v]++;
    int a=root(u),b=root(v);
    if(a==b)loops++;
    parent[a]=b;return a;
 }
 void undo(int u,int v,int a,bool loop){
    deg[u]--;deg[v]--;parent[a]=a;loops-=loop;
 }
 long long weight()const{
    int lone=0,even=0,odd=0,ends[24]={},pair[24]={};
    for(int i=0;i<24;i++)if(deg[i]==1){
        int r=root(i);
        if(i==0||i==1||i==8||i==9)pair[r]|=1<<(i%8+(i>=8)*2);
        else ends[r]++;
    }
    for(int i=0;i<24;i++){
        if(ends[i]==2)lone++;
        if(pair[i]==3||pair[i]==12)even++;
        else if(__builtin_popcount(pair[i])==2)odd++;
    }
    assert(!odd||!even);
    long long t=odd?(odd==1?-6:-9):even?(even==1?2:3):-4;
    for(int j=0;j<loops;j++)t*=3;
    return t*(1LL<<lone);
 }
};
struct Sum {
 int m,code,base[6],k=0;
 long long out[8][4]{};
 int rows[8][4]{},degree[8]{},sel[8][4]{},used[12][2]{},x,y;
 Forest g;
 void add(int a,int b){assert(degree[a]<4);rows[a][degree[a]++]=b;}
 void solve(){
    for(int i=0;i<m-2;i++)for(int j=0;j<4;j++)add(j+4*((base[i]>>j)&1),i+4);
    for(int j=2;j<4;j++){add(j,0);add(j+4*((code>>j)&1),1);}
    x=4*(code&1);y=1+4*((code>>1)&1);
    // Marks refer to row placeholders 2,3, assigned to a physical hub at the end.
    add(x,2);add(y,3);
    for(int i=0;i<m;i++)assert(degree[i]==4-(i<2));
    go(0);
 }
 void go(int i){
    if(i==m){
       int a=sel[x][degree[x]-1],b=sel[y][degree[y]-1];
       for(int h=0;h<8;h++){
         int u=modes[h][0],v=modes[h][1];
         if((u<2?used[u][a]:0)+1+(u==v&&a==b)>2-(u<2&&a==0)||(v<2?used[v][b]:0)+1>2-(v<2&&b==0))continue;
         auto f=g;f.add(12*a+x,12*a+8+u);f.add(12*b+y,12*b+8+v);
         out[h][a+2*b]+=2*f.weight(); // either chirality can host the coherent square
       }
       return;
    }
    for(int mask=0;mask<(1<<degree[i]);mask++){
       if(__builtin_popcount(mask)!=2)continue;
       int j=0,changes[4];bool cycle[4];
       for(;j<degree[i];j++){
          int a=rows[i][j],c=(mask>>j)&1;
          if(used[a][c]>=2-(a<2&&!c))break;
          sel[i][j]=c;used[a][c]++;
          if(a>=4)continue;
          int u=i+12*c,v=a+8+12*c;
          if(a>=2)continue;
          cycle[j]=g.root(u)==g.root(v);changes[j]=g.add(u,v);
       }
       if(j==degree[i]){
          // For each completed background center, connect its two old vertices per color.
          Forest old=g;
          for(int h=0;h<degree[i];h++){
             int a=rows[i][h],c=sel[i][h];if(a<4||used[a][c]!=2)continue;
             int other=-1;
             for(int t=0;t<i;t++)for(int z=0;z<degree[t];z++)
                if(rows[t][z]==a && sel[t][z]==c)other=t;
             assert(other>=0);g.add(12*c+i,12*c+other);
          }
          go(i+1);g=old;
       }
       while(j--){
           int a=rows[i][j],c=sel[i][j];
           used[a][c]--;
           if(a<2)g.undo(12*c+i,12*c+8+a,changes[j],cycle[j]);
       }
    }
 }
};
void build(int m,int depth,int code,int *z){
 if(depth==m-2){
    Sum s;s.m=m;s.code=code;
    for(int i=0;i<m-2;i++)s.base[i]=z[i];
    s.solve();
    cout<<m<<" "<<code<<" ";
    for(int i=0;i<m-2;i++)cout<<"0123456789abcdef"[z[i]];
    for(auto &v:s.out)for(auto w:v)cout<<" "<<w;
    cout<<"\n";return;
 }
 for(int a=depth?z[depth-1]:0;a<(m==4?1:16);a++){
    z[depth]=a;
    bool ok=true;
    for(int j=0;j<4&&m==8;j++){
       int sum=(code>>j)&1;
       for(int i=0;i<=depth;i++)sum+=(z[i]>>j)&1;
       if(sum>4||sum+5-depth<4)ok=false;
    }
    if(ok)build(m,depth+1,code,z);
 }
}
int main(){int z[6];build(4,0,0,z);for(int c=0;c<16;c++)build(8,0,c,z);}
