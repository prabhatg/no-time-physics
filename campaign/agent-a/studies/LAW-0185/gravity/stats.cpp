#include <cstdint>
#include <vector>
// Transitive adjacency, no padding bits set. out bins are open interval sizes.
extern "C" void histogram(int n, const unsigned char *r, const double *w,
                         long long *out, double *ends, double *inside, bool weighted){
  int m=(n+63)/64;
  std::vector<uint64_t> f(m*n,0), p(m*n,0);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(r[i*n+j]){
    f[m*i+j/64]|=uint64_t(1)<<(j%64);
    p[m*j+i/64]|=uint64_t(1)<<(i%64);
  }
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(r[i*n+j]){
    int k=0; double s=0;
    for(int b=i/64;b<=j/64;b++){
      auto x=f[m*i+b]&p[m*j+b];
      k+=__builtin_popcountll(x);
      if(weighted)while(x){
        s+=w[b*64+__builtin_ctzll(x)]; x&=x-1;
      }
    }
    out[k]++;
    if(weighted){ends[k]+=w[i]+w[j];inside[k]+=s;}
  }
}
