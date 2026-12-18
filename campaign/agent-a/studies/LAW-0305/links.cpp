#include <vector>
#include <cstdint>
#include <algorithm>
extern "C" void links(int n, const double *x, unsigned char *edge){
 const int w=(n+63)/64;
 std::vector<uint64_t> future(n*w,0),past(n*w,0);
 for(int i=0;i<n;++i){
   for(int j=i+1;j<n;++j){
     double a=x[4*j]-x[4*i],b=x[4*j+1]-x[4*i+1],c=x[4*j+2]-x[4*i+2],d=x[4*j+3]-x[4*i+3];
     if(a*a>b*b+c*c+d*d){
       future[i*w+j/64]|=uint64_t(1)<<(j%64);
       past[j*w+i/64]|=uint64_t(1)<<(i%64);
     }
   }
 }
 for(int i=0;i<n;++i)for(int k=i/64;k<w;++k){
   for(uint64_t v=future[i*w+k];v;v&=v-1){
      int j=k*64+__builtin_ctzll(v),m=0;
      for(int l=i/64;l<=k;++l)m+=__builtin_popcountll(future[i*w+l]&past[j*w+l]);
      if(m<=1) edge[j*n+i]=m+1;
   }
 }
}
