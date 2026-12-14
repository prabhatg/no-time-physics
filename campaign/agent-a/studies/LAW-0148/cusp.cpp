#include "cochain.hpp"
int main(){
  init();readbasis();Chain empty;traces(empty,1,0);Chain U[13];
  I scale=1;
  for(int n=1;n<=12;n++){
    scale*=6;
    Chain rhs;
    for(int j=2;j<=n-2;j++)cup(rhs,U[j],U[n-j],-1,n==12);
    cout<<"degree "<<n<<" scale "<<scale<<endl;
    traces(rhs,-1,n);
    if(n==12)break;
    assert(solve(rhs,U[n]));
    auto plus=[&](int j,I q){axpy(U[n],A[j],{q});};
    if(n==2){plus(16,scale);plus(21,3*scale);plus(24,scale);}
    if(n==3){plus(18,3*scale/4);plus(20,scale);plus(8,scale);plus(10,-scale);}
    if(n==5){plus(7,scale);plus(9,-scale/2);plus(23,scale);}
    delta(rhs,U[n],-1);cech(rhs,U[n],-1);assert(rhs.empty());
    cout<<"cochain "<<U[n].size()<<" residual "<<rhs.size()<<endl;
  }
}
