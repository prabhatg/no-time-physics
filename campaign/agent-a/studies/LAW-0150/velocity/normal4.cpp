#include "operators.hpp"
using Id=vector<int>;
using Blocks=map<Id,Chain>;
int cost[]={2,2,2,1,2,2,1,1,4};
int weight(const Id&m){int d=0;for(int i:m)d+=cost[i];return d;}
Id join(Id a,Id b){a.insert(a.end(),b.begin(),b.end());sort(a.begin(),a.end());return a;}
void top(){
 piv.clear();ifstream f("top.txt");int count;f>>count;assert(f&&count==90);
 while(count--){
   auto im=readcol(f);auto pre=readcol(f);
   piv.emplace_back(move(im),move(pre));
 }
}
I residue(const Chain&w){
 I a=0;
 for(int j=0;j<13;j++){
   Key k={(int8_t)j,(int8_t)j,7,-1,-1,-1,-1,-1,-1,-1,-1,15,15};
   auto i=w.find(k);
   if(i!=w.end())a+=sg(degree(j))*i->second.a;
 }
 return a;
}
int main(){
 init();readbasis();
 Blocks V[4],N[4];for(int i:{16,21,24})axpy(V[1][{}],A[i],{i==21?36:12});
 ifstream f("b0.txt");int count;f>>count;assert(f);
 for(int n=2;n<=3;n++){
   Blocks rhs;
   for(int i=1;i<n;i++)for(auto &[m,x]:V[i])for(auto &[p,y]:V[n-i])
     cup(rhs[join(m,p)],x,y,-1);
   for(int j:{0,1,2,3,4,5,6,7})if(n>cost[j])for(auto &[m,x]:V[n-cost[j]])
     U(rhs[join(m,{j})],j,x,cost[j]==1?-1:-12);
   for(auto &[m,w]:rhs)verify(w,V[n][m]);
   if(n==2)while(count--){
     int d,k,j;f>>d>>j>>k;assert(f&&d==1);
     for(int i=0;i<26;i++){
       I r;f>>r;assert(f);if(r)axpy(V[n][{j}],A[i],R{r}*144/k);
     }
   }
 }
 for(int n=1;n<=3;n++)for(auto &[m,x]:V[n])U(N[n][m],8,x,1);
 top();
 map<Id,I> result;
 for(int flip:{0,1}){
   Blocks T[4];
   for(int n=2;n<=4;n++){
     Blocks rhs;
     for(int i=1;i<n;i++)for(auto &[m,x]:V[i]){
       int k=i-weight(m);assert(k>=0);
       if(k)for(auto &[p,y]:N[n-i])cup(rhs[join(m,p)],flip?y:x,flip?x:y,k);
       for(auto &[p,y]:T[n-i]){
          auto &q=rhs[join(m,p)];cup(q,x,y,-1);cup(q,y,x,1);
       }
     }
     for(int j:{0,1,2,3,4,5,6,7})if(n>cost[j])for(auto &[m,x]:T[n-cost[j]])
       U(rhs[join(m,{j})],j,x,cost[j]==1?-1:-12);
     for(auto &[m,w]:rhs){
       if(n<4){assert(!residue(w));verify(w,T[n][m]);}
       else{
         Chain q;cech(q,w,1);delta(q,w,1);assert(q.empty());
         I r=residue(w);assert(solve(w,q)==!r);
         if(flip)assert(result.at(m)==r);
         else result[m]=r;
       }
     }
     cerr<<"orientation "<<flip<<" degree "<<n<<" monomials "<<rhs.size()<<endl;
   }
 }
 for(auto &[m,r]:result)if(r){
   cout<<r<<" "<<4-weight(m);for(int i:m)cout<<" "<<i;cout<<endl;
 }
}
