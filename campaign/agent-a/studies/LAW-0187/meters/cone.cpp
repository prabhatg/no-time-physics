#include <cmath>
#include <algorithm>
#include <cstdint>
// Time first, arbitrary input order. R antisymmetric with +1 when row precedes column.
extern "C" double cost(int n,int8_t*R,double*p,double*g,double gap){
  double f=0;
  for(int i=0;i<n;i++){
    double*r=p+i*4,*a=g+i*4;
    for(int j=i+1;j<n;j++){
      double*s=p+j*4;
      int t=R[n*i+j];
      double dt=s[0]-r[0],x=s[1]-r[1],y=s[2]-r[2],z=s[3]-r[3];
      double d=std::sqrt(x*x+y*y+z*z+1e-20);
      double e=(t?d-t*dt:std::abs(dt)-d)+gap;
      if(e<=0)continue;
      f+=e*e;
      double h=(t?e:-e)*2/d;
      double l=2*e*(t?-t:(dt<0?-1:1));
      double*b=g+j*4;
      a[0]-=l;a[1]-=h*x;a[2]-=h*y;a[3]-=h*z;
      b[0]+=l;b[1]+=h*x;b[2]+=h*y;b[3]+=h*z;
    }
    // Bounding diamond invariant under spatial rotation.
    double d=std::sqrt(r[1]*r[1]+r[2]*r[2]+r[3]*r[3]+1e-20);
    double e=d+std::abs(r[0])-.5+gap;
    if(e>0){
      f+=e*e;a[0]+=r[0]<0?-2*e:2*e;
      for(int l=1;l<4;l++)a[l]+=2*e*r[l]/d;
    }
  }
  return f;
}
