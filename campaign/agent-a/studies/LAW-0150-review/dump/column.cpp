// One polarized R6 or R7 coefficient in tree.cpp coordinates.
// Recompute all proper submultisets, including off-shell reductions.
#include "kernel.hpp"
using M=vector<int>;
M join(const M&a,const M&b){
    M c;merge(a.begin(),a.end(),b.begin(),b.end(),back_inserter(c));return c;
}
int main(int argc,char **argv){
    assert(argc==7||argc==8);
    init(); readbasis();
    M target;map<M,Chain> U[7];I scale=1;
    for(int i=1;i<argc;i++){
        int j=stoi(argv[i]);assert(j>=0&&j<26);
        target.push_back(j);scale*=12;
        auto& g=U[1][{j}];
        if(!g.empty())continue;
        axpy(g,A[j],{12});
        if(j==24)axpy(g,A[21],{36});
        if(j==11)axpy(g,A[9],{-12});
        if(j==8)axpy(g,A[10],{-12});
    }
    sort(target.begin(),target.end());int d=target.size();
    for(int n=2;n<=d;n++){
        map<M,vector<pair<Chain*,Chain*>>> parts;
        for(int i=1;i<n;i++)for(auto &[a,p]:U[i])for(auto &[b,q]:U[n-i]){
            M c=join(a,b);
            if(includes(target.begin(),target.end(),c.begin(),c.end()))
                parts[c].push_back({&p,&q});
        }
        for(auto &[m,v]:parts){
            cerr<<"column";
            for(int j:m)cerr<<" "<<j;
            if(n==d){
               array<I,26> rows{};
               Chain rhs;
               for(auto [p,q]:v)cup(rhs,*p,*q,1);
               for(int j=0;j<26;j++){
                   for(auto &e:A[j]){
                      Key a=e.k;
                      if((a[11]&(a[11]+1))||(a[12]&(a[12]+1)))continue;
                      Key b=a; swap(b[0],b[1]);b[2]^=7;
                      for(int i=3;i<11;i++)b[i]=-1-a[i];
                      b[11]=16-last(a[11]);b[12]=16-last(a[12]);
                      auto it=rhs.find(b); if(it==rhs.end())continue;
                      rows[j]+=((it->second*(sg(degree(a[1])+parity(a,b))*wedge(b[2],a[2])*e.n))/e.d).a;
                   }
               }
               cerr<<" / "<<scale;for(auto c:rows)cerr<<" "<<c;cerr<<"\n";
            }else{
               Chain rhs;
               for(auto [p,q]:v)cup(rhs,*p,*q,-1);
               auto &g=U[n][m];solve(rhs,g);
               delta(rhs,g,-1);cech(rhs,g,-1);
               cerr<<" terms "<<g.size()<<" residual "<<rhs.size()<<"\n";
               vector<pair<Key,I>> sorted;
               for(auto &[k,v]:g)sorted.push_back({k,v.a});
               sort(sorted.begin(),sorted.end());
               for(auto [k,v]:sorted){
                   cout<<n;for(int j:m)cout<<" "<<j;
                   for(auto i:k)cout<<" "<<int(i);cout<<" "<<v<<"\n";
               }
            }
        }
    }
    cout.flush();assert(cout);
}
