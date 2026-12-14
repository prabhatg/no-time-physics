#include "operators.hpp"
// Linear bundle transport along four allowed shape velocities.
// Test the possible quadratic-in-bundle, cubic-in-shape integration constant.
using Mono=vector<int>;
using Family=map<Mono,Chain>;
int main(){
 init();readbasis();
 size_t tested[4]={}, failed[4]={};
 for(int index=0;index<26;index++){
   Family cur;
   axpy(cur[{}],A[index],{12});
   for(int n=1;n<=3;n++){
     Family sources,next;
     for(auto &[m,q]:cur)for(int j:{1,3,6,7}){
       auto r=m;r.push_back(j);sort(r.begin(),r.end());U(sources[r],j,q,-1);
     }
     for(auto &[m,w]:sources){
       tested[n]++;
       if(!solve(w,next[m])){
         failed[n]++;
         cout<<"nonzero "<<index;
         for(int val:m)cout<<" "<<val;
         cout<<endl;
         assert(n==3);
       }else{
         delta(w,next[m],-1);cech(w,next[m],-1);
         assert(w.empty());
       }
     }
     cur=move(next);
   }
 }
 for(int n=1;n<=3;n++)assert(failed[n]==0);
 for(int n=1;n<=3;n++)cout<<"degree "<<n<<" tested "<<tested[n]<<" failures "<<failed[n]<<endl;
}
