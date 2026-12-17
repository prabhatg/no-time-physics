// Enumerate paths without materializing their quadratic number of pairs.
#include <vector>
#include <cassert>
#include <cmath>
struct Edge {
  int to;
  const double* f;
};
struct Route {
  int count=0;
  double sum[4]={},sqr[4]={};
};
extern "C" void routes(int n,int e,int *ix,int *jy,double *probes,double *out){
 std::vector<std::vector<Edge>> f(n);
 for(int k=0;k<e;k++)f[ix[k]].push_back({jy[k],probes+4*k});
 for(int i=0;i<n;i++){
    std::vector<Route> row(n);
    for(const auto &a:f[i])for(const auto &b:f[a.to]){
       auto &r=row[b.to];++r.count;
       for(int k=0;k<4;k++){
          double v=a.f[k]+b.f[k];
          r.sum[k]+=v;r.sqr[k]+=v*v;
       }
    }
    for(int j=i+1;j<n;j++){
       auto &r=row[j]; if(!r.count)continue;
       double *target=out+5*(i*n+j);
       target[0]=r.count;
       if(r.count<2)continue;
       for(int k=0;k<4;k++){
          double g=r.count*r.sqr[k]-r.sum[k]*r.sum[k];
          assert(g>=-1e-9);
          target[1+k]=std::max(0.,g);
       }
    }
 }
}
