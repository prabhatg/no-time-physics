#include <algorithm>
#include <vector>
#include <cmath>
#include <cstdint>
// Every pair, including the tail bin, is visited. Cut accumulation once the tail is certain.
extern "C" double hist(int n,const double *p,int64_t *bins){
    int W=(n+63)/64; std::vector<uint64_t> up(n*W),down(n*W);
    double gap=1.;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        double d[4];
        for(int k=0;k<4;k++)d[k]=p[i*4+k]-p[j*4+k];
        double x=d[0]*d[0],y=d[1]*d[1]+d[2]*d[2]+d[3]*d[3];
        gap=std::min(gap,std::abs(x-y)/(x+y));
        if(x>y){
            down[i*W+j/64]|=1ULL<<(j%64);
            up[j*W+i/64]|=1ULL<<(i%64);
        }
    }
    for(int i=1;i<n;i++)for(int b=0;b<=i/64;b++){
        uint64_t word=down[i*W+b];
        while(word){
            int j=64*b+__builtin_ctzll(word);
            word&=word-1;
            int m=0;
            for(int k=b;k<=i/64 && m<192;k++)m+=__builtin_popcountll(down[i*W+k]&up[j*W+k]);
            bins[std::min(m,192)]++;
        }
    }
    return gap;
}
