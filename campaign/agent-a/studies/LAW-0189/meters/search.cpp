#include <bits/stdc++.h>
using namespace std;
constexpr int N=216,K=3*N,M=8192;
const double tau=2*acos(-1.);
int bin(double x){return int((x/tau+4)*M)%M;}
int main(){
  double eps; int R;
  while(cin>>R>>eps){
    double t[4][K],s[4][N];int count[4][N]={},last[4][N][3]={};
    vector<int> table[M];
    for(int r=0;r<R;r++){
      for(double &x:t[r])cin>>x;
      for(int k=0;k<N;k++){
        s[r][k]=t[r][3*k]+t[r][3*k+1]+t[r][3*k+2];
        if(!r)for(int h=-1;h<=1;h++)table[(bin(s[r][k])+M+h)%M].push_back(k);
      }
    }
    double cutoff=6*eps+1e-11;
    assert(cutoff<tau/M);
    for(int i=0;i<K;i++)for(int j=i+1;j<K;j++)for(int k=j+1;k<K;k++){
      int idx=bin(t[0][i]+t[0][j]+t[0][k]);
      for(int a:table[idx]){
        if(i==3*a&&k==i+2)continue;
        for(int r=0;r<R;r++){
          double gap=t[r][i]+t[r][j]+t[r][k]-s[r][a];
          if(abs(gap-tau*round(gap/tau))>cutoff)break;
          count[r][a]++;
          int *z=last[r][a]; z[0]=i;z[1]=j;z[2]=k;
        }
      }
    }
    for(int r=0;r<R;r++)for(int a=0;a<N;a++){
      cout<<count[r][a];
      for(auto v:last[r][a])cout<<' '<<v;
      cout<<'\n';
    }
  }
}
