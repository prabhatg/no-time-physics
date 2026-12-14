#define SENSITIVITY
#include "shape.cpp"
// Polarize B=U_X1 A-D_A V at b=c=d=0 in all thirteen b directions.
// The t^1 primitive V_1 contains -a23/6 as well as the canonical term.
void cross(Chain &w,const Chain &x,const Chain &y){
 cup(w,x,y,-1);cup(w,y,x,-1);
}
void exact(Chain &w,Chain &x,bool adjust=false){
 assert(solve(w,x));
 if(adjust)axpy(x,A[23],{-2});
 delta(w,x,-1);cech(w,x,-1);assert(w.empty());
}
void applyX(Chain &rhs,Chain &x){
 for(auto &[w,z]:split(x))for(auto &[k,v]:vary(ops[1],z))put(rhs,k,v);
}
vector<vector<pair<int,int>>> D={
 {{0,1}},{{2,1}},{{4,1}},{{6,1}},{{8,1},{10,-1}},{{9,-1},{11,1}},
 {{12,1}},{{14,1}},{{16,1}},{{7,5},{17,2}},{{18,1}},{{20,1}},{{21,3},{24,1}}
};
int main(){
 init();readbasis();setup();
 assert(ops[1].name=="X1");
 for(int j=0;j<26;j++){
    Chain a,w,z;
    axpy(a,A[j],{12});applyX(w,a);exact(w,z);
 }
 cout<<"X1 on 26 generators exact"<<endl;
 Chain U[5],V[5];
 for(int n=1;n<=4;n++){
    Chain w;
    for(int i=1;i<n;i++)cup(w,U[i],U[n-i],-1);
    if(n==1){axpy(U[1],A[16],{12});axpy(U[1],A[21],{36});axpy(U[1],A[24],{12});}
    exact(w,U[n]);
    applyX(w,U[n]);
    for(int i=1;i<n;i++)cross(w,U[i],V[n-i]);
    if(n<4)exact(w,V[n],n==1);
    else{closed(w);cout<<"constant"<<endl;traces(w,1,4);}
 }
 for(int j=0;j<13;j++){
   cout<<"direction "<<j<<endl;
   Chain B[5],W[5];
   for(auto [k,v]:D[j])axpy(B[2],A[k],{144*v});
   for(int n=2;n<=4;n++){
     Chain w;
     for(int i=2;i<n;i++)cross(w,B[i],U[n-i]);
     exact(w,B[n]);
     applyX(w,B[n]);
     for(int i=2;i<n;i++){cross(w,B[i],V[n-i]);cross(w,U[n-i],W[i]);}
     if(n<4)exact(w,W[n]);else{closed(w);traces(w,1,4);}
   }
 }
 cout<<"all directions checked"<<endl;
}
