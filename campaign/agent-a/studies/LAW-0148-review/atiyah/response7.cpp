#include "cochain.hpp"
struct Operator { string name; int row; vector<int> vars; };
const vector<Operator> params={
 {"X0",10,{0,2,3}},{"X1",10,{1,2,3}},{"Y0",11,{4,6,7}},{"Y1",11,{5,6,7}},
 {"b00",12,{0,4}},{"b01",12,{0,5}},{"b10",12,{1,4}},{"b22",12,{2,6}},{"b33",12,{3,7}}};
// Derivative of Koszul contraction and of the Euler-normalized gradient.
void applyU(Chain &out,const Chain &z,const Operator &u,I m){
 const int bit=1<<(u.row-10);
 for(auto &[k,val]:z){
    R r=val*(m*sg(pc(k[11])+pc(k[12])));
    int mask=k[2];
    if(mask&bit){
      Key a=k;a[2]^=bit;
      for(int i:u.vars)bump(a,i,1);
      put(out,a,r*sg(pc(mask&(bit-1))));
    }
    for(int i:u.vars){
      if(k[1]!=i+2&&k[0]!=u.row)continue;
      Key a=k;
      for(int j:u.vars)if(i!=j)bump(a,j,1);
      R v=(bit==4?r:r/3);
      if(k[1]==i+2){ Key b=a;b[1]=u.row;put(out,b,v*sg(pc(mask))); }
      if(k[0]==u.row){ Key b=a;b[0]=i+2;put(out,b,v*(-sg(internal(k)))); }
    }
 }
}
I power12(int n) {I p=1;while(n--)p*=12;return p;}
void cancel(Chain &s,Chain &y){
 for(auto &[k,r]:s)r=r*(-1);
 assert(solve(s,y));
 delta(s,y,-1);cech(s,y,-1);assert(s.empty());
}
Chain jet[4];
void prepare(){
 for(int n=1;n<=3;n++){
    Chain s;for(int j=1;j<n;j++)cup(s,jet[j],jet[n-j],1);
    cancel(s,jet[n]);
    I p=power12(n);
    if(n==1){for(int j:{16,21,24})axpy(jet[n],A[j],{(j==21?3:1)*p});}
    if(n==2){
       for(int j:{2,4})axpy(jet[n],A[j],{0,3*p/2});
       axpy(jet[n],A[7],{0,0,-15*p/4});axpy(jet[n],A[17],{0,0,-3*p/2});
    }
    if(n==3)axpy(jet[n],A[23],{0,-3*p/2});
 }
}
void column(string name,int order,int op,Chain w,I m){
 Chain v[7];v[4]=move(w);
 cout<<"col "<<name<<" "<<order<<" "<<m<<endl;
 for(int n=5;n<=7;n++){
    Chain s;
    if(op>=0 && n>order)applyU(s,jet[n-order],params[op],m*power12(order));
    for(int j=4;j<n;j++){
        cup(s,v[j],jet[n-j],1);
        cup(s,jet[n-j],v[j],1);
    }
    if(n<7)cancel(s,v[n]);else{
       Chain r;delta(r,s,1);cech(r,s,1);assert(r.empty());
       traces(s,1,7);
    }
 }
}
int main(){
 init();readbasis();prepare();
 ifstream file("columns");
 for(int j=0;j<24;j++){
    I m;file>>m;Chain w;
    for(int i=0;i<26;i++){I r;file>>r;assert(file);if(r)axpy(w,A[i],{r*power12(4)});}
    if(j<15)column("K"+to_string(j),0,-1,move(w),m);
    else if(j==15)column(params[4].name,5,4,move(w),m);
    else {int op=j-16+(j>=20);column(params[op].name,4,op,move(w),m);}
 }
 for(int i=0;i<9;i++)for(int o:{5,6,7})if(i!=4||o!=5)column(params[i].name,o,i,{},1);
}
