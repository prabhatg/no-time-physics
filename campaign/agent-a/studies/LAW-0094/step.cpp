// Apply a Chebyshev recurrence to exp(tG) after factoring i^(x+y).
// b_n = i^n T_n(H/2) up to the sign convention encoded by G.
// b_0 = psi, b_1=G psi/2, b_{n+1}=G b_n+b_{n-1}.
#include <algorithm>
#include <vector>
extern "C" void evolve(int n, int terms, const double *B, const double *U,
                       const double *init, double *out) {
  const int span=n*n, len=span*5, mid=n/2;
  std::vector<double> a(len), b(init,init+len), c(len);
  for(int k=0;k<len;k++) out[k]=B[0]*b[k];
  for(int t=1;t<terms;t++){
    double s=(t==1?.25:.5);
    for(int j=0;j<5;j++){
      for(int y=0;y<n;y++){
        int k=j*span+y*n;
        for(int x=0;x<n;x++,k++){
          c[k]=a[k]+s*((x?b[k-1]:0.)-(x+1<n?b[k+1]:0.)+
                     (y?b[k-n]:0.)-(y+1<n?b[k+n]:0.));
        }
      }
    }
    // Replace the two identity links with their rotated values and adjoints.
    for(int axis=0;axis<2;axis++){
      int step=axis?n:1;
      for(int u=0;u<n;u++){
        int p=axis?mid*n+u:u*n+mid;
        for(int j=0;j<5;j++) for(int l=0;l<5;l++){
          double w=s*(U[axis*25+j*5+l]-(j==l));
          c[p+step+j*span]+=w*b[p+l*span];
          c[p+l*span]-=w*b[p+step+j*span];
        }
      }
    }
    for(int k=0;k<len;k++) out[k]+=B[t]*c[k];
    a.swap(b); b.swap(c);
  }
}
