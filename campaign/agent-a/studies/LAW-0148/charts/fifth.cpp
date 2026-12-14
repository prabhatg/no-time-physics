#include "kernel.hpp"
using Index=array<int,5>;
map<Index,array<I,26>> coefficients;
void eval(const Dual &p,const Chain&q,Index a,int denom=1){
 sort(a.begin(),a.end());
 auto &r=coefficients[a];
 if(p.size()<q.size()){
    for(auto &[k,v]:p){
        auto it=q.find(k);if(it==q.end())continue;
        for(auto &[j,t]:v){assert((t*it->second.a)%denom==0);r[j]+=t*it->second.a/denom;}
    }
 }else for(auto &[k,v]:q){
        auto it=p.find(k);if(it==p.end())continue;
        for(auto &[j,t]:it->second){assert((t*v.a)%denom==0);r[j]+=t*v.a/denom;}
 }
}
int main(){
 init();readbasis();
 vector<int> idx={0,2,4,6,8,10,11,12,14,16,18,20,24};
 Chain V[26],Z[26][26];
 map<array<int,3>,Chain> W;
 Dual F[26];
 for(int i:idx){
    axpy(V[i],A[i],{12});
    if(i==24)axpy(V[i],A[21],{36});
    if(i==11)axpy(V[i],A[9],{-12});
    F[i]=precompute(V[i]);
 }
 vector<pair<int,int>> pairs;
 for(int i:idx)for(int j:idx)if(i<=j){
    Chain q;cup(q,V[i],V[j],1);if(i!=j)cup(q,V[j],V[i],1);
    assert(solve(q,Z[i][j]));
    delta(q,Z[i][j],-1);cech(q,Z[i][j],-1);assert(q.empty());
    pairs.emplace_back(i,j);
 }
 int count=0;
 size_t terms=0;
 for(auto [i,j]:pairs){
    for(int k:idx)if(j<=k){
        Chain q;Chain &w=W[{i,j,k}];
        auto cross=[&](int l,int m,int n){cup(q,V[l],Z[m][n],1);cup(q,Z[m][n],V[l],1);};
        cross(i,j,k);if(i!=j)cross(j,i,k);if(j!=k)cross(k,i,j);
        assert(solve(q,w));terms+=w.size();
    }
 }
 cerr<<"cubic terms "<<terms<<endl;
 for(auto [i,j]:pairs){
    auto g=precompute(Z[i][j]);
    for(auto &[a,w]:W)eval(g,w,{i,j,a[0],a[1],a[2]});
 }
 cerr<<"dual done"<<endl;
 for(auto [i,j]:pairs){
  if(!(count++%5))cerr<<"pair "<<count<<endl;
  for(auto [k,l]:pairs)if(j<=k){
    array<int,4> r={i,j,k,l};
    Chain q,p;
    for(int n=0;n<4;n++){
      if(n&&r[n]==r[n-1])continue;
      array<int,3> a={};
      for(int m=0,b=0;m<4;m++)if(n!=m)a[b++]=r[m];
      cup(q,W.at(a),V[r[n]],1);cup(q,V[r[n]],W.at(a),1);
    }
    set<array<int,4>> seen;
    for(int n=0;n<4;n++)for(int m=n+1;m<4;m++){
      array<int,4> a={r[n],r[m],0,0};
      for(int h=0,b=2;h<4;h++)if(h!=n&&h!=m)a[b++]=r[h];
      if(seen.insert(a).second)cup(q,Z[a[0]][a[1]],Z[a[2]][a[3]],1);
    }
    solve(q,p);
    for(int b:idx)eval(F[b],p,{i,j,k,l,b});
  }
 }
 for(auto &[a,r]:coefficients){
    for(int j=0;j<26;j++)if(r[j])cout<<j<<" "<<a[0]<<" "<<a[1]<<" "<<a[2]<<" "<<a[3]<<" "<<a[4]<<" "<<-r[j]<<"\n";
 }
}
