#include <vector>
#include <cstdint>
// Rows arrive in chronological order. Scan potential parents newest first.
// Every admitted link covers its whole strict past for the same child.
extern "C" int links(int n,const double *p,int *edges,int capacity) {
    int w=(n+63)/64, used=0;
    std::vector<uint64_t> past(n*w,0);
    for(int i=0;i<n;++i) {
        uint64_t *row=past.data()+w*i;
        for(int j=i-1;j>=0;--j) {
            uint64_t mask=uint64_t(1)<<(j%64);
            if(row[j/64]&mask) continue;
            double t=p[4*i]-p[4*j], x=p[4*i+1]-p[4*j+1],
                   y=p[4*i+2]-p[4*j+2], z=p[4*i+3]-p[4*j+3];
            if(x*x+y*y+z*z>=t*t) continue;
            if(used==capacity) return -1;
            edges[2*used]=i; edges[2*used+1]=j; ++used;
            row[j/64]|=mask;
            const uint64_t *src=past.data()+w*j;
            for(int a=0;a<=j/64;++a) row[a]|=src[a];
        }
    }
    return used;
}
