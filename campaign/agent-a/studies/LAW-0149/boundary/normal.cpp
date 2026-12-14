#include "source.hpp"
Id combine(Id x,const Id& y){ x.insert(x.end(),y.begin(),y.end());sort(x.begin(),x.end());return x;}
vector<Id> entries[5];
template<class F> void split(const Id& x,int n,F f){
 for(int j=1;j<=n;j++)for(auto &[a,b]:cuts(x,j)){
    int k=a.size();for(int v:a)k+=v>=100;
    if(k==n)f(a,b);
 }
}
void print(int n,Id x,I v){
 cout<<n<<" "<<v;for(int i:x)cout<<" "<<i;cout<<endl;
}
int main(){
 init();readbasis();
 for(int i:ids){
    Chain& v=V[{i}];axpy(v,A[i],{12});
    if(i==8)axpy(v,A[10],{-12});
    if(i==11)axpy(v,A[9],{-12});
    if(i==24)axpy(v,A[21],{36});
    weights[{i}]=weight(v.begin()->first);check({i},v);closed(v);
    entries[1].push_back({i});
 }
 for(auto x:cases(2)){
    Chain w;for(auto &[i,j]:cuts(x,1))cup(w,V.at(i),V.at(j),-1);
    verify(w,Z[x]);check(x,Z[x]);
    entries[2].push_back(x);
 }
 for(int i=0;i<26;i++){
    Chain& b=Z[{100+i}];axpy(b,A[i],{144});weights[{100+i}]=weight(b.begin()->first);
    check({100+i},b);closed(b);entries[2].push_back({100+i});
 }
 for(int n=3;n<=4;n++){
    set<Id> xs;
    for(int i=1;i<n;i++)for(auto &a:entries[i])for(auto &b:entries[n-i])xs.insert(combine(a,b));
    for(Id x:xs){
      if(n==3){
         Chain w;split(x,1,[&](Id i,Id j){sym(w,V.at(i),Z.at(j));});
         verify(w,C[x]);check(x,C[x]);
      }else check(x,{});
      entries[n].push_back(x);
    }
 }
 top();
 map<Id,Chain> u1,u2,u3;
 for(auto &[x,a]:V)U(u1[x],8,a,1);
 for(auto &[x,a]:Z)U(u2[x],8,a,1);
 for(auto &[x,a]:C)U(u3[x],8,a,1);
 W u={0,0,0,0,1};
 map<Id,I> result;
 for(int flip:{0,1}){
   auto prod=[&](Chain& w,const Chain& a,const Chain& b,int r){
      if(flip)cup(w,b,a,r);else cup(w,a,b,r);
   };
   auto comm=[&](Chain& w,const Chain& a,const Chain& b){cup(w,a,b,-1);cup(w,b,a,1);};
   auto test=[&](int n,const Id& x,Chain& w){
      closed(w);check(x,w,u);
      I c=residue(w);
      Chain q;assert(solve(w,q)==!c);
      if(!flip)result[x]=c;else assert(result.at(x)==c);
      if(c&&flip)print(n,x,c);
   };
   T.clear();
   for(auto &x:cases(2)){
      Chain w;
      for(auto &[a,b]:cuts(x,1))prod(w,V.at(a),u1.at(b),1);
      assert(!residue(w));verify(w,T[x]);check(x,T[x],u);
   }
   set<Id> needed3;
   for(auto &x:entries[4])if(weights.at(x)==u)split(x,1,[&](Id a,Id b){needed3.insert(b);});
   for(auto &x:entries[3])if(weights.at(x)==u||needed3.count(x)){
      Chain w;
      split(x,1,[&](Id a,Id b){
         prod(w,V.at(a),u2.at(b),1);prod(w,Z.at(b),u1.at(a),2);
         if(b.size()==2)comm(w,V.at(a),T.at(b));
      });
      if(weights.at(x)==u){assert(!needed3.count(x));test(3,x,w);}
      else{verify(w,T[x]);check(x,T[x],u);}
   }
   for(auto &x:entries[4])if(weights.at(x)==u){
      Chain w;
      split(x,1,[&](Id a,Id b){
         prod(w,V.at(a),u3.at(b),1);prod(w,C.at(b),u1.at(a),3);comm(w,V.at(a),T.at(b));
      });
      split(x,2,[&](Id a,Id b){
         prod(w,Z.at(a),u2.at(b),2);if(b.size()==2)comm(w,Z.at(a),T.at(b));
      });
      test(4,x,w);
   }
   cerr<<"flip "<<flip<<" projected coefficients "<<result.size()<<endl;
 }
}
