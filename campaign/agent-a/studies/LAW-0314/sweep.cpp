#include <vector>
#include <array>
#include <cmath>
// Strict ranks, no ties. In u-order the tree is a partial sum over the v-ranks.
extern "C" void evolve(int n, int dim, double x, const int *rank, double *data) {
    std::vector<double> tree((n+1)*dim,0.);
    for(int i=0;i<n;i++){
        double* y=data+i*dim;
        const int p=rank[i]+1;
        for(int j=p-1;j>0;j-=j&-j)
            for(int k=0;k<dim;k++) y[k]-=x*tree[j*dim+k];
        for(int j=p;j<=n;j+=j&-j)
            for(int k=0;k<dim;k++) tree[j*dim+k]+=y[k];
    }
}
extern "C" double endpoint(int n, double x, const int *rank) {
    std::vector<double> tree(n+1);
    double sum=0;
    for(int i=0;i<n;i++){
        const int p=rank[i]+1;
        double y=0.5;
        for(int j=p-1;j>0;j-=j&-j) y-=x*tree[j];
        for(int j=p;j<=n;j+=j&-j) tree[j]+=y;
        sum+=y;
    }
    return 0.5-x*sum;
}
