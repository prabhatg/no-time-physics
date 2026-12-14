#define main oldmain
#include "alt151.cpp"
#undef main
void output(int k, int l, int j, const Basis &target,Chain rhs, Chain &v){
 Chain p;
 for(int c=0;!rhs.empty();c++){
    assert(c<=7);
    Chain h=down(rhs,p);rhs.clear();
    for(auto &[z,t]:h)put(v,z,t*(-1));
    delta(rhs,h,-1);
 }
 for(auto &[u,v]:p){
   auto it=find(target.key.begin(),target.key.end(),u);assert(it!=target.key.end());
   cout<<k<<" "<<l<<" "<<int(it-target.key.begin())<<" "<<j<<" "<<v.a<<"\n";
 }
}
int main(){
 init();readbasis();
 ifstream input("module.txt");
 Basis B0=readModule(input),B1=readModule(input),B2=readModule(input);
 Chain A1[26];
 for(int i:{1,2,3,4,5,7,8,9,10,11,12,13,16,17,18,19,22,23})
     axpy(A1[i],A[i],{1});
 for(int j=0;j<int(B1.key.size());j++){
   Chain v=B1.lift[j],rhs;
   delta(rhs,v,1);output(-1,-1,j,B2,move(rhs),v);
   for(int i=0;i<26;i++)if(!A1[i].empty()){
     Chain rhs,w;
     cup(rhs,A1[i],v,1);output(i,-1,j,B2,move(rhs),w);
     if(i<12)assert(w.empty());
     if(i>=12)for(int l=i<18?7:1;l<=(i<18?11:5);l++){
       Chain src,f;
       cup(src,A1[l],w,1);output(i,l,j,B2,move(src),f);
     }
   }
 }
}
