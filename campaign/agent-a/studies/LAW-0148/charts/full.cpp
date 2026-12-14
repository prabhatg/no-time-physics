#include "kernel.hpp"
using Index=array<int,4>;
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
 vector<int> idx;for(int i=0;i<26;i++)idx.push_back(i);
 Chain V[26],Z[26][26];
 Dual F[26];
 for(int i:idx){
    axpy(V[i],A[i],{12});
    F[i]=precompute(V[i]);
 }
 vector<pair<int,int>> pairs;
 for(int i:idx)for(int j:idx)if(i<=j){
    Chain q;cup(q,V[i],V[j],1);if(i!=j)cup(q,V[j],V[i],1);
    assert(solve(q,Z[i][j]));
    delta(q,Z[i][j],-1);cech(q,Z[i][j],-1);assert(q.empty());
    pairs.emplace_back(i,j);
 }
 cerr<<"pairs "<<pairs.size()<<endl;
 int count=0;
 for(auto [i,j]:pairs){
    if(!(count++%10))cerr<<"pair "<<count<<endl;
    for(int k:idx)if(j<=k){
        Chain q,w;
        auto cross=[&](int l,int m,int n){cup(q,V[l],Z[m][n],1);cup(q,Z[m][n],V[l],1);};
        cross(i,j,k); if(i!=j)cross(j,i,k);if(j!=k)cross(k,i,j);
        bool exact=solve(q,w);
        if(exact){delta(q,w,-1);cech(q,w,-1);assert(q.empty());}
        for(int l:idx)eval(F[l],w,{i,j,k,l});
    }
    auto g=precompute(Z[i][j]);
    for(auto [k,l]:pairs)if(make_pair(k,l)>=make_pair(i,j))eval(g,Z[k][l],{i,j,k,l},i==k&&j==l?2:1);
 }
 for(auto &[a,r]:coefficients){
    for(int j=0;j<26;j++)if(r[j])cout<<j<<" "<<a[0]<<" "<<a[1]<<" "<<a[2]<<" "<<a[3]<<" "<<r[j]<<"\n";
 }
}
