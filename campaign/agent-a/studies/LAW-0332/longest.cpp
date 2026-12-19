#include <cstdint>
#include <algorithm>
// d[j,i] is the maximum vertex count on i -> ... -> j.
// The unweighted causal relation is lower triangular.
extern "C" void lengths(int n, const unsigned char *C, int16_t *d) {
    for(int j=0;j<n;++j){
        int16_t *row=d+j*n;
        row[j]=1;
        for(int k=0;k<j;++k){
            if(!C[j*n+k]) continue;
            const int16_t *p=d+k*n;
            for(int i=0;i<=k;++i)
                row[i]=std::max<int16_t>(row[i],p[i]>0?p[i]+1:0);
        }
    }
}
