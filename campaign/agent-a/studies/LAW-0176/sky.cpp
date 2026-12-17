#include <vector>
#include <algorithm>
#include <numeric>
extern "C" int isolate(int n,const double* x,int* out) {
 std::vector<int> idx(n),lo,hi;
 std::iota(idx.begin(),idx.end(),0);
 std::sort(idx.begin(),idx.end(),[=](int i,int j){return x[4*i]<x[4*j];});
 auto linked=[=](int j,const std::vector<int>& roots){
  const double* a=x+4*j;
  for(auto i: roots){
   const double* b=x+4*i;
   double t=b[0]-a[0],p=b[1]-a[1],q=b[2]-a[2],r=b[3]-a[3];
   if(t*t>p*p+q*q+r*r)return false;
  }
  return true;
 };
 std::vector<int> root(n);
 for(int i:idx)if(linked(i,lo)){lo.push_back(i);root[i]=1;}
 std::reverse(idx.begin(),idx.end());
 int m=0;
 for(int i:idx)if(linked(i,hi)){hi.push_back(i);if(root[i])out[m++]=i;}
 std::sort(out,out+m);return m;
}
