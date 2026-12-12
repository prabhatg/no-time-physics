#include <vector>
#include <algorithm>
#include <cmath>
// Factor i^(x+y) from complex amplitudes. Independent real and imaginary runs.
// Integrate d/dt=(oriented covariant finite difference) - W and 2W times populations.
extern "C" void propagate(int n,int b,int steps,double dt,double* v,double* w,
                           double* U,int m,int defect,double* total,double* save){
 const int span=n*n, len=span*5*m, mid=n/2-1;
 std::vector<double> work(len), k(len), acc(len);
 for(int t=0;t<steps;t++){
  for(int h=0;h<4;h++){
   const double* a=h?work.data():v;
   const double g=dt*((h==1 || h==2)?2:1)/6.;
   for(int j=0;j<m*5;j++){
    for(int y=0;y<n;y++){
     const int start=j*span+y*n;
     const double wy=w[y];
     for(int x=0;x<n;x++){
      int p=start+x;
      k[p]=.5*((x?a[p-1]:0.)-(x+1<n?a[p+1]:0.)+
               (y?a[p-n]:0.)-(y+1<n?a[p+n]:0.))-(wy+w[x])*a[p];
     }
    }
   }
   for(int l=0;l<m;l++) for(int ax=0;ax<2;ax++){
    const int hop=ax?n:1;
    for(int z=0;z<n;z++){
     const int p=(ax?mid*n+z:z*n+mid)+l*5*span;
     const double s=(defect && !ax && z==mid+1)?-1.:1.;
     for(int i=0;i<5;i++)for(int j=0;j<5;j++){
      double c=.5*(s*U[25*ax+5*i+j]-(i==j));
      k[p+hop+i*span]+=c*a[p+j*span];
      k[p+j*span]-=c*a[p+hop+i*span];
     }
    }
   }
   for(int side=0;side<4;side++){
    for(int j=0;j<5;j++){
     double d[4]={};
     for(int i=0;i<b;i++){
      int u=(side&1)?n-1-i:i;
      double weight=2*w[u]*g;
      const int start=j*span+(side>=2?u*n:u);
      for(int r=0;r<n;r++){
       int p=start+(side>=2?r:r*n);
       if(m==1) d[0]+=weight*a[p]*a[p];
       else{
        double A=a[p+5*span],B=a[p+10*span];
        if(j>=3){
         double s=(j==3?.5:-.5);
         double first=std::sqrt(.75)*A+s*B;
         B=std::sqrt(.75)*B-s*A;
         A=first;
        }
        d[0]+=weight*a[p]*a[p];
        d[1]+=weight*A*A;
        d[2]+=weight*B*B;
        d[3]+=weight*a[p+15*span]*a[p+15*span];
       }
      }
     }
     for(int l=0;l<4;l++) total[20*side+4*j+l]+=d[l];
    }
   }
   double delta=dt*(h==2?1:.5);
   if(!h)for(int p=0;p<len;p++){work[p]=v[p]+delta*k[p];acc[p]=v[p]+g*k[p];}
   else if(h==3)for(int p=0;p<len;p++)v[p]=acc[p]+g*k[p];
   else for(int p=0;p<len;p++){work[p]=v[p]+delta*k[p];acc[p]+=g*k[p];}
  }
  if(t+1==steps/2)for(int p=0;p<80;p++)save[p]=total[p];
 }
}
