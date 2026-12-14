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
 for(auto x:cases(2)){
    Chain w;for(auto &[i,j]:cuts(x,1))cup(w,V.at(i),V.at(j),-1);
    verify(w,Z[x]);check(x,Z[x]);
 }
 int size=0;
 for(auto x:cases(3)){
    Chain w;for(auto &[i,j]:cuts(x,1))sym(w,V.at(i),Z.at(j));
    verify(w,C[x]);check(x,C[x]);size+=C[x].size();
 }
 cout<<"third primitive terms "<<size<<endl;
 auto old=move(piv);
 for(int op=0;op<8;op++){
   Key k={};k[1]=op<2?10:op<4?11:12;
   for(int p:P[op])bump(k,p,1);
   W u=weight(k);
   piv=old;H.clear();L.clear();N.clear();
   for(auto &[x,v]:V){
      Chain w;U(w,op,v,1);verify(w,H[x]);check(x,H[x],u);
   }
   top();
   for(auto &[x,z]:Z){
      Chain &l=L[x];U(l,op,z,1);
      for(auto &[i,j]:cuts(x,1))sym(l,V.at(i),H.at(j));
      check(x,l,u);closed(l);
   }
   set<Id> active;
   vector<Id> tests;
   for(auto &x:cases(4)){
      W w=u;for(int i:x)w=add(w,weights.at({i}));
      if(w==E){
         tests.push_back(x);
         for(auto &[i,j]:cuts(x,1))active.insert(j);
      }
   }
   for(auto &x:active){
      Chain &n=N[x];U(n,op,C.at(x),1);
      for(auto &[i,j]:cuts(x,1))sym(n,Z.at(j),H.at(i));
      check(x,n,u);
   }
   map<Id,I> result;
   for(int flip:{0,1}){
      T.clear();
      auto product=[&](Chain& w,const Chain& a,const Chain& b,int r){
         if(flip)cup(w,b,a,r);else cup(w,a,b,r);
      };
      for(auto &x:active){
         Chain w;
         for(auto &[i,j]:cuts(x,1))product(w,V.at(i),L.at(j),1);
         assert(!residue(w));verify(w,T[x]);check(x,T[x],u);
      }
      for(auto &x:tests){
         Chain w;
         for(auto &[i,j]:cuts(x,1)){
            product(w,V.at(i),N.at(j),1);
            cup(w,V.at(i),T.at(j),-1);cup(w,T.at(j),V.at(i),1);
         }
         for(auto &[i,j]:cuts(x,2))product(w,Z.at(i),L.at(j),2);
         closed(w);check(x,w,u);
         I c=residue(w);
         Chain q;assert(solve(w,q)==!c);
         if(!flip)result[x]=c;else assert(result.at(x)==c);
         assert(c==0);
      }
   }
   cout<<"op "<<op<<" terms "<<tests.size()<<" checked both orders\n";
 }
}
