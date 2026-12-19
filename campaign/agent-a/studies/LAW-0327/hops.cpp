#include <vector>
#include <cstdint>
#include <cmath>
#include <bit>
static std::vector<int> idx,base;
static std::vector<double> diag;
static double hop;
extern "C" int build(int n) {
 std::vector<int> number(1<<n);
 int d=0;
 for(unsigned j=0;j<(1u<<n);++j)if(std::popcount(j)==n/2)number[j]=d++;
 diag.resize(d);base.resize(d+1);idx.reserve(size_t(d)*n/2);
 double h=std::sqrt(2.)/n;hop=-.5/h;
 for(unsigned j=0;j<(1u<<n);++j)if(std::popcount(j)==n/2){
    int k=number[j],l=0;double q=0;
    for(int i=0;i<n-1;++i){
        unsigned b=(j>>i)&3u;
        l+=int(b&1u)-i%2;
        double v=l-(i%2?-.25:.25);q+=v*v;
        if(b==1 || b==2)idx.push_back(number[j^(3u<<i)]);
    }
    diag[k]=q*h/2;base[k+1]=int(idx.size());
 }
 return d;
}
extern "C" void act(int d, const double*x,double*y){
 #pragma omp parallel for schedule(static) num_threads(4)
 for(int i=0;i<d;++i){
    double a=0;
    for(int k=base[i];k<base[i+1];k++)a+=x[idx[k]];
    y[i]=diag[i]*x[i]+hop*a;
 }
}
