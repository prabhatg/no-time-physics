// Compile only in a study checkout with the production measurement source.
#define main unused_production_entry
#include "../mobile/measure.cpp"
#undef main
int main(){
 for(auto [L,T]:vector<pair<int,int>>{{4,12},{4,32},{6,12},{6,18},{8,12}}){
   M box(L,T);
   for(auto& row:box.U)for(auto& z:row)z=1.;
   for(int heavy=0;heavy<=(T==12);heavy++){
     auto r=box.measure(3+box.N/2,heavy);
     for(int j=2;j<(int)r.size();j+=8){
       for(int k=0;k<5;k++)cout<<setprecision(15)<<r[j+k]<<' ';
       cout<<'\n';
     }
   }
 }
}
