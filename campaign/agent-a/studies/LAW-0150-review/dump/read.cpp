// Read a two-degree dump and check dA1=0, dA2+A1^2=0 directly.
#include "kernel.hpp"
int main(){
  init();
  Chain a[3],r;
  int n;
  while(cin>>n){
    Key k;I c,d;
    assert(n==1||n==2);
    for(auto &i:k){int j;cin>>j;assert(cin&&j>=-127&&j<=127);i=j;}
    cin>>c>>d;
    assert(cin&&d==(n==1?12:144)&&c&&!a[n].count(k));
    assert(k[0]>=0&&k[0]<13&&k[1]>=0&&k[1]<13&&k[2]>=0&&k[2]<8);
    assert(k[11]>0&&k[11]<16&&k[12]>0&&k[12]<16);
    put(a[n],k,{c});
  }
  assert(cin.eof()&&a[1].size()==4502&&a[2].size()==30840);
  delta(r,a[1],1);cech(r,a[1],1);assert(r.empty());
  cup(r,a[1],a[1],1);delta(r,a[2],1);cech(r,a[2],1);assert(r.empty());
  cout<<"VERIFIED two-degree dump, 4502 + 30840 terms\n";
}
