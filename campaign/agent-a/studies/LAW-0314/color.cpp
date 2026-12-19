#include <vector>
#include <algorithm>
// Entries ordered in u, absolute rank in the full v window. f[i] is the
// conditional amplitude landing at i, already propagated up to the next ray.
extern "C" double dressed(int n, const int *rank, double c, int K, const double *g) {
    std::vector<double> f(n);
    for(int j=0;j<n;j++){
        double z=1;
        for(int i=0;i<j;i++){
            int d=rank[i]-rank[j];
            if(d<0)z+=f[i];
            else if(d>0)f[i]*=g[std::min(d,K)];
        }
        f[j]=c*z;
    }
    double z=1;
    for(double w:f)z+=w;
    return z;
}
