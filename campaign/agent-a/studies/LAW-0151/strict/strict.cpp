#include "cochain.hpp"
using Sparse=vector<pair<int,I>>;
int main(){
 init();readbasis();
 Chain a[26];
 for(int i=0;i<26;i++)axpy(a[i],A[i],{1});
 unordered_map<Key,Sparse,Hash> rows;
 for(int i=0;i<26;i++){
    for(int j=i;j<26;j++){
      Chain w;
      cup(w,a[i],a[j],1); if(i!=j)cup(w,a[j],a[i],1);
      for(auto &[k,r]:w)rows[k].emplace_back(26*i+j,r.a);
    }
 }
 cerr<<"raw "<<rows.size()<<endl;
 set<Sparse> seen;
 for(auto &[k,v]:rows){
   I d=0;for(auto &[h,r]:v)d=gcd(d,r);
   if(v[0].second<0)d*=-1;
   for(auto &[h,r]:v)r/=d;
   seen.insert(v);
 }
 for(auto &v:seen){
    for(auto [h,r]:v)cout<<h<<" "<<r<<" ";
    cout<<"\n";
 }
}
