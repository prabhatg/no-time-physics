#include <vector>
// Input lists one-based v ranks in increasing u order. A Fenwick tree
// sums all earlier responses at strictly smaller v in O(log n) time.
extern "C" double amplitude(int n, const int *v) {
    std::vector<double> tree(n+1,0.);
    double total=0.;
    for(int i=0;i<n;++i) {
        double past=0.;
        for(int k=v[i]-1;k>0;k-=k&(-k)) past+=tree[k];
        double y=1.-past/n;
        total+=y;
        for(int k=v[i];k<=n;k+=k&(-k)) tree[k]+=y;
    }
    return 1.-total/n;
}
