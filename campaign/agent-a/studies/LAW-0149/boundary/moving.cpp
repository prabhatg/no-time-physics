#include "source.hpp"
int main(){
 init();readbasis();
 for(int i:ids){
    Chain& v=V[{i}];axpy(v,A[i],{12});
    if(i==8)axpy(v,A[10],{-12});
    if(i==11)axpy(v,A[9],{-12});
    if(i==24)axpy(v,A[21],{36});
    weights[{i}]=weight(v.begin()->first);check({i},v);closed(v);
 }
 auto old=move(piv);
 map<Id,Chain> u1;
 for(auto &[x,a]:V)U(u1[x],8,a,1);
 for(int op:{1,3,6,7}){
   piv=old;H.clear();
   for(auto &[x,v]:V){
      Chain w;U(w,op,v,1);verify(w,H[x]);
   }
   top();
   map<Id,I> result;
   for(int flip:{0,1}){
      auto prod=[&](Chain& w,const Chain& a,const Chain& b,int r){
         if(flip)cup(w,b,a,r);else cup(w,a,b,r);
      };
      for(auto x:cases(2)){
         Chain w,t,resp;
         for(auto &[i,j]:cuts(x,1)){
            prod(w,V.at(i),u1.at(j),1);
            prod(resp,H.at(i),u1.at(j),-1);
            Chain z;U(z,8,H.at(j),1);prod(resp,V.at(i),z,-1);
         }
         verify(w,t);U(resp,op,t,-1);
         closed(resp);
         I c=residue(resp);
         Chain q;assert(solve(resp,q)==!c);
         if(!flip)result[x]=c;else assert(result.at(x)==c);
         if(c&&flip)cout<<op<<" "<<x[0]<<" "<<x[1]<<" "<<c<<endl;
      }
   }
   cerr<<"moving normal "<<op<<" checked "<<result.size()<<" both orders\n";
 }
}
