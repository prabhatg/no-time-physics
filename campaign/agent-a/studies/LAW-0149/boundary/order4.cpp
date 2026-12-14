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
 for(int i:{1,3,6,7}){
    ids.push_back(100+i);Key k={};k[1]=i<2?10:i<4?11:12;
    for(int p:P[i])bump(k,p,1);
    weights[{100+i}]=weight(k);
 }
 for(auto x:cases(2)){
    Chain w;
    for(auto &[i,j]:cuts(x,1)){
       if(j[0]>=100)continue;
       if(i[0]>=100)U(w,i[0]-100,V.at(j));else cup(w,V.at(i),V.at(j),-1);
    }
    verify(w,Z[x]);check(x,Z[x]);
 }
 auto vary=[&](Chain& w,Id i,Chain &z){
    if(i[0]>=100)U(w,i[0]-100,z);else sym(w,V.at(i),z);
 };
 for(auto x:cases(3)){
    Chain w;for(auto &[i,j]:cuts(x,1))vary(w,i,Z.at(j));
    verify(w,C[x]);check(x,C[x]);
 }
 int count=0;
 for(auto x:cases(4))if(x.back()>=100&&x.front()<100){
    auto [a,b,c,d]=array<int,4>{x[0],x[1],x[2],x[3]};
    Chain w;
    for(auto &[i,j]:cuts(x,1))vary(w,i,C.at(j));
    for(auto &[i,j]:cuts(x,2))cup(w,Z.at(i),Z.at(j),-1);
    closed(w);check(x,w);
    record(a,b,c,d,w);count++;
 }
 cerr<<"order 4 monomials "<<count<<endl;
}
