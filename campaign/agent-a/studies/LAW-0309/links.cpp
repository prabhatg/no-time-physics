#include <cmath>
#include <algorithm>
extern "C" void evaluate(int n, double m, const double *x, const double *v, const long long *rank, double *ans) {
    double fixed=0,total=0,ranked=0,ex=0,top=1.;
    long long num=0;
    for (int j=0;j<n;++j) {
        if(x[j]<top) {
            top=x[j];fixed+=x[j];
            ex+=8*x[j]*std::exp(-8*x[j]-v[j]/8);
        }
        double hi=1.;
        for(int k=j+1;k<n;++k) {
            if(x[k]>x[j] && x[k]<hi) {
                hi=x[k];total+=x[k]-x[j];ranked+=rank[k]-rank[j]-1;
                ++num;
            }
        }
    }
    ans[0]=fixed;ans[1]=2*total/m;ans[2]=2*ranked/(m*m);ans[3]=ex;ans[4]=num;
}
