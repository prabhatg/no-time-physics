#include <vector>
#include <complex>
using Z=std::complex<double>;
// Propagate both quadratures with a time-independent, periodic nearest-neighbor stencil.
extern "C" void propagate(int n,int nt,int L,double a,double b,double h,
  const double *diag,const Z *input,const Z *coeff,Z *out){
  int N=n*n;
  std::vector<Z> p(N),q(input,input+N),r(N);
  for(int l=0;l<L;l++){
    for(int t=0;t<nt;t++){
      auto w=coeff[t*L+l];
      if(w==Z{})continue;
      for(int s=0;s<N;s++) out[t*N+s]+=w*q[s];
    }
    double z=(l?2.:1.)/h;
    for(int x=0;x<n;x++){
      int u=(x+n-1)%n*n, v=(x+1)%n*n;
      for(int y=0;y<n;y++){
        int s=x*n+y;
        auto hor=q[u+y]+q[v+y];
        auto ver=q[y==0?s+n-1:s-1]+q[y==n-1?s+1-n:s+1];
        r[s]=z*(diag[s]*q[s]-.5*(a*hor+b*ver))-p[s];
      }
    }
    for(int y=n/2+2;y<=n/2+8;y++){
      int s=(n/2+4)*n+y;
      r[s]+=z*a*q[s+n]; r[s+n]+=z*a*q[s];
    }
    p.swap(q); q.swap(r);
  }
}
